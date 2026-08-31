# G622 RESULT — blind hostile duplicate of G615 M1 short-Delta and cross-conductor overlap reductions

Date: 2026-08-31
Status: **BLIND HOSTILE PASS ON BOTH COMPONENT REDUCTIONS, WITH EXPLICIT CENTERING LEDGER. Whole M1 remains OPEN. Goldbach OPEN.**

## Verdict

G622 obeyed the strict blind fence: before freezing `PROVISIONAL.md`, it did not read `outputs/G615`, Route280, Route286, or syntheses derived from them. Starting from hostile-certified Routes244/248/254/277, it independently reconstructs and confirms both G615 reductions.

### 1. Short nonzero affine differences are automatically subcritical — PASS

Put

\[
A=Q/K,\qquad R=QK^{-o(1)}.
\]
On a determinant-gcd fibre `e=(a,r)`, write

\[
a=e a_0,\qquad r=e r_0,\qquad N=eN_0,
\]
so the reduced affine packet has

\[
q_j=q_0+a_0j,
\qquad
b_{j,k}=B_j+q_jk,
\qquad
J_e\asymp Ke.
\]
For an interval of `L` consecutive row indices,

\[
\#\{(j_1,j_2):0<|j_1-j_2|\le D\}
=2LD-D(D+1)\le2LD.
\]
Therefore, on a fixed e-layer,

\[
\mathcal M_{e,\le D}
\ll {A\over e}{R\over e}(Ke)D N^{o(1)}
={ARKD\over e}N^{o(1)}.
\]
For every fixed `eta>0`, taking `D=K^{1-eta}` gives

\[
\boxed{
\mathcal M_{0<|j_1-j_2|\le K^{1-\eta}}
\ll ARK^{2-\eta}N^{o(1)}.
}
\]
Large e-fibres are already Route244-subcritical; hard e-fibres are subpower. Hence the surviving off-diagonal may impose

\[
\boxed{|j_1-j_2|=K^{1-o(1)}.}
\]
This uses only exact state counting. No Möbius sign is reused after taking an absolute value.

### 2. Opposite-conductor semiprime overlap gives one-k incidence — PASS

On the determinant-top positive primitive-conductor partition let

\[
d_i\mid q_i,
\qquad
S_i=q_i/d_i=K^{o(1)}.
\]
Open one physical semiprime representation

\[
b_{j_1,k}=pt.
\]
Route254 gives, on every compact strict M1 cell, for each physical prime factor `ell in {p,t}`,

\[
\ell\gg K^2N^{\eta_0}
\]
with fixed positive cell margin.

Assume a physical factor lands in the opposite primitive conductor,

\[
\ell\mid d_2.
\]
Since the hard packet already has the Route254 own-unit condition

\[
(q_1,b_1)=1
\]
and `ell|b_1`, one immediately has

\[
(q_1,\ell)=1.
\]
Thus

\[
b_{j_1,k}=B_{j_1}+q_1k\equiv0\pmod\ell
\]
selects exactly one residue class modulo `ell`. The physical k-length is

\[
K_R=RK/Q=K^{1-o(1)}<\ell,
\]
so there is at most one physical k for each relevant cross prime.

The one-count semiprime representation has only `O(1)` factor labels, and the number of relevant prime divisors of a conductor is `N^{o(1)}`. The top-face conductor weights are nonnegative and satisfy

\[
\sum_{d\mid q}w_q(d)=1,
\]
so conductor restoration adds no polynomial multiplicity.

On any e-fibre the unrestricted affine state count is

\[
(A/e)^2K_R(Ke)^2=ARK^2,
\]
while cross overlap replaces the complete k-family by `N^{o(1)}` points:

\[
\boxed{
\mathcal M_{cross}
\ll A^2K^2N^{o(1)}
={ARK^2\over K_R}N^{o(1)}.
}
\]
Hence, on the top collar,

\[
\boxed{
\mathcal M_{cross}
\ll ARK^{1+o(1)}N^{o(1)},
}
\]
a full `K^{-1+o(1)}` gain relative to the critical `ARK^2` mean-square scale.

Because every physical semiprime factor is much larger than `S_i=K^{o(1)}`, a physical factor dividing `q_i=d_iS_i` must lie in `d_i`. Thus after the deletion the actual semiprime-bearing residual satisfies the physical cross-unit conditions

\[
\boxed{(b_1,q_2)=(b_2,q_1)=1.}
\]

### 3. Centered coefficients do not destroy the gain — PASS WITH REQUIRED EXACT PARTITION

Write

\[
\beta_i^\circ=\beta_i-\lambda_i.
\]
For each conductor pair `(d_1,d_2)`, decompose the physical semiprime sums before taking positive norms:

- `O_1`: representations in `beta_1` with a physical factor dividing `d_2`;
- `C_1=beta_1-O_1`;
- `O_2`: representations in `beta_2` with a physical factor dividing `d_1`;
- `C_2=beta_2-O_2`.

Then exactly

\[
\boxed{
(\beta_1-\lambda_1)\overline{(\beta_2-\lambda_2)}
=O_1\overline{(\beta_2-\lambda_2)}
+(C_1-\lambda_1)\overline{O_2}
+(C_1-\lambda_1)\overline{(C_2-\lambda_2)}.
}
\]
This sequential identity counts double-overlap states only once. Every scalar-centering term in the first two pieces still carries a physical `O_i`, so it remains on the same one-k support. Only after this exact component selection is an absolute bound taken. Therefore the full semiprime-dependent centered cross-overlap component inherits the `K^{-1+o(1)}` gain.

The final third term is the genuine cross-conductor-disjoint centered residual. A naive four-term centered expansion followed by unrelated positive norms would obscure this support and is not an acceptable proof.

## Independent duplicate comparison

The blind provisional was frozen read-only before comparison:

`PROVISIONAL.md` SHA-256

`5a60d3bd89e661d1668bc4c99540da5ac81e8941f24f3afd8d02df48b1a86df2`.

Only afterward were G615, Route280 and Route286 read. G622 matches G615's two key scales exactly:

\[
ARK^{2-\eta}/e
\]
for short differences and

\[
A^2K^2=ARK^2/K_R
\]
for cross-conductor overlap. G622's `O_i/C_i` centering identity is algebraically equivalent to G615's `beta^times/beta^perp` cleanup but makes the no-double-count/scalar-support bookkeeping explicit.

A small strengthening is independent of G615's low-shared-gcd discussion: the one-k invertibility follows already from Route254 own-unit support, since `ell|b_1` and `(q_1,b_1)=1` imply `(q_1,ell)=1`. Route277 is therefore needed only to sharpen the residual shared-conductor graph, not to prove the cross-overlap incidence itself.

## Exact remaining M1 core

After hostile-certified Routes244/248/254/277 plus these independently duplicated component reductions, the fixed-power-critical semiprime-dependent M1 determinant-top core may be restricted to

\[
R=QK^{-o(1)},
\qquad
e=(a,r)=K^{o(1)},
\qquad
q_i/d_i=K^{o(1)},
\]

\[
|j_1-j_2|=K^{1-o(1)},
\]
with Route277 low shared-conductor/physical gcd and huge-lcm conditions, Route254 own-unit conditions, and the new physical cross-unit conditions

\[
(b_1,q_2)=(b_2,q_1)=1.
\]
The residual centered factors are the cross-disjoint pieces

\[
(C_1-\lambda_1)\overline{(C_2-\lambda_2)}.
\]
The physical Möbius/kappa signs, fixed target `N`, exact determinant, one-count prime windows, and positive conductor weights all remain.

The still-missing theorem is a genuine large-separation, low-shared-conductor, cross-unit/cross-disjoint centered semiprime-Möbius covariance estimate

\[
\boxed{
\mathcal M_{core}\ll ARK^{2-\delta}N^{o(1)}
}
\]
for some fixed `delta>0`, together with the separate scalar fixed-depth Möbius-BDH gate needed for whole M1. G622 proves neither gate.

## Classification

- short-Delta deletion: **proved_lemma / blind duplicate PASS**;
- opposite-conductor one-k incidence: **proved_lemma / blind duplicate PASS**;
- restored `K^{-1+o(1)}` centered cross-overlap mean-square gain: **proved component bound / blind duplicate PASS**;
- exact sequential centering and one-count bookkeeping: **proved_lemma**;
- G615 two positive reductions: **independently duplicated with no contradiction found**;
- Route277 high-shared-conductor deletion: **hostile-certified input**;
- remaining centered covariance theorem: **open**;
- whole M1: **open**;
- binary Goldbach: **open**.

No external analytic theorem is used positively in the new component proofs. Finite checks were diagnostic only.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]
