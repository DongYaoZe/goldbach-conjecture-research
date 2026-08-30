# G293 RESULT — pivotal-prime dispersion reaches a genuine modulus family, but current FI/BDH/large-sieve theorems do not attach

Date: 2026-08-30
Status: **PROVED EXACT BOUNDARY TRANSFORM + PRIMARY-SOURCE THEOREM-INTERFACE NO-MATCH.** Goldbach remains **OPEN**.

## Executive conclusion

Route123's derivative boundary can be sharpened substantially.  The apparent `d,k` averaging is not independent: before any inequality,

\[
\sum_{dk=n}\mu(d)\log k=\Lambda(n),
\]

so

\[
\boxed{\mathcal B_1(N)=\sum_{y<N}D_R(y)\Lambda(N-y).}
\tag{1}
\]

The boundary coefficient has the exact **pivotal-prime expansion**

\[
\boxed{
D_R(y)=
\sum_{\substack{p^e t v=y\\
p\le R,\ e\ge1\\
t\le R<pt,\ t\ {\rm squarefree},\ P^+(t)\le R,\ (p,t)=1\\
P^-(v)>R}}
\mu(t)\mu(v)\log p .
}
\tag{2}
\]

Thus the pivot is a termwise prime `p` such that removing `p` from the small-prime radical crosses the threshold.  It need not be unique for a given squarefree `y`.

Substitution gives

\[
\boxed{
\mathcal B_1(N)=
\sum_{p\le R}\log p
\sum_{\substack{t\le R<pt\\t\ {\rm sqfree},\ P^+(t)\le R,(p,t)=1}}
\mu(t)
\sum_{e\ge1}
\sum_{\substack{P^-(v)>R\\p^e t v<N}}
\mu(v)\Lambda(N-p^e t v).
}
\tag{3}
\]

This is the exact object on which dispersion should be tested.

## 1. What happens to the proposed p/d/k averages

Let `a=p^e t`.  In the unreassembled coordinates the equation is

\[
dk+av=N.
\]

With `g=(a,d)`, solutions require `g|N`; after division,

\[
k\equiv (N/g)\,(d/g)^{-1}\pmod{a/g}.
\tag{4}
\]

So a genuine residue family does appear.  But the progression coefficient is

\[
\mu\!\left(\frac{N/g-(d/g)k}{a/g}\right)
1_{P^-((N/g-(d/g)k)/(a/g))>R},
\]

which depends on the modulus/residue parameters.  Hence neither `d` nor `k` supplies a fixed coefficient sequence for ordinary BDH/character-large-sieve input.  The pivot `p` alone does not fix this.

Moreover `pt<=R^2` controls only the radical.  For `e>=2`, the actual modulus `p^e t/(p^e t,d)` can be power-sized.

## 2. If the remaining Möbius sign is opened, the exact modulus weight is D_R again

For `v>1`, use the exact proper-divisor identity

\[
\mu(v)=-\sum_{rs=v,\ s\ge2}\mu(r).
\]

The `v=1` endpoint contributes only

\[
E_R(N)=O(R^2(\log N)^3)=N^{o(1)}=o(N).
\tag{5}
\]

Promote `r` into the modulus `q=p^e t r`.  Since `r` is exactly the R-rough part of `q`, grouping the pivotal representations of its R-smooth part reconstructs `D_R(q)`.  Therefore, exactly,

\[
\boxed{
\mathcal B_1(N)=E_R(N)-
\sum_{q<N/R}D_R(q)
\sum_{\substack{s\ge2,\ P^-(s)>R\\qs<N}}
\Lambda(N-qs).
}
\tag{6}
\]

Also

\[
\boxed{|D_R(q)|\le \log s_R(q)\le2\log R.}
\tag{7}
\]

This is the decisive structural result.  There are two choices:

1. keep the modulus small/R-smooth, but then the Möbius/rough quotient coefficient depends on that modulus;
2. absorb the quotient divisor into the actual modulus, but then `q` ranges to `N/R=N^{1-o(1)}` and the signed modulus coefficient is **the original boundary weight `D_R(q)`**.

The pivot therefore creates a real modulus family, but not a generic theorem-compatible one.

The noncoprime residue layer is harmless: for `(q,N)>1`, `Lambda(N-qs)` can be nonzero only at prime powers supported on the gcd, giving the crude total

\[
\ll (N/R)(\log R)(\log N)^2=o(N).
\tag{8}
\]

Thus theorem comparisons may restrict to `(q,N)=1` without hiding a gcd loss.

The **principal/zero mode is not dropped**.  The inner sum in (6) is a sifted progression (`s` is R-rough), so its principal term is not simply the unsifted `N/phi(q)` term.  No cancellation estimate for the exact signed principal aggregate against `D_R(q)` is proved here.  Any future dispersion theorem must return that main/zero mode and bound it together with the off-zero remainder.

## 3. FI / dispersion mismatch — exact first failure

Primary source: E. Fouvry and H. Iwaniec, *Primes in arithmetic progressions*, Acta Arith. 42 (1983), 197--218, DOI `10.4064/aa-42-2-197-218`, pp.198--199, main theorem (1.1).

Their theorem gives arbitrary-log cancellation for a **well-factorable** modulus weight of level

\[
Q=x^{4/7-\varepsilon},
\]

in a prime-progression sum with a fixed nonzero residue integer `a`; the implied constant is allowed to depend on `a`.

For (6) the common residue is the adversarial Goldbach target `a=N` while `x\asymp N`.  The cited theorem supplies no uniformity for such a growing residue.  This is already the earliest fatal FI quantifier mismatch.  Even ignoring it:

- the inner progression in (6) is sifted by `P^-(s)>R`, not a full prime AP;
- the exact signed modulus coefficient `D_R(q)` has not been placed in FI's well-factorable class;
- the family extends to `q<N/R`, whereas FI reaches only `N^{4/7-\varepsilon}`.

Hence FI dispersion does not yield a positive region for G293 as stated.

## 4. BDH mismatch

Primary source: E. Bombieri, J. B. Friedlander, H. Iwaniec, *Primes in arithmetic progressions to large moduli*, Acta Math. 156 (1986), 203--251, DOI `10.1007/BF02399204`, Theorem 0(a), p.212 (with the primitive/imprimitive conductor reduction on pp.212--213).

The theorem is a positive quadratic mean over `q` and **all coprime residues** for one fixed coefficient sequence `(beta_n)` satisfying their Siegel--Walfisz hypothesis (A2), with `Q<=N(log N)^(-B)`.

Equation (6) fails the fixed-sequence hypothesis in either natural orientation:

- prime variable `n=N-qs`: the factor `1_{P^-((N-n)/q)>R}` depends on `q`;
- quotient variable `s`: the coefficient `Lambda(N-qs)` depends on `q`.

Opening the restriction until a fixed sequence is obtained merely inserts further divisors into the modulus while leaving the signed boundary/Möbius coefficient outside.  Applying positive Cauchy/BDH at that point discards the very cross-modulus signs under investigation.  Therefore Theorem 0(a) is not a legal closure mechanism for (6).

## 5. Large-sieve mismatch and exponent ledger

Fouvry--Iwaniec 1983, p.198, records the primitive-character large sieve

\[
\sum_{q\le Q}\sum_{\chi\bmod q}^{*}
\left|\sum_{n\le H}a_n\chi(n)\right|^2
\ll(Q^2+H)\sum_{n\le H}|a_n|^2.
\tag{9}
\]

It requires one coefficient sequence independent of `q`.  The raw boundary progression fails that requirement as above.  If one first opens variables until a fixed prime sequence is exposed, a positive application squares away `D_R(q)`.

Writing an actual modulus as `q=N^{\rho+o(1)}` and the prime-variable length as `H\asymp N`, the generic quadratic constant changes at

\[
\rho=1/2.
\]

The pivotal factors are only `N^{o(1)}` and do not move that exponent.  FI's special dispersion can in principle pass the root to `4/7`, but its fixed-residue/well-factorable/full-AP hypotheses fail here, while (6) still contains moduli all the way to `rho=1-o(1)`.

## 6. Route126 q=1 / b=2 guardrail

The derivative boundary itself has no literal q=1 atom: `D_R(1)=0`.  Thus this RESULT does **not** invoke the q=1 no-go as a substitute for analysis.

Conversely, it also does not claim that an ordinary positive q- or b-localized second moment solves the parent Route118/117 core.  Such a localization-stable theorem would again isolate q=1 or b=2 and is exactly what Route126 forbids.  The only potentially weaker route is a theorem for the **one special signed boundary aggregate** (6), preserving `D_R(q)` through dispersion.

## 7. Reusable new lemma and finite exact check

**Pivotal-prime boundary lemma.**  Equation (2) holds coefficientwise for every integer cutoff `R>=2` and every `y>=1` (with the obvious interpretation of R-smooth/R-rough factors).  In particular, every nonzero term has `t<=R<pt<=R^2`, and only the distinguished threshold-crossing prime contributes that term.

`outputs/G293/check_pivotal_identity.py` verifies the identity using formal `log p` coefficients (no floating point) for all `2<=R<=13`, `y<=3000`, and verifies `(mu*log)=Lambda` through 5000.  Final output:

```
OK: pivotal identity checked on 36000 (R,y) pairs; mu*log=Lambda checked through 5000; T7 grouped identity checked on 819 (R,N) pairs.
```

The checker originally falsified an incorrect draft missing `t<=R` at `(R,y)=(6,30)`; the corrected statement above is the one that passes.

## 8. Earliest precise theorem mismatch / next theorem target

The negative conclusion can be frozen precisely:

\[
\boxed{\text{Current dispersion inputs fail at the coefficient/quantifier interface, not merely at a numerical exponent.}}
\]

A sufficient genuinely new theorem would need to control, for **every fixed even N**, the single non-local signed family

\[
\sum_{q<N/R}D_R(q)
\sum_{\substack{s>1,\ P^-(s)>R\\qs<N}}\Lambda(N-qs)
\]

including its principal/zero mode, while retaining the signs of `D_R(q)` through the dispersion step.  It must not require ordinary q-localization stability and must allow the residue `N` uniformly as N grows.  No audited FI/BDH/classical-large-sieve theorem has these hypotheses.

So G293 provides a sharper exact coordinate and a theorem-interface obstruction, **not** an estimate `B_1(N)=o(N)`.  Goldbach remains OPEN.
