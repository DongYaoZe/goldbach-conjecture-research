# G739 TRACE — M2 centered composite divisor-shell covariance

Date: 2026-09-01
Durable child: `goldbach-g739-260831`
Logical session: `s_51c7a231535fa54fc6bddfc4`
Goal plan: `6cc649a981a942cea9c439d721299c4c`

## 0. Scope and protocol

Task: `tasks/G739.md`.

Objective: attack the M2 gcd-one centered squarefree-composite divisor shell on the fixed reflection `N-j p_1 p_2`, jointly in `q,j,p_1,p_2` and before positivity. One fixed extra negative logarithm would suffice. Fixed adversarial even `N`; no target averaging. Only `outputs/G739` may be written. No Lean/lake and no push.

The durable child was bound successfully by

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g739-260831 --session-id s_51c7a231535fa54fc6bddfc4
```

## 1. Controlling project inputs and evidence status

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G739.md`, SHA-256 `e3272340440594c4178be872b8b88850e83c0162831c07d331041f00482fac07`;
- frozen/read-only `outputs/G712/RESULT.md`, SHA-256 `8298700637e4c7f304dfab5b03a73ecb580f293074c209b90b190b281dd58dca`;
- `outputs/G696/RESULT.md`, SHA-256 `a5d822b476709932cdcc3124f8b50b38bed3b67ed347f8c34589a9c82d3fc814`, treated **only as provisional planning evidence** because the current file was not read-only/frozen when G739 inspected it;
- frozen G711 and G695 results for cross-scale and prescribed-factor no-go/component context;
- Route365 and Route367 maintained/candidate syntheses.

G712 supplies the frozen exact reduction, modulo the previously certified lift tail: the composite-conductor packet consists of a gcd-one squarefree-composite core plus a prime reduced-modulus boundary, while the `g>1` composite-reduced-modulus interiors cancel exactly. On the gcd-one core the theorem-facing arithmetic factor is

\[
\mu(q)\left(1_{q\mid M}-\frac1{\phi(q)}\right),
\qquad M=N-jp_1p_2,
\qquad (q,j)=1,
\]

with `q\asymp Q`, `j\asymp J`, `p_i\asymp P`, and

\[
JP^2=Q^2=N.
\]

Positive divisor switching is therefore exactly critical.

## 2. Primary theorem/source audit started

Murty--Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), primary text copy `outputs/G644/sources/murty_vatwani_chowla.txt`, SHA-256 `3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`, was read directly. Proposition 3 states the maximal-endpoint all-residue root-minus-fixed-logarithms Bombieri--Vinogradov theorem for bare Möbius:

\[
\sum_{q\le x^{1/2}(\log x)^{-B}}
\max_{a\bmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a(q)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]

In particular modulus `1` gives arbitrary fixed logarithmic Mertens cancellation at every scale. This is the only external theorem currently planned for positive use in the new G739 local lemma; the target-sieved extension will be proved inside G739 by exact convolution rather than imported from G644.

Granville--Shao 2018 Theorem 2.1 was also read directly as background; G739 does not currently need it positively.

## 3. Current-source no-attachment comparisons

- Assing--Blomer--Li primary TeX `literature/assing_blomer_li_2005.13915.tex` was inspected. Their Titchmarsh theorems concern `Lambda(n) tau(n+f)` / fixed character convolutions, and their arbitrary coefficient slot occurs only after a specific dispersion/Kloosterman transformation; it is not a black box for the pre-positivity physical `mu(q)` on the moving modulus.
- Current web/primary-source survey included Bombieri--Friedlander--Iwaniec-style large-modulus work, Maynard's 2025 well-factorable estimates, Pascadi 2025 smooth-number dispersion, and Runbo Li 2026 prime-AP mean values. Their published theorem geometries use primes/smooth numbers and structured well-factorable/bilinear modulus weights, not the exact signed centered squarefree-composite modulus shell here. No theorem is imported positively from these comparisons.
- Drappeau--Topacogullari's primary paper on Titchmarsh problems explicitly notes that their methods do not address the dual fixed-reflection problem `sum f(n) tau(N-n)` in general. This is structurally close to the G739 obstruction after divisor switching.

## 4. Exact active-subset CRT decomposition — independent derivation

For a squarefree physical modulus `q`, define for `p|q`

\[
\Delta_p(M)=1_{p\mid M}-\frac1{p-1},
\qquad
\Delta_a(M)=\prod_{p\mid a}\Delta_p(M).
\]

Then, purely algebraically,

\[
1_{q\mid M}
=\frac1{\phi(q)}\prod_{p\mid q}\left(1+(p-1)\Delta_p(M)\right).
\]

Subtracting `1/phi(q)`, expanding nonempty subsets and writing `q=ab` gives the exact identity

\[
\boxed{
\mu(q)\left(1_{q\mid M}-\frac1{\phi(q)}\right)
=
\sum_{ab=q\atop a>1}
\mu(a)\Delta_a(M)\frac{\mu(b)}{\phi(b)}.
}
\]

This is independently proved by finite Euler-factor algebra; it does not rely on provisional G696.

Interpretation: `a` is the set of local centered prime constraints that are actively selected; the complementary factor `b` retains the physical Möbius sign and a `1/phi(b)` weight. It is therefore a potentially useful pre-positivity coordinate.

### Guardrail

One may **not** estimate the `a`-family by absolute values after applying cancellation in `b`. If `a|M`, then each local `|Delta_p(M)|=(p-2)/(p-1)` is close to one, so the absolute `a`-mass can contain essentially the divisor mass of `M`, as large as `N^{o(1)}` and not bounded by any fixed logarithmic power. Thus a statewise arbitrary-log estimate in `b` does not automatically sum to a whole-family arbitrary-log theorem. Any successful use of the identity must retain joint covariance in `a,j,p_1,p_2`.

## 5. Independent target-uniform `mu/phi` Mertens lemma under construction

For squarefree `b`,

\[
\frac{b}{\phi(b)}=\sum_{d\mid b}\frac1{\phi(d)},
\]
so exactly

\[
\frac{\mu(b)}{\phi(b)}
=
\sum_{dm=b\atop(d,m)=1}
\frac{\mu(d)}{d\phi(d)}\frac{\mu(m)}m.
\]

For a polynomial-size target `C`, the inner `m` sum with `(m,dC)=1` can be controlled by first proving target-uniform raw Mertens for `mu(n)1_(n,T)=1` through the exact convolution `mu*h_T`, where `h_T` is supported on integers all of whose prime divisors divide `T`, and applying Murty--Vatwani Proposition 3 only to bare Möbius. The reciprocal target mass is fixed-log and the large target-divisor tail is super-logarithmically small by Rankin's trick. Partial summation then gives arbitrary-log cancellation for the smooth dyadic `mu(m)/m` sum. The outer `d` series `sum 1/(d phi(d))` converges and its `d>B^{1/2}` tail is fixed-power small.

This lemma is useful on any fixed active state whose complementary `b` scale is a fixed positive power, but the guardrail above prevents falsely promoting it to a complete G739 deletion.

## 6. Additional mechanism tests

### 6.1 Ramaré/log-derivative prime extraction

For squarefree `q`, exactly

\[
\mu(q)\log q=-\sum_{p\mid q}\mu(q/p)\log p.
\]

The apparent `1/log q` is cancelled by the macroscopic `log p` on a fixed-power prime-factor scale. Thus this identity does not manufacture a free `1/log` for the unrestricted conductor family; it only reorganizes the same cross-factor-scale problem. This is consistent with frozen G711's direct-sum saturation.

### 6.2 Central divisor complement

Writing the incidence as

\[
qm+jp_1p_2=N,
\qquad q,m\asymp Q,
\]

exhibits a symmetric central divisor shell. Complement pairing is not an automatic cancellation: when `M=qm` is squarefree,

\[
\mu(M/q)=\mu(M)\mu(q).
\]

Hence a `q <-> M/q` pair cancels only when `mu(M)=-1`; when `mu(M)=+1` it reinforces. Any use of complement symmetry therefore requires new parity-sensitive covariance in the reflected values `M=N-jp_1p_2`.

### 6.3 Positive mean-square/additive-combinatorial route

The localized divisor coefficient

\[
A_Q(M)=\sum_{q\asymp Q}\mu(q)1_{q\mid M}
\]

has a positive second moment with a diagonal contribution from `q_1=q_2` of natural size. A Cauchy/Parseval treatment therefore erases `mu(q)` on that diagonal. Combined with the semiprime family whose physical density is `L^{-2}`, the square root returns only one prime-density logarithm. This is the same positive-norm boundary in a different coordinate; a useful theorem must estimate the signed covariance before this diagonal norm is taken.

## 7. Exact reduced-j cancellation for one active factor

Fix squarefree coprime `a,b`, put `q=ab`, and assume the clean gcd-one unit support `(N u,q)=1`, where `u=p_1p_2`. Define

\[
E_{a,b}(X;N,u)
:=\sum_{j\le X\atop (j,ab)=1}\Delta_a(N-ju).
\]

For every divisor `d|b`, multiplication by the unit `ud` permutes reduced residues modulo `a`. At one prime `p|a`, as a reduced residue `r mod p` varies, exactly one value satisfies `p|N-udr`; hence

\[
\sum_{r\bmod p\atop(r,p)=1}\Delta_p(N-udr)=0
\]

and

\[
\sum_{r\bmod p\atop(r,p)=1}|\Delta_p(N-udr)|
=2\frac{p-2}{p-1}\le2.
\]

CRT therefore gives

\[
\sum_{r\bmod a\atop(r,a)=1}\Delta_a(N-udr)=0,
\qquad
\sum_{r\bmod a\atop(r,a)=1}|\Delta_a(N-udr)|\le2^{\omega(a)}.
\]

Expand `1_(j,b)=1` by Möbius inversion and write `j=dk`. Every complete reduced-residue block modulo `a` vanishes, so only one incomplete block remains for each `d|b`. Thus exactly

\[
\boxed{
|E_{a,b}(X;N,u)|\le 2^{\omega(a)}\tau(b).
}
\tag{739.1}
\]

The same bound, multiplied by `||W||_infty+Var(W)`, holds for a smooth j-weight by Abel summation.

This is a proved lemma for the clean gcd-one unit packet. It is stronger than treating the `a`-subsets individually by absolute divisor switching.

## 8. New small-active component deletion

Let `L=log N` and fix a normalized clean separated tensor/localizer cell whose j-weight has fixed budget `L^{C_J}` and whose two prime-supported coefficient family has total absolute mass

\[
\ll P^2L^{-2+C_P}.
\]

Let `A_0<=J`. Restrict the exact active-subset expansion to `1<a<=A_0`. Using (739.1), the absolute contribution after the j-sum is bounded by

\[
L^{C_J}
\sum_{a\le A_0}2^{\omega(a)}
\sum_{b\asymp Q/a}\frac{\tau(b)}{\phi(b)}.
\]

Only elementary average-divisor estimates are needed. First

\[
\sum_{a\le A_0}2^{\omega(a)}\le\sum_{a\le A_0}\tau(a)\ll A_0L.
\]

For squarefree `b`,

\[
\frac b{\phi(b)}\le\tau(b),
\qquad
\frac{\tau(b)}{\phi(b)}\le\frac{\tau(b)^2}{b}
\le\frac{d_4(b)}b.
\]

The elementary ordered-factor count gives `sum_(n<=X)d_4(n)<<X(1+log X)^3`, hence on every dyadic b-range

\[
\sum_{b\asymp B}\frac{\tau(b)}{\phi(b)}\ll L^3.
\]

Therefore the complete small-active clean contribution satisfies

\[
\boxed{
\mathcal C_{\rm small}(A_0)
\ll A_0P^2L^{C_J+C_P+2}.
}
\tag{739.2}
\]

Set

\[
A_0=J L^{-B}.
\]

Since `JP^2=Q^2=N`, (739.2) becomes

\[
\boxed{
\mathcal C_{\rm small}(J L^{-B})
\ll Q^2L^{-B+C_J+C_P+2}.
}
\tag{739.3}
\]

Consequently, for every prescribed fixed `R>0`, choosing the fixed threshold exponent

\[
B\ge C_J+C_P+R+2
\]
(up to harmless fixed localizer/tensor budgets) gives `Q^2L^{-R}` on this clean component. In particular it supplies more than the one extra logarithm requested by G739.

Important scope guard: this is a **clean-layer component theorem**. An exact descendant mask which introduces additional nonsmooth j-congruence restrictions cannot be silently inserted into (739.1); uniform restoration through the complete Route249/G571 descendant class remains to be proved separately.

## 9. Exact hard-collar reduction

After deleting the range in Section 8, every surviving active factor obeys

\[
\boxed{a>J L^{-B}.}
\tag{739.4}
\]

Since `q=ab\asymp Q` and `Q/J=H`, its complementary factor satisfies

\[
\boxed{b\ll H L^B.}
\tag{739.5}
\]

Thus the clean centered composite shell has been reduced to a **near-full-active collar**: almost the entire conductor sits in the active centered factor, while the complement is at most the material scale `H` times a fixed logarithm. The full-active state `b=1,a=q` is included and has no complementary Möbius variable left.

There is an equivalent exact character interpretation. On the unit packet and for odd squarefree `a`, local multiplicative-character orthogonality gives

\[
\boxed{
\Delta_a(N-ju)
=\frac1{\phi(a)}
\sum_{\chi\bmod a}^{*}
\chi(ju\overline N),
}
\tag{739.6}
\]

where `*` means primitive: for squarefree `a`, being primitive is exactly being nonprincipal at every local prime. Hence the surviving collar may be written schematically as

\[
\boxed{
\sum_{ab\asymp Q\atop a>J L^{-B}}
\frac{\mu(a)\mu(b)}{\phi(a)\phi(b)}
\sum_{\chi\bmod a}^{*}
\sum_{j,p_1,p_2}
A_{ab,j,p_1,p_2}
\chi(jp_1p_2\overline N),
\qquad b\ll H L^B.
}
\tag{739.7}
\]

This is an exact new theorem interface, not a positive estimate. It shows that G739's residual shell is a near-full-conductor primitive-character covariance with a small complementary factor.

## 10. Complementary `mu/phi` Mertens interface and its limitation

The target-uniform smooth dyadic lemma outlined in Section 5 can be completed independently from Murty--Vatwani Proposition 3:

for every fixed `A,K` and fixed smooth weight `W`, uniformly for polynomial targets `|C|<=X^K`,

\[
\sum_{(n,C)=1}\frac{\mu(n)}{\phi(n)}W(n/X)
\ll_{A,K,W}L^{-A}.
\tag{739.8}
\]

Proof: use

\[
\frac{\mu(n)}{\phi(n)}
=\sum_{dm=n\atop(d,m)=1}
\frac{\mu(d)}{d\phi(d)}\frac{\mu(m)}m,
\]

prove raw target-uniform Möbius cancellation by the exact convolution `mu*h_C` and Murty--Vatwani Proposition 3 at modulus one, apply partial summation to `mu(m)/m`, use convergence of `sum 1/(d phi(d))`, and treat `d>X^{1/2}` by a fixed-power tail. The target-prime reciprocal mass is only a fixed logarithmic power and the large target-divisor tail is super-logarithmic by Rankin's trick.

This is useful if a complementary `b`-sum can be isolated while all other structure is retained linearly. It does **not** close (739.7): summing the primitive-character/active `a` family positively after a statewise `b` estimate destroys the incidence cancellation and is power-wasteful. A successful use must couple the `b` cancellation to the `a,chi,j,p_1,p_2` covariance itself.

## 11. Hard-collar mechanism audit

### 11.1 Ramaré/log derivative

For squarefree `q`, `mu(q)log q=-sum_(p|q)mu(q/p)log p`. On a fixed-power prime-factor scale the apparent `1/log q` is cancelled by `log p asymp log q`; freeing the prime scale returns the same cross-scale problem. No free logarithm results.

### 11.2 Central divisor complement

For squarefree `M=qm`, `mu(M/q)=mu(M)mu(q)`. Complement pairing cancels only when `mu(M)=-1` and reinforces when `mu(M)=+1`; it is not an unconditional centered deletion.

### 11.3 Positive character/additive norm

Equation (739.7) has `J P^2=Q^2`. A positive Cauchy/large-sieve or Parseval treatment erases `mu(a)mu(b)` and exposes the natural diagonal at conductor-square scale. This recovers the already-known critical boundary rather than an extra logarithm. The complement-factor direct-sum issue is consistent with frozen G711.

### 11.4 Titchmarsh/BFI-style comparison

The directly inspected Assing--Blomer--Li Type-II machinery does not accept the physical moving composite-modulus Möbius shell as a black-box arbitrary coefficient in the needed position. The successful BFI/well-factorable paradigm likewise depends on structured modulus weights and positivity/dispersion arrangements not literally equal to (739.7). No such external theorem is used positively here.

## 12. Exact diagnostics

`checker.py` currently reports

```text
G739 EXACT DIAGNOSTICS PASS
active_subset_identity_cases 23433
reduced_j_mean_zero_cases 27455
coprimality_discrepancy_cases 1455
ramare_identity_cases 182
complement_parity_cases 604
finite checks are diagnostic only
```

These checks only test exact finite algebra. The analytic component theorem (739.3) is proved by the argument above, not by computation.

## 13. Current classification before final freeze

- exact active-subset CRT expansion: **proved_lemma**;
- reduced-j zero mean and endpoint discrepancy (739.1): **proved_lemma**;
- small-active clean component deletion (739.3): **proved component theorem**;
- hard-collar reduction `a>J/L^B`, `b<<HL^B`: **proved clean-layer reduction**;
- primitive-character collar representation (739.7): **proved exact identity**;
- target-uniform smooth `mu/phi` Mertens (739.8): **proved, literature-dependent only on directly read Murty--Vatwani Proposition 3**;
- automatic extension through all nonsmooth descendants: **OPEN / not claimed**;
- hard near-full-active collar estimate with extra `L^{-delta}`: **OPEN**;
- whole M2: **OPEN**;
- Goldbach: **OPEN**.

## 14. Freeze and durable completion

Final pre-freeze gates:

- `checker.py`: PASS, including 203 primitive-character conductor-count cases;
- strict UTF-8/control/replacement-character checks: clean;
- trailing whitespace: zero;
- all explicit `(739.*)` references resolve; no duplicate tags;
- display-math delimiters balanced;
- `git diff --check -- outputs/G739`: clean;
- task-scoped secret scan: zero findings;
- child-spawn status: empty, so no reconciliation was required;
- no Lean/lake and no push.

`RESULT.md` was set read-only and hashed from the frozen bytes.

Frozen SHA-256:

```text
0b0133a1f743312475a8d02c4367c0e55513c1541bfd1c2db0f18c444ea3ccf5  RESULT.md
```

The same digest is stored in `outputs/G739/RESULT.sha256`. `RESULT.md` was not modified after freeze.

Official durable completion succeeded:

```text
child_task_id=goldbach-g739-260831
durable_task_status=completed
generation=0
protocol_revision=1
legacy_task_state=COMPLETED
completion_ref=file:outputs/G739/RESULT.md#sha256=0b0133a1f743312475a8d02c4367c0e55513c1541bfd1c2db0f18c444ea3ccf5
```

Goldbach remains OPEN.
