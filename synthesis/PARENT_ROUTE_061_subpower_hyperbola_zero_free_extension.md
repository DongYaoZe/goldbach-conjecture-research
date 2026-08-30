# Parent Route 061 — subpower hyperbola from a sharpened zero-free-region uniformity audit

Date: 2026-08-29

Status: **coefficient core promoted after independent hostile audit G106.** G106 independently rederived the actual-contour Euler-factor bounds, Perron truncation, low-height zeta repair, residue constants, and the reconstructed Goldston–Yıldırım Lemma-1 analogue. In particular `alpha=exp((loglog N)^3)` gives arbitrary fixed logarithmic saving in both coefficient lemmas. This route still does not prove Goldbach: downstream centered/least-prime packet estimates remain open.

Primary source inspected directly:
`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, especially Huang–Li Lemma `serieslemma` and its Perron/zero-free-region proof.

## 1. Source statement versus source proof

Huang–Li state their coefficient lemmas under

\[
\log N\ll\log R.
\tag{1.1}
\]

For Lemma 2 (`serieslemma`) they write

\[
f_N(s)=\zeta(s+1)^{-1}h_N(s)
\]

and shift Perron's contour to

\[
\sigma_1=-\frac{c}{\log T},
\qquad
T=\exp(\sqrt{c\log R}).
\tag{1.2}
\]

The proof then crudely uses `sigma>=-1/4` to obtain

\[
|h_N(s)|\ll\exp((\log N)^{1/4}),
\tag{1.3}
\]

and invokes (1.1) only to replace this by an exponential in `(log R)^(1/4)`.

The actual contour is much narrower than the whole half-strip `sigma>=-1/4`. This leaves substantial unused uniformity.

## 2. Sharper bound on the actual contour

Put

\[
L=\log N,
\qquad L_2=\log\log(3N),
\qquad
\delta:=|\sigma_1|\asymp\frac1{\sqrt{\log R}}.
\]

Huang–Li's own comparison gives

\[
\log|h_N(s)|
\ll
\sum_{p\mid N}p^{-1+\delta}
\ll
\sum_{p\le 2\log(2N)}p^{-1+\delta}.
\tag{2.1}
\]

If

\[
\delta L_2=O(1),
\tag{2.2}
\]

then for every `p<=2L`,

\[
p^\delta\le \exp(O(\delta L_2))=O(1).
\]

Hence Mertens' prime reciprocal estimate gives

\[
\sum_{p\le2L}p^{-1+\delta}
\ll \sum_{p\le2L}\frac1p
\ll \log\log(2L)
\ll \log L_2.
\tag{2.3}
\]

Therefore on the actual contour

\[
\boxed{|h_N(s)|\ll L_2^{C}}
\tag{2.4}
\]

for an absolute constant `C`, instead of (1.3).

Differentiating the `N`-Euler factors similarly gives

\[
\sum_{p\mid N}\frac{\log p}{p^{1-\delta}}
\ll L_2,
\]

and therefore

\[
\boxed{|h_N'(s)|\ll L_2^{C}}
\tag{2.5}
\]

after increasing `C`. The generic Euler factors away from primes dividing `N` are absolutely convergent uniformly for `|sigma|` small and add only absolute constants.

Condition (2.2) is equivalent, up to constants, to

\[
\sqrt{\log R}\gg L_2.
\tag{2.6}
\]

## 3. Sharpened Huang–Li Lemma 2

Retain Huang–Li's Perron contour exactly, but substitute (2.4)–(2.5) instead of (1.3). Classical zeta zero-free-region bounds on the shifted contour give only powers of `log T`. Thus their horizontal and vertical integrals, together with the Perron truncation error, become

\[
\boxed{
\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)\log(1/d)g_N(d)}{\varphi(d)}
=
\mathfrak S(N)
+O\!\left(
(\log R)^C L_2^C e^{-c\sqrt{\log R}}
\right),
}
\tag{3.1}
\]

provided `R` tends to infinity and (2.6) has sufficient absolute slack.

This is the same contour proof as the source, with a sharper estimate at its actual `sigma_1`. It is not a quoted theorem from Huang–Li and therefore remains a **candidate proved lemma pending independent line-by-line audit**.

A clean corollary is: if for some fixed `epsilon>0`

\[
\boxed{
\log R\ge (\log\log N)^{2+\epsilon},
}
\tag{3.2}
\]

then the error in (3.1) is

\[
O_A((\log N)^{-A})
\]

for every fixed `A>0`. Indeed `sqrt(log R)>=L_2^{1+epsilon/2}`, which dominates `A L_2`.

More quantitatively, `log R=C_A L_2^2` with a sufficiently large constant depending on the requested `A` should already suffice.

## 4. Independent analogue for Huang–Li Lemma 1

Define

\[
F_N(s)
=\sum_{\substack{d\ge1\\(d,N)=1}}
\frac{\mu(d)}{\varphi(d)d^s}
=
\prod_{p\nmid N}
\left(1-\frac1{(p-1)p^s}\right).
\]

Factor

\[
F_N(s)=\zeta(s+1)^{-1}H_N(s),
\tag{4.1}
\]

where

\[
H_N(s)=
\prod_{p\mid N}(1-p^{-s-1})^{-1}
\prod_{p\nmid N}
(1-p^{-s-1})^{-1}
\left(1-\frac1{(p-1)p^s}\right).
\tag{4.2}
\]

The second product is absolutely analytic in a fixed neighborhood to the left of zero; the only growing `N`-dependence is the first product. Exactly the argument of Section 2 gives, on the contour (1.2),

\[
|H_N(s)|+|H_N'(s)|\ll L_2^C.
\tag{4.3}
\]

Also

\[
H_N(0)=\mathfrak S(N).
\tag{4.4}
\]

Applying Perron to `F_N(s)R^s/s^2` and shifting across `s=0` gives the weighted residue `H_N(0)`, while `F_N(s)R^s/s` gives no residue because `1/zeta(s+1)` has a zero at zero. Thus the same zero-free-region contour gives

\[
\boxed{
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)}{\varphi(d)}\log\frac Rd
=
\mathfrak S(N)
+O\!\left((\log R)^C L_2^C e^{-c\sqrt{\log R}}\right),
}
\tag{4.5}
\]

and

\[
\boxed{
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)}{\varphi(d)}
=O\!\left((\log R)^C L_2^C e^{-c\sqrt{\log R}}\right).
}
\tag{4.6}
\]

This is a self-contained candidate strengthening of the Goldston–Yıldırım lemma cited by Huang–Li. The original published/cited formulation only states the stronger hypothesis `log N << log R`; (4.5)–(4.6) must therefore be independently audited rather than cited as literature.

## 5. Safe subpower hyperbola

Take for definiteness

\[
\boxed{
\alpha=\exp((\log\log N)^3).
}
\tag{5.1}
\]

Then

\[
\alpha=N^{o(1)},
\qquad
\sqrt{\log\alpha}=(\log\log N)^{3/2},
\]

so (3.2) holds with room.

### Low side

Use Huang–Li's exact `S1` expansion and

\[
B=(\log N)^{A+O(1)}.
\]

The prime progression moduli satisfy

\[
[b^2,d]\le \alpha B^2
=N^{o(1)},
\]

which lies far inside maximal Bombieri–Vinogradov. Their large-`b` bound remains `O(N log^4N/B)`. Their noncoprime term is at most `alpha B polylog(N)=N^{o(1)}` and hence power-negligible. The infinite-`b` coefficient is handled by the strengthened Lemma 2 (3.1). Therefore one expects, unconditionally,

\[
\boxed{
S_1(\alpha)=\mathfrak S(N)N+O_A(N/\log^A N).
}
\tag{5.2}
\]

for every fixed `A`.

### Triangular mean

After swapping the mean, use strengthened Lemma 1 whenever

\[
x_m=\lceil m/\alpha\rceil-1\ge\alpha.
\]

The complementary range satisfies

\[
m\ll\alpha^2
=\exp(2(\log\log N)^3)
=N^{o(1)},
\]

and is therefore negligible against `N/log^A N` by trivial bounds. Hence

\[
\boxed{
M_\triangle(N;\alpha)
=-\mathfrak S(N)C_\mu(N)
+O_A(N/\log^A N).
}
\tag{5.3}
\]

is the candidate subpower analogue of Route006.

### High-k Route011 wedge

For

\[
H\ge\sqrt N(\log N)^{R(A)},
\]

Route011 has `D=N/H<=sqrtN/log^R`. Its actual AP moduli after the squarefree expansion remain `q=dgc^2<=D polylog`, hence maximal BV applies as before.

In Route011's corrected main-term formula the potentially delicate `V_N` terms occur at `D,D/2`, still root-scale; the lower `alpha` endpoint enters only the `U_N(alpha)` term in the case `D>=2alpha`, which is automatic here. Even the trivial bound on that lower contribution is

\[
H\,|U_N(\alpha)|
\ll \sqrt N\,\alpha\,(\log N)^{O(1)}
=N^{1/2+o(1)},
\]

hence negligible to arbitrary logarithmic order relative to `N`. Thus Route011 does not require a new subpower zero-free estimate at its lower endpoint.

Consequently the repaired high-`k` wedge should survive unchanged.

## 6. Consequence for Route060

With (5.1), the exact unique-small-prime dilation pairing of Route060 has

\[
|C_e+C_{pe}|=\log p\le\log\alpha=(\log\log N)^3.
\tag{6.1}
\]

Compared with an individual derivative coefficient `Theta(log N)`, this is the gain

\[
\boxed{
\frac{(\log\log N)^3}{\log N},
}
\tag{6.2}
\]

which is essentially a full logarithm up to iterated-log factors.

This is the main reason the strengthened zero-free uniformity matters: a fixed-power `alpha=N^eta` gave only a fixed constant gain `eta`, whereas the subpower hyperbola makes the exact divisor-lattice pairing analytically significant.

## 7. What is still not proved

Even if (3.1), (4.5), and (4.6) survive independent audit, Goldbach does not follow automatically.

1. The physical p-dilation identity crosses complementary-modulus blocks; centered means do not pair exactly.
2. Complements with multiple prime factors below `alpha` have boundary terms where multiplying by a small prime crosses the hyperbola; they require a separate divisor-lattice/Buchstab analysis.
3. An absolute bound for the complete surviving small-factor sector has not yet been proved.
4. It is not yet shown that the nearly-one-log coefficient gain survives all scale-volume and centering losses.

## 8. Classification

- source Huang–Li stated condition `log N << log R`: **literature**;
- source proof's crude `exp((log N)^(1/4))` bound: **verified directly**;
- sharper actual-contour bounds (2.4)–(2.5): **new candidate lemma**;
- strengthened Lemma 2 under `sqrt(logR)>>loglogN`: **new candidate lemma**;
- independently rederived strengthened Lemma 1: **new candidate lemma**;
- safe choice `alpha=exp((loglogN)^3)`: **candidate subpower hyperbola**;
- S1 and triangular mean with this alpha: **candidate, strongly reduced to standard BV + strengthened coefficient lemmas**;
- Route011 high-k wedge survives: **candidate/probable; lower-alpha contribution is power-negligible**;
- Route060 derivative gain becomes `(loglogN)^3/logN`: **proved algebraically conditional only on choosing this alpha**;
- centered/full-sector closure: **open**;
- Goldbach conjecture: **open**.

## Bottom line

The fixed-power restriction in Route059 appears to be an artifact of the published coefficient-lemma statement, not of Huang–Li's actual contour. Sharpening the `N`-Euler-factor estimate on the contour they really use suggests that a hyperbola as low as

\[
\alpha=\exp((\log\log N)^3)
\]

still supports arbitrary logarithmic accuracy in both coefficient lemmas and hence in the Route006 low side and triangular mean. If independently verified, this turns Route060's exact small-factor dilation pairing from a constant-factor improvement into an almost-full-logarithm improvement. The remaining obstacle would then be genuinely the centered packet / multiple-small-factor boundary structure, rather than the size of the derivative coefficient.