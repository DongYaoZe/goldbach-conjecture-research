# G388 TRACE — blind nonprimitive descent audit for direct FS Lemma-2.4 collar

Date: 2026-08-30
Durable child: `goldbach-g388-260830`
Logical session: `s_170ab940f7a352963315a472`

## 0. Blindness fence

Task requires: **do not read G383 before provisional derivation**. I have not read `outputs/G383/RESULT.md` or `TRACE.md` before the provisional derivation below.

Primary/project inputs read before the fence is lifted:

- `00_RESEARCH_PROTOCOL.md`.
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`.
- `synthesis/PARENT_ROUTE_139_kappa_prime_peel_Baker_component_candidate.md`.
- `synthesis/PARENT_ROUTE_143_Fouvry_Shparlinski_giant_prime_peel_candidate.md`.
- Fouvry–Shparlinski, *A ternary quadratic form over primes* (2011), cached primary text `outputs/G362/sources/fouvry_shparlinski_2011.txt`, especially Lemmas 2.3 and 2.4.
- Task packets G379–G382/G384–G385 were inspected only for interface context; no sibling result was used in the derivation.

Goldbach is OPEN throughout.

## 1. Exact source statements used

FS Lemma 2.3 gives, for `K,Q>=1`,

\[
\sum_{q\sim Q}J_K(q)\ll (K^2Q+K^4)K^{o(1)}.
\]

FS Lemma 2.4 treats the double reciprocal sum `S(a,q,gamma,L,M,(M_l))`, with primitive numerator `(a,q)=1`, one fixed bounded inner coefficient sequence, variable upper cutoffs `M_l`, and the hard source constraints

\[
L,M\le q.
\]

Its three alternatives are

\[
S\ll \|\gamma\|_\infty q^{o(1)}\min\{T_1,T_2,T_3\},
\]

\[
T_1=q^{1/8}L^{1/2}M^{1/2}J_L(q)^{1/8}J_M(q)^{1/8},
\]
\[
T_2=q^{1/4}L^{3/4}J_M(q)^{1/4},
\qquad
T_3=q^{1/4}M^{3/4}J_L(q)^{1/4}.
\]

The exact G388 question concerns the direct Section-2 signed-residual use with physical lengths

\[
P=N^\tau,\qquad R=N^{\beta-\tau},
\]

after nonprimitive phase descent.

## 2. Route125/139 nonprimitive phase descent

In the primitive squarefree peeled-prime layer, after the Route125 gcd extraction and Route139 peel, the nonzero Poisson phase is of the form

\[
e_q(K\overline{pr}),
\]

with original modulus scale `q~N^{1/2}` at `A=N^{1/2}`. Let

\[
D=(K,q)=N^{\lambda+o(1)},\qquad q'=q/D=N^{s+o(1)},\qquad s=\frac12-\lambda.
\]

Because `D` is the **exact** gcd,

\[
(K/D,q')=1,
\]

and, since `(pr,q)=1`, the phase descends exactly to

\[
e_{q'}((K/D)\overline{pr}).
\]

Nothing in this algebra rescales `p` or `r`: their physical lengths remain `P=N^tau`, `R=N^{beta-tau}`.

For a fixed exact `D`, `q=Dq'` gives an injective conversion of the original dyadic q-family into a restricted dyadic q'-family of length `Q'=N^s`. Enlarging the restricted q'-family to all `q'~Q'` is an upper bound, with no factor `D`.

The material Fourier frequency length is still the Route125 length determined **before** phase descent. The Fourier prefactor is likewise the original Poisson prefactor. Their product cancels at power scale exactly as in Route125/139. Partitioning frequencies by the exact gcd `D=(K,q)` costs only divisor-function / dyadic `N^{o(1)}` multiplicity; there is no `N^lambda` frequency-restoration factor.

Thus the provisional normalization has no additional `D` power beyond replacing `Q=N^{1/2}` by

\[
Q'=N^{1/2-\lambda}.
\]

## 3. Blind derivation of the two direct FS averaged bounds

Put

\[
L=P=N^\tau,\qquad M=R=N^{\beta-\tau},\qquad Q'=N^s.
\]

### 3.1 `T_3` orientation

From Lemma 2.4,

\[
T_3=q'^{1/4}R^{3/4}J_P(q')^{1/4}.
\]

Summing over `q'~Q'`, Hölder and Lemma 2.3 give

\[
\sum_{q'\sim Q'}T_3
\ll
Q'R^{3/4}(P^2(Q'+P^2))^{1/4}N^{o(1)}.
\]

Using `(X+Y)^{1/4}<=X^{1/4}+Y^{1/4}`,

\[
\boxed{
B_3\ll N^{o(1)}\left(Q'^{5/4}R^{3/4}P^{1/2}+Q'R^{3/4}P\right).
}
\]

The two exponents are

\[
E_{31}=\frac54s+\frac34(\beta-\tau)+\frac12\tau
=\frac54s+\frac34\beta-\frac14\tau,
\]

\[
E_{32}=s+\frac34(\beta-\tau)+\tau
=s+\frac34\beta+\frac14\tau.
\]

Requiring each `<1` gives

\[
\tau>5s+3\beta-4,
\qquad
\tau<4-4s-3\beta.
\]

Substituting `s=1/2-lambda`,

\[
\boxed{3\beta-\frac32-5\lambda<\tau<2+4\lambda-3\beta.}
\]

This is exactly the parent's first candidate pair.

### 3.2 `T_2` orientation

Similarly,

\[
T_2=q'^{1/4}P^{3/4}J_R(q')^{1/4}
\]

gives

\[
\boxed{
B_2\ll N^{o(1)}\left(Q'^{5/4}P^{3/4}R^{1/2}+Q'P^{3/4}R\right).
}
\]

The exponents are

\[
E_{21}=\frac54s+\frac34\tau+\frac12(\beta-\tau)
=\frac54s+\frac12\beta+\frac14\tau,
\]

\[
E_{22}=s+\frac34\tau+(\beta-\tau)
=s+\beta-\frac14\tau.
\]

Requiring each `<1` gives

\[
\tau<4-5s-2\beta,
\qquad
\tau>4s+4\beta-4.
\]

Thus

\[
\boxed{4\beta-2-4\lambda<\tau<\frac32+5\lambda-2\beta,}
\]

exactly the parent's second candidate pair.

### 3.3 Source length constraints

Lemma 2.4 additionally requires

\[
P,R\le Q'.
\]

At exponent level,

\[
\boxed{\tau\le \frac12-\lambda,\qquad \beta-\tau\le\frac12-\lambda.}
\]

Equivalently

\[
\boxed{\beta-\frac12+\lambda\le\tau\le\frac12-\lambda.}
\]

These are genuine source constraints and cannot be traded for the four power inequalities.

## 4. Benchmark `(beta,tau)=(10/19,1/4)` — provisional

Set

\[
\beta=\frac{10}{19},\qquad \tau=\frac14.
\]

All four candidate power inequalities are strict for every `lambda>=0`:

- first lower endpoint: `3/38-5lambda < 1/4`;
- first upper endpoint: `1/4 < 8/19+4lambda`;
- second lower endpoint: `2/19-4lambda < 1/4`;
- second upper endpoint: `1/4 < 17/38+5lambda`.

The direct FS collar is therefore limited only by source lengths. Since

\[
\beta-\tau=\frac{21}{76},
\]

`R<=Q'` requires

\[
\lambda\le \frac12-\frac{21}{76}=\frac{17}{76},
\]

while `P<=Q'` requires `lambda<=1/4`. Hence direct Lemma 2.4 covers provisionally

\[
\boxed{0\le\lambda\le\frac{17}{76}}
\]

(at fixed-margin use, stay away from the length boundary if needed).

## 5. Provisional descended Baker + Route143 continuation

For descended Baker at `Q'=N^s`, restoring the physical residual length `R=N^{beta-tau}` gives

\[
E_{B,1}=\frac{11}{10}s+\frac45\tau+(\beta-\tau)
=\beta+\frac{11}{10}s-\frac15\tau,
\]

\[
E_{B,2}=s+\frac{11}{12}\tau+(\beta-\tau)
=\beta+s-\frac1{12}\tau.
\]

Baker requires

\[
Q'^{1/2}\le P\le Q'.
\]

At the benchmark these source conditions are `0<=lambda<=1/4`; the first power inequality is binding and gives

\[
\lambda>\frac{5}{209},
\]

while the second only requires `lambda>5/912`. Thus descended Baker covers

\[
\boxed{5/209<\lambda\le1/4.}
\]

For Route143 / FS Theorem 3.3 on the giant side `P>=Q'`, the source range `P<=Q'^{3/2}` gives at the benchmark

\[
\frac14\le\lambda\le\frac13.
\]

The descended exponents

\[
E_{F,1}=\frac{13}{10}s+\frac35\tau+(\beta-\tau),
\qquad
E_{F,2}=\frac{13}{12}s+\frac56\tau+(\beta-\tau)
\]

are already `<1` throughout that interval.

For `lambda>1/3`, `P>Q'^{3/2}`. The Route143 too-giant direct summation costs at most

\[
Q'P\,R < P^{5/3}R,
\]

hence benchmark exponent

\[
\beta+\frac23\tau=\frac{10}{19}+\frac16=\frac{79}{114}<1.
\]

So provisionally the legal union is:

- direct FS Lemma 2.4: `0<=lambda<=17/76`;
- descended Baker: `5/209<lambda<=1/4`;
- Route143 Theorem 3.3: `1/4<=lambda<=1/3`;
- Route143 too-giant direct branch: `1/3<lambda<=1/2`.

These overlap and cover every possible exact descent exponent

\[
\boxed{0\le\lambda\le1/2}
\]

for the benchmark component, **provided the direct FS signed-residual weight interface is legal** and provided no hidden `D` factor appears. That theorem-interface legality is the next audit step.

## 6. Provisional verdict before reading G383

1. The four parent candidate inequalities are algebraically correct consequences of FS Lemmas 2.3–2.4 after replacing the modulus scale by `Q'=N^(1/2-lambda)`.
2. The source constraints `P,R<=Q'` must be imposed separately.
3. Exact phase descent, fixed-D q-family conversion, material-frequency multiplicity, and Poisson normalization do **not** introduce an additional positive power of `D` in this provisional ledger.
4. At `(beta,tau)=(10/19,1/4)`, the direct FS collar reaches `lambda<=17/76`; descended Baker and Route143 overlap it and provisionally cover all larger lambda through `1/2`.
5. The remaining question is the exact FS Lemma-2.4 coefficient/outer-prime interface after descent. No anatomy/whole-strip conclusion is made.

## 7. Post-blind source/interface audit

After the provisional derivation above was durably written, I attempted to read G383 as the requested adversarial sibling comparison. `outputs/G383/RESULT.md` and `TRACE.md` do not yet exist (only its `_tmp/` directory exists), so no G383 conclusion was available to import or compare.

I then checked the current parent Routes148/149/151 and the already-completed primitive G377 only **after** the blind fence was satisfied. They agree with the algebra above. More importantly, I independently re-opened the cached primary PDF with PyMuPDF. The printed Lemma 2.4 sum is exactly of the form

\[
S(a,q,\gamma,L,M,(M_\ell))
=
\sum_{\ell\le L,(\ell,q)=1}
\left|
\sum_{m\le M_\ell,(m,q)=1}
\gamma_m e_q(a\overline{\ell m})
\right|.
\]

Thus the outer absolute value is **inside the outer `ell` sum**. This makes the prime enlargement legal: after the signed residual `r`-sum is formed, one may bound the outer prime subset by all integers `ell` without inventing an outer coefficient sequence. The residual coefficient `gamma_r=kappa(r)` (times the already-certified smooth/Mellin mode) remains inside the inner sum before the decisive absolute value.

The two asymmetric Lemma-2.4 branches are alternative valid bounds for the same source quantity. Therefore the strongest direct Section-2 region is the **union**

\[
I_3(\beta,\lambda)
=
\left(3\beta-\frac32-5\lambda,\ 2+4\lambda-3\beta\right),
\]

\[
I_2(\beta,\lambda)
=
\left(4\beta-2-4\lambda,\ \frac32+5\lambda-2\beta\right),
\]

intersected with the source-length strip

\[
\beta-\frac12+\lambda<\tau<\frac12-\lambda
\]

for clean fixed-margin dyadic use. Requiring both interval pairs simultaneously is sufficient but unnecessarily restrictive.

## 8. Exact no-extra-D ledger

### 8.1 Phase descent

For each fixed outer Route125/139 block and material frequency `j`, write the phase numerator as `K_j`. All factors absorbed into `K_j` are invertible modulo the theorem modulus, so

\[
D=(K_j,q)
\]

is independent of the reciprocal variables `p,r`. With `q=Dq'`,

\[
e_q(K_j\overline{pr})
=
e_{q'}((K_j/D)\overline{pr}),
\qquad (K_j/D,q')=1.
\]

No amplitude factor is created. `descent_check.py` also finite-checks this exact phase identity for many composite moduli.

### 8.2 q-family conversion

For a fixed `j` and exact `D`, the map

\[
q\mapsto q'=q/D
\]

is injective. The source average may enlarge the resulting restricted family to all `q'~Q/D`. This **shrinks** the modulus-family cardinality by `D`, rather than requiring a restoring factor `D`.

Although `D` is not globally fixed as `j,q` vary, for fixed `j` it must divide `K_j`. Hence the number of exact gcd values is

\[
\tau(K_j)=N^{o(1)}
\]

uniformly over the material frequencies. One must sum over divisors of `K_j`, not over all integers `D` in a dyadic interval. This is the key reason no `N^lambda` family-multiplicity factor appears.

The extra restriction `(pr,D)=1` coming from the original inverse modulo `q=Dq'` factorizes as `(p,D)=(r,D)=1`; it is an outer/inner support restriction and cannot enlarge the source sum.

### 8.3 Material-frequency multiplicity

Before phase descent, Poisson in the smooth `f` variable gives

\[
\frac{F}{q}\sum_h \widehat W(hF/q)e_q(K_h\overline{pr}),
\]

with

\[
F\asymp N/M,\qquad q\asymp A,\qquad
H\asymp q/F\asymp AM/N.
\]

Thus

\[
(F/q)H\asymp1.
\]

Descent to `q'` is performed **after** this Poisson formula. It is incorrect to replace the Fourier prefactor by `F/q'` or the material frequency length by `q'/F`. The Fourier transform still has argument `hF/(Dq')=hF/q`; only the additive phase is algebraically reduced. Therefore the original prefactor and original number of material frequencies continue to cancel.

For a fixed dyadic lambda layer,

\[
\frac1H\sum_{j\ll H}\sum_{D\mid K_j,\ D\asymp N^\lambda}(\cdots)
\]

costs only `N^{o(1)}` beyond one FS q'-average.

### 8.4 Poisson/smooth weights

A bounded q-dependent Fourier factor or smooth dyadic q-weight becomes a bounded smooth function of `q'/Q'` after `q=Dq'`; normalized derivatives remain `N^{o(1)}`. It may be discarded after the q-level absolute value or handled by partial summation. No positive D power enters.

The Route125 smooth/tensor separation leaves the inner signed coefficient as `kappa(r)` times bounded Mellin modes. The gcd classification depends on `j,q` but not on the outer peeled prime `p` or residual `r`, so descent does not introduce a forbidden outer-p dependence into the inner coefficient. Lemma 2.4 is uniform in its coefficient sup norm, so harmless j-dependent separated modes are also permitted one frequency at a time.

### 8.5 Fixed-N quantifier

`K_j` contains the fixed adversarial target `N` and the material frequency. The exact-gcd divisor count `tau(K_j)=N^{o(1)}` is pointwise in this fixed N. No target average is used. Once divided by the exact gcd, the source maximum over primitive numerators applies literally.

**Conclusion of the D audit:** there is no hidden positive power `D^c` from phase descent, q-family conversion, material-frequency restoration, or Poisson normalization.

## 9. A stronger trivial-descended bound

The absence of a restoring D factor has an immediate consequence that is stronger than needed for the benchmark. After exact descent, even absolute summation of the q',p,r family costs

\[
Q'PR\,N^{o(1)}
=N^{1/2-\lambda+\beta+o(1)}.
\]

Therefore every fixed-margin layer with

\[
\boxed{\lambda>\beta-\frac12}
\]

is already power-saving by trivial counting for this single tagged component.

At the benchmark `beta=10/19`, this means

\[
\boxed{\lambda>1/38}
\]

is trivial after descent. Since the direct FS Section-2 bound covers the small-lambda end up to `lambda<17/76`, the two mechanisms alone overlap enormously and already cover the entire gcd line. Descended Baker and Route143 are therefore not logically needed for the benchmark closure, but the task requested their legal combination, checked next.

## 10. Descended Baker and Route143 — exact benchmark combination

Baker 2012 Theorem 2 was independently checked in the primary source:

\[
\sum_{q'\sim Q'}\max_{(a,q')=1}|S_{q'}(a;P)|
\ll
(Q'^{11/10}P^{4/5}+Q'P^{11/12})Q'^{o(1)},
\]

for

\[
Q'^{1/2}\le P\le2Q'.
\]

After restoring the residual r-family absolutely,

\[
E_{B,1}=\beta+\frac{11}{10}s-\frac15\tau,
\qquad
E_{B,2}=\beta+s-\frac1{12}\tau.
\]

For `(beta,tau)=(10/19,1/4)`, the two power thresholds are

\[
\lambda>\frac5{209},
\qquad
\lambda>\frac5{912},
\]

so the binding condition is

\[
\boxed{\lambda>5/209.}
\]

The source prime window is valid through `lambda<=1/4`. Hence descended Baker covers

\[
\boxed{5/209<\lambda\le1/4.}
\]

with fixed power margin away from `5/209`.

FS Theorem 3.3 was also independently rechecked in the primary source:

\[
\sum_{q'\sim Q'}\max_{(a,q')=1}|S_{q'}(a;P)|
\ll
(Q'^{13/10}P^{3/5}+Q'^{13/12}P^{5/6})Q'^{o(1)},
\]

uniformly for `1<=P<=Q'^(3/2)`. On the Route143 giant side `P>=Q'`, the benchmark source range is

\[
\boxed{1/4\le\lambda\le1/3.}
\]

and both restored exponents are comfortably `<1` there.

For `lambda>1/3`, the prime length is beyond `Q'^(3/2)`. The direct q'×p×r count is already

\[
Q'PR=N^{s+\beta}=N^{1/2-\lambda+10/19},
\]

whose worst value at `lambda=1/3` is

\[
\frac16+\frac{10}{19}=\frac{79}{114}<1.
\]

This is the same power scale as Route143's stated too-giant estimate `P^(5/3)R` at the crossover, and improves as lambda increases.

Thus the requested theorem-based benchmark ledger is:

- direct FS: `0<=lambda<17/76` (clean fixed-margin source-length form);
- descended Baker: `5/209<lambda<=1/4`;
- Route143 Theorem 3.3: `1/4<=lambda<=1/3`;
- too-giant/trivial: `lambda>1/3`.

There are large overlaps and **no lambda gap**. Moreover, direct FS plus the trivial-descended bound already suffice because `1/38<17/76`.

## 11. Final audit classification

The G388 conclusion is **positive for the nonprimitive descent transfer**:

- the parent's lambda-shifted Section-2 exponents are correct;
- the literal source lengths are the only new direct-FS obstruction;
- no hidden positive D power occurs in the four audited restoration locations;
- at `(10/19,1/4)` the full exact phase-gcd line of this single primitive-squarefree tagged peel is power-saving after combining the legal mechanisms above.

This is a **component statement only**. It does not delete the whole kappa anatomy, squarepart/u=1 layers, nonrecombined prime-divisor components, or the full H5 strip. It also does not promote any endpoint equality to a fixed-margin theorem unless another overlapping mechanism covers it.

Goldbach remains OPEN.
