"""The two synthetic collectives of the poster, drawn from a planted truth.

They are the collectives of the examples of civiqhub-selene (``examples/data/make_data.py``
of the repository, Apache-2.0), drawn here with the same calls and the same seeds:

- ``consultation``: 240 members in 3 groups, 24 propositions in 3 blocks; each member
  sees between 35% and 100% of the propositions. On the third block, groups 0 and 1
  have the same mean opinion, one in agreement and one split;
- ``assembly``: 150 members, 30 of whom share their membership between two groups, and
  20 propositions, 4 of which share theirs between the two blocks; each cell is shown
  with probability 0.9.

No real participant: every vote is drawn by ``make_votes``.
"""

from __future__ import annotations

import numpy as np

from civiqhub_selene.blocks import VoteMatrix
from civiqhub_selene.blocks.synthetic import make_votes, single_memberships


def consultation() -> tuple[VoteMatrix, np.ndarray, np.ndarray]:
    """Return the votes and the planted memberships of the members and of the propositions."""
    members = single_memberships((100, 80, 60))
    propositions = single_memberships((8, 8, 8))
    votes, _ = make_votes(
        members,
        propositions,
        vote_rate=[[0.85, 0.45, 0.70], [0.55, 0.90, 0.70], [0.40, 0.40, 0.80]],
        latent_mean=[[4.7, 1.4, 3.0], [1.3, 4.6, 3.0], [3.0, 3.0, 4.5]],
        latent_spread=[[0.6, 0.7, 0.5], [0.7, 0.6, 2.2], [1.0, 1.0, 0.6]],
        seed=11,
    )
    rng = np.random.default_rng(12)
    exposure = 0.35 + 0.65 * rng.beta(2.0, 1.5, size=votes.shape[0])
    shown = rng.random(votes.shape) < exposure[:, np.newaxis]
    return VoteMatrix.from_arrays(votes.levels, shown=shown), members, propositions


def assembly() -> tuple[VoteMatrix, np.ndarray, np.ndarray]:
    """Return the votes and the planted memberships of the members and of the propositions."""
    members = np.vstack(
        [single_memberships((40, 40, 40)), [[0.5, 0.5, 0.0]] * 15, [[0.0, 0.5, 0.5]] * 15]
    )
    propositions = np.vstack([single_memberships((8, 8)), [[0.5, 0.5]] * 4])
    votes, _ = make_votes(members, propositions, seed=21)
    rng = np.random.default_rng(22)
    shown = rng.random(votes.shape) < 0.9
    return VoteMatrix.from_arrays(votes.levels, shown=shown), members, propositions


def shuffled(
    votes: VoteMatrix, members: np.ndarray, propositions: np.ndarray, seed: int
) -> tuple[VoteMatrix, np.ndarray, np.ndarray]:
    """Return the same collective with its rows and columns in a random order.

    The files of the examples list the members group by group. A platform receives them
    in no particular order: this is the order the poster shows as "received".
    """
    rng = np.random.default_rng(seed)
    rows = rng.permutation(votes.shape[0])
    columns = rng.permutation(votes.shape[1])
    mixed_up = VoteMatrix.from_arrays(
        votes.levels[np.ix_(rows, columns)], shown=votes.shown[np.ix_(rows, columns)]
    )
    return mixed_up, members[rows], propositions[columns]
