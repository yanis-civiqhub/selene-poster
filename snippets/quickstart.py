from civiqhub_selene import viz
from civiqhub_selene.blocks import (
    LatentBlockModel, MixedMembershipBlockModel, SpectralStart)

model = LatentBlockModel(n_groups=3, n_blocks=3,
                         initialization=SpectralStart())
single = model.estimate(votes, seed=0).value
single.integrated_likelihood     # ICL of the shape (Q, L)
viz.plot_vote_matrix(votes, single)

mixed = MixedMembershipBlockModel(n_groups=3, n_blocks=3)
mixed.estimate(votes, seed=0).value.role_by_block
