# G402 TRACE — first-crossing × squarepart × descent integration

Date: 2026-08-30  
Durable child: `goldbach-g402-260830`  
Logical session: `s_791deb5c19b07223c8666eb5`  
Active run: `r_a77e7ce600b078d8718b5098`  
Write boundary: **only `outputs/G402/`**.

No Lean/lake command is used. No push is performed. Goldbach remains OPEN.

## T00 — durable session and task bind

Started a NEW Local Shell MCP logical session in Goal mode with a five-step plan and successfully bound

```text
goldbach-g402-260830 session=s_791deb5c19b07223c8666eb5
```

Read:

- `tasks/G402.md`;
- `tasks/G402_PROMPT.txt`;
- `00_RESEARCH_PROTOCOL.md`.

`outputs/G402/` was absent at task start.

G402 has no explicit sibling-blindness restriction. The task nevertheless requires G395 to be independently checked rather than imported as certified.

## T01 — exact project inputs

Read the exact synthesis inputs:

- `PARENT_ROUTE_156_certified_direct_FS_nonprimitive_descent.md`;
- `PARENT_ROUTE_158_certified_good_prime_selector_anatomy_promotion.md`;
- `PARENT_ROUTE_160_certified_direct_FS_squarepart_extension.md`;
- `PARENT_ROUTE_161_certified_selector_squarepart_descent_integration.md`.

Read frozen `outputs/G395/RESULT.md` and TRACE only as a candidate to be checked independently. Route162/Route165 were later read for comparison/orientation only; no G402 claim is based on importing their unverified extensions.

Provenance hashes:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
D55C1AA1114151D2ED9FC692C629E83065333F77A2A777D053CE5CD0B33BF02B  tasks/G402.md
6063F27AADF8689E874076F247881931BFC2F5903516E69E480FAEC722EDA0BB  Route156
533C25CEE0C29E62335145FDE9C776D726CA7DF59726841BF2F710AA7B347F3C  Route158
CFABC5A3ABACE276CD0D1E7FE246B8AC22B01605121B55AA0C85912D90367A61  Route160
94C9CDA8B5CDBE8366308E46FAD85A432634379E81FBB33FAA6D31438E17EE82  Route161
B51A3733CF3378DEB25146D4C83C887C5A719A577F6CAEECB18919FE4EBFB719  G395 RESULT
```

## T02 — primary Fouvry--Shparlinski interface

Independently inspected

`outputs/G355/sources/fouvry_shparlinski_2011.pdf`

SHA-256

```text
DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF
```

Printed p.295 defines the double sum with:

- arbitrary outer integer `ell`;
- one arbitrary complex inner sequence `beta_m` controlled by sup norm;
- a moving inner cutoff `M_ell`;
- `(a,q)=1`;
- source lengths `L,M<=q`.

Lemma 2.4 gives three Cayley-based branches. Corollary 2.6, pp.295--296, gives after q averaging

\[
\sum_{q\sim Q}\max_{(a,q)=1}\mathfrak S
\ll \|\beta\|_\infty Q^\epsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right),
\]
for `L,M<=Q`.

Important interface check: the outer variable is not required to be prime. Therefore a composite first-crossing divisor is source-legal once the inner arithmetic coefficient is independent of the outer divisor, q, frequency, and primitive numerator.

## T03 — independent rederivation of the Route160 squarepart exponents

Write

\[
m=u v^2,
\qquad V=N^\nu,
\qquad U=N^\gamma,
\qquad \gamma=\beta-2\nu.
\]

Let the two first-crossing kernel factors have exponents

\[
D=N^\lambda,
\qquad E=N^{\gamma-\lambda}.
\]

Restoring the full v-family in the first Corollary-2.6 orientation gives

\[
\nu+\frac58+\frac12\lambda+\frac34(\beta-2\nu-\lambda)
=\frac58+\frac34\beta-\frac12\nu-\frac14\lambda,
\]

\[
\nu+\frac12+\lambda+\frac34(\beta-2\nu-\lambda)
=\frac12+\frac34\beta-\frac12\nu+\frac14\lambda.
\]

Swapping the reciprocal factors gives

\[
\frac58+\frac12\beta+\frac14\lambda,
\qquad
\frac12+\beta-\nu-\frac14\lambda.
\]

Thus the four Route160 exponents are independently recovered from the primary theorem; no prime-ness is used in this algebra.

## T04 — exact source-length windows

Combining `E_i<1` with `D,E<=Q=N^(1/2)` gives the two general windows

\[
\max\left(0,\gamma-\frac12,3\beta-2\nu-\frac32\right)
<\lambda<
\min\left(\frac12,\gamma,2-3\beta+2\nu\right),
\]

\[
\max\left(0,\gamma-\frac12,4\beta-4\nu-2\right)
<\lambda<
\min\left(\frac12,\gamma,\frac32-2\beta\right).
\]

Now impose the nontrivial squarepart collar

\[
0\le\nu<\beta-\frac12.
\]

Then all branches simplify exactly to

\[
W_1=(L_1,U_1)
=\left(3\beta-2\nu-\frac32,\ 2-3\beta+2\nu\right),
\]

\[
W_2=(L_2,U_2)
=\left(4\beta-4\nu-2,\ \frac32-2\beta\right).
\]

Checks used:

```text
L1>0,
L2>0,
1/2-U1=L1,
gamma-U1=L2,
1/2-U2=2beta-1>0,
gamma-U2=L1.
```

Hence the source lengths are already built into these displayed endpoints.

Both windows have the same width

\[
w=\frac72-6\beta+4\nu,
\]

and

\[
L_2-L_1=U_2-U_1=\gamma-\frac12.
\]

The nonempty-window condition is

\[
\nu>\frac32\beta-\frac78,
\]
matching Route160's projection.

## T05 — exact pure-tiny no-good cap

Freeze the Route161 good set on the physical `(beta,nu)` block before descent.

The open-limit first theorem-good prime exponent is

\[
a_*:=\min(L_1,L_2).
\]

Because the two windows are translates,

\[
a_*=L_1
\quad\text{if}\quad
\gamma\ge1/2,
\]

and

\[
a_*=L_2
\quad\text{if}\quad
\gamma\le1/2.
\]

Explicitly

\[
a_*=\begin{cases}
3\beta-2\nu-3/2,&\gamma\ge1/2,\\
4\beta-4\nu-2,&\gamma\le1/2.
\end{cases}
\]

Under `nu<beta-1/2`, `a_*>0`. At the large-squarepart boundary `nu=beta-1/2`, the open-limit cap collapses to zero.

This cap describes only the **pure tiny/T0 no-good branch**. If the two good windows have gaps, other no-good prime scales remain and are not silently folded into G402.

## T06 — independent first-crossing combinatorics

For squarefree `u` and fixed threshold Y, randomly order its prime factors and stop at the first prefix product above Y.

If the selected prefix is d, `s=omega(d)`, and `e=u/d`, define

\[
c_Y(d)=\#\{p\mid d:d/p\le Y<d\}.
\]

For each possible last crossing prime p, the other `s-1` primes of d may be ordered arbitrarily and the complementary primes may be ordered arbitrarily. Therefore exactly

\[
c_Y(d)(s-1)!\omega(e)!
\]

prime permutations select d. Dividing by `(s+omega(e))!` gives

\[
\lambda_Y(d,e)=
\frac{c_Y(d)}{s\binom{s+\omega(e)}s}.
\]

Every permutation has one unique first crossing, so the weights sum to one. For fixed s they factor into d-only and e-only factors.

This proves the G395 combinatorial identity independently. It was additionally finite-checked in G402 rather than imported as certified.

## T07 — squarepart-compatible kappa identity

On cube-free support

\[
\kappa(m)=\kappa(u).
\]

Thus the first-crossing partition gives

\[
\kappa(m)=
\sum_s\sum_{de=u,(d,e)=1}A_{Y,s}(d)B_s(e),
\]
with

\[
A_{Y,s}(d)=\kappa(d)1_{\omega(d)=s}\frac{c_Y(d)}s,
\]

\[
B_s(e)=\kappa(e)\binom{s+\omega(e)}s^{-1}.
\]

Both are divisor-bounded and only O(log N) s-values occur.

For fixed v, put the one-variable restriction `(e,v)=1` into the inner coefficient. The outer `(d,v)=1` restriction is discarded only after the inner absolute value. No selector term depends on v, q, frequency, or numerator.

## T08 — exact interval-fitting problem

On the pure tiny branch assume

\[
P^+(u)\le N^{a_*}.
\]

Choose `Y=N^T`. Every selected first-crossing divisor exponent lies in

\[
(T,T+a_*].
\]

To get a genuinely composite selected divisor and a legal FS cell, require

```text
T>a_*,
(T,T+a_*] subset W1 union W2.
```

Because W1,W2 are equal-width translates, this is a one-dimensional exact packing problem.

The exact rational checker independently compared literal component fitting against the final piecewise formula on 71,960 rational cells.

## T09 — case analysis and exact region

### A. `1/2<beta<7/12`

Use

\[
T=\frac34-\beta=U_2/2.
\]

The exact fit condition is

\[
\nu>2\beta-\frac98.
\]

When the right side is negative, `nu=0` is allowed. It becomes zero exactly at

\[
\beta=\frac9{16}.
\]

Thus the squarefree no-margin wall for this architecture is independently recovered as `9/16`.

### B. `7/12<beta<9/14`

The two windows overlap. Use

\[
T=U_1/2=1-\frac32\beta+\nu.
\]

The endpoint-fit condition dominates and gives

\[
\nu>\frac{11\beta-6}{10}.
\]

### C. `9/14<beta<13/20`

Use the same threshold. The overlap itself now becomes the bottleneck and gives

\[
\nu>\frac{5\beta-3}{2}.
\]

### D. `13/20<beta<3/4`

The windows may be disjoint; overlap is no longer needed. W2 alone is wide enough. Use

\[
T=U_2/2=\frac34-\beta,
\]

and obtain

\[
\nu>\frac{20\beta-11}{16}.
\]

All cases also require

\[
0\le\nu<\beta-\frac12.
\]

The adjacent formulas agree at `7/12`, `9/14`, and `13/20`.

## T10 — exact beta projection

In the last regime the lower first-crossing bound lies below the nontrivial upper boundary iff

\[
\frac{20\beta-11}{16}<\beta-\frac12,
\]

which is equivalent to

\[
\beta<\frac34.
\]

At `beta=3/4`, both sides equal `1/4`; no fixed-margin nu cell remains.

Thus this architecture reaches every `beta<3/4` but cannot reach the endpoint or beyond using only Route160/161 FS geometry.

The final-regime nu width is

\[
\frac{3-4\beta}{16},
\]
which tends to zero at `3/4`.

## T11 — source endpoints / no factor endpoints

The explicit checker verifies on every feasible rational cell that

```text
T>a_*,
T+a_*<gamma,
T+a_*<1/2,
gamma-T<1/2.
```

Hence the selected d is composite and both d,e have positive fixed-power sizes. No `d=1`, `e=1`, or full-kernel selected endpoint is reintroduced.

## T12 — coprimality restoration

Use

\[
1_{(d,e)=1}=\sum_{c\mid d,e}\mu(c).
\]

For fixed c, both FS lengths shrink by 1/c. Corollary 2.6 therefore gains `c^{-5/4}` in its first term and `c^{-7/4}` in its second term, in either orientation. The complete c-family converges absolutely.

This does not recreate a two-variable selector coefficient.

## T13 — material-frequency / v-family ledger

The v family is paid explicitly in the exponents derived in T03.

The Route125 material frequency length is determined by total m scale:

\[
H\asymp AM/N=N^{\beta-1/2}.
\]

The original Poisson prefactor is `H^{-1}` at power scale, so material-frequency restoration costs no positive N power.

Important guardrail: H depends on total beta, not on kernel exponent gamma. There is no hidden second V factor after squarepart restoration.

## T14 — numerator descent

Freeze the first-crossing threshold and orientation partition on the physical `(beta,nu)` block before descent.

Let

\[
g=(K_j,q),\qquad q=gq'.
\]

On the reduced physical root, v is a unit and

\[
(K_j\overline{v^2},q)=(K_j,q),
\]
so squarepart multiplication commutes with exact numerator descent.

The large-gcd absolute tail is

\[
N^{\beta-\nu+\max(\lambda,\gamma-\lambda)+o(1)}.
\]

Its power-saving interval is

\[
2\beta-3\nu-1<\lambda<1-\beta+\nu.
\]

Direct algebra gives

```text
L1,L2 > 2beta-3nu-1,
U1,U2 < 1-beta+nu.
```

Therefore every root-selected first-crossing FS cell automatically lies in the large-gcd tail-saving interval. Numerator descent does not shrink the G402 region.

Do not redefine the good set or the first-crossing threshold as q' changes; doing so would make the inner arithmetic sequence modulus-dependent and violate the literal FS coefficient interface.

## T15 — large-squarepart and u=1 transitions

For

\[
\nu>\beta-\frac12,
\]

absolute family counting gives

\[
N^{1/2+\beta-\nu+o(1)},
\]

which is fixed-power saving. First crossing is unnecessary there.

At `nu=beta-1/2`, this crude exponent is exactly 1 and the open-limit tiny cap is zero. G402 makes no blanket equality-line theorem for the complete no-good anatomy.

At `u=1`, `m=v^2`, and direct counting gives

\[
N^{1/2+\beta/2+o(1)},
\]

saving for every fixed beta<1.

## T16 — physical modulus-overlap guardrail

Everything above is on the reduced Route153/160/161 reciprocal root. Original physical overlap

\[
(q,m)>1
\]

is not the same as numerator descent `(K_j,q)>1`.

G402 does not claim that Route156 removes shared q/u or q/v factors from the original physical modulus anatomy. Those layers stay separate.

## T17 — exact checker

Created `outputs/G402/checker.py` with exact `Fraction` arithmetic and independent finite first-crossing checks.

The first shell run reached the final PASS lines but the wrapper's default timeout fired after output completion. It was immediately rerun with an explicit 60-second timeout and exited cleanly:

```text
piecewise feasibility cells: 71960
threshold/source/descent cells: 15699
breakpoints: PASS
finite first-crossing instances: 23
ALL ASSERTIONS PASSED
```

The checker verifies:

1. literal interval fitting equals the piecewise formula;
2. explicit threshold choices;
3. source lengths;
4. large-descent tail interval;
5. breakpoint arithmetic;
6. first-crossing probability weights and partition of unity on finite squarefree examples.

## T18 — classification before freeze

- Route160 squarepart exponents: **literature-dependent, independently rederived from primary FS**.
- Simplified W1/W2 geometry: **proved exponent lemma**.
- Tiny no-good cap: **proved anatomy/exponent lemma for pure tiny branch**.
- First-crossing probability/separation: **proved lemma, independently finite-checked**.
- Squarepart-compatible coefficient interface: **proved reduction + primary FS interface**.
- Full v/frequency restoration: **no hidden power loss beyond Route160 exponents**.
- Numerator descent compatibility: **proved from Route156/161 inequalities; region unchanged**.
- Pure tiny squarepart deletion on the final piecewise region: **candidate_breakthrough pending hostile duplication/promotion**.
- Maximal beta projection: **beta<3/4 for this architecture**.
- All no-good kernels / physical modulus overlap / complete H5: **OPEN**.
- Goldbach: **OPEN**.

Final freeze/hash/scope validation is recorded below after RESULT is frozen.

## T19 — freeze / final validation

After repairing a transient JSON-escape corruption in one displayed RESULT formula (`\\frac`/`\\beta` control bytes and one split `\\nu`), the artifacts were rescanned. Final validation before durable completion:

- exact checker: PASS;
- strict UTF-8 decode: PASS for RESULT/TRACE/checker;
- unexpected ASCII control bytes: none;
- malformed `frac` scan: none in RESULT;
- `git diff --check -- outputs/G402`: clean;
- scoped `git status --short -- outputs/G402`: only the owned untracked tree;
- secret scan under `outputs/G402`: no findings;
- reparse-point count under owned tree: `0`;
- no Lean/lake command;
- no push.

`RESULT.md` was then frozen read-only. Final SHA-256:

```text
E399754E8BDE6211D4A5BF1823DE360902528B25C2852C49EAF95B93E9BC52BE
```

The same hash is recorded in `outputs/G402/RESULT.sha256`. `RESULT.md` will not be modified after this freeze.

## T20 — durable completion

Official LWS completion succeeded:

```text
child_task_id: goldbach-g402-260830
durable_task_status: completed
legacy_task_state: COMPLETED
completion_ref: outputs/G402/RESULT.md#sha256=E399754E8BDE6211D4A5BF1823DE360902528B25C2852C49EAF95B93E9BC52BE
```

The frozen RESULT was not modified after hashing.
