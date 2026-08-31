# G624 RESULT — blind hostile duplicate of G616 I30 trimmed shifted-level double-Kloosterman reductions

Date: 2026-08-31  
Durable child: `goldbach-g624-260831`  
Logical session: `s_c11a645522fe8adac665c145`

## Executive verdict

**HOSTILE DUPLICATE PASS WITH ONE NORMALIZATION CORRECTION TO THE BLIND DRAFT.** Independently, before reading G616/Route283/Route286, G624 proves the same four elementary component deletions requested in the task:

1. arbitrary `k`-sets of size `<=P^(3/4-eta)` are subcritical;
2. arbitrary `d`-sets of size `<=P^(3/4-eta)` are subcritical;
3. the numerator-gcd product layer `(A,a)(A,b)>=P^(1/4+eta)` is subcritical;
4. the frequency-gcd layer `(A,k)>=P^(1/4+eta)` is subcritical.

All four bounds are obtained in the hostile-certified Route252 normalized second-moment scale using the source-legal Weil--Ramanujan pointwise bound plus elementary divisor averaging. No Kuznetsov theorem is used positively for these deletions, no erased Möbius/kappa sign is reused, and the balanced factorization/one-count structure is retained.

The strict-blind provisional was frozen before comparison at SHA-256

`80135E0B3AF4EAE25CECBEF7FB21055FD96D9075CBFD196F98409AE7C1145B29`.

Post-freeze comparison with G616/Route283 confirmed the same component lemmas, but it exposed one precision issue in the provisional wording: the **exact physical Poisson/completion factor is `P/(ab)`**, not literally `(ab)^(-1/2)`. Since `a,b\asymp P`, these differ only by the bounded dyadic factor `P/sqrt(ab)`, so every exponent and deletion remains valid. The final result below uses the exact physical normalization.

The surviving dense shifted-level core remains OPEN. No current Kuznetsov/spectral theorem is claimed to close it. **I30 remains OPEN. Goldbach remains OPEN.**

---

## 1. Blind protocol and source ledger

### Strict blind phase

Before `PROVISIONAL.md` was frozen, G624 did **not** read:

- `outputs/G616`;
- Route283;
- Route286;
- syntheses derived from them.

The only project inputs in the blind derivation were:

- `synthesis/PARENT_ROUTE_252_hostile_certified_I30_close_product_double_Kloosterman.md`;
- `synthesis/PARENT_ROUTE_269_parent_checked_I30_common_reciprocal_shifted_levels.md`.

### Positive primary-source theorem

G624 read directly:

Alexandru Pascadi, *Large sieve inequalities for exceptional Maass forms and the greatest prime factor of n^2+1*, cached at
`outputs/G304/sources/arxiv_2404.04239/main.tex`.

The file defines
\[
S(m,n;c)=\sum_{x\in(\mathbb Z/c\mathbb Z)^\times}
e\!\left(\frac{mx+n\bar x}{c}\right)
\]
and states the Weil--Ramanujan bound (Lemma `lem:weil`, lines 756--761):
\[
\boxed{|S(m,n;c)|\ll \tau(c)(m,n,c)^{1/2}c^{1/2}.}
\]
Source SHA-256:

`1681AAEB99D26284AC139A2A9C04B3C203BA842BC3D06E099D1A3EEDDADA1CA5`.

No withdrawn/corrected theorem is used positively.

---

## 2. Exact primitive far kernel, balanced factorizations retained

Route252 has balanced transformed products
\[
a=l_1m_1,\qquad b=l_2m_2,
\]
with `a,b\asymp P`, primitive `(a,b)=1`, and far difference
\[
d=a-b.
\]
The dual frequency length after completion is `ab/P\asymp P`.

Let `\mathcal B(a)` denote the inherited balanced factorization box for `(l_1,m_1)` and similarly for `b`. Keep the physical coefficient literally as
\[
\sigma_1(l_1,m_1)\sigma_2(l_2,m_2),
\]
where the `sigma_i` carry the inherited Möbius/kappa signs and any divisor-subpower local weights. G624 never claims cancellation from these signs after the Route252 positive second-moment step. For absolute component bounds they are paid by the inherited divisor-subpower factorization multiplicity.

The one-count form is therefore retained as
\[
\sum_{d,k}\sum_b
\sum_{(l_1,m_1)\in\mathcal B(b+d)}
\sum_{(l_2,m_2)\in\mathcal B(b)}
\sigma_1(l_1,m_1)\sigma_2(l_2,m_2)
W_{l_1,m_1,l_2,m_2}(k)
\,\mathcal P_A(b,d;k),
\]
with each original tuple counted exactly once.

### Common reciprocal identity

From
\[
S(m,n\bar c;q)=S(m\bar c,n;q)
\]
(by the bijection `x -> \bar c x`), and
\[
d\equiv-b\pmod a,\qquad d\equiv a\pmod b,
\]
one gets
\[
S(-A,k\bar b;a)S(A,k\bar a;b)
=
S(A\bar d,k;a)S(A\bar d,k;b).
\]
Because `(a,b)=1`, CRT gives
\[
\boxed{S(A\bar d,k;a)S(A\bar d,k;b)=S(Ad,k;ab).}
\]
This independently recovers the Route269 common-reciprocal shifted-level kernel.

### Exact physical normalization

Completion/Poisson on a physical interval of length `P` modulo `L=ab` supplies the exact factor
\[
\boxed{\frac{P}{ab}}.
\]
Thus the physical far kernel is
\[
\boxed{
\mathcal P_A(b,d;k)
=
\frac{P}{ab}S(A\bar d,k;a)S(A\bar d,k;b)
=
\frac{P}{ab}S(Ad,k;ab),
\qquad a=b+d.
}
\]
For comparison, the Weil-normalized complete sum is
\[
\mathrm{Kl}_{ab}(Ad,k)=(ab)^{-1/2}S(Ad,k;ab),
\]
so
\[
\mathcal P_A(b,d;k)
=
\frac{P}{\sqrt{ab}}\,\mathrm{Kl}_{ab}(Ad,k).
\]
Since `a,b\asymp P`, the factor `P/sqrt(ab)` is bounded above and below by fixed dyadic constants. Hence the natural physical family scale is `P^{3+o(1)}` exactly as Route252 records.

This corrects the blind provisional's wording, which called `(ab)^(-1/2)S` the physical normalized kernel. The provisional exponents were unaffected, but the final exact normalization is the displayed `P/(ab)` factor.

---

## 3. Weil gcd envelope and two elementary divisor averages

Put
\[
g=(A,k).
\]
Since `(d,ab)=1`,
\[
(Ad,k,ab)=(A,k,ab).
\]
Since `(a,b)=1`,
\[
(A,k,ab)=(g,a)(g,b).
\]
The Weil--Ramanujan bound therefore yields
\[
|S(A\bar d,k;a)S(A\bar d,k;b)|
\ll P^{1+o(1)}\sqrt{(g,a)(g,b)}.
\]
After the exact physical factor `P/(ab)=P^{-1+o(1)}`,
\[
\boxed{|\mathcal P_A(b,d;k)|
\ll P^{o(1)}\sqrt{(g,a)(g,b)}.}
\]

For any interval `I` of length `O(P)` inside `|n|\ll P`, uniformly for polynomial-size `g`,
\[
\sum_{n\in I}(g,n)^{1/2}\ll P^{1+o(1)},
\tag{3.1}
\]
from
\[
(g,n)^{1/2}\le\sum_{r\mid(g,n)}r^{1/2},
\]
and
\[
\sum_{n\in I}(g,n)\ll P^{1+o(1)},
\tag{3.2}
\]
from
\[
(g,n)=\sum_{r\mid(g,n)}\varphi(r).
\]
The only inherited normalization condition needed to absorb the divisor counts is `|A|<=P^{O(1)}` (equivalently enough here, `tau(A)=P^{o(1)}`), which the transformed material numerator must satisfy. The final bounds below keep this dependence explicit conceptually; no coprimality of `A` with `a,b,k` is assumed.

---

## 4. Proved lemma A: arbitrary sparse `k` sets

Let `\mathcal K` be any set of legal dual frequencies with
\[
|\mathcal K|\le P^{3/4-\eta}.
\]
For fixed `k`, enlarge the primitive/far pair family when taking absolute values. By (3.1),
\[
\begin{aligned}
\sum_{a,b\asymp P}|\mathcal P_A(b,a-b;k)|
&\ll P^{o(1)}
\left(\sum_{a\asymp P}(g,a)^{1/2}\right)
\left(\sum_{b\asymp P}(g,b)^{1/2}\right)\\
&\ll P^{2+o(1)}.
\end{aligned}
\]
Balanced factorization multiplicities cost only `P^{o(1)}` and no sign is reused. Therefore
\[
\boxed{
\mathcal M_{k\in\mathcal K}
\ll P^{2+o(1)}|\mathcal K|
\ll P^{11/4-\eta+o(1)}.
}
\]
For every fixed `0<\delta<\eta`, this is `O(P^{11/4-\delta})`.

**Classification: PROVED COMPONENT REDUCTION.** The set may be adversarial; no regularity or interval structure is required.

---

## 5. Proved lemma B: arbitrary sparse `d` sets

Let `\mathcal D` be any set of differences with
\[
|\mathcal D|\le P^{3/4-\eta}.
\]
For fixed `(d,k)`, Cauchy is used only on the positive gcd weights:
\[
\begin{aligned}
\sum_b\sqrt{(g,b)(g,b+d)}
&\le
\left(\sum_b(g,b)\right)^{1/2}
\left(\sum_b(g,b+d)\right)^{1/2}\\
&\ll P^{1+o(1)}
\end{aligned}
\]
by (3.2). The legal `k`-range has length `O(P)`, so one fixed `d` slice costs `P^{2+o(1)}` in the physical normalized scale. Hence
\[
\boxed{
\mathcal M_{d\in\mathcal D}
\ll P^{2+o(1)}|\mathcal D|
\ll P^{11/4-\eta+o(1)}.
}
\]
Again any fixed `\delta<\eta` is available.

**Classification: PROVED COMPONENT REDUCTION.** This strengthens the usefulness of Route252's small-magnitude deletion: a future theorem may discard any exceptional shift set of that cardinality, not only an interval around zero.

---

## 6. Proved lemma C: large numerator-gcd product layers

Put
\[
h_a=(A,a),\qquad h_b=(A,b),\qquad H_A=h_ah_b.
\]
Primitive `(a,b)=1` implies `(h_a,h_b)=1`.

On an exact `(h_a,h_b)` layer,
\[
(A,k,a)^{1/2}(A,k,b)^{1/2}
\le
(k,h_a)^{1/2}(k,h_b)^{1/2}
=(k,H_A)^{1/2}.
\]
For the `O(P)` nonzero material frequencies,
\[
\sum_k(k,H_A)^{1/2}\ll P^{1+o(1)},
\]
while `k=0` contributes at most `H_A^{1/2}<=P^{1+o(1)}` and is harmless.

The numbers of `a,b\asymp P` in the exact gcd class are at most
\[
(P/h_a+1)(P/h_b+1).
\]
Including raw Weil scale `P`, the exact completion factor `P/(ab)=P^{-1+o(1)}`, and the `k`-average above yields
\[
\boxed{
\mathcal M(H_A)\ll P^{3+o(1)}H_A^{-1}+P^{2+o(1)}.
}
\]
On the fixed-power layer `H_A>=P^{1/4+\eta}`, summing over the divisor-subpower many possible `(h_a,h_b)` gives
\[
\boxed{
\mathcal M_{H_A\ge P^{1/4+\eta}}
\ll P^{11/4-\eta+o(1)}+P^{2+o(1)}.
}
\]
Thus for every `0<\delta<\eta` the layer is subcritical.

The key hostile point is that one must **average the Weil gcd factor over `k`**. Taking its worst pointwise value would lose half the rarity and would not prove the quarter-power deletion.

**Classification: PROVED COMPONENT REDUCTION.**

---

## 7. Proved lemma D: large `(A,k)` frequencies

Let
\[
T=P^{1/4+\eta}.
\]
For nonzero `|k|\ll P`, if `(A,k)>=T`, then some divisor `t|A`, `t>=T`, divides `k`. Therefore
\[
\#\{k:(A,k)\ge T\}
\le
\sum_{\substack{t\mid A\\ t\ge T}}(P/t+1)
\ll P^{3/4-\eta+o(1)}.
\]
The zero frequency adds one point only. Applying Lemma A gives
\[
\boxed{
\mathcal M_{(A,k)\ge P^{1/4+\eta}}
\ll P^{11/4-\eta+o(1)}.
}
\]

**Classification: PROVED COMPONENT REDUCTION.**

---

## 8. Energy audit

### 8.1 Exact complete-`k` diagonal

For `q=ab` and `m=Ad`, define `Kl_q(m,k)=q^{-1/2}S(m,k;q)`. Direct orthogonality gives
\[
\boxed{
\sum_{k\bmod q}|S(m,k;q)|^2=q\varphi(q),
\qquad
\sum_{k\bmod q}|Kl_q(m,k)|^2=\varphi(q).
}
\]
For an arbitrary selected set `\mathcal K` of size `H`, expanding the square shows that the literal `x=y` diagonal contributes exactly
\[
H\varphi(q)/q\le H.
\]
So there is no hidden `q` or `P` loss in the normalized diagonal. The off-diagonal need not be small for an arbitrary sparse set; this is why Lemmas A--D were proved by pointwise Weil plus divisor averaging rather than by pretending Parseval gives a new family saving.

### 8.2 The actual two-level energy `b_1=b_2` diagonal

For theorem design, strip the physical `P/(ab)` factor and write the raw shifted-level packet
\[
\mathcal C_{d,k}
=
\sum_b \Gamma_{b+d,b}W_{b+d,b}(k)
S(A\bar d,k;b+d)S(A\bar d,k;b).
\]
Then
\[
\sum_{d,k}|\mathcal C_{d,k}|^2
\]
has a literal `b_1=b_2` diagonal. Using squared Weil,
\[
|S_1S_2|^2
\ll
P^{2+o(1)}(g,a)(g,b).
\]
For fixed `k`, (3.2) twice gives
\[
\sum_{a,b\asymp P}(g,a)(g,b)\ll P^{2+o(1)}.
\]
Thus the raw same-`b` diagonal is
\[
\boxed{P^{5+o(1)}}
\]
(`P` choices each for the product pair parameter, difference/family coordinate, and material frequency, together with raw square-root Kloosterman scale squared). Equivalently, after the physical `P/(ab)` factor is inserted in both copies, the corresponding physical diagonal is smaller by `P^{-2+o(1)}`.

A sufficient raw energy target of
\[
P^{11/2-2\delta+o(1)}
\]
is therefore **not blocked by the diagonal** whenever `\delta<1/4`. The hard issue is a genuine off-diagonal two-level correlation.

**Classification: PROVED SCALE AUDIT / NO DIAGONAL WALL.**

---

## 9. Post-freeze comparison with G616 / Route283 / Route286

Only after `PROVISIONAL.md` was hashed and made read-only did G624 read the formerly forbidden comparison material.

### Agreement

The blind G624 derivation independently matches G616/Route283 on all requested positive reductions:

- arbitrary sparse `k` sets: `P^(2+o(1)) |K|`;
- arbitrary sparse `d` sets: `P^(2+o(1)) |D|`;
- exact numerator-gcd layer saving `P^(3+o(1))/H_A` at the leading scale;
- large `(A,k)` layer deleted by sparse-frequency counting;
- balanced factorizations should be retained in the future hard theorem;
- the complete-`k` Parseval diagonal gives no free quarter-power;
- the same-`b` energy diagonal is `P^(5+o(1))`, below the desired energy target;
- the dense shifted-level core remains open.

This is a successful hostile duplicate of the new elementary trimming content.

### Hostile correction

The blind `PROVISIONAL.md` used the convenient Weil-normalized object
\[
(ab)^{-1/2}S(Ad,k;ab)
\]
and called it the normalized primitive kernel. That is not the exact physical completion normalization. The exact Route252 Poisson factor is
\[
P/(ab).
\]
The two differ by `P/sqrt(ab)\asymp1`, so the blind exponent ledger is unchanged, but the final statement must distinguish the **physical kernel** from the **Weil-normalized complete sum**. This correction is incorporated throughout this RESULT.

No other blind positive lemma was invalidated by comparison.

---

## 10. Refined hard packet after G624

For any fixed margin `eta>0`, the future I30 theorem may, after deleting the proved component sectors, restrict to a dense packet of the shape
\[
\boxed{
\begin{gathered}
a=l_1m_1,\quad b=l_2m_2,\quad a,b\asymp P,\quad (a,b)=1,\\
d=a-b,\qquad |d|>P^{3/4-\eta},\\
|k|>P^{3/4-\eta},\\
(A,a)(A,b)<P^{1/4+\eta},\\
(A,k)<P^{1/4+\eta},\\
\frac{P}{ab}S(A\bar d,k;b+d)S(A\bar d,k;b),
\end{gathered}}
\]
with the original two balanced factorizations and physical one-count coefficients retained.

Moreover, a future theorem may discard arbitrary exceptional `d`-sets or `k`-sets of cardinality `<=P^(3/4-eta)` before attacking the core.

What remains is a genuinely dense linked-level correlation on the additive pair `b,b+d`. G624 does **not** provide the missing `P^(1/4+delta)` family gain.

---

## 11. Claim classification ledger

| Claim | G624 classification |
|---|---|
| Route252 primitive far transform / natural `P^3` scale | hostile-certified project input |
| Route269 common-reciprocal identity | parent-checked input; independently algebraically derived and finite-checked |
| exact physical factor `P/(ab)` | proved normalization from completion/Poisson scale |
| arbitrary sparse `k` set bound | **proved_lemma / component reduction** |
| arbitrary sparse `d` set bound | **proved_lemma / component reduction** |
| numerator-gcd product layer deletion | **proved_lemma / component reduction** |
| large `(A,k)` layer deletion | **proved_lemma / component reduction** |
| complete-`k` energy diagonal | **proved exact identity** |
| raw same-`b` energy diagonal `P^(5+o(1))` | **proved scale audit** |
| current Kuznetsov theorem closes dense core | **NOT CLAIMED / OPEN** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

---

## 12. Finite diagnostics (diagnostic only)

G624 performed the following exact-structure diagnostics:

1. 15,183 coprime small tuples for the common-reciprocal/CRT Kloosterman identity; maximum floating discrepancy `<2.2e-13`.
2. 301 `(q,m)` cases for
   \[
   \sum_{k\bmod q}|S(m,k;q)|^2=q\varphi(q),
   \]
   maximum floating discrepancy `<7e-13`.
3. 15,660 small `(P,g)` divisor-average checks for the inequalities underlying (3.1), (3.2), and the `sum_k sqrt((k,H))` majorant; zero failures.

These checks are not proofs of the infinite claims; the displayed algebra/divisor arguments are the proofs.

---

## Final bottom line

G624 independently certifies the elementary trimmed reduction underlying the G616/Route283 I30 target, with one exact-normalization correction to its own frozen blind draft:

\[
\boxed{
\begin{aligned}
|\mathcal K|\le P^{3/4-\eta}&\Longrightarrow P^{11/4-\eta+o(1)},\\
|\mathcal D|\le P^{3/4-\eta}&\Longrightarrow P^{11/4-\eta+o(1)},\\
(A,a)(A,b)\ge P^{1/4+\eta}&\Longrightarrow P^{11/4-\eta+o(1)},\\
(A,k)\ge P^{1/4+\eta}&\Longrightarrow P^{11/4-\eta+o(1)}.
\end{aligned}}
\]

The exact physical kernel is
\[
\boxed{\frac{P}{ab}S(A\bar d,k;b)S(A\bar d,k;b+d)}.
\]
The raw same-`b` energy diagonal is only `P^(5+o(1))`, so the desired energy gain is not diagonally obstructed. The dense shifted-level off-diagonal remains a genuinely new analytic problem.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
