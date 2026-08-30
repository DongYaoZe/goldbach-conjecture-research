# G413 RESULT — size-biased first-high symmetrization removes the Route167 prefix CRT

Date: 2026-08-30
Durable child: `goldbach-g413-260830`

## Verdict

**New exact selector + new weighted-Möbius BV lemma; candidate Route167 breakthrough pending independent hostile duplication. Goldbach remains OPEN.**

The G395 random-permutation idea does simplify the Route167 plain-Möbius low-prime recursion, but the correct transplant is **not** to reuse the H5 uniform-permutation theorem attachment. Route167's ordered branch weights

\[
\frac{\log q_1}{\log y}
\frac{\log q_2}{\log(y/q_1)}\cdots
\frac{\log s}{\log(y/q_1\cdots q_j)}
\]

are exactly a permutation law **size-biased by `log p`**. Summing this actual ordered tree all the way to its first prime `s>R` removes the low prefix completely.

Let

\[
R=\exp((\log\log(3N))^3),
\qquad
H_R(n):=\prod_{p\mid n,\ p>R}p.
\]

For squarefree `y` having at least one prime factor above `R`, G413 proves the exact identity

\[
\boxed{
\mu(y)
=-\sum_{\substack{s\mid y\\s>R\text{ prime}}}
\mu(y/s)
\frac{\log s}{\log(sH_R(y/s))}.
}
\tag{G413.1}
\]

Equivalently,

\[
\boxed{
\mu(y)
=-\int_0^\infty
\sum_{\substack{sL=y\\s>R\text{ prime}}}
(\log s)s^{-u}
\mu(L)H_R(L)^{-u}\,du.
}
\tag{G413.2}
\]

Thus the Route167 high-exit equation is again literally

\[
\boxed{dpb+sL=N}
\]

with **no** deterministic prefix `c`, no condition `c|L`, and no three-modulus prefix CRT. At every fixed `u`, the prime and residual coefficients are separate one-variable sequences.

The continuous parameter has constant mass on every dyadic `s~S` block:

\[
\int_0^\infty \log(2S)S^{-u}\,du
=\frac{\log(2S)}{\log S}=1+O(1/\log S),
\]

and

\[
|\mu(L)H_R(L)^{-u}|\le1.
\]

So no polynomial prefix family is restored.

---

## 1. Why this is the exact symmetrization of Route167

The recursion identity

\[
\mu(n)=-\sum_{p\mid n}\frac{\log p}{\log n}\mu(n/p)
\]

chooses the next prime with probability proportional to `log p`. Therefore the ordered `A_j(c;y)` tree is a Plackett–Luce / exponential-race ordering with rate `log p`.

The relative order of the primes `>R` is independent of how the low primes are interleaved. Hence a high prime `s|y` is the first high prime with probability

\[
\frac{\log s}{\sum_{r\mid y,\ r>R}\log r}.
\]

Multiplying by the sign relation `mu(y)=-mu(y/s)` gives (G413.1). This sums **all prefix depths and all low-prefix products exactly before any analytic theorem is called**.

This is the structural point missed by a literal finite-depth reading of Route167.

---

## 2. Fixed finite depth is not enough

A G395-style random expectation does not make the late-high remainder uniformly small at a fixed number of steps.

With `ell` low primes and exactly one high prime, a uniform random permutation has no high prime among its first `k` positions with exact probability

\[
\boxed{
\frac{(\ell)_k}{(\ell+1)_k}
=\frac{\ell+1-k}{\ell+1}.
}
\tag{G413.3}
\]

For every fixed `k`, this tends to `1` as `ell->infinity`.

So the gain is **not** “finite depth becomes small in expectation.” The gain is that the whole finite-per-`y` tree can be summed in closed form to its first high prime.

---

## 3. The genuine all-low branch is arbitrary-log small

After the full first-high collapse, the only no-exit branch is the true all-low set

\[
P^+(y)\le R.
\]

On the fixed macroscopic Route167 support `y~X=N^{xi+o(1)}`, choose

\[
\eta=1/\log R.
\]

Rankin gives

\[
\#\{y\le2X:\mu^2(y)=1,\ P^+(y)\le R\}
\ll
X\exp\!\left(-c_\xi\frac{\log N}{\log R}\right)
(\log R)^C.
\tag{G413.4}
\]

Because `log R=(loglog N)^3`, this beats every fixed power of `log N`.

As in Route167, for fixed `(d,y)` with `d<=R`, the integer `(N-y)/d<N` has at most one prime divisor `p>sqrt N`; then `b` is determined. Restoring the complete `d<=R` family and inherited logarithmic weights therefore still gives

\[
\boxed{
\mathcal C_{\rm true\ all-low}
=O_A(N(\log N)^{-A})
}
\tag{G413.5}
\]

for every fixed `A`.

Thus the global first-high selector removes the need for a depth `k=k(A)` all-low remainder on this macroscopic sector.

---

## 4. New theorem-facing weighted Möbius BV

The residual coefficient in (G413.2) is

\[
b_u(n):=\mu(n)H_R(n)^{-u}.
\]

It is not legitimate simply to quote the ordinary Möbius BV theorem for this new sequence. G413 instead reduces it exactly to plain Möbius.

Put

\[
a_u(n)=\mu(n)n^{-u}.
\]

Then

\[
\sum_{n\ge1}\frac{b_u(n)}{n^s}
=
\zeta(s+u)^{-1}
\prod_{p\le R}
\frac{1-p^{-s}}{1-p^{-s-u}}.
\tag{G413.6}
\]

Hence

\[
\boxed{b_u=a_u*c_{R,u}}
\tag{G413.7}
\]

where `c_{R,u}` is supported on `R`-smooth integers and

\[
\boxed{
c_{R,u}(p^k)
=p^{-ku}-p^{-(k-1)u}
}
\tag{G413.8}
\]

for `p<=R`, `k>=1`, while it vanishes on prime powers with `p>R`.

Uniformly for `u>=0`,

\[
\sum_r\frac{|c_{R,u}(r)|\tau(r)}r
\ll(\log R)^C.
\tag{G413.9}
\]

For `r<=X^{1/2}`, the remaining Möbius variable has length at least `X^{1/2}`. The effective Route166 principal modulus is at most `R=N^{o(1)}`, so Murty–Vatwani Proposition 3 / Siebert–Wolke maximal all-residue Möbius BV applies after reducing

\[
rm\equiv a\pmod q
\]

to modulus `q/(q,r)`. The map has multiplicity at most `tau(r)`. Dyadic Abel summation handles the monotone factor `m^{-u}` uniformly in `u`.

For `r>X^{1/2}`, Rankin with `1/log R` gives

\[
\sum_{r>X^{1/2}}
\frac{|c_{R,u}(r)|\tau(r)}r
\ll
\exp\!\left(-c_\xi\frac{\log N}{\log R}\right)
(\log R)^C,
\tag{G413.10}
\]

so even a crude restoration of the complete `q<=R` family is negligible.

Therefore G413 proves:

### Lemma G413.B

For every fixed macroscopic dyadic scale `X=N^{xi+o(1)}`, every fixed `A`, and uniformly in `u>=0`,

\[
\boxed{
\sum_{q\le R}
\max_{a\bmod q}
\max_{Y\le2X}
\left|
\sum_{\substack{X<n\le Y\\n\equiv a\ (q)}}
\mu(n)H_R(n)^{-u}
\right|
\ll_{A,\xi}
X(\log N)^{-A}.
}
\tag{G413.11}
\]

The smooth dyadic version needed in Route166 follows by the same Abel argument.

This is a **proved lemma from the already imported plain-Möbius BV theorem**, not a conjectural generalized BV input.

---

## 5. Route166 interface and exponents

At fixed `u`, (G413.2) gives the Route166 physical equation

\[
dpb+sL=N
\]

with prime coefficient `(log s)s^{-u}` and long coefficient `b_u(L)`.

The theorem-facing ledger is favorable:

- **principal:** Lemma G413.B replaces the ordinary `mu(L)` BV call with the same arbitrary-log strength;
- **paired Cauchy / diagonal:** `|b_u(L)|<=1`, so every coefficient-blind second-moment bound is no larger than in Route166;
- **off-zero BC:** Bettin–Chandee permits arbitrary complex one-variable coefficients, while the prefix `c` and its noncoprime CRT are absent entirely;
- **continuous `u` family:** costs `O(1)` by the displayed integral mass;
- **squarefree correction:** for `s>R`, `s not|m`,
  \[
  b_u(sm)=-s^{-u}b_u(m),
  \]
  so Route166's required `s^2` secondary repair is only smaller; the `O(NR/S^2)` remainder is unchanged;
- **log normalization:** summing the whole low recursion can cost at most an extra ordinary factor comparable to `log N/log S`; it is exponent-free and is absorbed by Route166's arbitrary-log reserve at the literal endpoint.

Therefore no new power inequality is introduced. The exact Route166 fixed-positive-power region remains

\[
\boxed{33\alpha+36\nu<17,}
\qquad
\boxed{\alpha+\nu<8/15,}
\tag{G413.12}
\]

and the subpower compact-root statement retains the literal pointwise endpoint

\[
\boxed{s>R.}
\tag{G413.13}
\]

G413 does **not** enlarge this polygon.

Because the full I29D proof lives in the imported/certified Route166 line rather than in this child, the end-to-end statement “replace `mu` by the complete G413 scalar family inside every I29D normalization with no hidden coefficient occurrence” should receive one hostile duplicate before parent promotion. The coefficient and exponent checks performed here reveal no surviving prefix-CRT obstruction.

---

## 6. Product-first-crossing selector: exact for plain mu, but not the right Route167 geometry

The G395 product-threshold identity itself transfers exactly to squarefree plain Möbius. If `d` is the first prefix product exceeding `Y`, `e=y/d`, `r=omega(d)`, and

\[
C_Y(d)=\#\{p\mid d:d/p\le Y<d\},
\]

then

\[
\boxed{
\mu(y)=
\sum_{r\ge1}
\sum_{de=y\atop(d,e)=1}
\left(\mu(d)\frac{C_Y(d)}r\right)
\left(\mu(e)\binom{r+\omega(e)}r^{-1}\right).
}
\tag{G413.14}
\]

Both one-variable coefficients are bounded by `1`.

But this does not align with the Route167 “first prime above `R`” event: a product of low primes can cross `Y` first. The exact checker gives

`{2,3,5,101}`, `Y=20`: `6/24` permutations cross the product threshold on a low prime before `101`.

Thus product crossing alone leaves a low-crossing remainder or requires a moving threshold. The size-biased **first-high** selector is the clean mechanism for Route167.

---

## 7. What G413 changes

The previous Route167 obstruction map said:

> high-exit branches carry `c|L`; principal and diagonal appear manageable, but the exact off-zero noncoprime prefix CRT is the remaining gate.

G413 changes this structurally.

The complete ordered prefix tree can be summed **before Cauchy/CRT**. The new representation has no `c`, and its residual arithmetic weight has an independently proved low-modulus BV theorem. Therefore the specific Route167 prefix-CRT gate is avoidable rather than intrinsic.

Subject to one hostile replay of the full Route166 off-zero normalization, the resulting consequence is:

> **Inside the already-certified Route166 exponent cells, the pure low-prime recursion obstruction can be removed without a finite-depth prefix tree.** The true all-low branch is negligible; theorem-good high-prime blocks attach directly through (G413.2).

This does **not** remove high-prime blocks outside Route166's existing positive-power polygon. It does not touch Route119, H4, or H5.

---

## 8. Exact checks and provenance

`outputs/G413/checker.py` and `checker.txt` verify:

- uniform first-high permutation counts;
- generic exact Plackett–Luce first-high collapse with rational rates;
- fixed-depth tail formula (G413.3);
- plain-`mu` product-first-crossing identity;
- exact weighted-Möbius convolution (G413.7) for `u=1`, `R=5`, all `n<=1000`;
- a concrete low-only product-crossing example.

Final output:

```text
uniform first-high permutation identity: PASS
size-biased/Plackett-Luce first-high collapse: PASS
fixed-depth one-high tail formula: PASS
plain-mu product first-crossing identity: PASS
weighted-Mobius low-prime correction convolution (u=1): PASS
low-only product crossing example count: 6/24
ALL G413 EXACT CHECKS PASSED
```

Primary theorem interfaces independently checked:

- Bettin–Chandee, Theorem `thm:boundTri`: arbitrary complex coefficient sequences are permitted.
- Murty–Vatwani Proposition 3 (citing Siebert–Wolke): maximal all-residue BV for plain `mu`, used in the proof of Lemma G413.B rather than silently generalized.

---

## Final classification

| Statement | G413 verdict |
|---|---|
| Route167 `A_j` weights are log-size-biased permutation weights | **proved exact interpretation** |
| whole low-prefix tree collapses to first-high formula (G413.1) | **proved lemma** |
| scalar separation into prime-only × residual-only weights | **proved lemma** |
| `c|L` survives | **NO** |
| fixed finite random depth makes remainder uniformly small | **NO; exact no-go (G413.3)** |
| true all-low macroscopic branch | **arbitrary-log negligible, proved** |
| weighted residual `mu(L)H_R(L)^(-u)` has needed low-modulus BV | **YES; Lemma G413.B proved from plain-mu BV** |
| continuous selector family costs positive power | **NO; O(1) mass** |
| Route166 power polygon changes | **NO** |
| literal `s>R` endpoint loses a power | **NO** |
| Route167 prefix-CRT gate is intrinsic | **NO; exact symmetrization removes it** |
| full Route167 low-prime obstruction inside existing Route166 cells | **candidate breakthrough; pending hostile end-to-end duplication** |
| high-prime cells outside Route166 polygon | **OPEN** |
| H5 / `kappa` anatomy | **unchanged** |
| Goldbach | **OPEN** |

**Goldbach remains OPEN.**
