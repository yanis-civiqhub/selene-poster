"""Numbers behind the poster: every value it prints is written here, with fixed seeds.

Synthetic data only (see collectives.py). Four computations, each with its own file in
``results/``:

    python experiments/compute.py consultation   one group per member, choice of the shape
    python experiments/compute.py assembly       single against mixed memberships
    python experiments/compute.py scaling        time of an estimation against the size
    python experiments/compute.py arrival        votes that arrive over time

Run from the root of the repository. ``scaling`` and ``arrival`` measure times on the
machine that runs them: they are measurements, not guarantees.
"""

from __future__ import annotations

import itertools
import json
import pathlib
import platform
import sys
import time

import numpy as np

import civiqhub_selene
from civiqhub_selene.blocks import (
    FixedStart,
    LatentBlockModel,
    MixedMembershipBlockModel,
    Partition,
    SpectralStart,
)
from civiqhub_selene.blocks.synthetic import make_votes, single_memberships

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import collectives  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
SHUFFLE_SEED = 3
FIT_SEED = 0


def write(name: str, summary: dict) -> None:
    summary = {"engine_version": civiqhub_selene.__version__, "data": "synthetic, planted", **summary}
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / f"{name}.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


def machine() -> dict:
    model = ""
    try:
        for line in pathlib.Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                model = line.split(":", 1)[1].strip()
                break
    except OSError:
        model = platform.processor()
    import os

    return {"processor": model, "cores": os.cpu_count(), "python": platform.python_version(),
            "numpy": np.__version__}


def main_labels(memberships: np.ndarray) -> list[int]:
    return [int(row.argmax()) for row in memberships]


# ---------------------------------------------------------------------------------------
def consultation() -> None:
    votes, members, propositions = collectives.shuffled(*collectives.consultation(), SHUFFLE_SEED)
    planted_groups = Partition.from_voter_labels(votes.voters, main_labels(members))
    planted_blocks = Partition.from_item_labels(votes.items, main_labels(propositions))

    grid = {}
    for n_groups, n_blocks in itertools.product(range(2, 6), range(2, 5)):
        model = LatentBlockModel(n_groups=n_groups, n_blocks=n_blocks, n_starts=3,
                                 initialization=SpectralStart())
        grid[n_groups, n_blocks] = float(
            model.estimate(votes, seed=FIT_SEED).value.integrated_likelihood)
    best = max(grid, key=grid.get)

    value = LatentBlockModel(n_groups=best[0], n_blocks=best[1],
                             initialization=SpectralStart()).estimate(votes, seed=FIT_SEED).value
    write("consultation", {
        "shape": {"members": votes.shape[0], "propositions": votes.shape[1], "levels": votes.n_levels,
                  "cells_shown": int(votes.n_shown), "votes": int(votes.n_votes)},
        "planted": {"groups": 3, "blocks": 3},
        "seeds": {"shuffle": SHUFFLE_SEED, "fit": FIT_SEED},
        "integrated_likelihood": {f"{q}x{b}": v for (q, b), v in grid.items()},
        "best_shape": {"groups": best[0], "blocks": best[1]},
        "iterations_of_the_start_kept": int(value.history.n_iterations),
        "agreement_with_planted_groups": float(value.groups.agreement_with(planted_groups)),
        "agreement_with_planted_blocks": float(value.blocks.agreement_with(planted_blocks)),
    })


# ---------------------------------------------------------------------------------------
def assembly_models() -> dict:
    return {
        "OLBM": LatentBlockModel(n_groups=3, n_blocks=2, initialization=SpectralStart()),
        "MM-OLBM": MixedMembershipBlockModel(n_groups=3, n_blocks=2, n_starts=2,
                                             max_iterations=400, initialization=SpectralStart()),
    }


def assembly() -> None:
    n_masks, share = 10, 0.10
    votes, members, _ = collectives.shuffled(*collectives.assembly(), SHUFFLE_SEED)
    shared = members.max(axis=1) < 1
    single = assembly_models()["OLBM"].estimate(votes, seed=FIT_SEED).value
    mixed = assembly_models()["MM-OLBM"].estimate(votes, seed=FIT_SEED).value
    changes = np.asarray(mixed.role_changes(0, 1))

    scores = np.zeros((n_masks, 2))
    for mask_seed in range(n_masks):
        rng = np.random.default_rng(100 + mask_seed)
        held = votes.shown & (rng.random(votes.shape) < share)
        training = votes.hold_out(held)
        for column, model in enumerate(assembly_models().values()):
            fitted = model.estimate(training, seed=FIT_SEED).value
            scores[mask_seed, column] = fitted.log_probability(votes)[held].mean()
    gap = scores[:, 1] - scores[:, 0]

    olbm_mixedness = 1 - single.group_memberships.max(axis=1)
    write("assembly", {
        "shape": {"members": votes.shape[0], "propositions": votes.shape[1], "levels": votes.n_levels,
                  "cells_shown": int(votes.n_shown), "votes": int(votes.n_votes)},
        "planted": {"groups": 3, "blocks": 2, "members_with_a_shared_membership": int(shared.sum())},
        "seeds": {"shuffle": SHUFFLE_SEED, "fit": FIT_SEED, "masks": [100 + s for s in range(n_masks)]},
        "mean_mixedness": {
            "MM-OLBM": {"shared_members": float(mixed.mixedness[shared].mean()),
                        "other_members": float(mixed.mixedness[~shared].mean())},
            "OLBM": {"shared_members": float(olbm_mixedness[shared].mean()),
                     "other_members": float(olbm_mixedness[~shared].mean())}},
        "role_changes_between_the_two_blocks": {
            "members_who_change": int(changes.sum() - np.trace(changes)),
            "of_which_planted_as_shared": int(((mixed.role_by_block.argmax(axis=2)[:, 0]
                                               != mixed.role_by_block.argmax(axis=2)[:, 1]) & shared).sum()),
            "table": changes.tolist()},
        "held_out": {
            "share_of_shown_cells": share, "masks": n_masks,
            "log_probability_per_cell": {
                "OLBM": {"mean": float(scores[:, 0].mean()),
                         "stderr_over_masks": float(scores[:, 0].std(ddof=1) / np.sqrt(n_masks))},
                "MM-OLBM": {"mean": float(scores[:, 1].mean()),
                            "stderr_over_masks": float(scores[:, 1].std(ddof=1) / np.sqrt(n_masks))}},
            "mm_minus_olbm": {"mean": float(gap.mean()),
                              "stderr_over_masks": float(gap.std(ddof=1) / np.sqrt(n_masks)),
                              "masks_where_mm_is_better": int((gap > 0).sum())},
            "per_mask": scores.tolist()},
    })


# ---------------------------------------------------------------------------------------
def timed(model, votes, repeats: int) -> tuple[float, int]:
    times, iterations = [], 0
    for _ in range(repeats):
        start = time.perf_counter()
        value = model.estimate(votes, seed=FIT_SEED).value
        times.append(time.perf_counter() - start)
        iterations = int(value.history.n_iterations)
    return float(np.median(times)), iterations


def scaling() -> None:
    sizes = [(150, 24), (600, 48), (1500, 96), (3000, 96), (6000, 192)]
    rows = []
    for members, propositions in sizes:
        third = members // 3
        votes, _ = make_votes(
            single_memberships((third, third, members - 2 * third)),
            single_memberships((propositions // 2, propositions - propositions // 2)),
            vote_rate=[[1.0, 1.0]] * 3, seed=FIT_SEED)
        row = {"members": members, "propositions": propositions, "cells": members * propositions}
        repeats = 3 if members <= 1500 else 1
        row["single, random starts"] = dict(zip(
            ("seconds", "iterations"),
            timed(LatentBlockModel(n_groups=3, n_blocks=2), votes, repeats), strict=True))
        row["single, spectral start"] = dict(zip(
            ("seconds", "iterations"),
            timed(LatentBlockModel(n_groups=3, n_blocks=2, initialization=SpectralStart()),
                  votes, repeats), strict=True))
        if members <= 1500:
            row["mixed"] = dict(zip(
                ("seconds", "iterations"),
                timed(MixedMembershipBlockModel(n_groups=3, n_blocks=2), votes,
                      3 if members <= 600 else 1), strict=True))
        rows.append(row)
        print(row, flush=True)
    write("scaling", {
        "protocol": "one estimation with default settings, seed 0; 3 planted groups, 2 planted "
                    "blocks, 5 levels, every cell shown and voted; median of 3 runs up to "
                    "1500 members, one run above",
        "machine": machine(), "rows": rows})


# ---------------------------------------------------------------------------------------
def arrival() -> None:
    steps, shape, repeats = 10, (3, 3), 3
    votes, members, _ = collectives.shuffled(*collectives.consultation(), SHUFFLE_SEED)
    planted = Partition.from_voter_labels(votes.voters, main_labels(members))
    rng = np.random.default_rng(5)
    order = np.full(votes.shape, np.inf)
    order[votes.shown] = rng.permutation(int(votes.shown.sum()))
    n_shown = int(votes.shown.sum())

    def model(initialization, n_starts):
        return LatentBlockModel(n_groups=shape[0], n_blocks=shape[1], n_starts=n_starts,
                                initialization=initialization)

    rows, previous = [], None
    for step in range(1, steps + 1):
        arrived = order < n_shown * step / steps
        current = votes.hold_out(votes.shown & ~arrived)
        scratch_model = model(SpectralStart(), 6)
        scratch_seconds, _ = timed(scratch_model, current, repeats)
        scratch = scratch_model.estimate(current, seed=FIT_SEED).value
        row = {"share_arrived": step / steps, "cells_shown": int(current.n_shown),
               "votes": int(current.n_votes),
               "from_scratch": {"seconds": scratch_seconds, "objective": float(scratch.objective),
                                "agreement_with_planted_groups":
                                    float(scratch.groups.agreement_with(planted))}}
        if previous is None:
            refreshed = scratch
        else:
            refresh_model = model(FixedStart.from_coclustering(previous), 1)
            refresh_seconds, _ = timed(refresh_model, current, repeats)
            refreshed = refresh_model.estimate(current, seed=FIT_SEED).value
            row["refresh"] = {
                "seconds": refresh_seconds, "iterations": int(refreshed.history.n_iterations),
                "objective": float(refreshed.objective),
                "agreement_with_planted_groups": float(refreshed.groups.agreement_with(planted)),
                "members_who_keep_their_group": float(
                    np.mean(np.asarray(refreshed.group_index) == np.asarray(previous.group_index))),
                "members_who_keep_their_group_from_scratch": float(
                    scratch.groups.agreement_with(previous_scratch.groups))}
        rows.append(row)
        previous, previous_scratch = refreshed, scratch
        print(row, flush=True)
    write("arrival", {
        "protocol": "consultation collective; the shown cells arrive in a random order, in 10 "
                    "steps; at each step the model is estimated from scratch (6 spectral "
                    "starts) and refreshed from the arrangement of the previous step (1 start)",
        "shape": {"groups": shape[0], "blocks": shape[1]},
        "seeds": {"shuffle": SHUFFLE_SEED, "arrival": 5, "fit": FIT_SEED},
        "machine": machine(), "rows": rows})


if __name__ == "__main__":
    {"consultation": consultation, "assembly": assembly, "scaling": scaling,
     "arrival": arrival}[sys.argv[1]]()
