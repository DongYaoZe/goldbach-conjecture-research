# G767 RESULT — exact residual-parity selectors inside Li–Liu and a source-level obstruction to a free insertion

Date: 2026-09-01
Durable child: `goldbach-g767-260901`
Logical session: `s_2a4b24c2c2dcf53c02f53b63`

## Verdict

**EXACT SELECTOR FOUND; NO FREE PARITY BREAK INSIDE THE PUBLISHED LI–LIU ESTIMATES. GOLDBACH REMAINS OPEN.**

There are several exact weights which distinguish the two branches in Li–Liu's `(1+1.9)` theorem. The cleanest are the residual Liouville/Möbius sign and a truncated Möbius divisor sum. They yield exact identities directly comparable with Li–Liu's published positive lower bound.

The strongest reusable formulation is this. Write

\[
D_{1,1.9}(N)=P(N)+S(N),
\]

where `P` is the `r=1` prime-prime branch and `S` is the `r`-prime semiprime branch. On the actual support, put

\[
J_r(N):=\sum_{N=p+rq\atop r=1\text{ or prime},\ r\le q^{9/10}}\lambda(r),
\]

with \(\lambda(1)=1\), \(\lambda(p)=-1\). Then exactly

\[
\boxed{J_r=P-S,\qquad P=\frac{D_{1,1.9}+J_r}{2}.}
\tag{0.1}
\]

Li–Liu prove for every sufficiently large fixed even `N`

\[
D_{1,1.9}(N)>0.0004\,C(N)\frac{N}{\log^2N}.
\]

Therefore the single one-sided fixed-target estimate

\[
\boxed{
J_r(N)\ge -0.0004\,C(N)\frac{N}{\log^2N}
}
\tag{0.2}
\]

would already force `P(N)>0` and hence Goldbach for all sufficiently large even `N`.

G767 does **not** prove (0.2). Instead it shows why the obvious attempt to obtain it by simply inserting the exact parity selector into Li–Liu's existing well-factorable sieve estimates is not source-legal. The exact selector necessarily carries coefficient `-1` on every relevant residual prime; at the full residual range `r<N^{9/19-o(1)}`, a direct well-factorable realization would require an effective level about `N^{18/19-o(1)}`, whereas Li–Liu's unconditional displayed well-factorable distribution levels reach at most exponent `3/5`. Their almost-well-factorable Fouvry–Grupp theorem also cannot carry an arbitrary extra residual factor through the whole `9/19` range under any of its three stated conditions.

Thus the identity exists, but the missing ingredient is a **genuinely new residual-parity correlation estimate before positivity**, not a new algebraic choice of `mu`, `lambda`, or a logarithmic derivative.

---

## 1. Primary-source interface

The positive literature input used here is the current source preserved and independently read from

Jiamin Li and Jianya Liu, *Theorem `(1+1.9)` on the Goldbach Conjecture*, arXiv:2606.05224v2 (2026).

Primary TeX used: `outputs/G745/sources/li_liu_src/1+1.9v2.tex`, SHA-256

`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

Theorem `Goldbach1` states that, for every sufficiently large fixed even `N`,

\[
D_{1,1.9}(N)>0.0004\,C(N)\frac{N}{\log^2N},
\tag{1.1}
\]

where `D` counts `N=p+rq`, with `p,q` prime, `r=1` or prime, and

\[
r\le q^{9/10}.
\tag{1.2}
\]

The proof specializes

\[
\alpha=\frac4{53},\qquad
\beta=\frac4{33},\qquad
\gamma=\frac3{11},\qquad
\tau=\frac9{19}-\varepsilon,
\tag{1.3}
\]

and the final displayed calculation is

\[
4D_{1,1.9}(N)\ge0.00172\,C(N)\frac{N}{\log^2N}.
\tag{1.4}
\]

For robust comparison below, G767 uses the theorem's advertised constant `0.0004`, not the small numerical slack between (1.4) and (1.1).

The semiprime branch has a unique residual orientation. If `r,q>1` are prime and `r<=q^(9/10)`, then `r<q`; the swapped orientation cannot also satisfy the same inequality, and `r=q` is impossible. Thus the branch decomposition below preserves Li–Liu's one-count structure.

---

## 2. Exact residual Liouville/Möbius identity

Let

- `P(N)` be the number of Li–Liu representations with `r=1`;
- `S(N)` be the number with `r` prime.

Then

\[
D_{1,1.9}=P+S.
\tag{2.1}
\]

On the allowed residual support `{1} union {primes}`, both the Möbius function and the Liouville function have values

\[
\mu(r)=\lambda(r)=
\begin{cases}
1,&r=1,\\
-1,&r\text{ prime}.
\end{cases}
\tag{2.2}
\]

Consequently

\[
J_r:=\sum_{\text{Li--Liu reps}}\lambda(r)=P-S,
\tag{2.3}
\]

and therefore

\[
\boxed{
P=\frac{D_{1,1.9}+J_r}{2},\qquad
S=\frac{D_{1,1.9}-J_r}{2}.
}
\tag{2.4}
\]

This is an exact fixed-`N` identity; no target average and no positive norm has been introduced.

Combining (2.4) with (1.1) proves the following sufficient theorem target.

### Residual-parity target

If, for every sufficiently large fixed even `N`,

\[
J_r(N)\ge-0.0004\,C(N)\frac{N}{\log^2N},
\tag{2.5}
\]

then

\[
2P=D_{1,1.9}+J_r>0.
\]

Thus (2.5) would imply the binary Goldbach conjecture for all sufficiently large even integers.

Classification: (2.1)–(2.5) are **proved_lemma / open theorem target**. G767 supplies the identity, not the needed bound.

---

## 3. Exact divisor and logarithmic-derivative selectors on `r`

Möbius inversion gives, for every positive integer `r`,

\[
\boxed{
\mathbf 1_{r=1}=\sum_{d\mid r}\mu(d).
}
\tag{3.1}
\]

Hence on the Li–Liu support

\[
P(N)=\sum_{\text{Li--Liu reps}}\sum_{d\mid r}\mu(d).
\tag{3.2}
\]

If one works only with the semiprime support arising from their fundamental weight, then `r<N^tau`; therefore the divisor sum may be truncated exactly at `R=N^tau`:

\[
\mathbf 1_{r=1}=\sum_{\substack{d\mid r\\d<R}}\mu(d)
\qquad(r=1\text{ or prime }r<R).
\tag{3.3}
\]

A logarithmic-derivative version is equally exact on this support:

\[
\boxed{
\mathbf1_{r=1}=1-\frac{\Lambda(r)}{\log r},
}
\tag{3.4}
\]

where the quotient term is defined as zero at `r=1`. Formula (3.4) is merely `1` on the unit and `0` on a prime.

These formulas show that lack of an algebraic selector is **not** the obstruction. Any of them immediately converts the desired prime branch into a signed correction to the positive `(1+1.9)` count.

---

## 4. A selector literally inside Li–Liu's fundamental weight

The most direct support-level identity uses Li–Liu's own Proposition `Goldbachbasic`.

They set

\[
\mathscr A=\{N-p:p<(1-\varepsilon)N\}
\]

and define

\[
\begin{aligned}
w(n)=&\mathbf1_{P^-(n)\ge N^\alpha}
-\mathbf1_{\Omega(n)=2}\mathbf1_{P^-(n)\ge N^\tau}\\
&+\mathbf1_{\Omega(n)\ge3}\mathbf1_{P^-(n)\ge N^\tau}
-\mathbf1_{\Omega(n)\ge3}\mathbf1_{P^-(n)\ge N^\alpha}.
\end{aligned}
\tag{4.1}
\]

Their exact case analysis shows that `w(n)=1` precisely when

1. `n` is prime; or
2. `n=rq` with primes `r,q`, `N^alpha<=r<N^tau`, and `q>epsilon N^(1-tau)`;

and `w(n)=0` otherwise.

Put

\[
\kappa_R(n):=\sum_{\substack{d\mid n\\d<R}}\mu(d),
\qquad R=N^\tau.
\tag{4.2}
\]

For sufficiently large `N`, on the support `w(n)=1`:

- if `n` is prime, then `n>epsilon N>R`, so only `d=1` contributes and `kappa_R(n)=1`;
- if `n=rq`, then `r<R`, while
  \[
  q>\varepsilon N^{1-\tau}>N^\tau=R
  \]
  for large `N`, since `1-2tau=1/19+2epsilon>0`; hence the only divisors below `R` are `1,r` and `kappa_R(n)=1-1=0`.

Therefore the actual prime branch in the macroscopic Li–Liu certificate satisfies the exact identity

\[
\boxed{
P_{\mathscr A}(N)=\sum_{n\in\mathscr A}w(n)\kappa_{N^\tau}(n).
}
\tag{4.3}
\]

Equivalently, because `lambda(n)=-1` on a prime and `+1` on a product of two primes,

\[
\boxed{
P_{\mathscr A}(N)=\frac12\sum_{n\in\mathscr A}w(n)(1-\lambda(n)).
}
\tag{4.4}
\]

This is the requested residual-parity identity **inside the literal Li–Liu support**.

---

## 5. Why multiplying the published sieve inequalities by `kappa_R` is invalid

The exact selector (4.2) is not nonnegative on the intermediate support used during the Buchstab/sieve decomposition.

For example, if primes `p1,p2<R` satisfy `p1 p2>R`, then

\[
\kappa_R(p_1p_2)=1-1-1=-1,
\tag{5.1}
\]

because `1,p1,p2` are below `R` while `p1p2` is not.

Thus the fact that `kappa_R` is a `0/1` selector on the **already classified final `w=1` support** cannot be moved backwards through Li–Liu's chain of lower and upper sieve inequalities. Their derivation repeatedly drops nonnegative terms and replaces positive counts by upper/lower bounds. Multiplying those earlier counts by a sign-changing `kappa_R` reverses or destroys those inequality steps.

This is a precise sign obstruction: the parity information appears only after the same factor-count classification that the weighted sieve uses to create the positive union.

The diagnostic `selector_diagnostic.py` checks this phenomenon on finite examples; it is evidence only, while (5.1) is exact algebra.

---

## 6. Any exact divisor selector is forced to carry the Möbius prime coefficient

There is no freedom to evade the sign in (3.3) by choosing a different divisor kernel.

Let

\[
K(r)=\sum_{d\mid r}a(d)
\tag{6.1}
\]

be any divisor-sum selector satisfying

\[
K(1)=1,\qquad K(p)=0
\tag{6.2}
\]

for every relevant residual prime `p`. Then

\[
a(1)=1,
\]

and for every such prime

\[
0=K(p)=a(1)+a(p)
\quad\Longrightarrow\quad
\boxed{a(p)=-1.}
\tag{6.3}
\]

Composite values of `a` cannot alter this conclusion on prime residual support.

Therefore every exact divisor-sum separator has the same full-strength negative coefficient on each residual prime as the truncated Möbius kernel. Changing from `mu` to another truncated divisor sum cannot by itself remove the parity difficulty.

Classification: **proved_lemma**.

---

## 7. Direct well-factorable realization hits an `18/19` level wall

Li–Liu define a coefficient `lambda_sieve(q)` to be well-factorable of level `Q` if, among other conditions, for **every** factorization `Q=Q1 Q2` it can be written

\[
\lambda_{sieve}=\lambda_1*\lambda_2,
\tag{7.1}
\]

with `lambda_i` supported below `Qi`.

This gives an elementary support obstruction for trying to use the exact parity divisor kernel itself as a well-factorable modulus coefficient.

Take the balanced decomposition `Q1=Q2=sqrt(Q)`. For every prime `p>=sqrt(Q)`, both factor functions vanish at `p`, so

\[
\lambda_{sieve}(p)
=\lambda_1(1)\lambda_2(p)+\lambda_1(p)\lambda_2(1)=0.
\tag{7.2}
\]

But by (6.3), an exact separator of all residual primes up to `R=N^tau` requires coefficient `-1` at every relevant prime below `R`. Since the residual interval begins at `N^alpha` and `alpha=4/53` is far below the square root of every level considered here, primes occur in the interval between `sqrt(Q)` and `R` whenever `sqrt(Q)` is a fixed power below `R`. Hence, at exponent level, a direct well-factorable realization requires

\[
\boxed{Q\ge R^{2-o(1)}=N^{2\tau-o(1)}=N^{18/19-o(1)}.}
\tag{7.3}
\]

Li–Liu's unconditional `Wu-level` lemma displays a piecewise distribution exponent whose maximum is `3/5`; their `Fouvry-new` level is at most `5/9`. Thus the direct parity-selector level deficit is at least

\[
\frac{18}{19}-\frac35=\frac{33}{95}\approx0.34737
\tag{7.4}
\]

in the exponent, before small epsilon margins.

The same scale appears directly in their well-factorable linear-sieve condition `z<=Q^(1/2)`: an exact divisor sieve reaching `z=R=N^tau` would need `Q>=R^2`.

### Scope guardrail

This does **not** prove that every possible reorganization of the Li–Liu proof requires level `18/19`. It proves a no-go for the most literal implementation in which the exact residual divisor selector is itself required to live in the published well-factorable modulus class. A new bilinear/switching arrangement might expose the physical residual prime as a separate variable instead; that would be a genuinely new analytic estimate, not a free insertion into the existing certificate.

---

## 8. The almost-well-factorable Fouvry–Grupp interface also misses the full residual range

Li–Liu's Lemma `Fouvry-level` allows a well-factorable factor of level `Q1` together with an auxiliary arithmetic factor `xi` of support `Q2`, under one of the conditions

\[
\begin{array}{ll}
\text{(C.1)}&Q_2\le Q_1,\quad Q_1Q_2\le X^{4/7-\varepsilon},\\
\text{(C.2)}&Q_2\ge Q_1,\quad Q_1Q_2^6\le X^{2-\varepsilon},\\
\text{(C.3)}&\xi=\Lambda,\quad Q_1Q_2\le X^{11/20-\varepsilon},\quad Q_2\le X^{1/3-\varepsilon}.
\end{array}
\tag{8.1}
\]

At the Li–Liu scale `X asymp N`, carrying the whole residual factor through such an auxiliary slot means `Q2` reaches

\[
R=N^{9/19-o(1)}.
\]

Then:

- in (C.1), `Q1>=Q2` forces `Q1Q2>=R^2=N^{18/19-o(1)}`, far above `N^{4/7}`;
- in (C.2), even the optimistic `Q1=1` leaves `R^6=N^{54/19-o(1)}>N^2`;
- (C.3) is tailored to `xi=Lambda`, which matches the logarithmic-derivative idea, but it explicitly requires `Q2<=N^{1/3-o(1)}`, whereas the residual range extends to `N^{9/19-o(1)}`.

Thus the published almost-well-factorable theorem does not absorb an exact full-range residual parity/logarithmic selector either.

Again, this is a theorem-interface obstruction, not a universal impossibility theorem for future switching or dispersion arguments.

---

## 9. What partial truncation can and cannot do

For a smaller cutoff `R0=N^rho`, define

\[
K_{R_0}(r)=\sum_{\substack{d\mid r\\d<R_0}}\mu(d).
\tag{9.1}
\]

On residual support `r=1` or prime,

\[
K_{R_0}(r)=
\begin{cases}
1,&r=1,\\
0,&r<R_0\text{ prime},\\
1,&r\ge R_0\text{ prime}.
\end{cases}
\tag{9.2}
\]

So a truncated selector can exactly peel the lower residual-prime segment while leaving the prime branch plus an upper semiprime collar.

The direct level test in Section 7 is compatible with the published `3/5` ceiling only up to about

\[
2\rho\le\frac35,
\qquad\rho\le\frac3{10},
\tag{9.3}
\]

while the special `xi=Lambda` clause in (C.3) has a natural upper boundary near `1/3`.

This suggests a concrete architecture for a successor: separate the easy lower residual range and focus genuinely new parity-sensitive technology on the upper collar roughly

\[
N^{1/3}\lesssim r<N^{9/19}.
\tag{9.4}
\]

G767 does **not** claim that the published proof already yields a positive prime lower bound after such peeling. The inequality ledger would have to be rebuilt and audited; (9.3)–(9.4) are theorem-design guidance only.

---

## 10. Candidate-weight classification

| Candidate | Exact separation? | Compatible for free with current positive certificate? | Reason |
|---|---:|---:|---|
| residual `lambda(r)` | yes | no | gives exact signed correlation `P-S`; no published bound for it |
| residual `mu(r)` | yes | no | identical on `{1,prime}`; same parity sign |
| `sum_{d|r} mu(d)` | yes | no | exact delta at `r=1`, but coefficient `-1` on every residual prime is forced |
| truncated `sum_{d|r,d<R} mu(d)` | yes on bounded residual support | no at full `R=N^tau` | sign-changing before final support; direct WF level ~`R^2` |
| `1-Lambda(r)/log r` | yes | no at full range | Fouvry-level (C.3) only allows the auxiliary Lambda factor to scale `<=N^(1/3-o(1))` |
| parity-sensitive Buchstab recombination | potentially | unresolved/new theorem | must preserve sign through the complete weighted inequality; no identity alone supplies the missing estimate |

The common feature is structural: exact prime-vs-semiprime separation necessarily reintroduces a parity-sensitive signed quantity at main-term scale.

---

## 11. Finite diagnostic

G767 preserves:

- `selector_diagnostic.py`, SHA-256 `d59525ac3fa9d7d323ce31ade117d3211db94f1c53ac3f25bd496d298aab8e7e`;
- `selector_diagnostic.txt`, SHA-256 `3a1551d0bf542f795686deca9b7f1cb12b1a80c8a3c89d228ea429a3d4605279`.

The diagnostic verifies:

1. `kappa_R=1` on a prime above `R`;
2. `kappa_R=0` on a certificate-shaped semiprime `r q` with `r<R<q`;
3. a negative intermediate-support example `kappa_R(83*89)=-1` for `R=100`;
4. the balanced well-factorability prime-support contradiction at a finite sample level.

It ends with `SELECTOR_DIAGNOSTIC=PASS`. These finite checks are diagnostic only; all identities and support arguments above are exact.

---

## 12. Parent-facing theorem target

The shortest useful successor statement is not another combinatorial identity. It is the following fixed-target one-sided correlation theorem:

> **Residual-parity theorem target.** For every sufficiently large even `N`, on the exact Li–Liu `(1+1.9)` representation support,
> \[
> \sum \lambda(r)\ge -0.0004\,C(N)N/\log^2N.
> \]

This target is exactly strong enough to combine with Li–Liu's published strict lower bound and force a prime-prime representation. It keeps the physical parity sign until the end and does not require estimating the positive semiprime branch by an unrelated transformed norm.

A second, more local successor is to rebuild the weighted sieve with a truncated divisor/logarithmic selector through `r<=N^(1/3-o(1))`, then attack only the upper residual collar by a new prime-variable switching/dispersion theorem. That would need a fresh inequality ledger; it is not supplied by current Li–Liu lemmas.

## 13. Status

- Li–Liu Theorem `(1+1.9)` and constants: **literature, primary-source read**.
- Exact `P/S/J_r` identities: **proved_lemma**.
- Exact residual divisor/log-derivative selectors: **proved_lemma**.
- Exact certificate-local identity `P_A=sum w kappa_R`: **proved_lemma**.
- Nonnegativity failure of `kappa_R` on intermediate support: **proved_lemma**.
- Forced prime coefficient `a(p)=-1` for any exact divisor selector: **proved_lemma**.
- Direct well-factorable-selector `18/19` level wall: **proved_lemma with stated scope**.
- Full-range failure of Li–Liu `Fouvry-level` conditions for an auxiliary residual factor: **proved theorem-interface check**.
- Bound (0.2): **open theorem target**.
- Binary Goldbach conjecture: **OPEN**.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
