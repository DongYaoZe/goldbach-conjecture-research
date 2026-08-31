# G546 TRACE — blind duplicate and repair of the M2 proper-projector M^-2 tail

Date: 2026-08-31
Logical session: `s_6542be00c654e74d31d2f995`
Owned write scope: **only `outputs/G546/`**.

No Lean/lake. No push. After the task packet was read, no Git, Python, or Python LWS CLI was invoked, as explicitly required by G546. Goldbach remains OPEN.

## T00 — session / task / infrastructure guardrail

A fresh Local Shell MCP logical Goal session was created for G546.

Before `tasks/G546.md` had been successfully read, I guessed the durable child id `goldbach-g546-260831` from the current date and issued one Python-LWS bind command. It returned only

```text
unknown child dispatch: goldbach-g546-260831
```

and created no binding. The task packet then revealed the explicit infrastructure restriction:

> Git/Python are under repair: do not invoke git, python, or Python LWS CLI. Hash using PowerShell Get-FileHash; freeze RESULT read-only; note deferred registry completion if needed.

From that point onward the restriction was obeyed. No further Python-LWS binding/completion command was attempted. Durable registry completion is therefore deliberately deferred rather than blocking the mathematics.

Task SHA-256:

```text
54e5c593be77c7d97470b9ff00c36ee913ffe9f73c25f6301b14831f403686c8  tasks/G546.md
```

Protocol SHA-256:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
```

## T01 — blindness fence

G546 explicitly forbids reading the following before freezing `PROVISIONAL.md`:

- G536;
- Route231;
- Route233;
- Route234.

The blind phase used only:

- G535 hostile-certified conductor-lift/proper-projector algebra;
- G517 exact proper-projector coordinate;
- pre-G536 Parent Route225 M2 scale map;
- Vaughan, *Math 571 Chapter 5: The Large Sieve* (2025), cached text, Theorem 4.

Blind source hashes:

```text
2f10f721935c34274b86dc8959599b6ece4854da56f048fc72caf29bdc05eff8  outputs/G535/RESULT.md
7bd1deff406d08178a7c05e2ca2e05e0e2c15a023b3a2aa07bc14636200dc331  outputs/G517/RESULT.md
971edaed58c2c0f6637cd5d6500f9b44e090a73644613ce5e50680ab3a52276b  synthesis/PARENT_ROUTE_225_M2_incidence_proper_projector_and_mixed_variance_frontier.md
35d4afb3260b4b1ea8134b62c3d45f8cf137d419d1908288cc47d5f3ce9ff91d  outputs/G450/sources/vaughan_large_sieve.txt
```

Vaughan Theorem 4 was checked directly. Its displayed multiplicative large sieve is for **primitive characters**, with the `q/phi(q)` weight and conductor term `N+Q^2`.

## T02 — exact proper-projector dyadic block

On the balanced residual-free M2 scale,

\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad P=N^{\beta/2},
\qquad P^2=QH,
\qquad 4/7<\beta<7/12.
\]

For one proper-projector dyadic divisor `m~M`, put

\[
q=dm,\qquad d\asymp D:=Q/M.
\]

The exact signed block inherited from G535/G517 is

\[
\mathfrak C(M)
=
\sum_{m\asymp M}^{sf}\frac{\mu(m)}{\phi(m)}
\sum_{d\asymp D}^{sf}\mu(d)
\sum_{h\asymp H}
\sum_{p_1,p_2\asymp P}
W_{dm,h}(p_1p_2)
 e_d\!\left(Nh\overline{mp_1p_2}\right),
\tag{T02.1}
\]

with the exact `(d,m)=1`, physical-unit, squarefree and prime-box masks retained.

The nonprimitive conductor family is the **negative** of the complete proper-projector correction. G546 estimates the proper correction itself and does not infer primitive `m=1` deletion.

The original Route125 off-zero Poisson prefactor `H^{-1}` is kept outside until the end.

## T03 — localizer separation before the analytic inequality

The Route125 transformed weight is smooth on one compact dyadic box. As in the certified tensor-localizer treatment, a finite Fourier/Mellin expansion truncated at polylogarithmic frequencies separates its `(d,m,h,p_1,p_2)` dependence into products of one-variable weights, with arbitrary-log tail. Abel summation handles sharp dyadic/prime endpoints.

This step is important because the `m` variable must be grouped into `v=mp_1p_2` before Cauchy; an unseparated `dm` localizer would otherwise leave a hidden d-dependent coefficient.

All subsequent formulas are for one separated tensor. The fixed number/polylog family of tensor pieces is restored only at the end.

## T04 — group v=m p1 p2 before Cauchy

Define

\[
b_v
=
\sum_{mp_1p_2=v}
\frac{\mu(m)}{\phi(m)}c(m,p_1,p_2),
\tag{T04.1}
\]

with `m~M`, `p_i~P` and all one-variable squarefree/coprime/localizer masks included.

The natural support length is

\[
X\asymp MP^2=MQH.
\tag{T04.2}
\]

The legal large-sieve range found below is

\[
M^3H\le Q,
\qquad M\le T:=(Q/H)^{1/3}=N^{(1-\beta)/3}.
\tag{T04.3}
\]

In this range `M` is separated from `P` by a fixed power:

\[
\frac\beta2-\frac{1-\beta}{3}
=\frac{5\beta-2}{6}\ge\frac17.
\]

Hence m cannot contain a P-scale prime. Given v, the two P-scale prime factors are therefore determined up to swapping. The representation multiplicity in (T04.1) is O(1), rather than an uncontrolled divisor-function loss.

Using `phi(m)^{-1} << M^{-1}(log log N)^{O(1)}` on `m~M`, and only polylogarithmic prime/localizer weights,

\[
\boxed{
\|b\|_2^2
\ll
\frac{P^2}{M}(\log N)^{C_0}
=
\frac{QH}{M}(\log N)^{C_0}.
}
\tag{T04.4}
\]

Squarefree and coprimality masks only reduce this norm.

This is where the second half-power of M is created. Freezing m and triangle-summing after Cauchy would lose it.

## T05 — exact multiplicative Fourier expansion

On the retained primitive-numerator/unit layer,

\[
(Nh,d)=1,\qquad(v,d)=1.
\]

With

\[
\tau_d(\chi)=\sum_{x\bmod d}\chi(x)e_d(x),
\]
character orthogonality gives exactly

\[
\boxed{
 e_d(Nh\bar v)
=
\frac1{\phi(d)}
\sum_{\chi\bmod d}
\tau_d(\chi)\overline{\chi(Nh)}\chi(v).
}
\tag{T05.1}
\]

This formula is not used on nonunit numerator layers; those remain under their prior gcd/descent treatment.

## T06 — the key imprimitive/principal normalization

Let a character modulo squarefree d be induced by primitive `chi* mod r`, with

\[
d=rc,\qquad(r,c)=1.
\]

The exact induced Gauss identity is

\[
\boxed{
\tau_d(\chi)=\mu(c)\chi^*(c)\tau_r(\chi^*).
}
\tag{T06.1}
\]

For primitive `r>1`, `|tau_r(chi*)|=sqrt(r)`. For `r=1`, the unique primitive character has `tau_1=1`; hence the principal character modulo squarefree d has

\[
\tau_d(\chi_0)=\mu(d).
\]

Combining (T06.1) with the outer `mu(d)` from the proper block yields

\[
\boxed{
\mu(d)\tau_d(\chi)
=\mu(r)\chi^*(c)\tau_r(\chi^*).
}
\tag{T06.2}
\]

Thus the lift c carries `1/phi(c)` and the true Gauss size is `sqrt(r)`, not `sqrt(d)`.

After localizer separation, the block becomes exactly a sum over c and primitive characters:

\[
\begin{aligned}
\mathfrak C(M)
={}&
\sum_c\frac1{\phi(c)}
\sum_{r:\,rc\asymp D}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(c)\overline{\chi^*(N)}\\
&\qquad\qquad\times H_{\chi^*,c}B_{\chi^*,c},
\end{aligned}
\tag{T06.3}
\]

where induced-character nonunit masks simply remove terms from the h and v sequences.

This exact conductor split is the decisive repair later needed for G536.

## T07 — primitive large sieve at fixed conductor lift

Put `R=D/c`. For one c, use

\[
\frac{\sqrt r}{\phi(r)}
=r^{-1/2}\frac r{\phi(r)}
\ll R^{-1/2}\frac r{\phi(r)}.
\]

Cauchy with Vaughan Theorem 4 gives

\[
\boxed{
|\mathfrak C_c(M)|
\ll
\frac1{\phi(c)}R^{-1/2}
(R^2+H)^{1/2}(R^2+X)^{1/2}
\|a\|_2\|b\|_2
(\log N)^{C_1}.
}
\tag{T07.1}
\]

The c-dependent coprimality masks only lower the coefficient norms. The conductor-one/principal case is covered by the same limiting trivial estimate and may be kept explicitly.

## T08 — sum the entire imprimitive character family

Use `1/phi(c) << (log log N)^{O(1)}/c` and `X>=H`. Define

\[
c_X=D/X^{1/2},\qquad c_H=D/H^{1/2}.
\]

The scalar coefficient in (T07.1) has three ranges.

### I. c <= c_X

Both `R^2` terms dominate:

\[
F(c)\ll D^{3/2}c^{-5/2}.
\]

The c-sum is `O(D^{3/2})`.

### II. c_X < c <= c_H

Only the X length dominates:

\[
F(c)\ll D^{1/2}X^{1/2}c^{-3/2}.
\]

The c-sum is `O(X^{3/4})`, hence `O(D^{3/2})` if

\[
X\le D^2.
\]

### III. c > c_H

Both sequence lengths dominate:

\[
F(c)\ll D^{-1/2}(HX)^{1/2}c^{-1/2}.
\]

Summing to `c~D` gives `O((HX)^{1/2})`. In the M2 scales,

\[
X=MQH,\qquad D=Q/M,
\]
and the single condition

\[
\boxed{M^3H\le Q}
\tag{T08.1}
\]

implies both

\[
X\le D^2
\]
and

\[
HX\le D^3.
\]

Therefore the entire principal + imprimitive + primitive character family is bounded by

\[
\boxed{
\mathfrak C(M)
\ll
D^{3/2}H^{1/2}\|b\|_2(\log N)^{C_2}.
}
\tag{T08.2}
\]

No unproved cancellation in the principal character or in the Möbius coefficients is used.

## T09 — exact M^-2 algebra

Insert (T04.4) into (T08.2):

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
\tag{T09.1}
\]

because `D=Q/M`.

The exact origin of `M^-2` is:

- `M^-3/2` from `D^{3/2}`;
- `M^-1/2` from the grouped v coefficient L2 norm;
- no hidden conductor-lift family remains after T08.

This argument is valid on the broader range

\[
\boxed{M^3H\le Q},
\tag{T09.2}
\]

not merely `M<=H polylog`.

## T10 — large-M absolute handoff

Direct absolute values in the original block give

\[
\boxed{
\mathfrak C(M)
\ll
Q^2H^2M^{-1}(\log N)^{C_3}.
}
\tag{T10.1}
\]

Relative to the unnormalized theorem-facing scale `Q^2H`, this is saving once `M` exceeds H by logarithms.

Let

\[
T=(Q/H)^{1/3}.
\]

The large-sieve and direct ranges overlap by a fixed power:

\[
\frac TH
=N^{(5/2-4\beta)/3}.
\]

At the hostile top `beta=7/12`,

\[
\boxed{T/H=N^{1/18}}.
\]

Thus no transition gap exists.

## T11 — dyadic tail and physical normalization

All losses in T04–T10 are actual powers of `log N` (representation multiplicity is O(1) in the relevant range). Hence for every requested A one may choose B(A) so that the dyadic sum over

\[
m>(\log N)^B
\]
is

\[
\boxed{
O_A(Q^2H(\log N)^{-A})
}
\tag{T11.1}
\]

before the Route125 prefactor.

Restoring `H^{-1}` gives

\[
\boxed{
O_A(Q^2(\log N)^{-A})
=O_A(N(\log N)^{-A}).
}
\tag{T11.2}
\]

The remaining nonprimitive theorem is therefore supported on only

\[
2\le m\le(\log N)^B.
\]

## T12 — fixed/small quotient guardrail

For fixed `m_0`, (T09.1) gives only a fixed constant factor `m_0^{-2}` at the critical scale, not a quantity tending to zero.

The exact G535/G517 adversarial atom `q=3p`, `m=s=3` has leading coefficient magnitude tending to `1/2`. Therefore neither `1/phi(3)` nor the new `M^-2` block bound deletes `m=3` asymptotically.

No primitive-M2 deletion follows from the tail theorem.

## T13 — blind provisional freeze

Before reading G536/Routes231/233/234, the independent derivation was frozen read-only as

```text
outputs/G546/PROVISIONAL.md
SHA-256 b20525e78109616e8df50955a202527730255534a4cbc226aa45bc8164ac7e0a
```

The provisional verdict was PASS on the mathematical tail claim.

Only after this freeze was the blindness fence lifted.

## T14 — post-freeze comparison with G536 and parent routes

Post-freeze hashes:

```text
1a56250153968047fea47fb3564ed60ff1c9ba6a0631aff4a5e7cca37876c48d  outputs/G536/RESULT.md
64ee0b508b98a5a07ff4965f804fff8f4a19b29744be07627106c729e952d282  outputs/G536/TRACE.md
4d1c238675c7f76c6da4592150be5dc08154601482e1f4fc0d09a63794de068d  synthesis/PARENT_ROUTE_231_M2_wave20_projector_incidence_spectral_frontier.md
95556f740dd0d980c9f4b5d07333c2dc6301f2a33ab35de6f26e8b1b4a38eb3a  synthesis/PARENT_ROUTE_233_wave20_closeout_live_frontier.md
64ae8bd059f1db1c45c4201f7bf74b02d9d90dd29c1a4d66e75ba32dce522ca7  synthesis/PARENT_ROUTE_234_wave20_late_return_correction_and_wave21_launch.md
7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07  outputs/G418/RESULT.md
```

G536 agrees with the grouped coefficient norm, `M^-2` algebra, direct handoff, `H^{-1}` restoration, polylog tail, and fixed-m obstruction.

However its displayed large-sieve step (RESULT (17)–(18), TRACE T04) expands into **all characters modulo d**, uses the crude uniform bound `|tau_d(chi)|<=sqrt(d)`, and then asserts primitive-sized estimates

\[
\sum_{d\asymp D}\sum_{\chi\bmod d}|S_\chi|^2
\ll(D^2+X)\|a\|_2^2N^{o(1)}.
\tag{T14.1}
\]

Vaughan Theorem 4 does not state (T14.1): it sums primitive characters with `d/phi(d)` weight.

More seriously, (T14.1) is false for generic all-character sequences. Take `a_n=1` on an interval of length X with

\[
D\ll X\ll D^2.
\]

The principal character alone gives, for a positive proportion / prime subfamily of `d~D`,

\[
|S_{\chi_0}|\asymp X.
\]

Thus the all-character left side has size at least about

\[
D X^2/\log D,
\]

while the primitive-style right side is only

\[
D^2X\,D^{o(1)}.
\]

For e.g. `X=D^{3/2}`, their ratio is a fixed positive power. Hence a primitive theorem cannot simply be relabeled “all characters”.

In the actual M2 v-polynomial, `X=MQH` can indeed lie strictly between D and D^2, so this is not a vacuous source-interface issue. No special principal-character cancellation of the grouped `b_v` was established in G536.

G418 uses the same all-character shorthand; it therefore does not independently legalize G536's displayed step.

## T15 — repair of G536

The blind T06–T09 argument repairs the gap exactly:

1. keep each imprimitive character's exact conductor `r` and lift `c=d/r`;
2. use
   \[
   \tau_d(\chi)=\mu(c)\chi^*(c)\tau_r(\chi^*);
   \]
3. combine the outer `mu(d)` with this identity, leaving `1/phi(c)` and a primitive Gauss sum of size `sqrt(r)`;
4. apply Vaughan Theorem 4 only to the primitive `chi* mod r` family;
5. sum c in the three conductor ranges T08.

This gives the same desired

\[
\mathfrak C(M)\ll Q^2HM^{-2}(\log N)^C
\]

without any unproved principal/imprimitive cancellation, and in fact on the wider range `M^3H<=Q`.

Therefore G546's final verdict is **REPAIR**, not FAIL: the theorem survives, but its published one-child proof needs this conductor-normalized replacement for the all-character large-sieve step.

## T16 — failed optional finite guardrail commands

Two optional PowerShell loops intended only to numerically illustrate the principal-character counterexample timed out in the shell connector. They produced no mathematical data and are not used. The counterexample in T14 is the direct analytic argument.

## T17 — remaining component boundaries

- `d=1` / modulus one: keep it exact, then use T10; its contribution is power smaller.
- principal character: included exactly through conductor `r=1`; not replaced by a `sqrt(d)` Gauss bound.
- imprimitive characters: included through T06–T08.
- nonunit numerator layers: outside this proper primitive/unit block; no silent extension.
- zero frequency `h=0`: outside the material `|h|~H` block; not deleted here.
- localizers: separated before grouping/Cauchy, with only polylog cost.
- target N: fixed throughout; no target averaging.
- fixed `m=3`: still critical.
- primitive `m=1` M2 face: untouched.

## T18 — final work still to do

Write final `RESULT.md` with verdict REPAIR, freeze it read-only, hash with PowerShell `Get-FileHash`, validate owned files without Git/Python, run native secret scan, and finish the Local Shell logical Goal session.

Durable LWS registry completion remains deferred by the task's infrastructure restriction.
