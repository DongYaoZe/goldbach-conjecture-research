# G701 RESULT — hostile source audit of the G695 Iwaniec composite-conductor attachment

Date: 2026-08-31  
Durable child: `goldbach-g701-260831`  
Logical session: `s_ef805076d379c02c64fa4630`

## Verdict

\[
\boxed{\textbf{REPAIR: CORE PRESCRIBED-FACTOR COMPONENT PASSES SOURCE AUDIT; FULL DESCENDANT PROMOTION MUST BE NARROWED}}
\]

G701 directly audits the G695 composite near-primitive M2 construction against Henryk Iwaniec's 2022 prime-moduli large sieve and the exact physical M2 semiprime coefficient.

The main G695 mechanism is **not refuted**. After exact repairs, the following source-legal component theorem survives:

> Fix a deterministic squarefree primitive-conductor cell with one designated prime factor
> \[
> p_0\asymp Q^{3/5},
> \]
> `J-1` further conductor primes in fixed prescribed positive-power windows, and a fixed legal separated M2 descendant/tensor cell whose grouped semiprime coefficient remains independent of the varying prime modulus `p_0`. Then
> \[
> \boxed{
> \mathfrak G_J
> \ll
> Q^2H(\log\log Q)
> (\log N)^{-(J+1)+C_{\rm cell}}.
> }
> \tag{0.1}
> \]
> After restoring the single macroscopic Route125 logarithm and the exact `H^{-1}` normalization,
> \[
> \boxed{
> \mathcal B_J
> \ll
> N(\log\log N)
> (\log N)^{-J+C_{\rm cell}}.
> }
> \tag{0.2}
> \]

In particular, the clean concrete `J=2` prescribed cell

\[
\boxed{
p_0\asymp Q^{3/5},\qquad
q\asymp Q^{1/10},\qquad
w\asymp Q^{3/10},\qquad
r=p_0qw
}
\tag{0.3}
\]

satisfies

\[
\boxed{
\mathcal B_2^{\rm clean}
\ll
N(\log\log N)(\log N)^{-2}
=o(N/\log N).
}
\tag{0.4}
\]

This is a genuine prescribed-factor component deletion. It does **not** cover unrestricted squarefree composite near-primitive conductors, and it does not prove whole M2 deletion.

Three repairs are required.

1. **Route-number repair.** `tasks/G701.md` says “G695/Route350”, but current Route350 is an unrelated H4 `z=un` candidate. G695 was integrated as **Route354**.
2. **Iwaniec small-prime cutoff repair.** G695 states the auxiliary cutoff incorrectly. The printed 2022 source example uses
   \[
   z=\exp((\log\log R)^5),
   \]
   not `exp((loglog R)/5)`. The application still works because the designated-prime length margin is a fixed power.
3. **Descendant-scope repair.** G695's assertion that arbitrary fixed `J` automatically absorbs the *fully restored* Route249 descendant family is too broad unless every exact `(t,c)` cell is replayed against the Iwaniec coefficient and shown to preserve modulus-independence. The unconditional theorem certified here is per fixed legal descendant/tensor cell. A full-restoration arbitrary-log corollary is valid only after an explicit total `L^{C_*}` restoration bound and uniform modulus-independence are verified.

The core CRT + prime-large-sieve argument, the physical semiprime length, all decisive logarithmic factors, the Gauss/totient normalization, and the clean `J=2` deletion survive.

\[
\boxed{\text{M2 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Correct route and maintained M2 anatomy

The task's reference to Route350 is stale/mistyped. Current Route350 is the H4 short-exceptional finite `z=un` compression. The G695 construction is recorded in

`PARENT_ROUTE_354_candidate_M2_prescribed_composite_conductor_deletion.md`.

The maintained balanced M2 strip is

\[
\frac47<\beta<\frac7{12},
\qquad
Q=N^{1/2},
\qquad
P=Q^\beta,
\qquad
H=Q^{2\beta-1},
\qquad
U=P^2=QH.
\tag{1.1}
\]

A separated residual-free Route125 block has the physical form

\[
H^{-1}
\sum_{q\sim Q}\mu(q)
\sum_{h\sim H}
\sum_{p_1,p_2}
W\,e_q(Nh\overline{p_1p_2}),
\tag{1.2}
\]

and after exact conductor decomposition the near-primitive primitive-conductor moment is schematically

\[
\mathfrak G_{\rm near}
=
\sum_{r\sim Q}^{sf}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}.
\tag{1.3}
\]

The fixed adversarial target `N` is retained throughout. No target average is introduced.

**Classification:** hostile-certified project input + route metadata repair.

---

## 2. Exact physical semiprime coefficient and true length

The material character factors have orientations

\[
H_\chi
=
\sum_{h\asymp H}a_h\overline{\chi(h)},
\qquad
P_{i,\chi}
=
\sum_{p\asymp P}b_i(p)\chi(p).
\tag{2.1}
\]

The two prime polynomials have the same orientation, so they can be grouped as an ordinary modulus-independent Dirichlet polynomial:

\[
P_{1,\chi}P_{2,\chi}
=
\sum_{u\asymp U}c_u\chi(u),
\qquad
U=P^2.
\tag{2.2}
\]

For separated prime boxes, unique factorization gives bounded ordered representation multiplicity. For one normalized tensor,

\[
\boxed{
\sum_u|c_u|^2
\ll
U(\log P)^{-2}L^{C_0},
\qquad L=\log N.
}
\tag{2.3}
\]

The coefficient cutoff facing Iwaniec is therefore

\[
\boxed{X\asymp U=P^2,}
\tag{2.4}
\]

not `HP`.

### Why `H_\chi P_{1,\chi}` cannot be grouped at length `HP`

One has

\[
H_\chi P_{1,\chi}
=
\sum_{h,p}a_hb_1(p)
\chi(p\bar h),
\tag{2.5}
\]

where `bar h` is the inverse modulo the varying conductor prime. Thus there is no modulus-independent integer coefficient sequence supported on `n\ll HP`.

Consequently the tempting condition obtained from `HP<p_0^2` is not source-legal. G695 correctly discarded it and used the two-prime coefficient instead.

**Verdict:** true length `P^2` **PASS**; `HP` inverse grouping **FAIL / illegal**.

---

## 3. Primary source and exact Iwaniec hypotheses

Positive source:

Henryk Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), 2337–2354.

Local primary PDF SHA-256:

`86c22dd08687effb6e458e45c33ef4220f3f02860575eb488d87be6db29a568b`.

Theorem 2 is additive. In the source notation, with `L_s=log Q_s`,

\[
N_s\le Q_s^2L_s^{-8},
\qquad
D_s=Q_s/\sqrt{N_s},
\tag{3.1}
\]

and for coefficients supported on `(n,P_small)=1` it gives scale

\[
\frac{(1+\delta)Q_s^2}{\log D_s}
\sum|a_n|^2,
\tag{3.2}
\]

where

\[
\delta
=(\log\log Q_s)^{5/2}
\prod_{p\mid P_{\rm small}\atop p<D_s}
(1-1/p)^{1/2}.
\tag{3.3}
\]

For the standard all-small-primes choice

\[
P_{\rm small}=\prod_{p\le z}p,
\]

the source uses

\[
\boxed{z=\exp((\log\log Q_s)^5)}
\tag{3.4}
\]

and `N_s<=Q_s^2z^-2` to keep `delta=O(1)`.

G695's written threshold `exp((loglog R)/5)` is not the printed formula and must be repaired.

**Classification:** literature theorem + source-statement REPAIR.

---

## 4. The designated prime p0~Q^(3/5) has fixed source margin

Write the Iwaniec prime-modulus scale as

\[
R:=Q^{3/5}.
\]

The coefficient length is

\[
X\asymp U=Q^{2\beta}.
\]

Hence

\[
D_R=R/\sqrt X
=Q^{3/5-\beta+o(1)}.
\tag{4.1}
\]

At the hostile endpoint `beta=7/12`,

\[
\frac35-\frac7{12}=\frac1{60},
\tag{4.2}
\]

and

\[
\frac65-2\cdot\frac7{12}=\frac1{30}.
\tag{4.3}
\]

Thus uniformly on the full M2 strip,

\[
D_R\ge Q^{1/60+o(1)},
\qquad
R^2/X\ge Q^{1/30+o(1)}.
\tag{4.4}
\]

Therefore, for sufficiently large `N`, both printed source restrictions hold with room:

\[
X\le R^2(\log R)^{-8},
\qquad
X\le R^2z^{-2},
\tag{4.5}
\]

using the corrected `z` in (3.4). Also

\[
\log D_R\asymp\log Q\asymp L.
\tag{4.6}
\]

**Verdict:** G695's `p_0\asymp Q^{3/5}` length margin **PASS**, after writing the true source hypotheses explicitly.

---

## 5. Support away from small primes

The grouped coefficient is supported on

\[
u=p_1p_2,
\qquad p_i\asymp Q^\beta,
\qquad \beta>4/7.
\]

The corrected Iwaniec cutoff satisfies

\[
z=\exp((\log\log R)^5)=Q^{o(1)}.
\]

Thus all supported physical primes exceed `z` for sufficiently large `N`, so

\[
(u,P_{\rm small})=1.
\tag{5.1}
\]

In the split

\[
r=p_0s,
\qquad p_0\asymp Q^{3/5},
\qquad s\asymp Q^{2/5},
\]

each physical prime has exponent `beta>4/7>2/5`, so it cannot divide `s`. Therefore

\[
|\chi_s(u)|=1
\]

on the physical support, and multiplying `c_u` by `chi_s(u)` leaves both support and `l^2` norm unchanged.

**Verdict:** small-prime/coprimality hypothesis **PASS after cutoff repair**.

---

## 6. Primitive CRT counting and complementary character coordinate

For odd squarefree primitive conductor

\[
r=p_0s,
\qquad (p_0,s)=1,
\]

every primitive character factors uniquely as

\[
\chi=\chi_0\chi_s,
\tag{6.1}
\]

where `chi_0` is nonprincipal modulo prime `p_0` and `chi_s` is primitive modulo `s`.

For odd squarefree `s`,

\[
\phi^*(s)=\prod_{p\mid s}(p-2).
\tag{6.2}
\]

For fixed `(s,chi_s)`, the exact semiprime polynomial becomes

\[
\sum_uc_u\chi_s(u)\chi_0(u),
\tag{6.3}
\]

and the coefficient sequence is independent of the varying prime modulus `p_0`.

The target character, CRT Gauss factors and physical Möbius/root-number signs remain attached as unit phases until the later positive Cauchy step; after that they are not reused.

**Verdict:** primitive-character/CRT factorization **PASS**.

---

## 7. Additive-to-character transform has no hidden prime-modulus loss

Iwaniec's theorem is additive. For prime `p=p_0` define

\[
F(a)=\sum_uc_u\chi_s(u)e(au/p).
\]

For every nonprincipal `chi_0 mod p`, Gauss inversion gives

\[
\sum_uc_u\chi_s(u)\chi_0(u)
=
\tau(\overline{\chi_0})^{-1}
\sum_{a\bmod p}^{*}
\overline{\chi_0(a)}F(a).
\tag{7.1}
\]

Since

\[
|\tau(\chi_0)|^2=p,
\]

character orthogonality implies

\[
\sum_{\chi_0\ne1}
\left|\sum_uc_u\chi_s(u)\chi_0(u)\right|^2
\le
\frac{p-1}{p}
\sum_{a\bmod p}^{*}|F(a)|^2.
\tag{7.2}
\]

Thus passing from the additive theorem to the nonprincipal prime-character moment costs neither a power of `p` nor an extra logarithm.

A finite exact/numerical diagnostic at several small primes was consistent with (7.2); it is not used as proof.

**Verdict:** Gauss transform **PASS**.

---

## 8. Vector/Hilbert extension

Fix a complementary coordinate

\[
\xi=(s,\chi_s,\text{fixed legal descendant/tensor data}).
\]

Apply the scalar Iwaniec inequality to

\[
a_u^{(\xi)}=c_u\chi_s(u)\times(\text{fixed support/unit mask}),
\]

then sum the resulting nonnegative inequalities over `xi`.

This coordinatewise argument is exactly the Hilbert-valued extension needed by G695. It is legal because the coefficient for each coordinate is independent of the varying `p_0`.

It would cease to be automatic if an exact descendant inserted a genuinely `p_0`-dependent residue permutation or coefficient into the semiprime sequence; this is the source of the descendant-scope repair in Section 13 below.

**Verdict:** Hilbert/vector extension **PASS for fixed legal coordinates**.

---

## 9. Prescribed conductor-factor densities

Fix `J>=1` and one deterministic cell

\[
r=p_0q_2\cdots q_Jw\asymp Q,
\tag{9.1}
\]

where

- `p_0\asymp Q^{3/5}` is prime;
- each `q_i` is prime in one fixed positive-power dyadic window;
- `w` lies in the complementary scale;
- all roles are deterministic and factors squarefree/coprime.

Then elementary prime upper bounds give

\[
\boxed{
\#\mathcal F_J\ll_J QL^{-J}.
}
\tag{9.2}
\]

Writing `s=r/p_0\asymp S=Q^{2/5}` and using `phi^*(s)<=s`,

\[
\boxed{
\sum_{s\in\mathcal S_J}\phi^*(s)
\ll_J
S^2L^{-(J-1)}.
}
\tag{9.3}
\]

The clean `J=2` exponents are exactly

\[
3/5+1/10+3/10=1.
\]

The negative logarithms here arise from **prescribed prime scales**. If those factor scales are later allowed to move freely, `O(L)` dyadic scale positions restore the corresponding logarithms. Hence this is not a cover of all composite conductors.

**Verdict:** prescribed-factor density ledger **PASS**.

---

## 10. H moment and semiprime moment

Because `H<r`, full character orthogonality is diagonal on the physical `h` interval. Primitive characters are a subset, so

\[
\sum_{\chi\bmod r}^{*}|H_\chi|^2
\le
\phi(r)\sum_h|a_h|^2.
\]

Summing over the prescribed cell yields

\[
\boxed{
M_H(\mathcal F_J)
\ll
Q^2H L^{-J+C_H}.
}
\tag{10.1}
\]

For fixed `(s,chi_s)`, Iwaniec Theorem 2 plus (2.3) yields

\[
\sum_{p_0\asymp R}^{prime}
\sum_{\chi_0\bmod p_0\atop\chi_0\ne1}
\left|\sum_uc_u\chi_s(u)\chi_0(u)\right|^2
\ll
\frac{R^2}{L}
\frac{U}{L^2}
L^{C_P}.
\tag{10.2}
\]

Summing the complementary primitive coordinates with (9.3),

\[
\boxed{
M_U(\mathcal F_J)
\ll
Q^2U L^{-(J+2)+C_P}.
}
\tag{10.3}
\]

The negative logarithms in (10.3) have exact origins:

1. `J-1` from additional prescribed conductor primes in `s`;
2. one from Iwaniec's `1/log D_R`;
3. two from the physical semiprime `l^2` norm.

No extra logarithm is credited from primitive-character sparsity.

**Verdict:** moment ledger **PASS**.

---

## 11. Gauss/totient factor and Cauchy ledger

For primitive `chi mod r`,

\[
|\tau_r(\chi)|=\sqrt r.
\]

Hence

\[
\left|\frac{\tau_r(\chi)}{\phi(r)}\right|
=
\frac{\sqrt r}{\phi(r)}
\ll
Q^{-1/2}\log\log Q.
\tag{11.1}
\]

The `loglog` is a safe uniform loss from `r/phi(r)`, not a gain.

At the Cauchy step the unit phases `mu(r)`, root number, target character and CRT Gauss phases are spent. Therefore

\[
|\mathfrak G_J|
\ll
Q^{-1/2}(\log\log Q)
M_H^{1/2}M_U^{1/2}.
\tag{11.2}
\]

Using `U=QH`, the power ledger is exactly

\[
Q^{-1/2}
\sqrt{Q^2H\,Q^2U}
=Q^2H,
\tag{11.3}
\]

and the logarithmic exponent is

\[
\frac{J+(J+2)}2=J+1.
\tag{11.4}
\]

Thus (0.1) follows for a fixed legal cell.

**Verdict:** Gauss/totient and Cauchy ledger **PASS**.

---

## 12. Route125 restoration

On one macroscopic separated M2 tensor, the physical Route125 factor

\[
\frac{\log b\,\log f}{\log(mf)}
\]

has size `asymp L`, so restoring it costs one positive logarithm. The original Poisson normalization is exactly `H^{-1}`.

Consequently

\[
H^{-1}L\,|\mathfrak G_J|
\ll
N(\log\log N)L^{-J+C_{\rm cell}},
\]

which is (0.2).

For the clean `J=2` cell,

\[
\boxed{
\mathcal B_2^{\rm clean}
\ll
N(\log\log N)L^{-2}
=o(N/L).
}
\]

The clean `J=1` cell is only

\[
N(\log\log N)/L,
\]

which is boundary strength, not a strict deletion.

**Verdict:** Route125 physical-log and `H^{-1}` restoration **PASS**.

---

## 13. Required repair to descendant restoration

Route206 hostile-certifies polylog lift compression. Route249/G571 hostile-certify that primitive and polylogarithmically small proper quotient faces share one common-frequency geometry, but the exact numerator/coprimality descent retains `(t,c)` layers and may not silently set `c=1`.

G695 says that sufficiently large fixed `J` can absorb any fixed descendant/tensor logarithmic restoration budget. The **exponent bookkeeping principle** is sound, but the source-facing theorem needs one extra hypothesis:

> every restored descendant/tensor cell must preserve a modulus-independent semiprime coefficient sequence in the varying prime `p_0`.

G701 finds no obstruction for fixed scalar twists, unit masks and support restrictions. However, G695 does not independently replay every Route249 `(t,c)` cell against the Iwaniec theorem. Therefore it is too strong to claim that full descendant uniformity has already been established.

The source-legal formulation is:

- unconditional bound (0.1) for each fixed legal descendant/tensor cell;
- if a specified family is restored with total cost `L^{C_*}` **and** all its cells preserve the Iwaniec coefficient interface, then choosing fixed `J>C_*+A` gives the corresponding prescribed-factor component `O_A(NL^{-A})` up to the harmless `loglog`.

This is a theorem-scope repair, not a failure of the clean component.

**Verdict:** full descendant promotion **REPAIR**.

---

## 14. Primitive-character sparsity and signed phases do not give free logs

For odd squarefree `r`,

\[
\phi^*(r)=\prod_{p\mid r}(p-2),
\]

so the primitive-character proportion can be close to one when all prime factors are large. There is no uniform negative logarithm from primitiveness.

Likewise, after the positive Cauchy/Hilbert norm is taken,

\[
|\mu(r)\epsilon_r(\chi)v|^2=|v|^2.
\]

Thus the physical Möbius/root-number phases cannot be reused to obtain a second cancellation after positivity.

These G695 guardrails survive audit.

---

## 15. Strongest source-legal theorem certified by G701

Let `J>=1` be fixed. Consider a deterministic squarefree primitive-conductor component on the M2 strip with

\[
p_0\asymp Q^{3/5},
\]

`J-1` further conductor primes in fixed prescribed positive-power windows, and a fixed legal separated M2 descendant/tensor cell whose grouped semiprime coefficient is independent of the varying prime `p_0` and is supported away from the Iwaniec small-prime product.

Then

\[
\boxed{
\mathfrak G_J
\ll
Q^2H(\log\log Q)
L^{-(J+1)+C_{\rm cell}}.
}
\tag{15.1}
\]

After physical restoration,

\[
\boxed{
\mathcal B_J
\ll
N(\log\log N)
L^{-J+C_{\rm cell}}.
}
\tag{15.2}
\]

The concrete clean `J=2` cell in (0.3) is therefore deleted at the required scale.

No theorem here covers all free conductor-factor scales. The unrestricted squarefree composite near-primitive family remains the live M2 logarithmic wall.

---

## 16. Final classification

| Claim | G701 verdict |
|---|---|
| task's `Route350` reference matches G695 | **REPAIR -> Route354** |
| Iwaniec 2022 theorem usable/current | **PASS** |
| G695 small-prime cutoff formula is source-accurate | **REPAIR** |
| physical semiprime coefficient length is `U=P^2` | **PASS** |
| normalized `sum|c_u|^2 << U/L^2` | **PASS** |
| `H*P` can be grouped into length `HP` | **FAIL / illegal** |
| two same-orientation prime polynomials give legal coefficient | **PASS** |
| `p_0~Q^(3/5)` satisfies true source length hypotheses | **PASS** |
| exact margins `3/5-beta>=1/60`, `6/5-2beta>=1/30` | **PASS** |
| physical support avoids correct Iwaniec small-prime product | **PASS** |
| primitive CRT factorization/counting | **PASS** |
| additive-to-character Gauss normalization loses `p_0` | **NO; PASS with no such loss** |
| coordinatewise Hilbert/vector extension | **PASS for fixed legal cells** |
| prescribed conductor density logs | **PASS** |
| primitive-character cardinality gives another uniform log | **NO** |
| `sqrt(r)/phi(r) << Q^-1/2 loglog Q` | **PASS** |
| Route125 one positive log + `H^-1` restoration | **PASS** |
| clean `J=2` prescribed component is `o(N/L)` | **PASS** |
| arbitrary fixed-J theorem for fixed legal cells | **PASS** |
| full all-descendant arbitrary-log theorem already source-audited | **REPAIR / too broad** |
| unrestricted composite near-primitive conductor family | **OPEN** |
| whole M2 deletion | **NO** |
| Goldbach | **OPEN** |

---

## 17. Bottom line

G695's most important positive claim survives hostile source replay. The reason is precise: the two physical prime polynomials, unlike `H_\chi P_\chi`, form a genuine modulus-independent semiprime coefficient of length `P^2`; `p_0\asymp Q^{3/5}` leaves fixed-power room in Iwaniec's actual Theorem 2 hypotheses; the physical support automatically avoids the correct small-prime product; exact CRT makes the complementary primitive character a legal Hilbert coordinate; and Gauss inversion from additive phases to prime characters costs no hidden prime factor.

The repairs are real but local: correct the source cutoff, correct the route number, and narrow the fully-restored descendant statement until uniform modulus-independence is explicitly proved. The clean `J=2` prescribed composite-conductor component remains a genuine deletion.

\[
\boxed{\textbf{No whole M2 deletion is proved. Goldbach remains OPEN.}}
\]
