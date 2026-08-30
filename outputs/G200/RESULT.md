# G200 RESULT — balanced-semiprime pre-Cauchy theorem audit

## Classification

**Verdict:** `negative_certificate / exact_theorem_interface_mismatch`.

For the whole balanced-semiprime arithmetic cell

\[
A=C=N^t,\qquad \frac{17}{33}<t<\frac9{17},
\]

with

\[
a=q_1q_2,\qquad c=p_1p_2,\qquad
q_1,q_2,p_1,p_2\asymp N^{t/2}\ \text{prime},
\]

I do **not** find a nonempty fixed exponent interval on which the cited/current pre-Cauchy theorems prove

\[
E_{\rm bal}=o(N/\log N).
\]

The failure is not merely that Bettin–Chandee reaches its familiar symmetric wall `t=17/33`. After keeping all four prime factors visible and restoring every prime family, the strongest current candidates fail in one of two exact ways:

1. the theorem's literal exponent constraints exclude the corridor; or
2. the theorem no longer accepts the required four-prime inverse-phase input before Cauchy/completion.

The most useful constructive conclusion is that the missing estimate is quantitatively modest: if

\[
P=N^{t/2},
\]

then a joint pre-Cauchy theorem saving `P^{-1/4}` in only one balanced prime family, while retaining the other three, would close the **entire strict corridor**. Current theorems fail to preserve the required arithmetic structure long before such a saving becomes numerically implausible.

---

## 1. Exact residual sum and the theorem target

On the Route098 balanced-semiprime cell, suppressing fixed smooth weights and `N^{o(1)}` factors, the off-zero term has the form

\[
E_{\rm bal}
\asymp
N^{1-2t}\,\mathcal T(P,H),
\tag{1.1}
\]

where

\[
P=N^{t/2},\qquad H=N^{2t-1},
\tag{1.2}
\]

and

\[
\mathcal T(P,H)=
\sum_{q_1,q_2,p_1,p_2\sim P\atop\text{all prime}}
\sum_{h\ll H}\nu_h\,
 e_{q_1q_2}\!\left(Nh\overline{p_1p_2}\right).
\tag{1.3}
\]

There are

\[
\asymp \frac{P^4H}{(\log N)^4}
=\frac{N^{4t-1}}{(\log N)^4}
\tag{1.4}
\]

raw terms. To make (1.1) `o(N/log N)` one needs, relative to raw counting, a power saving of at least

\[
N^{2t-1+o(1)}.
\tag{1.5}
\]

If a theorem gives a saving `P^{-\sigma}`, then it is enough that

\[
\frac{\sigma t}{2}>2t-1,
\]

i.e.

\[
\boxed{\sigma>4-\frac2t.}
\tag{1.6}
\]

The threshold ranges from `2/17` at `t=17/33` to `2/9` as `t` approaches `9/17`. Therefore

\[
\boxed{\sigma=\frac14}
\tag{1.7}
\]

would work uniformly on the entire strict corridor.

This identifies a concrete research target: a four-linear / two-prime-modulus estimate for (1.3) with a one-family saving slightly stronger than `P^{-2/9}` uniformly.

---

## 2. Maynard factorable-modulus routes fail before the corridor

### 2.1 Maynard III `MainProp`

Primary source:
`outputs/G127/sources/maynard_III/Uniform.tex`, lines 337–347,
SHA-256
`e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`.

The source requires

\[
QR=x^{1/2+\delta},\qquad
R\le x^{1/10-3\delta}(\log x)^{-C}.
\]

For a balanced modulus `q_1q_2~x^t`, take `R~q_i~x^{t/2}` and `delta=t-1/2`. Then

\[
\frac t2<\frac1{10}-3\left(t-\frac12\right)
\]

forces

\[
\boxed{t<\frac{16}{35}<\frac12.}
\tag{2.1}
\]

So this interface is empty in G200.

### 2.2 Maynard III `prpstn:Zhang`

Source lines 397–408 require

\[
Q_1^7Q_2^{12}<x^{4-10\epsilon}.
\]

For `Q_1=Q_2=x^{t/2}` this is

\[
x^{19t/2}<x^{4-10\epsilon},
\]

hence, even before the epsilon margin,

\[
\boxed{t<\frac8{19}.}
\tag{2.2}
\]

Again this misses even `t=1/2`. Maynard I's 3-prime and 4-prime propositions inherit the symmetric condition `Q_1^{12}Q_2^7<x^4`, producing the same `t<8/19` obstruction.

### 2.3 Maynard I `TripleRough`: all placements fail

Primary source:
`outputs/G127/sources/maynard_I/Fixed.tex`, lines 1144–1160,
SHA-256
`f41d78f804bb2295a5b3379fc32020ef99edb81446b45c4c72dc6126ad36cc68`.

The three factors have exponents

\[
t/2,\quad t/2,\quad 1-t,
\]

while `Q=x^t`. Up to swapping the equal primes, every placement fails:

- `(K,L,M)=(P,P,D)`: `KL=Q`, contradicting `Qx^epsilon<KL`.
- `(K,L,M)=(P,D,P)`: the source inequality
  \[
  KL<x^{153/224}/Q^{1/7}
  \]
  becomes
  \[
  \boxed{t>71/80},
  \]
  far outside the corridor.
- `(K,L,M)=(D,P,P)`: `QK=x`, contradicting `QK<x^{1-2epsilon}`.

Thus there is no hidden asymmetric placement.

### 2.4 Maynard II

The balanced semiprime modulus indicator is not a well-factorable weight in Maynard's source sense, because the support pins both prime factors near `Q^{1/2}` instead of allowing every prescribed factorization.

Even granting the favorable mapping in Proposition 5.2 with the unrestricted `d`-weight in `M`, one has

\[
M=x^{1-t},\quad Q=x^t,
\]

while the primary proposition requires

\[
Q\le (x/M)^{2/3-3\epsilon}.
\]

Ignoring epsilon already gives

\[
\boxed{t\le 2t/3},
\tag{2.3}
\]

impossible for positive `t`.

### 2.5 Maynard III `Triple`: theorem-shape failure

This proposition is superficially attractive because its raw scale condition is less hostile. But primary lines 420–433 show that it has

- one arbitrary coefficient sequence `alpha_m`, and
- three **smooth unweighted** variables.

It is not a theorem for two independent prime-indicator sequences `1_{p_1 prime}`, `1_{p_2 prime}` plus the `d`-weight. Decomposing those prime indicators first returns to the Type-II / prime-product propositions above. The first failure is therefore the literal input class, not a later exponent.

---

## 3. Generic trilinear/spectral routes do not gain from four prime factors

### 3.1 Bettin–Chandee

Primary source:
`outputs/G55/bettin_chandee_primary.tex`, theorem `thm:boundTri`,
SHA-256
`6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.

The theorem has three arbitrary coefficient sequences and begins its deeper estimate with Cauchy. If `q_1q_2` and `p_1p_2` are regrouped into the two long variables, the power exponents are exactly the Route094 exponents. Restricting to balanced semiprimes gives logarithmic sparsity only.

The binding symmetric term is

\[
N^{(3+33t)/20+o(1)},
\tag{3.1}
\]

whose excess over `N` is

\[
\boxed{\frac{33t-17}{20}>0}
\tag{3.2}
\]

for every fixed `t>17/33`. Prime-density logarithms cannot absorb a fixed positive power.

The isolated endpoint `t=17/33` is not a nonempty exponent interval and is outside the strict G200 corridor.

### 3.2 Wright fixed-factor improvement

Primary source:
`literature/wright_2604.25177/b-c_with_fixed_R_4.tex`, theorem `BCimprovement`,
SHA-256
`c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`.

Fixing one balanced prime factor can improve an individual slice. But the task requires the whole cell, so the fixed prime family must be restored. After that restoration the binding exponent is

\[
N^{(37t+1)/20+o(1)}.
\tag{3.3}
\]

Already at the left endpoint,

\[
\frac{37(17/33)+1}{20}=\frac{331}{330}>1.
\]

Therefore

\[
\boxed{(37t+1)/20>1\quad(t>17/33).}
\tag{3.4}
\]

No interval survives restoration.

### 3.3 DFI

The exact article was independently identified as Duke–Friedlander–Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. 128 (1997), DOI `10.1007/s002220050135`. The current publisher endpoint exposes only an access page and the legacy UCLA author copy is no longer reachable from this environment. I therefore do **not** use an inherited numerical DFI exponent as a premise of this result.

This does not create a logical gap in the negative certificate: Bettin–Chandee is the stronger directly checked three-sequence interface in the relevant geometry, while the more structurally promising Maynard, trace-function, and Pascadi routes fail independently for exact source-facing reasons.

---

## 4. CRT and trace functions expose the real missing theorem

CRT rewrites the phase schematically as

\[
e_{q_1q_2}(k\overline{p_1p_2})
=
 e_{q_1}(k\overline{p_1p_2q_2})
 e_{q_2}(k\overline{p_1p_2q_1}),
\tag{4.1}
\]

up to the standard CRT normalization.

Each factor separately is a bounded-conductor reciprocal additive trace function modulo one prime. Since `p_i~q_j~P`, a prime-sum theorem modulo a **single** `q_j` has ample length.

The obstruction is that the same moving prime variable carries a product

\[
K_{q_1}(p)K_{q_2}(p)
\tag{4.2}
\]

of two trace functions over two different moving prime fields.

The primary Fouvry–Kowalski–Michel source
`outputs/G206/sources/fkm_1211.6043.tar.ungz`
(SHA-256 `71a2fe608e44a5313d07d4b3b7066a82b68cc237913df74af7caad9b7ea6ab1e`)
proves prime and Type-II estimates for one trace weight modulo one prime. It does not accept (4.2) as an auxiliary arbitrary coefficient.

Treating (4.2) as one periodic function gives composite modulus `q_1q_2~P^2`, but the moving prime interval has length only `P`, the square-root scale of that composite modulus. The prime-field theorem does not extend to this ring-product object.

The FKM paper's own almost-prime-modulus application uses CRT multiplicativity of **complete hyper-Kloosterman sums** and two separate Sato–Tate statements. It is not a cancellation theorem for a prime sum weighted by (4.2).

This is the first invariant theorem interface missing from the current toolkit:

\[
\boxed{\text{joint cancellation for two moving prime-modulus reciprocal trace factors before Cauchy.}}
\tag{4.3}
\]

Reciprocity only exchanges the two balanced prime pairs and does not remove (4.3).

---

## 5. Prime-moduli large sieve does not supply (4.3)

Primary source:
`literature/iwaniec_2022_large_sieve_prime_moduli.pdf`,
SHA-256
`86c22dd08687effb6e458e45c33ef4220f3f02860575eb488d87be6db29a568b`.

Iwaniec's theorem is a mean-square estimate over prime denominators for linear phases

\[
\sum_n a_n e(an/q),
\]

with all reduced residues summed after squaring/duality.

Our component

\[
e_{q_1}(k\overline{p_1p_2q_2})
\]

has reciprocal prime-product dependence and remains multiplied by the second CRT component. Reaching the linear large-sieve interface requires a completion/Fourier transformation and a squared argument first. That loses the very pre-Cauchy four-prime structure under investigation.

---

## 6. Pascadi is close in modulus geometry but has the wrong operator

The current primary source `arXiv:2511.08445v2` genuinely gives strong bilinear Kloosterman-sum estimates for a factorable semiprime modulus. This is the closest current theorem found to the G200 geometry.

But Pascadi controls the complete Kloosterman matrix

\[
S(m,n;c)=\sum_x^*e_c(mx+n\bar x).
\]

Writing `F` for additive Fourier transform and `J` for inversion, this is the kernel of

\[
FJF.
\tag{6.1}
\]

The G200 two-prime inverse-phase matrix

\[
e_c(k\overline{p_1p_2})
\]

is, up to harmless scaling/permutation, the restricted kernel of

\[
JFJ.
\tag{6.2}
\]

To turn (6.2) into (6.1), one must Fourier-transform the prime-interval vectors. Their short prime support becomes dense Fourier data, outside the theorem-facing short-interval setup. Equivalently, one must first perform the completion that sends the problem into the post-Cauchy/completed regime already audited in G167/G168.

Pascadi's modulus-average corollary still fixes one common divisor; restoring that divisor's moving prime family is required for the G200 cell.

Thus the Pascadi failure is not “insufficient saving.” It is earlier and sharper:

\[
\boxed{FJF\ \text{is controlled; the required restricted }JFJ\text{ operator is not.}}
\tag{6.3}
\]

---

## 7. Final theorem-mismatch table

| Candidate | Exact first failure on balanced semiprimes |
|---|---|
| Maynard III `MainProp` | `t<16/35` required |
| Maynard III `Zhang` | `19t/2<4`, hence `t<8/19` |
| Maynard I 3/4-prime props | same balanced `t<8/19` modulus constraint |
| Maynard I `TripleRough` | all placements fail; only non-immediate one needs `t>71/80` |
| Maynard II Prop. 5.2 | favorable mapping requires `t<=2t/3` |
| Maynard III `Triple` | two prime indicators are not theorem-facing smooth variables |
| Bettin–Chandee | power excess `(33t-17)/20>0` |
| Wright fixed factor | after restoration `(37t+1)/20>1` |
| Reciprocity | swaps balanced roles; no new saving |
| FKM trace functions | one prime modulus only; no product of two moving prime-modulus traces |
| Iwaniec prime large sieve | linear additive mean-square interface; reciprocal phase requires completion first |
| Pascadi v2 | controls `FJF`; G200 requires restricted `JFJ` before completion |

Therefore there is **no certified nonempty fixed `t` interval** for the whole cell from the cited/current machinery.

---

## 8. Constructive next theorem

A sufficient new theorem would retain all four prime families in (1.3) and prove, for some fixed `sigma`,

\[
\mathcal T(P,H)
\ll
\frac{P^4H}{(\log N)^4}P^{-\sigma+o(1)}.
\tag{8.1}
\]

For a fixed `t`, it suffices that

\[
\sigma>4-2/t.
\]

Uniformly for the whole G200 corridor it is enough to have any

\[
\boxed{\sigma>2/9,}
\]

and in particular the clean target

\[
\boxed{\sigma=1/4}
\]

would remove the entire balanced-semiprime residual with fixed power margin.

So the residual should be viewed as a **specific missing joint-prime trace/Kloosterman-fraction theorem**, not as evidence that an enormous square-root improvement is required.

## Scope caveat

This result concerns only the off-zero balanced-semiprime arithmetic cell specified in G200. Route093's whole-shell zero-mode rule remains in force; no arithmetic-subsector zero mode was deleted, and no Goldbach closure is claimed.
