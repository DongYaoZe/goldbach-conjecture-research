# G622 BLIND PROVISIONAL — M1 short-Delta and cross-conductor overlap reductions

Date: 2026-08-31
Status: **BLIND PROVISIONAL FROZEN BEFORE G615 / Route280 / Route286 COMPARISON**

Blind inputs read before this freeze: `00_RESEARCH_PROTOCOL.md`, `tasks/G622.md`, hostile-certified Routes244/248/254/277, and pre-G615 background Route239/246 plus the certified precursor G563 only to recover the exact notation `beta_K=lambda_K+beta_K^circ`. I did **not** read `outputs/G615`, Route280, Route286, or syntheses derived from them before freezing this note.

## 1. Exact descended affine geometry

At determinant top write

\[
A=Q/K,\qquad R=QK^{-\sigma},\qquad K_R=RK/Q=K^{1-\sigma},
\]
with `sigma=o(1)` on the fixed-power-critical collar. On the determinant gcd fibre

\[
e=(a,r),\qquad a=e a_0,\quad r=e r_0,\quad N=eN_0,\quad (a_0,r_0)=1,
\]
Route244 gives `e|N`. Resolving the reduced congruence gives

\[
q_j=q_0+j a_0,\qquad r_{0,k}=c+k a_0,
\]
with row length `L_j\asymp Ke` and k-length `K_R`. The long determinant entry is exactly

\[
b_{j,k}=B_0+q_0k+cj+a_0jk=B_j+q_jk,
\qquad a_0B_0-q_0c=N_0.
\]
Hence

\[
q_{j_1}b_{j_2,k}-q_{j_2}b_{j_1,k}=N_0(j_1-j_2)
\]
and

\[
b_{j_1,k_1}b_{j_2,k_2}-b_{j_1,k_2}b_{j_2,k_1}
=N_0(j_1-j_2)(k_1-k_2).
\]
The coefficient is `N/e` on an e-fibre; it is `N` only on the primitive e=1 face.

## 2. Claim (i): short nonzero Delta is automatically subcritical — PASS

For an interval of `L` consecutive row indices and `1<=D<L`, the exact ordered-pair count is

\[
\#\{(j_1,j_2):0<|j_1-j_2|\le D\}
=2LD-D(D+1)\le 2LD.
\]
On a fixed e-fibre there are `\asymp A/e` choices for `a_0`, `\asymp R/e` reduced r-states, and row length `Ke`. Thus, after discarding all physical signs and bounding the retained one-count/divisor-bounded localizers by `N^{o(1)}`, the short-difference second-moment component obeys

\[
\mathcal M_{e,\le D}
\ll {A\over e}{R\over e}(Ke)D\,N^{o(1)}
={ARKD\over e}N^{o(1)}.
\]
Taking

\[
D=K^{1-\eta},\qquad \eta>0\text{ fixed},
\]
gives

\[
\boxed{\mathcal M_{e,\le K^{1-\eta}}
\ll {ARK^{2-\eta}\over e}N^{o(1)}.}
\]
The full trivial fixed-e scale is `ARK^2`; hence every hard small-gcd fibre gains `K^{-eta+o(1)}`. Large `e>=K^{eta_e}` fibres were already deterministically deleted by Route244. Summing `e|N` costs only `N^{o(1)}`. Therefore the surviving off-diagonal must have

\[
\boxed{|j_1-j_2|=K^{1-o(1)}}
\]
in the reduced affine coordinate. No Möbius sign is reused in this deletion.

## 3. Cross-conductor physical overlap: exact one-k incidence

Work on the determinant-top positive primitive-conductor expansion. Let `d_i|q_i` be the true primitive conductors, with near-full cofactors `S_i=q_i/d_i=K^{o(1)}`. Route277 deletes every fixed-power high shared-conductor-gcd cell; on the genuine survivor

\[
(q_1,q_2)=K^{o(1)}.
\]
Open one physical semiprime representation

\[
b_{j_1,k}=pt,
\]
with the Route254 strict-cell lower bounds

\[
p/K^2\ge N^{1/6+\eta_P}
\quad\hbox{or}\quad
t/K^2\ge N^{1/12+\eta_T}
\]
for the corresponding physical prime factor. Suppose a physical factor `ell in {p,t}` lands in the opposite primitive conductor, `ell|d_2|q_2`.

Because `ell>K^2 N^{c}` while `(q_1,q_2)=K^{o(1)}`, one has `ell\nmid q_1` on the hard low-shared-gcd survivor. For fixed `(a_0,c,j_1,j_2,ell)`,

\[
b_{j_1,k}=B_{j_1}+q_1k\equiv0\pmod\ell
\]
has exactly one residue class modulo `ell`. Since `K_R=K^{1-o(1)}<ell`, the physical k-interval contains at most one solution. Summing the possible physical factors of a one-count semiprime representation contributes at most a constant (at worst the two ordered factors); summing prime divisors of `d_2` is `N^{o(1)}`. The positive conductor weights satisfy `sum_{d|q}w_q(d)=1`, so selecting `ell|d_2` adds no lost conductor multiplicity.

On a fixed e-fibre, using `(a_0,c,k)` coordinates, the unrestricted state count is

\[
(A/e)^2\,K_R\,(Ke)^2=AR K^2,
\]
whereas the one-k overlap component is

\[
\ll (A/e)^2(Ke)^2N^{o(1)}
=A^2K^2N^{o(1)}
={ARK^2\over K_R}N^{o(1)}.
\]
Thus on `R=QK^{-o(1)}`,

\[
\boxed{\mathcal M_{\rm physical\ cross-overlap}
\ll ARK^{1+o(1)},}
\]
a `K^{-1+o(1)}` gain over the trivial `ARK^2` scale. Large e-fibres are already deleted; the argument is uniform on the hard `e=K^{o(1)}` fibres. If a physical factor also lies in the same-row modulus, Route254's target-forced nonunit deletion applies separately.

## 4. Restoring centered coefficients: PASS, but only with an exact sequential partition

The certified centering notation is

\[
\beta_i^\circ=\beta_i-\lambda_i,
\]
where `lambda_i` is a scalar profile and both `beta_i,lambda_i` are harmless `N^{o(1)}` on a dyadic packet. A naive four-term expansion followed by separate positive norms is unsafe because scalar terms are dense. Instead, for each conductor pair `(d_1,d_2)`, decompose the **physical** semiprime coefficient before taking absolute values:

- `O_1`: representations of `beta_1` having at least one physical prime factor dividing `d_2`;
- `C_1=beta_1-O_1`;
- `O_2`: representations of `beta_2` having at least one physical prime factor dividing `d_1`;
- `C_2=beta_2-O_2`.

Then the exact algebraic identity is

\[
\boxed{
(\beta_1-\lambda_1)\overline{(\beta_2-\lambda_2)}
=O_1\overline{(\beta_2-\lambda_2)}
+(C_1-\lambda_1)\overline{O_2}
+(C_1-\lambda_1)\overline{(C_2-\lambda_2)}.
}
\]
This is a disjoint sequential partition: double-overlap states are assigned to the first term and are not counted twice. Crucially, each of the first two terms retains a physical overlap factor `O_i`. Therefore the scalar-centering pieces `-O_1\bar\lambda_2` and `-\lambda_1\bar O_2` remain supported on the same one-k incidence. Since the other factor is only `N^{o(1)}`, both overlap terms retain the `K^{-1+o(1)}` mean-square gain.

No erased Möbius/kappa sign is reused: the overlap pieces are bounded positively only after the exact coefficient-level partition. The final third term is the genuine centered **cross-conductor-disjoint** residual.

Hence claim (ii) is **PASS WITH THIS REQUIRED ALGEBRAIC REPAIR**. The statement would be invalid if one first erased the physical representation/localizer and then tried to infer sparsity from a globally centered coefficient.

## 5. One-count and multiplicity ledger

The physical coefficient is

\[
\beta_K(b)=\sum_{pt=b}\omega_P(p)\omega_{T_1}(t).
\]
Under the maintained physical one-count convention, each legal semiprime state is counted once. Even if one temporarily regards `(p,t)` as ordered, a two-prime integer has at most two swapped representations, so the multiplicity is `O(1)`. The overlap selector is taken at the representation level and then pushed back to the physical coefficient; a representation with both physical factors in the opposite conductor is still one physical representation and contributes to `O_i` once. Smooth/dyadic refinements cost only `N^{o(1)}`.

## 6. Blind remaining fixed-power core

After combining Routes244/248/254/277 with the two reductions above, the determinant-top M1 centered covariance can be restricted, on every compact strict cell, to

\[
R=QK^{-o(1)},\qquad e=(a,r)=K^{o(1)},\qquad q_i/d_i=K^{o(1)},
\]

\[
|j_1-j_2|=K^{1-o(1)},\qquad (q_1,q_2)=K^{o(1)},
\]
with the same-row unit/non-target-forced conditions from Route254, and with **no physical prime factor of either semiprime coefficient dividing the opposite primitive conductor**. The centered residual is

\[
(C_1-\lambda_1)\overline{(C_2-\lambda_2)}
\]
with all physical Möbius/kappa signs and one-count localizers still present.

What remains OPEN is a genuinely long-row-difference, low-shared-conductor, cross-conductor-disjoint centered semiprime covariance saving of any fixed power of `K` (plus the separately identified scalar fixed-depth Möbius-BDH gate needed for the whole M1 route). No whole-route closure is claimed. Goldbach remains OPEN.

## 7. Diagnostic-only finite checks

A finite Python sanity check verified (a) the exact ordered-pair count `2LD-D(D+1)`, (b) the descended affine/four-corner identities on sample integer grids, and (c) the one-residue/at-most-one-k assertion when the opened prime exceeds the k-interval. These checks are diagnostic only; the arguments above are exact algebra/state counting.

**Blind provisional verdict:** claim (i) PASS; claim (ii) PASS WITH REQUIRED SEQUENTIAL CENTERING PARTITION; exact remaining core as in §6; M1 OPEN; Goldbach OPEN.
