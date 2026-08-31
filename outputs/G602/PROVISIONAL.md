# G602 PROVISIONAL — blind independent cheaper U1 transition log ledger

**BLIND STATUS.** This provisional was written before opening `outputs/G598`, Route266, Route274, or any synthesis derived from them.

## Provisional verdict

**POSITIVE, component-level only.** On the hostile-certified Route271/Route216 transition packet, a concrete reorganization gives the fully restored critical-branch bound

\[
\boxed{\mathcal T_{\rm trans}(Z)\ll N Z^{-1/4}L^{9/2}+N^{1-c_\beta}+O(NL^{-3})},\qquad L=\log N,
\]

on every fixed compact \(9/16<\beta<7/12\) substrip. The final \(O(NL^{-3})\) is the already-certified Route271/Route117 tiny-additive-share deletion and is not charged to the transition ledger. Thus the provisional numerical exponent is

\[
\boxed{C_0=9/2}.
\]

For a deterministic one-count residual which is the product of exactly \(J\) primes in prescribed fixed-positive-power windows, the same calculation gives

\[
\boxed{\mathcal T_J(Z)\ll_J N Z^{-1/4}L^{7/2-J}+N^{1-c_\beta}+O(NL^{-3})}.
\]

Hence at transition equality \(Z=1\), \(J=5\) gives \(NL^{-3/2}=o(N/L)\), while \(J=4\) gives only \(NL^{-1/2}\). The smallest integer certified by this provisional ledger is therefore

\[
\boxed{J_{\min}=5}.
\]

Goldbach remains open.

## 1. Why only two arithmetic dyads are charged

Route271 already deletes the endpoint additive-share sectors
\[
ab\le N/L^7\quad\hbox{or}\quad mf\le N/L^7
\]
with total error \(O(N/L^3)\). On the remaining packet the exact Route125 lift is
\[
\frac{\log b\log f}{\log(mf)},
\qquad \log(mf)\ge L-7\log L\ge L/2
\]
for sufficiently large \(N\).

Use the same fixed \(C^{12}\) multiplicative partition as the older explicit normalization, but insert it only in the two arithmetic variables that survive Route125 gcd extraction/Poisson as reciprocal variables, namely \(a\) and \(m\). There are at most
\[
D_N^2\le 4L^2
\]
restored cells, so the dyadic cost is exactly \(+2\).

No separate \(b\)- or \(f\)-dyad is needed. Extend their smooth ranges to the natural complementary scales and charge the removed tiny-share tails to the Route271 endpoint estimate above. After extracting one global lift factor \(L\), in logarithmic variables \(s=\log b\), \(t=\log f\),
\[
G(s,t)=\frac{s\,t}{L(\log m+t)}
\]
has absolute one- and two-dimensional Stieltjes variation \(O(1)\) throughout \(mf>N/L^7\): the denominator is \(\gg L\), while \(0\le s,t\le L\). Thus direct Abel transfer of the complementary variables has \(L^1\)-mass \(O(1)\). This is a reorganization of localization, not a deletion of cells.

The Route125 material frequency length is controlled by the dyadized reciprocal scales (parent formula \(H\asymp AM/(gN)\)). With the fixed \(C^{12}\) smooth cutoff, retain the full weighted Poisson family rather than its cardinality: after the standard \(H^{-1}\) normalization,
\[
H^{-1}\sum_h |c_h|(1+|h|/H)^3\ll1.
\]
The smooth/reciprocity Abel transfer is paid inside the same weighted moment. Hence
\[
B_{\rm sep}=B_{\rm freq}=0,
\qquad B_{\rm dyad}=2.
\]

## 2. New grouped Vaughan \(B\) second moment

For the literal asymmetric Vaughan parameters
\[
U=P^{2/5},\qquad V=P^{5/8},
\]
the only live packet is
\[
B(n)=\sum_{d\ell k=n\atop d\le U,\ \ell\le V}\mu(d)\Lambda(\ell).
\]
Group before any internal \(d,\ell,k\) subdivision. Product cutoffs in \(n\) have modulus at most one and remain outside the arithmetic coefficient. Define
\[
M(m,U)=\sum_{d\mid m,\ d\le U}\mu(d).
\]
Then exactly
\[
B(n)=\sum_{\ell\mid n,\ \ell\le V}\Lambda(\ell)M(n/\ell,U).
\]
By weighted Cauchy and \(\sum_{\ell\mid n}\Lambda(\ell)=\log n\),
\[
|B(n)|^2
\le L\sum_{\ell\mid n,\ \ell\le V}\Lambda(\ell)|M(n/\ell,U)|^2
\]
for \(n\asymp P\).

The primary de la Bretèche--Dress--Tenenbaum source proves uniformly
\[
\sum_{m\le X}M(m,z)^2\ll X\qquad(X,z\ge1).
\]
Therefore
\[
\sum_{n\asymp P}|B(n)|^2
\ll PL\sum_{\ell\le V}\frac{\Lambda(\ell)}\ell.
\]
No prime number theorem is needed for the last sum: since
\[
\sum_{d\le x}\Lambda(d)\lfloor x/d\rfloor=\sum_{n\le x}\log n\le x\log x
\]
and \(\lfloor x/d\rfloor\ge x/(2d)\),
\[
\sum_{d\le x}\frac{\Lambda(d)}d\le2\log x.
\]
Hence
\[
\boxed{\|B\|_2\ll P^{1/2}L}.
\]
Irving's weighted outer Cauchy therefore costs exactly one logarithm, not the older \(L^{5/2}\).

## 3. Source, gcd, frequency, and one-count restoration

The literal Fouvry--Shparlinski short-Kloosterman square-root term contains
\[
\tau(c)\tau((b,c))\log(2c)c^{1/2}.
\]
It occurs inside Irving's Cauchy square, so the explicit completion logarithm costs \(L^{1/2}\) on the critical branch.

For unrestricted squarefree transition residuals, the first moment
\[
\sum_{r\asymp R}\tau(r)\ll RL
\]
contributes the additional \(+1\). In the prescribed exactly-\(J\)-prime family, \(\tau(r)=2^J\) is a fixed constant, so this \(+1\) disappears; the one-count prime-window support contributes the full density \(L^{-J}\) before Cauchy, exactly as in the hostile-certified Route242 mechanism.

All numerator-gcd states are zero-cost at logarithmic precision on the binding branch: Irving's own support removal gives weights \(u^{-5/4}v^{-3/2}\), whose full sum is \(\zeta(5/4)\zeta(3/2)\). The original Route125 gcd has the stronger summable powers \(g^{-9/5}\) or \(g^{-15/8}\). Giant primes dividing the fixed material numerator are a separate fixed-power-small sector. Thus \(B_{\rm gcd}=0\).

The Route125 lift contributes \(+1\), while the forced giant-prime pair density contributes \(-1\) on the critical square-root branch; they cancel because \(\log G\asymp L\) on a compact \(\beta\)-strip.

## 4. Exact ledger

Unrestricted residual:
\[
\underbrace{1/2}_{\text{F-S completion after root}}
+\underbrace{1}_{\tau(r)\text{ first moment}}
+\underbrace{1}_{\|B\|_2}
+\underbrace{2}_{a,m\text{ dyads}}
+\underbrace{1}_{\text{Route125 lift}}
-\underbrace{1}_{\text{giant-prime density}}
=\boxed{9/2}.
\]

Prescribed exactly-\(J\)-prime residual:
\[
1/2+1+2+1-1-J=\boxed{7/2-J}.
\]

Thus \(J=5\) gives exponent \(-3/2\), and \(J=4\) gives \(-1/2\).

## 5. Primary-source checks completed before freeze

- Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372: Type-II Cauchy structure, arbitrary bounded coefficients, Abel removal, and exact numerator-gcd decomposition.
- Fouvry--Shparlinski (2011), *On a ternary quadratic form over primes*: exact short-Kloosterman factor \(\tau(q)\tau((a,q))\log(2q)q^{1/2}\), and Vaughan decomposition context.
- Vaughan, primary lecture notes on the Bombieri--Vinogradov theorem: exact Vaughan identity and Type-II coefficient structure.
- de la Bretèche--Dress--Tenenbaum, *Remarques sur une somme liée à la fonction de Möbius*, arXiv:1902.09956: uniform \(S(x,z)=\sum_{n\le x}M(n,z)^2\ll x\).

This provisional is component-level only. It does not turn prescribed prime windows into all residuals, does not average the Goldbach target, and does not prove Goldbach.
