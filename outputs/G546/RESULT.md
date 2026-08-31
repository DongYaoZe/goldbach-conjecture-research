# G546 RESULT — repaired hostile certification of the proper-projector M^-2 tail

Date: 2026-08-31
Status: **REPAIR. The G536 tail theorem survives, but its displayed all-character large-sieve step is not legal as written. Goldbach remains OPEN.**

## Verdict

G546 was run as a blind duplicate. Before reading G536 or Routes231/233/234, it independently derived the proper-projector dyadic block estimate and froze that derivation in `PROVISIONAL.md`.

Blind provisional SHA-256:

```text
b20525e78109616e8df50955a202527730255534a4cbc226aa45bc8164ac7e0a
```

The independent derivation confirms the main mathematical conclusion:

\[
\boxed{
\mathfrak C(M)
\ll
Q^2H\,M^{-2}(\log N)^C
}
\]

on the full conductor-large-sieve range

\[
\boxed{M^3H\le Q}
\]

(with the usual fixed-margin convention at theorem boundaries), and therefore

\[
\boxed{
\forall A\ \exists B(A):\quad
m>(\log N)^{B(A)}
\implies
\text{proper-projector tail}
=O_A(Q^2H(\log N)^{-A})
}
\]

before the Route125 `H^{-1}` prefactor. After restoring that prefactor, the physical tail is

\[
\boxed{O_A(N(\log N)^{-A}).}
\]

However, G536's proof of this conclusion uses a primitive-sized multiplicative large-sieve estimate after expanding into **all** characters modulo `d`. That displayed estimate is false for generic all-character families, and Vaughan's cited theorem is primitive-only. The proof therefore requires a genuine repair.

The repair is exact and preserves the theorem: decompose every character modulo squarefree `d` by its true primitive conductor, keep the induced Gauss normalization

\[
\tau_d(\chi)=\mu(c)\chi^*(c)\tau_r(\chi^*),
\qquad d=rc,
\]

apply Vaughan's primitive large sieve only to `chi* mod r`, and then sum the conductor lift `c` in three ranges. This supplies precisely the missing suppression for principal and imprimitive characters.

Thus G546 classifies G536 as:

\[
\boxed{\textbf{REPAIR, not PASS and not FAIL.}}
\]

The component theorem is salvageable and, after the repair below, hostile-certified in a stronger form. Fixed/small proper quotients, especially `m=3`, remain critical. The primitive `m=1` M2 face remains untouched.

Goldbach remains OPEN.

---

## 1. Exact M2 proper-projector block

Use the hostile-certified G535/G517 conductor-lift algebra. On the balanced residual-free M2 geometry,

\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2},\qquad
P=N^{\beta/2},\qquad
P^2=QH,
\qquad
\frac47<\beta<\frac7{12}.
\]

For a dyadic proper quotient

\[
m\asymp M,
\]
write

\[
q=dm,
\qquad
 d\asymp D:=Q/M.
\]

One separated Route125 localizer contributes the exact signed block

\[
\boxed{
\begin{aligned}
\mathfrak C(M)
={}&
\sum_{m\asymp M}^{sf}
\frac{\mu(m)}{\phi(m)}
\sum_{\substack{d\asymp D\\(d,m)=1}}^{sf}
\mu(d)
\sum_{h\asymp H}
\sum_{p_1,p_2\asymp P}
W_{dm,h}(p_1p_2)\\
&\qquad\qquad\times
 e_d\!\left(Nh\overline{mp_1p_2}\right),
\end{aligned}}
\tag{1}
\]

with the inherited physical-unit, squarefree and coprimality conditions retained.

The nonprimitive conductor-lift aggregate is the **negative** of the sum of these `m>1` proper faces. G546 estimates only this proper-projector coordinate and does not infer any deletion of the primitive `m=1` face.

The original Route125 off-zero Poisson prefactor is

\[
H^{-1};
\]

it is restored only after the unnormalized estimate is proved.

---

## 2. Localizer legality

The transformed Route125 weight is smooth on a compact dyadic box. As in the certified tensor-localizer treatment, its dependence on

\[
(d,m,h,p_1,p_2)
\]
can be written, after a truncated Fourier/Mellin expansion, as a polylogarithmically controlled superposition of products of one-variable weights. The discarded transform tail is arbitrary-log small, and Abel summation handles sharp endpoints.

This separation is done **before** grouping `m` into the product variable below. Therefore no hidden `d`-dependent coefficient is introduced into the multiplicative large sieve.

All power statements below are for one separated tensor; the tensor family costs only `(log N)^C`.

---

## 3. Group `v=m p_1p_2` before Cauchy

Define linearly

\[
\boxed{
 b_v
:=
\sum_{\substack{mp_1p_2=v\\m\asymp M,\ p_i\asymp P}}
\frac{\mu(m)}{\phi(m)}c(m,p_1,p_2),
}
\tag{2}
\]

where `c` contains the separated localizers and all one-variable arithmetic masks.

The support has length

\[
X\asymp MP^2=MQH.
\tag{3}
\]

The large-sieve range derived below is

\[
M^3H\le Q,
\qquad
M\le T:=(Q/H)^{1/3}=N^{(1-\beta)/3}.
\tag{4}
\]

Throughout this range,

\[
P/M
\ge
N^{1/7+o(1)}
\]

uniformly on `4/7<=beta<=7/12`, since

\[
\frac\beta2-rac{1-\beta}{3}
=rac{5\beta-2}{6}\ge\frac17.
\]

Therefore `m` cannot contain a `P`-scale prime. Given `v`, the two `P`-scale prime factors are determined up to interchange. Hence the representation multiplicity in (2) is actually `O(1)` in the relevant range; no divisor-function-sized family is required.

Using

\[
\frac1{\phi(m)}
\ll
\frac{(\log\log N)^{O(1)}}M
\]

on `m~M`, and absorbing the prime/log/localizer weights into a fixed power of `log N`, one gets

\[
\boxed{
\sum_v|b_v|^2
\ll
\frac{P^2}{M}(\log N)^{C_0}
=
\frac{QH}{M}(\log N)^{C_0}.
}
\tag{5}
\]

Squarefree and coprimality restrictions only lower the norm.

This grouping is essential. If `m` is frozen before Cauchy and then triangle-summed, the second `M^{-1/2}` in (5) is lost and the final `M^{-2}` does not emerge.

---

## 4. Exact reciprocal character expansion

On the retained primitive-numerator/unit layer,

\[
(Nh,d)=1,
\qquad
(v,d)=1.
\]

Define

\[
\tau_d(\chi)
:=
\sum_{x\bmod d}\chi(x)e_d(x).
\]

Finite character orthogonality gives exactly

\[
\boxed{
 e_d(Nh\bar v)
=
\frac1{\phi(d)}
\sum_{\chi\bmod d}
\tau_d(\chi)
\overline{\chi(Nh)}\chi(v).
}
\tag{6}
\]

The formula is not extended to nonunit numerator layers. Those are separate gcd/descent components and are not silently absorbed by G546.

---

## 5. Exact Gauss normalization for primitive, imprimitive and principal characters

Let a character `chi mod d` be induced by a primitive character `chi* mod r`, with squarefree

\[
d=rc,
\qquad
(r,c)=1.
\]

The exact induced Gauss identity is

\[
\boxed{
\tau_d(\chi)
=
\mu(c)\chi^*(c)\tau_r(\chi^*).
}
\tag{7}
\]

For primitive `r>1`,

\[
|\tau_r(\chi^*)|=\sqrt r.
\]

For `r=1`, the unique primitive character has `tau_1=1`; in particular the principal character modulo squarefree `d` has

\[
\boxed{
\tau_d(\chi_0)=\mu(d).
}
\tag{8}
\]

The outer proper-projector sign `mu(d)` in (1) combines with (7) as

\[
\boxed{
\mu(d)\tau_d(\chi)
=
\mu(r)\chi^*(c)\tau_r(\chi^*).
}
\tag{9}
\]

This is the crucial normalization. The imprimitive lift `c` retains the explicit factor `1/phi(c)`, and the Gauss size is `sqrt(r)`, not `sqrt(d)`.

After tensor separation, (1) becomes an exact conductor sum

\[
\boxed{
\begin{aligned}
\mathfrak C(M)
={}&
\sum_c\frac1{\phi(c)}
\sum_{r:\,rc\asymp D}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(c)\overline{\chi^*(N)}\\
&\qquad\qquad\times
H_{\chi^*,c}B_{\chi^*,c}.
\end{aligned}}
\tag{10}
\]

The induced-character conditions `(h,c)=1` and `(v,c)=1` merely delete entries from the two coefficient sequences; their `L2` norms cannot increase.

---

## 6. Vaughan's theorem is primitive-only

The primary source checked in the blind phase is Robert C. Vaughan, *Math 571 Chapter 5: The Large Sieve* (2025), Theorem 4. In its theorem notation,

\[
\sum_{r\le R}
\frac r{\phi(r)}
\sum_{\chi^*\bmod r}^{*}
\left|\sum_n a_n\chi^*(n)\right|^2
\ll
(L+R^2)\sum_n|a_n|^2,
\tag{11}
\]

where the star denotes primitive characters and `L` is the sequence length.

This is the theorem used positively below.

For fixed conductor lift `c`, put

\[
R=D/c.
\]

Since

\[
\frac{\sqrt r}{\phi(r)}
=
\frac1{\sqrt r}\frac r{\phi(r)}
\ll
R^{-1/2}\frac r{\phi(r)}
\]

on `r~R`, Cauchy and (11) give

\[
\boxed{
|\mathfrak C_c(M)|
\ll
\frac1{\phi(c)}R^{-1/2}
(R^2+H)^{1/2}
(R^2+X)^{1/2}
\|a\|_2\|b\|_2
(\log N)^{C_1}.
}
\tag{12}
\]

Here

\[
\|a\|_2^2\ll H(\log N)^{C_1}.
\]

The conductor-one/principal part is included by its direct `r=1` version of the same bound.

---

## 7. Sum all conductor lifts without a hidden family loss

Because `X>=H`, set

\[
c_X:=D/X^{1/2},
\qquad
c_H:=D/H^{1/2}.
\]

Using

\[
1/\phi(c)\ll(\log\log N)^{O(1)}/c,
\]

the scalar factor in (12) splits into three ranges.

### Range I: `c<=c_X`

Both conductor-square terms dominate:

\[
F(c)
\ll
D^{3/2}c^{-5/2}.
\]

Hence

\[
\sum_{c\le c_X}F(c)
\ll
D^{3/2}(\log N)^{O(1)}.
\tag{13}
\]

### Range II: `c_X<c<=c_H`

Only `X` dominates:

\[
F(c)
\ll
D^{1/2}X^{1/2}c^{-3/2}.
\]

Thus

\[
\sum_{c_X<c\le c_H}F(c)
\ll
X^{3/4}(\log N)^{O(1)}.
\tag{14}
\]

This is at most `D^{3/2}` if

\[
X\le D^2.
\tag{15}
\]

### Range III: `c>c_H`

Both sequence lengths dominate:

\[
F(c)
\ll
D^{-1/2}(HX)^{1/2}c^{-1/2},
\]

so

\[
\sum_{c>c_H}F(c)
\ll
(HX)^{1/2}(\log N)^{O(1)}.
\tag{16}
\]

In the M2 scales

\[
X=MQH,
\qquad
D=Q/M.
\]

The single condition

\[
\boxed{M^3H\le Q}
\tag{17}
\]

implies both

\[
X\le D^2
\]

and

\[
HX\le D^3.
\]

Indeed

\[
X/D^2=M^3H/Q,
\]

and

\[
HX/D^3=M^4H^2/Q^2=(M^2H/Q)^2\le1.
\]

Therefore all primitive, imprimitive and principal characters together satisfy

\[
\boxed{
\mathfrak C(M)
\ll
D^{3/2}H^{1/2}\|b\|_2(\log N)^{C_2}.
}
\tag{18}
\]

No unproved principal-character cancellation and no generic all-character large-sieve theorem is used.

---

## 8. Exact `M^{-2}` algebra

Insert (5) into (18):

\[
\begin{aligned}
\mathfrak C(M)
&\ll
D^{3/2}H^{1/2}
\left(\frac{QH}{M}\right)^{1/2}
(\log N)^C\\
&=
\boxed{Q^2H M^{-2}(\log N)^C},
\end{aligned}
\tag{19}
\]

because `D=Q/M`.

The two powers of `M^{-1}` are now completely accounted for:

1. `D^{3/2}` contributes `M^{-3/2}`;
2. the grouped coefficient norm contributes `M^{-1/2}`;
3. summing every exact character conductor lift costs only logarithms.

This proves the G536 block claim in repaired form, and on the broader range

\[
\boxed{M\le(Q/H)^{1/3}}
\]

rather than only `M<=H polylog`.

---

## 9. Why G536's displayed all-character large-sieve step needs repair

After (its) all-character expansion, G536 states estimates of the form

\[
\sum_{d\asymp D}
\sum_{\chi\bmod d}
|S_\chi|^2
\ll
(D^2+X)\|a\|_2^2N^{o(1)}.
\tag{20}
\]

This is not Vaughan Theorem 4: the latter is primitive-only.

Moreover (20) is false for generic all-character sequences. Take `a_n=1` on an interval of length

\[
D\ll X\ll D^2.
\]

For prime `d~D`, the principal character modulo `d` is imprimitive of conductor `1`, and

\[
\left|\sum_{n\le X}\chi_0(n)\right|
\asymp X.
\]

There are `D^{1-o(1)}` such prime moduli, so the principal characters alone contribute

\[
\gg D^{1-o(1)}X^2.
\]

The right side of (20), when `D^2` dominates `X`, is only

\[
D^{2+o(1)}X.
\]

For example `X=D^{3/2}` gives a fixed-power contradiction.

This issue is relevant to the G536 M2 normalization: the grouped product length `X=MQH` can lie strictly between `D` and `D^2`. No special Möbius cancellation of the principal character was proved there.

The crude replacement

\[
|\tau_d(\chi)|\le\sqrt d
\]

for every imprimitive character destroys exactly the conductor suppression needed to control this family.

Equations (7)–(18) above supply the required repair.

---

## 10. Direct large-M handoff

From the original block (1), absolute values give

\[
\boxed{
\mathfrak C(M)
\ll
\frac{Q^2H^2}{M}(\log N)^{C_3}.
}
\tag{21}
\]

Indeed:

- the `m~M` family with `1/phi(m)` has only polylogarithmic total mass;
- the `d` family has length `Q/M`;
- the h family has length H;
- the prime-pair family has size at most `P^2=QH` up to log weights.

Relative to the critical unnormalized scale `Q^2H`, (21) is saving as soon as

\[
M\gg H(\log N)^K.
\]

Let

\[
T=(Q/H)^{1/3}.
\]

The two ranges overlap by a fixed power throughout the M2 interval:

\[
\frac TH
=N^{(5/2-4\beta)/3}.
\]

At the hostile top `beta=7/12`,

\[
\boxed{T/H=N^{1/18}.}
\tag{22}
\]

So no transition collar is left uncovered.

The modulus-one face `d=1` occurs only at the far large-M end. It is retained in the exact projector and then bounded directly by (21); no oscillation modulo one is claimed.

---

## 11. Dyadic tail theorem

Because the relevant losses are genuine fixed powers of `log N`, for every requested `A>0` there is a `B=B(A)` such that the dyadic sum of (19) over

\[
(\log N)^B<M\le T
\]

is

\[
O_A(Q^2H(\log N)^{-A}).
\]

For `M>=T`, (21) is already fixed-power smaller because of (22).

Hence the complete literal proper-projector tail satisfies

\[
\boxed{
\sum_{m>(\log N)^B}^{proper}
\cdots
=
O_A(Q^2H(\log N)^{-A}).
}
\tag{23}
\]

Restoring the Route125 factor `H^{-1}` gives

\[
\boxed{
O_A(Q^2(\log N)^{-A})
=O_A(N(\log N)^{-A}).
}
\tag{24}
\]

Therefore the remaining nonprimitive M2 theorem may be compressed to

\[
\boxed{2\le m\le(\log N)^{B(A)}.}
\tag{25}
\]

This is a genuine hostile-certified component reduction after the repair.

---

## 12. Principal / imprimitive / nonunit / zero-frequency guardrails

### Principal character

The principal character is not discarded. For squarefree `d`, its Gauss sum is

\[
\tau_d(\chi_0)=\mu(d),
\]

so after multiplication by the outer `mu(d)` its exact coefficient is `1/phi(d)`, not `d^{-1/2}`. It is included in the `r=1` part of the repaired conductor sum.

### Imprimitive characters

Every imprimitive character is kept with its exact `1/phi(c)` lift factor and primitive Gauss size `sqrt(r)`. No generic all-character theorem is invoked.

### Nonunit layers

The multiplicative Fourier identity requires the retained primitive/unit block. Layers with `(Nh,d)>1` are separate descended components and are not inferred small here. Likewise the reciprocal inverse requires `(v,d)=1`; the exact physical coprimality is preserved.

### Zero frequency

The dyadic block has `|h|~H>0`. The `h=0` principal/zero-frequency contribution is a distinct Route125 component and is not deleted by G546.

### Localizer

Tensor/Mellin separation is done before product grouping and Cauchy. The localizer family costs only logarithms and does not alter the `M` exponents.

### Fixed target

The adversarial even target `N` remains fixed. It appears as a unit character twist and is never averaged.

---

## 13. Fixed and small `m`: why `m=3` survives

For a fixed proper quotient `m_0`, (19) gives only

\[
\mathfrak C(m_0)
\ll_{m_0}
Q^2H(\log N)^C,
\]

which is critical up to logarithms. The factor `m_0^{-2}` is a constant, not an asymptotic saving.

The hostile-certified G535/G517 atom makes this explicit. On the adversarial family `N=2^k`, with

\[
q=3p,
\]

the `s=m=3` kernel contains

\[
-\frac12 e_p\!\left(b\overline{3a}\right)
-
\frac1{2(p-1)},
\]

so the leading coefficient tends to magnitude `1/2`.

Therefore:

\[
\boxed{
\text{the tail theorem does not delete }m=3
\text{ or any fixed small proper quotient.}
}
\]

No primitive-M2 conclusion follows.

---

## 14. Comparison with G536 / Routes231,233,234

The post-freeze comparison gives:

- G536's exact proper block: **agrees**;
- grouped coefficient energy `U/M`: **agrees, and G546 sharpens the representation multiplicity to O(1) in the legal range**;
- final `M^{-2}` algebra: **agrees**;
- direct absolute handoff: **agrees**;
- `H^{-1}` Route125 restoration: **agrees**;
- polylogarithmic literal-`m` tail: **agrees**;
- fixed `m=3` obstruction: **agrees**;
- G536's all-character large-sieve equations (17)–(18): **REPAIR REQUIRED**;
- the parent Routes231/233/234 classification of G536 as a one-child candidate pending independent audit: **appropriate**;
- after G546, the repaired tail theorem may be promoted as an independently hostile-checked component reduction, with the conductor-normalized proof replacing the all-character shorthand.

G546 also shows that the repaired block estimate is valid on the wider region

\[
M^3H\le Q,
\]

although this does not improve the ultimate tail threshold: all `m>polylog(N)` were already removable once the large-M handoff was available.

---

## 15. Classification table

| Claim | G546 verdict |
|---|---|
| exact proper-projector block with `mu(d)mu(m)/phi(m)` | **PASS / hostile-certified input** |
| group `v=mp1p2` before Cauchy | **REQUIRED and legal** |
| representation multiplicity in legal range | **O(1), stronger than generic divisor-bounded** |
| grouped coefficient `L2^2 << (QH/M) log^C N` | **PROVED** |
| reciprocal multiplicative-character expansion | **PROVED exact on unit layer** |
| induced Gauss normalization | **PROVED / standard exact identity** |
| principal character has Gauss size `sqrt(d)` | **NO; exact size is 1 for squarefree d** |
| all imprimitive chars may be treated as primitive mod d with a standard large sieve | **NO / INVALID** |
| G536 displayed all-character large-sieve step | **REPAIR REQUIRED** |
| conductor-by-conductor primitive large sieve | **LEGAL; Vaughan Thm. 4** |
| full principal+imprimitive+primitive conductor family costs a positive power | **NO; three-range c-sum costs only logs under `M^3H<=Q`** |
| repaired block bound `C(M)<<Q^2HM^-2 log^C N` | **PROVED COMPONENT LEMMA** |
| repaired legal range | **`M^3H<=Q`** |
| direct large-M bound `Q^2H^2/M` | **PROVED** |
| two ranges overlap up to `beta=7/12` | **YES; worst gap `N^{1/18}`** |
| literal tail `m>log^B N` arbitrary-log negligible | **PROVED AFTER REPAIR** |
| Route125-restored tail | **`O_A(N log^{-A}N)`** |
| fixed `m=3` asymptotically negligible | **NO** |
| all proper-projector terms deleted | **NO** |
| all nonprimitive lifts deleted | **NO; reduced to small/polylog m theorem** |
| primitive M2 face | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 16. Provenance

Blind inputs:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
54e5c593be77c7d97470b9ff00c36ee913ffe9f73c25f6301b14831f403686c8  tasks/G546.md
2f10f721935c34274b86dc8959599b6ece4854da56f048fc72caf29bdc05eff8  outputs/G535/RESULT.md
7bd1deff406d08178a7c05e2ca2e05e0e2c15a023b3a2aa07bc14636200dc331  outputs/G517/RESULT.md
971edaed58c2c0f6637cd5d6500f9b44e090a73644613ce5e50680ab3a52276b  synthesis/PARENT_ROUTE_225_M2_incidence_proper_projector_and_mixed_variance_frontier.md
35d4afb3260b4b1ea8134b62c3d45f8cf137d419d1908288cc47d5f3ce9ff91d  outputs/G450/sources/vaughan_large_sieve.txt
```

Frozen blind provisional:

```text
b20525e78109616e8df50955a202527730255534a4cbc226aa45bc8164ac7e0a  outputs/G546/PROVISIONAL.md
```

Post-freeze comparison inputs:

```text
1a56250153968047fea47fb3564ed60ff1c9ba6a0631aff4a5e7cca37876c48d  outputs/G536/RESULT.md
64ee0b508b98a5a07ff4965f804fff8f4a19b29744be07627106c729e952d282  outputs/G536/TRACE.md
4d1c238675c7f76c6da4592150be5dc08154601482e1f4fc0d09a63794de068d  synthesis/PARENT_ROUTE_231_M2_wave20_projector_incidence_spectral_frontier.md
95556f740dd0d980c9f4b5d07333c2dc6301f2a33ab35de6f26e8b1b4a38eb3a  synthesis/PARENT_ROUTE_233_wave20_closeout_live_frontier.md
64ae8bd059f1db1c45c4201f7bf74b02d9d90dd29c1a4d66e75ba32dce522ca7  synthesis/PARENT_ROUTE_234_wave20_late_return_correction_and_wave21_launch.md
7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07  outputs/G418/RESULT.md
```

No target averaging is used. No withdrawn source is used. No Lean/lake or push is performed.

Because the G546 task explicitly forbids Python and Python LWS CLI during the current infrastructure repair, durable registry completion is deferred and recorded in TRACE rather than attempted after the task was read.

---

## Bottom line

G536 found a real component theorem, but the proof interface needs one nontrivial correction:

\[
\boxed{
\text{do not apply a primitive-sized large sieve directly to all characters.}
}
\]

Keep the true conductor of every character and the exact induced Gauss normalization. After that repair,

\[
\boxed{
\mathfrak C(M)
\ll
Q^2H M^{-2}(\log N)^C
}
\]

holds on `M^3H<=Q`, and the complete proper-projector tail `m>polylog(N)` is arbitrary-log negligible after the large-M handoff.

The remaining nonprimitive obstruction is genuinely concentrated on finitely/polylogarithmically many small proper quotients, with `m=3` already constant-strength.

**Goldbach remains OPEN.**
