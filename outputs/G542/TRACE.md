# G542 TRACE — blind hostile duplicate of the two-split MPSSh U1 component

Date: 2026-08-31

## 0. Session, task, and infrastructure discipline

A fresh Local Shell MCP logical session was started:

- session: `s_9538bcc25432868c51030c15`;
- Goal plan: `533b374b903f4ecf8b8e8bb0802d5185`.

Before `tasks/G542.md` had been decoded/read, two legacy Python-LWS bind attempts were made in the separate LWS repository:

1. `goldbach-g542-260830`;
2. `goldbach-g542-260831`.

Both returned `unknown child dispatch`; neither wrote any Goldbach-workspace file.

The task packet then supplied a new infrastructure override:

> Git/Python are under repair: do not invoke git, python, or the Python LWS CLI. Use PowerShell Get-FileHash for RESULT.sha256, freeze RESULT read-only, and record deferred registry completion in TRACE rather than blocking the mathematics.

From that point onward G542 used no Git, no Python, and no Python LWS CLI. The mathematical work used Local Shell native file/shell operations and PowerShell/system executables only. Durable registry bind/completion is therefore **deferred by task instruction**; the Local Shell logical session/Goal plan itself remains the task carrier and will be closed normally.

No Lean/lake and no push were used.

## 1. Task and blindness fence

Task SHA-256:

`6b37502193dea92eaeaded0df1c7835134ad4c40e2d3623b0d83bc35fdc4f91b`

G542 asks for a blind hostile duplicate of G526's two-residual-split MPSSh component, with proposed strict polygon

\[
68\beta+30\rho<39.
\]

Before `PROVISIONAL.md` freeze, the task explicitly prohibited reading:

- G505;
- G510;
- G524;
- G525;
- G526;
- Route229;
- Route233;
- Route234;
- any synthesis derived from G526.

The fence was obeyed. Blind derivation used hostile-certified pre-MPSSh geometry Route200/213, older Route205/216 structural interfaces, and primary literature only. Route217 was read only as an older pre-G526 structural sanity check; no G526-derived synthesis was used.

`PROVISIONAL.md` was written and set read-only before any prohibited comparison. Frozen SHA-256:

`f471f028962f48ef095d9d52cc09a4aa87a3f1150785b7a99a304038cc2d68fb`.

Only after confirming `IsReadOnly=True` were G526, Route229 and Route234 opened.

## 2. Blind source ledger and hashes

Project sources:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G542 task: `6b37502193dea92eaeaded0df1c7835134ad4c40e2d3623b0d83bc35fdc4f91b`;
- Route200: `1fbd0769ca06719c90bb2ece11df13bf22e79a8cfcd215d562afc766c4ee929c`;
- Route213: `27d258e8bef74d3d51aee927c6ae5d85c900b9e50425516dbe3ee24e19cd3e20`;
- Route205: `3178364aef9fd62da2f2e5dba5c7b01dcb081b6bba441c4d52023b21c389a5d6`;
- Route216: `ce567854620653a601a4de4d9ae4c29ce1d6c6e6d75131f5c4256b19bebb1794`.

Primary literature cached under the child-owned directory:

- MPSSh decompressed primary TeX: `outputs/G542/sources/mpssh_primary.tex`, SHA-256 `f8538608572f63747b9a7216638d491f65ab8728119381abf9bdc70a2ff58fa0`;
- original arXiv gzip payload: `outputs/G542/sources/mpssh_2003.03493.tar.gz`, SHA-256 `08768ad9a5d0e3816939f03f58118280c27ee496e3261000755380481e640dff`;
- Ayyad--Cochrane--Zheng 1996 author-hosted PDF: `outputs/G542/sources/ayyad_cochrane_zheng_1996.pdf`, SHA-256 `a208233520373a89b64ae6c8f93b29276a284eaa8fb3e529ea6093374d72ea6a`.

Bibliography:

1. S. Macourt, G. Petridis, I. D. Shkredov, I. E. Shparlinski, *Bounds of Trilinear and Trinomial Exponential Sums*, SIAM J. Discrete Math. 34 (2020), arXiv:2003.03493.
2. A. Ayyad, T. Cochrane, Z. Zheng, *The Congruence x1 x2 = x3 x4 (mod p), the Equation x1 x2 = x3 x4, and Mean Values of Character Sums*, J. Number Theory 59 (1996), 398--413.

### Source-recovery note

The arXiv e-print endpoint returned a **single-file gzip**, not a tar archive. An initial `tar -xzf` interpretation created malformed empty extraction names inside `outputs/G542/sources/mpssh_src`. No file outside G542 was touched. The malformed child-owned directory was subsequently removed with Windows `rd /s /q`; the payload was correctly decompressed using PowerShell/.NET `GzipStream` to `mpssh_primary.tex`.

`pdftotext` did not extract useful text from the older ACZ PDF, so no OCR was attempted. The exact first-page theorem/abstract was independently visually checked from the primary PDF and agrees with the published box estimate used below.

## 3. Pre-MPSSh inherited geometry

Route200 supplies the hostile-certified residual-free balanced Type-III obstruction:

\[
Q=N^{1/2},\qquad P=N^\beta,\qquad \frac9{16}<\beta<\frac7{12},
\]

with balanced variables

\[
d,\ell,k\asymp T:=P^{1/3}=N^{\beta/3+o(1)}
\]

and reciprocal phase of the form

\[
e_q(K\overline{d\ell k}).
\]

The amount missing after the old binary treatment is

\[
\boxed{\Delta_{200}(\beta)=\frac{16\beta-9}{24}}.
\]

Route205/213 reduce the strict structural core to

\[
q=pr\asymp N^{1/2},
\qquad p\text{ prime},
\qquad r=N^{\rho+o(1)},
\]

with

\[
p=N^{1/2-\rho+o(1)},
\qquad 0\le\rho\le\lambda:=2\beta-1.
\]

Route216 emphasizes that this structural core is separate from factorization transition/equality collars. G542 never folds those collars into the current component.

## 4. Exact primary MPSSh interface

The primary TeX defines the unary-weight sum

\[
S(\mathcal X,\mathcal Y,\mathcal Z;\alpha,\beta,\gamma)
=\sum_{x,y,z}\alpha_x\beta_y\gamma_z e_p(xyz),
\]

with all three unary coefficients bounded by one.

It also defines the pairwise-weight sum

\[
T(\mathcal X,\mathcal Y,\mathcal Z;\rho,\sigma,\tau)
=\sum_{x,y,z}\rho_{x,y}\sigma_{x,z}\tau_{y,z}e_p(xyz),
\]

with arbitrary bounded pair coefficients.

Theorem 6.1 gives:

\[
\boxed{
S\lesssim
p^{1/4}X^{3/4}Y^{21/26}Z^{1/2}E^\times(\mathcal Z)^{1/8}
}
\]

under only

\[
Y\le p^{1/2},
\]

and

\[
\boxed{
T\lesssim
p^{1/8}X^{7/8}Y^{47/52}Z^{47/52}+XYZ^{3/4}
}
\]

under

\[
Y,Z\le p^{1/2}.
\]

The paper defines `A lesssim B` as `A <= p^{o(1)} B`. There is no hidden ordering hypothesis such as `X>=Y>=Z` in the theorem statement.

This pairwise part is important for the hostile minimality audit: one residual split is not automatically illegal.

## 5. CRT algebra and exact split count

On primitive support `(d ell k,pr)=1`, `(p,r)=1`, CRT gives

\[
\boxed{
e_{pr}(K\overline{d\ell k})
=
e_p\!\left(K\overline r\,\overline d\,\overline\ell\,\overline k\right)
 e_r\!\left(K\overline p\,\overline d\,\overline\ell\,\overline k\right).
}
\tag{5.1}
\]

Split exactly two variables modulo the full residual, say

\[
d=a+rx,\qquad \ell=b+ry,
\qquad (ab,r)=1,
\]

and leave `k` unsplit. The residual factor becomes

\[
\boxed{
e_r(C_{a,b}\overline k),
\qquad C_{a,b}=K\overline p\,\overline a\,\overline b\pmod r,
}
\tag{5.2}
\]

which is unary in `k` and may be absorbed into the existing `k` coefficient.

Modulo `p`, with `c_a=a\bar r` and `c_b=b\bar r`,

\[
d\equiv r(x+c_a),\qquad \ell\equiv r(y+c_b),
\]

so the giant-prime phase is

\[
\boxed{
e_p\!\left(K\overline r^{\,3}
\overline{(x+c_a)(y+c_b)k}ight).
}
\tag{5.3}
\]

Thus it is literally an MPSSh prime-field product phase on inverse sets.

Split-count audit:

- zero splits: residual phase is three-variable;
- one split: residual phase remains pairwise in the two unsplit variables;
- two splits: residual phase is unary, exactly the `S` interface;
- three splits: residual phase is constant, but one shortening is analytically unnecessary.

Therefore

\[
\boxed{
\text{two splits are minimal for the unary/separable MPSSh }S\text{ interface.}
}
\]

But the stronger literal claim “two splits are minimal for all MPSSh theorem legality” is false: after one split the residual factor is a legal bounded pair coefficient for the printed `T` theorem. This nuance was found blind and later matches G526 exactly.

## 6. The one-long/two-short sets

Each original balanced block has length

\[
T=N^{\beta/3+o(1)}.
\]

After one residue split modulo `r=N^{rho+o(1)}`, a block has actual length `U_a` with typical size

\[
U=T/r=N^{\beta/3-\rho+o(1)}.
\]

After exactly two splits the theorem-facing cardinality multiset is

\[
\boxed{\{T,U,U\}.}
\]

The maps to prime-field inverse sets are injective. In the final polygon `T<p` by a fixed power, and `p` is coprime to `r`; hence two distinct integers in one localized block cannot collapse to the same nonzero field element.

## 7. Multiplicative energy of translated inverse intervals

For a split variable `d=a+rm`, modulo `p`:

\[
\bar d=\bar r\,(m+a\bar r)^{-1}.
\]

The theorem set is therefore a nonzero scalar multiple of the inverse of an arbitrary translated interval.

ACZ's primary box theorem gives for four intervals of lengths `B_i` an error

\[
O\!\left((B_1B_2B_3B_4)^{1/2}\log^2p\right)
\]

around the expected number of solutions to

\[
x_1x_2\equiv x_3x_4\pmod p.
\]

Taking all four intervals equal of length `U` yields

\[
E^\times(I)
\ll \frac{U^4}{p}+U^2\log^2p.
\tag{7.1}
\]

Multiplicative energy is exactly invariant under inversion and nonzero dilation, hence the same estimate applies to the split inverse set.

If `U<=sqrt(p)` then

\[
\boxed{E^\times(I^{-1})\ll U^{2+o(1)}.}
\tag{7.2}
\]

This is a primary-source energy input, not an analogy with intervals.

## 8. Exhaustive unary MPSSh assignment audit

With (7.2), the `S` theorem becomes

\[
S\lesssim p^{1/4}X^{3/4}Y^{21/26}Z^{3/4}.
\tag{8.1}
\]

The effective set exponents are

\[
\frac34,\qquad \frac{21}{26},\qquad \frac34,
\]

summing to

\[
\frac{30}{13}.
\]

There are three inequivalent positions for the unique long set.

### A. Long X, short Y and Z

\[
(X,Y,Z)=(T,U,U).
\]

For actual residue-block sizes, concavity gives

\[
\sum_aU_a^{21/26}\le r^{5/26}T^{21/26},
\qquad
\sum_bU_b^{3/4}\le r^{1/4}T^{3/4}.
\]

Hence exact restoration of both split residue families costs

\[
\boxed{r^{5/26+1/4}=r^{23/52}},
\]

not `r^2`, and

\[
\boxed{
B_A\lesssim p^{1/4}T^{30/13}r^{23/52}.
}
\tag{8.2}
\]

### B. Long Y, short X and Z

Both split variables occupy exponent `3/4` roles, so restoration costs

\[
r^{1/4+1/4}=r^{1/2}.
\]

Thus

\[
B_B\lesssim p^{1/4}T^{30/13}r^{1/2},
\]

and after Route200 this gives the strictly smaller region

\[
68\beta+39\rho<39.
\]

It also puts the long set in the theorem-restricted `Y` slot.

### C. Long Z, short X and Y

The fractional restoration again costs

\[
r^{1/4+5/26}=r^{23/52},
\]

so the power ledger ties A. It additionally requires the long energy slot to satisfy `T<=sqrt(p)` in order to use the nearly diagonal ACZ energy branch. This is true in the final polygon but makes A the cleanest theorem orientation.

No unary assignment improves A/C.

## 9. Theorem side conditions

For optimal orientation A,

\[
Y=Z=U=T/r.
\]

MPSSh's `Y<=sqrt(p)` and the energy simplification both require

\[
\frac\beta3-\rho\le\frac14-\frac\rho2
\iff 4\beta-6\rho\le3.
\]

This is automatic throughout the eventual polygon. The PowerShell exact checker also verifies the stronger tied-orientation-C condition

\[
4\beta+6\rho\le3.
\]

There is no hidden `X` upper restriction in Theorem 6.1 beyond being a set in `F_p`; injectivity and `T<p` hold with fixed power margin.

## 10. Exact exponent and Route200 deficit restoration

From (8.2):

\[
\begin{aligned}
\log_N B_A
&=\frac14\left(\frac12-\rho\right)
 +\frac{30}{13}\frac\beta3
 +\frac{23}{52}\rho+o(1)\\
&=\frac18+\frac{10\beta}{13}+\frac{5\rho}{26}+o(1).
\end{aligned}
\]

Relative to the trivial balanced volume `T^3=N^beta`, the theorem factor is

\[
\boxed{
N^{1/8-3\beta/13+5\rho/26+o(1)}.
}
\tag{10.1}
\]

Equivalently, the positive local saving is

\[
\delta_{\rm MPSSh}
=\frac{24\beta-13-20\rho}{104}.
\]

The full inherited Route200 deficit is

\[
\Delta_{200}=\frac{16\beta-9}{24}.
\]

Adding the relative exponent (10.1) to that deficit gives

\[
\boxed{
\frac{-39+68\beta+30\rho}{156}.
}
\tag{10.2}
\]

Therefore a strict fixed power survives exactly when

\[
\boxed{68\beta+30\rho<39.}
\tag{10.3}
\]

Inside the physical strip this is

\[
\boxed{
\frac9{16}<\beta<\frac{39}{68},
\qquad
0\le\rho<\frac{39-68\beta}{30}.
}
\tag{10.4}
\]

The structural ceiling `rho<=2beta-1` is always weaker because its intersection with the new line is at `beta=69/128<9/16`.

Boundary checks:

- at `beta=9/16`, formal `rho<1/40`;
- at `rho=0`, right endpoint `beta<39/68`;
- equality is not claimed because MPSSh loses `p^{o(1)}` and all restoration is required with fixed strict margin.

## 11. One-split pairwise theorem comparator

One split is source-legal for MPSSh `T`, because the residual factor is an arbitrary bounded pair coefficient. The best relevant one-split assignment may be written

\[
(X,Y,Z)=(T,T/r,T)
\]

(up to symmetric exchange of `Y,Z`). Its first MPSSh term yields the deletion inequality

\[
350\beta-18\rho<195,
\]

while the mandatory long-set condition `Y,Z<=sqrt(p)` yields

\[
\rho\le\frac12-\frac{2\beta}{3}.
\]

These overlap post-9/16 only for

\[
\beta<\frac{102}{181}=0.563535\ldots.
\]

The second `T` term is harmless in the current beta strip. Thus there is a genuine narrow pairwise side component, but it neither reaches the two-split beta endpoint `39/68` nor enlarges the tiny-residual polygon (10.4).

This independently discovered nuance exactly matches the post-freeze G526 audit.

## 12. Nonunit / zero / exceptional / prime-power audit

### Prime-field nonunits

Balanced variables satisfy `T<p` by a large fixed power in (10.4). A positive integer in a `T` block therefore cannot be zero modulo the giant prime. The prime-field inverse sets are genuine subsets of `F_p^*`.

### Residual nonunits

The current Route200/205 structural component is primitive: `(d ell k,pr)=1`. The CRT inverse in (5.1) is only defined there. After splitting, only reduced residues `a,b mod r` occur and the unsplit variable remains a unit. Restricting the concavity sums from all `r` residues to units only makes them smaller. Nonprimitive tuples are inherited gcd sectors, not silently passed to MPSSh.

### Zero/principal

G542 acts only on the nonzero material balanced Type-III packet. Route216 records that the complete Route125 zero mode is removed globally before the physical-q partition. G542 makes no independent sectorwise zero deletion and does not restore the principal packet.

### Exceptional numerator

The material-frequency length inherited from Route200/205 is

\[
H=N^{\beta-1/2+o(1)}.
\]

On (10.4), `H<p` by a fixed power. Hence a nonzero material frequency cannot itself be divisible by `p`. If the prime-field numerator is `Nh` up to a unit, `p|Nh` reduces to `p|N`. A fixed adversarial target has only `O(1)` prime divisors of size `p>N^{1/3+o(1)}`. Removing the generic giant-prime family in that exceptional case gives a direct fixed-power saving, so no target averaging is needed.

A common factor between the residual numerator and `r` is harmless: after two splits the residual exponential is merely a modulus-one unary coefficient, and MPSSh is applied only over the giant prime field.

### Prime powers

The modulus component is primitive squarefree. The giant factor `p` occurs once; indeed `p>N^{1/3+o(1)}` while `q~N^{1/2}`, so `p^2` cannot divide `q`. Repeated residual prime factors belong to the inherited prime-power correction rather than this component.

Prime powers inside a von-Mangoldt Type-III coefficient are a different issue: MPSSh permits arbitrary unary bounded coefficients, so after the usual logarithmic normalization such terms are source-legal and need no fake “prime only” restriction.

## 13. Signed coefficients and family accounting

The physical Möbius/kappa signs are retained in the theorem coefficients. No cancellation is credited to them outside MPSSh. Divisor/log bounds and smooth tensorization cost only `N^{o(1)}` and are absorbed by the fixed margin in (10.3).

The decisive family accounting is the actual concavity restoration

\[
\sum U_a^s\le r^{1-s}\left(\sum U_a\right)^s,
\quad 0<s<1,
\]

performed separately for the two split variables. This is why the residual penalty is `23/52` instead of a guessed `2`.

G542 certifies a **balanced Type-III component**, not the complete grouped Vaughan-B/U1 atom. Transition/equality collars and other live H5/U1 faces remain untouched.

## 14. PowerShell-only checker

Because G542 prohibits Python, `outputs/G542/CHECKER.ps1` uses integer arithmetic only. It ran successfully and `CHECKER.txt` records:

- 82 strict rational-grid cells in the narrow new polygon;
- exact equivalence of the saving inequality and `68 beta+30 rho<39`;
- automatic structural `rho<2beta-1`;
- optimal assignment `sqrt(p)` side conditions;
- `23/52<1/2` restoration comparison;
- `rho=1/40` at the old wall and `beta=39/68` at zero height.

The finite grid is evidence only; the displayed exact algebra is the proof.

## 15. Post-freeze comparison with G526 / synthesis

After provisional freeze, read:

- G526 RESULT SHA-256 `676444377ee43579fdd97522e72bd1c774487dec92bacefe6f893d4325b80873`;
- G526 TRACE SHA-256 `2fee7be71a4d46113837c4a0e54131ab30cbcbf63051b8bae546b0723b2b53bf`;
- Route229 SHA-256 `1f748565a94e08850d770e74bc6198170240e912311f13ed5d2ec0b67b7c687f`;
- Route234 SHA-256 `64ae8bd059f1db1c45c4201f7bf74b02d9d90dd29c1a4d66e75ba32dce522ca7`.

G526 agrees exactly with the blind G542 derivation on:

1. the two-split CRT map;
2. minimality for **unary S**, plus legality of one-split pairwise `T`;
3. one-long/two-short lengths `(T,T/r,T/r)`;
4. ACZ inverse-interval energy;
5. optimal assignment `X=T,Y=Z=T/r`;
6. exact fractional restoration `r^(23/52)`;
7. theorem factor `1/8-3 beta/13+5 rho/26`;
8. restored exponent `(-39+68 beta+30 rho)/156`;
9. strict polygon `68 beta+30 rho<39`;
10. `1/40` old-wall residual ceiling and `39/68` right endpoint;
11. one-split pairwise side wedge ending at `102/181`;
12. nonunit, zero/principal, fixed-N exceptional-numerator and prime-power guardrails;
13. component-vs-whole scope.

No mathematical repair to the frozen provisional was required.

Route229 labels G526's two-split result a high-confidence parent-checked candidate and explicitly requires a fresh independent duplicate before promotion. G542 supplies that duplicate. Route234 identifies the G526 two-split polygon as the highest-value U1 promotion gate. Therefore G542's parent-facing classification is:

\[
\boxed{\textbf{PASS / INDEPENDENT HOSTILE CERTIFICATION}.}
\]

The certification applies to the direct balanced Type-III giant-prime/tiny-residual component only.

## 16. Final scope/status note before RESULT freeze

All Goldbach-workspace mutations made after reading the task have been directed to `outputs/G542`. Source caching, checker, provisional, TRACE and RESULT are child-owned. The two pre-task-read failed LWS CLI bind attempts occurred in the separate LWS repo and produced no Goldbach file.

Per task instruction, Git-based diff/status checks are deliberately not run. Final validation will instead use:

- exact recursive file listing under `outputs/G542`;
- PowerShell `Get-FileHash -Algorithm SHA256`;
- read-only attributes on PROVISIONAL/RESULT;
- Local Shell secret scan;
- connector audit trail for write-scope evidence.

Registry completion is deferred because the task expressly forbids Python LWS CLI while infrastructure is under repair.

**Goldbach remains OPEN.**

## 17. Final freeze / validation record

Authoritative final PowerShell-only recheck after RESULT freeze:

- frozen RESULT SHA-256: `999bbdf7885e3b78bea94fe5b4dfaeba89f1809afad029fa151377286bcff713`;
- `RESULT.sha256` matches exactly;
- frozen blind PROVISIONAL SHA-256: `f471f028962f48ef095d9d52cc09a4aa87a3f1150785b7a99a304038cc2d68fb`;
- `PROVISIONAL.sha256` matches exactly;
- both `RESULT.md` and `PROVISIONAL.md` remain read-only;
- secret scan on `outputs/G542/**/*` returned no findings;
- exact final child-owned file set is:
  `CHECKER.ps1`, `CHECKER.txt`, `PROVISIONAL.md`, `PROVISIONAL.sha256`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `sources/ayyad_cochrane_zheng_1996.pdf`, `sources/mpssh_2003.03493.tar.gz`, `sources/mpssh_primary.tex`;
- Local Shell connector audit shows the Goldbach-workspace mutations attributable to this child are confined to `outputs/G542`;
- no Git status/diff check was run, deliberately, because `tasks/G542.md` explicitly forbids Git during the infrastructure repair;
- no Python or Python LWS CLI was invoked after the task packet was read;
- no Lean/lake and no push were used.

Durable registry completion remains **deferred by explicit G542 task instruction** because the Python LWS CLI is under repair. The two pre-task-read bind attempts both failed with `unknown child dispatch` and wrote no Goldbach-workspace file. The native Local Shell logical Goal session is nevertheless complete and will be closed normally.

Parent-facing mathematical status remains:

`PASS / INDEPENDENT HOSTILE CERTIFICATION` of the direct two-split balanced Type-III MPSSh component with strict polygon `68 beta + 30 rho < 39`.

Goldbach remains OPEN.
