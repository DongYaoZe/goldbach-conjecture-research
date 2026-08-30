# G518 RESULT — mixed-character saturation and large-prime-factor reduction for primitive M2 sub-BDH

Date: 2026-08-31  
Durable child: `goldbach-g518-260830`

## Verdict

**POSITIVE STRUCTURAL REDUCTION / SHARPER NO-FREE-LUNCH MAP; NO FIXED-POWER M2 DELETION. Goldbach remains OPEN.**

G518 attacks Route218's primitive centered variance for

\[
c(n)=\sum_{hp_1p_2=n}a_hb_1(p_1)b_2(p_2)
\]

on

\[
\frac47<\beta<\frac7{12},
\qquad
Q=N^{1/2},
\qquad
H=N^{\beta-1/2},
\qquad
P=N^{\beta/2},
\qquad
P^2=QH.
\]

The total product length is

\[
\boxed{X=HP^2=QH^2=N^{2\beta-1/2}},
\]

and the desired positive theorem is a fixed-power improvement below

\[
\boxed{QX},
\]

with

\[
Q=X^{\vartheta+o(1)},
\qquad
\frac34<\vartheta<\frac79.
\]

No audited current theorem supplies such an improvement. However G518 proves two exact reductions that sharpen the remaining theorem target and exclude several tempting proof architectures.

First, on primitive prime moduli the centered variance is exactly the **same-character mixed moment**

\[
\boxed{
E_q(c)=\frac1{q-1}
\sum_{\chi\ne\chi_0}
|H_\chi|^2|P_{1,\chi}|^2|P_{2,\chi}|^2.
}
\tag{518.1}
\]

G518 proves that every proof which fully separates these three factors by Hölder/Cauchy and then estimates their individual positive moments is dimensionally saturated: even if each separate moment is granted the ideal diagonal-size bound, the result is still exactly

\[
\boxed{E_q(c)\ll XN^{o(1)}}.
\]

So a prime-supported ACZ refinement, a better individual prime fourth moment, or a better separate `h` moment cannot by itself cross the wall. The needed positive theorem must exploit **joint same-character cancellation/covariance**.

Second, because `X<Q^2`, every nonzero difference `d=n_1-n_2` has at most one `Q`-sized prime divisor. The complete prime-modulus variance therefore admits the exact one-dimensional centered representation

\[
\boxed{
\sum_{q\sim Q}^{prime}E_q(c)
=
\sum_d\mathcal C(d)
\bigl(\omega_Q(d)-\lambda_Q\bigr),
}
\tag{518.2}
\]

where

\[
\mathcal C(d)=\sum_{n_1-n_2=d}c(n_1)\overline{c(n_2)},
\]

\[
\omega_Q(d)=\sum_{q\sim Q}^{prime}1_{q\mid d},
\qquad
\lambda_Q=\sum_{q\sim Q}^{prime}\frac1{q-1}.
\]

For nonzero supported `d`, `omega_Q(d)` is `0` or `1`. Thus the G494 `(q,k)` family can be compressed exactly to a centered **large-prime-factor projector on the product difference**. This is a useful Titchmarsh-style coordinate, but it is not a power saving by itself.

The strongest parent-safe conclusion is therefore:

> **Primitive M2 positive dispersion is not blocked merely by a bad choice of separate moments or by the six-variable presentation. After exact factorization and exact summation over prime moduli, the remaining problem is either a genuinely mixed same-character sub-BDH theorem or a centered large-prime-factor correlation theorem. Routine separate moment estimates, generic square-root product-congruence bounds, smooth-modulus q-van der Corput, and routine completion into current complete-Kloosterman bilinear theorems do not provide the required interface. The direct signed near-primitive Gauss theorem remains a transverse and strategically cleaner alternative.**

---

## 1. Exact scale geometry

Group the G495 four-variable form by

\[
x=hp_1,
\qquad y=p_2.
\]

The grouping is injective on the legal M2 boxes because `H<P`. Put

\[
R:=HP=N^{3\beta/2-1/2}.
\]

Then

\[
x\asymp R,\qquad y\asymp P,\qquad RP=X.
\]

In `Q`-exponents,

\[
H=Q^{2\beta-1},
\qquad
P=Q^\beta,
\qquad
R=Q^{3\beta-1},
\qquad
X=Q^{4\beta-1}.
\tag{518.3}
\]

Hence

\[
\frac{X}{Q}=H^2,
\]

so the equivalent integer product-difference equation is

\[
\boxed{
x_1y_1-x_2y_2=kq,\qquad |k|\ll H^2.}
\tag{518.4}
\]

At the endpoints:

\[
\begin{array}{c|c|c|c|c}
\beta&H&P&R&X\\ \hline
4/7&Q^{1/7}&Q^{4/7}&Q^{5/7}&Q^{9/7}\\
7/12&Q^{1/6}&Q^{7/12}&Q^{3/4}&Q^{4/3}.
\end{array}
\]

In particular

\[
\boxed{X<Q^2}
\tag{518.5}
\]

with a large fixed-power margin throughout the strip.

---

## 2. Exact factorization of the centered variance

For prime `q~Q`, all physical factors are units modulo q. Define

\[
H_\chi=\sum_h a_h\chi(h),
\qquad
P_{i,\chi}=\sum_{p_i}b_i(p_i)\chi(p_i).
\]

Since the compressed coefficient is multiplicatively factorized,

\[
\sum_n c(n)\chi(n)
=H_\chi P_{1,\chi}P_{2,\chi}.
\tag{518.6}
\]

Let

\[
C_q(a)=\sum_{n\equiv a(q)}c(n),
\qquad
T=\sum_n c(n).
\]

Then ordinary multiplicative character orthogonality gives

\[
E_q(c)
:=
\sum_{a\in\mathbb F_q^*}
\left|C_q(a)-\frac{T}{q-1}\right|^2
=
\frac1{q-1}
\sum_{\chi\ne\chi_0}
\left|\sum_n c(n)\chi(n)\right|^2.
\]

Using (518.6) gives (518.1) exactly.

This identity is important because it distinguishes two logically different theorem types:

1. **separate positive moment estimates** for `H_chi`, `P_1,chi`, `P_2,chi`;
2. a genuinely **mixed same-character estimate** for their product.

Only the second type can beat the G518 power wall.

---

## 3. All-separated Hölder saturation

Let `r_1,r_2,r_3>=1` satisfy

\[
\frac1{r_1}+\frac1{r_2}+\frac1{r_3}=1.
\]

Generalized Hölder gives

\[
\sum_\chi
|H_\chi|^2|P_{1,\chi}|^2|P_{2,\chi}|^2
\le
\prod_{j=1}^{3}
\left(
\sum_\chi |S_{j,\chi}|^{2r_j}
\right)^{1/r_j}.
\tag{518.7}
\]

Now grant each individual moment its ideal diagonal scale

\[
\sum_{\chi\bmod q}|S_{j,\chi}|^{2r_j}
\ll qL_j^{r_j}N^{o(1)},
\qquad
(L_1,L_2,L_3)=(H,P,P).
\tag{518.8}
\]

This scale is a genuine lower floor for an **independent positive moment**, even with complex coefficients; no claim that a termwise diagonal in the expanded congruence is itself a lower bound is needed. Because each single sequence has support length `<q` with distinct residue representatives, character Parseval gives

\[
\frac1{q-1}\sum_{\chi\bmod q}|S_{j,\chi}|^2
=\|s_j\|_2^2=L_jN^{o(1)}
\]

at fixed-power scale. Power-mean monotonicity therefore yields, for every `r_j>=1`,

\[
\sum_{\chi\bmod q}|S_{j,\chi}|^{2r_j}
\ge
(q-1)\|s_j\|_2^{2r_j}
=qL_j^{r_j}N^{-o(1)}.
\]

Thus no uniform stand-alone moment theorem can improve (518.8) by a fixed positive power. The same argument applies to the grouped `hp_1` sequence because G495's injectivity gives distinct residues and `R<q`.

Substituting (518.8) in (518.7), the factor `q` contributes

\[
q^{1/r_1+1/r_2+1/r_3}=q,
\]

while every sequence length contributes once. After the `1/(q-1)` in (518.1),

\[
\boxed{
E_q(c)\ll HP^2N^{o(1)}=XN^{o(1)}.
}
\tag{518.9}
\]

Thus **every fully separated Hölder architecture is exactly critical at fixed-power scale**.

The same conclusion is visible after grouping

\[
A_\chi:=H_\chi P_{1,\chi}.
\]

The product variable `hp_1` has length `R=HP`. If one grants ideal fourth-moment bounds

\[
\sum_\chi|A_\chi|^4\ll qR^2N^{o(1)},
\qquad
\sum_\chi|P_{2,\chi}|^4\ll qP^2N^{o(1)},
\]

then Cauchy again gives exactly

\[
RP=X.
\]

### Consequence

A successful positive theorem must control the product in (518.1) **without completely separating the same-character factors**. In particular, it must show that characters on which one factor is large are sufficiently incompatible with large values of the other factors, or prove the equivalent centered product-difference cancellation directly.

This is stronger than merely saying that the ordinary second moment is critical.

---

## 4. Prime-supported ACZ and FKS do not cross this architecture wall

G495 records the Ayyad–Cochrane–Zheng product-congruence benchmark for an interval box of lengths `(R,P,R,P)`. Its square-root error is

\[
\boxed{
(R^2P^2)^{1/2}=RP=X,
}
\tag{518.10}
\]

exactly the critical per-modulus scale.

So a generic square-root box error is not enough.

Prime support changes logarithms but not this fixed-power conclusion. Friedlander–Kurlberg–Shparlinski, *Products in Residue Classes*, Math. Res. Lett. 15 (2008), Theorem 1, prove for the prime-modulus product-of-two-primes variance

\[
R_\pi(x,M)
\ll
\left(M^{-1}x^4+Mx^2\right)(\log x)^{-2}.
\tag{518.11}
\]

Their proof passes through nonprincipal prime-character fourth moments and the multiplicative large sieve. At `x=P`, the `MP^2` term is precisely the natural positive diagonal power scale.

Therefore a useful prime-supported refinement for G518 must be more than a better stand-alone prime fourth moment. It must exploit the simultaneous `h`, `p_1`, `p_2` structure in one centered/mixed estimate.

The logarithmic prime sparsity does not count as a fixed-positive power, and in the Route125 ancestry the macroscopic logarithmic amplitude already prevents treating one prime-density logarithm as an automatic `o(N/log N)` closure.

---

## 5. Exact large-prime-factor projector after summing q

The condition `X<Q^2` gives a second exact reduction.

For

\[
\mathcal C(d)
:=
\sum_{n_1-n_2=d}c(n_1)\overline{c(n_2)},
\]

define

\[
\omega_Q(d)
:=
\sum_{q\sim Q}^{prime}1_{q\mid d}
\]

and

\[
\lambda_Q
:=
\sum_{q\sim Q}^{prime}\frac1{q-1}.
\]

For `d!=0` in the support, (518.5) implies

\[
\boxed{\omega_Q(d)\in\{0,1\}.}
\tag{518.12}
\]

Also

\[
|T|^2=\sum_d\mathcal C(d).
\]

Summing

\[
E_q(c)
=
\sum_{n_1\equiv n_2(q)}c(n_1)\overline{c(n_2)}
-rac{|T|^2}{q-1}
\]

over the prime moduli gives exactly (518.2):

\[
\boxed{
\sum_{q\sim Q}^{prime}E_q(c)
=
\sum_d\mathcal C(d)
\bigl(\omega_Q(d)-\lambda_Q\bigr).
}
\]

This is a one-dimensional centered large-prime-factor correlation.

The equivalence with the short-shift description is literal: `omega_Q(d)=1` precisely when

\[
d=kq,
\qquad q\sim Q\text{ prime},
\qquad |k|\ll X/Q=H^2,
\]

up to the fixed dyadic support constants.

The reduction eliminates the independent `(q,k)` labeling but does not reduce the family cardinality by a power. What remains is a Titchmarsh-like problem asking the structured autocorrelation of `c` to distinguish the presence of a `Q`-sized prime factor from its exact principal baseline with fixed-power cancellation.

No audited current large-prime-factor/Titchmarsh theorem provides this estimate for the full Route125 coefficient.

---

## 6. Harper's long-modulus BDH theorem is a warning, not a refutation

Adam J. Harper, *Simple Barban–Davenport–Halberstam type asymptotics for general sequences*, J. London Math. Soc. 112 (2025), Theorem 1, treats general sequences in the long-modulus range

\[
\sqrt{2x}<Q\le x.
\]

Under its Progressions, Non-concentration on Multiples, and Hereditarily Sparse conditions, the variance has main term

\[
\frac Q2\sum_{n\le x}|a_n|^2
\]

plus explicit errors.

The G518 geometry `Q=X^(3/4..7/9)` lies well inside this long-modulus regime. Thus current general-sequence theory strongly supports the interpretation of `QX` as a genuine natural variance scale rather than an artifact of a weak large sieve.

But Harper does **not** disprove G518's prime-modulus sub-BDH target:

- it averages all moduli, not only primes;
- its hypotheses have not been established for the exact `c(n)` at the required progression scales;
- the all-moduli main term need not be carried by the selected prime-modulus subfamily.

No lower bound for the G518 variance is claimed.

---

## 7. q-van der Corput: primitive prime modulus has the wrong geometry

Julia Stadlmann's 2025 version of *On primes in arithmetic progressions and bounded gaps between many primes* obtains distribution to **smooth moduli** up to

\[
x^{1/2+1/40-\varepsilon},
\]

with a modified q-van der Corput process as a main ingredient.

The primitive G518 modulus is prime `q~Q`. It has no nontrivial fixed-power factorization for a q-van der Corput split. A factorization of an inner product variable is not a substitute for the required modulus factorization, and a polylogarithmic near-primitive lift supplies only subpower factors.

Hence the current smooth-modulus q-van der Corput theorem is not a legal black-box attachment to G518.

This does not rule out a new prime-modulus differencing argument specialized to the structured product difference.

---

## 8. Delta/Kuznetsov: no literal current centered theorem

The exact equation

\[
x_1y_1-x_2y_2=kq
\]

is compatible in spirit with delta-symbol and spectral methods. But a valid attachment has to preserve simultaneously:

1. `q~Q` as a physical prime variable;
2. all `|k|<=H^2`;
3. the structured `x=hp_1` coefficient;
4. the second prime-supported variable `p_2`;
5. the exact uniform/principal subtraction;
6. a fixed-positive power below `QX` after all families are restored.

A generic delta/Kuznetsov treatment followed by ordinary absolute Cauchy simply recreates a positive product energy of the same critical scale. G518 found no current theorem whose stated hypotheses are the complete centered family above.

Therefore delta/Kuznetsov remains a plausible source of **new mathematics**, not an existing black-box solution.

---

## 9. Modern Kloosterman bilinear theorems: the issue is the completion map

Blomer–Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (27 July 2026), Theorem 1.1 gives an arbitrary-modulus bound for bilinear forms in complete Kloosterman sums. In the square-root critical range it saves

\[
c^{-1/32}
\]

over the trivial bound, including for prime moduli.

This is more than enough to be strategically interesting. The obstacle is not its numerical exponent; it is obtaining its complete Kloosterman input without destroying the G518 short prime structure.

For any coefficient `gamma_y` on units modulo prime q, exact completion gives

\[
\boxed{
\sum_y\gamma_y e_q(a\bar y)
=
\frac1q
\sum_{s\bmod q}\widehat\gamma(s)S(a,s;q),
}
\tag{518.13}
\]

where

\[
\widehat\gamma(s)=\sum_y\gamma_y e_q(-sy).
\]

Parseval is

\[
\boxed{
\sum_{s\bmod q}|\widehat\gamma(s)|^2
=q\sum_y|\gamma_y|^2.
}
\tag{518.14}
\]

For a genuinely smooth interval coefficient, integration by parts can localize a Fourier transform. The physical `p_2` coefficient is a smooth cutoff multiplied by prime support. It is not a smooth integer function, so ordinary integration by parts does not reduce (518.13) to `q/P` frequencies. The exact transform is a full q-frequency array with norm (518.14).

Thus a **routine** completion discards the short prime geometry before a complete-Kloosterman theorem is applied. The modern power saving cannot simply be multiplied into the Route218 ledger.

A deeper Vaughan/Heath-Brown decomposition coupled to spectral/Kloosterman technology could conceivably avoid this loss. G518 does not rule out such a new theorem.

---

## 10. The two sharp positive theorem formulations

G518 leaves two exactly equivalent positive targets.

### Mixed same-character target

For some fixed `eta>0`, uniformly on compact M2 strips and legal separated Route125 packets,

\[
\boxed{
\sum_{q\sim Q}^{prime}
\frac1{q-1}
\sum_{\chi\ne\chi_0}
|H_\chi|^2|P_{1,\chi}|^2|P_{2,\chi}|^2
\ll
QHP^2N^{-2\eta}.
}
\tag{518.15}
\]

Since `HP^2=X`, this is exactly the G494 sub-BDH theorem, but the theorem-facing content is now sharper:

\[
\boxed{
\text{the gain must be genuinely mixed on the same character.}
}
\]

A theorem which first replaces the left side by independent moments cannot prove (518.15) by a fixed power.

### Large-prime-factor autocorrelation target

Equivalently,

\[
\boxed{
\sum_d
\mathcal C(d)
\bigl(\omega_Q(d)-\lambda_Q\bigr)
\ll
QX N^{-2\eta}.
}
\tag{518.16}
\]

The `d=0` diagonal and all `d=kq` off-diagonal terms must stay inside this centered signed aggregate. Paying either family separately by positivity returns the critical scale.

---

## 11. Direct signed Gauss route remains transverse and cleaner

The G518 positive variance is formed only after the original Route194 signs and fixed-target Gauss phase have been lost. The repaired near-primitive signed coordinate is instead

\[
\mathfrak G_{near}
=
\sum_q\frac{\mu(q)}{\varphi(q)}
\sum_\chi
\tau_q(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi},
\tag{518.17}
\]

with exact conductor decomposition on the polylogarithmic lift family.

The current critical estimate is

\[
\mathfrak G_{near}\ll Q^2H N^{o(1)}.
\]

Any fixed-power improvement

\[
\boxed{
\mathfrak G_{near}\ll Q^2H N^{-\eta}
}
\tag{518.18}
\]

immediately yields `N^(1-eta+o(1))` after the Route125 `H^-1` prefactor.

G518 does not prove (518.18). But the new all-Hölder saturation lemma makes the strategic contrast precise: the positive route must beat a natural centered variance by exploiting mixed covariance, while the signed route needs any fixed power in an expression still carrying `mu(q)`, the Gauss root-number phase, and fixed adversarial `N`.

---

## 12. Exact checker

`outputs/G518/checker.py` verifies:

1. the exact centered multiplicative-character identity (518.1);
2. the exact completion identity (518.13) and Parseval (518.14);
3. the `Q`-exponent ledger at `beta=4/7`, `23/40`, and `7/12`;
4. criticality of fourth-moment pair grouping and several generalized Hölder triples;
5. the `X<Q^2` large-prime-divisor uniqueness mechanism;
6. the exact summed-prime projector identity (518.2).

Current final checker output is:

```text
PASS exact centered multiplicative-character identity
PASS full-q Fourier/Kloosterman completion + Parseval
PASS scale ledger and separated-moment criticality
PASS Q-sized prime-divisor uniqueness toy guardrail
PASS exact summed-prime centered large-prime-factor projector identity
ALL G518 CHECKS PASS
```

Finite checks certify algebraic identities and exponent bookkeeping only; they do not prove an analytic asymptotic or Goldbach.

---

## 13. Classification

| Item | G518 status |
|---|---|
| primitive M2 centered variance = same-character triple mixed moment | **PROVED LEMMA** |
| any fully separated Hölder/independent-moment route gains a fixed power | **NO; PROVED CRITICAL-SCALE SATURATION** |
| ACZ generic square-root box error | **exactly critical** |
| FKS prime-product variance supplies fixed power | **NO; natural diagonal power scale** |
| prime-modulus sum collapses to centered large-prime-factor difference projector | **PROVED LEMMA** |
| Harper all-moduli BDH asymptotic refutes prime-modulus G518 | **NO; not claimed** |
| current smooth-modulus q-van der Corput attaches to primitive prime q | **NO / hypothesis mismatch** |
| routine prime completion + current complete-Kloosterman theorem closes G518 | **NO / full-frequency completion mismatch** |
| a new Vaughan/spectral mixed theorem is impossible | **NOT CLAIMED** |
| fixed-power mixed-character theorem (518.15) | **OPEN** |
| fixed-power large-prime-factor theorem (518.16) | **OPEN** |
| direct signed Gauss gain (518.18) | **OPEN** |
| primitive M2 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

## Parent-facing reusable statement

> **G518 primitive-M2 structured sub-BDH lemma.**  
> On the Route218 primitive balanced M2 packet, the G494 centered residue variance factors exactly as
> \[
> E_q=(q-1)^{-1}\sum_{\chi\ne1}|H_\chi|^2|P_{1,\chi}|^2|P_{2,\chi}|^2.
> \]
> Every proof that fully separates these factors by generalized Hölder and then uses independent positive moment estimates is fixed-power saturated: even ideal diagonal-size moments return exactly `E_q<=X N^o(1)`. Hence any positive sub-BDH gain must be a genuinely mixed same-character theorem. Moreover `X<Q^2`, so summing prime moduli gives the exact one-dimensional centered difference projector
> \[
> \sum_qE_q=\sum_d\mathcal C(d)(\omega_Q(d)-\lambda_Q),
> \]
> with at most one `Q`-sized prime divisor for every nonzero supported difference. This yields a second exact Titchmarsh/large-prime-factor formulation. Generic ACZ square-root error remains exactly critical; FKS prime-product moments give only the natural power scale; current smooth-modulus q-vdC does not attach to primitive prime q; and routine completion of a prime-supported reciprocal variable creates a full q-frequency array before modern complete-Kloosterman savings can be used. No fixed-power M2 deletion is proved. The direct signed near-primitive Gauss theorem remains a transverse target requiring any positive power gain.

## Goldbach

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
