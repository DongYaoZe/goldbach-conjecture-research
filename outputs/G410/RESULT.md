# G410 RESULT — the Route166 depth-k all-low remainder is elementary and arbitrary-log negligible

Date: 2026-08-30
Durable child: `goldbach-g410-260830`

## Verdict

**PASS mathematically for the all-low absolute lemma.**

For the Route166 post-root full-`Q_R` component, the depth-`k` branch in which every recursively peeled reflected prime satisfies `s<=R` can be estimated **absolutely**, with no Bettin–Chandee input, after the ordered low-prime branches are grouped by their unordered squarefree product
\[
c=q_1\cdots q_k,
\qquad \omega(c)=k,
\qquad P^+(c)\le R.
\]
For every fixed `A>0`, one fixed depth `k=k(A)` gives
\[
\boxed{
\mathcal C_{\rm all-low,k}
=O_A\!\left(\frac{N}{(\log N)^A}\right).
}
\]

The feared floor `+1` term does **not** restore an `NR^k` loss. Its complete contribution is only `N^{o(1)}` for fixed `k`.

This does **not** settle the earlier high-exit branches, where after `j<k` low choices the next reflected prime is `>R`. Their deterministic low-prefix selector remains a separate Route166 theorem-interface question. Goldbach remains **OPEN**.

### Procedural qualification

The task requested a fully blind hostile duplicate. Before `PROVISIONAL.md` was frozen, a context-search command accidentally printed a few matching lines from Route167/168. I did not open Route167 or I30 until after the provisional file was written, and the proof below was independently reconstructed from Routes102/106/107/111/166, but the strict blackout was technically contaminated. Therefore G410 certifies the **mathematical lemma**, while not claiming perfect procedural blindness.

Frozen provisional SHA-256:

`422047ACB23BE79CDCB3CF908AC2E1E758D544DDC3AD4C2A0078DCA48088933E`.

---

## 1. Exact finite-depth recursion and grouped terminal weight

For squarefree `z>1`,
\[
\mu(z)
=-\sum_{q\mid z\atop q\text{ prime}}
\frac{\log q}{\log z}\mu(z/q).
\tag{1}
\]
Iterate to fixed depth `k`, splitting every next prime into low (`q<=R`) and high (`q>R`). On the depth-`k` all-low branch write
\[
y=c\ell.
\]
If `c=\prod_{i=1}^kq_i`, grouping all `k!` orders gives
\[
\boxed{
W_k(c,\ell)
=
\sum_{\pi\in S_k}
\prod_{j=1}^k
\frac{\log q_{\pi(j)}}
{\log\!\left(\ell\prod_{m=j}^kq_{\pi(m)}\right)}.
}
\tag{2}
\]

The full-`Q_R` side contributes
\[
Q_R(pt)
=-\sum_{d\mid t\atop d\le R}\mu(d)\log(pt/d),
\]
and with `t=db` the exact grouped all-low coefficient is
\[
\boxed{
(-1)^{k+1}\mu(d)\mu(\ell)\log(pb)W_k(c,\ell).
}
\tag{3}
\]
Thus the sign is fixed and there is no exterior factorial multiplicity.

In fact `W_k` is a probability: for a squarefree current residual `z`, the weights `log q/log z` over `q|z` sum to one. Therefore
\[
\boxed{0\le W_k(c,\ell)\le1.}
\tag{4}
\]
This is the cleanest no-overcount guardrail.

---

## 2. Local equation and the giant prime

The terminal local equation is
\[
\boxed{dpb+c\ell=N,}
\qquad d\le R,\quad p>\sqrt N.
\tag{5}
\]
For fixed `(c,d,ell)`, if
\[
n=(N-c\ell)/d
\]
is a positive integer then `n<N`. Hence `n` contains at most one prime divisor `p>sqrt N`; otherwise the product of two such primes would exceed `N>n`. Once that prime exists,
\[
b=n/p
\]
is forced.

Therefore the complete `(p,b)` family costs only the remaining logarithmic factor
\[
\log(pb)\le\log N
\]
after absolute values are taken.

---

## 3. Exact congruence count modulo `d/(c,d)`

Set
\[
g=(c,d).
\]
Equation (5) requires
\[
c\ell\equiv N\pmod d.
\tag{6}
\]
It has no solution unless `g|N`. If `g|N`, it reduces to exactly one residue class modulo
\[
\boxed{d/g=d/(c,d).}
\tag{7}
\]

Let `r_{c,d}` be the least positive representative and
\[
X=\frac{N-1}{c}.
\]
Before restoring squarefree/coprime restrictions, the exact positive-`ell` count is
\[
\max\left(0,
1+\left\lfloor\frac{X-r_{c,d}}{d/g}\right\rfloor
\right).
\tag{8}
\]
In particular,
\[
\boxed{
\#\ell
\le
\left\lfloor\frac{N(c,d)}{cd}\right\rfloor+1.
}
\tag{9}
\]
The floor `+1` is retained explicitly below.

---

## 4. The exact gcd-harmonic `d` sum has no `R^k` loss

Since `c` is squarefree and only squarefree `d` contribute to `mu(d)`, writing
\[
d=ge,\qquad g=(c,d)
\]
gives the exact identity
\[
\boxed{
\sum_{d\le R}\mu(d)^2\frac{(c,d)}d
=
\sum_{g\mid c\atop g\le R}
\sum_{e\le R/g\atop(e,c)=1}
\frac{\mu(e)^2}{e}.
}
\tag{10}
\]
Therefore, because `omega(c)=k`,
\[
\boxed{
\sum_{d\le R}\mu(d)^2\frac{(c,d)}d
\le2^k(1+\log R).
}
\tag{11}
\]
So the main congruence term has only an `O_k(log R)` low-divisor restoration.

---

## 5. All recursive logarithmic weights are sufficient

Put
\[
R=\exp((\log\log(3N))^3),
\qquad L=\log N.
\]

First split off `y<=N^(1/4)`. For each fixed `y`, the total grouped all-low mass is at most one by (4), and for each `(d,y)` there is at most one giant prime. Thus
\[
\boxed{
\mathcal C_{\rm small\ y}
\ll RN^{1/4}L
=N^{1/4+o(1)}.
}
\tag{12}
\]
This avoids any hidden assumption that every recursive denominator is macroscopic.

Now suppose `y>N^(1/4)`. For fixed `k`,
\[
c\le R^k=N^{o(1)},
\]
so for large `N` every denominator in (2) is at least `L/8`. Hence
\[
\boxed{
W_k(c,\ell)
\le
k!\left(\frac8L\right)^k
\prod_{q\mid c}\log q.
}
\tag{13}
\]

The elementary-symmetric bounds are
\[
\sum_{\omega(c)=k\atop P^+(c)\le R}
\frac{\prod_{q\mid c}\log q}{c}
\ll
\frac{(C\log R)^k}{k!},
\tag{14}
\]
\[
\sum_{\omega(c)=k\atop P^+(c)\le R}
\prod_{q\mid c}\log q
\ll
\frac{(CR)^k}{k!}.
\tag{15}
\]
Here only the standard Chebyshev estimates
\[
\sum_{q\le R}\log q\ll R,
\qquad
\sum_{q\le R}\frac{\log q}{q}\ll\log R
\]
are used.

---

## 6. The floor `+1` term is harmless

Combining the giant-prime uniqueness, (9), (11), and (13)--(15), the large-`y` branch satisfies
\[
\boxed{
|\mathcal C_{\rm all-low,k}^{\rm large}|
\ll_k
NL(1+\log R)
\left(\frac{C\log R}{L}\right)^k
+
LR\left(\frac{CR}{L}\right)^k.
}
\tag{16}
\]

The first term comes from the main term
\[
N(c,d)/(cd)
\]
in (9). The second comes **only** from the floor `+1`.

That second term is
\[
\boxed{
C^kR^{k+1}L^{1-k}=N^{o(1)}
}
\tag{17}
\]
for fixed `k`. Thus the plain elementary-symmetric `R^k` factor really exists, but it is not multiplied by `N`; there is no hidden `NR^k` restoration.

This was one of the main hostile targets in G410, and it passes.

---

## 7. Fixed depth gives arbitrary logarithmic saving

Because
\[
\log R=(\log\log(3N))^3=L^{o(1)},
\]
(12) and (16) imply
\[
|\mathcal C_{\rm all-low,k}|
\ll_k
N L^{1-k+o(1)}+N^{o(1)}.
\tag{18}
\]
Therefore for every fixed `A`, one fixed depth works. At the raw local level one may take, for example,
\[
\boxed{k=\lceil A\rceil+3.}
\tag{19}
\]
If the inherited smooth/dyadic bookkeeping contributes a fixed factor `L^{C_0}`, take instead
\[
\boxed{k>A+C_0+2.}
\tag{20}
\]
Then
\[
\boxed{
\mathcal C_{\rm all-low,k}
=O_A(NL^{-A}).
}
\tag{21}
\]
No Bettin--Chandee theorem is required anywhere in this terminal estimate.

---

## 8. Post-freeze comparison with I30 / Route167

After the provisional freeze, the external I30 all-low lemma and current Route167 were read. They reach the same mathematical conclusion and the same harmonic/plain elementary-symmetric mechanism.

G410's independent hostile derivation adds three useful safeguards:

1. exact formula (10) for the `d`-sum;
2. exact residue-count formula (8) and explicit separation of the floor `+1` term;
3. the small-`y` collar (12), which eliminates reliance on an unstated global lower bound for every recursive logarithm.

No counterexample to the I30 all-low lemma was found.

External comparison hashes:

- Route167: `820d3dd93e18838c68c57ca942469d0cfe58a5c74e3417c9bf82bf400595dbac`;
- I30 `ALL_LOW_ABSOLUTE_LEMMA.md`: `f8491f0761e81ea9fae9560ecd777d998a3aa1d71a79c31b253fcbc20a441a6b`.

---

## 9. Finite guardrails

`outputs/G410/checker.py` independently verified:

- 3,087 exact grouped finite-depth recursion cases;
- 3,360 grouped probability/no-factorial cases;
- 22,800 exact congruence-count cases;
- 2,196 exact gcd-harmonic decomposition/bound cases;
- 40 elementary-symmetric inequalities.

All checks passed.

These are finite diagnostics only; the asymptotic proof is the argument above.

---

## Classification

- finite-depth grouped recursion: **proved_lemma**;
- grouped sign and coefficient: **proved_lemma**;
- no-factorial-loss grouping: **proved_lemma**;
- at-most-one giant prime: **proved_lemma**;
- exact congruence modulus and floor/+1 count: **proved_lemma**;
- `sum_{d<=R}|mu(d)|(c,d)/d = O_k(log R)`: **proved_lemma**;
- harmonic/plain prefix sums: **standard elementary input**;
- arbitrary-log all-low terminal bound: **proved_lemma**;
- all-low lemma requires Bettin--Chandee: **FALSE**;
- hidden `NR^k` restoration from the floor term: **FALSE**;
- high-exit prefix stability: **OPEN / separate theorem-interface gate**;
- whole Route106 reflected sector: **OPEN**;
- Goldbach conjecture: **OPEN**.
