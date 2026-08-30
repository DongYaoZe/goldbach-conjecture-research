# G406 RESULT — Route162 M2 two-middle-prime + very-short-residual anatomy

Status: **NEGATIVE PUBLISHED-THEOREM AUDIT + POSITIVE EXACT PAIR-SELECTOR LEMMA. No complete M2 deletion. Goldbach OPEN.**

## Verdict

Work on the certified primitive squarefree Route162 M2 shape
\[
4/7<\beta<7/12,
\qquad
u=p_1p_2r,
\]
where
\[
\tau_i:=\log_N p_i\in[m_-,m_+],
\quad m_-=2-3\beta,
\quad m_+=4\beta-2,
\]
\[
0\le\rho:=\log_Nr\le\rho_*=7\beta-4,
\qquad
\tau_1+\tau_2+\rho=\beta.
\]

The audited published interfaces do **not** delete all M2 on any nonempty subinterval of `(4/7,7/12)`. The obstruction is already present in the interior residual-free cell
\[
\boxed{
\rho=0,\qquad \tau_1=\tau_2=\beta/2,\qquad
u=p_1p_2,\ p_1\ne p_2.
}
\]
For every fixed `beta>4/7`,
\[
2-3\beta<\beta/2<4\beta-2,
\]
so this balanced squarefree semiprime cell lies strictly inside M2 and is not an endpoint artifact. Any method whose extra gain comes only from the very short signed residual is therefore structurally incapable of deleting **all** M2.

A new exact ordered-pair selector exists and cleanly exposes the two-prime structure, but after applying every branch of the cited Fouvry–Shparlinski bounds the best power is still at or above `N^1` throughout M2.

## M2 geometry

In the open strip,
\[
\boxed{
\frac14<m_-<m_+<\frac13,\qquad
0<\rho_*<\frac1{12},\qquad
m_+-m_-=\rho_*.
}
\]
Also
\[
2m_-+\rho_*=\beta.
\]
Thus the extreme lower-prime / maximal-residual point
\[
(\tau_1,\tau_2,\rho)=(m_-,m_-,\rho_*)
\]
is a genuine M2 corner.

The two especially important cells are therefore:

1. **unavoidable residual-free core**
   \[
   (\tau_1,\tau_2,\rho)=(\beta/2,\beta/2,0);
   \]
2. **worst direct-FS corner**
   \[
   (\tau_1,\tau_2,\rho)=(m_-,m_-,\rho_*).
   \]

## Primary-source ledger

### Fouvry–Shparlinski
É. Fouvry and I. E. Shparlinski, *A ternary quadratic form over primes*, Acta Arith. 150.3 (2011).

- Lemma 2.3, p.294:
  \[
  \sum_{q\sim Q}J_K(q)\ll(K^2Q+K^4)K^\varepsilon.
  \]
- Lemma 2.4, p.295, for arbitrary complex inner coefficients and `L,M<=q`:
  \[
  S\ll\|\gamma\|_\infty q^\varepsilon
  \min\left\{
  q^{1/8}L^{1/2}M^{1/2}J_L^{1/8}J_M^{1/8},
  q^{1/4}L^{3/4}J_M^{1/4},
  q^{1/4}M^{3/4}J_L^{1/4}
  \right\}.
  \]
- Corollary 2.6, pp.295–296:
  \[
  \sum_{q\sim Q}\max_{(a,q)=1}|S|
  \ll Q^\varepsilon
  (Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}).
  \]
- Lemma 2.7, p.296:
  \[
  S\ll q^\varepsilon(LM^{1/2}+q^{1/4}L^{1/2}M).
  \]
- Theorem 3.3, p.301:
  \[
  \sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
  \ll(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon,
  \]
  for `1<=x<=Q^{3/2}`.

### Baker
Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), p.352.

Theorem 2:
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll(Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
\qquad Q^{1/2}\le x\le2Q.
\]
Theorem 1 gives an individual-modulus saving `x^{-delta^4/2000}` under its factorization/range hypotheses; on the primitive squarefree modulus its structural hypothesis is favorable, but the explicit power is far too small after restoring the complete M2 family.

All these modulus-average theorems maximize over the primitive phase numerator. Hence fixed adversarial `N` is retained; no target averaging is used.

## Direct two-prime Fouvry–Shparlinski audit

Put
\[
Q=N^{1/2},\qquad L=P_1=N^{\tau_1},\qquad M=P_2=N^{\tau_2}.
\]
Because `tau_i>1/4`, the `K^4` term of Lemma 2.3 dominates for both prime lengths on every fixed interior cell. Restore the residual family `R=N^rho` after the theorem.

The first Lemma-2.4 branch gives
\[
\boxed{
E_{FS,1}=\frac7{16}+\beta>1
}
\]
throughout M2 (`4/7>9/16`).

The second/third branches are optimized by putting the larger prime in the `3/4` slot and give
\[
\boxed{
E_{FS,23}^{\rm best}
=\frac12+\beta-\frac{\tau_{\max}}4.
}
\]
Therefore
\[
E_{FS,23}^{\rm best}<1
\iff
\tau_{\max}>4\beta-2=m_+,
\]
which is exactly outside M2. More sharply,
\[
\boxed{
E_{FS,23}^{\rm best}-1
=\frac{m_+-\tau_{\max}}4\ge0.
}
\]
Thus the published FS interface has a literal equality wall on the upper face `tau_max=m_+` and loses a power in every strict M2 interior cell.

For the balanced residual-free semiprime core,
\[
\boxed{
E_{\rm semi}
=1+\frac{7\beta-4}{8}.
}
\]
It equals `1` only in the limiting `beta=4/7` collar and is strictly larger than `1` for every `beta>4/7`.

For the lower-lower / maximal-residual corner,
\[
\boxed{
E_{\rm worst}
=1+\frac{7\beta-4}{4},
}
\]
which tends to `49/48` as `beta\uparrow7/12`.

Lemma 2.7 gives at best
\[
E_{2.7}^{\rm best}=\frac58+\beta-\frac{\tau_{\max}}2,
\]
requiring
\[
\tau_{\max}>2\beta-\frac34>m_+
\]
throughout the M2 strip. So Lemma 2.7 adds nothing.

## One-prime + tiny-residual FS audit

If one prime is restored outside and Lemma 2.4 is applied to the other prime `P=N^tau` and short residual `R=N^rho`, then `P>Q^{1/2}` but `R<Q^{1/2}`. The source branches give, after restoring the second prime,
\[
E=\frac12+\beta-\frac\rho4
\]
or
\[
E=\frac58+\beta-\frac\tau4-\frac\rho2.
\]
The first would need `rho>m_+`, impossible because `rho<=rho_*<m_+`. The second would need
\[
\tau+2\rho>4\beta-\frac32,
\]
but even the formal maximum `m_++2rho_*=18beta-10` is too small for every `beta<7/12`.

Lemma 2.7 similarly demands either `rho>2beta-1` or `tau>2beta-3/4`; neither is possible in M2.

Hence treating the very short signed residual as a literal FS variable does not create a positive subregion.

## Prime-specific average audit

### Baker Theorem 2
With one prime `P=N^tau` and the complete other-prime/residual family restored, the powers are
\[
E_{B,1}=\frac{11}{20}+\beta-\frac\tau5,
\qquad
E_{B,2}=\frac12+\beta-\frac\tau{12}.
\]
Saving requires
\[
\tau>5\beta-\frac94,\qquad \tau>12\beta-6.
\]
Both thresholds lie strictly above `m_+=4beta-2` throughout M2. No M2 interior cell is covered.

### Fouvry–Shparlinski Theorem 3.3
Restoring the other-prime/residual family gives
\[
E_{F,1}=\frac{13}{20}+\beta-\frac{2\tau}{5},
\qquad
E_{F,2}=\frac{13}{24}+\beta-\frac\tau6.
\]
Saving requires
\[
\tau>\frac52\beta-\frac78,\qquad
\tau>6\beta-\frac{11}{4},
\]
and both again lie above `m_+` on the entire strip.

### Baker Theorem 1
Even granting its individual-modulus hypothesis on the primitive squarefree modulus, the total M2 baseline is `N^{1/2+beta}` and the source saves at most `P^{delta^4/2000}` with `delta<=1/24`. This cannot approach the required fixed power `N^{beta-1/2}`, where `beta-1/2>1/14`.

## Bettin–Chandee and non-generic coefficients

Keeping the full semiprime-supported inverse variable does not alter the Route125 BC powers
\[
E_{BC,1}=\frac12+\frac{19}{20}\beta,
\qquad
E_{BC,2}=\frac7{16}+\beta.
\]
Both exceed `1` in M2. Restriction to primes/semiprimes improves coefficient norms only by logarithmic-density factors, not by a fixed `N`-power, so the published BC exponent region does not expand.

A one-prime BC orientation is not literal because the phase multiplier contains the inverse of the other prime times `r` modulo the varying modulus; the theorem parameter would therefore depend on the modulus.

## Additive reciprocity / bilinear-Kloosterman check

Reciprocity transforms the primitive phase schematically as
\[
e_q(Kh\bar u)
=e_u(-Kh\bar q)e(Kh/(qu)),
\]
with
\[
Q=N^{1/2},\qquad U=N^\beta,\qquad H=N^{\beta-1/2},\qquad QH=U.
\]
This moves the inverse onto `q` but leaves the arithmetic `mu(q)` coefficient. There is no legal smooth completion in `q` that directly produces the complete Kloosterman sums required by current bilinear Kloosterman-sum theorems.

As a current-source check, Pascadi 2026 (*Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, GAFA, 21 Aug 2026) gives strong bounds for genuine complete Kloosterman-sum bilinear forms, including a `c^{-1/12}` balanced-semiprime case. It is **not** a theorem attachment here. Even a hypothetical completion would produce a natural dual frequency only
\[
H=U^{1-1/(2\beta)},
\]
with exponent between `1/8` and `1/7`, far shorter than the balanced `U^{5/12+epsilon}` scale highlighted in that theorem's semiprime example.

## Exact second selector

M2 has exactly two middle primes. Therefore on squarefree support
\[
\boxed{\kappa(p_1p_2r)=4\kappa(r).}
\]
Equivalently, over the two **ordered** middle-prime pairs,
\[
\boxed{
\kappa(u)1_{M2}
=2\sum_{(p_1,p_2)\ {m ordered\ middle\ pair\ of}\ u}
\kappa\!\left(\frac{u}{p_1p_2}\right).
}
\]
This is an exact pair-selector lemma with no `omega(u)` multiplicity loss. Its residual coefficient is independent of the two selected outer primes and is bounded by `N^{o(1)}`.

It is algebraically useful, but analytically it lands exactly in the direct two-prime FS ledger above, whose best exponent is `>=1`. Moreover the residual-free semiprime cell has `r=1`, so a third selector based on a factor of `r` cannot remove the universal obstruction.

## Diagonal and endpoint ledger

Primitive M2 requires `p_1\ne p_2`. If theorem-facing enlargement introduces the artificial diagonal `p_1=p_2=p`, subtract it. Since `2tau+rho=beta`, its trivial restored size is
\[
N^{1/2+\tau+\rho+o(1)}
=N^{1/2+\beta-\tau+o(1)}.
\]
Using `tau>=m_-=2-3beta`,
\[
1/2+\beta-\tau\le4\beta-3/2<5/6.
\]
So the repeated-prime diagonal is uniformly power-small and is not the obstruction.

Endpoints remain explicit collars:
- `beta=4/7`: `m_-=m_+=2/7`, `rho_*=0`; the best two-prime FS power is exactly `N^{1+o(1)}`.
- `beta=7/12`: `m_-=1/4`, `m_+=1/3`, `rho_*=1/12`; this is the next global Route162 transition and is excluded from the open theorem.
- `tau=m_+`: direct two-prime FS has exponent exactly `1`.
- `tau=m_-`: inherited Route153 equality line; no fixed-margin theorem is promoted there.

## First remaining collar / reusable target

There are two complementary notions of the remaining obstruction.

**Robust interior core:**
\[
\boxed{
M2^{\rm semi}:\quad r=1,\quad
p_1,p_2\asymp N^{\beta/2},\quad p_1\ne p_2.
}
\]
It exists for every `4/7<beta<7/12`, survives all audited residual-based decompositions, and the best direct FS deficit is
\[
\boxed{
\Delta_{\rm semi}(\beta)=\frac{7\beta-4}{8}.
}
\]
As `beta\uparrow7/12`, this tends to `1/96`.

**Worst direct-FS M2 corner:**
\[
(\tau_1,\tau_2,\rho)=(m_-,m_-,\rho_*),
\]
with deficit
\[
\boxed{
\Delta_{M2}(\beta)=\frac{7\beta-4}{4},
}
\]
tending to `1/48` at the top endpoint.

A future whole-M2 theorem therefore needs genuine **two-prime reciprocal bilinear cancellation with a varying modulus family at fixed adversarial target**, not merely an additional estimate for the short residual. At minimum it must beat the balanced-semiprime deficit above; a direct-FS replacement covering the full M2 polytope would need to recover up to the larger `Delta_M2` deficit.

## Goldbach

G406 proves an exact pair-selector lemma and a negative exponent audit for the listed published theorem interfaces. It does **not** prove that no future theorem can control M2, nor does it delete M2 or H5.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
