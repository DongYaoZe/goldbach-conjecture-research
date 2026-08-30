# G482 TRACE — blind hostile duplicate of factorable-modulus Irving deletion

Date: 2026-08-30
Durable child: `goldbach-g482-260830`
Logical session: `s_26c6ed1c022cf324677c1844`

## 0. Blindness protocol

Task packet `tasks/G482.md` required a blind hostile duplicate of G471. Before freezing `PROVISIONAL.md`, I did **not** read:

- `outputs/G471/RESULT.md`;
- `outputs/G471/TRACE.md`;
- `synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`.

The independent phase used only:

- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_200_certified_post_9_16_TypeIII_geometry.md`;
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`;
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372, primary PDF cached at `outputs/G482/sources/irving_1301.6372.pdf`.

Primary PDF SHA-256:

`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

The blind provisional result was then written and frozen read-only:

`outputs/G482/PROVISIONAL.md`

SHA-256:

`297baa027550ced11c099d974b035ea2ced094d673d5bcc1523c781edf876ef2`.

Only after this freeze were G471 and Route205 read.

## 1. Independent starting geometry

Route200 leaves the primitive squarefree residual-free U1 balanced Type-III packet

\[
Q=N^{1/2},\qquad P=N^\beta,\qquad 9/16<\beta<7/12,
\]

with

\[
n=d\ell k\asymp P,
\qquad d,\ell,k\asymp P^{1/3},
\]

and reciprocal phase

\[
e_q(Kh\overline n).
\]

At the primitive Route125 root,

\[
H=\frac{QP}{N}=\frac{P}{Q}=N^{\beta-1/2},
\]

and the Poisson prefactor is `H^{-1}` at power scale. For one material frequency, the numerator has physical size

\[
K_h\asymp Nh.
\]

The fixed target `N` remains adversarial throughout.

## 2. Independent discovery of the reciprocity orientation

For `(q,n)=1`, write `q=ab`. Additive reciprocity gives exactly

\[
 e_{ab}(K_h\bar n)
 =e_n(-K_h\overline{ab})
 e\!\left(\frac{K_h}{abn}\right).
\]

This reverses the theorem orientation:

- the old physical modulus factors `a,b` become Irving's two reciprocal variables;
- the balanced Type-III product `n=d ell k ~ P` becomes Irving's averaged modulus.

The literal CRT orientation does not do this and remains coupled.

## 3. Primary Irving Lemma 3.2

The primary paper defines bilinear reciprocal sums with bounded separated coefficients and proves Lemma 3.2:

\[
\sum_{r\sim R}|W_{C,r}|
\ll_\varepsilon
\left(1+\frac{|C|}{LMR}\right)^{1/2}
\left(
RLM^{1/2}+R^{1/2}L^{5/4}M^{3/2}
\right)(|C|R)^\varepsilon.
\]

The statement allows arbitrary positive numerator `C`; it does not require `(C,r)=1`.

The full proof on primary PDF pp.6--9 was inspected, including the final gcd-removal stage.

## 4. Independent pair-mask extension

The decisive hostile question was whether a deterministic one-count factor selector, which is not a separated coefficient, is legal.

### G482-A
The proof of Irving Lemma 3.2 remains valid if `alpha_l beta_m` is replaced by an arbitrary bounded joint array

\[
\gamma_{l,m},\qquad |\gamma_{l,m}|\le1,
\]

provided this pair array is independent of Irving's modulus.

### Proof audit
For fixed `l`, Irving first triangle-sums over `l`, then Cauchy-squares the modulus average of the inner `m` sum. With a joint coefficient the expanded coefficient is

\[
\gamma_{l,m_1}\overline{\gamma_{l,m_2}},
\]

and from that point onward the proof only uses its modulus `<=1`. The reciprocal transformation, partial summation, diagonal contribution, Lemma 2.1 off-diagonal estimate, and gcd average are unchanged.

In the final removal of coprimality with the fixed numerator, Irving writes gcd factors out of `l,m`; the joint coefficient becomes `gamma_{uk,vj}`, still bounded. Hence the same divisor-factorization loss `C^epsilon` applies.

Therefore the printed theorem statement is narrower than the argument actually proves, and the deterministic pair mask is legal after explicitly promoting this proof-level extension.

## 5. One-count physical modulus selector

For each selected squarefree physical modulus `q`, choose deterministically one ordered divisor pair

\[
q=a(q)b(q)
\]

in the desired strict scale cell. Define

\[
\Gamma(a,b)=\mu(ab)1_{ab\sim Q}1_{a=a(ab)}.
\]

This is nonseparable but bounded. Since `q` is squarefree,

\[
\mu(q)=\mu(a)\mu(b)
\]

and each physical modulus is represented exactly once. No divisor-count or `omega(q)` loss occurs.

The product cutoff, squarefree support, coprimality restrictions, and bounded smooth pair factors can all be included in the joint pair coefficient.

## 6. Smooth reciprocity factor and modulus-independence guardrail

The factor

\[
e(K_h/(abn))
\]

depends on Irving's modulus `n`, so it must **not** simply be absorbed into a modulus-dependent pair array before applying Lemma G482-A.

It is harmless because on the material range

\[
\frac{|K_h|}{ABP}
\asymp\frac{|h|}{H}.
\]

For `|h|<=H(log N)^C`, its normalized derivatives on a fixed `(a,b,n)` smooth box are polylogarithmic. One may remove the factor before theorem use by the standard Route125 smooth tensor/Mellin separation (or equivalently a modulus-uniform multidimensional summation-by-parts implementation), at `N^{o(1)}` cost. After separation the pair array used in Irving is independent of `n`; the `n`-dependent separated factor sits outside the inner pair sum.

This is the one wording guardrail worth making explicit in the parent statement.

## 7. Exact exponent window

Set

\[
A=N^x,
\qquad B=N^{1/2-x},
\qquad R=P=N^\beta.
\]

Irving's conductor factor is

\[
\left(1+\frac{|K_h|}{ABP}\right)^{1/2}
\ll
\left(1+\frac{|h|}{H}\right)^{1/2}N^{o(1)}.
\]

Hence material-frequency restoration costs no positive power: the frequency count `H` cancels the Route125 `H^{-1}` prefactor.

The two restored physical powers are

\[
E_1=\beta+\frac14+\frac{x}{2},
\]

\[
E_2=\frac\beta2+\frac34-\frac{x}{4}.
\]

Thus

\[
E_1<1\iff x<\frac32-2\beta,
\]

and

\[
E_2<1\iff x>2\beta-1.
\]

The exact strict divisor window is therefore

\[
\boxed{
2\beta-1<x<\frac32-2\beta.
}
\]

Its endpoints sum to `1/2`, so the complement factor `b=q/a` is automatically in the same open window.

The exact fixed-power margin is

\[
\Delta(\beta,x)
=
\min\left\{
\frac{(3/2-2\beta)-x}{2},
\frac{x-(2\beta-1)}{4}
\right\}.
\]

The optimal scale is

\[
x_*=\frac{2(1-\beta)}3,
\]

with

\[
\Delta_*(\beta)=\frac{5-8\beta}{12}.
\]

As `beta -> 7/12`, the optimal saving tends to `N^{-1/36}=T^{-1/7}`, stronger than the Route200 missing amount `T^{-1/14-epsilon}`.

## 8. Type-III grouping and family ledger

The three balanced factors may be grouped by their product

\[
n=d\ell k.
\]

The resulting coefficient is divisor/log bounded:

\[
|\eta_n|\le N^{o(1)}.
\]

Since Irving already sums absolute values over its modulus `n`, this coefficient costs only `N^{o(1)}` and no polynomial Type-III family is restored after theorem use.

The selected-divisor dyadic cells, smooth separation cells, and divisor/gcd decompositions are logarithmic or `N^{o(1)}`.

Negative material frequencies are handled by conjugation / absolute numerator. High frequencies are killed by smooth Poisson decay. The `h=0` zero mode is outside Irving Lemma 3.2 and is not reopened here.

## 9. Exact complementary modulus anatomy

Put

\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta.
\]

Then

\[
\lambda+\nu=\frac12,
\qquad
2\lambda<\nu
\iff\beta<7/12.
\]

For a squarefree `q~N^{1/2}`, the absence of any divisor exponent in `(lambda,nu)` is equivalent, away from equality collars, to

\[
\boxed{
q=pr,
\qquad p\text{ prime},
\quad \log_Np\ge\nu,
\quad \log_Nr\le\lambda.
}
\]

Proof: every prime exponent is outside the open divisor window. There cannot be two primes `>=nu`. If there were none, all prime factors would be `<=lambda`; the first partial product exceeding `lambda` would have exponent at most `2lambda<nu`, contradiction. The converse is immediate.

Thus the surviving numerical complement is a unique giant prime times a tiny residual, plus fixed transition collars when a theorem margin is imposed.

## 10. Exact checker

`outputs/G482/checker.py` checks 1,637 rational beta cells and verifies:

- the exact divisor window;
- both boundary identities;
- the optimal balance and saving;
- `lambda+nu=1/2`;
- `nu-2lambda=7/2-6beta`;
- a finite rational model of the complement anatomy.

Final output:

```text
G482 beta cells checked: 1637
Irving divisor window and optimized restored exponents: PASS
Exact no-window complement anatomy q=p*r: PASS
Top-collar gap v-2u = 7/2-6beta: PASS
```

## 11. Post-freeze comparison with G471 / Route205

After freezing the blind provisional note, I read:

- G471 RESULT SHA-256 `f67830dc522b3d3fbe577ca1b7564736d69650920cb0d5f1a821ee81117725bc`;
- G471 TRACE SHA-256 `f6fd09b155f601e9ce749f11d58ac9dee8ef20f549d57c8cf12c2bb0af89f4c9`;
- Route205 SHA-256 `633d37c5a1716cc27c5160a4d0b4678296c8f6795d3860d4444871e74c8207fd`.

The blinded reconstruction agrees with G471/Route205 on every substantive item:

1. same additive-reciprocity orientation;
2. same joint-pair extension of Irving 3.2, independently proved from the same primary proof structure;
3. same exact window `(2beta-1, 3/2-2beta)`;
4. same restored exponents;
5. same optimal factor scale and saving;
6. same one-count-mask legality;
7. same frequency/prefactor cancellation;
8. same giant-prime/tiny-residual complement anatomy;
9. same component-vs-whole guardrail.

The only suggested wording improvement is to state explicitly that the reciprocity/smooth cross-factor is removed **before** Irving theorem use so the arbitrary pair array remains independent of Irving's modulus. G471 already invokes multidimensional partial summation for this purpose, so this is clarification, not a mathematical repair.

## 12. Hostile verdict

**PASS.** The core G471 factorable-modulus deletion survives blind hostile duplication and primary-source inspection.

The correct promoted scope is only the primitive squarefree residual-free Route200 balanced Type-III **off-zero component** on strict factorable-modulus cells. It does not delete the giant-prime/tiny-residual modulus complement, theorem-boundary collars, the zero mode, whole U1, whole H5, or Goldbach.

Goldbach remains OPEN.
