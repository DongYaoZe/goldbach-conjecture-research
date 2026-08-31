# G567 TRACE

Date: 2026-08-31
Durable child: `goldbach-g567-260831`
Logical session: `s_15ff62e2fc5b60db033be477`

## 0. Session / protocol setup

The user requested G567 under the standing Goldbach child protocol.

A fresh logical session was created in Goal mode. The first bind attempt used the stale previous-batch template id `goldbach-g567-260830` and LWS returned `unknown child dispatch`. No workspace mutation had occurred. I then queried LWS with the read-only `child-prompt` command and found the registered durable id:

`goldbach-g567-260831`.

That id was bound successfully to session `s_15ff62e2fc5b60db033be477`.

Read `00_RESEARCH_PROTOCOL.md` before substantive analysis. Hard constraints applied throughout:

- fixed adversarial even target / fixed H4 reflection;
- no target averaging;
- preserve Möbius signs and physical family counts;
- keep principal, zero/nonunit, exceptional, and prime-power layers explicit;
- no Lean/lake;
- no push;
- write only under `outputs/G567`.

G567 is not marked blind. No sibling RESULT/TRACE was needed.

## 1. Task packet

Decoded `tasks/G567.md` directly as UTF-8. Goal:

- attack G552's true ratio-Mellin component interface;
- use
  \[
  \mathcal P_q^{(\tau)}(m)
  =\sum_{kE=m,(k,q)=1}\mu(E)\log k(k/E)^{i\tau};
  \]
- seek a fixed-target reflected theorem uniform for `|tau|<=log^D N`;
- test zero-free regions, bilinear decompositions, Titchmarsh/dispersion, and the possible opposite-shift convolution;
- retain the outer `mu(u)`, fixed reflection `C-Bun`, and explicit exceptional-character mains.

## 2. Project ancestry read

Read and used:

- `outputs/G552/RESULT.md`, SHA-256
  `405ea4596ce9363829ee95174c141d8b79cbe2bca9d0fd152a8154d0553a5194`;
- `outputs/G552/TRACE.md`, SHA-256
  `7c72b8f3d2ecbd1c1bcbec3270ebaab32eaee7b540d12a0df62470ccaff410c5`;
- `synthesis/PARENT_ROUTE_219_H4_critical_outer_convolution_map.md`;
- `synthesis/PARENT_ROUTE_232_H4_I30_wave20_frontier.md`;
- `synthesis/PARENT_ROUTE_234_wave20_late_return_correction_and_wave21_launch.md`;
- `synthesis/PARENT_ROUTE_239_wave21_direct_attack_frontier.md`;
- `synthesis/PARENT_ROUTE_240_wave21_maintained_live_frontier.md`;
- `synthesis/PARENT_ROUTE_208_exact_H4_Route195_integration.md` for the actual H4 subpower-X ancestry;
- `outputs/G323/RESULT.md`, SHA-256
  `fa90e7b6ee1da4c926fa105d6b1def615c88118a2802cd7c676542bc54aeaafa`, only for its reusable one-dimensional Möbius-cancellation lemma and source ledger.

Key inherited geometry:

\[
u\asymp X,\quad n\asymp Y,\quad k\asymp K,\quad E\asymp Q,
\]

\[
kE+Bun=C,
\qquad KQ\asymp C,
\qquad BXY\asymp C,
\]

with actual H4 `B,X=N^{o(1)}` and macroscopic `Y`.

G552 already proved:

- `(Bu,C-Bun)=(Bu,C)` on the heavy `d=1` face;
- the exact completed `tau=0` coprime projector;
- the one-cell localization no-go;
- the ratio-Mellin interface
  \[
  -\zeta'(s-i\tau)/\zeta(s+i\tau);
  \]
- current direct ABL/Lichtman/circle/dispersion interfaces do not close the target;
- exceptional-target branches must remain explicit.

## 3. First new observation: nonzero tau has an ordinary double pole

Starting from

\[
F_\tau(s)=-\frac{\zeta'(s-i\tau)}{\zeta(s+i\tau)},
\]

set `s0=1+i tau`.

For `tau != 0`, the denominator is finite and nonzero at `s0`, while

\[
-\zeta'(s-i\tau)=\frac1{(s-s_0)^2}+O(1).
\]

Thus `F_tau` has a double pole at `1+i tau`.

This showed that G552's schematic RHS should not be interpreted as saying that only exceptional-character spectral mains occur. There is an ordinary twisted principal pole which must first be exposed. The next question was whether it survives the full H4 outer Möbius sum.

## 4. Exact coprime Dirichlet series — avoids a divisor-family loss

For general physical coprimality modulus `q`, define

\[
G_q(z)=\prod_{p\mid q}(1-p^{-z}),
\qquad
A_q(z)=\zeta(z)G_q(z).
\]

Then exactly

\[
\sum_{(k,q)=1}k^{-z}=A_q(z),
\]

so

\[
\sum_m\frac{\mathcal P_q^{(\tau)}(m)}{m^s}
=-\frac{A_q'(s-i\tau)}{\zeta(s+i\tau)}.
\]

This was preferable to triangle-summing the gcd divisors: at the ordinary pole the entire q-dependence is only

\[
G_q(1)=\prod_{p\mid q}(1-p^{-1})=\varphi(q)/q.
\]

A Laurent expansion showed there is no simple-pole term from differentiating `A_q`: if `z=s-s0`,

\[
-A_q'(1+z)=\frac{\varphi(q)/q}{z^2}+O_q(1).
\]

Therefore

\[
D_{q,\tau}(s)
=\frac{\varphi(q)}q
\left(
\frac{1/\zeta(1+2i\tau)}{z^2}
-
\frac{\zeta'(1+2i\tau)/\zeta(1+2i\tau)^2}{z}
\right)+O_q(1).
\]

## 5. Exact coefficientwise gcd identity

For bookkeeping, also derived an exact coefficient identity using

\[
1_{(k,q)=1}=\sum_{r\mid(k,q)}\mu(r).
\]

Define

\[
H_\tau(M)=\sum_{kE=M}\mu(E)(k/E)^{i\tau}.
\]

After `k=rk_1`,

\[
\mathcal P_q^{(\tau)}(m)
=\sum_{r\mid(q,m)}\mu(r)r^{i\tau}
\left[
\mathcal P_1^{(\tau)}(m/r)
+(\log r)H_\tau(m/r)
\right].
\]

This formula keeps the nonunit/endpoint layer exact. At `tau=0`, `H_0=epsilon`, so it reduces to G552's

\[
\sum_{r\mid(q,m)}\mu(r)\Lambda(m/r)
+1_{m\mid q}\mu(m)\log m.
\]

### Finite checker

Transient Python, no retained file:

- `1<=q<=30`, `1<=m<=60`;
- `tau = 0, 0.17, 1, -0.73`;
- 7200 complex identity checks;
- 0 failures.

The separate `tau=0` completed-projector check covered 1800 `(q,m)` pairs and also had 0 failures.

An initial checker attempt used unavailable `sympy`; it failed before analysis. It was immediately replaced by a pure-Python factorization/Möbius routine. No artifact was written by either checker.

## 6. Ordinary principal residue and local density

For q=1, put

\[
a_\tau=1/\zeta(1+2i\tau),
\qquad
b_\tau=-\zeta'(1+2i\tau)/\zeta(1+2i\tau)^2.
\]

The Perron residue of `a/z^2+b/z` at `s0=1+i tau` is

\[
\mathfrak M_\tau(x)
=
\frac{x^{1+i\tau}}{1+i\tau}
\left[
\frac{\log x-(1+i\tau)^{-1}}{\zeta(1+2i\tau)}
-
\frac{\zeta'(1+2i\tau)}{\zeta(1+2i\tau)^2}
\right].
\]

Differentiation simplifies this exactly to

\[
\mathfrak p_\tau(x)
=x^{i\tau}(a_\tau\log x+b_\tau).
\]

The `tau -> 0` limit was checked algebraically from

\[
1/\zeta(1+w)=w+O(w^2):
\]

\[
a_\tau\to0,
\qquad
b_\tau\to1,
\]

hence

\[
\mathfrak M_0(x)=x,
\qquad
\mathfrak p_0(x)=1.
\]

This is important: the nonzero-tau double pole is continuously the ordinary prime-density main, not a new exceptional object.

For general q the local density is simply

\[
\Pi_{q,\tau}(x)=\frac{\varphi(q)}q\mathfrak p_\tau(x).
\]

## 7. Independent primary-source audit: Lee–Leong

Located and independently inspected

`outputs/G357/sources/lee_leong_2208.06141v4.pdf`

SHA-256:

`5c4a5e5286ee01333824808c9829c535042c0ee3e01eb8ea663027ad3285c4e6`.

Used `pdftotext` read-only to inspect the printed source.

Exact inputs:

1. Theorem 1.1, printed p.1:
   \[
   |M(x)|<c_1(x_0)x\exp(-c_2(x_0)\sqrt{\log x})
   \]
   for all sufficiently large `x` after choosing `x0`.
2. Corollary 3.2: explicit reciprocal-zeta bound in a Korobov--Vinogradov zero-free region, with the stated `(log t)^(2/3)(log log t)^(1/4)` size.

The latter plus Cauchy's estimate in the zero-free neighborhood gives polylogarithmic control of `(1/zeta)'(1+2i tau)` for `|tau|<=log^D N`; the bounded tiny-tau range is handled by analyticity and the simple zero of `1/zeta` at 1.

## 8. Principal-density deletion by the actual outer Möbius sign

For fixed u in H4,

\[
m=C-Bun\asymp C,
\qquad BuY/C\asymp1.
\]

Therefore the legal smooth ratio-Mellin weight multiplied by

\[
\Pi_{Bu,\tau}(C-Bun)
\]

has normalized `n/Y` derivatives bounded by `log^{O_D(1)}N`, uniformly for the whole material tau range.

Partial summation against Lee--Leong Theorem 1.1 gives

\[
\sum_{n\asymp Y}\mu(n)
\Pi_{Bu,\tau}(C-Bun)W_\tau(u,n)
\ll
Y e^{-c\sqrt{\log Y}}\log^{O_D(1)}N.
\]

Summing u costs exactly the physical X already in the desired `XY` normalization. Since the inherited bulk Y is macroscopic, this is arbitrary-log negligible:

\[
\sum_u\mu(u)\sum_n\mu(n)
\Pi_{Bu,\tau}(C-Bun)W
\ll_{A,D}XY\log^{-A}N.
\]

No target averaging and no auxiliary divisor-family enlargement is used.

This became the main proved G567 lemma.

## 9. Centered theorem target

Defined

\[
\mathcal R_q^{(\tau)}(m)
=\mathcal P_q^{(\tau)}(m)-\Pi_{q,\tau}(m).
\]

Thus the proper future component theorem is the centered fixed-target correlation

\[
\sum_u\mu(u)\sum_n\mu(n)
\mathcal R_{Bu}^{(\tau)}(C-Bun)W_\tau
=M_{exc}^{(\tau)}(C)+O_A(XY\log^{-A}N).
\]

At tau=0, on `(Bu,C)=1`,

\[
\mathcal R_{Bu}^{(0)}(C-Bun)
=\Lambda(C-Bun)-\varphi(Bu)/(Bu).
\]

The smooth second term is already deleted by the principal lemma. The first term is exactly the known open fixed-target Möbius–prime reflection. Therefore the uniform twisted theorem remains hard at tau=0.

## 10. Exceptional-character pole bookkeeping

For a primitive character chi,

\[
F_{\chi,\tau}(s)
=-L'(s-i\tau,\chi)/L(s+i\tau,\chi).
\]

With the q-coprimality numerator local factor

\[
G_{q,\chi}(z)=\prod_{p\mid q}(1-\chi(p)p^{-z}),
\quad
A_{q,\chi}=L(z,\chi)G_{q,\chi}(z),
\]

this becomes

\[
-A_{q,\chi}'(s-i\tau)/L(s+i\tau,\chi).
\]

If a primitive real chi has an exceptional zero beta, the denominator gives a possible pole at

\[
s=\beta-i\tau
\]

with exact residue

\[
- A_{q,\chi}'(\beta-2i\tau)/L'(\beta,\chi).
\]

At tau=0 this reduces to the usual exceptional residue/local factor. This main is not the ordinary principal density removed above.

Inherited G552 exceptional-target algebra says the `q0|C` branch can align the quadratic phase on the affine fiber. Therefore no attempt was made to kill this main with outer mu; it remains explicit in the theorem target.

## 11. Exact opposite-shift convolution

Factored

\[
-\zeta'(s-i\tau)/\zeta(s+i\tau)
=
[-\zeta'/\zeta(s-i\tau)]
[\zeta(s-i\tau)/\zeta(s+i\tau)].
\]

Hence

\[
\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau,
\qquad
\Lambda_\tau(a)=\Lambda(a)a^{i\tau},
\]

with

\[
h_\tau(b)
=b^{i\tau}\sum_{d\mid b}\mu(d)d^{-2i\tau}.
\]

Properties:

- `|h_tau(b)|<=tau(b)`;
- `h_0=epsilon`;
- `h_tau(p)=2i sin(tau log p)` on primes.

Thus the new factor is not sparse and not a finite character convolution.

After substitution, the reflected equation is

\[
ba+Bun=C.
\]

For fixed `(b,u)`, this is still a fixed-determinant Möbius–prime correlation. Varying b,u changes slopes but does not average the adversarial determinant C. At tau=0, b=1 is the exact old hard core.

Verdict on “two-shift convolution”: structurally exact, analytically no new theorem attachment found.

## 12. Independent ABL primary-source audit

Read

`literature/assing_blomer_li_2005.13915.tex`

SHA-256:

`5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`.

Exact audited interfaces:

- Theorem `thm-a` (source lines 117ff): `Lambda(n) tau(sigma n+f)` with arbitrary-log error in its stated shift geometry.
- Theorem `hooley` (lines 182ff): `(chi_1*chi_2)` for two primitive characters with conductors `<=log^C X`, `chi_1 != chi_2`.
- Theorem `thm-dr` (lines 206ff): arbitrary `b_{n,r,s}` only after the exact dispersion/Kloosterman transformation and under its five-variable phase/gcd/length/smoothness hypotheses.
- Proposition `TypeII` (lines 582ff): divisor-bounded coefficients inside the specific prime-AP Type-II architecture.

No source statement accepts `h_tau` as a replacement for the divisor/character convolution while simultaneously retaining the outer Möbius fixed-reflection factor before Cauchy.

## 13. Independent Lichtman primary-source audit

Read

`outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`

SHA-256:

`034e3f3a69d4a0f9c15f8746c13992c9aa55ab5ea379680ed892573e778cb526`.

The abstract explicitly states fixed-shift Möbius cancellation on shifted primes as a folklore conjecture and says the paper proves it on average over shifts.

Theorem `thm:main` requires `log H/log_2 X -> infinity` and proves

\[
\sum_{h\le H}\left|\sum_{p\le X}\mu(p+h)\right|=o(H\pi(X)),
\]

with a quantitative log saving for fixed-power H.

Higher-correlation theorems likewise average at least one Möbius shift.

The H4 `(b,u)` family changes coefficients/slopes in `ba+Bun=C`; it does not provide the source's additive-shift average. No legal attachment.

## 14. Zero-free and bilinear no-go summary

Zero-free regions do help with:

- the ordinary twisted pole coefficients;
- one-dimensional summatory projector information;
- ordinary outer-Möbius principal-main deletion;
- separating exceptional poles in a character expansion.

They do not control the product

\[
\mu(n)\mathcal R_{Bu}^{(\tau)}(C-Bun)
\]

at fixed C. Two separate partial-sum bounds do not imply correlation cancellation.

Returning to the original k,E,n form leaves the phases

\[
k^{i\tau}E^{-i\tau}
\]

with modulus one. Coefficient-uniform bilinear estimates have the same strength as tau=0, while ordinary Cauchy removes the phases. No gain was found.

## 15. Classification

Proved internally / literature-dependent:

1. exact general-q Dirichlet series;
2. exact coefficientwise twisted gcd identity;
3. exact Laurent/polar density and continuous tau=0 limit;
4. ordinary twisted principal-density deletion by outer mu on the inherited macroscopic H4 bulk;
5. exact twisted convolution `Lambda_tau*h_tau`;
6. explicit location/residue formula for a possible exceptional denominator zero.

Negative theorem audit:

- zero-free regions alone do not close the fixed reflection;
- ABL does not accept the exact coefficient/quantifier package;
- Lichtman averages shifts that H4 does not average;
- nonzero tau produces no positive-norm gain and contains the tau=0 hard core.

Open:

\[
\sum_u\mu(u)\sum_n\mu(n)
\mathcal R_{Bu}^{(\tau)}(C-Bun)W_\tau
=M_{exc}^{(\tau)}(C)+O_A(XY\log^{-A}N)
\]

uniformly on the material ratio-Mellin range.

Goldbach remains OPEN.

## 16. Pre-freeze validation ledger

Before freezing RESULT:

- required RESULT sections present;
- exact draft file set was `RESULT.md` and `TRACE.md` only;
- no trailing whitespace in either draft;
- `git diff --check -- outputs/G567` passed;
- secret scan on `outputs/G567/**` returned no findings;
- draft RESULT SHA-256 was `bc59b4a21412000c7696251a7da7852369ef588a53c647623d5ac639f806bf66`.

The task additionally requires `RESULT.sha256`; that sidecar is to be created only after RESULT is frozen and its hash rechecked.

## 17. Freeze / sidecar ledger

Final freeze succeeded:

- `RESULT.md` was set read-only;
- final RESULT SHA-256 remained `bc59b4a21412000c7696251a7da7852369ef588a53c647623d5ac639f806bf66`;
- `RESULT.sha256` was created with exactly `bc59b4a21412000c7696251a7da7852369ef588a53c647623d5ac639f806bf66  RESULT.md`;
- exact final child file set is `RESULT.md`, `RESULT.sha256`, `TRACE.md`;
- `git diff --check -- outputs/G567` passed after freezing.
