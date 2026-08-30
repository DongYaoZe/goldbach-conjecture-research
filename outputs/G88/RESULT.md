# G88 RESULT — counterexample support does not deplete the canonical low-complement Omega=3 cell

Date: 2026-08-29  
Durable child: `goldbach-g88-260829`  
Logical session: `s_21225302189b28584b37d715`

**Verdict: NO UNIFORM SUPPORT GAIN.** Assuming only that `N` is a sufficiently large Goldbach counterexample and using all exact support information proved in Routes010/012/013/014, the canonical Route053 low-complement `Omega=3` proper-prime cell is **not quantitatively depleted**. In the hard primorial-like support regime the forced small prime divisors of `N` actually increase the exact two-linear-form singular factor, while the least-missing-prime cutoff is far below the canonical factor shells and removes none of them. Consequently the support data do not yield a fixed one-sided constant below the Route010 dyadic budget. Goldbach remains open.

A useful quantitative obstruction emerges. If a matching dangerous subfunctional is bounded only in the natural form

\[
W(N)\le (C+o(1))\,\mathfrak S(N)\frac{N}{\log^2N},
\]

then comparison with the actual support-coupled parent witness requires

\[
\boxed{
C<C_{\rm crit}(N):=
(1-\mathcal A(N))\frac{\log^2N}{J_q},
}
\]

where `q=q(N)` is the least missing odd prime and `J_q` is G45's exact positive number of potentially relevant low dyadic blocks. Along primorial-like support,

\[
\boxed{
C_{\rm crit}(N)\sim\frac{2\log2}{\log\log N}\to0.
}
\]

Thus **no fixed positive constant multiplying the natural `N`-specific singular factor can uniformly close the parent budget in the worst support regime.** Any successful continuation must obtain cancellation beyond a positive prime-pair main term, use a larger signed reorganization, or discover genuinely new information about Goldbach counterexamples not contained in Routes010–014.

No Lean/lake command was run. No push was performed. This child wrote only under `outputs/G88/`.

---

## 1. Exact object under attack

Route053's reciprocal physical pairing is legal on the mutual-high root sector. For a squarefree ordered canonical complement

\[
m=p_1p_2p_3,
\qquad p_1<p_2<p_3,
\]

with both `p1p2>alpha` and `p3>alpha`, the mutual-high factorizations have total coefficient

\[
-\log(p_1p_2)+\log p_3
=\log\frac{p_3}{p_1p_2}.
\]

The three remaining high-divisor terms have complementary moduli

\[
k=1,p_1,p_2
\]

and coefficients

\[
+\log(p_1p_2p_3),
\quad -\log(p_2p_3),
\quad -\log(p_1p_3).
\]

Hence they combine exactly to

\[
\boxed{-\log p_3.}
\]

Therefore the isolated canonical low physical remainder is

\[
\boxed{
L_{\rm low}(N)
=-\sum_{\mathcal C(N)}
\Lambda(N-p_1p_2p_3)\log p_3,
}
\tag{1}
\]

with the Route006 moving endpoint, canonical ordering, squarefree support and primitive restrictions inherited from the parent route.

G82 and G83 have now independently verified G80's PNT construction showing that (1) is not uniformly `o(N/log^2N)` over all even `N`. That result still does **not** say that (1) has main-scale size on hypothetical Goldbach counterexamples. G88 asks exactly whether the counterexample support information changes the answer.

There is also an important localization warning. Equation (1) is a **physical recombination**, not one centered Route006 dyadic discrepancy. In particular the exact centered `k=1` discrepancy is zero. Therefore even a sharp estimate for (1) cannot simply be subtracted from the Route010 bad-block budget unless the relevant mean and cross-block allocation are reconstructed. All constant comparisons below are stated with this caveat.

---

## 2. Least missing prime is far below the canonical shells

Let

\[
q=q(N):=\min\{p>2:p\text{ prime},\ p\nmid N\}.
\]

Routes012/G45 prove exactly that every odd prime below `q` divides `N`, and that

\[
\prod_{p<q}p\mid N.
\]

Consequently

\[
\boxed{q\le(1+o(1))\log N.}
\tag{2}
\]

Now take the balanced canonical subcell already responsible for the G80 obstruction,

\[
p_1,p_2=N^{1/4+o(1)},
\qquad p_3=N^{1/2+o(1)}.
\tag{3}
\]

From (2), for every sufficiently large `N`,

\[
q\ll\log N=o(p_1),o(p_2),o(p_3).
\]

Route012's exact support exclusion is

\[
(k,N)=1,\ k>1
\Longrightarrow k\ge q.
\]

But in (3) both relevant low complementary moduli `p1,p2` already satisfy `p_i\gg q`. Thus the least-missing-prime cutoff removes **none** of the canonical quarter-root moduli.

This conclusion holds even in the maximally difficult regime `q\asymp\log N`. There is no possible support phase in which `q` reaches the quarter-root shell, because the primorial divisibility bound itself forbids that.

**Classification: exact support gain from `k>=q` on the balanced G80 cell = zero.**

---

## 3. Prime divisors of N do not thin the proper-prime main branch

Suppose a term in (1) has reflected value

\[
n=N-p_1p_2p_3
\]

an ordinary prime. If some `p_i|N`, then because `p_i|p_1p_2p_3`, we also have

\[
p_i\mid n.
\]

Except for the degenerate possibility that `n` itself is that large prime (or a prime power in the full von Mangoldt support), this contradicts primality. The prime-power/nonprimitive degenerations were already bounded power-negligibly in G78/G80/G81.

Hence the critical proper-prime contribution satisfies

\[
\boxed{(p_1p_2p_3,N)=1.}
\tag{4}
\]

In particular both `k=p1` and `k=p2` automatically lie in the primitive Route006 support.

There is also a crude shell-count proof that no positive-density depletion is available even before using the reflected prime. In a fixed shell `p\asymp N^{1/4}`, the integer `N` can have at most four such distinct prime divisors for all sufficiently large `N`, because five would have product `\gg N^{5/4}>N`. In a fixed `N^{1/2}` shell it can have at most two. PNT gives respectively `\asymp N^{1/4}/\log N` and `\asymp N^{1/2}/\log N` shell primes. Therefore deleting primes dividing `N` changes the canonical shell by a vanishing proportion.

**Classification: divisibility by N gives no logarithmic or fixed-proportion depletion of the critical shell.**

---

## 4. Exact local singular factor: support enhances the pair density

Fix

\[
A=p_1p_2,
\qquad (A,N)=1,
\]

and consider the two linear forms in `t=p3`,

\[
L_1(t)=t,
\qquad
L_2(t)=N-At.
\]

Let `rho(ell)` be the number of roots modulo a prime `ell` of

\[
t(N-At)\equiv0\pmod\ell.
\]

Exactly:

- `rho(2)=1` because `N` is even and `A` odd;
- for odd `ell\nmid AN`, the two distinct roots are `0` and `NA^{-1}`, so `rho(ell)=2`;
- for odd `ell|N`, `N-At\equiv-At`, so only `t=0` occurs and `rho(ell)=1`;
- for odd `ell|A`, `N-At\equiv N\not\equiv0`, so again only `t=0` occurs and `rho(ell)=1`.

Therefore the two-form singular series is

\[
\mathfrak S_A(N)
=2C_2
\prod_{\substack{\ell\mid AN\\\ell>2}}
\frac{\ell-1}{\ell-2}.
\tag{5}
\]

With

\[
a_p:=\frac{p-1}{p-2},
\qquad
\mathfrak S(N)=2C_2
\prod_{\substack{p\mid N\\p>2}}a_p,
\]

(4) gives the exact factorization

\[
\boxed{
\mathfrak S_A(N)
=\mathfrak S(N)a_{p_1}a_{p_2}.
}
\tag{6}
\]

Since `p1,p2=N^{1/4+o(1)}`,

\[
a_{p_1}a_{p_2}=1+O(1/p_1+1/p_2)=1+o(1),
\]

but importantly

\[
a_{p_1}a_{p_2}>1.
\]

Thus the local singular factor is not merely “not depleted”; it is slightly **larger** than the parent Goldbach singular factor.

The role of a small prime dividing `N` is transparent: it changes a generic two-root local obstruction into a one-root obstruction. Every forced small divisor of `N` therefore multiplies the pair singular series by a factor `a_p>1`.

The least missing prime `q` simply fails to contribute that enhancement. Relative to a hypothetical support in which `q` also divided `N`, the local factor changes by

\[
a_q^{-1}=\frac{q-2}{q-1}=1-\frac1{q-1}.
\]

But relative to the **correct N-specific singular factor** `mathfrak S(N)`, there is no extra `q` penalty at all: equation (6) is exact.

A finite check at `N=30030`, `A=17\cdot19` found root count one at `3,5,7,11,13,17,19` and root count two at generic odd primes `23,29`, exactly as (5) predicts.

**Classification: exact local support effect = enhancement, not depletion.**

---

## 5. The least-missing prefix forces the singular factor upward

Since every odd prime below `q` divides `N`, equation (6) implies

\[
\mathfrak S_A(N)
\ge
2C_2\prod_{3\le p<q}\frac{p-1}{p-2}.
\tag{7}
\]

The same Mertens-product calculation audited in G45 gives, as `q\to\infty`,

\[
2C_2\prod_{3\le p<q}\frac{p-1}{p-2}
\sim e^\gamma\log q.
\]

Hence

\[
\boxed{
\mathfrak S_A(N)\ge(e^\gamma-o(1))\log q.
}
\tag{8}
\]

So the more small-prime support a counterexample has, the larger the natural local density factor of the low-complement prime pair becomes.

This is the opposite sign from the hoped-for counterexample-specific depletion.

---

## 6. Primorial-like Route010 extremizers are fully compatible with the G80 shell

The decisive universal question is whether the hard support that minimizes the Route010 margin can coexist with the canonical low cell. It can.

Take the exact primorial support model

\[
N_y:=2\prod_{3\le p\le y}p.
\]

Then

\[
\log N_y=\vartheta(y)=y+o(y),
\]

and its least missing odd prime satisfies

\[
q(N_y)\sim y\sim\log N_y.
\tag{9}
\]

Every prime in the balanced canonical shell satisfies

\[
p_1,p_2\asymp N_y^{1/4}\gg y,
\qquad
p_3\asymp N_y^{1/2}\gg y.
\]

Thus these factors are automatically outside the support of `N_y` and are automatically primitive. Choosing any fixed interior product box, such as the G80 boxes, also leaves power room in the exact triangular inequalities `p1p2>alpha`, `p3>alpha`, and `m<N`.

There is therefore no product-budget incompatibility. The fact that `N` contains all small primes does **not** require the factors of `m=N-n` to lie in that support; in the critical proper-prime sector they must instead be coprime to `N`.

Moreover, for every small `ell|N_y`,

\[
N_y-Ap_3\equiv-Ap_3\not\equiv0\pmod\ell,
\]

so the primorial support makes the reflected linear form automatically avoid every such small prime once `A p3` is primitive.

From (8) and (9),

\[
\boxed{
\mathfrak S_A(N_y)
\sim e^\gamma\log y
\sim e^\gamma\log\log N_y.
}
\tag{10}
\]

The exact support configuration which is worst for the parent Route010 margin is therefore **not hostile to the canonical low cell**. Locally it is favorable to it.

Nothing in Routes010/012/013/014 excludes a hypothetical Goldbach counterexample from having this support regime. Of course the explicit primorial integers `N_y` are not being asserted to be counterexamples; they are witnesses that the necessary support constraints themselves do not rule the regime out.

Finally, Goldbach failure imposes no pointwise contradiction on a term of (1): it forbids `N=prime+prime`, while (1) has

\[
N=(\text{prime})+(p_1p_2p_3),
\]

with a composite second summand.

**Classification: primorial-like extremizer and canonical G80 shell are structurally compatible.**

---

## 7. Sharp support-normalized constant criterion

Let

\[
F(N)=\mathfrak S(N)(1-\mathcal A(N)).
\]

After the audited Route010/011 high-block subtraction, a sufficiently large counterexample forces some actual relevant low dyadic block to satisfy

\[
\mathcal E_{\triangle,H}
\le-(1-o(1))\frac{F(N)N}{J_q},
\tag{11}
\]

where `J_q>=1` is G45's exact dyadic block count.

Suppose, purely for comparison, that a dangerous contribution assigned to the same centered ledger could be bounded by

\[
W(N)
\le(C+o(1))\mathfrak S(N)\frac{N}{\log^2N}.
\tag{12}
\]

Then (12) is strictly below the parent budget (11) only if

\[
C\mathfrak S(N)\frac{N}{\log^2N}
<
\mathfrak S(N)(1-\mathcal A(N))\frac{N}{J_q}.
\]

Cancelling the common factors gives the exact threshold

\[
\boxed{
C<C_{\rm crit}(N)
:=(1-\mathcal A(N))\frac{\log^2N}{J_q}.
}
\tag{13}
\]

This criterion isolates the support issue completely. It shows that comparing a raw decimal sieve constant to `2e^gamma log2` is not the right normalization when the physical bound carries `mathfrak S(N)`.

### Primorial-like value of Ccrit

For `N_y` above,

\[
\mathfrak S(N_y)\sim e^\gamma\log y,
\]

while

\[
1-\mathcal A(N_y)
=1-\prod_{p>y}\left(1-\frac1{p(p-1)}\right)
\sim\frac1{y\log y}.
\]

Since `y\sim\log N_y`, this is

\[
1-\mathcal A(N_y)
\sim\frac1{\log N_y\log\log N_y}.
\tag{14}
\]

Also `q\sim\log N_y` is negligible on the logarithmic scale compared with

\[
H_0=\sqrt N(\log N)^R,
\]

so the exact G45 count has

\[
J_q
\sim\frac{\log N_y}{2\log2}.
\tag{15}
\]

Substituting (14)–(15) into (13),

\[
\boxed{
C_{\rm crit}(N_y)
\sim\frac{2\log2}{\log\log N_y}
\longrightarrow0.
}
\tag{16}
\]

This is the sharpest support-level negative conclusion found in G88.

> In the universal worst support regime, **a fixed positive `C` in front of the natural singular factor is asymptotically too large, no matter how small that fixed constant is.**

Therefore a future improvement from, say, `C=4` to `C=1`, `0.1`, or any other positive absolute constant would still not solve the worst support branch if the estimate retains the natural `mathfrak S(N)` main factor.

This does **not** prove that every conceivable signed reorganization has such a positive main term. It proves that Routes010–014 themselves supply no support mechanism capable of converting the natural positive prime-pair density into the needed uniform constant gap.

---

## 8. Small-q regimes really are easier — but they do not remove the universal obstruction

There is one useful regime distinction.

Because `q` is missing from the support,

\[
1-\mathcal A(N)
\ge1-b_q
=\frac1{q(q-1)}.
\tag{17}
\]

When `\log q=o(\log N)`, G45 gives

\[
J_q
=\left(\frac1{2\log2}+o(1)\right)\log N.
\]

Hence (13) and (17) imply

\[
\boxed{
C_{\rm crit}(N)
\ge(2\log2-o(1))\frac{\log N}{q^2}.
}
\tag{18}
\]

If

\[
q^2=o(\log N),
\]

then the right side tends to infinity. In that regime a hypothetical **whole matching-sector** estimate with a fixed constant in `mathfrak S(N)N/log^2N` units would indeed sit comfortably below the enlarged Route013/014 parent budget.

This is genuine support leverage, but it does not close G88 for two reasons.

1. G78/G79 found no fixed-constant `N/log^2N` bound for the **entire** canonical low remainder after the allowed factor-scale aggregation; the generic positive two-form sieve returns to an `N/log N` endpoint for the broad low sector.
2. The universal counterexample argument must also handle the large-`q` branch, especially `q\asymp\log N`, where (16) shows the admissible fixed constant collapses to zero.

So the correct conclusion is not “support never changes the budget.” It does. The correct conclusion is:

\[
\boxed{
\text{support gives no uniform gain capable of killing the G80 low remainder in all allowed counterexample regimes.}
}
\]

The primorial-like branch remains the hard obstruction.

---

## 9. Why the counterexample hypothesis supplies no additional pointwise depletion here

The support routes encode exact necessary arithmetic consequences of being an even target and of optimizing the counterexample margin. The remaining Goldbach-counterexample statement is

\[
G(N)=0,
\]

meaning there is no representation of `N` as a sum of two primes.

The G80 cell asks instead for

\[
N=p+p_1p_2p_3.
\]

These are different representation problems. The existence of a prime reflected value `N-p1p2p3` does not produce a Goldbach representation because `p1p2p3` is composite.

Thus the bare counterexample hypothesis provides no direct termwise exclusion of (1). A quantitative depletion would require a **new theorem connecting failure of prime+prime representations to scarcity of prime+balanced-P3 representations** in this exact Route006 geometry.

No such theorem is contained in Routes010–014, and none of the checked current theorem interfaces in G78/G79/G81 supplies it.

The strongest statement justified here is therefore a support insufficiency theorem, not an impossibility theorem for every conceivable counterexample-specific argument.

---

## 10. Primary-source theorem interfaces do not change the support verdict

Two relevant cached primary sources were checked directly.

### Assing–Blomer–Li, Uniform Titchmarsh divisor problems

Theorem `PrimeAp` allows a residue numerator as large as `x^{1+delta}` and moduli slightly beyond the square-root level, confirming that a large Goldbach-sized residue is not intrinsically forbidden. But its displayed theorem sums unweighted over all moduli; it does not isolate an arbitrary balanced-semiprime coefficient sequence `A=p1p2` while also imposing the prime quotient `p3`.

The paper's Titchmarsh asymptotics explicitly retain a nonzero main term. Strong distribution controls an error term; it does not erase a natural positive shifted-prime/divisor density.

### Maynard, Uniform residue classes

The cached primary `Uniform.tex` confirms:

- the fully uniform weak theorem requires one modulus factor near at most `x^{1/10}`;
- the good-error theorem uses a genuine three-factor modulus with a small factor window;
- the paper explicitly notes that balanced convolution configurations are not completely covered by the uniform estimates and require extra residue restrictions.

Thus the theorem-interface picture from G81 remains valid. More importantly, none of these theorems introduces a support depletion factor that could overturn equations (6), (10), or (16).

---

## 11. G80/G81 conflict status after G82/G83

At the beginning of this task G82/G83 were not yet available. Before finalization G82 completed and was read in full.

G82 independently verifies G80's four-prime PNT averaging construction, including canonical support, moving endpoints, sign, reindexing, constants and infinitude. It confirms that there is an absolute `c>0` and infinitely many even `N` with

\[
L_{\rm low}(N)\le-c\frac{N}{\log^2N}.
\]

Thus G81 was correct about the difficulty of a prescribed fixed target, but incorrect if its language was read as retracting the all-even uniform obstruction.

G83 also completed before G88 was frozen and was read in full. It independently proves the same all-even obstruction, with explicit limsup constant at least `1.3083757884e-5`, and likewise stresses that this is not a theorem on Goldbach counterexamples. Thus both independent replications G82 and G83 support the G80/Route054 premise used here.

---

## 12. Final classification

| Claim | G88 verdict |
|---|---|
| `q(N)<= (1+o(1))log N` on the Route012 support | **proved/audited input** |
| `q` reaches the quarter/root canonical shells | **refuted; impossible asymptotically** |
| support exclusion `k>=q` removes `k=p1,p2` | **no** |
| proper-prime canonical mass can have many `p_i|N` | **no; critical branch is primitive, degenerations negligible** |
| divisors of N remove a positive proportion of the canonical shell | **refuted** |
| exact fixed-`A` pair singular factor | **`mathfrak S_A(N)=mathfrak S(N)a_{p1}a_{p2}`** |
| N-support locally depletes this pair density | **refuted; it enhances it** |
| least-missing q gives an extra N-specific local penalty beyond `mathfrak S(N)` | **no** |
| forced prefix implies `mathfrak S_A(N) >= (e^gamma-o(1))log q` | **proved asymptotically** |
| primorial-like Route010 support is incompatible with the canonical G80 cell | **refuted** |
| primorial-like local factor | **`~e^gamma loglog N`** |
| exact constant criterion for a `C mathfrak S(N)N/log^2N` matching bound | **`C < (1-Acal(N))log^2N/J_q`** |
| primorial-like critical constant | **`~2 log2/loglog N -> 0`** |
| any fixed positive singular-normalized constant uniformly beats the parent budget | **refuted in the worst support regime** |
| small `q` can enlarge the parent budget | **yes; quantitatively (18)** |
| current full low-sector estimates exploit that enough to close all regimes | **no** |
| isolated `L_low` is itself one centered Route010 block | **no; physical/centered bookkeeping mismatch** |
| G80 all-even uniform little-o obstruction | **verified independently by G82 and G83** |
| G80 obstruction automatically holds on Goldbach counterexamples | **not proved** |
| Goldbach failure directly forbids `prime + P3` terms | **no** |
| Routes010–014 alone force counterexample-specific depletion of `L_low` | **NO** |
| a larger signed/cross-sector counterexample-specific theorem could still work | **open** |
| Goldbach conjecture | **open** |

---

## Bottom line

The hoped-for support attack fails in the universal hard regime.

A hypothetical counterexample necessarily has a least missing odd prime `q<= (1+o(1))log N`, but the canonical G80 factors live at powers `N^{1/4}` and `N^{1/2}`, so they are far above `q`. The proper-prime branch is automatically coprime to `N`, and the exact two-form singular factor is

\[
\mathfrak S_A(N)=\mathfrak S(N)(1+o(1)),
\]

with a factor slightly **greater** than one. Primorial-like support — the regime that makes the Route010 parent margin smallest — is completely compatible with the canonical shell and raises the pair singular factor to order `loglog N`.

After normalizing against the actual support-coupled parent witness, the maximum allowable fixed singular-normalized constant is

\[
C_{\rm crit}(N)
=(1-\mathcal A(N))\frac{\log^2N}{J_q},
\]

and on the primorial-like branch

\[
C_{\rm crit}(N)
\sim\frac{2\log2}{\log\log N}\to0.
\]

So **there is no fixed positive one-sided constant supplied by support alone that lies below the parent dyadic budget uniformly over all allowed counterexample supports.** The least-missing-prime machinery helps in smaller-`q` regimes, but it cannot eliminate the primorial-like worst case.

The next viable parent move must therefore be genuinely different: preserve cancellation with other physical sectors, exploit information about Goldbach counterexamples beyond divisor support, or prove a signed theorem whose main term does not carry the natural positive `mathfrak S(N)` factor. G88 finds no support-only closure and makes no claim of proving Goldbach.


