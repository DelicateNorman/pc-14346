# Development and cross-checks for PC-14346

## Scope and references

On December 26, 2026 the [question](https://openrsi.foundation/openrsi-physics/commons/p/PC-014346/) was open. The live accepted contribution index and issue searches using the two number formats and the subject returned no earlier solution for this question. Checked [Dettmann, Open problem 7](https://arxiv.org/abs/1007.4166) and [Dettmann and Cohen, the discussion near (20)](https://arxiv.org/abs/nlin/0001062). The latter studies other billiard models and motivates looking beyond individual periodic paths. We make no priority claim over the entire literature.

The present result is for a polygon with a fully absorbing top, two vertical sides and a floor made of line segments, possibly with vertical steps. This allows irrational angles, several distinct horizontal channels and branching. The question about general openings and reflecting overhangs remains open here.

## Construction and interpretation

An initial idea was to study an almost horizontal channel bounded by multiple angled reflectors. In that setting perturbed directions may generate additional periodic orbits and their total contribution is difficult to control. The key simplification used here is upward reflection from a floor, making vertical speed monotone in the signed sense. Considering a sloping floor with just one rectangular band led to the role of horizontal shelves. Allowing vertical steps then required counting passage between different horizontal periodic families. Upper cross sections contain the lower ones. Thus a particle traveling upward in the retained part cannot split into alternative branches. This makes the lowest boundary of a segment a useful place to count flux.

The interpretation of shadowing matters. The calculation counts successive channel visits and allows short transient pieces outside the channels. The proof separately bounds proximity to a single periodic trajectory over a fixed fraction of the time. Adding only the residence tails inside separate cylinders gives a different answer, even for a seven-vertex polygon. The staircase family shows this discrepancy can be as large a proportion as desired by increasing the number of steps.

## Independent derivation by initial heights

Fix absolute vertical speed and give the two horizontal signs equal weight. On any channel slice uniform horizontal position with these signs is invariant under travel between heights inside the channel, by reflection unfolding. For a descending beam uniform across a parent, its restriction to a child opening is again uniform in position and horizontal sign. Thus for an initial channel $i$ the positions descending to a specified bottom portion of a descendant $j$ carry exactly that portion's width, counting $i$ itself among its descendants. This uses preservation of uniform measure at each passage and no mixing.

At height $y$ above the bottom of $i$, the upward vertical path remaining has length $H_i-y$. For descending trajectories eventually reflecting on the floor of $j$, the vertical length remaining is $y+2H_j-H_i$. For those terminating at a discarded opening of $j$ the remaining length is $y+H_j-H_i$. Integrate these expressions over $0<y<h_i$ with the respective widths. Pairing the two orientations within a given bottom width gives $2h_iH_j$ or $h_iH_j$. The ancestor heights sum to $H_j$, giving the coefficient in (1) independently. Higher odd moments of these remaining lengths integrate to powers of the same endpoint heights. The exact check compares these moments to the flux calculation through the fourth odd moment, including branches and several roots.

## Checks and negative tests

The exact script checks 63 staircase sizes, a rectangle, a channel above a discarded opening, and 162 rational channel forests. Omitting the second orientation at a discarded opening fails the moment identity. In a rectangle of height $h$ the result reduces to $2h/(\pi t)$ at leading order. A floor with no retained component gives finite survivor time by the transient bound.

The ray replay launches scrambled Sobol samples in the bounding box, retains 786,430 initial states in the illustrated polygon and intersects straight trajectories with the physical edges. Two transparent interfaces measure when a ray leaves a cylinder or enters the discarded wedge. The simulation checks ordering of the three counts, conservation of speed and the expected scale of the two coefficients. It rejects assigning the single-channel coefficient to all trajectories. The finite-time sampling and thresholds are consistency checks. All error orders and limiting coefficients are proved analytically.
