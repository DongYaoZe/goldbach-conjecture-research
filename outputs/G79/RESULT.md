# G79 RESULT — no constant closure from Wu/Li or the standard two-form sieve for canonical Omega=3

Date: 2026-08-29
Durable child: `goldbach-g79-260829`
Logical session: `s_24b27befc70bd49de05caaf8`

**Verdict: hostile mismatch certificate.  No currently checked Wu/Li or standard two-dimensional upper-sieve constant closes the full Route006 canonical `Omega=3` negative sector.  Goldbach remains open.**

No Lean/lake command was run. No push was performed. This child wrote only under `outputs/G79/`.

## 1. Exact parent threshold

Recomputing the Route010 normalization from the exact triangular identity gives, for a hypothetical sufficiently large Goldbach counterexample,

\[
\mathcal E_\triangle(N;\alpha)
\le-(e^\gamma-o(1))\frac N{\log N}.
\]

With

\[
\alpha=\frac{\sqrt N}{(\log N)^L},\qquad
K\asymp\sqrt N(\log N)^L,
\]

the number of nontrivial dyadic `k` blocks is

\[
J=\frac{\log N}{2\log2}+O(\log\log N).
\]

Hence some block satisfies

\[
\boxed{
\mathcal E_{\triangle,H}
\le-\left(2e^\gamma\log2-o(1)\right)
\frac N{(\log N)^2},}
\]

with

\[
\boxed{2e^\gamma\log2=2.469090649805980\ldots.}
\]

There is no extra singular-series factor in this number: Route010 has already optimized the product `mathfrak S(N)(1-A(N))`. Route014 strengthens some target families but returns to the same leading worst case on primorial-like support.

## 2. First normalization mismatch: `mathfrak S(N)=2C(N)` and Wu has another factor `2`

Wu and Li use

\[
C(N)=C_2\prod_{p\mid N,p>2}\frac{p-1}{p-2},
\]

whereas the parent uses

\[
\boxed{\mathfrak S(N)=2C(N).}
\]

Li's primary equation (28) gives

\[
S_{11}\le(1.30656+o(1))C(N)\frac N{\log^2N}.
\]

But `S_11` occurs in the Wu/Li certificate with coefficient `-2`.  Therefore the correctly normalized magnitude of that **certificate term** is

\[
2(1.30656)C(N)\frac N{\log^2N}
=
\boxed{1.30656\,\mathfrak S(N)\frac N{\log^2N}.}
\]

Even if one incorrectly pretends that this is already the Route006 bad block, it beats `2.4690906498...` only when

\[
\mathfrak S(N)<1.889764457664386\ldots.
\]

That cannot hold uniformly: along even primorials `mathfrak S(N)~e^gamma log y -> infinity`. Thus the popular raw comparison `1.30656 < 2.46909` is invalid even before the more serious object/weight mismatch is considered.

## 3. More serious mismatch: Li bounds a count, Route006 needs a weighted centered discrepancy

The canonical Route006 physical term is

\[
-\log(p_1p_2)\,\Lambda(N-p_1p_2p_3)
\]

for `d=p_1p_2`, `k=p_3`. In the root geometry,

\[
\log(p_1p_2)=(1/2+o(1))\log N,
\qquad
\Lambda(N-m)\le\log N.
\]

Li's `S_11` is an unweighted nonnegative sieve/representation count after Chen switching. It is not a theorem for the above two-log weighted sum, and it is not a centered Route006 discrepancy. Multiplying the global `S_11` bound by the Route006 weights loses the required logarithmic scale.

Moreover Wu Lemma 2.2 is one-sided: in the primary proof, equation (2.3) has already dropped a nonnegative term. Therefore the exact canonical Wu point coefficient `0` for the residual-prime branch cannot legally be multiplied by the sign-changing Route006 derivative or centered kernel. This confirms G54/G70 from an independent constant direction.

## 4. What Route053 really buys

On the mutual-high physical sector, Route053 pairs complementary divisors and turns

\[
-\log(p_1p_2)+\log p_3
\]

into

\[
\log\frac{p_3}{p_1p_2}.
\]

If the two factors lie in the same dyadic root block, its magnitude is at most `log 2`.  This genuinely removes one derivative logarithm from that paired subpiece.

But for the same fixed `m=p_1p_2p_3`, the high divisors with complementary moduli `1,p_1,p_2` contribute `-log p_3`. Consequently the complete fixed-`m` coefficient is still

\[
\log\frac{p_3}{p_1p_2}-\log p_3
=
\boxed{-\log(p_1p_2).}
\]

So the large logarithm is transferred to the low-complement remainder, not destroyed.

## 5. Explicit two-form Selberg audit, including ordering and factor-scale integration

Put

\[
g=\frac12-\frac3{11.49}=0.2389033942558747\ldots.
\]

For root semiprimes `d=p_1p_2` with `p_1<p_2` and `p_1>=N^g`, the ordered internal factor-scale integral is

\[
J_0
=\int_g^{1/4}\frac{dt}{t(1/2-t)}
=2\log\frac{1/2-g}{g}
=0.17766242741323085\ldots.
\]

Thus a fixed root dyadic interval contains

\[
(J_0+o(1))\frac H{\log N}
\]

such ordered semiprimes when `H=N^{1/2+o(1)}`. The ordering `p_1<p_2` is already included; there is no additional factor `1/2` to take later.

For fixed `d`, the classical Selberg upper sieve for the two linear forms

\[
t,\qquad N-dt
\]

gives

\[
\#\{p_3\in(H,2H]:p_3,N-dp_3\text{ prime}\}
\le(8+o(1))C_d(N)\frac H{(\log H)^2},
\]

where, in the canonical coprime root sector,

\[
C_d(N)=(1+o(1))C(N)=(1/2+o(1))\mathfrak S(N).
\]

### Favorable mutual-high subpiece

For a model block `H=sqrt(N)/2`, `d,p_3 in (H,2H]` are self-reciprocal and the product cutoff loses no macroscopic interval.  On the actual power-of-two Route010 grid, choose the largest dyadic `H<=sqrt(N)/2`; then

\[
r:=H^2/N\in(1/16,1/4]
\]

and the whole square `(H,2H]^2` still lies under the product cutoff up to an endpoint. Restoring `Lambda<=log N` but using Route053's favorable `|log(p_3/d)|<=log 2` gives

\[
\boxed{
|P_{\leftrightarrow,H}^{(3)}|
\le
(16J_0\log2\,r+o(1))\mathfrak S(N)
\frac N{\log^2N}.}
\]

At the model endpoint `r=1/4`, the coefficient is

\[
4J_0\log2=0.4925848426116676\ldots,
\]

which beats Route010 only while `mathfrak S(N)<5.012518527194113...`.  Even granting the most favorable actual-grid value `r\downarrow1/16`, the coefficient approaches

\[
J_0\log2\,\mathfrak S(N)
=0.1231462106529169\ldots\,\mathfrak S(N),
\]

so the classical certificate ceases to beat Route010 once `mathfrak S(N)>20.050074108776453...`. Since `mathfrak S(N)` is unbounded on primorial targets, the paired subpiece has no **uniform** constant gap from this theorem.

### Restore the derivative that Route053 moved to low complement moduli

For the low-complement remainder the coefficient is instead

\[
\log p_3=(1/2+o(1))\log N.
\]

The identical two-form sieve and ordered `p_1`-scale integration then give only

\[
\boxed{
|P_{\rm low,H}^{(3)}|
\ll
(8J_0r+o(1))\mathfrak S(N)\frac N{\log N}.}
\]

At the model value `r=1/4` this becomes `(2J_0+o(1))mathfrak S(N)N/log N`, with

\[
2J_0=0.3553248548264617\ldots.
\]

On the actual nearest dyadic block `r>1/16` remains a fixed positive constant, so at `N/log^2N` normalization the certified coefficient grows proportionally to

\[
\mathfrak S(N)\log N.
\]

So the standard two-dimensional upper sieve is **one full logarithm too weak for the complete canonical Omega=3 sector once the transferred derivative is restored**. No finite constant below `2.46909...` results.

This is the decisive dyadic-integration mismatch. A fixed microscopic `p_1,p_2` factor box can look as though the two-form sieve supplies the missing logarithm, but summing the allowed ordered semiprime factor scale costs it back unless the Route053 finite difference is retained; the low-complement piece is exactly where that finite difference is absent.

## 6. Centering/localization warning

Route010's witness is a centered signed `k` block. Li's `S_11` and the Selberg estimates above are nonnegative physical counts. In the root band the whole Route006 block mean may be removed first by the already-audited Route011/G57 argument, after which physical reciprocal pairing is legal. It is not legal to create a factor-restricted canonical mean and assume the same cancellation.

Also, reciprocal pairing is within a single Route010 block only on self-reciprocal factor boxes. Across different `d`/`k` blocks the cancellation is transposed; a blockwise triangle inequality destroys it. Thus a small constant for a recombined physical root band would still not automatically contradict the existence of the one bad centered `k` block forced by Route010.

## 7. Primary-source disposition

- **Wu 2008:** confirms `C_N`, the `-2 Upsilon_7` coefficient, and the one-sided nature of the certificate; it does not supply a signed Route006 identity.
- **Li 2026 / arXiv:2405.05727v4:** confirms `S_11 <= 1.30656 C(N)N/log^2N` after switching; the theorem is an unweighted count and is not a weighted centered Route006 estimate.
- **Vaughan 2025 Selberg-sieve notes:** the classical ordered Goldbach pair upper bound has leading constant `8` and the standard two-form local singular factor. Applied to `t,N-dt`, it yields the calculations above but not the missing low-remainder logarithm.

Wu's quoted `7.8209` global improvement concerns the `A=1` Goldbach-pair upper bound; it is not a coefficient-uniform theorem for `d=p_1p_2`. Even an optimistic numerical substitution would not change the logarithmic obstruction.

## 8. Parent-facing decision

The hostile audit refutes every checked shortcut to a constant closure:

- raw `1.30656 < 2.46909`: **invalid normalization**;
- forgetting Wu's coefficient `-2`: **factor-of-two error**;
- treating `C(N)` as the parent `mathfrak S(N)`: **factor-of-two error**;
- treating `S_11` as Route006's weighted block: **wrong object and two missing log weights**;
- transporting the Wu residual-`P1` zero by signed multiplication: **invalid because the source is one-sided**;
- using a classical two-form sieve on the complete Omega=3 sector: **one logarithm too weak after the low-complement derivative is restored**;
- inferring a centered cell bound from a physical representation count: **invalid without removing the whole mean first**;
- ignoring transposed dyadic blocks in Route053: **invalid localization**.

### Bottom line

There is **no valid finite uniform `N/log^2N` upper constant from the checked Wu/Li/standard two-dimensional sieve inputs for the complete Route006 canonical three-prime negative sector**, hence no constant gap to Route010/014. The next genuine target is exactly the one exposed by Route053: control the low-complement-modulus remainder carrying `-log p_3` (or find a legal signed Wu-type transport that cancels it before absolute values). A better decimal constant in the existing unweighted sieve count is not enough.
