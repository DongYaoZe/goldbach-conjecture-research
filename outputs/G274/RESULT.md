# G274 RESULT — Bilinear forms with arithmetic coefficients attack

## Verdict

**NEGATIVE / theorem-interface no-go, with an exact partial reduction and a concrete sufficient replacement theorem.**

I found no published BFI/Fouvry–Iwaniec-style theorem that legally gives the required

```text
o(N/log N)
```

bound for the fixed-even-`N` survivor from Routes 111/117/121.

The closest direct result is Fouvry–Radziwill, Corollary 1.3, which genuinely gives beyond-square-root average distribution of `mu` in arithmetic progressions.  It still fails G274 in two independent ways: the theorem uses one fixed *small* residue `a` for the whole modulus average, whereas the affine equality supplies `N (mod q)`, and its error is only `x/(log x)^(1-epsilon)`, already too large for the target `o(N/log N)`.

A useful exact simplification does survive.  With

```text
Q_a = N^(1/2) (log N)^(-B_a),
Q_q = N^(1/2) (log N)^(-B_q),
```

the Route-117 post-Type-I survivor may be written

```text
S_surv(N)
 = - sum_{b,d,m>=2;
          dm>Q_a, bd>Q_q, bdm<N-R}
       (log b) mu(d) mu(N-bdm).                    (1)
```

On the whole subrange `m>Q_a`, the divisor factors collapse exactly:

```text
sum_{d|q} mu(d) log(q/d) = Lambda(q),
```

so

```text
S_>(N)
 = - sum_{m>Q_a} sum_{q>Q_q; qm<N-R}
       Lambda(q) mu(N-qm).                         (2)
```

Thus even the cleanest large-`m` piece is a **fixed-target prime–Möbius affine correlation**, with `Lambda` on the slope variable.  This is not the prime-in-AP object estimated by BFI/FI/Maynard.

For `m<=Q_a`, the exact coefficient is instead

```text
C_q(m) = sum_{d|q; d>Q_a/m} mu(d) log(q/d),
```

and

```text
S_<=(N)
 = - sum_{m<=Q_a} sum_{q>Q_q; qm<N-R}
       C_q(m) mu(N-qm).                            (3)
```

Here the modulus weight itself depends on the quotient `m`, so it cannot be fed into a theorem whose modulus coefficients are fixed independently of the AP summation variable.

## Averaging source

The actual averaging variable available from the parent reduction is the **slope/modulus**

```text
q=bd
```

(or its factors `b,d`).  Equivalently, after `y=N-qm`, the Möbius value lies in

```text
y == N (mod q).
```

There is **no average over the Goldbach target `N`**.  The task remains pointwise in the prescribed even integer `N`.

This is why the BFI/FI family is tempting: those theorems also gain cancellation by averaging moduli.  But their averaged modulus controls a discrepancy of an arithmetic function or multiplicative convolution whose coefficients are independent of that modulus.  In (1)–(3), the second sign is tied to the affine complement `N-qm`; in (3) even the modulus weight is quotient-dependent.

## Fixed-N audit

### 1. Direct Möbius-in-AP theorem: very close, still illegal and too weak

Fouvry–Radziwill Corollary 1.3 applies to `g=mu`: on primes, `g(p)=-1`, so the prime-supported sequence in its hypothesis is Siegel–Walfisz.  It gives, for

```text
Q <= x^(17/33-epsilon),
1 <= |a| <= x/12,
```

an average over `q~Q` of the absolute Möbius AP discrepancy bounded by

```text
x/(log x)^(1-epsilon).                             (4)
```

For G274, in a dyadic block `y~x<=N`, the literal fixed representative would be `a=N`.  Then `|a|<=x/12` fails.  Replacing `N` by the least residue `a_q=N mod q` makes the residue vary with `q`, which is not the theorem's statement.  Also (4) is larger than `x/log x` by `(log x)^epsilon`, so even a hypothetical residue match would not reach `o(N/log N)`.

Granville–Shao Theorem 1.8 has the same two defects more starkly: it requires one fixed `1<=|a|<<Q`, reaches `Q<=x^(20/39-delta)`, and gives only `x/(log x)^(1-epsilon)`.  Their Theorem 1.9 restores arbitrary logarithmic saving only for functions supported on `x^epsilon`-smooth integers; neither the full Möbius function nor the selector `nu_R` has that support condition.

### 2. Fixed-residue BFI is not the missing theorem

BFI Theorem 8 (Acta Math. 156 (1986), p.208) controls

```text
psi(x;q1 q2,a) - x/phi(q1 q2)
```

averaged over two modulus factors with divisor-bounded factor weights, under the exact exponent constraints

```text
theta_1<1/3, theta_2<1/5,
5 theta_1+2 theta_2<2,
theta_1+theta_2<29/56.
```

The residue `a` is fixed and reduced.  The prime variable is the **AP value**.  In (2), by contrast, the prime weight `Lambda(q)` is on the **slope/modulus**, and the AP value carries `mu(N-qm)`.  Swapping those roles is not a relabelling of BFI's theorem.

BFI themselves emphasize on p.207 that beyond `x^(1/2)` the residue becomes essentially fixed and that the estimate with arbitrary modulus weights is unavailable; the allowed weights depend on the bilinear length ranges.

### 3. Uniform-residue prime theorems remove the wrong obstruction

Maynard's 2025 *Primes in arithmetic progressions to large moduli III* gives strong uniformity in residue classes for primes and suitable factorable moduli.  This shows that “the residue depends on `q`” is not by itself an eternal obstruction in prime AP problems.

But Maynard's Type-II architecture is still a multiplicative congruence with independent coefficients,

```text
n m == a_{q,r} (mod q r),
```

whereas G274 contains the affine complement `mu(N-qm)`.  No choice of fixed independent coefficient sequences turns (2) or (3) into Maynard's published Type-II input.

### 4. All-residue multiplicative-function variance is quantitatively insufficient

Klurman–Mangerel–Teravainen Theorem 1.4 gives, for almost all typical `q<=Q<=x/10`, an all-reduced-residue variance bound of natural size

```text
sum_a^* |S_f(x;q,a)-character_main|^2
   << epsilon phi(q) (x/q)^2.                     (5)
```

Even if one grants away the character main term and exceptional moduli, (5) implies for an arbitrarily selected residue `a_q`

```text
|S_f(x;q,a_q)|^2 << epsilon x^2/q.
```

Summing `q~Q` with weights `|w_q|<=log x` and applying Cauchy costs

```text
<< x (log x) sqrt(epsilon Q).                     (6)
```

To make (6) `o(x/log x)` one would need

```text
epsilon Q (log x)^4 = o(1),
```

whereas the theorem requires `epsilon >= (log(x/Q))^(-1/200)`.  Thus the available all-residue variance scale cannot replace the missing fixed-target cancellation.

Coprimality is an additional, secondary issue: the AP theorems are stated for `(a,q)=1`, while `q=bd` may share factors with `N`.  A gcd decomposition can separate this, but it does not repair either the affine two-sign coupling or the quantitative failures above.

## Quantitative ledger

Let `L=log N`.  In the original Route-111 residual, dyadically localize only `b~B` and write

```text
S_b(N) = sum_{Q_a<a<(N-R)/b} mu(a) mu(N-ba),
T_B(N) = sum_{b~B} (log b) S_b(N).
```

The relevant ranges have

```text
2 <= B <= N^(1/2) L^O(1),
length of the a-sum <= N/B,
Q_a = N^(1/2)L^(-B_a).
```

Cauchy has the exact cost

```text
|T_B|^2
 <= (sum_{b~B}(log b)^2) sum_{b~B}|S_b|^2
 << B L^2 M_2(B;N),                               (7)
```

where

```text
M_2(B;N) = sum_{b~B}|S_b(N)|^2.
```

The trivial second moment is

```text
M_2(B;N) <= B (N/B)^2 = N^2/B,                   (8)
```

so (7) gives only `|T_B|<<N L`.

For one dyadic block, a sufficient saving for the final scale is

```text
M_2(B;N) = o(N^2/(B L^4))
        => T_B=o(N/L).                             (9)
```

Since there are `O(L)` dyadic `b`-blocks, the following uniform estimate is a clean closure target:

```text
M_2(B;N) << N^2/(B L^(6+eta))                    (10)
```

for some fixed `eta>0`.  Indeed (7)+(10) give

```text
T_B << N/L^(2+eta/2),
```

and summing `O(L)` blocks gives `O(N/L^(1+eta/2))=o(N/L)`.

Expanding (10) does **not** take termwise absolute values:

```text
M_2(B;N)
 = sum_{b~B} sum_{a1,a2}
     mu(a1)mu(a2)mu(N-ba1)mu(N-ba2),              (11)
```

with the inherited cutoffs.  Thus the concrete missing estimate is a fixed-`N` four-Möbius second moment averaged over the slope `b`.  The diagonal is harmless; the off-diagonal cancellation in (11) is precisely what the audited AP/convolution theorems do not supply.

### Norm / theorem-interface ledger

- BFI Theorem 8: modulus-factor weights are divisor-bounded; arbitrary log saving; prime AP value; fixed reduced `a`; exponent region up to total `theta_1+theta_2<29/56` with further inequalities. **Wrong value/slope roles and wrong affine coefficient.**
- Fouvry–Iwaniec p.136: `q<x^(11/21)`, `z<=x^(1/883)`, arbitrary log saving for a sifted sequence; explicitly bilinear multiplicative-congruence architecture. **Not a two-Möbius affine equality.**
- Granville–Shao Thm.1.8: multiplicative `f`, `Q<=x^(20/39-delta)`, fixed `|a|<<Q`, error `x/L^(1-epsilon)`. **Residue mismatch and too weak.**
- Granville–Shao Thm.1.9: arbitrary `L^{-B}` but only smooth-supported `f`. **Support mismatch.**
- Fouvry–Radziwill Cor.1.1: arbitrary `L^{-A}` for an unbalanced multiplicative convolution with one Siegel–Walfisz factor. **No exact convolution representation of the full affine two-sign survivor in its allowed length ranges.**
- Fouvry–Radziwill Cor.1.3 with `g=mu`: `Q<=x^(17/33-epsilon)`, fixed `|a|<=x/12`, error `x/L^(1-epsilon)`. **Closest direct theorem; fixed-target residue and log-scale failures.**
- Maynard III Thms.1.1–1.2: strong/partial uniform residues and large moduli for primes. **Sequence/interface mismatch: multiplicative AP value vs affine complement.**
- Klurman–Mangerel–Teravainen Thm.1.4: all-residue variance for general multiplicative functions up to `q=o(x)` for almost all moduli. **After selecting one residue per modulus and Cauchy, loss `sqrt(Q)` is fatal; see (6).**

Target remains `o(N/L)`.  No audited theorem reaches that target for (1), (2), (3), or (11).

## Primary-source ledger

1. **E. Fouvry, H. Iwaniec**, *On a theorem of Bombieri–Vinogradov type*, Mathematika 27 (1980), 135–152.  Theorem and bilinear discussion: printed p.136.  Primary PDF: `https://people.math.ethz.ch/~kowalski/fouvry-iwaniec-on-a-theorem.pdf`.
2. **E. Bombieri, J. B. Friedlander, H. Iwaniec**, *Primes in arithmetic progressions to large moduli*, Acta Math. 156 (1986), 203–251, DOI `10.1007/BF02399204`.  Interface discussion/equation (1.7): p.207; Theorem 8: p.208.
3. **A. Granville, X. Shao**, *Bombieri–Vinogradov for multiplicative functions, and beyond the x^(1/2)-barrier*, Adv. Math. 350 (2019), 304–358.  Theorems 1.8–1.9: printed p.8 of the checked primary manuscript, arXiv `1703.06865`.
4. **E. Fouvry, M. Radziwill**, *Level of distribution of unbalanced convolutions*, arXiv `1811.08672`.  Corollary 1.1: p.3; Corollary 1.3: p.4.  Checked both the primary TeX source in project literature and the arXiv PDF.
5. **J. Maynard**, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, Memoirs AMS 306 (2025), no.1544, DOI `10.1090/memo/1544`, arXiv `2006.08250`.  Theorems 1.1–1.2: p.3 of the primary preprint; Type-II architecture in the outline, p.5.
6. **O. Klurman, A. P. Mangerel, J. Teravainen**, *Multiplicative functions in short arithmetic progressions*, Proc. London Math. Soc. 127 (2023), 366–446, DOI `10.1112/plms.12546`, arXiv `1909.12280`.  Theorem 1.4: p.4 of the primary preprint.

## Reusable statement

### G274 affine second-moment closure lemma

Let `N` be fixed even, `L=log N`, and for each dyadic

```text
2 <= B <= N^(1/2)L^O(1)
```

define

```text
S_b(N)=sum_{Q_a<a<(N-R)/b} mu(a)mu(N-ba),
M_2(B;N)=sum_{b~B}|S_b(N)|^2.
```

If for some fixed `eta>0`, uniformly in every surviving dyadic `B`,

```text
M_2(B;N) << N^2/(B L^(6+eta)),                    (12)
```

then the full Route-111/117 residual satisfies

```text
sum_b (log b) S_b(N) = o(N/L).
```

The averaging variable in (12) is **only `b`**; `N` stays fixed.  The proof is exactly Cauchy with the `sqrt(B)L` loss in (7), followed by `O(L)` dyadic summation.  No termwise absolute-value estimate of the Möbius signs is used.

### G274 BFI-interface no-go

A theorem that only controls AP discrepancies of a fixed arithmetic function or fixed multiplicative convolution,

```text
sum_{q in Q} | sum_{n==a_q (mod q)} F(n) - main |,
```

cannot be applied directly to (1) unless it also allows the coefficient of the AP value to depend on the quotient `(N-n)/q` (and, in the `m<=Q_a` sector, allows the modulus weight itself to depend on that quotient).  Classical BFI/FI/Fouvry–Radziwill statements do not.  Uniform residue freedom alone does not repair this coefficient dependence.

A future result of the fixed-`N` second-moment form (12), or a directly equivalent signed estimate for (2)–(3), would be genuinely new input of the right shape.

## Goldbach OPEN

Nothing above proves the binary Goldbach conjecture.  G274 isolates a legal partial collapse and a quantitative missing theorem; the fixed-even-`N` two-sign affine correlation remains unresolved.
