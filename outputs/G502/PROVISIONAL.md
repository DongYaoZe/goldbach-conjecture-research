# G502 PROVISIONAL — frozen blind verdict before G486 / Route217 / Route220

Status: **INDEPENDENT BLIND PASS, pending post-freeze comparison.**

## Verdict

Starting only from Route205, Route213, and Irving's 2013 primary source, the claimed fixed-residual extension is source-legal on strict fixed-margin cells.

For the giant-prime/tiny-residual complement

\[
q_{\rm phys}=pr\asymp N^{1/2},\qquad
P=N^\beta,\qquad R=N^\rho,\qquad
X=N^{1/2-\rho},
\]
with \(9/16<\beta<7/12\), one may fix an exact residual \(r\asymp R\) and exploit the giant prime by reopening Irving's Vaughan proof after the Route205 additive-reciprocity transfer.

The legal hybrid is:

1. **Type II:** if \(p=lm\), orient the larger original Vaughan factor as \(L\), set \(l'=rl\), and apply Irving Lemma 3.2 to the sparse coefficient sequence supported on multiples of \(r\). The numerator remains the literal fixed material numerator \(K\). This gives
   \[
   T_{II}(r)\ll N^{o(1)}\left(P r X U^{-1/2}+P^{1/2}r^{5/4}X^{11/8}\right).
   \]
2. **Type I:** keep the original \(L\)-length. Irving Lemma 3.3/3.4's proof applies to the numerator residue \(K\bar r\pmod n\). Since \((K\bar r,n)=(K,n)\) on the support, and
   \[
   \sum_{n\sim P}(K,n)\ll P\tau(K),
   \]
   the averaged Type-I bound remains
   \[
   T_I(r)\ll N^{o(1)}(X+P^{3/2}U)
   \]
   with no polynomial \(r\)-loss. Thus nonprimitive \(K\) is also legal; no averaging of the fixed Goldbach target is introduced.

Balancing the first Type-II branch against the second Type-I branch gives

\[
U=(rX)^{2/3}P^{-1/3}=N^{(1-\beta)/3+o(1)}.
\]

The source requirement \(U\le X^{1/3}\) is equivalent to \(\rho\le\beta-1/2\), which is automatically satisfied with a fixed margin on the claimed region. Lemma 3.2 itself is stated for arbitrary positive \(L,M,Q\), so there is no hidden \(rL\le P\) condition.

For one exact residual,

\[
T_r\ll N^{o(1)}\left(
P^{7/6}(rX)^{2/3}
+P^{1/2}r^{5/4}X^{11/8}
+X+PX^{1/2}
\right).
\]

Restoring the exact residual family by triangle inequality costs \(R N^{o(1)}\). This explicitly discards any residual Möbius/kappa cancellation; no unrecorded sign gain is used. The four restored exponents are

\[
E_A=\frac{7\beta}{6}+\frac13+\rho,
\]
\[
E_B=\frac\beta2+\frac{11}{16}+\frac{7\rho}{8},
\]
\[
E_{pp}=\beta+\frac14+\frac\rho2,
\qquad E_I=\frac12.
\]

For \(\beta>9/16\),

\[
E_A-E_B=\frac{2\beta}{3}-\frac{17}{48}+\frac\rho8>0,
\]

and \(E_A>E_{pp},E_I\). Hence the binding condition is exactly

\[
\frac{7\beta}{6}+\frac13+\rho<1,
\]

i.e.

\[
\boxed{
\frac9{16}<\beta<\frac47,
\qquad
0\le\rho<\frac{4-7\beta}{6}.
}
\]

At \(\beta=4/7,\rho=0\) or on \(\rho=(4-7\beta)/6\), the main exponent is exactly 1, so no equality collar is certified.

## Restoration / legality ledger

- **Vaughan cutoffs:** legal because \(U=V\le X^{1/3}\) throughout the strict region; Type I reduces to \(L\le U\), Type II to \(U\le L\le X/U\), and the larger factor can be oriented as \(L\).
- **Numerator:** Lemma 3.2 accepts any fixed integer numerator; Type I uses the gcd-sensitive Lemma 3.3/3.4 proof and the divisor average \(\sum_{n\sim P}(K,n)\ll P N^{o(1)}\). Fixed adversarial \(N\) is never averaged.
- **Residual family:** exact one-count giant-prime factorization; restore \(r\) with explicit cost \(R N^{o(1)}\).
- **Prime powers:** after both Irving-modulus and residual restoration they contribute exponent \(\beta+1/4+\rho/2\), safely below the main branch.
- **Coprimality:** \((rp,n)=1\) is exactly the reciprocal-domain condition; after Type-II reindexing it becomes \((l'm,n)=1\).
- **Smooth weights:** only the inherited Route125/205 controlled separated/Mellin/Fourier class is claimed. Irving's partial-summation/Fourier mechanisms then cost only \(N^{o(1)}\).
- **Material frequencies:** \(H=N^{\beta-1/2+o(1)}\) frequencies are restored against the inherited \(H^{-1}\) Poisson prefactor. The conductor factor is harmless because \(|K|\ll N^{\beta+1/2+o(1)}\asymp rXP\).
- **Zero/principal:** this argument applies only to nonzero material frequencies. The zero/principal component remains the separately inherited Route125/205 ledger and is not silently fed to Irving.

## Scope

This provisional certifies only the strict nonzero giant-prime/tiny-residual component described above. It does not certify the critical surfaces, the remainder of the Route205 complement outside the wedge, a whole H5 theorem, or Goldbach.

**Goldbach remains OPEN.**
