"""Figures and numbers of the poster, from the files of ``results/``.

    python experiments/figures.py

writes

    figures/gen/consultation_main.pdf      illustration A
    figures/gen/assembly_main.pdf          illustration B
    figures/gen/continuous_scalable.pdf    cost and votes that arrive
    results/numbers.tex                    every number the poster prints, as macros

The co-clustering figures are drawn by the engine itself (``civiqhub_selene.viz``), at
the real size of their place on the poster; only the size of their text is raised for
print. Run ``experiments/compute.py`` first: this script reads its four files, and
estimates again the three results it draws, with the same seeds.
"""

from __future__ import annotations

import json
import pathlib
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from civiqhub_selene import viz
from civiqhub_selene.blocks import LatentBlockModel, SpectralStart
from civiqhub_selene.viz import draw as viz_draw
from civiqhub_selene.viz import style

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import collectives  # noqa: E402
from compute import FIT_SEED, SHUFFLE_SEED, assembly_models  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
FIGURES = ROOT / "figures" / "gen"
CARBON, MUTE = "#171717", "#868686"
WARM, COOL = "#D97858", "#285786"

# Real sizes on the poster, in inches: the right column and the third column.
WIDE = (293 / 25.4, 182.5 / 25.4)
NARROW = (245 / 25.4, 85 / 25.4)
LABEL, TITLE = 15.5, 18.5          # points, at real size
viz_draw._LABEL_SIZE = LABEL       # the engine draws at 9 pt, for a notebook
viz_draw._TITLE_SIZE = TITLE

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["DejaVu Sans"], "font.size": LABEL,
    "axes.titlesize": TITLE, "axes.labelsize": LABEL, "xtick.labelsize": LABEL,
    "ytick.labelsize": LABEL, "legend.fontsize": LABEL, "pdf.fonttype": 42,
    "savefig.facecolor": "white", "figure.facecolor": "white", "axes.facecolor": "white",
})


def load(name: str) -> dict:
    return json.loads((RESULTS / f"{name}.json").read_text(encoding="utf-8"))


def panel_title(ax, letter: str, text: str) -> None:
    ax.set_title(f"({letter})  {text}", loc="left", color=CARBON, fontsize=TITLE, pad=12)


def save(figure, name: str) -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    figure.savefig(FIGURES / name)
    plt.close(figure)


# ---------------------------------------------------------------------------------------
def consultation_figure() -> None:
    votes, _, _ = collectives.shuffled(*collectives.consultation(), SHUFFLE_SEED)
    best = load("consultation")["best_shape"]
    value = LatentBlockModel(n_groups=best["groups"], n_blocks=best["blocks"],
                             initialization=SpectralStart()).estimate(votes, seed=FIT_SEED).value
    figure = plt.figure(figsize=WIDE)
    received = figure.add_axes((0.04, 0.165, 0.225, 0.70))
    ordered = figure.add_axes((0.335, 0.165, 0.225, 0.70))
    key_ax = figure.add_axes((0.0, 0.0, 0.60, 0.08))
    cocluster_ax = figure.add_axes((0.605, 0.115, 0.385, 0.75))
    viz.plot_vote_matrix(votes, ax=received)
    viz.plot_vote_matrix(votes, value, ax=ordered)
    legend = received.get_legend()
    handles, labels = legend.legend_handles, [text.get_text() for text in legend.get_texts()]
    for ax in (received, ordered):
        ax.get_legend().remove()
    key_ax.set_axis_off()
    key_ax.legend(handles, labels, loc="center", ncols=len(handles), frameon=False,
                  fontsize=LABEL, labelcolor=style.INK_SECONDARY, handlelength=1.2,
                  columnspacing=1.0, markerscale=2.5, borderaxespad=0)
    received.set_xlabel("propositions", labelpad=8)
    received.set_ylabel("members", labelpad=8)
    ordered.set_xlabel("propositions, by block (B)", labelpad=8)
    ordered.set_ylabel("")
    received.set_title("(a)  received", loc="left", color=CARBON, fontsize=TITLE, pad=30)
    ordered.set_title("(b)  sorted", loc="left", color=CARBON, fontsize=TITLE, pad=30)
    viz.draw_coclustering(value, ax=cocluster_ax)
    low, high = cocluster_ax.get_xlim()      # room for the labels of the blocks
    cocluster_ax.set_xlim(low - 0.13 * (high - low), high + 0.30 * (high - low))
    cocluster_ax.set_title("(c)  co-clusters", loc="left", color=CARBON, fontsize=TITLE, pad=30)
    save(figure, "consultation_main.pdf")


def assembly_figure() -> None:
    votes, _, _ = collectives.shuffled(*collectives.assembly(), SHUFFLE_SEED)
    single = assembly_models()["OLBM"].estimate(votes, seed=FIT_SEED).value
    mixed = assembly_models()["MM-OLBM"].estimate(votes, seed=FIT_SEED).value
    held = load("assembly")["held_out"]

    figure = plt.figure(figsize=WIDE, layout="constrained")
    grid = figure.add_gridspec(2, 2, height_ratios=(1.25, 1.0))
    top_left, top_right = figure.add_subplot(grid[0, 0]), figure.add_subplot(grid[0, 1])
    bottom_left, bottom_right = figure.add_subplot(grid[1, 0]), figure.add_subplot(grid[1, 1])
    viz.draw_memberships(single, ax=top_left)
    panel_title(top_left, "a", "one group per member")
    viz.draw_memberships(mixed, ax=top_right)
    panel_title(top_right, "b", "mixed memberships")
    viz.draw_roles(mixed, ax=bottom_left)
    panel_title(bottom_left, "c", "role on each block")

    ax = bottom_right
    names = ("OLBM", "MM-OLBM")
    scores = held["log_probability_per_cell"]
    for row, (name, colour) in enumerate(zip(names, (WARM, COOL), strict=True)):
        mean, err = scores[name]["mean"], scores[name]["stderr_over_masks"]
        ax.errorbar(mean, row, xerr=err, fmt="o", color=colour, ecolor=CARBON, elinewidth=1.6,
                    capsize=6, markersize=13, markeredgecolor=CARBON)
        ax.annotate(f"{mean:.3f}", (mean, row), xytext=(0, 16), textcoords="offset points",
                    ha="center", color=CARBON, fontsize=LABEL)
    ax.set_yticks(range(2), names)
    ax.set_ylim(-0.7, 1.8)
    low = min(s["mean"] for s in scores.values()) - 0.06
    high = max(s["mean"] for s in scores.values()) + 0.06
    ax.set_xlim(low, high)
    ax.set_xlabel("log-probability of a held-out vote")
    ax.grid(axis="x", color="#D4D4D1", linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="y", length=0)
    panel_title(ax, "d", "held-out votes (higher is better)")
    save(figure, "assembly_main.pdf")


def continuous_scalable_figure() -> None:
    scaling, arrival = load("scaling")["rows"], load("arrival")["rows"]
    figure, (cost, flow) = plt.subplots(1, 2, figsize=NARROW, layout="constrained")

    series = (("single, random starts", "one group, random starts", MUTE, "s"),
              ("single, spectral start", "one group, spectral start", CARBON, "o"),
              ("mixed", "mixed memberships", COOL, "D"))
    for key, label, colour, marker in series:
        points = [(row["cells"], row[key]["seconds"]) for row in scaling if key in row]
        cells, seconds = zip(*points, strict=True)
        cost.plot(cells, seconds, color=colour, marker=marker, markersize=8, linewidth=2.2,
                  label=label)
    cost.set_xscale("log")
    cost.set_yscale("log")
    cost.set_xlabel("cells (members x propositions)")
    cost.set_ylabel("seconds")
    cost.annotate("mixed memberships", (9.0e4, 34), color=COOL, fontsize=LABEL - 2.5, va="center",
                  ha="right")
    cost.annotate("one group per member:\nspectral start (black),\nrandom starts (grey)",
                  (5.5e4, 0.145), color=CARBON, fontsize=LABEL - 2.5, va="center",
                  linespacing=1.15)
    cost.set_xlim(2.6e3, 2.6e6)
    cost.set_title("one estimation", loc="left", color=CARBON, fontsize=TITLE - 2)

    share = [100 * row["share_arrived"] for row in arrival]
    scratch = [100 * row["from_scratch"]["agreement_with_planted_groups"] for row in arrival]
    chained = [100 * row["refresh"]["agreement_with_planted_groups"] for row in arrival[1:]]
    flow.plot(share, scratch, color=CARBON, marker="o", markersize=8, linewidth=2.2)
    flow.plot(share[1:], chained, color=WARM, marker="s", markersize=7, linewidth=2.2,
              linestyle="--")
    flow.annotate("estimated again\nfrom scratch", (share[3], scratch[3]), xytext=(34, 70),
                  color=CARBON, fontsize=LABEL - 2.5, va="center")
    flow.annotate("restarted from the\nprevious arrangement", (share[5], chained[4]),
                  xytext=(47, 50), color=WARM, fontsize=LABEL - 2.5, va="center")
    flow.set_xlabel("votes arrived (%)")
    flow.set_ylabel("placed as planted (%)")
    flow.set_ylim(35, 104)
    flow.set_xticks([10, 40, 70, 100])
    flow.set_title("as votes arrive", loc="left", color=CARBON, fontsize=TITLE - 2)
    for ax in (cost, flow):
        ax.grid(color="#D4D4D1", linewidth=0.8)
        ax.set_axisbelow(True)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
    save(figure, "continuous_scalable.pdf")


# ---------------------------------------------------------------------------------------
def thousands(number: int) -> str:
    return f"{number:,}".replace(",", r"\,")


def numbers() -> None:
    cons, asm = load("consultation"), load("assembly")
    scaling, arrival = load("scaling"), load("arrival")
    held = asm["held_out"]
    rows = arrival["rows"]
    largest = scaling["rows"][-1]
    largest_mixed = [row for row in scaling["rows"] if "mixed" in row][-1]
    scratch_ms = np.median([row["from_scratch"]["seconds"] for row in rows[1:]]) * 1000
    by_share = {round(row["share_arrived"], 1): row for row in rows}
    full_from = min(share for share, row in by_share.items()
                    if all(by_share[later]["from_scratch"]["agreement_with_planted_groups"] == 1.0
                           for later in by_share if later >= share))
    keep_late = min(row["refresh"]["members_who_keep_their_group_from_scratch"]
                    for row in rows if row["share_arrived"] >= 0.4 - 1e-9)
    macros = {
        "ConsMembers": cons["shape"]["members"], "ConsProps": cons["shape"]["propositions"],
        "ConsShownPct": round(100 * cons["shape"]["cells_shown"]
                              / (cons["shape"]["members"] * cons["shape"]["propositions"])),
        "ConsVotedPct": round(100 * cons["shape"]["votes"] / cons["shape"]["cells_shown"]),
        "ConsShapes": len(cons["integrated_likelihood"]),
        "ConsQ": cons["best_shape"]["groups"], "ConsL": cons["best_shape"]["blocks"],
        "ConsGroupsPct": round(100 * cons["agreement_with_planted_groups"]),
        "ConsBlocksPct": round(100 * cons["agreement_with_planted_blocks"]),
        "ConsIter": cons["iterations_of_the_start_kept"],
        "AsmMembers": asm["shape"]["members"], "AsmProps": asm["shape"]["propositions"],
        "AsmShownPct": round(100 * asm["shape"]["cells_shown"]
                             / (asm["shape"]["members"] * asm["shape"]["propositions"])),
        "AsmShared": asm["planted"]["members_with_a_shared_membership"],
        "AsmMixShared": f'{asm["mean_mixedness"]["MM-OLBM"]["shared_members"]:.2f}',
        "AsmMixOther": f'{asm["mean_mixedness"]["MM-OLBM"]["other_members"]:.2f}',
        "AsmChanges": asm["role_changes_between_the_two_blocks"]["members_who_change"],
        "AsmChangesShared": asm["role_changes_between_the_two_blocks"]["of_which_planted_as_shared"],
        "AsmMasks": held["masks"], "AsmMaskPct": round(100 * held["share_of_shown_cells"]),
        "AsmOutMM": f'{held["log_probability_per_cell"]["MM-OLBM"]["mean"]:.3f}'.replace("-", "$-$"),
        "AsmOutOLBM": f'{held["log_probability_per_cell"]["OLBM"]["mean"]:.3f}'.replace("-", "$-$"),
        "AsmGap": f'{held["mm_minus_olbm"]["mean"]:.3f}',
        "AsmGapSE": f'{held["mm_minus_olbm"]["stderr_over_masks"]:.3f}',
        "AsmWins": held["mm_minus_olbm"]["masks_where_mm_is_better"],
        "ScaleMembers": thousands(largest["members"]), "ScaleProps": largest["propositions"],
        "ScaleCellsM": f'{largest["cells"] / 1e6:.2f}',
        "ScaleSpectralSec": f'{largest["single, spectral start"]["seconds"]:.1f}',
        "ScaleRandomSec": f'{largest["single, random starts"]["seconds"]:.1f}',
        "ScaleMixedMembers": thousands(largest_mixed["members"]),
        "ScaleMixedProps": largest_mixed["propositions"],
        "ScaleMixedSec": f'{largest_mixed["mixed"]["seconds"]:.0f}',
        "ScaleCores": scaling["machine"]["cores"],
        "ArrSteps": len(rows), "ArrScratchMs": f"{scratch_ms:.0f}",
        "ArrAgreeTwenty": round(100 * by_share[0.2]["from_scratch"]["agreement_with_planted_groups"]),
        "ArrAgreeHalf": round(100 * by_share[0.5]["from_scratch"]["agreement_with_planted_groups"]),
        "ArrFullFromPct": round(100 * full_from),
        "ArrKeepLatePct": int(np.floor(100 * keep_late)),
        "ArrChainedEndPct": round(100 * rows[-1]["refresh"]["agreement_with_planted_groups"]),
    }
    lines = ["% Written by experiments/figures.py from results/*.json. Do not edit by hand."]
    lines += [f"\\newcommand{{\\{name}}}{{{value}}}" for name, value in macros.items()]
    (RESULTS / "numbers.tex").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    consultation_figure()
    assembly_figure()
    continuous_scalable_figure()
    numbers()
