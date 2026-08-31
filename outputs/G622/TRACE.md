# G622 TRACE — blind hostile duplicate of G615 M1 short-Delta and cross-conductor overlap reductions

Date: 2026-08-31 (+08:00)
Durable child: `goldbach-g622-260831`
Logical session: `s_a02d1036dc608082ba2eeec1`
Write scope: `outputs/G622/` only

## 0. Protocol / blind fence / durable setup

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G622.md`. Bound a fresh Goal session to `goldbach-g622-260831` before substantive work.

Strict blind fence was obeyed before provisional freeze: I did **not** read `outputs/G615`, Route280, Route286, or syntheses derived from them. The blind starting inputs were hostile-certified Routes244/248/254/277. I also read only pre-G615 background Route239/246 and the certified precursor G563 to recover the exact packet notation `beta_K=lambda_K+beta_K^circ`; none contains the G615 conclusions being duplicated.

No Lean/lake. No push. Fixed adversarial even `N` throughout. Physical Möbius/kappa signs were never reused after an absolute value erased them.

## 1. Certified inputs used positively

No external analytic theorem is used positively in G622. Every positive step below is exact algebra/state counting on hostile-certified project inputs:

- Route244: determinant-top affine grid; gcd descent `e=(a,r)|N`; large-e deterministic deletion.
- Route248: exact positive primitive-conductor weights on the top face; near-full conductor cofactor localization.
- Route254: strict-cell factor-size lower bounds and deletion of own nonunit `(q_j,b_{j,k})>1` packet.
- Route277: high shared-conductor graph deletion and low-gcd/high-lcm survivor.
- G563 notation only: `beta_K=lambda_K+beta_K^circ` with no assumed smallness of the centered part.

Thus the task's primary-source requirement is vacuous for the new positive lemmas: no literature theorem is invoked as a proof input. Literature statements are not used to promote either reduction.

## 2. Independent reconstruction of the descended affine geometry

Write

\[
A=Q/K,\qquad R=QK^{-\sigma},\qquad K_R=RK/Q.
\]
On the fixed-power-critical collar, `sigma=o(1)` and `K_R=K^{1-o(1)}`.

On a determinant gcd fibre

\[
e=(a,r),\qquad a=e a_0,\quad r=e r_0,\quad N=eN_0,\quad (a_0,r_0)=1,
\]
Route244 gives `e|N`. Resolving the reduced congruence yields

\[
q_j=q_0+j a_0,
\qquad
r_{0,k}=c+k a_0,
\]
with row length `J_e\asymp Ke` and k-length `K_R`. The long entry is

\[
b_{j,k}=B_0+q_0k+cj+a_0jk=B_j+q_jk,
\qquad a_0B_0-q_0c=N_0.
\]
Hence

\[
q_{j_1}b_{j_2,k}-q_{j_2}b_{j_1,k}=N_0(j_1-j_2),
\]

\[
b_{j_1,k_1}b_{j_2,k_2}-b_{j_1,k_2}b_{j_2,k_1}
=N_0(j_1-j_2)(k_1-k_2).
\]
A diagnostic Python check verified these identities on finite sample grids after correcting one temporary sign typo in the diagnostic code. The proof used in the result is the displayed exact algebra, not the finite check.

## 3. Short-Delta state count

For an interval of `L` consecutive integers and `1<=D<L`, exact ordered-pair counting gives

\[
2LD-D(D+1)
\]
for `0<|j_1-j_2|<=D`; in particular it is at most `2LD`.

On an e-fibre there are `\asymp A/e` possible reduced a-states and `\asymp R/e` reduced r-states. With `L\asymp Ke`, and bounding the centered coefficient/localizers by `N^{o(1)}` only after selecting the short-Delta component,

\[
\mathcal M_{e,\le D}
\ll {A\over e}{R\over e}(Ke)D N^{o(1)}
={ARKD\over e}N^{o(1)}.
\]
For `D=K^{1-eta}`,

\[
\boxed{\mathcal M_{e,\le K^{1-\eta}}
\ll {ARK^{2-\eta}\over e}N^{o(1)}.}
\]
The full fixed-e trivial scale is `ARK^2`. Hard e-fibres are `e=K^{o(1)}`; large e are already Route244-subcritical. Summing `e|N` is `N^{o(1)}`. Therefore every fixed `eta>0` short nonzero row-difference sector is fixed-power subcritical and the survivor may impose

\[
|j_1-j_2|=K^{1-o(1)}.
\]
No analytic cancellation and no retained Möbius sign are used.

## 4. Physical cross-conductor overlap gives one-k incidence

Let `d_i|q_i` be the true primitive conductors on the positive determinant-top partition and `S_i=q_i/d_i=K^{o(1)}`. Open one physical semiprime representation

\[
b_{j_1,k}=pt.
\]
Route254 gives, on every compact strict M1 cell, each physical prime factor `ell in {p,t}` the lower bound

\[
ell\gg K^2N^{\eta_0}
\]
for some fixed cell-dependent `eta_0>0`.

Assume `ell|d_2`. Since the hard packet has already imposed the own-unit condition `(q_1,b_1)=1`, and `ell|b_1`, one immediately has

\[
(q_1,\ell)=1.
\]
This is stronger/simpler than invoking the low shared-gcd survivor; Route277 is not needed for this invertibility step.

The affine form

\[
b_{j_1,k}=B_{j_1}+q_1k
\]
therefore selects exactly one residue class `k mod ell`. Since `K_R=K^{1-o(1)}<ell`, the physical k interval contains at most one such k.

For fixed `d_2`, only `N^{o(1)}` relevant physical prime divisors can occur; under the maintained one-count semiprime representation there is one representation per physical state, and even an ordered `(p,t)` view gives at most the two swapped labels. Top-face conductor weights are nonnegative and sum to one, so selecting conductor states with the overlap condition adds no polynomial multiplicity.

## 5. Exact restoration across gcd fibres and conductor weights

Use `(a_0,c,k)` coordinates on a fixed e-fibre. The base count is

\[
(A/e)^2\,K_R\,(Ke)^2=ARK^2.
\]
Replacing the complete k family by the one-k cross-overlap incidence gives

\[
(A/e)^2(Ke)^2N^{o(1)}
=A^2K^2N^{o(1)}
={ARK^2\over K_R}N^{o(1)}.
\]
Thus

\[
\boxed{\mathcal M_{cross-inc}
\ll ARK^2K_R^{-1}N^{o(1)}.}
\]
On the maintained top collar `K_R=K^{1-o(1)}`,

\[
\boxed{\mathcal M_{cross-inc}\ll ARK^{1+o(1)}N^{o(1)},}
\]
a `K^{-1+o(1)}` saving over the critical `ARK^2` scale. The e-dependence cancels exactly; large-e fibres remain separately deleted by Route244.

Since every physical factor satisfies `ell>>K^2N^eta` while `S_i=K^{o(1)}`, a physical factor cannot lie in the tiny inducing cofactor `S_i`. Therefore after deleting conductor overlap, actual semiprime-bearing terms upgrade from `(b_1,d_2)=(b_2,d_1)=1` to physical cross-unit `(b_1,q_2)=(b_2,q_1)=1`.

## 6. Centering ledger — exact sequential partition

The subtle point is to preserve the physical overlap selector after restoring

\[
\beta_i^\circ=\beta_i-\lambda_i.
\]
A naive four-term expansion followed by separate positive norms obscures the sparse support. Instead define, for each conductor pair `(d_1,d_2)`:

- `O_1`: physical representations in `beta_1` with a prime factor dividing `d_2`;
- `C_1=beta_1-O_1`;
- `O_2`: physical representations in `beta_2` with a prime factor dividing `d_1`;
- `C_2=beta_2-O_2`.

Then exactly

\[
(\beta_1-\lambda_1)\overline{(\beta_2-\lambda_2)}
=O_1\overline{(\beta_2-\lambda_2)}
+(C_1-\lambda_1)\overline{O_2}
+(C_1-\lambda_1)\overline{(C_2-\lambda_2)}.
\]
Double-overlap states are assigned to the first term, so there is no double counting. Every scalar-centering term in the first two components still carries one physical `O_i`, e.g. `-O_1\bar lambda_2` or `-lambda_1\bar O_2`, and therefore remains on the one-k support. The other factor is only divisor/profile bounded by `N^{o(1)}`.

Only after this exact coefficient-level partition are the first two components bounded positively. No erased sign is reused. Hence the entire semiprime-dependent cross-overlap part of the centered covariance inherits the `K^{-1+o(1)}` gain. The third term is the true cross-conductor-disjoint centered residual.

## 7. Blind provisional freeze

Before any comparison to G615/Route280/286, wrote `outputs/G622/PROVISIONAL.md`, then made it read-only and wrote `PROVISIONAL.sha256`.

Frozen blind provisional SHA-256:

`5a60d3bd89e661d1668bc4c99540da5ac81e8941f24f3afd8d02df48b1a86df2`.

Blind verdict at freeze:

- short-Delta claim: PASS;
- physical cross-conductor one-k claim: PASS;
- restored centered cross-overlap `K^{-1+o(1)}` component bound: PASS, but only with the exact sequential partition above;
- whole M1: OPEN;
- Goldbach: OPEN.

## 8. Post-freeze comparison to G615 / Route280 / Route286

After the provisional hash/read-only fence, read G615 RESULT/TRACE and Routes280/286.

The independent blind result matches G615 in every essential scale:

1. G615 obtains the same fixed-e short-difference bound
   \[
   ARK^{2-\eta}/e;
   \]
2. G615 obtains the same restored cross-incidence count
   \[
   A^2K^2=ARK^2/K_R;
   \]
3. G615 reaches the same hard restrictions `|Delta|=K^{1-o(1)}` and physical cross-unit semiprime core;
4. G615's centered decomposition via `beta^times/beta^perp` is algebraically equivalent to G622's sequential `O_i/C_i` partition. G622's form makes the no-double-count and scalar-centering support ledger explicit.

One post-freeze strengthening/simplification emerged: G615 sometimes motivates `(q_1,ell)=1` through low shared-conductor structure, but on the already-certified Route254 own-unit packet it follows immediately from `ell|b_1` and `(q_1,b_1)=1`. Thus the one-k cross-conductor deletion is intrinsic to the own-unit determinant-top packet; Route277 is used later to sharpen the remaining shared-conductor graph, not to make the overlap incidence invertible.

This is a strict hostile duplicate of the two G615 component reductions. No contradiction was found.

## 9. Exact remaining core after duplicate certification

Combining hostile-certified Routes244/248/254/277 with the now independently duplicated reductions, the fixed-power-critical M1 determinant-top semiprime-dependent covariance can be restricted to

\[
R=QK^{-o(1)},\qquad e=(a,r)=K^{o(1)},\qquad S_i=q_i/d_i=K^{o(1)},
\]

\[
|j_1-j_2|=K^{1-o(1)},
\]
with Route277 low shared-conductor/physical gcd and huge-lcm restrictions, Route254 own-unit restrictions, and the new physical cross-unit conditions

\[
(b_1,q_2)=(b_2,q_1)=1.
\]
The residual centered semiprime factors are the cross-disjoint pieces `(C_i-lambda_i)`. Physical Möbius/kappa signs, exact determinant relation, one-count prime windows, fixed target `N`, and positive near-full conductor weights remain in the exact locations where they arise.

The missing theorem remains a genuine large-separation, low-shared-conductor, cross-unit/cross-disjoint centered semiprime-Möbius covariance saving

\[
\mathcal M_{core}\ll ARK^{2-\delta}N^{o(1)}
\]
for some fixed `delta>0`, together with the separately known scalar fixed-depth Möbius-BDH gate needed for the whole M1 route. No such theorem is proved here.

## 10. Claim classification

- descended affine identities and exact row-pair count: **proved_lemma**;
- `0<|Delta|<=K^(1-eta)` fixed-power deletion: **proved_lemma**;
- physical opposite-conductor one-k incidence: **proved_lemma**;
- `K_R^-1=K^-1+o(1)` restored mean-square gain: **proved_lemma / component bound**;
- exact sequential centering partition preserving overlap support: **proved_lemma**;
- G615 two positive reductions: **independently duplicated / PASS**;
- Route277 high-shared-conductor deletion: **hostile-certified input**;
- remaining centered covariance theorem: **open**;
- whole M1: **open**;
- binary Goldbach: **open**.

No external theorem is promoted positively. Finite Python checks are diagnostic only.

## 11. Final freeze and durable completion

Final frozen `RESULT.md` SHA-256:

`32e6340788329f5eef9a4208eadcb1f39ee18876dd9ba6a6f67edca35829f252`.

`RESULT.sha256` matches and `RESULT.md` is read-only. `PROVISIONAL.md` remains read-only with SHA-256 `5a60d3bd89e661d1668bc4c99540da5ac81e8941f24f3afd8d02df48b1a86df2`. Scoped `git diff --check -- outputs/G622` is clean and secret scan over `outputs/G622/**` has no findings.

`lws child-complete goldbach-g622-260831 --completion-ref sha256:32e6340788329f5eef9a4208eadcb1f39ee18876dd9ba6a6f67edca35829f252 --json` returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation 0, protocol revision 1. No spawn reconciliation or browser replay was needed.
