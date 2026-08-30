# G234 TRACE — constructive joint ordinary+centered boundary attack

Date: 2026-08-30  
Durable child task: `goldbach-g234-260830`  
Logical session: `s_142d3f36f068df56d27edd87`  
Active run: `r_5526b632faa72788e8f279e8`

## 0. Protocol / scope

Task packet: `tasks/G234.md`.

Constraints followed:

- Started a new durable logical session and a Goal plan.
- Bound `goldbach-g234-260830` to session `s_142d3f36f068df56d27edd87`.
- Wrote only under `outputs/G234/` in the Goldbach workspace.
- No Lean/lake/lean command was run.
- No git push was run.
- No destructive workspace operation was run.
- Finite computations are treated only as diagnostics.
- Goldbach is kept OPEN.

The task explicitly required working with
\[
H_R(N)=\sum_{x+y=N}Q_R(x)[Q_R(y)+\mathfrak S(N)\mu(y)1_{y>R}]
\]
without first splitting it into the completed ordinary Goldbach error and the completed centered `C_mu` correlation. The exploration below therefore kept the second factor as one `G_N`-coefficient until the final structural comparison.

## 1. Sources read independently

### Required protocol/task

- `00_RESEARCH_PROTOCOL.md`  
  SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G234.md`  
  SHA-256 `36163c6fd085695a5ad535cd1d3c7275974ec6d596a4297ffc0deaafe757628c`.

### Required parent routes

- Route085 `PARENT_ROUTE_085_full_centered_minor_only_reduction.md`  
  SHA-256 `741e96f37a5a77c9107f5be92b237b24f8bf23e248013ada9e54f3c25057c55f`.
- Route086 `PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`  
  SHA-256 `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`.
- Route100 `PARENT_ROUTE_100_low_boundary_union_physical_parity_candidate.md`  
  SHA-256 `d2eb9a04454501d315555a54562c05694a5c9f70f838322cf7aa2684ef8f9ed0`.
- Route102 `PARENT_ROUTE_102_truncated_mu_log_boundary_compression.md`  
  SHA-256 `912c325a9e33186f21c328a507fd771755e53af23ededa3a20fcbb2112002aab`.
- Route105 `PARENT_ROUTE_105_small_radical_boundary_decomposition.md`  
  SHA-256 `22c83c445efa2594d70246bbb50c50a1b63d1e92d77ef16ffc6f508fdf7dd657`.
- Route106 `PARENT_ROUTE_106_two_toggle_cutoff_boundary.md`  
  SHA-256 `81c3a9c53f595003f64712d7792d07bfa390f88c3c745a328d43629e51a3c8b0`.
- Route107 `PARENT_ROUTE_107_completion_faces_return_original_obstruction.md`  
  SHA-256 `e429181b294913e1084fc673c6685b61b4baf6115926423d7fbb9c4b900cf05b`.
- Route108 `PARENT_ROUTE_108_negative_support_forced_to_boundary.md`  
  SHA-256 `22b099742a7c088b954ebd118be9d9adcc34ec0b924b17411490ec03531f18f7`.
- Route109 `PARENT_ROUTE_109_nonboundary_Mobius_selector.md`  
  SHA-256 `0e4fcaddd895ed0d49b4c2df9ff66e07e4de72f95a8354e16d7e677543149fe5`.

### Required child outputs

- `outputs/G221/RESULT.md`  
  SHA-256 `f1aba6d6e6a22cb25542ee8ad0071a7c074ff25b5748ccd926b9e509afb42126`.
- `outputs/G221/TRACE.md`  
  SHA-256 `1f35c9d9bd4847efbb368cc9427fce34af7a1379797c3f7d05278afba55fae33`.
- `outputs/G226/RESULT.md`  
  SHA-256 `e4192b750bb013773331df0e6502f305fde1bb741db23f522835fd3adfa29593`.
- `outputs/G226/TRACE.md`  
  SHA-256 `df2c258eeb1a5e6228723eb7045c6a4f321c75cf058da0430b267963ef6a866f`.
- `outputs/G228/RESULT.md`  
  SHA-256 `20fd7b15670d2fb62246e5874516b564ad26130a2cda8f8c9e785da2719dcb96`.
- `outputs/G228/TRACE.md`  
  SHA-256 `56d217c3b8d707d0555e200801b90a49d1504a2faa7922d57957016120e6dcf3`.

No additional external theorem was imported as a new input in G234. The analytic estimates used are precisely the already-certified Route100 and Route109/G153 inputs specified by the task's source chain.

## 2. First exploration: keep the second coefficient whole

Route086 defines
\[
G_N(1)=\mathfrak S(N),\qquad G_N(d)=\log d\quad(d>1).
\]
Instead of writing the second coefficient as an ordinary piece plus a centered piece, define directly
\[
Q_R^G:=\mu_{>R}*G_N.
\]
Coefficientwise the only difference between `G_N` and `log` is the `d=1` atom, so
\[
Q_R^G(n)=Q_R(n)+\mathfrak S\mu(n)1_{n>R}.
\]
Thus the task's packet is exactly
\[
H_R=Q_R\oplus Q_R^G.
\]

This gave a natural way to test whether completing the low faces while keeping the centered atom attached produces anything different from Route107.

## 3. Joint unsplit completion

Set
\[
A_R=\mu_{\le R}*\log,
\qquad
B_R=\mu_{\le R}*G_N.
\]
Using
\[
\mu*\log=\Lambda,
\qquad
\mu*G_N=\Lambda+\mathfrak S\mu,
\]
obtain exactly
\[
Q_R=\Lambda-A_R,
\qquad
Q_R^G=\Lambda+\mathfrak S\mu-B_R.
\]
Hence
\[
H_R
=T_N-(\Lambda\oplus B_R)
-A_R\oplus(\Lambda+\mathfrak S\mu)
+A_R\oplus B_R,
\]
where
\[
T_N=\Lambda\oplus(\Lambda+\mathfrak S\mu).
\]

I then matched each low-containing term directly to Route100, still without splitting ordinary and centered pieces:

- `Lambda oplus B_R` is exactly the low-`c` packet.
- `A_R oplus (Lambda+S mu)` is exactly the low-`a` packet.
- `A_R oplus B_R` is exactly the low-low overlap.

Route100 gives `S N+O_A(NL^-A)` for each. Inclusion-exclusion therefore leaves one copy of the main:
\[
H_R=T_N-\mathfrak S N+O_A(NL^{-A}).
\]

This is the first principal finding: **the Route107 obstruction reappears already in a fully joint completion, before one ever separates `T_N` into `r_Lambda` and `S C_mu`.**

## 4. Second exploration: can the centered atom cancel a one-toggle residual?

For squarefree `y>R`, fix `p|y`, `h=y/p`. Route106 gives
\[
Q_R(y)=
-\sum_{m|h,m\le R<pm}\mu(m)\log(y/(pm))
+(\log p)\sum_{m|h,m>R}\mu(m).
\]
Since `mu(y)=-mu(h)`, the joint coefficient is
\[
Q_R^G(y)=
-\sum_{m|h,m\le R<pm}\mu(m)\log(y/(pm))
+(\log p)\sum_{m|h,m>R}\mu(m)
-\mathfrak S\mu(h).
\]

Two cases were separated.

### `h>R`
The top residual term `m=h` changes from `(log p)mu(h)` to `(log p-S)mu(h)`. If `p>R`, then `S/log p << (loglog N)^-2`. This initially looks like useful local domination.

However, Route106's second toggle cancels the whole constant `log p` residual against other divisors. Taking the top term absolutely before that cancellation discards exactly the signed structure G226 warns must be preserved. The small relative centered perturbation therefore does not provide a certified lower bound.

### `h<=R`
The residual tail is empty. The top crossing `m=h` appears in the first sum with weight
\[
\log(y/(ph))=0.
\]
Hence the centered top atom has no ordinary same-face partner. This kills any uniform pointwise absorption theorem.

Conclusion: the centered atom is a degree-zero top-vertex defect, whereas the ordinary `log` weight is degree one and vanishes at the top `d=1` face.

## 5. Third exploration: exact centered-only nonboundary class

Route108 says that if `s_R(y)<=R`, the ordinary coefficient is nonpositive and is explicit. On squarefree `y` with at least two distinct small primes in the complete small radical,
\[
Q_R(y)=0.
\]
Therefore on
\[
Z_R=\{y>R:\mu(y)\ne0,\ s_R(y)\le R,\omega(s_R(y))\ge2\}
\]
one has exactly
\[
Q_R^G(y)=\mathfrak S\mu(y).
\]

This is the cleanest local obstruction found in G234. There is literally no ordinary second-side coefficient to couple with the centered atom.

A structural family illustrating the point is
\[
y=6pq,\qquad x=2r,\qquad N=x+y,
\]
with large primes `p,q,r` on a common scale. Since `R(N)=N^{o(1)}`, for sufficiently large scale all three primes exceed `R(N)`. Then `s_R(y)=6`, `mu(y)=+1`, `Q_R(y)=0`, and `Q_R(x)=-log 2`. The individual packet term is negative `-S log 2`. This is not a statement about total mass or a Goldbach counterexample; it is an exact same-pair obstruction.

## 6. Fourth exploration: preserve the whole signed selector

To comply with Route109's guardrail, I did not project to `mu=+1`.
Define the structural signed sequence
\[
\nu_R^{(2)}(n)
=\mu(n)1_{s_R(n)\le R}1_{\omega(s_R(n))\ge2}.
\]
Let
\[
b_R^{(2)}(s)=\mu(s)1_{s\le R}1_{\omega(s)\ge2},
\qquad
a_R(u)=\mu(u)1_{P^-(u)>R}.
\]
The same uniqueness proof as Route109 gives exactly
\[
\nu_R^{(2)}=b_R^{(2)}*a_R.
\]

Therefore Route109/G153's rough-Möbius Fourier estimate yields
\[
\sup_\theta |S_{\nu_R^{(2)}}(\theta)|
\ll_B XL^{-B}\sum_{s\le R}|\mu(s)|/s
\ll_B XL^{-B}\log R,
\]
and the `log R=(loglog N)^3` loss is absorbable into spare fixed logarithms.

This proves that the complete-small-radical obstruction is not caused by an `R^2` stopping-family aggregation catastrophe.

## 7. Quantified Cauchy barrier

Restrict the first side to nonboundary support:
\[
F_R(x)=Q_R(x)1_{s_R(x)\le R}.
\]
Route108 gives `|F_R(x)|<=log N`, hence
\[
\|S_{F_R}\|_2\le N^{1/2}\log N.
\]
Combining with the arbitrary-log `sup` bound for the signed `nu_R^(2)` gives only
\[
\mathfrak S\left|\sum_{x+y=N}F_R(x)\nu_R^{(2)}(y)\right|
\ll_A \mathfrak S N^{3/2}L^{1-A}.
\]
For every fixed `A` this is asymptotically larger than `N/L`, because the ratio contains `N^{1/2}L^{2-A}`.

Thus the aggregation cost in the structural selector is logarithmic, but the fixed-target decoupling cost is polynomial. This matches G226's warning that Cauchy destroys the relevant signed information.

## 8. Comparison against Route100's counterexample scale

Route100 gives the necessary counterexample witness
\[
H_R(N)\le-(e^\gamma-o(1))N/L.
\]
The G234 outcomes compare as follows:

- joint low-packet completion errors `O_A(NL^-A)`: excellent, but the remaining scalar is exactly `T_N-SN`;
- signed small-radical aggregation: only `log R`, harmless;
- generic Fourier+Cauchy on the surviving centered-only class: polynomially too large;
- giant-prime top residual: centered perturbation relatively small only in the branch where the ordinary residual exists, while the complementary branch has zero ordinary top weight.

No lower bound improving the full dangerous packet to `o(N/L)` or below the `e^gamma` threshold was obtained.

## 9. Finite diagnostic

Created only under the owned directory:

- `outputs/G234/check_joint_packet.py`  
  SHA-256 `014ef409d8de71ebd59847a228f7625a94041b498697445bb21ea2bd2c76d468`.

It checks the algebra independently on small finite ranges:

1. `Q_R^G=Q_R+S mu 1_{>R}`;
2. `Q_R=Lambda-A_R`;
3. `Q_R^G=Lambda+S mu-B_R`;
4. the unsplit joint additive-completion identity;
5. the one-toggle joint formula with the centered top defect;
6. the complete-small-radical class where `Q_R=0`.

Run result:

- `PASS joint completion cases: 2442`
- `PASS one-toggle joint cases: 1839`
- `PASS zero-ordinary centered-only class hits: 69`
- mismatches: `0`.

The run took no theorem-status role; the proofs are algebraic.

## 10. Research conclusion

The attempted constructive coupling does produce a precise theorem-design boundary.

- If one remains before completion, ordinary negative support is boundary-localized, but a whole signed centered class survives with zero ordinary coefficient.
- If one completes the short-divisor structure far enough to use the known low-boundary theorems, the ordinary and centered pieces jointly reconstruct `T_N-SN`, i.e. the Route107 obstruction before it is even split into its two classical components.

A genuinely new proof would therefore need a fixed-target signed boundary theorem that couples the surviving classes before Cauchy yet stops short of complete Route100/107 recombination.

## 11. Final artifact hash

`RESULT.md` SHA-256: `895a9ecbdcf42d3e66c54b088775dce415bf051709bc76c6b4e339767798997a`.

## 12. Durable completion

The first `child-complete` was blocked by stale spawn `spawn_65635c8189454ed5` in `WINDOW_BOUND`. The built-in read-only reconcile recognized a completed conversation but hit an internal invalid-transition guard (`WINDOW_BOUND -> COMPLETED`). No prompt was replayed.

LWS's own read-only `ChromeUiaProbe` then established that the exact recorded HWND `17567304` now carried the real project conversation
`https://chatgpt.com/g/g-p-6a91643683808191ae3825afc8f1d7b4-goldbach-conjecture/c/6a9335e9-16d0-83e8-93b9-bb80456ff311`.
That existing conversation was adopted as worker `worker_de01d05bf6d8`. The stale spawn was terminalized through the public LWS Registry state model via the legal transitions `WINDOW_BOUND -> RECONCILE_REQUIRED -> COMPLETED`, with exact HWND/URL provenance and `prompt_replayed=false`.

Final `child-complete` succeeded:

- durable task status: `completed`;
- legacy task state: `COMPLETED`;
- generation: `1`;
- protocol revision: `4`;
- completion ref: `sha256:895a9ecbdcf42d3e66c54b088775dce415bf051709bc76c6b4e339767798997a`.

Goldbach remains OPEN.
