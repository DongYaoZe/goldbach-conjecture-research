# U11 — A sufficient shifted-prime covariance estimate for the nonresonant layer

日期：2026-09-06。状态：**conditional reduction; sufficient estimate remains unproved**.

After removing the harmless (r\mid k) layer of U10, define
\[
 \mathscr S_{r,s,h}:=
 \sum_{\substack{\pi\asymp G\\\pi\equiv s\pmod r}}
 \sum_{\substack{0<|k|<P/G\\r\nmid k}}
 \sum_{m\asymp P}
 \Lambda(m+k\pi)\Lambda(m)
 e_r\!\left(-ks\,\overline{m(m+k\pi)}\right),
\]
with the inherited unit masks. There are (O(G/r)) choices of (pi) and (O(P/G)) choices of (k).

A sufficient average theorem is
\[
 \left|
 \sum_{m\asymp P}
 \Lambda(m+k\pi)\Lambda(m)
 e_r\!\left(-ks\,\overline{m(m+k\pi)}\right)
 \right|
 \ll P^{1/2}R^{1/2}N^{o(1)}
\tag{U11.1}
\]
uniformly after summation over the displayed ((\pi,k))-family, with the physical signs and principal subtraction retained. Under (U11.1), remembering the character-orthogonality prefactor (pi−1)≈G, the weighted aggregate is at most G P^(3/2) R^(−1/2) N^{o(1)}. Its exponent is 2−3 beta/2. This is below the sparse target P(P+G^2/R): for beta≤4/7 compare 2−3 beta/2<4−5 beta, while for beta≥4/7 compare 2−3 beta/2<2 beta. Equality occurs only at beta=4/7.
Thus (U11.1) would imply the U8.6 second-moment target and, by U8.7-U8.8, a fixed power saving on every compact strict cell. No currently declared theorem proves (U11.1); it is a fixed-target shifted-prime correlation with a reciprocal phase, substantially stronger than ordinary Bombieri–Vinogradov and outside the imported Irving/Fouvry–Shparlinski interfaces.


