# G555 RESULT — hostile source/gcd-ledger audit of the G553 I30 cross-gcd lemma

Date: 2026-08-31
Durable child: `goldbach-g555-260831`

## Verdict

**PASS WITH TWO EXPLICIT SCOPE CLARIFICATIONS.**

I independently rechecked G553's new large-cross-product-gcd component against the literal Route214/G501 packet and A. J. Irving's primary Lemma 2.1. I find no exponent-changing error in

\[
\boxed{
\mathcal M_G^{\rm off}\ll P^{3+o(1)}G^{-3/2}
}
\tag{555.1}
\]

or in the consequence

\[
\boxed{
G\ge P^{1/6+\varepsilon}
\Longrightarrow
\mathcal M_G^{\rm off}
\ll P^{11/4-(3/2)\varepsilon+o(1)}.
}
\tag{555.2}
\]

The proof is source-legal on the exact hostile-certified **off-zero** packet, and the two clarifications below change no power exponent:

1. the component lemma must state explicitly that the inherited packet has a **nonzero integer numerator**
   \[
   0<|A|\le P^{2+o(1)};
   \]
   the divisor ledgers used for `S1,S2` are not valid as stated for `A=0`. Route214/G501 already separates the zero/principal layers, so this is a scope clarification rather than a failure of the physical component;
2. `C\asymp P` at fixed-power scale may carry a frozen `P^{o(1)}` cofactor/interval-length factor. In the literal Irving bound this makes `(Z-Y)/q'+1` at most `P^{o(1)}`, not necessarily an absolute constant. The factor is harmless and is already absorbed in (555.1).

Thus the G553 large-`G` deletion may be promoted as a hostile-audited **second-moment component reduction**, but not as a whole-I30 theorem. Goldbach remains **OPEN**.

---

## 1. Exact packet being audited

The hostile-certified Route214/G501 reduction, as restated independently by G540, yields after freezing short packet parameters

\[
W_C=
\sum_{l,m\asymp P^{1/2}}
\alpha_l\beta_m e_C(A\overline{lm}),
\qquad C\asymp P,
\tag{555.3}
\]

where:

- this is an off-zero material-frequency packet, so `A` is a fixed **nonzero integer** on the packet;
- uniformly,
  \[
  |A|\le P^{2+o(1)};
  \]
- the physical divisor-bounded arrays are independent of `C` after the certified Route214 scalar/twist removal;
- the physical transformed modulus family has `P^{1+o(1)}` members and can be enlarged to the full corresponding dyadic integer interval before taking an upper bound;
- `(lm,C)=1` is retained wherever the inverse occurs;
- fixed adversarial even Goldbach target `N` is used throughout, with no target average.

The sufficient second-moment target inherited from G540 is

\[
\sum_{C\asymp P}|W_C|^2\ll P^{11/4-\delta}
\tag{555.4}
\]

for some fixed `delta>0`.

Compress only for bookkeeping,

\[
n=lm,
\qquad
\gamma_n=\sum_{lm=n}\alpha_l\beta_m.
\]

Divisor-boundedness gives

\[
|\gamma_n|\le P^{o(1)},
\qquad
\sum_n|\gamma_n|^2\le P^{1+o(1)}.
\tag{555.5}
\]

The product structure is retained through the gcd layer and is not replaced by a generic arbitrary sequence theorem.

---

## 2. Reciprocity and the lcm conductor are exact

Open the off-diagonal square and write

\[
g=(n_1,n_2),
\qquad n_1=ga,
\qquad n_2=gb,
\qquad (a,b)=1.
\tag{555.6}
\]

On a dyadic `g\asymp G` layer, `a,b\asymp X=P/G` up to fixed dyadic constants.

For `(C,n_1n_2)=1`, additive reciprocity gives

\[
e_C(A\bar n_1)e_C(-A\bar n_2)
=
 e_{n_1}(-A\bar C)e_{n_2}(A\bar C)
 e\!\left(
 \frac AC\left(\frac1{n_1}-\frac1{n_2}\right)
 \right).
\tag{555.7}
\]

Choose one inverse of `C` modulo

\[
q'={\rm lcm}(n_1,n_2)=gab.
\]

It reduces to the needed inverse modulo both `ga` and `gb`, and hence

\[
 e_{ga}(-A\bar C)e_{gb}(A\bar C)
 =
 e_{gab}(A(a-b)\bar C).
\tag{555.8}
\]

No coprimality between `g` and either `a` or `b` is required. The equality

\[
{\rm lcm}(ga,gb)=gab
\]

follows directly from `(a,b)=1` and `g=(n_1,n_2)`.

I also exhaustively checked the rational congruence identities on small coprime tuples; no counterexample occurred. These finite checks are diagnostic only; (555.7)--(555.8) are exact algebraic identities.

---

## 3. The Archimedean weight costs only `P^{o(1)}`

Let

\[
w(C)=e\!\left(
 \frac AC\left(\frac1{n_1}-\frac1{n_2}\right)
\right).
\]

Since `n_i\asymp P`,

\[
\left|\frac1{n_1}-\frac1{n_2}\right|\ll P^{-1},
\]

and `|A|\le P^{2+o(1)}`. For `C\asymp P^{1+o(1)}` at the exact frozen transformed scale,

\[
|\arg w(C)|\le P^{o(1)},
\qquad
\int |w'(t)|\,dt\le P^{o(1)}.
\tag{555.9}
\]

Therefore partial summation reduces the weighted sum to uniform unweighted interval sums at a `P^{o(1)}` cost. This is legal because Irving Lemma 2.1 is uniform for arbitrary real endpoints `Y<Z`.

---

## 4. Literal Irving Lemma 2.1 and the `+1` term

Irving's primary Lemma 2.1 states, for integers `B,q'`, `q'>1`,

\[
\sum_{Y<C\le Z\atop(C,q')=1}
 e_{q'}(B\bar C)
\ll_\eta
\left(
(B,q')\left(\frac{Z-Y}{q'}+1\right)
+q'^{1/2}
\right)q'^\eta.
\tag{555.10}
\]

Here

\[
B=A(a-b),
\qquad
D=(B,q'),
\qquad
q'=gab\asymp \frac{P^2}{g}.
\tag{555.11}
\]

The transformed `C` interval has length `H=P^{1+o(1)}`. Since `g\ll P`,

\[
\frac{H}{q'}
\ll P^{o(1)}\frac gP
\le P^{o(1)}.
\]

Thus the literal source gives

\[
\ll P^{o(1)}(D+q'^{1/2}).
\]

Because `1\le D\le q'`, both terms are bounded by `\sqrt{Dq'}` up to an absolute factor. Therefore

\[
\boxed{
\sum_{C\asymp P\atop(C,q')=1}
 e_{q'}(B\bar C)w(C)
\ll
P^{1+o(1)}g^{-1/2}D^{1/2}.
}
\tag{555.12}
\]

This recovers G553's (553.17), including the endpoint `+1` from the primary theorem. No primitive-numerator hypothesis has been inserted.

---

## 5. Hostile audit of the gcd inequality

Since `(a,b)=1`,

\[
(a-b,ab)=1.
\tag{555.13}
\]

G553 uses

\[
D=(A(a-b),gab)
\le
(A,ab)\,(A(a-b),g).
\tag{555.14}
\]

This is correct prime by prime. Let

\[
t=v_p(A),\quad u=v_p(a-b),\quad v=v_p(ab),\quad s=v_p(g).
\]

By (555.13), `uv=0` in the sense that at least one of `u,v` is zero. The desired valuation inequality is

\[
\min(t+u,s+v)
\le
\min(t,v)+\min(t+u,s),
\tag{555.15}
\]

which follows immediately in the cases `u>0`, `v>0`, and `u=v=0`. An exhaustive finite check over small tuples also found no failure.

---

## 6. `S1`: divisor allocation and endpoint terms

Define

\[
S_1=
\sum_{g\asymp G}\sum_{a,b\asymp X}(A,ab).
\]

For the physical coprime pairs one may use (555.14), then drop `(a,b)=1` when upper-bounding `S_1`.

For nonzero `A`,

\[
(A,ab)=\sum_{d\mid A\atop d\mid ab}\varphi(d).
\tag{555.16}
\]

If `d|ab`, split each prime-power exponent of `d` between

\[
d_1|a,
\qquad
d_2|b,
\qquad d_1d_2=d.
\]

There are at most `\tau(d)` such exponent allocations. For an **effective** allocation, `a,b\asymp X` implies

\[
d_1,d_2\ll X.
\]

Hence the number of multiples of `d_i` in a dyadic interval of length `\asymp X` is

\[
O(X/d_i+1)=O(X/d_i),
\]

because `d_i\ll X`. Therefore the endpoint `+1` is charged, not discarded, and

\[
\#\{a,b\asymp X:d|ab\}
\ll
\frac{X^2\tau(d)}d.
\tag{555.17}
\]

Consequently

\[
S_1
\ll
GX^2
\sum_{d|A}
\frac{\varphi(d)\tau(d)}d.
\]

Uniformly for `0<|A|\le P^{2+o(1)}`,

\[
\sum_{d|A}\frac{\varphi(d)\tau(d)}d
\le
\sum_{d|A}\tau(d)
=P^{o(1)},
\]

so

\[
\boxed{
S_1\ll GX^2P^{o(1)}
=\frac{P^2}{G}P^{o(1)}.
}
\tag{555.18}
\]

This part of the G553 ledger passes.

---

## 7. `S2`: both endpoint terms are accounted for

Let

\[
S_2=
\sum_{g\asymp G}\sum_{a,b\asymp X}
(A(a-b),g),
\]

again enlarging after applying the physical coprime-pair inequality.

Expand

\[
(A(a-b),g)
=
\sum_{d|g\atop d|A(a-b)}\varphi(d)
\tag{555.19}
\]

and put

\[
h=\frac d{(d,A)}.
\]

Prime-adic valuation shows

\[
d|A(a-b)
\iff
h|a-b.
\tag{555.20}
\]

On the off-diagonal `a\ne b`, any effective `h` satisfies

\[
h\le |a-b|\ll X.
\]

Thus for each effective `h`,

\[
\#\{a,b\asymp X:a\ne b,\ h|a-b\}
\ll X(X/h+1)
\ll X^2/h.
\tag{555.21}
\]

The `+1` is absorbed precisely because effective `h\ll X`.

The count of `g\asymp G` divisible by `d` is

\[
O(G/d+1).
\]

Keeping both terms gives

\[
S_2
\ll
GX^2
\sum_{d\le O(G)}
\frac{\varphi(d)(d,A)}{d^2}
+
X^2
\sum_{d\le O(G)}
\frac{\varphi(d)(d,A)}d.
\tag{555.22}
\]

For the first sum,

\[
\sum_{d\le O(G)}
\frac{\varphi(d)(d,A)}{d^2}
\le
\sum_{d\le O(G)}\frac{(d,A)}d
\ll \tau(A)\log P
=P^{o(1)}.
\tag{555.23}
\]

For the second,

\[
\sum_{d\le O(G)}\frac{\varphi(d)(d,A)}d
\le
\sum_{d\le O(G)}(d,A).
\]

Using `(d,A)=\sum_{e|(d,A)}\varphi(e)`, one gets

\[
\sum_{d\le O(G)}(d,A)
\ll
G\tau(A)
+
\sum_{e|A\atop e\le O(G)}\varphi(e)
\ll
GP^{o(1)},
\tag{555.24}
\]

because every divisor in the final sum is `O(G)` and there are `P^{o(1)}` divisors of nonzero `A`.

Since `X=P/G`, both terms in (555.22) are

\[
\ll \frac{P^2}{G}P^{o(1)}.
\]

Hence

\[
\boxed{
S_2\ll \frac{P^2}{G}P^{o(1)}.
}
\tag{555.25}
\]

The `a,b` endpoint and the `g`-multiple endpoint are both present in this derivation; neither creates an extra fixed power.

---

## 8. Completion of the G553 component bound

By (555.14) and Cauchy,

\[
\sum_{g\asymp G}\sum_{a,b\asymp X}D^{1/2}
\le
(S_1S_2)^{1/2}
\ll
\frac{P^2}{G}P^{o(1)}.
\tag{555.26}
\]

Multiplying by the literal Irving/partial-summation factor in (555.12),

\[
P^{1+o(1)}G^{-1/2},
\]

and restoring the actual product coefficients only at divisor-function cost gives

\[
\boxed{
\mathcal M_G^{\rm off}
\ll
P^{3+o(1)}G^{-3/2}.
}
\]

There is no missing physical-family factor here: the modulus sum in Irving is already the full enlarged `C` interval. The original physical family is a subset, and all `C`-dependent scalars/twists that could obstruct enlargement were removed in the hostile-certified Route214/G501 transformation before this step.

The diagonal `n_1=n_2` is not included in this estimate. It remains

\[
P^{2+o(1)},
\]

well below the G540 second-moment target.

There are only `O(\log P)` dyadic `G` layers, absorbed into `P^{o(1)}`.

---

## 9. Threshold audit

Set

\[
G=P^{1/6+\varepsilon}.
\]

Then

\[
3-\frac32\left(\frac16+\varepsilon\right)
=
3-\frac14-\frac32\varepsilon
=
\frac{11}{4}-\frac32\varepsilon.
\]

Thus every fixed `\varepsilon>0` gives the fixed second-moment reserve

\[
\delta=\frac32\varepsilon.
\]

At the exact boundary `G=P^{1/6+o(1)}` one has only `P^{11/4+o(1)}`, so the fixed-positive margin in G553's stated threshold is necessary and correctly retained.

---

## 10. The two scope clarifications

### 10.1 `A` must be nonzero

The statements

\[
\tau(A)=P^{o(1)},
\qquad
\sum_{d|A}\cdots=P^{o(1)}
\]

used in `S1,S2` require a nonzero integer `A`. If one substitutes `A=0`, then

\[
(0,ab)=ab,
\qquad
(0,g)=g,
\]

and the displayed G553 divisor ledgers do not hold.

This does **not** invalidate the physical component: G501 explicitly identifies the theorem-facing Type-II packet as having fixed nonzero numerator, while Route214/G501 keep zero/principal-frequency pieces in separate certified ledgers. The repair is to state `A\ne0` in the G553 component lemma itself.

### 10.2 `C\asymp P` is fixed-power notation

On the literal transformed packet there can be a frozen subpower cofactor, so the `C` interval length can be `P^{1+o(1)}` rather than literally a fixed constant times `P`. The exact Irving factor is therefore

\[
D\left(\frac{H}{q'}+1\right)+\sqrt{q'},
\]

with `H/q'\le P^{o(1)}`. This is still (555.12). No threshold changes.

---

## 11. Principal/zero/nonunit/prime-power and whole-vs-component discipline

G555 does not reopen the already hostile-certified Route214/G501 endpoint architecture beyond checking that G553 does not silently absorb it into the new lemma.

- The new gcd lemma is for the **off-zero Type-II second-moment off-diagonal** only.
- Zero/principal layers remain separate; in particular they are not licensed to use the nonzero-`A` divisor argument.
- `(C,n_1n_2)=1` is kept in the Irving reciprocal sum; no nonunit inverse is introduced.
- Prime-power isolation and the original Type-I/nonprimitive descent remain Route214/G501 inputs and are not promoted by (555.1).
- The cross-gcd `g=(n_1,n_2)` exists only after opening the positive second moment. Large `G` is therefore a **second-moment component**, not a physical first-moment subfamily with an independent sign.
- Signed Möbius/kappa cancellation has already been lost at this positive second-moment stage and is not claimed here.

Accordingly, (555.1) narrows the live balanced-I30 second-moment obstruction to small cross gcd, but the whole balanced I30 aggregate remains open.

---

## 12. Source and provenance audit

Primary source:

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, Lemma 2.1. Local text SHA-256:
  `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.

Project inputs checked:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G555.md`, SHA-256 `a99048d6ae94333b02daa98a4e48d2efce2591fb2e609d478d103beaa60a123c`;
- `synthesis/PARENT_ROUTE_214_candidate_I30_joint_fourier_extension.md`, SHA-256 `149164b55f18c343db7a287bc6040cc3d73e5c829d39a7628a43903b9d34194f`;
- `outputs/G501/RESULT.md`, SHA-256 `0273e0ffc5aba86f29a02469319c53519c796c349a4f13c2abc8295562797ddf`;
- `outputs/G540/RESULT.md`, SHA-256 `aa1a95b687769acc90007365f3aacc940e1fbf61ad9a5e3aa519690a96b4a1f8`;
- `outputs/G553/RESULT.md`, SHA-256 `5358dc89eadf473e9214db470ad450498fa169144f7173f5b772e71addc8b028`;
- `outputs/G553/TRACE.md`, SHA-256 `90d5acdf4aad4bfeb71cccdbea8b53d3bcf91a9f7720be16e10f3a0e317b25a4`.

I did not read G554's blind-duplicate RESULT/TRACE; its independence remains intact.

## Classification

- Reciprocity/lcm identity: **proved lemma / PASS**.
- Literal Irving Lemma 2.1 normalization including `+1`: **literature-dependent source audit / PASS**.
- `D` valuation inequality: **proved lemma / PASS**.
- `S1` divisor allocation and endpoints: **proved lemma / PASS** for inherited `A\ne0` packet.
- `S2` gcd average and both endpoint terms: **proved lemma / PASS** for inherited `A\ne0` packet.
- Uniform `P^{o(1)}` dependence for `0<|A|\le P^{2+o(1)}`: **PASS**.
- Enlargement from physical transformed moduli to full dyadic `C` family: **PASS**, inherited from hostile-certified Route214/G501 coefficient-independence step.
- `\mathcal M_G^{off}\ll P^{3+o(1)}G^{-3/2}`: **PASS WITH SCOPE CLARIFICATIONS**.
- deletion `G\ge P^{1/6+\varepsilon}` with `\delta=3\varepsilon/2`: **PASS**.
- whole balanced I30 wall: **OPEN**.
- binary Goldbach conjecture: **OPEN**.

No Lean/lake was used. No push was performed.
