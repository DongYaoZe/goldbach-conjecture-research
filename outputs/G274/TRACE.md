# G274 TRACE — bilinear forms with arithmetic coefficients attack

Date: 2026-08-30
Durable child: `goldbach-g274-260830`
Logical session: `s_e536ae74bb02fdfd19e3f852`

## Scope / protocol

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G274.md` first.
- Read the cited parent-route synthesis notes independently: Routes 111, 116, 117, 118, 120, 121, 122.
- Did not read any sibling `RESULT.md` or `TRACE.md`.
- No Lean/lake. No push. All writes are confined to `outputs/G274`.
- Status sought is an interface audit / no-go certificate, not a Goldbach proof.

## Parent object reconstructed

Write `L=log N`. Route 111/117 leaves, after the square-root Möbius-BV collar and the actual-modulus Type-I deletion, a survivor of the form

```text
S_surv(N)
 = - sum_{b,d,m >= 2;
          d m > Q_a;
          b d > Q_q;
          b d m < N-R}
       (log b) mu(d) mu(N-b d m),
```

where `Q_a=N^(1/2)L^{-B_a}` and `Q_q=N^(1/2)L^{-B_q}` (the two logarithmic exponents need not be the same).  The actual progression modulus is

```text
q = b d,
```

and, after putting `y=N-qm`, the inner sign is `mu(y)` in the residue class

```text
y == N (mod q).
```

Thus the genuine available average is over the slope/modulus `q` (or its factors `b,d`).  The target `N` itself remains fixed throughout.

## Exact partial collapse

Split at `m>Q_a`.

For `m>Q_a`, the condition `dm>Q_a` is automatic.  At fixed `q=bd`, the factor weights collapse exactly:

```text
sum_{d|q} mu(d) log(q/d) = (mu * log)(q) = Lambda(q).
```

Hence the whole `m>Q_a` subrange is exactly

```text
S_>(N)
 = - sum_{m>Q_a} sum_{q>Q_q; q m < N-R}
       Lambda(q) mu(N-qm).                         (G274.1)
```

This is useful simplification, but it is a fixed-target prime–Möbius affine correlation with `Lambda` on the *slope/modulus* variable.  It is not a prime-in-an-AP discrepancy.

For `m<=Q_a`, define

```text
C_q(m) = sum_{d|q; d>Q_a/m} mu(d) log(q/d).
```

Then exactly

```text
S_<=(N)
 = - sum_{m<=Q_a} sum_{q>Q_q; q m < N-R}
       C_q(m) mu(N-qm).                            (G274.2)
```

The coefficient `C_q(m)` depends jointly on modulus and quotient.  Therefore it is not an admissible fixed modulus weight of the BFI/FI kind.  Removing the truncation would replace `C_q(m)` by `Lambda(q)`, but that removal is exactly the lost `dm>Q_a` condition and is not a harmless majorization.

## Primary-source audit

### Fouvry–Iwaniec 1980

Primary: E. Fouvry and H. Iwaniec, *On a theorem of Bombieri–Vinogradov type*, Mathematika 27 (1980), 135–152.  Primary PDF checked at the ETH/Kowalski mirror.

Printed p.136 theorem:
- `z <= x^(1/883)`;
- `1 <= |a| <= x`;
- average over `q < x^(11/21)`, `(q,a)=1`;
- arbitrary logarithmic saving `x (log x)^(-A)`;
- arithmetic object is the sifted indicator `f_z` in APs.

The same page explicitly describes the transferable architecture as bilinear forms

```text
sum_{L<l<=2L, M<m<=2M, l m == a (mod q)} alpha_l beta_m,
```

and explicitly says their method failed in the case `z=x^(1/2)`, i.e. `f=Lambda`, because Vaughan's identity did not give `L,M` in sufficiently controlled ranges.  This is historical evidence that the multiplicative-convolution/AP interface and length ranges are structural, not cosmetic.

### Bombieri–Friedlander–Iwaniec 1986

Primary: E. Bombieri, J. B. Friedlander, H. Iwaniec, *Primes in arithmetic progressions to large moduli*, Acta Math. 156 (1986), 203–251, DOI 10.1007/BF02399204.

Printed p.207, equation (1.7): they explain that beyond the square-root barrier the residue `a` is forced to be essentially fixed, and that the desired estimate with completely general modulus weights is not available; the allowed weights depend on the bilinear length parameter.

Printed p.208, Theorem 8: for fixed `a != 0`, `theta_1<1/3`, `theta_2<1/5`, `5 theta_1+2 theta_2<2`, `theta_1+theta_2<29/56`, and divisor-bounded weights on `q_1,q_2`, they prove an arbitrary-log-saving estimate for

```text
sum_{q1<=x^theta1} sum_{q2<=x^theta2, (q1 q2,a)=1}
 gamma_{q1} delta_{q2}
 (psi(x;q1 q2,a) - x/phi(q1 q2)).
```

The averaged variables are modulus factors.  The value sequence is `Lambda(n)` and the condition is `n == a (mod q1 q2)`.  This does not estimate `Lambda(q) mu(N-qm)` in (G274.1), where `Lambda` is on the slope and the second coefficient depends on the affine complement.

### Granville–Shao 2019

Primary: A. Granville and X. Shao, *Bombieri–Vinogradov for multiplicative functions, and beyond the x^(1/2)-barrier*, Adv. Math. 350 (2019), 304–358, primary author manuscript checked.

Printed p.8, Theorem 1.8:
- multiplicative `f` in their class `C`;
- fixed `delta,epsilon>0`;
- `1 <= |a| << Q <= x^(20/39-delta)`;
- if `f` satisfies the 1-Siegel–Walfisz criterion,

```text
sum_{q~Q,(a,q)=1} |Delta(f,x;q,a)|
  << x/(log x)^(1-epsilon).
```

This applies in principle to Möbius-type multiplicative functions, but it has both an interface and a size failure here: our natural representative is `a=N`, with `N >> Q`, and the error `x/L^(1-epsilon)` is larger than the target `o(x/L)`.

Printed p.8, Theorem 1.9 gives arbitrary logarithmic power saving beyond `x^(1/2)` only for multiplicative functions supported on `y=x^epsilon`-smooth integers.  Neither the full `mu` in Routes 111/117 nor the selector `nu_R(n)=mu(n)1_{s_R(n)<=R}` is a smooth-supported multiplicative function.  Thus Theorem 1.9 cannot be substituted for the missing estimate.

### Fouvry–Radziwill 2018/primary arXiv source

Primary: E. Fouvry and M. Radziwill, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672.

Printed p.3, Corollary 1.1:
- `alpha_m`, `beta_n` divisor-bounded, supported on dyadic lengths `M,N`;
- `beta` is Siegel–Walfisz;
- average `Q<=q<=2Q` of the absolute discrepancy of the *multiplicative convolution* `alpha_m beta_n` under `mn==a (mod q)`;
- arbitrary saving `x L^{-A}`;
- but the short factor obeys one of the explicit unbalanced ranges, in particular it is at most a small power of `x`, and the same fixed residue `a` is used throughout; the first two cases require `|a|<=x/12`.

Printed p.4, Corollary 1.3 is even closer.  For multiplicative `g` with divisor bound, if the prime-supported sequence `1_{n prime}g(n)` is Siegel–Walfisz, then for

```text
Q <= x^(17/33-epsilon),  1 <= |a| <= x/12,
```

one has

```text
sum_{Q<q<=2Q,(a,q)=1} | discrepancy of g in n==a (mod q) |
  <<_epsilon x/(log x)^(1-epsilon).                (G274.3)
```

For `g=mu`, the prime-supported sequence is `-1_{n prime}`, so this is a genuine beyond-square-root theorem for Möbius.  It still does not match G274:

1. in a dyadic `y`-block `y~x<=N`, the fixed equality gives residue `N (mod q)`; using the literal fixed integer `a=N` violates `|a|<=x/12`;
2. replacing `N` by its least residue `a_q=N mod q` makes `a_q` depend on `q`, contrary to (G274.3);
3. even if 1–2 were ignored, `x/L^(1-epsilon)` is too large to yield `o(N/L)`.

Thus Corollary 1.3 is a sharp theorem-level near miss, not a closure.

### Maynard 2025: uniform residues for primes

Primary: J. Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, Memoirs AMS 306 (2025), no.1544; arXiv:2006.08250 primary version checked.

Printed p.3, Theorems 1.1–1.2 remove much of the fixed-residue restriction for *primes* for suitably factorable moduli.  In particular Theorem 1.1 has a supremum over reduced residues for each `q1 q2`, and Theorem 1.2 has a good `x L^{-A}` error with a structured three-factor modulus and partial residue uniformity.

The outline (printed p.5 in the preprint) makes the Type-II architecture explicit: it estimates sums with independent coefficients `alpha_n beta_m` and a multiplicative congruence

```text
n m == a_{q,r} (mod q r).
```

This does not cover `mu(N-qm)`: the second sign is an affine complement whose value depends jointly on the fixed target, slope/modulus, and quotient.  Thus Maynard's uniform-residue advance removes a secondary obstruction but not the main coefficient/interface obstruction.

### Klurman–Mangerel–Teravainen 2023: all-residue variance check

Primary: O. Klurman, A. P. Mangerel, J. Teravainen, *Multiplicative functions in short arithmetic progressions*, Proc. LMS 127 (2023), 366–446; arXiv:1909.12280 primary version checked.

Printed p.4, Theorem 1.4: for almost all typical `q<=Q<=x/10` and a 1-bounded multiplicative `f`, the variance over all reduced residues satisfies, schematically,

```text
sum_{a mod q}^* | S_f(x;q,a) - pretentious-character main term |^2
  << epsilon phi(q) (x/q)^2.                       (G274.4)
```

This is important because it tests whether one can bypass the fixed-residue defect of (G274.3) by using an all-residue theorem.  Even granting that the character correction vanishes and every modulus is good, (G274.4) gives for one selected residue

```text
|S_f(x;q,a_q)|^2 << epsilon x^2/q.
```

For `q~Q` and weights `|w_q|<=L`, Cauchy over moduli yields only

```text
|sum_{q~Q} w_q S_f(x;q,a_q)|
   <= (sum |w_q|^2)^(1/2) (sum |S_f|^2)^(1/2)
   << x L sqrt(epsilon Q).                         (G274.5)
```

To reach `o(x/L)` this would require `epsilon Q L^4=o(1)`.  The theorem itself requires `epsilon >= (log(x/Q))^(-1/200)`, so this is impossible once `Q` grows.  Hence the all-residue variance route is quantitatively too weak even before the affine second Möbius sign is restored.

## Cauchy ledger for the original fixed-N two-Mobius block

Dyadically localize only `b~B` in the Route-111 residual and put

```text
S_b(N) = sum_{Q_a<a<(N-R)/b} mu(a) mu(N-ba),
T_B(N) = sum_{b~B} (log b) S_b(N).
```

Then exactly by Cauchy,

```text
|T_B|^2 <= (sum_{b~B} (log b)^2) * M_2(B;N)
         << B L^2 M_2(B;N),

M_2(B;N) := sum_{b~B} |S_b(N)|^2.                 (G274.6)
```

The trivial bound `|S_b|<=N/B` gives

```text
M_2(B;N) <= N^2/B,
|T_B| << N L,                                      (G274.7)
```

which loses two logarithmic powers relative to the desired `N/L` scale.

For a single block, the sufficient threshold is

```text
M_2(B;N) = o(N^2/(B L^4))  =>  T_B=o(N/L).         (G274.8)
```

There are `O(L)` dyadic `b`-blocks.  Therefore the clean uniform statement

```text
M_2(B;N) << N^2/(B L^(6+eta))                     (G274.9)
```

for any fixed `eta>0` would imply

```text
sum_B |T_B| << N/L^(1+eta/2) = o(N/L).
```

No termwise absolute values have been used in (G274.6)–(G274.9).  Expanding the required second moment gives

```text
M_2(B;N)
 = sum_{b~B} sum_{a1,a2}
     mu(a1)mu(a2)mu(N-ba1)mu(N-ba2)
```

with the exact inherited cutoffs.  This is a fixed-`N`, four-Möbius polynomial correlation averaged only over the slope `b`.  None of the audited BFI/FI/Granville–Shao/Fouvry–Radziwill/Maynard theorems has this interface.

## Interim conclusion

The strongest direct theorem match located is Fouvry–Radziwill Corollary 1.3 with `g=mu`; it crosses the square-root modulus barrier but fails both the fixed-target residue interface and the required logarithmic scale.  Modern all-residue theorems do not repair the quantitative loss.  The exact surviving theorem target is therefore (G274.9), or an equivalent signed bilinear estimate for (G274.1)/(G274.2), not another standard convolution-in-progressions statement.

Goldbach remains OPEN.

## Freeze / scope checkpoint

- `RESULT.md` frozen read-only after required-section sanity check.
- SHA-256: `1c2d5ae978986dd095fa88dc6323e02fda34b6044be8afb834504ce3f255537b`.
- Sidecar: `RESULT.sha256`; recomputation matched exactly.
- Owned output directory contains exactly `TRACE.md`, `RESULT.md`, `RESULT.sha256`; no subdirectories or unexpected files.
- Scoped `git status --short -- outputs/G274` reports only the new untracked owned directory.
- `RESULT.md` will not be modified after this checkpoint.
