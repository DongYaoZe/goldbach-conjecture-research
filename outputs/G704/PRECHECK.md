# G704 PRECHECK — independent Stage-B geometry before reading Route347/G689

Date: 2026-08-31

This provisional uses hostile-certified Routes253/262/342 and earlier scale ancestry only. Route347 and its source child have not yet been read.

## Strict equality scales

Write the strict U1 equality strip as
\[
P=N^\beta,\qquad 9/16<\beta<7/12,
\]
with
\[
H=P/N^{1/2}=N^{\beta-1/2},\qquad R=H^2=N^{2\beta-1},
\]
and from `RG=N^{1/2}`
\[
G=N^{3/2-2\beta}.
\]
Thus `HRG=P` exactly at power scale.

For one fixed bounded nonzero shift,
\[
h_2r_1p_1-h_1r_2p_2=kn,
\qquad n\asymp P\text{ prime},
\]
with `h_i~H`, `r_i~R`, `p_i~G`. Put
\[
g=(h_2r_1,h_1r_2).
\]
Route262's exact arithmetic gives `g|k`; hence for bounded fixed `k!=0`, `g=O_k(1)`. After division,
\[
A p_1-B p_2=c n,\qquad (A,B)=1,\qquad c=k/g\ne0,
\]
with
\[
A=h_2r_1/g\asymp HR=P/G,
\qquad B=h_1r_2/g\asymp HR=P/G.
\]
Therefore
\[
A,B\asymp N^{3\beta-3/2},
\]
so on the strict strip their exponent lies strictly between `3/16` and `1/4`. They are genuinely polynomial growing coefficients, not subpower slopes.

## Prime-pair solution length

Fix `A,B,c,n`, with `(A,B)=1`, and one integer solution `(p_{1,0},p_{2,0})`. Every integer solution is
\[
p_1=p_{1,0}+Bt,\qquad p_2=p_{2,0}+At.
\]
Intersecting with two dyadic prime intervals `p_i~G` gives parameter length
\[
T\asymp \min(G/A,G/B)\asymp G/(P/G)=G^2/P.
\]
At power scale,
\[
T=N^{3-5\beta}.
\]
Meanwhile
\[
G^{1/2}=N^{3/4-\beta}.
\]
Hence
\[
T<G^{1/2}
\iff 3-5\beta<3/4-\beta
\iff \beta>9/16.
\]
Thus **throughout the strict U1 equality strip** the physical two-prime shift/parameter interval is genuinely below the classical square-root length in the giant-prime variable. At the excluded boundary `beta=9/16` it is exactly square-root length.

Useful ratio:
\[
T/G^{1/2}=N^{9/4-4\beta},
\]
which has a fixed power saving on every compact strict substrip, but no uniform fixed power as `beta downarrow 9/16`.

## Anisotropic ternary form

Keeping the hard prime `n` rather than freezing it gives
\[
\boxed{A p_1-B p_2=c n},
\]
with
\[
p_1,p_2\asymp G=N^{3/2-2\beta},\quad
n\asymp P=N^\beta,\quad
A,B\asymp P/G=N^{3\beta-3/2},\quad c=O(1)\setminus\{0\}.
\]
All three terms have scale `~P`. This is an anisotropic three-prime linear equation with two polynomial moving coefficients. The exact physical weight still depends jointly on h_i,r_i, local/gcd selectors, centering, and surviving Möbius/root-number coefficients; replacing it by arbitrary bounded coefficients is not automatically source-legal.

## Provisional source expectation

Classical centered prime-pair shift mean-square results whose useful short-shift threshold is `T>=G^{1/2}` cannot touch the strict Stage-B physical interval. Any modern finite-complexity/prime-pattern theorem must additionally be uniform in polynomial coefficients `A,B`, anisotropic box lengths `(G,G,P)`, fixed-log relative error, and the exact physical smooth/one-count/local conditioning. I expect near-matches but no literal theorem of that strength; this is to be checked against primary sources after freezing this precheck.

Status: provisional exact geometry; no analytic closure claimed.
