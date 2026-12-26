---
title: "Survival across several periodic channels in a leaky polygon"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-14346, partial result"
header-includes:
- \usepackage{tikz}
---

# Result

[PC-14346](https://openrsi.foundation/openrsi-physics/commons/p/PC-014346/) asks when neighborhoods of periodic paths explain long survival, particularly for irrational polygonal angles. Dettmann [1, problem 7] poses the question following earlier numerical work [2]. We solve it for an infinite class allowing irrational angles, with an explicit coefficient and an error estimate. We distinguish following a single periodic family throughout from following several in succession.

Let the table have one horizontal **open top edge**, vertical sides and a polygonal floor. The floor goes from left to right, with nondecreasing horizontal coordinate, and can have vertical steps. Require a simple polygon of positive area, with every floor point strictly below the top. The whole relative interior of the top is absorbing. Every other side reflects specularly. Write $A$ for the area. Use speed one and the probability measure $dx\,dy\,d\theta/(2\pi A)$ of the closed table, where $\theta$ is the velocity angle. As usual we disregard trajectories through vertices or tangent to sides, a set of measure zero by unfolding along finite words.

Use the following finite construction.

1. Cut at all vertex heights. In each open band keep the components bounded on both sides by **vertical** walls. They are rectangles foliated by horizontal periodic paths. Merge vertically adjacent rectangles with identical horizontal span. Call the resulting rectangles channels.
2. Each channel either opens upwards into a unique channel or has no channel immediately above. This is because upper horizontal sections contain lower ones. In the first case call the upper channel its parent. The last channel reached by going up is its root.
3. For each channel $i$ let $s_i$ be the width of the part of its lower edge on a horizontal reflecting floor and $r_i$ the width of the part opening downwards into discarded components. Ignore endpoints. The remaining part opens into child channels. Let $H_i$ be the height difference between the top of its root and the bottom of $i$.

**Theorem.** With $P(t)$ the probability of survival to time $t$,
$$
          P(t)=\frac{1}{\pi A t}\sum_i(2s_i+r_i)H_i^2+O(t^{-2}).       \tag{1}
$$
If there are no channels, survival ends in finite time up to null sets. Otherwise the coefficient is positive. Every sufficiently long surviving segment spends all but bounded initial and final times in a sequence of channels, with vertical speed $O(1/t)$ there. For every fixed accuracy $\delta>0$, the intervening segment can be followed piecewise by a bounded number of nonescaping periodic paths to that accuracy in the unfolded coordinates of the channels.

Let $P_{\rm one}(t)$ count only segments remaining in **one channel** for all of $[0,t]$, allowing reflection from its horizontal floor. Write $L_i,h_i$ for its own width and height. Then
$$
          P_{\rm one}(t)=\frac{1}{\pi A t}\sum_i(L_i+s_i)h_i^2+O(t^{-3}).
                                                                         \tag{2}
$$
This sum of separate cylinder contributions can miss a positive fraction of the leading tail. The explicit irrational-angle example below loses $5/12$. In contrast, the calculation allowing transitions gives a relative error $O(1/t)$ whenever the tail exists.

# Why long survivors remain in the channels

The vertical velocity $v_y$ never decreases. At a nonvertical floor impact the inward normal $\nu$ has positive vertical component, and $v$ changes by $-2(v\cdot\nu)\nu$ with $v\cdot\nu<0$. A vertical wall leaves $v_y$ unchanged. In particular the only regular periodic orbits avoiding the hole are horizontal, with collisions on vertical walls. Such regular paths are in the channels, apart from the immaterial choice of cutting heights. At a cut height a periodic segment avoiding all vertices has the same vertical walls and unobstructed span in adjacent heights.

Write $D$ for the total height, $B$ for the horizontal width and $a>0$ for the minimum spacing of distinct cutting heights. Choose a fixed $\kappa>0$ small enough that

* $|v_y|<\kappa$ implies $|v_x|>1/2$,
* no oblique side reflects a velocity with $|v_y|<\kappa$ into another such velocity,
* $4B\kappa<a$.

The second choice is possible because the finitely many oblique reflections send horizontal directions to nonhorizontal ones. By monotonicity, each surviving trajectory spends at most $D/\kappa$ before and at most $D/\kappa$ after the interval of slow vertical motion $|v_y|<\kappa$. Indeed the two omitted pieces, when present, move vertically in one direction at speed at least $\kappa$.

On the slow interval, only vertical walls and horizontal floors can reflect the particle. Thus $|v_y|$ is constant there, and at most one horizontal floor reflection can occur, turning descent into ascent. In any discarded component of an open band the trajectory can reflect at most once before leaving that component or ending slow motion. There is at most one vertical side, and the horizontal direction cannot reverse again there. Its time in that visit is at most $4B$. In particular it cannot traverse a full band vertically inside a discarded component.

Such visits can occur only at the beginning or the end of the slow interval, up to cutting instants. Indeed any visit strictly between its ends must enter and leave at cutting heights. These two heights must be different because $v_y$ cannot change sign in the interior of a band. This would traverse a full band. Here we may exclude exactly horizontal velocities and their finite preimages, a null set. It follows that for a constant $C>D/\kappa+4B$ the entire central segment $[C,t-C]$ of any survivor with $t>2C$ stays in the channels, with passage through common edges allowed.

Let $S(t)$ count segments staying in the union of channels throughout, stopping them at any exit from that union. Throughout this paper counts are taken in the original probability measure. The preceding argument gives
$$
                          S(t)\le P(t)\le S(t-2C),\qquad t>2C .          \tag{3}
$$
For the upper bound flow the surviving initial conditions for time $C$ in the closed billiard. This map is one-to-one and preserves the equilibrium measure, as is seen by unfolding on each fixed collision itinerary. The image consists of states surviving in the channels for at least $t-2C$. In particular feeding from the discarded regions is included in the upper bound.

# Exact integration within the channels

Put $v=|v_y|\in(0,1)$. A trajectory in the channels going upwards reaches the top of its root before its first exit from the union. Vertical reflections cannot change this itinerary, since when a channel has a parent the entire width passes into it. When there is no parent the entire width opens into the exterior of the union. These facts follow directly from nesting of sections and connectedness of the lower interval. Channel bottoms split into the three possible types in the construction.

Consider each maximal time segment in the union, extended both backwards and forwards until exit. Its lowest point is of one of two types.

* A reflection from the horizontal portion of width $s_i$. The total duration between exits is $2H_i/v$.
* A passage through the portion of width $r_i$ from or to a discarded component. The total duration is $H_i/v$, with two possible time orientations.

These alternatives exhaust the segments by following a descending orbit through the finite list of children. In each case there are two horizontal velocity signs at the bottom. A floor reflection is counted only once, by its outgoing state. For a segment ending at its lowest point, parameterize time backwards from that point.

A bottom element $dx$ at a fixed angle, flowed for a time increment $d\tau$, gives area $v\,dx\,d\tau$. For each choice of signs, angular measure is $dv/\sqrt{1-v^2}$. These formulas follow by the free-flight Jacobian and unfolding, with no independence approximation. On a segment of duration $T$ the admissible length in time of starting positions surviving a further $t$ is $(T-t)_+$. Thus, with
$$
       I_t(l)=\int_0^1\frac{(l-tv)_+}{\sqrt{1-v^2}}\,dv,
$$
we have the exact formula
$$
            S(t)=\frac1{\pi A}\sum_i
                    \big(s_i I_t(2H_i)+2r_i I_t(H_i)\big).             \tag{4}
$$
This also checks the normalization at $t=0$. Each lower width element contributes its width times the height up to the top of its root, and these columns partition the channel area up to null sets.

For $t>l$,
$$
 I_t(l)=l\arcsin(l/t)+t\big(\sqrt{1-(l/t)^2}-1\big)
           =l^2/(2t)+O_l(t^{-3}).
$$
Combining (3) and (4) proves (1). Each nonempty finite tree has a lowest leaf with $s_i+r_i=L_i>0$. With no channels (3) gives finite-time escape. Killing the segment upon leaving its individual channel gives (4) with $H_i=h_i$ and $r_i=L_i-s_i$. This proves (2), since the upper edge of each channel always leads out of it.

# Interpretation of shadowing

The total vertical variation of a surviving trajectory is at most $2D$, since the vertical velocity is nondecreasing. On the central segment its absolute vertical speed is therefore at most $2D/(t-2C)$. There are at most twice as many channel visits there as there are channels. For fixed $\delta>0$ divide each visit into pieces of vertical variation at most $\delta/3$, splitting also at a horizontal reflection. The number of pieces is bounded in terms of the polygon and $\delta$ only.

For each piece unfold its vertical walls and start a horizontal periodic ray with the same horizontal coordinate and sign, at a height in the channel within $\delta/3$ of the starting height. The unfolded horizontal discrepancy is bounded by
$$
 (t-2C)\big(1-\sqrt{1-v^2}\big)=O(t^{-1}).
$$
The unfolded velocity discrepancy is $O(t^{-1})$ and the vertical discrepancy is at most $2\delta/3$. This is the claimed piecewise shadowing, also giving position control after folding. Even the horizontal velocity signs agree after folding except for $O_\delta(1)$ total time. Indeed a mismatch requires the horizontal coordinate to be within $O(1/t)$ of an unfolded wall, and there are $O(t)$ such passes through the finitely many channels, at horizontal speed greater than $1/2$. One can additionally discard every piece shorter than $\sqrt t$ at a total cost $O_\delta(\sqrt t)$ in time. Hence a bounded number of individually long shadowing pieces accounts for a fraction tending to one of each survivor's time.

The distinction from a **single** periodic path is substantive. Even allowing an arbitrary phase along that path, suppose its height is tracked to tolerance $\delta$ for at least $\lambda t$ time, with $0<\lambda\le1$ fixed. In the central segment the time within $\delta$ of any one height is at most $4\delta/v$ on the at most two monotone legs combined. Hence $v\le4\delta/(\lambda t-2C)$. Transporting initial conditions by time $C$ as in (3), the measure is at most $O_\lambda(\delta/t)$ by angular measure for large $t$ and $0<\delta\le1$. In particular a shrinking tolerance gives $o(P(t))$ if channels exist. An angular neighborhood of a periodic family and uniform proximity to one periodic path over a long interval are different tests.

# A polygon with an irrational angle

Use the polygon with successive vertices
$$
 (0,0),\ (1,0),\ (1,1),\ (2,1),\ (4,0),\ (4,2),\ (0,2).
$$
The open edge is the top. The floor slope $-1/2$ gives an irrational angle in units of $\pi$. Indeed for $\alpha=\arctan(1/2)$, $2\cos(2\alpha)=6/5$ would be a rational algebraic integer if $\alpha/\pi$ were rational.

\begin{center}
\begin{tikzpicture}[scale=2.05]
\fill[blue!9] (0,1) rectangle (4,2);
\fill[teal!17] (0,0) rectangle (1,1);
\fill[black!7] (2,1)--(4,0)--(4,1)--cycle;
\draw[very thick] (0,2)--(0,0)--(1,0)--(1,1)--(2,1)--(4,0)--(4,2);
\draw[red!80!black,very thick,dashed] (0,2)--(4,2);
\draw[densely dotted] (0,1)--(1,1) (2,1)--(4,1);
\node[above,red!65!black] at (2,2) {absorbing edge};
\node at (2,1.50) {upper channel};
\node[align=center,font=\small] at (.50,.53) {lower\\channel};
\node[font=\small] at (3.45,.74) {discarded};
\node[below,font=\small] at (1.50,1) {shelf};
\node[below] at (0,0) {$0$};
\node[below] at (1,0) {$1$};
\node[below] at (4,0) {$4$};
\end{tikzpicture}
\end{center}

The area is $6$. The upper channel has $(L,h,s,r,H)=(4,1,1,2,1)$, the lower $(1,1,1,0,2)$. The two formulas give
$$
          P(t)=\frac{2}{\pi t}+O(t^{-2}),\qquad
          P_{\rm one}(t)=\frac{7}{6\pi t}+O(t^{-3}).
$$
The missing $5/12$ of the leading coefficient is accounted for by passage between the two channels. In particular these contributions cannot be assigned by simply adding independent single-channel residence tails. There is no leading contribution from prolonged motion in the oblique wedge.

## An arbitrarily large loss from counting channels separately

For any integer $n\ge2$ take top height $n$, floor height $j-1$ on $j-1<x<j$ for $j=1,\ldots,n$, vertical step connections and then the ramp
$$
          y=n-1-(x-n)/2,\qquad n\le x\le n+2 .
$$
Close by vertical sides and the open top. This is the preceding irrational-angle polygon at $n=2$. In increasing order the $n$ channels have heights one, widths $1,\ldots,n-1,n+2$ and reflecting bottom widths one. Only the highest has a discarded lower opening, of width two. Here $A=n(n+1)/2+3$. The coefficients of $1/(\pi At)$ in (1) and (2) are respectively
$$
          2\sum_{j=1}^n j^2+2,\qquad n(n+3)/2+2 .
$$
Thus the proportion obtained by counting separate channels tends, as $t\to\infty$, to a number asymptotic to $3/(4n)$ as $n\to\infty$.

Even if one counts all survivors spending at least $\lambda t$ time in **any one** channel for a fixed $0<\lambda\le1$, their limiting upper proportion is $O(1/(\lambda n))$. Indeed their central vertical speed is at most $2/(\lambda t-2C)$ because the channel height is one and there are at most two monotone legs. The angular bound after flowing for time $C$ is at most $(2/\pi)\arcsin(2/(\lambda t-2C))$ for large $t$. Divide by (1) and take the time limit first. No uniformity of the transient time $C$ across polygons is needed.

The geometry of an open top and a floor is essential to the proof. We obtain no classification here for arbitrary apertures or for polygons with reflecting overhangs.

# References

1. C. P. Dettmann, [Recent advances in open billiards with some open problems](https://arxiv.org/abs/1007.4166), Open problem 7.
2. C. P. Dettmann and E. G. D. Cohen, [Microscopic chaos and diffusion](https://arxiv.org/abs/nlin/0001062), discussion of escape, periodic orbits and equation (20).
