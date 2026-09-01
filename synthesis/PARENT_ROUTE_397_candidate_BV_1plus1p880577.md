# Route397 — independent classical BV candidate `(1+1.880577...)`

Status: **MAJOR SINGLE-CHILD THEOREM CANDIDATE from G805; urgent hostile duplicate required.**

G805 gives an independent fixed-target upper bound for the physical bad-semiprime population

\[
B_a(N)=\#\{N=p+rq:\ p,r,q\text{ prime},\ r\le q,\ r>q^{a-1}\}
\]

using only the standard one-dimensional upper linear sieve and Bombieri--Vinogradov, with no Bado transfer as input:

\[
\boxed{B_a(N)\le\left(8(2-a-\log(a-1))+o(1)\right)C(N)\frac{N}{\log^2N}.}
\]

The derivation explicitly treats the true bad condition rather than replacing it by a false hard cutoff: the bad representations below the nominal `N^beta` threshold are shown lower-order; canonical `r<=q` gives one-count; small prime survivors and `r|N` are separately negligible; the BV residue is uniformly reduced and the fixed target is never averaged.

The unique crossing

\[
8(2-a-\log(a-1))=1.9728
\]

is

\[
\boxed{a_{BV}=1.880577423557391\ldots.}
\]

Thus, if G805 survives hostile duplication and Runbo Li's published `1.9728` lower theorem is accepted in the same count normalization, every fixed `a>a_BV` gives Proposition `(1+a)` for all sufficiently large even `N` by the one-count subtraction `B_a<D_{1,2}`.

G806 finds no structural/source-chain defect in Runbo Li's published theorem; its only internal-audit caveat is that the final published decimal rests on ordinary numerical integration rather than a new rigorous interval certificate constructed by G806. Therefore the project should treat `1.9728` as a published literature theorem while independently checking G805 before promoting the new corollary.

This result is far from binary Goldbach (`a=1`) but, if certified, would be a clean independent restricted-almost-prime theorem and a useful validation benchmark for the Bado architecture.
