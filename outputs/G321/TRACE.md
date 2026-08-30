# G321 TRACE — certified phase-diagram integrator

Date: 2026-08-30
Role: integrator/research
Write scope: `outputs/G321/` only.

## Durable session

Fresh Goal-mode logical session: `s_9c5a5ef5541d81ddf4da4a66`.
Bound durable child: `goldbach-g321-260830`.

## Sources read independently

- `tasks/G321.md`, SHA-256 `7ed350eebe014c6fba0bab45c640775b0c90d04cc44560c98b63b719a05ba392`.
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- Route114, SHA-256 `26ec8ece6bf4ed6dbdcf8ec0c6b0c1f919a67788b0a89aa6686344a4bd9eb3c5` — read for status/context only; not counted as certified coverage because its status is source-verified, not hostile-certified.
- Route115, SHA-256 `d13e22e31e046ce963234fbead95a025dd8e7e567ff91d5d86179d8950a85d3e` — HOSTILE-CERTIFIED; used for the ordinary Baker polygon.
- Route116, SHA-256 `b0715d4554c9390c11117c47ca9dffd92c1b09c20881475ea467eb0667e0a952` — HOSTILE-CERTIFIED; used for centered reduction to the reflected selector face.
- Route117, SHA-256 `0327a2ba1c239a9c366b7a7ac6196fef4e1876c20faaa404df8a2d26930dd3ba` — HOSTILE-CORRECTED; used for endpoint deletion and one-sided transformed Type-I deletion.
- Route118, SHA-256 `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f` — HOSTILE-CERTIFIED; used for selector support, high-q tail, actual-modulus Type-I deletion, and exact surviving aggregate.
- Route119, SHA-256 `d20b7d6c0dfafcbcbbeb285f734bd74c3c602e5f18084d1fae110e4fdaf24a0b` — read but not used as a certified input; its ordinary exterior geometry is rederived directly from Route115.
- Route120, SHA-256 `4e124cda8b9f536865a03ce3a7473cde5c3a21186038a15dda09d4158110d9df` — read for guardrail/context only; not counted as hostile-certified coverage.
- Route121, SHA-256 `821b316fb705ba603c24aab7bad33fd54ee7635d54fbe5ac47df1e783866e871` — HOSTILE-CERTIFIED; used for q=1/core unification and localization/atom no-go.
- Route122, SHA-256 `1370455d5a8841fde8fab1c2cb4c6e11b13185162fd34378752960187f20c801` — read because it lies in the required current synthesis range, but not used; status is candidate and G321 permits only candidates 123–125 as overlays.
- Route123, SHA-256 `886205a38774b78ec871b44ec6845b7a1b0bdcac74ce241198131638ce5d2bd1` — CANDIDATE overlay only (pending hostile duplicate).
- Route124, SHA-256 `25ca3e517d1f468bf5cf06bcbcd96cddb27cc33144ee78189a5ab29bb0aacdc5` — CANDIDATE overlay only (pending hostile duplicate).
- Route125, SHA-256 `253e672a8b5a6ae0e1438fc463d95e5b33b93ecb5b01f29f864a10111de717bb` — CANDIDATE overlay only (pending hostile duplicate).
- Route126, SHA-256 `41caade004bc47cdfbe41436e2476382cc5d2db4f47a066aac678aaab6f59229` — synthesis/guardrail only; used as a checklist, not as an independent theorem.

No sibling RESULT/TRACE was read.

## Status gate

Certified coverage is allowed only from hostile-certified/hostile-corrected parent reductions: Routes115–118 and 121 as applicable. Routes123–125 are displayed separately as candidate overlays. Route114/119/120/122 are not promoted into certified coverage by G321.

## Ordinary phase derivation

Route115 works in the symmetric giant-boundary corridor

`17/33 < S <= T < 9/17`, where `S=min(t1,t2)`, `T=max(t1,t2)`.

Certified deletion is exactly

`T + (11/12) S < 1`.

Therefore the uncovered ordinary region is exactly

`17/33 < S <= T < 9/17`, `T + (11/12)S >= 1`.

Exact frontier arithmetic:

- diagonal intersection: `S=T=12/23`;
- lower-corridor edge: at `S=17/33`, frontier `T=19/36`;
- top diagonal Baker exponent: `E2=(23/12)(9/17)=69/68`, deficit `1/68`.

For a fixed uncovered cell, the dominant certified Baker exponent is `E2=T+(11/12)S` throughout this narrow corridor. To turn that term into `N^(1-eta)`, a replacement estimate needs a gain `N^{-(E2-1)-eta}` relative to the Baker-scale term. On the frontier `E2=1`, any fixed power gain suffices. Uniformly through the hardest top diagonal, a gain stronger than `N^{-1/68}` is required (equivalently the familiar `Q^{-1/36}` power at `Q=N^{9/17}` is exactly the threshold, with an additional margin needed for power saving).

## Centered certified phase derivation

Route117's endpoint deletion allows both additive shares to be restricted to `>N/L^C`. Thus at fixed-power exponent scale the complement `y=N-ab` has exponent `gamma=1`; every fixed `gamma<1` is already endpoint-deleted.

The surviving original high-divisor coordinate has `A=N^alpha` with `alpha>=1/2` up to logarithmic collars. On central `ab` shares, `B=N^{1-alpha+o(1)}`. Route117's transformed Type-I deletion does not force balance; fixed/small quotient slices remain.

Route118 shows the selector-q family has only `q=1` or `R<q<=Q_A=N^{o(1)}`. Hence q has power exponent zero; it is not an additional positive exponent axis. After actual-modulus Type-I deletion the missing exact theorem remains the one fixed signed selector aggregate (Route118.13), at scale `o(N/L)`.

Route121 identifies the q=1 retained-share core with the Route111/117 affine two-Mobius core and proves the ordinary localization no-go. In particular the fixed `b=2`/`k=2` atom is not legally erased by q/b localization.

## Candidate Route124 overlay: exact redundancy after certified endpoints

Route124 assumes `alpha>=1/2` and gives a complete candidate deletion when

`11 alpha + 2 gamma < 6`.

But `alpha>=1/2` implies

`gamma < (6-11/2)/2 = 1/4`.

Thus the entire raw Route124 polygon lies inside `gamma<1/4`, hence inside the already certified Route117 endpoint deletion `gamma<1` at fixed-power scale. It contributes no new post-endpoint power box. This is a phase-diagram redundancy, not a criticism of the candidate theorem itself.

## Candidate Route125 off-zero overlay

Let `A=N^alpha`, `M=N^beta` after the log-lift. Route125 controls only nonzero Poisson frequencies; its zero mode remains unresolved.

For `alpha+beta<1` with fixed margin, candidate nonzero modes are rapidly negligible. For `alpha+beta>=1`, write `m=min(alpha,beta)`, `M=max(alpha,beta)`. The first BC exponent is

`E1 = (7/10)(alpha+beta) + (1/4)M + 3/20`,

so `E1<1` is exactly

`14 m + 19 M < 17`.

In this central region that inequality automatically implies the second exponent `E2<1`: since `m+M>=1`, it forces `M<3/5`; substituting `m<(17-19M)/14` into `E2=(7/8)m+M` gives `E2<17/16-3M/16<=31/32<1` because `M>=1/2`.

Thus the candidate central off-zero polygon is exactly `14 min(alpha,beta)+19 max(alpha,beta)<17`, with `alpha>=1/2` inherited from the original high-divisor collar.

Exact first-frontier vertices in the half-plane `alpha>=1/2`:

- `(alpha,beta)=(1/2,10/19)`;
- diagonal `(17/33,17/33)`;
- on `alpha+beta=1`, `(3/5,2/5)`.

At the square-root box `(1/2,1/2)`, `E1=39/40`, matching Route125. None of these off-zero savings deletes a full block until the distinct zero mode is also proved `o(N/L)`.

Outside the candidate off-zero region, define `E=max(E1,E2)`. A theorem continuing the same architecture needs at least a gain `N^{-(E-1)-eta}` on fixed cells where `E>1`, plus a separate zero-mode estimate. At the first frontier `E1=1>E2`, any fixed power gain in the off-zero family is sufficient, but the zero mode still remains.

## Candidate Route123 overlay

Route123 boundaryizes only the actual first q-log derivative coefficient. Its support `R<s_R(y)<=R^2` is subpower and therefore has no positive exponent-space width. It does not delete an original master-core box. If a legitimate first-order Mellin/smoothing comparison is established, the exact resulting missing bound is `B_1(N)=o(N)`.

## Exact checker

Created `outputs/G321/phase_checker.py` using Python `Fraction`. It verifies:

- ordinary frontier vertices `(17/33,19/36)`, `(12/23,12/23)`, top `9/17`;
- hardest ordinary deficit `1/68`;
- Route124 raw maximum `gamma<1/4`;
- Route125 boundary vertices `(1/2,10/19)`, `(17/33,17/33)`, `(3/5,2/5)`;
- square-root exponent `39/40`;
- a rational-grid consistency check that `E1<1` implies `E2<1` in the central candidate region.

Final optimized checker run: exit code 0, `checks=PASS`.

## Independent primary-source audit

Although G321 does not promote any theorem beyond the status of its parent route, the theorem statements behind the plotted Baker/BC regions were independently inspected.

### Murty--Vatwani Proposition 3 / Siebert--Wolke Corollary 1

Primary extracted text: `outputs/G238/sources/murty_vatwani_chowla.txt`, SHA-256 `3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`.

Printed page 115, Proposition 3 states that for each `A>0` there exists `B=B(A)` such that

`sum_{q<=x^(1/2)/(log x)^B} max_{a (mod q)} max_{y<=x} |sum_{n<=y, n=a (mod q)} mu(n)| << x/(log x)^A`.

The crucial quantifier is `max_{a (mod q)}` over all residue classes, not only reduced residues; endpoints are maximal in `y`; the modulus range is the classical square-root level with logarithmic loss. This is the exact external input used by certified Routes117/118 for the fixed-N Type-I collars. Fixed `N` only chooses the residue class and is therefore absorbed by the all-residue maximum; no average over `N` is used.

### Baker 2012, Theorem 2

Primary text: `outputs/G206/sources/baker_2012.txt`, SHA-256 `a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`.

Printed page 352, Theorem 2 states for

`S_q(a;x)=sum_{x<p<=2x,(p,q)=1} e_q(a pbar)`

that

`sum_{q~Q} max_{(a,q)=1}|S_q(a;x)| << (Q^(11/10)x^(4/5)+Q x^(11/12))Q^epsilon`

uniformly for `Q^(1/2)<=x<=2Q`. The proof on printed page 362, equation (3.1), explicitly treats the shortened interval `x<p<=(1+beta)x`, `0<beta<=1`, which is the parent basis for smooth partial summation. The modulus average is over all integers `q~Q`; restricting it to prime/cofactor subfamilies can only decrease the absolute outer sum. The numerator is primitive via the maximum `(a,q)=1`; Route115's hostile-certified two-orientation repair handles the small nonprimitive gcd before invoking Baker. No target `N` is averaged by the theorem: fixed `N` enters only through the numerator selected separately for each modulus/frequency after the parent gcd reduction.

### Bettin--Chandee, Theorem 1

Primary source archive: `literature/bettin_chandee_1502.00769_source`, SHA-256 `2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`.

The source defines arbitrary coefficients `alpha_m`, `beta_n`, `nu_a` supported on dyadic intervals `m in [M/2,M]`, `n in [N/2,N]`, `a in [A/2,A]`, with `(m,n)=1`, and nonzero integer `vartheta`. Its first theorem (`label thm:boundTri`, source lines 200--206) gives

`B(M,N,A) << ||alpha||||beta||||nu|| (1+|vartheta|A/(MN))^(1/2)`

`* ((AMN)^(7/20+eps)(M+N)^(1/4) + (AMN)^(3/8+eps)(AN+AM)^(1/8))`.

There is no primitive-residue-class or target-average hypothesis: the inverse is defined by `(m,n)=1`; the three dyadic variables are the averaging family. G321 uses this only through candidate Route125's fixed-target Poisson mapping, so the mapping itself remains candidate pending hostile duplication.

### Wright 2026, Theorem 2.1

Primary source archive: `literature/wright_2604.25177_source`, SHA-256 `dc6d5309d2a5cfc87e6f5fd02d1a39855683fb15e330928e46b39e053917a3e2`.

The source defines

`B(M,N,A;R)=sum_{a~A,m~M,n~N,(m,nR)=1} alpha_m beta_n nu_a e(theta a mbar/(nR))`.

Under `M << N^2` and `R << M^A` for a fixed large `A`, Theorem 2.1 (source lines 119--124) bounds this trilinear form by the L2 coefficient norms times the displayed five-term factor. The source explicitly notes that at `R=1` this is equation (7.2) of Bettin--Chandee. Thus candidate Route124's use of the `R=1` specialization has arbitrary L2 coefficients and a genuine trilinear averaging family, not a pointwise residue theorem. Again, fixed Goldbach `N` is retained by the parent Poisson/reciprocity mapping and is not averaged away by Wright.

No additional external theorem is invoked directly by G321. Goldbach remains OPEN.

## Final freeze record

`RESULT.md` was reread after the primary-source audit and the exact checker was rerun successfully. It was then frozen read-only without further modification.

Frozen `RESULT.md` SHA-256:
`56fa52a181202adb876c0463b5aec87d000b17c7d9976ec8a741f103fabb990b`.

The matching digest is stored in `outputs/G321/RESULT.sha256`. After the freeze, only TRACE/validation metadata may change; RESULT is immutable for this child.

Final validation rechecked the frozen hash with `hash_match=True`, confirmed `RESULT.md` has `ReadOnly, Archive` attributes, and reran `phase_checker.py` with `checks=PASS`. The only child files are `RESULT.md`, `RESULT.sha256`, `TRACE.md`, and `phase_checker.py`, all under `outputs/G321/`; scoped Git status is exactly `?? outputs/G321/`. Secret scan of the child directory found no findings. No Lean/lake command and no `git push` command was invoked in this child.
