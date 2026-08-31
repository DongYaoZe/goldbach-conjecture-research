# G701 TRACE — hostile source audit of the G695 Iwaniec composite-conductor attachment

Date: 2026-08-31  
Durable child: `goldbach-g701-260831`  
Logical session: `s_ef805076d379c02c64fa4630`

## 0. Verdict in one line

**REPAIR.** The core prescribed-factor CRT + Iwaniec component mechanism survives source audit, including the clean `J=2` component. However G695/Route354 needs source-statement repairs and its strongest fully-restored descendant claim must be narrowed unless a uniform layer-by-layer modulus-independence proof is supplied.

Goldbach remains OPEN.

## 1. Scope and route-number repair

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G701.md`;
- `outputs/G695/RESULT.md` and relevant `TRACE.md` sections;
- `synthesis/PARENT_ROUTE_354_candidate_M2_prescribed_composite_conductor_deletion.md`;
- `synthesis/PARENT_ROUTE_338_candidate_M2_near_primitive_log_boundary.md`;
- `outputs/G679/RESULT.md`;
- hostile-certified Routes 194, 206, 249;
- Route125 and Route190 for the physical M2 normalization.

The G701 task text says “G695/Route350”. Current `PARENT_ROUTE_350_*` is instead an H4 short-exceptional `z=un` route unrelated to Iwaniec/M2. The G695 candidate was integrated as **Route354**. This is a task metadata repair; the mathematical audit below follows the explicitly named G695 Iwaniec attachment, hence Route354.

No target average is used. No Lean/lake. No push. Only `outputs/G701` is written.

## 2. Primary source status and exact theorem

Positive source audited directly:

Henryk Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), 2337–2354, DOI `10.4171/RMI/1381`.

Official EMS page and PDF were checked on 2026-08-31. No correction/withdrawal was located. The local project PDF is

`literature/iwaniec_2022_large_sieve_prime_moduli.pdf`

with SHA-256

`86c22dd08687effb6e458e45c33ef4220f3f02860575eb488d87be6db29a568b`.

Theorem 2 uses source parameters `(Q,N,D,P)` with

\[
L=\log Q,\qquad N\le Q^2L^{-8},\qquad D=Q/\sqrt N,
\]

and gives

\[
\sum_{q\le Q\atop q\ {m prime}}
\sum_{a\bmod q}^{*}
\left|\sum_{n\le N\atop(n,P)=1}a_ne(an/q)\right|^2
\ll
\frac{(1+\delta)Q^2}{\log D}
\sum_{n\le N\atop(n,P)=1}|a_n|^2,
\]

where

\[
\delta=(\log\log Q)^{5/2}
\prod_{p\mid P\atop p<D}(1-1/p)^{1/2}.
\]

The paper notes that if `P=P(z)` is the product of all primes `p<=z`, with

\[
\boxed{z=\exp((\log\log Q)^5)},
\]

and `N<=Q^2z^{-2}`, then `delta` is bounded (`delta=1` in the paper's normalization).

### Source-statement repair

G695 wrote a much smaller threshold `z=exp((loglog R)/5)`. That formula is not the printed theorem/example. The correct cutoff is `exp((loglog R)^5)` for the all-small-primes choice. This is a real source citation repair.

It does **not** invalidate the application, because the G695 designated-prime margin is fixed power and therefore dominates the correct subpower `z^2`.

## 3. Exact M2 physical semiprime coefficient

Route190 gives one separated residual-free M2 block as

\[
H^{-1}\sum_{q\sim Q}\mu(q)
\sum_{h\sim H}\sum_{p_1,p_2}
W\,e_q(Nh\overline{p_1p_2}),
\]

with

\[
Q=N^{1/2},\qquad
P:=P_1\asymp P_2=Q^\beta,
\qquad
H=Q^{2\beta-1},
\qquad
U=P^2=QH,
\]

and `4/7<beta<7/12`.

Route125's physical weight contains

\[
\frac{\log b\,\log f}{\log(mf)}.
\]

On one macroscopic separated M2 tensor, all three logarithms have fixed positive-power sizes, hence this ratio is `asymp log N`. For upper bounds one may peel off **one** positive factor `L=log N`; the remaining smooth prime coefficients are bounded by a fixed tensor/localizer norm.

After this normalization, define

\[
P_{1,\chi}P_{2,\chi}
=
\sum_{u\asymp U}c_u\chi(u).
\]

The true coefficient cutoff is `X\asymp U`, not `HP` and not a residue-class length. Each `u` is a product of two physical primes `p_i\asymp P`. Unique factorization gives bounded representation multiplicity (at worst the two orderings in overlapping boxes), so for one normalized tensor

\[
\boxed{\sum_u|c_u|^2\ll U(\log P)^{-2}L^{C_0}.}
\]

This is the exact two physical prime-density logarithms used by G695.

## 4. Why the tempting H*P grouping is illegal

The material factor has opposite character orientation:

\[
H_\chi=\sum_{h\asymp H}a_h\overline{\chi(h)},
\qquad
P_{1,\chi}=\sum_{p\asymp P}b(p)\chi(p).
\]

Therefore

\[
H_\chi P_{1,\chi}
=
\sum_{h,p}a_hb(p)\chi(p\bar h),
\]

where `bar h` is the inverse **modulo the varying conductor prime**. There is no modulus-independent integer coefficient sequence of length `HP` to feed into Iwaniec's theorem. Replacing `p\bar h mod p_0` by a fixed integer product is invalid.

Hence the tempting threshold obtained from `HP<p_0^2` is not source-legal.

The two prime polynomials have the same orientation and do give the legal integer sequence `u=p_1p_2` of length `U=P^2`.

**Verdict: G695's correction from HP to P^2 is PASS.**

## 5. Designated p0=Q^(3/5): exact source margin

To avoid collision with the project `Q=N^{1/2}`, write the Iwaniec prime-modulus scale as

\[
R:=Q^{3/5}.
\]

The semiprime coefficient cutoff is

\[
X\asymp U=Q^{2\beta}.
\]

The source parameter is

\[
D_R=R/\sqrt X
=Q^{3/5-\beta+o(1)}.
\]

Since `beta<7/12`, uniformly on the whole M2 strip

\[
3/5-\beta\ge 1/60+o(1),
\]

and

\[
\frac{R^2}{X}=Q^{6/5-2\beta+o(1)}
\ge Q^{1/30+o(1)}.
\]

Finite rational arithmetic independently verified the exact margins `1/60` and `1/30`.

Consequences for large `Q`:

1. `X<=R^2(log R)^-8`;
2. with the **correct** `z=exp((loglog R)^5)`, also `X<=R^2 z^-2`;
3. `log D_R\asymp log Q` with a fixed constant lower margin.

Thus the printed theorem's true hypotheses have fixed-power room. G695's shorter statement `U<p_0^2Q^-epsilon` is a sufficient project shorthand, but the source-facing note should record the two displayed source inequalities.

**Verdict: length attachment PASS after statement REPAIR.**

## 6. Small-prime support hypothesis

For Iwaniec Theorem 2 choose

\[
P_{\rm small}=\prod_{\ell\le z}\ell,
\qquad z=\exp((\log\log R)^5).
\]

The physical coefficient is supported on

\[
u=p_1p_2,
\qquad p_i\asymp Q^\beta,
\qquad \beta>4/7.
\]

Since `z=Q^{o(1)}` and `p_i=Q^{\beta+o(1)}`, every supported `u` is coprime to `P_small` for all sufficiently large `N`.

For the composite conductor split `r=p_0s`, one also has `s\asymp Q^{2/5}` while each physical prime has exponent `>4/7`; hence no physical `p_i` can divide `s`. Therefore `|chi_s(u)|=1` on the physical support, not merely `<=1`.

Multiplying by the complementary character `chi_s(u)` does not alter support or the `l^2` norm.

**Verdict: support hypothesis PASS after correcting z.**

## 7. Exact CRT primitive-character factorization

Let `r=p_0s` be odd, squarefree and primitive-conductor, with `p_0` prime, `(p_0,s)=1`. Since `p_0\asymp Q^{3/5}` and `s\asymp Q^{2/5}`, coprimality is automatic at the scale level.

Every primitive character modulo `r` factors uniquely as

\[
\chi=\chi_0\chi_s,
\]

with `chi_0` nonprincipal modulo the prime `p_0` and `chi_s` primitive modulo `s`.

For odd squarefree `s`,

\[
\phi^*(s)=\prod_{p\mid s}(p-2).
\]

Thus for fixed `(s,chi_s)` the semiprime sequence seen by the varying prime modulus is exactly

\[
\sum_uc_u\chi_s(u)\chi_0(u),
\]

with coefficient sequence independent of `p_0`.

The fixed target factor `\overline{\chi(N)}` and the CRT Gauss/root-number phases are unit scalars on the primitive-numerator unit layer. They may remain attached until Cauchy and then disappear only inside the positive absolute square. They are not used twice.

**Verdict: CRT interface PASS.**

## 8. Additive-to-character Gauss normalization: no hidden p factor

Iwaniec Theorem 2 is stated additively. For a prime `p`, let

\[
F(a)=\sum_uc_u\chi_s(u)e(au/p).
\]

For nonprincipal `chi_0 mod p`, Gauss inversion gives

\[
\sum_uc_u\chi_s(u)\chi_0(u)
=\tau(\overline{\chi_0})^{-1}
\sum_{a\bmod p}^{*}\overline{\chi_0(a)}F(a),
\]

and `|tau(chi_0)|^2=p`. Summing over all nonprincipal characters and enlarging to all characters gives

\[
\sum_{\chi_0\ne\chi_0^{\rm princ}}
\left|\sum_uc_u\chi_s(u)\chi_0(u)\right|^2
\le
\frac{p-1}{p}
\sum_{a\bmod p}^{*}|F(a)|^2.
\]

Hence the passage from Theorem 2 to the nonprincipal prime-character moment costs **no extra power of p and no logarithm**. A finite check at primes 11,17,23 reproduced the expected inequality; this computation is diagnostic only.

This also explains why the standard `q/phi(q)` factor in the classical character large sieve is harmless for prime `q`.

**Verdict: Gauss normalization PASS.**

## 9. Hilbert/vector extension

For each fixed complementary coordinate

\[
\xi=(s,\chi_s,\text{fixed legal descendant/tensor data}),
\]

apply the scalar Iwaniec inequality to

\[
a_u^{(\xi)}=c_u\chi_s(u)\times(\text{fixed unit/support mask}).
\]

Then sum the resulting nonnegative inequalities over `xi`. This is the standard coordinatewise Hilbert extension; no cross-coordinate theorem is required.

The key legality condition is that the coefficient sequence for each coordinate is independent of the varying prime `p_0`. Bounded `p_0`-shell weights may be removed after squaring or handled by a predeclared finite smooth tensor. A genuinely `p_0`-dependent residue permutation may **not** be inserted.

**Verdict: vector extension PASS for fixed legal coordinates.**

## 10. Prescribed-factor density logs

Fix `J>=1` and a deterministic conductor cell

\[
r=p_0q_2\cdots q_J w\asymp Q,
\]

with `p_0\asymp Q^{3/5}`, each `q_i` prime in one prescribed fixed positive-power window, and `w` in the forced complementary interval. Roles are deterministic; multiplicity is not re-counted.

Elementary dyadic prime upper bounds give

\[
\boxed{\#\mathcal F_J\ll_J QL^{-J}.}
\]

Writing

\[
s=r/p_0\asymp S=Q^{2/5},
\]

and using `phi^*(s)<=s`, weighted prime sums give

\[
\boxed{
\sum_{s\in\mathcal S_J}\phi^*(s)
\ll_J S^2L^{-(J-1)}.
}
\]

For the concrete `J=2` cell

\[
p_0\asymp Q^{3/5},\qquad
q\asymp Q^{1/10},\qquad
w\asymp Q^{3/10},
\]

the exponents sum exactly to one. The `q` prime window contributes one `1/L`; the residual `w` is not assigned a fictitious prime-density factor.

Each freely restored conductor-prime scale would require `O(L)` constant-ratio dyadic positions, consuming the corresponding fixed-cell `1/L`. Therefore these are real prescribed-scale logs, not a covering theorem for unrestricted composites.

**Verdict: density ledger PASS.**

## 11. H moment

Because `H<r`, full character orthogonality on each fixed conductor is diagonal over the supported `h` interval. Primitive characters are a subset, so for normalized `a_h`,

\[
\sum_{\chi\bmod r}^{*}|H_\chi|^2
\le
\phi(r)\sum_h|a_h|^2
\ll \phi(r)H L^{C_H}.
\]

Summing over the prescribed conductor cell gives

\[
\boxed{
M_H(\mathcal F_J)
\ll Q^2H L^{-J+C_H}.
}
\]

No root-number or Mobius sign is used.

**Verdict: PASS.**

## 12. Semiprime moment

For each fixed `(s,chi_s)`, Iwaniec Theorem 2 with source prime scale `R=Q^{3/5}` and coefficient cutoff `X\asymp U` gives

\[
\sum_{p_0\asymp R}^{prime}
\sum_{\chi_0\bmod p_0\atop\chi_0\ne1}
\left|\sum_uc_u\chi_s(u)\chi_0(u)\right|^2
\ll
\frac{R^2}{L}\frac{U}{L^2}L^{C_P},
\]

because `log D_R\asymp L` and the two physical prime coefficients contribute `L^-2` before the square root.

Summing over complementary primitive coordinates yields

\[
\boxed{
M_U(\mathcal F_J)
\ll Q^2U L^{-(J+2)+C_P}.
}
\]

The negative logs are exactly:

- `J-1` from additional prescribed conductor-prime windows in `s`;
- one from Iwaniec's prime-modulus true-order factor `1/log D_R`;
- two from the physical semiprime coefficient norm.

No extra `1/log` is credited from primitive-character cardinality.

**Verdict: PASS.**

## 13. Gauss/totient coefficient and Cauchy

For primitive `chi mod r`,

\[
|\tau_r(\chi)|=\sqrt r.
\]

The exact character completion contributes

\[
\frac{|\tau_r(\chi)|}{\phi(r)}
=
\frac{\sqrt r}{\phi(r)}
=r^{-1/2}\frac r{\phi(r)}
\ll Q^{-1/2}\log\log Q.
\]

The `loglog` is a safe uniform maximum over squarefree composite conductors; it is not a negative log.

At the Cauchy step all unit phases `mu(r)`, root number, target character, and CRT Gauss phases are declared spent. Then

\[
|\mathfrak G_J|
\ll
Q^{-1/2}(\log\log Q)
M_H^{1/2}M_U^{1/2}.
\]

Since `U=QH`, the power identity is exact:

\[
Q^{-1/2}\sqrt{Q^2H\cdot Q^2U}=Q^2H.
\]

The log exponent is

\[
\frac{J+(J+2)}2=J+1.
\]

Thus for one normalized fixed legal tensor/descendant cell,

\[
\boxed{
|\mathfrak G_J|
\ll
Q^2H(\log\log Q)L^{-(J+1)+C_{\rm cell}}.
}
\]

**Verdict: PASS.**

## 14. Route125 restoration

The exact outer Poisson normalization contributes `H^-1`. The macroscopic Route125 physical coefficient contributes one positive logarithm `L` as explained in section 3. Therefore on a clean normalized cell (`C_cell=0`)

\[
H^{-1}\,L\,|\mathfrak G_J|
\ll
N(\log\log N)L^{-J}.
\]

In particular,

\[
\boxed{
J=2:\qquad
\mathcal B_{J=2}^{\rm clean}
\ll
N(\log\log N)L^{-2}
=o(N/L).
}
\]

The `J=1` clean cell is only `N(loglog N)/L`, so it is not itself a strict deletion at the `N/L` target.

**Verdict: the single Route125 log and H^-1 restoration PASS.**

## 15. Descendant restoration: required scope repair

Hostile-certified Route206 compresses large lift quotients to a polylogarithmic family. Route249/G571 shows that the small quotient and exact `(t,c)` descendants have at worst fixed logarithmic/harmonic restoration and must remain visible; in particular `c` may not be silently set to one.

G695 states that sufficiently large fixed `J` can absorb any fixed descendant/tensor log budget. As an exponent principle this is correct **provided** one has already proved a uniform bound

\[
L^{C_*}
\]

for restoring all legal descendant/tensor cells and verified that every such cell leaves the Iwaniec semiprime coefficient independent of the varying `p_0`.

G701 found no contradiction for the standard fixed/polylog scalar twists and support masks, but G695 does not replay every Route249 `(t,c)` layer against the Iwaniec coefficient. Therefore the strongest unconditional source-audited statement should be phrased per **fixed legal descendant/tensor cell**, with the global restoration stated as the following conditional bookkeeping corollary:

> If a specified descendant/localizer family is restored with total cost `L^{C_*}` and each cell preserves the modulus-independent semiprime coefficient interface, then choosing fixed `J>C_*+A` yields the corresponding prescribed-factor component at `O_A(NL^{-A})` up to `loglog`.

This is weaker and cleaner than asserting that full descendant uniformity has already been proved inside G695.

**Verdict: REPAIR / scope narrowing.**

## 16. Strongest source-legal prescribed-factor theorem

For any fixed `J>=1`, any deterministic squarefree primitive-conductor cell with

\[
p_0\asymp Q^{3/5}
\]

and `J-1` additional conductor primes in fixed prescribed positive-power windows, and any **fixed legal separated M2 descendant/tensor cell** for which the semiprime coefficient remains a modulus-independent sequence in `u=p_1p_2`, one has

\[
\boxed{
\mathfrak G_J
\ll
Q^2H(\log\log Q)
L^{-(J+1)+C_{\rm cell}}.
}
\]

After the one Route125 physical logarithm and the exact `H^-1` normalization,

\[
\boxed{
\mathcal B_J
\ll
N(\log\log N)
L^{-J+C_{\rm cell}}.
}
\]

The concrete clean `J=2` cell

\[
p_0\asymp Q^{3/5},\qquad
q\asymp Q^{1/10},\qquad
w\asymp Q^{3/10}
\]

therefore satisfies

\[
\boxed{
\mathcal B_2^{\rm clean}
\ll
N(\log\log N)L^{-2}=o(N/L).
}
\]

This is a genuine prescribed-factor component deletion. It is **not** a covering theorem for unrestricted composite near-primitive conductors.

## 17. Final classification

| Item | G701 verdict |
|---|---|
| task reference `Route350` for G695 | **REPAIR -> Route354** |
| Iwaniec 2022 source current / not withdrawn | **PASS** |
| G695 printed small-prime cutoff formula | **REPAIR** |
| physical semiprime coefficient length `U=P^2` | **PASS** |
| `sum|c_u|^2 << U/L^2` for normalized prime boxes | **PASS** |
| `H*P` inverse grouping as length `HP` | **FAIL / illegal** |
| use two same-orientation prime polynomials instead | **PASS** |
| `p0~Q^(3/5)` source length margin | **PASS**, exact margins `1/60`, `1/30` |
| correct small-prime support hypothesis | **PASS after z repair** |
| CRT primitive-character factorization | **PASS** |
| additive-to-character Gauss transform | **PASS; no hidden p factor** |
| Hilbert/vector extension | **PASS coordinatewise** |
| prescribed conductor density logs | **PASS** |
| primitive-character count gives extra uniform log | **NO** |
| Gauss/totient `Q^-1/2 loglog Q` maximum | **PASS** |
| physical Route125 `L` and `H^-1` restoration | **PASS** |
| clean `J=2` prescribed cell deletion | **PASS** |
| arbitrary fixed-J clean cell theorem | **PASS** |
| fully restored all-descendant arbitrary-log theorem already proved in G695 | **REPAIR / not fully replayed** |
| unrestricted composite near-primitive family | **OPEN** |
| whole M2 | **OPEN** |
| Goldbach | **OPEN** |

## 18. Bottom line

The G695 mechanism is not a false positive. The exact source-legal reason it works is narrow and robust: the two physical prime polynomials form a modulus-independent semiprime sequence of length `P^2`; a designated conductor prime `p_0=Q^(3/5)` is genuinely longer than the square root of that sequence by a fixed power; the physical support is automatically free of the correct Iwaniec small-prime product; CRT leaves the complementary primitive character as a harmless Hilbert coordinate; and Gauss inversion to prime characters introduces no hidden `p_0` factor.

The repairs are about exact source wording and theorem scope, not the clean component estimate. The correct maintained promotion is therefore a **source-audited prescribed-factor component theorem**, with the clean `J=2` cell deleted and full descendant restoration stated only with an explicit verified log budget/uniformity hypothesis.

Goldbach remains OPEN.

## 19. Completion hash

RESULT.md SHA-256: `f162afc9901188922f5d0218a537a0ea2c6799e27d19c8caa5f35750ed9bf7c5`
Secret scan: PASS. Scope validation: PASS.

