# G613 PRELIM — independent aligned-exceptional anatomy before reading G596

Date: 2026-08-31
Logical session: `s_977fdc5b08c1f2d33f03b582`

This memo is written before reading `outputs/G596/*`. Route273 is treated only as a candidate target, not as an input theorem. Certified inputs used here are Routes250/251/261 and the older H4 geometry.

## 1. Certified heavy-H4 normalization

Write one surviving primitive-collapse row as
\[
q=Bu=ga,\qquad C=gc,\qquad C-Bun=gM,\qquad (a,c)=1,
\]
with actual H4 `B,X=N^{o(1)}`, `u\asymp X`, and `BXY\asymp C`. Route261 gives, for every material ratio frequency `tau`,
\[
\mathcal P_q^{(\tau)}(gM)
=1_{\mu^2(g)=1}1_{(M,g)=1}\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
\]
Hence every surviving row has `g=(Bu,C)` squarefree.

## 2. Full-alignment character identity

Let `chi` be any primitive real Dirichlet character modulo `q0`. On the full-alignment branch
\[
q_0\mid c,
\]
we automatically have `(a,q0)=1` because `(a,c)=1`. Therefore, with characters extended by zero on nonunits,
\[
\chi(c-ar)=\chi(-ar)=\chi(-a)\chi(r)
\]
for every residue `r mod q0`, and hence
\[
\frac1{\phi(q_0)}\sum_{r\bmod q_0}^{*}\chi(r)\chi(c-ar)=\chi(-a).
\]
This proof is uniform in the odd and 2-adic conductor cases; no squarefreeness of `q0` is used.

Consequently the fully aligned exceptional component is maximally coherent in the inner affine variable. At `tau=0` the remaining long variable is weighted by the exact sequence `mu(n)chi(n)`, not by an ordinary principal-density error.

## 3. p-adic restrictions forced by q0|c plus squarefree g

For a prime `p`, set
\[
e=v_p(q_0),\quad v=v_p(C),\quad b=v_p(Bu).
\]
Since
\[
v_p(g)=\min(b,v),\qquad v_p(c)=v-\min(b,v),
\]
full alignment implies
\[
e\le v-\min(b,v).
\]
For every `p|q0` this forces `b<v`, hence
\[
v_p(g)=b,\qquad b\le v-e.
\]
Route261's squarefree support now gives the exact restriction
\[
\boxed{v_p(Bu)\in\{0,1\},\qquad v_p(Bu)\le v_p(C)-v_p(q_0).}
\]
Thus:

- if `v_p(C)=v_p(q0)`, then `p\nmid Bu`;
- if `v_p(C)>=v_p(q0)+1`, then one copy of `p` may occur in `Bu`, but never two on a surviving aligned row;
- for the 2-part of a primitive real conductor (`v_2(q0)=2` or `3` when nontrivial), the same rule applies verbatim;
- if `v_p(B)>=2` for some `p|q0`, the fully aligned primitive-collapse row is empty;
- if `v_p(B)=1`, then `p|u` is forbidden whenever it would make `v_p(Bu)>=2` on a target with enough `p`-adic valuation.

These restrictions are exact support restrictions, not analytic savings.

## 4. Outer sign anatomy

The aligned character factor is
\[
\chi(-a)=\chi\!\left(-\frac{Bu}{g}\right).
\]
The physical outer sign after primitive collapse is therefore
\[
\boxed{\mu(u)\mu(g)\chi(-Bu/g).}
\]
(up to fixed packet factors and `g^{-i tau}`).

Prime-by-prime, a prime `ell` dividing `u` and `C` but not already forced into `B` is stripped into `g`; then the two Möbius signs cancel:
\[
\mu(\ell)\mu(\ell)=+1,
\]
and `ell` disappears from `a`. Thus target-sharing primes of `u` can be sign-neutral rather than oscillatory. By contrast, primes of `u` away from `C` remain in `a` and contribute the local factor `-chi(ell)`. Hence, after fixed packet factors are separated, the genuinely oscillatory outer direction is the `C`-coprime part of `u`, of Möbius-character type.

This already warns against claiming cancellation from `mu(u)mu(g)` alone: the gcd stripping systematically removes the sign on target-sharing primes.

## 5. Subpower consequence

The actual H4 range satisfies
\[
X\le\exp((\log\log(3N))^3)=N^{o(1)}.
\]
Therefore any cancellation obtained solely from summing the `u`-family can supply at most subpower improvement unless a theorem gives arbitrary-log control uniformly in the exact packet. It cannot create a new fixed positive `N`-power by length alone.

## 6. Status before unblinding

Proved from certified inputs/algebra:

1. full alignment gives exact Fourier factor `chi(-a)` for every primitive real conductor, including 2-adic cases;
2. `q0|c` plus Route261 squarefree support imposes the exact valuation restriction above;
3. the physical outer exceptional weight is `mu(u)mu(g)chi(-Bu/g)` and target-sharing primes can become sign-neutral;
4. the outer oscillatory length is only subpower.

Not yet proved:

- the exact pole residue normalization of the ratio projector;
- whether the projector exceptional residue and the outer `mu chi` residue cancel after physical restoration;
- any arbitrary-log deletion of the fully aligned branch.

The next step is to inspect the primary L-function/KMT inputs and only then compare with G596/Route273.
