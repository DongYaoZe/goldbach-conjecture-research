# G482 PROVISIONAL — blind hostile reconstruction of factorable-modulus Irving deletion

Date: 2026-08-30
Durable child: `goldbach-g482-260830`
Logical session: `s_26c6ed1c022cf324677c1844`

## Blindness fence

This note was completed **before reading G471 RESULT/TRACE or Parent Route205**. Inputs used were only:

- `00_RESEARCH_PROTOCOL.md`;
- Parent Route200;
- Parent Route125 normalization;
- Irving, *Average bounds for Kloosterman sums over primes* (arXiv:1301.6372), primary PDF, especially Lemma 3.2 and its proof.

Primary Irving PDF SHA-256:

`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

## Provisional verdict

**PASS WITH AN EXPLICIT THEOREM-INTERFACE REPAIR. Goldbach remains OPEN.**

The factorable-modulus idea is real. Additive reciprocity converts the balanced post-`9/16` Type-III obstruction into exactly the fixed-numerator average to which Irving Lemma 3.2 has the right strength. The exact divisor window is

\[
\boxed{2\beta-1<x<\frac32-2\beta},
\qquad \frac9{16}<\beta<\frac7{12},
\]

where `x=log_N a` for a factorization of the original square-root modulus `q=ab`, `q~N^{1/2}`.

The apparent coefficient objection is subtle. Irving's **stated** Lemma 3.2 uses separated coefficients `alpha_l beta_m`, so a bare invocation with a deterministic one-count pair mask `eta(a,b)` would not be formally legal. However, inspection of the primary proof shows that Lemma 3.2 extends verbatim to an arbitrary bounded joint coefficient

\[
\gamma_{l,m},\qquad |\gamma_{l,m}|\le1,
\]

provided it is independent of the theorem modulus. This proved extension legalizes the deterministic one-count factor-pair mask, the product cutoff `ab~Q`, the squarefree/coprime restrictions, and `mu(a)mu(b)` simultaneously. Thus the route is not refuted; the repair is to state and prove this joint-coefficient extension rather than silently cite the printed separated-coefficient theorem.

The exact complement of the open factorable window has a rigid anatomy:

\[
\boxed{q=pr,\qquad p\ge N^{3/2-2\beta-o(1)},\qquad r\le N^{2\beta-1+o(1)},}
\]

with `p` the unique large prime factor, away from theorem-boundary collars. This follows from the identity

\[
(2\beta-1)+(3/2-2\beta)=1/2
\]

and the strict inequality

\[
2(2\beta-1)<3/2-2\beta
\iff \beta<7/12.
\]

So the factorable-modulus component is genuinely deleted, but a prime-times-short-residual complementary modulus family remains.

---

## 1. Starting Type-III family and Route125 normalization

Route200 leaves, for

\[
Q=N^{1/2},\qquad P=N^\beta,\qquad 9/16<\beta<7/12,
\]

a balanced weighted Type-III obstruction whose reciprocal phase is schematically

\[
e_q(Kh\overline{d\ell k}),
\qquad d,\ell,k\asymp P^{1/3},
\]
with `n=d ell k ~ P` and Route125 material frequency length

\[
\boxed{H=P/Q=N^{\beta-1/2}}.
\]

The Route125 Poisson prefactor is `H^{-1}` at power scale. The zero frequency is not part of the present argument and remains attached to its already separate zero/principal treatment.

The triple coefficient may be compressed to a coefficient `c(n)` on `n~P`; its representation multiplicity and the Vaughan/divisor/log weights are `N^{o(1)}`. After an outer absolute value over the new modulus `n`, this costs only `N^{o(1)}`.

---

## 2. Additive reciprocity is exactly the useful orientation

On the primitive coprime layer `(q,n)=1`, additive reciprocity gives

\[
 e_q(Kh\bar n)
 =e_n(-Kh\bar q)\,e\!\left(\frac{Kh}{qn}\right).
\]

Write the original square-root modulus as

\[
q=ab,
\qquad A=N^x,
\qquad B=N^{1/2-x},
\qquad AB\asymp Q=N^{1/2}.
\]

Then the theorem-facing reciprocal phase is

\[
e_n(-Kh\overline{ab}).
\]

Thus Irving's modulus variable is **not the original `q`**. It is the Type-III product

\[
\boxed{n=d\ell k\asymp P=N^\beta},
\]

while Irving's two bilinear variables are the factors `a,b` of the original modulus.

The fixed adversarial target is preserved: for each fixed nonzero `h`, the Irving numerator is `|Kh|` (at the primitive root, `K` has physical scale `N`). Irving Lemma 3.2 allows arbitrary positive numerator and does not require numerator primitivity.

The smooth reciprocity correction `e(Kh/(qn))` and the remaining Route125 smooth amplitude can be separated into `n`-only and `(a,b)`-only factors by the same finite smooth/Mellin separation used in the Route125 normalization, at `N^{o(1)}` cost on material frequencies. Crucially the resulting joint pair coefficient is independent of Irving's modulus `n`.

---

## 3. Exact Irving Lemma-3.2 ledger

Irving Lemma 3.2 states, in the paper's notation,

\[
\sum_{r\sim R}|W_{A_0,r}|
\ll
\left(1+\frac{A_0}{LMR}\right)^{1/2}
\left(RLM^{1/2}+R^{1/2}L^{5/4}M^{3/2}\right)(A_0R)^\varepsilon.
\]

Apply it with

\[
R=P=N^\beta,
\qquad L=A=N^x,
\qquad M=B=N^{1/2-x},
\qquad A_0=|Kh|\asymp N|h|.
\]

Since

\[
LMR=ABP=QP,
\qquad
\frac{N}{QP}=\frac1H,
\]

the numerator factor is

\[
\boxed{
\left(1+\frac{|Kh|}{ABP}\right)^{1/2}
\ll
\left(1+\frac{|h|}{H}\right)^{1/2}N^{o(1)}.
}
\]

For `|h|<=H(log N)^C`, this costs only a polylogarithm. The smooth Fourier tail is arbitrary-log/power small. Therefore the `H` material frequencies cancel the Route125 `H^{-1}` Poisson prefactor with no positive power loss.

The two physical powers are exactly

\[
E_1=\beta+\frac14+\frac{x}{2},
\]

and

\[
E_2=\frac\beta2+\frac34-\frac{x}{4}.
\]

Hence

\[
E_1<1
\iff
x<\frac32-2\beta,
\]

and

\[
E_2<1
\iff
x>2\beta-1.
\]

Thus the exact open divisor window is

\[
\boxed{
J_\beta=\left(2\beta-1,\frac32-2\beta\right).
}
\]

Because

\[
\left(2\beta-1\right)+\left(\frac32-2\beta\right)=\frac12,
\]

the window is invariant under the complement map `x -> 1/2-x`: if `a` is good, then `b=q/a` is automatically good.

The fixed-power margin on one dyadic divisor cell is

\[
\boxed{
\Delta(\beta,x)
=
\min\left\{
\frac12\left(\frac32-2\beta-x\right),
\frac14\left(x-(2\beta-1)\right)
\right\}.
}
\]

The optimal continuous balance is

\[
x_*=\frac{2(1-\beta)}3,
\]

where both powers coincide and

\[
\boxed{
\Delta_*(\beta)=\frac{5-8\beta}{12}>0.
}
\]

No claim is made on equality/boundary collars.

---

## 4. Joint-coefficient extension of Irving Lemma 3.2

### Lemma G482-A

The bound of Irving Lemma 3.2 remains valid if the product coefficient `alpha_l beta_m` is replaced by an arbitrary bounded array

\[
\gamma_{l,m},\qquad |\gamma_{l,m}|\le1,
\]

independent of the theorem modulus.

### Proof from Irving's primary argument

First impose the same support coprimality to the fixed numerator as in Irving's first stage. The printed proof begins by triangle-summing over `l`:

\[
\sum_{r\sim R}|W_r|
\le
\sum_{l\sim L}W_1(l),
\]

where, for each fixed `l`, `W_1(l)` is a modulus average of the absolute value of the inner `m`-sum.

For a joint coefficient, simply replace the inner coefficient by `gamma_{l,m}`. Cauchy in the theorem modulus gives

\[
W_1(l)^2
\le
R\sum_{r\sim R}
\left|\sum_m\gamma_{l,m}e_r(A_0\overline{lm})\right|^2.
\]

After expansion, the coefficients appear only as

\[
\gamma_{l,m_1}\overline{\gamma_{l,m_2}},
\]

whose absolute value is at most one. Irving immediately bounds the resulting modulus exponential sums in absolute value. Therefore every subsequent line — additive reciprocity, partial summation, diagonal `m_1=m_2`, Lemma 2.1 on the off-diagonal, and the gcd average — is unchanged.

To remove the support-coprimality restriction, Irving factors `(l,A_0)=u` and then `(m,A_0/u)=v`. The transformed coefficient is merely

\[
\gamma_{uk,vj},
\]

still bounded by one. The same generalized coprime-support argument applies for each divisor factorization, and the number of such factorizations costs only `A_0^epsilon` as in the printed proof.

Thus Lemma G482-A is proved directly from the primary source.

### Consequence for the deterministic one-count pair mask

For each factorable squarefree original modulus `q`, choose deterministically exactly one ordered factorization

\[
q=a(q)b(q),
\qquad \log_N a(q)\in J_\beta,
\]

for example by a fixed lexical/minimal rule after fixing the dyadic divisor cell. Define

\[
\eta(a,b)=1_{a=a(ab),\ b=b(ab)}.
\]

This is genuinely nonseparable. A bare application of the **printed statement** of Lemma 3.2 would therefore be invalid.

But Lemma G482-A allows the joint coefficient

\[
\gamma_{a,b}
=
\eta(a,b)\mu(a)\mu(b)
1_{ab\sim Q}
\times(\text{bounded smooth pair weight}).
\]

Since the original `mu(q)` support is squarefree, `(a,b)=1` and

\[
\mu(q)=\mu(a)\mu(b).
\]

Hence the deterministic one-count mask is legal **after this explicit proof-level extension**. There is no divisor multiplicity loss.

---

## 5. Exact complement anatomy

Put

\[
u:=2\beta-1,
\qquad
v:=\frac32-2\beta.
\]

Throughout the open range

\[
\frac9{16}<\beta<\frac7{12},
\]

we have

\[
0<u<\frac14<v<\frac12,
\qquad
u+v=\frac12,
\]

and crucially

\[
\boxed{2u<v}
\iff
\boxed{\frac72-6\beta>0}.
\]

Let `q~N^{1/2}` be squarefree and suppose it has **no divisor** with exponent in `(u,v)`.

Every prime factor exponent of `q` is itself a divisor exponent, so each prime factor is either `<=u` or `>=v`. There can be at most one prime factor `>=v`, because `2v>1/2`.

If there were none, all prime factors would be `<=u`. Multiply prime factors in any order and stop at the first partial product whose exponent exceeds `u`. Its exponent is at most `2u<v`, producing a divisor in `(u,v)`, contradiction.

Therefore exactly one prime factor `p` satisfies

\[
\log_Np\ge v.
\]

Its complementary residual obeys

\[
\log_N(q/p)\le u.
\]

Conversely, if

\[
q=pr,
\qquad
\log_Np\ge v,
\qquad
\log_Nr\le u,
\]

then every divisor not containing `p` has exponent `<=u`, while every divisor containing `p` has exponent `>=v`; hence no divisor lies in `(u,v)`.

Thus, away from fixed theorem collars, the complement is **exactly**

\[
\boxed{
q=pr,
\qquad
p\text{ prime},
\quad p\ge N^{3/2-2\beta},
\quad r\le N^{2\beta-1}.
}
\]

At `beta=7/12`, the strict gap `v-2u` collapses, so the hostile top equality remains a transition boundary rather than part of this fixed-power statement.

---

## 6. Scope and ledger

- fixed adversarial `N`: preserved; no target average is introduced;
- nonzero frequencies: fully restored; `H^{-1}` cancels the material `H` family and Irving's numerator factor is `(1+|h|/H)^{1/2}`;
- negative frequencies: handled by conjugation / absolute numerator;
- high frequencies: killed by Route125 smooth Fourier decay;
- zero frequency: **not** estimated by Irving and is not reopened here;
- theorem numerator gcd: Irving Lemma 3.2 already permits arbitrary positive numerator, so no primitive-numerator descent is required;
- Type-III `d,l,k` representations: compressed into the new modulus `n`, costing only divisor-bounded `N^{o(1)}` after the outer modulus absolute value;
- squarefree original modulus: inherited from `mu(q)`; it makes the exact pair sign `mu(a)mu(b)` valid;
- one-count selector: exact and no multiplicity loss, but requires Lemma G482-A;
- divisor cells and smooth separations: logarithmic / `N^{o(1)}`;
- equality lines and shrinking top collar: not promoted to fixed-power deletion;
- complementary prime-times-short-residual modulus family: remains open here;
- whole H5 / Goldbach: not proved.

## Independent checker

`outputs/G482/checker.py` verifies with exact rational arithmetic:

- 1,637 rational `beta` cells in `(9/16,7/12)`;
- the exact Irving divisor window;
- both boundary identities `E_1(v)=E_2(u)=1`;
- the optimal balance `x_*=2(1-beta)/3` and margin `(5-8beta)/12`;
- `u+v=1/2` and the top-collar gap `v-2u=7/2-6beta`;
- a finite exact rational model of the no-window complement anatomy.

Output:

```text
G482 beta cells checked: 1637
Irving divisor window and optimized restored exponents: PASS
Exact no-window complement anatomy q=p*r: PASS
Top-collar gap v-2u = 7/2-6beta: PASS
```

## Provisional classification

| item | blind G482 verdict |
|---|---|
| additive reciprocity `q -> n=d ell k` orientation | **PASS** |
| Irving Lemma 3.2 numerical strength | **PASS** |
| exact divisor window `(2beta-1, 3/2-2beta)` | **PROVED** |
| full Route125 material-frequency restoration | **PASS** |
| bare printed Lemma 3.2 permits a nonseparable one-count mask | **NO** |
| proof of Lemma 3.2 extends to arbitrary bounded joint pair coefficient | **YES, PROVED G482-A** |
| deterministic one-count mask after G482-A | **LEGAL** |
| no-window modulus anatomy | **exactly one large prime times residual `<=N^(2beta-1)` away from collars** |
| complete post-`9/16` Type-III obstruction | **NOT CLOSED; complementary modulus anatomy remains** |
| Goldbach | **OPEN** |

**Blind provisional verdict: PASS WITH EXPLICIT INTERFACE REPAIR.**
