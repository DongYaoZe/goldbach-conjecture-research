# G992 RESULT — high-omega conductor entropy partition and smooth-complement theorem

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g992-260901`  
Logical session: `s_e5c98c48f3f74880ebe09def`

## Verdict

\[
\boxed{\textbf{NEW EXACT ENTROPY-BLOCK DECOMPOSITION + ARBITRARY-LOG ULTRASMOOTH DELETION + STRUCTURED LOW-ENTROPY SURVIVOR.}}
\]

G992 does **not** close the M2 top shell. It does prove the requested smooth-number complement theorem in a form directly compatible with the exact physical conductor density, and it gives a one-count factor-block decomposition suitable for the follow-up reciprocal-theorem audit.

The clean conclusion is:

1. On the top `v=1` M2 shell, conductor counting density transfers directly to the physical `Q^2` scale. If a squarefree conductor subfamily on `r\asymp X=Q/s` has cardinality `\ll \delta(X)X`, then its clean+Route125 physical contribution is
   \[
   \ll Q^2\delta(X)
   \]
   up to the already-declared fixed legal restoration budget.
2. For every fixed `0<a<1/2`, with
   \[
   Y=\exp((\log X)^a),
   \]
   the completely `Y`-smooth squarefree conductor family is **arbitrary-log negligible**. This is proved internally by a Rankin argument; no external smooth-number theorem is imported.
3. Fix any integer `k\ge2` and put
   \[
   \gamma_k=\frac1{4k},\qquad T=X^{\gamma_k}.
   \]
   There is an exact canonical one-count factorization algorithm. Every squarefree `r\asymp X` is either:
   - **entropy-good:** it supplies at least `k` pairwise-coprime canonical blocks, every block of scale at least `T`; or
   - **low-entropy:** there are `1\le g\le k-1` singleton prime factors `p_i\ge T` whose product
     \[
     A=\prod_{i=1}^g p_i
     \]
     satisfies
     \[
     \boxed{A>X^{1/2+3/(4k)}},
     \]
     and
     \[
     \boxed{r=A m,\qquad m<2X^{1/2-3/(4k)},\qquad P^+(m)<T.}
     \]
     Thus the low-entropy family is a bounded giant-prime skeleton carrying more than half the logarithmic conductor mass, times a small fixed-power-smooth tail.
4. Inside that low-entropy family, if the tail is additionally `Y`-smooth, then for fixed `k`
   \[
   \boxed{
   \#\mathcal E_{\rm low,smooth}(X)
   \ll_{k,a}
   X\, (\log X)^{-1+2a}(\log\log X)^{k-2}.
   }
   \]
   Hence for every fixed `\delta<1-2a`,
   \[
   \#\mathcal E_{\rm low,smooth}(X)\ll X(\log X)^{-\delta},
   \]
   and its clean physical M2 contribution gains the same fixed negative logarithm. Since `a>0` may be chosen arbitrarily small, this gives any density saving `L^{-\delta}` with fixed `\delta<1`, but not more than one full conductor-density logarithm by this architecture.
5. The only low-entropy family not covered by the preceding density theorem has the exact canonical structure
   \[
   \boxed{
   r=Aqm',
   }
   \]
   where
   \[
   1\le \omega(A)\le k-1,
   \quad A>X^{1/2+3/(4k)},
   \quad p\mid A\Rightarrow p\ge X^{1/(4k)},
   \]
   and
   \[
   \boxed{
   \exp((\log X)^a)<q=P^+(m)<X^{1/(4k)}.
   }
   \]
   This is the **structured low-entropy survivor**: bounded giant-prime skeleton times a small nonsmooth tail with a canonical mesoscopic largest factor.

High `omega(r)` alone does not delete this survivor. Arbitrarily many small prime factors can live in `m'` while the bounded skeleton `A` carries most of `\log r`. Thus the G926 obstruction “high factor count but low factor entropy” is genuine, but it is now an exact arithmetic subfamily rather than a slogan.

The entropy-good family is the legal input for the next factor-block reciprocal theorem. The structured low-entropy survivor needs either a separate reciprocal estimate exploiting its bounded giant-prime skeleton and mesoscopic tail factor, or an iteration of the same decomposition. G992 proves neither analytic reciprocal estimate.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen starting point and exact scale

The positive project inputs used by G992 are frozen/hash-valid G868 and G926 together with parent Route421.

The M2 top shell has

\[
Q=N^{1/2},\qquad P=Q^\beta,\qquad H=Q^{2\beta-1},\qquad P^2=QH,
\qquad \frac47<\beta<\frac7{12}.
\tag{992.1}
\]

For one inducing-lift value `s`, put

\[
X=Q/s,
\tag{992.2}
\]

and work on one dyadic conductor interval `r\asymp X`. The top `v=1` shell has `d=r` and retains the physical conductor sign `mu(r)` before any level-family positivity.

G868 gives the clean fixed-level large-divisor estimate

\[
|T_r|\ll \frac{P\sqrt{Hr}}{\log P}.
\tag{992.3}
\]

The physical pre-Poisson restoration carries

\[
H^{-1}\sum_s\frac1{\phi(s)}\sum_{r\asymp Q/s}^{sf}\mu(r)(\cdots),
\tag{992.4}
\]

and the Route125 macroscopic physical factor is `\asymp L=\log N`. Since `L/\log P\asymp1`, the unrestricted positive conductor family is at the clean `Q^2` wall.

G926 proves that every fixed bounded-`omega` sector has one conductor-density logarithm, but that the hard family may have unbounded factor count with low usable factor entropy.

No target average is introduced in G992.

---

## 2. Exact conductor-density transfer lemma

Let `\mathcal R_s\subset[X,2X]` be any squarefree conductor subset and suppose

\[
\#\mathcal R_s\le \delta(X)X.
\tag{992.5}
\]

After taking absolute values on this component, (992.3) gives

\[
\sum_{r\in\mathcal R_s}|T_r|
\ll
\frac{P\sqrt H}{\log P}\sqrt X\,\#\mathcal R_s.
\tag{992.6}
\]

Including `H^{-1}`, the physical `L`, and the lift factor `1/phi(s)`, use

\[
\frac P{\sqrt H}=\sqrt Q,
\qquad X=Q/s,
\qquad \frac L{\log P}\asymp1,
\tag{992.7}
\]

to obtain

\[
\mathcal B(\mathcal R_s)
\ll
Q^2\frac{\delta(X)}{s^{3/2}\phi(s)}.
\tag{992.8}
\]

Since

\[
\sum_{s\ge1}\frac1{s^{3/2}\phi(s)}<\infty,
\tag{992.9}
\]
any uniform conductor-density saving transfers with the **same logarithmic exponent** to the clean physical top-shell contribution.

This lemma is the precise reason smooth-number counting is relevant here. There is no hidden extra conductor multiplicity after the exact `s` scale is retained.

**Classification:** `proved_lemma` from frozen G868.

---

## 3. Elementary subpower-smooth bound

Let

\[
0<a<\frac12,
\qquad
Y=\exp((\log X)^a).
\tag{992.10}
\]

Write `Psi_sf(Z,Y)` for the number of squarefree integers `n<=Z` with `P^+(n)<=Y`.

### Lemma 3.1

For every fixed `A>0`,

\[
\boxed{
\Psi_{sf}(2X,Y)\ll_{A,a}X(\log X)^{-A}.
}
\tag{992.11}
\]

### Proof

Set

\[
\eta=\frac1{2\log Y},\qquad \sigma=1-\eta.
\tag{992.12}
\]

Rankin's device on squarefree `Y`-smooth integers gives

\[
\Psi_{sf}(Z,Y)
\le
Z^\sigma\prod_{p\le Y}(1+p^{-\sigma}).
\tag{992.13}
\]

For `p<=Y`,

\[
p^\eta\le e^{1/2},
\]
so

\[
p^{-\sigma}=p^{-1+\eta}\le e^{1/2}p^{-1}.
\tag{992.14}
\]

Using only the crude harmonic bound

\[
\sum_{p\le Y}\frac1p
\le
\sum_{n\le Y}\frac1n
\le1+\log Y,
\tag{992.15}
\]
we get

\[
\prod_{p\le Y}(1+p^{-\sigma})
\le
\exp(O(\log Y)).
\tag{992.16}
\]

Meanwhile

\[
Z^\sigma
=Z\exp\!\left(-\frac{\log Z}{2\log Y}\right).
\tag{992.17}
\]

For `Z\asymp X`, the exponent in (992.13) is therefore

\[
-\frac12(\log X)^{1-a}+O((\log X)^a).
\tag{992.18}
\]

Because `a<1/2`, the negative term dominates every fixed multiple of `\log\log X`. This proves (992.11).

No Dickman/de Bruijn/Hildebrand--Tenenbaum theorem is needed.

**Classification:** new `proved_lemma`, elementary.

### Corollary 3.2 — physical deletion

By the density transfer lemma, the fully `Y`-smooth conductor family contributes

\[
\boxed{
O_A(Q^2L^{-A})
}
\tag{992.19}
\]

for every fixed `A`, after increasing the Rankin saving to pay any fixed legal restoration budget.

Thus genuinely subpower-smooth top conductors are removed with arbitrary logarithmic strength.

---

## 4. Harmonic mass of a subpower-smooth tail

The low-entropy count below requires a harmonic, not merely cardinality, estimate.

### Lemma 4.1

For `Y` as in (992.10) and every `Z<=2X`,

\[
\boxed{
\sum_{\substack{m\le Z\\m\ sf\\P^+(m)\le Y}}\frac1m
\ll (\log Y)^2.
}
\tag{992.20}
\]

### Proof

Split `m` into dyadic intervals `M<m<=2M`. The contribution of one shell is at most

\[
\min\left(1,
\exp\left[-\frac{\log M}{2\log Y}+C\log Y\right]
\right)
\tag{992.21}
\]

for an absolute constant `C`, by exactly the Rankin estimate above.

For

\[
\log M\le4C(\log Y)^2,
\]
use the trivial bound `1`; there are `O((log Y)^2)` such dyadic shells. Beyond this point the exponent in (992.21) is at most

\[
-\frac{\log M}{4\log Y},
\]
so the remaining dyadic shells form a geometric tail of total `O(log Y)`.

This proves (992.20).

**Classification:** new `proved_lemma`, elementary.

For `Y=exp((log X)^a)`, this is simply

\[
\sum_{m\le Z,\ P^+(m)\le Y}^{sf}\frac1m
\ll (\log X)^{2a}.
\tag{992.22}
\]

The exponent `2a` is deliberately non-optimal; it avoids importing Mertens' product theorem. A sharper `O(log Y)` would improve constants but is not needed.

---

## 5. Canonical `k`-block entropy decomposition

Fix an integer `k>=2` and put

\[
\gamma=\frac1{4k},\qquad T=X^\gamma.
\tag{992.23}
\]

For squarefree `r\in[X,2X]`, list its prime factors.

### Canonical algorithm

1. Every prime factor `p>=T` is declared a singleton **giant block**.
2. Order all remaining primes `p<T` decreasingly.
3. Multiply them in that fixed order until the running product first reaches `T`; record that product as one **small composite block**, then restart.
4. The final unused product is the **tail**.

This algorithm is deterministic and therefore one-count.

Every small composite block `B` obeys

\[
\boxed{T\le B<T^2,}
\tag{992.24}
\]

because immediately before the last factor is multiplied the accumulator is `<T`, and that last prime is also `<T`.

The final tail satisfies

\[
\boxed{m_0<T.}
\tag{992.25}
\]

All blocks and the tail are pairwise coprime, squarefree, and multiply exactly to `r`. Hence the physical Möbius sign factors exactly across them before any positivity:

\[
\mu(r)=\mu(m_0)\prod_B\mu(B).
\tag{992.26}
\]

### Entropy-good case

If the algorithm creates at least `k` blocks, retain the first `k` canonical blocks. Each has scale at least

\[
X^{1/(4k)}.
\tag{992.27}
\]

After ordinary dyadic localization this gives an exact one-count `k`-factor packet with pairwise-coprime squarefree factors. No claim is made here that these factor-value sets satisfy Bourgain--Garaev anti-concentration; that is a separate theorem interface to be audited next.

Relative to the reciprocal modulus `u=s p_1p_2=Q^{2\beta+o(1)}`, one block scale is at least

\[
Q^{1/(4k)+o(1)}
=u^{1/(8\beta k)+o(1)}.
\tag{992.28}
\]

Thus the decomposition provides genuine positive-power **scale**, not merely `N^{o(1)}` factors.

**Classification:** new `proved_lemma`; theorem applicability still open.

---

## 6. Low block rank forces a giant-prime skeleton

Suppose the canonical block count is `<k`.

Let

\[
A=\prod_{\substack{p\mid r\\p\ge T}}p,
\qquad g=\omega(A),
\tag{992.29}
\]

be the product of all giant singleton primes, and let `c` be the number of small composite blocks.

Since the total number of blocks is `g+c<k`,

\[
c\le k-1-g.
\tag{992.30}
\]

The product of all non-giant primes is bounded using (992.24)--(992.25):

\[
\frac rA<T^{2c+1}
\le T^{2(k-1-g)+1}.
\tag{992.31}
\]

If `g=0`, then

\[
r<T^{2k-1}=X^{(2k-1)/(4k)}<X,
\]
contradicting `r>=X`. Hence

\[
\boxed{1\le g\le k-1.}
\tag{992.32}
\]

Moreover, from `r>=X`,

\[
A>X^{1-(2k-2g-1)/(4k)}.
\tag{992.33}
\]

The weakest exponent occurs at `g=1`, giving

\[
\boxed{
A>X^{1/2+3/(4k)}.
}
\tag{992.34}
\]

Writing

\[
r=A m,
\tag{992.35}
\]
we therefore have

\[
\boxed{
1\le\omega(A)\le k-1,
\quad p\mid A\Rightarrow p\ge X^{1/(4k)},
\quad A>X^{1/2+3/(4k)},
}
\tag{992.36}
\]

and

\[
\boxed{
P^+(m)<X^{1/(4k)},
\qquad
m<2X^{1/2-3/(4k)}.
}
\tag{992.37}
\]

This is an exact structural theorem: **failure to produce `k` macroscopic blocks forces a bounded giant-prime skeleton to carry more than half of the logarithmic conductor mass.**

High `omega(r)` can still occur, because `m` may contain arbitrarily many small prime factors.

**Classification:** new `proved_lemma`.

---

## 7. Low entropy + subpower-smooth tail gains nearly one conductor logarithm

Now impose on the low-entropy representation (992.35) the stronger tail condition

\[
P^+(m)\le Y=\exp((\log X)^a).
\tag{992.38}
\]

For each fixed `g<=k-1` and fixed tail `m`, the skeleton `A` lies on scale

\[
A\asymp X/m
\]
with `A>X^{1/2+3/(4k)}`. Therefore `\log A\asymp\log X`.

Frozen G926 Lemma 3.1 gives for fixed factor count `g`

\[
\#\{A\asymp Z:A\ sf,\ \omega(A)=g\}
\ll_g
\frac Z{\log Z}(\log\log Z)^{g-1}.
\tag{992.39}
\]

Dropping the additional restriction `p|A => p>=T` only enlarges the upper bound. Thus

\[
\#\mathcal E_g(X)
\ll_g
\frac X{\log X}(\log\log X)^{g-1}
\sum_{\substack{m\le2X^{1/2}\\m\ sf\\P^+(m)\le Y}}\frac1m.
\tag{992.40}
\]

Using Lemma 4.1,

\[
\boxed{
\#\mathcal E_g(X)
\ll_{g,a}
X(\log X)^{-1+2a}(\log\log X)^{g-1}.
}
\tag{992.41}
\]

Summing `1<=g<=k-1`,

\[
\boxed{
\#\mathcal E_{\rm low,smooth}(X)
\ll_{k,a}
X(\log X)^{-1+2a}(\log\log X)^{k-2}.
}
\tag{992.42}
\]

Hence for every fixed

\[
\delta<1-2a,
\tag{992.43}
\]

\[
\#\mathcal E_{\rm low,smooth}(X)
\ll_{k,a,\delta}X(\log X)^{-\delta}.
\tag{992.44}
\]

By the exact density-transfer lemma,

\[
\boxed{
\mathcal B_{\rm low,smooth}^{\rm clean+physical}
\ll_{k,a,\delta}
Q^2L^{-\delta}.
}
\tag{992.45}
\]

Since `a` may be chosen arbitrarily small, G992 can produce any fixed density exponent `delta<1`.

### Quantifier / restoration guardrail

This does **not** produce arbitrary-log saving. The architecture contains only the one free almost-prime conductor-density logarithm in (992.39). Free skeleton scales consume the other apparent prime logs, exactly as the earlier prescribed-conductor audits warned.

Therefore (992.45) is a genuine fixed-log component gain. It automatically deletes this component only when the remaining legal restoration budget is smaller than the chosen `delta`; otherwise it is a certified arithmetic gain to be integrated by the parent, not a whole-packet deletion claim.

The completely `Y`-smooth conductor family from Section 3 is different: its Rankin saving is arbitrary-log and does pay every fixed restoration budget.

---

## 8. Exact nonsmooth low-entropy survivor

On the low-block-rank family not covered by Section 7, the tail `m` satisfies

\[
P^+(m)>Y.
\tag{992.46}
\]

But (992.37) also gives

\[
P^+(m)<T=X^{1/(4k)}.
\tag{992.47}
\]

Let

\[
q=P^+(m).
\tag{992.48}
\]

Because `m` is squarefree, this gives the unique one-count factorization

\[
\boxed{
r=Aq m',}
\tag{992.49}
\]

where

\[
\boxed{
Y<q<X^{1/(4k)},
\qquad
P^+(m')<q,
}
\tag{992.50}
\]

and the giant skeleton `A` satisfies (992.36).

All factors remain pairwise coprime and

\[
\mu(r)=\mu(A)\mu(q)\mu(m').
\tag{992.51}
\]

No sign has been spent on this survivor.

This is the sharp structured low-entropy family left by G992:

> bounded many genuinely macroscopic prime factors carrying more than half of `log r`, followed by one canonical mesoscopic largest tail prime and a smaller squarefree tail.

The mesoscopic lower bound is super-polylogarithmic but subpower:

\[
q>\exp((\log X)^a).
\tag{992.52}
\]

No current G992 argument shows this family is logarithmically sparse. High `omega(r)` may be concentrated almost entirely in `m'`, so factor count alone cannot remove it.

**Classification:** exact structural reduction; analytic estimate open.

---

## 9. Why high `omega` is not the same as high factor entropy

G926 correctly identified the conceptual gap. G992 now makes it exact.

Take a conductor with one or several macroscopic prime factors comprising most of its size and a much smaller squarefree tail. That tail can contain many small prime factors without carrying a comparable share of `log r`. Thus

\[
\omega(r)\to\infty
\]
does not imply that the conductor admits an arbitrarily large number of positive-power factor blocks.

The canonical rank from Section 5 measures the needed multiplicative scale entropy, whereas `omega(r)` only counts atoms.

On the hard G926 domain `omega(r)>K` for every fixed chosen `K`, G992 therefore gives the honest trichotomy:

1. arbitrary-log negligible ultrasmooth conductors;
2. entropy-good conductors with `k` exact positive-power blocks;
3. low-entropy giant-skeleton conductors, whose smooth-tail part gains nearly one density log and whose nonsmooth-tail part has the exact form (992.49).

The third part is not proved small.

---

## 10. Interface for the reciprocal theorem

The entropy-good packet provides the following exact data for a follow-up theorem:

- `k` pairwise-coprime squarefree factor blocks;
- canonical one-count construction;
- each block scale `>=X^(1/(4k))`;
- exact physical Möbius factorization before positivity;
- fixed adversarial target and the original `h,p1,p2` variables unchanged.

What G992 does **not** prove is that the possible values of each block occupy a sufficiently dense subset of its interval, or satisfy quotient anti-concentration for every large divisor of the composite reciprocal modulus. Those are precisely the nontrivial hypotheses in a Bourgain--Garaev-type attachment and belong to the next audit.

The low-entropy nonsmooth packet (992.49) gives a second, more specialized interface:

- a bounded giant-prime skeleton `A`;
- one mesoscopic tail prime `q`;
- a smaller squarefree tail `m'`;
- exact one-count and full sign chronology.

A successor may attempt a reciprocal theorem specialized to this bounded skeleton rather than force it into a generic `k`-block theorem.

---

## 11. Diagnostics

`outputs/G992/checker.py` is dependency-free and verifies the canonical block algebra on finite squarefree samples.

Output:

```text
ENTROPY_BLOCK_CASES 63804
LOW_RANK_GIANT_SKELETON_CASES 40609
RANKIN_LEDGER_CHECKS 27
PHYSICAL_DENSITY_SCALE_CHECKS 8
ALL_G992_DIAGNOSTICS_PASSED
```

The checker verifies:

- exact reconstruction by giant/small blocks and tail;
- every small block lies in `[T,T^2)`;
- low block rank forces at least one giant prime;
- the uniform giant-skeleton lower exponent `1/2+3/(4k)`;
- the Rankin exponent orientation for `a<1/2`;
- the exact physical scale identity
  \[
  \sqrt Q\,(Q/s)^{3/2}=Q^2s^{-3/2}.
  \]

Finite diagnostics are not used as proof of the infinite statements.

---

## 12. Claim ledger

| Claim | G992 status |
|---|---|
| G868 top-shell clean level bound and `Q^2` wall | **frozen/hash-valid project input** |
| G926 fixed-`omega` conductor count | **frozen/hash-valid project input** |
| conductor density transfers with same log exponent to physical top scale | **NEW proved lemma** |
| fully `exp((log X)^a)`-smooth conductors are arbitrary-log negligible for `a<1/2` | **NEW proved lemma** |
| harmonic mass of such smooth tails is `O((log Y)^2)` | **NEW proved lemma** |
| canonical `k`-block decomposition is one-count | **NEW exact lemma** |
| entropy-good family has `k` positive-power factor scales | **NEW exact lemma** |
| low block rank forces `<=k-1` giant primes carrying `>X^(1/2+3/(4k))` | **NEW exact lemma** |
| low-entropy + subpower-smooth tail gains `L^{-delta}` for every `delta<1-2a` | **NEW proved component theorem** |
| this architecture gives arbitrary many conductor-density logs | **NO; one-log ceiling** |
| nonsmooth low-entropy survivor has canonical `A q m'` form | **NEW exact reduction** |
| high `omega` alone deletes the `A q m'` survivor | **NO** |
| entropy-good blocks automatically satisfy Bourgain--Garaev anti-concentration | **NOT PROVED / next theorem interface** |
| structured low-entropy survivor is currently deleted | **OPEN** |
| full M2 top shell | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 13. Provenance

Project inputs directly checked:

```text
a262c4af2b198b47f429cb6cda44a9cad7d17375546c8d51a9c37b321578ed4c  tasks/G992.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
64ee20057addd359bcb675ed451af612b954afecf43119d591d205b01260a32c  Route421
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  G868 RESULT
38a68e2fd3161a88b6a3f11a679bcd53ec6da307a6470744bd7badddf8fc397f  G926 RESULT
```

G868 and G926 were both verified read-only and sidecar-hash-valid before positive use.

No external theorem is newly used positively in G992. The smooth-number estimates are proved internally by Rankin's elementary device with only the trivial harmonic-series upper bound. G926's fixed-factor-count count is imported as frozen project evidence.

No target averaging. No Lean/lake. No push. All G992 writes are confined to `outputs/G992`.

---

## Parent-facing conclusion

G992 gives the missing honest complement theorem behind G926's “high-factor-count / low-factor-entropy” phrase.

At the exact M2 top-shell scale, conductor cardinality density is the correct currency: a density factor `delta(X)` becomes the same factor multiplying the physical `Q^2` wall. With `Y=exp((log X)^a)`, `a<1/2`, a self-contained Rankin estimate deletes the fully `Y`-smooth conductor family to arbitrary logarithmic precision.

For the remaining squarefree conductors, the canonical threshold `T=X^(1/(4k))` gives a one-count entropy decomposition. Either there are at least `k` pairwise-coprime positive-power blocks, which is the correct packet to hand to a general-modulus multilinear reciprocal theorem, or fewer than `k` blocks occur. In the latter case all genuinely macroscopic prime factors form a bounded skeleton `A` with `omega(A)<=k-1` and `A>X^(1/2+3/(4k))`; the rest is a small `T`-smooth tail.

If that tail is also `Y`-smooth, its harmonic mass plus G926's fixed-omega skeleton count gives a real nearly-one-log conductor-density saving:

\[
Q^2(\log X)^{-1+2a}(\log\log X)^{k-2}.
\]

If it is not `Y`-smooth, the residual is not discarded: it has the exact one-count form `r=Aqm'` with `Y<q<X^(1/(4k))`. This bounded giant-skeleton plus mesoscopic-tail family is the sharp low-entropy survivor. High `omega` may live entirely in the small tail, so high factor count does not eliminate it.

Thus G992 produces a real component theorem and a clean factor-block interface, but not a full reciprocal estimate. The next task must test the entropy-good blocks against the exact arbitrary-modulus multilinear hypotheses and separately account for the `Aqm'` survivor.

\[
\boxed{\textbf{M2 remains OPEN. Goldbach remains OPEN.}}
\]
