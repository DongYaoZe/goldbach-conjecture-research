# G98 RESULT — independent hostile audit of variable-alpha Route006

Date: 2026-08-29

## Executive verdict

**Fixed-power verdict:** Route059's analytic claims for

\[
\alpha=N^\eta,\qquad 0<\eta<\tfrac12
\]

survive this independent audit. In particular, for the stress value \(\eta=1/100\):

1. the low-divisor term \(S_1(\alpha)\) is unconditionally evaluable by classical maximal Bombieri–Vinogradov with arbitrary fixed logarithmic saving;
2. the exact triangular mean remains
   \[
   M_\triangle(N;\alpha)=-\mathfrak S(N)C_\mu(N)+O_{A,\eta}(N/\log^A N);
   \]
3. the coprimality-aware repaired Route011 argument removes every dyadic block
   \[
   H\ge \sqrt N(\log N)^{R(A)}
   \]
   to arbitrary fixed logarithmic accuracy, even though \(K=N^{1-\eta+o(1)}\);
4. after summing the \(O(\log N)\) high-\(k\) blocks with one extra logarithm of saving, a counterexample witness is still forced below \(\sqrt N\) times a fixed power of \(\log N\);
5. no endpoint, finite/infinite Euler-product extension, noncoprime term, small-\(x_m\) range, or \(V_N\)-constant cancellation fails merely because \(\eta=1/100\).

The dependence on \(\eta\) is not uniform as \(\eta\downarrow0\), and the asymptotic threshold may be enormous. The statement is for each **fixed** \(\eta>0\).

**Polylogarithmic verdict:** taking \(\alpha=(\log N)^C\) is **not justified by the present method, even at the weaker \(N/\log N\) accuracy** for any fixed \(C\). The obstruction is already present in the \(S_1\) Euler-product completion: Huang–Li Lemma 2 requires \(\log N\ll\log R\), which fails for \(R=(\log N)^C\). Even if one formally ignored the uniformity failure, its zero-free-region scale

\[
e^{-c\sqrt{\log R}}
=e^{-c\sqrt{C\log\log N}}
\]

is much larger than \(1/\log N=e^{-\log\log N}\). The same obstruction returns in Route011 for top blocks with \(D=N/H\asymp\alpha\). This is a failure of the available proof, not a proof that a different polylogarithmic method is impossible.

The exact rough-composite annihilation in Route059 remains valid. It is a physical-support lemma only and does not resolve the surviving small-factor sector or prove Goldbach.

## 1. Inputs independently checked

I read the research protocol, task G98, Routes005/006/008/011/059, G33/G34/G44 (both RESULT and TRACE), and the local primary TeX for Huang–Li, arXiv:2005.03811v2. In the primary source I checked:

- Lemma 1 (Goldston–Yıldırım coefficient sums);
- Lemma 2 and its proof, including the \(N\)-dependent factor \(h_N(s)\);
- Lemma 3 / the \(S_1\) finite-\(b\) Euler-product completion;
- Section 3.1's \(S_1\) squarefree expansion, \(b\)-tail, noncoprime removal, \(\tau_3\) multiplicity, and Cauchy step;
- the equation-(18) triangular-to-rectangular defect.

No unproved Elliott–Halberstam hypothesis is needed below: the fixed power \(\eta<1/2\) places the ordinary-prime moduli strictly inside classical Bombieri–Vinogradov.

## 2. Exact geometry and finite corroboration

The complementary-divisor transformation remains exactly

\[
S_2(\alpha)=
\sum_{k<K}\mu(k)
\sum_{\substack{n<N-\alpha k\\n\equiv N\pmod k}}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n},
\qquad K=\frac{N-1}{\alpha}.
\]

For \(m=N-n\),

\[
k<m/\alpha
\iff
k\le x_m:=\left\lceil m/\alpha\right\rceil-1.
\]

No rectangularization is used.

I wrote an independent exact-arithmetic checker. After correcting an initial test-generator mistake that included nonsquarefree \(d\) outside the \(\mu(d)\ne0\) support, it passed:

- 168 triangular/wedge identities;
- 20,374 high-\(k\) factorization and AP-endpoint cases;
- 971 exact \(U_N,V_N\) endpoint-decomposition cases.

The initial failure and corrected run are preserved in audit_checks.txt. Computation is corroboration only; the derivations below are the proof.

## 3. \(S_1(N^\eta)\): complete power/log audit

Fix a desired exponent \(A>0\), let

\[
\alpha=N^\eta,\qquad B=(\log N)^{A+4}.
\]

| contribution | independently checked bound | fixed-\(\eta<1/2\) conclusion |
|---|---:|---|
| proper-prime-power/squarefree replacement | \(O(N^{1/2}\log^3N)\) | \(o_A(N/\log^A N)\) |
| physical \(b>B\) tail | \(O(N\log^4N/B)\) | \(O(N/\log^A N)\) |
| \((bd,N)>1\) terms | \(O(\alpha B\log^2N)\) | \(N^\eta\log^{A+6}N=o_A(N/\log^A N)\) |
| strict endpoint/main-length correction | \(O(\alpha B\log N)\) | power-negligible |
| AP modulus | \(q=[b^2,d]\le\alpha B^2\) | \(q\le N^\eta\log^{2A+8}N\) |
| finite-\(b\) main-term extension | \(O(N\log^3N\log\log N/B)\) safely | \(o(N/\log^A N)\) |
| Lemma-2 completion at \(R=\alpha\) | \(O(N e^{-c_\eta\sqrt{\log N}})\) | \(O_{A,\eta}(N/\log^A N)\) |

For the BV term, let \(\beta(P)\) be a logarithmic modulus-loss exponent in a standard maximal Bombieri–Vinogradov theorem with output \(N/\log^P N\). Since \(\eta<1/2\),

\[
N^\eta(\log N)^{2A+8}
\le
\frac{\sqrt N}{(\log N)^{\beta(2A+12)}}
\]

for all sufficiently large \(N\). Huang–Li's grouping gives multiplicity at most \(\tau_3(q)\), and their Cauchy calculation loses six logarithms before taking the square root of the BV input. Instantiating maximal BV with saving \(2A+12\) therefore gives \(O(N/\log^A N)\).

Huang–Li Lemma 3 then applies verbatim because \(R=N^\eta\) satisfies

\[
\log N=\eta^{-1}\log R.
\]

The constants and threshold depend on \(\eta\), but this is allowed for fixed \(\eta\). Thus

\[
\boxed{
S_1(N^\eta)=\mathfrak S(N)N+O_{A,\eta}(N/\log^A N).
}
\]

For \(\eta=1/100\), the worst purely power-saving ratios are of the form

\[
N^{-1/100}(\log N)^C
\quad\text{or}\quad
N^{-49/100}(\log N)^C,
\]

which tend to zero for every fixed \(C\). There is no reversed power inequality, only a very late asymptotic threshold.

## 4. The triangular mean for \(\eta=1/100\)

Write

\[
J_N(m)=
\sum_{\substack{k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}.
\]

Choose

\[
\delta=\frac{1-\eta}{2}.
\]

For \(\eta=1/100\), \(\delta=99/200\) and

\[
\eta+\delta=\frac{101}{200}=0.505<1.
\]

If \(x_m\ge N^\delta\), Huang–Li Lemma 1 applies uniformly because

\[
\log N\le \delta^{-1}\log x_m.
\]

Also \(m/x_m\le 2\alpha\) for large \(x_m\), so

\[
J_N(m)
=-\mathfrak S(N)
+O_\eta(\log N\,e^{-c_\eta\sqrt{\log N}}).
\]

After summing against \(\Lambda(N-m)\), the error is

\[
O_\eta(N\log N\,e^{-c_\eta\sqrt{\log N}})
=O_{A,\eta}(N/\log^A N).
\]

If \(x_m<N^\delta\), then

\[
m<\alpha(N^\delta+1)\ll N^{\eta+\delta}=N^{0.505}.
\]

The crude bound \(J_N(m)\ll\log^2N\) gives \(O(N^{0.505}\log^3N)\), and inserting the omitted range into the singular-series multiple costs at most the same power times fixed logarithms. Both are \(o_A(N/\log^A N)\).

The raw \((k,N)>1\) contribution is bounded by

\[
O(K\log^2N\log\log N)
=
O(N^{1-\eta}\log^2N\log\log N)
=
o_A(N/\log^A N).
\]

Therefore

\[
\boxed{
M_\triangle(N;N^\eta)
=
-\mathfrak S(N)C_\mu(N)
+O_{A,\eta}(N/\log^A N).
}
\]

The floor \(x_m=\lceil m/\alpha\rceil-1\), the strict condition \(k<m/\alpha\), and the top cutoff \(k<K\) introduce no missing endpoint. For contributing \(n\ge2\), \(m\le N-2\), so \(k<m/\alpha<K\).

## 5. High-\(k\) Route011 with lowered \(\alpha\)

Fix one dyadic block \(k\asymp H\) with

\[
H\ge\sqrt N(\log N)^R,\qquad D:=N/H.
\]

The physical \(d\)-range is \(\alpha<d<D\), and

\[
D\le\frac{\sqrt N}{(\log N)^R}.
\]

On squarefree support, writing \(b=gc\) with \(g=(b,d)\) gives exactly

\[
k=gc^2\ell,\qquad q=dgc^2=[d,b^2].
\]

The prime interval is

\[
\max(0,N-2dH)<n\le N-dH,\qquad n\equiv N\pmod q,
\]

whose endpoints are independent of \(g,c\).

### 5.1 Error budget

Choose

\[
G=(\log N)^u,\quad C=(\log N)^v,\quad
u=v=A+8,
\]

and ask maximal BV for saving \(B_{\rm BV}=2A+20\).

| contribution on one \(H\)-block | bound |
|---|---:|
| block mean | \(O(N\log N\,e^{-c\sqrt{\log N}})\) |
| raw noncoprime terms | \(O(D\log^3N)\le O(\sqrt N\log^3N)\) |
| \(g>G\) tail | \(O(N\log^3N/G)\) |
| \(c>C\) tail | \(O(N\log^3N/C)\) |
| truncated AP modulus | \(q\le DGC^2\) |
| weighted BV error | \(O(N\log^{6-B_{\rm BV}/2}N)=O(N/\log^{A+4}N)\) |
| corrected AP main term | \(O_\eta(N e^{-c_\eta\sqrt{\log N}})\) |

If

\[
R\ge \beta(2A+20)+u+2v
\]

with any fixed extra slack, then \(DGC^2\) is in maximal BV. None of these estimates worsens when the lower endpoint \(\alpha\) is moved from root scale to \(N^\eta\).

### 5.2 The dangerous \(V_N\) constant really cancels

After removing noncoprime progressions, the restrictions

\[
(d,N)=1,\qquad(c,N)=1
\]

must be retained. The corrected Euler product is

\[
\mathcal A(N)h(d),
\qquad
h(d)=\prod_{p\mid d}
\left(1-\frac1{p(p-1)}\right)^{-1}.
\]

Define

\[
U_N(R)=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}\mu(d)h(d)\log d,
\]

\[
V_N(R)=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)h(d)\log d}{d}.
\]

The correct estimates are

\[
U_N(R)\ll_\eta R e^{-c_\eta\sqrt{\log R}},
\]

\[
V_N(R)=-\mathfrak S(N)+O_\eta(e^{-c_\eta\sqrt{\log R}})
\]

for every \(R\ge\alpha=N^\eta\). The \(V_N\) sum does **not** tend to zero.

Let \(D=N/H\). If \(D\ge2\alpha\), the exact main coefficient is

\[
H\{U_N(D/2)-U_N(\alpha)\}
+N\{V_N(D)-V_N(D/2)\}
-H\{U_N(D)-U_N(D/2)\}.
\]

If \(\alpha<D<2\alpha\), it is

\[
N\{V_N(D)-V_N(\alpha)\}
-H\{U_N(D)-U_N(\alpha)\}.
\]

In both cases the two copies of \(-\mathfrak S(N)\) cancel. Every cutoff is at least \(N^\eta\), so every zero-free-region remainder has arbitrary fixed logarithmic saving. Also \(HR\le HD=N\) for the \(U_N\) endpoints, so no hidden \(H\alpha\) loss appears.

This remains valid as \(D\downarrow\alpha\). If the integer \(d\)-range becomes empty, the exact expression is zero. At \(d=D\), the physical weight \(N-dH\) is zero, so a strict-versus-closed upper convention creates no term. At \(d=D/2\), the two piecewise weights agree.

Thus

\[
\boxed{
H\ge\sqrt N(\log N)^{R(A)}
\Longrightarrow
\mathcal E_{\triangle,H}(N;N^\eta)
=O_{A,\eta}(N/\log^A N).
}
\]

## 6. Counterexample witness remains below root times polylog

Route008 supplies a negative counterexample witness of order \(N/\log^2N\) on some dyadic block after the global decomposition. There are only \(O(\log N)\) dyadic \(k\)-blocks even when \(K=N^{1-\eta+o(1)}\).

Apply the high-\(k\) estimate with two extra logarithms of saving. The sum of all blocks with

\[
H\ge\sqrt N(\log N)^R
\]

is then \(o(N/\log^2N)\). Consequently those blocks cannot carry the required negative mass, and a counterexample witness must satisfy

\[
\boxed{
H<\sqrt N(\log N)^R.
}
\]

Lowering \(\alpha\) enlarges the number and extent of high complementary moduli, but it does not move the unresolved witness above the root/polylog band.

## 7. Exact rough-composite localization

For squarefree composite \(m>1\),

\[
W_{\rm low,\alpha}(m)+W_{\rm high,\alpha}(m)=\Lambda(m)=0.
\]

If \(P^-(m)>\alpha\), the only divisor \(d\le\alpha\) is \(1\), whose logarithm is zero. Hence

\[
W_{\rm low,\alpha}(m)=W_{\rm high,\alpha}(m)=0.
\]

For \(\eta=1/100\), every surviving squarefree composite physical complement has a prime factor

\[
p\le N^{1/100}.
\]

Prime complements at a Goldbach counterexample force the other von-Mangoldt-supported summand to be a proper prime power; the already present proper-prime-power bookkeeping is \(O(N^{1/2}\operatorname{polylog}N)\).

This does **not** make the centered contribution of the rough sector vanish: its subtracted mean is a restricted shifted prime–Möbius correlation. Nor may one rewrite all surviving composites as \(-W_{\rm low}\) and re-evaluate them without reconstructing the original low/high cancellation. Route059's circularity and wrong-variable-side warnings are correct.

## 8. Why fixed polylogarithmic \(\alpha\) does not close at \(N/\log N\)

Let

\[
\alpha=(\log N)^C
\]

with fixed \(C>0\).

Some pieces still work:

- the triangular algebra is exact;
- the \(S_1\) AP moduli are far inside BV;
- physical \(b\)-tails and noncoprime terms can be made \(o(N/\log N)\);
- the global triangular mean can still avoid small \(x_m\) by splitting at \(x_m=N^\delta\).

But two decisive coefficient completions fail.

### 8.1 \(S_1\) already fails

Huang–Li Lemma 2 assumes \(\log N\ll\log R\). Its proof bounds the \(N\)-dependent Euler factor by

\[
\exp(O((\log N)^{1/4}))
\]

and absorbs it into the negative zero-free-region exponent only when \(\log N\le C_0\log R\). For \(R=(\log N)^C\),

\[
\log R=C\log\log N,
\]

so this hypothesis is false.

Even pretending the formal remainder \(e^{-c\sqrt{\log R}}\) were uniform gives

\[
e^{-c\sqrt{C\log\log N}}
\not=o(1/\log N).
\]

Therefore the \(S_1\) main coefficient is not known to equal \(\mathfrak S(N)\) to the \(1/\log N\) precision required by Route008.

### 8.2 Top high-\(k\) blocks fail for the same reason

When \(H\) approaches

\[
K=N/(\log N)^C,
\]

the upper \(d\)-endpoint \(D=N/H\) approaches \(\alpha\). The corrected \(U_N,V_N\) main-term argument then needs coefficient estimates at polylogarithmic cutoffs. The singular-series constants still cancel algebraically, but the available error estimates are much larger than \(1/\log N\), and their uniform \(N\)-dependence is not controlled by Huang–Li's proof.

Thus the current high-\(k\) argument cannot exclude every block above \(\sqrt N\operatorname{polylog}N\) for polylogarithmic \(\alpha\).

A new uniform coefficient theorem substantially stronger at \(R=(\log N)^C\), or a different cancellation mechanism that avoids individual completion of these partial Euler products, would be needed.

## 9. Final classification

| claim | G98 classification |
|---|---|
| exact triangular/complementary-divisor identities | **proved_lemma** |
| \(S_1(N^\eta)=\mathfrak S(N)N+O_{A,\eta}(N/\log^A N)\), fixed \(0<\eta<1/2\) | **proved_lemma from classical maximal BV + Huang–Li Lemma 2** |
| triangular mean formula for fixed \(\eta>0\) | **proved_lemma** |
| repaired Route011 high-\(k\) estimate for fixed \(\eta>0\) | **survives hostile audit; proved modulo the standard cited zero-free-region coefficient bound for \(U_N\)** |
| counterexample witness remains below \(\sqrt N(\log N)^R\) | **proved consequence of Route008 witness + repaired high-\(k\) lemma** |
| rough squarefree composite annihilation | **proved exact pointwise** |
| polylogarithmic \(\alpha\) closes even at \(N/\log N\) by current machinery | **not justified / current method fails** |
| polylogarithmic \(\alpha\) is impossible by every method | **not proved; open** |
| surviving small complement factor is handled by Route033 | **refuted: wrong variable side** |
| Goldbach conjecture | **open** |

## Bottom line

The fixed-power lowering in Route059 is analytically safe. At \(\eta=1/100\), every newly enlarged raw range is paid for by a genuine fixed power of \(N\), while all coefficient cutoffs remain fixed powers and therefore retain arbitrary logarithmic completion. The feared high-\(k\) witness does not escape above \(\sqrt N\) times a fixed polylogarithm.

The meaningful gain is exactly the advertised physical support localization to complements with a prime factor \(\le N^{1/100}\). It is not a proof of Goldbach. The tempting further descent to \(\alpha=(\log N)^C\) is where the fixed-power argument genuinely breaks: the primary-source coefficient lemmas lose both their stated uniformity and the \(1/\log N\) rate.
