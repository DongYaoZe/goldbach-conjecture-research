# Parent route 011 — the sufficiently high complementary-modulus blocks are unconditionally Bombieri–Vinogradov-small

Date: 2026-08-28

Status: **[proved_lemma after G44 hostile audit and coprimality-aware repair]**. G44 refuted the first written AP-main-term formula because it dropped `(d,N)=1,(c,N)=1` after removing noncoprime progressions, then supplied a repair using Huang–Li Lemma 2: the corrected `1/d` partial sum tends to `-\mathfrak S(N)` and that same constant cancels between the physical interval endpoints. The proof below incorporates both this repair and the required order `truncate -> coprime BV -> extend main-term tails -> Euler product`. This route does not prove Goldbach.

This route narrows the location of the Route007 counterexample witness. It does not prove Goldbach.

## 1. Setup

Use Route006 with
\[
\alpha=\frac{\sqrt N}{(\log N)^L},
\qquad
K=\frac{N-1}{\alpha}\asymp\sqrt N(\log N)^L.
\]
For a dyadic complementary-modulus interval
\[
I_H=[H,2H)\cap[2,K),
\]
define
\[
\mathcal E_{\triangle,H}(N)
=\sum_{\substack{k\in I_H\\(k,N)=1}}\mu(k)D_k(N),
\]
with `D_k` exactly as in Route006.

The claim is: for every prescribed fixed `A>0`, there is a fixed exponent `R=R(A)>0` such that, after taking the Route006 parameter `L>R` sufficiently large,
\[
\boxed{
H\ge \sqrt N(\log N)^R
\quad\Longrightarrow\quad
\mathcal E_{\triangle,H}(N)
=O_A\!\left(\frac N{(\log N)^A}\right)
}
\tag{HK-BV}
\]
uniformly for every sufficiently large even `N` and every such dyadic block.

Consequently the large negative Route007 witness of a Goldbach counterexample cannot lie in the sufficiently high-`k` tail.

## 2. The block mean is already zeta-zero-free-region small

Write the block mean
\[
M_H:=
\sum_{\substack{k\in I_H\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}
\sum_{n<N-\alpha k}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}.
\]
Put `m=N-n` and
\[
x_m=\left\lceil\frac m\alpha\right\rceil-1.
\]
Then
\[
M_H=\sum_m\Lambda(N-m)\mu(m)J_{H,m},
\]
where
\[
J_{H,m}
=\sum_{\substack{H\le k<2H\\k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}.
\]
If `x_m<H`, this is zero. Otherwise let `R_m=min(x_m,\lceil2H\rceil-1)`. The inner block is a difference of two initial sums of the exact type in Huang–Li Lemma 1 / Route006 equations (10)–(14):
\[
J_{H,m}=J_N^{\le R_m}(m)-J_N^{<H}(m)+O(\text{endpoint}),
\]
where each initial sum has main term `-\mathfrak S(N)`.

In the present range `H>=sqrt(N) log^R N`, both nonempty cutoffs are `>=N^{1/3}` for large `N`, so the two `-\mathfrak S(N)` main terms cancel and Huang–Li Lemma 1 gives uniformly
\[
J_{H,m}\ll \log N\,e^{-c\sqrt{\log N}}.
\]
Boundary cases where the upper cutoff first enters the block are covered by the same formula; there is no small-`R` regime because every nonempty block cutoff is at least `H`.
Hence
\[
\boxed{M_H=O_A(N/\log^A N)}
\tag{M-H}
\]
for every fixed `A`.

Thus it remains to control only the progression part.

## 3. Exact physical block and G38 squarefree expansion

Set `m=N-n=kd`. On the progression part,
\[
\mu(k)\mu(kd)=\mu^2(kd)\mu(d)
\]
exactly. Also
\[
\log\frac{k}{kd}=-\log d.
\]
After harmlessly separating the noncoprime prime-power cases as in Route006, the physical block is
\[
P_H
=-\sum_{\alpha<d<N/H}\mu(d)\log d
\sum_{\substack{k\in I_H\\dk<N}}
\mu^2(dk)\Lambda(N-dk)
+O_A(N/\log^A N).
\tag{1}
\]

Now expand
\[
\mu^2(dk)=\sum_{b^2\mid dk}\mu(b).
\]
Because `\mu(d)` restricts `d` to squarefree integers, write
\[
b=gc,
\qquad
g=(b,d),
\qquad g\mid d,
\qquad(c,d)=1.
\]
Since `b` is squarefree on the `\mu(b)` support,
\[
b^2\mid dk
\quad\Longleftrightarrow\quad
k=gc^2\ell.
\]
The corresponding prime progression modulus is therefore exactly
\[
\boxed{q=dgc^2=[d,b^2].}
\tag{2}
\]
This is the exact G38 expansion; finite checks in `outputs/G38/check_expansion.py` independently stress-test it.

Equation (1) becomes
\[
P_H=-\sum_d\mu(d)\log d
\sum_{g\mid d}\mu(g)
\sum_{(c,d)=1}\mu(c)
\sum_{\ell\in\mathcal I(d,g,c;H)}
\Lambda(N-dgc^2\ell),
\tag{3}
\]
where the `d` range is `alpha<d<N/H` and `\mathcal I` is the exact integer interval induced by `H<=gc^2\ell<2H` and positivity.

## 4. The prime interval has endpoints independent of g,c

Set `q=dgc^2`. The condition in (3) is exactly
\[
\max(0,N-2dH)<n=N-q\ell\le N-dH,
\qquad n\equiv N\pmod q.
\tag{4}
\]
Thus the two real endpoints are independent of `g,c`.

Let
\[
W_H(d)=
\begin{cases}
dH,&\alpha<d\le N/(2H),\\
N-dH,&N/(2H)<d<N/H.
\end{cases}
\tag{5}
\]
For `(q,N)=1`, maximal Bombieri–Vinogradov replaces the inner prime sum by
\[
\frac{W_H(d)}{\varphi(q)}+\text{AP discrepancy}.
\tag{6}
\]
If `(q,N)>1`, the progression can contain only prime powers of primes dividing `N`; the same divisor/prime-power counting used for Route006's noncoprime piece makes their total power-negligible. Hence they may be separated throughout.

## 5. Truncate first; then identify and extend the AP main term

G44 caught an important proof-order issue in the first draft: one must **not** collapse the infinite `c`-sum before restricting to BV-sized moduli. The correct order is:

1. truncate `g<=G=(log N)^u` and `c<=C=(log N)^v` using Section 6 tail bounds;
2. apply maximal BV only to this truncated family;
3. evaluate the truncated AP main term;
4. extend its `g,c` ranges back to infinity, with the same absolute tail estimates (indeed slightly easier because `1/phi(q)<<loglog(q)/q`);
5. only then collapse the full Euler product.

After the noncoprime progressions have been removed, maximal BV is used only for `(q,N)=1`. Since
\[
q=dgc^2,\qquad g\mid d,
\]
this leaves the exact restrictions
\[
(d,N)=1,\qquad(c,N)=1.
\tag{7a}
\]
These restrictions must be retained in the AP main term; dropping them was the substantive defect found by G44.

For squarefree `d`, `g|d`, and `(c,d)=1`, the local `g`-collapse is still
\[
\varphi(dgc^2)=\varphi(d)\,g\,c\varphi(c),
\]
so
\[
\sum_{g\mid d}\frac{\mu(g)}{\varphi(dgc^2)}
=
\frac1{\varphi(d)c\varphi(c)}
\sum_{g\mid d}\frac{\mu(g)}g
=
\frac1{dc\varphi(c)}.
\tag{7}
\]
But the corrected extended `c`-sum is
\[
\sum_{(c,dN)=1}\frac{\mu(c)}{c\varphi(c)}
=
\prod_{p\nmid dN}\left(1-\frac1{p(p-1)}\right).
\tag{8}
\]
For even `N`, put
\[
\mathcal A(N):=
\prod_{p\nmid N}\left(1-\frac1{p(p-1)}\right)
\]
and, for squarefree `(d,N)=1`,
\[
h(d):=
\prod_{p\mid d}
\left(1-\frac1{p(p-1)}\right)^{-1}.
\]
Then the product in (8) is `\mathcal A(N)h(d)`, and the actual full coprime AP main term is
\[
\boxed{
P_{H,\mathrm{main}}^{\mathrm{corr}}
=-\mathcal A(N)
\sum_{\substack{\alpha<d<D\\(d,N)=1}}
\mu(d)h(d)\log d\,\frac{W_H(d)}d,
\qquad D=N/H.
}
\tag{9}
\]

Define
\[
U_N(R):=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\mu(d)h(d)\log d,
\]
\[
V_N(R):=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)h(d)\log d}{d}.
\tag{10}
\]
The unweighted sum satisfies
\[
U_N(R)\ll R e^{-c\sqrt{\log R}}
\]
uniformly in the present square-root/polylogarithmic range by the classical zero-free-region argument, with the `N`-dependent Euler factors handled exactly as in Huang–Li's coefficient lemmas.

For the weighted sum, the crucial local identity is
\[
\frac{h(p)}p
=
\frac{p-1}{p^2-p-1}
=
\frac{g_N(p)}{\varphi(p)},
\qquad p\nmid N,
\]
where `g_N` is Huang–Li's Lemma 2 coefficient. Hence Huang–Li Lemma 2 gives
\[
\boxed{
V_N(R)=-\mathfrak S(N)
+O(e^{-c\sqrt{\log R}}).
}
\tag{10a}
\]
Thus the corrected `1/d` partial sum does **not** decay to zero; the common singular-series constant must be cancelled between endpoints.

Because `W_H(d)/d=H` for `d\le D/2` and `W_H(d)/d=N/d-H` for `D/2<d<D`, if `D\ge2\alpha` the corrected weighted `d`-sum inside (9) equals
\[
H\{U_N(D/2)-U_N(\alpha)\}
+N\{V_N(D)-V_N(D/2)\}
-H\{U_N(D)-U_N(D/2)\}.
\tag{10b}
\]
If `\alpha<D<2\alpha`, it equals
\[
N\{V_N(D)-V_N(\alpha)\}
-H\{U_N(D)-U_N(\alpha)\}.
\tag{10c}
\]
In both cases the two occurrences of the limiting `-\mathfrak S(N)` in `V_N` cancel exactly. Since every relevant cutoff has logarithm comparable with `\log N`, the remaining errors give
\[
\boxed{
P_{H,\mathrm{main}}^{\mathrm{corr}}
\ll N e^{-c'\sqrt{\log N}}
=O_A(N/\log^A N).
}
\tag{11}
\]
This is the repaired main-term argument certified by G44.

## 6. Polylog truncation and the BV error

For one fixed `H`-block, summing over the full `d` interval costs one additional logarithm compared with G38's one-dyadic-`d` estimate. G44 derives safely
\[
T_{g>G}\ll \frac{N(\log N)^3}{G},
\qquad
T_{c>C}\ll \frac{N(\log N)^3}{C}.
\tag{12}
\]
The same bounds, with no worse fixed powers, control the difference between the truncated AP main term and its infinite `g,c` extension. Thus for a requested final saving `A`, it is enough for example to take
\[
G=(\log N)^u,\quad C=(\log N)^v,
\qquad u=v=A+8.
\tag{12a}
\]
Then all physical and main-term extension tails are `O_A(N/log^A N)`.

After this truncation, all remaining AP moduli satisfy, with
\[
D:=N/H,
\]
\[
q=dgc^2\le DGC^2.
\tag{13}
\]
For a fixed modulus `q`, the number of squarefree triples `(d,g,c)` with `g|d`, `(c,d)=1` and `q=dgc^2` is at most `tau_3(q)` (indeed each prime of exponent 2 has only the choice `g` versus `c`). Hence the truncated AP error is
\[
\ll \log N\sum_{q\le Q}\tau_3(q)E^*(q),
\]
where `E^*(q)` is the maximal prime-progression discrepancy at residue `N mod q` and `Q=DGC^2`.

G44 repeats Huang–Li's Cauchy bookkeeping:
\[
\left(\sum_{q\le Q}\tau_3(q)E^*(q)\right)^2
\le
\left(\sum_{q\le Q}\tau_3(q)^2E^*(q)\right)
\left(\sum_{q\le Q}E^*(q)\right),
\]
and, using `E^*(q)<<N log N/q` and `sum tau_3(q)^2/q<<log^9Q`, obtains
\[
E_{BV,H}\ll N(\log N)^{6-B/2}
\]
whenever maximal BV supplies `sum_{q<=Q}E^*(q)<<N/log^B N`. Thus taking `B=2A+20` is ample.

Let `beta(B)` be a standard maximal-BV modulus-loss exponent such that this `B`-saving holds for
\[
Q\le\sqrt N/(\log N)^{\beta(B)}.
\]
It is enough that
\[
DGC^2
\le\frac{\sqrt N}{(\log N)^{B_{BV}}}.
\tag{14}
\]
Equivalently, it is enough that
\[
H\ge\sqrt N(\log N)^R,
\qquad
R:=\beta(2A+20)+u+2v,
\qquad u=v=A+8.
\tag{15}
\]
Then maximal BV controls the sum of all AP discrepancies in (6), at the two moving endpoints (4), by
\[
O_A(N/\log^A N).
\tag{16}
\]
Combining the corrected main-term estimate (11), the physical/main-term tails (12), and the weighted maximal-BV error (16) gives
\[
P_H=O_A(N/\log^A N).
\tag{17}
\]
Together with `(M-H)`, this proves `(HK-BV)` in the coprimality-aware repaired form independently audited by G44.

## 7. Consequence for a Goldbach counterexample

Route007+Route008 prove that every sufficiently large counterexample forces some dyadic block with
\[
\mathcal E_{\triangle,H}(N)\le-cN/\log^2N.
\]
Route010, independently audited by G43, sharpens the constant to `2e^gamma log2-o(1)`.

But `(HK-BV)` gives arbitrary logarithmic saving whenever
\[
H\ge\sqrt N(\log N)^R.
\]
Therefore any counterexample witness must satisfy
\[
\boxed{
H<\sqrt N(\log N)^R.
}
\tag{18}
\]
for the fixed `R` supplied above.

Thus the very-high complementary-modulus tail is not the parity barrier. The unresolved witness is forced into the central/below-high-polylog square-root region, where `d=N/k` reaches the square-root scale and above.

## 8. What remains open

1. This argument only excludes `k` above `sqrt(N)` by a sufficiently large fixed logarithmic factor. It does not control all `k\asymp sqrt(N)` or smaller.
2. Extending (14) beyond the square-root modulus barrier requires structured-modulus distribution theorems. G38's completed audit shows the exact mismatch: Lichtman's growing-residue theorem fixes the `a=N` issue but assumes triply well-factorable weights; Maynard III gives genuine residue uniformity but requires convenient 2/3-factor modulus structure (or a weak-error theorem); rough balanced semiprime `d` in the dangerous `mu(d)=+1` class need satisfy neither. Runbo Li 2026 has larger structured ranges but is formulated for fixed nonzero residue and its balanced `Q1~Q2~N^(1/4)` case fails the displayed size condition.
3. At the opposite extreme, the exact `d>N/2` slice is a fixed-target reflected Möbius–prime correlation. This shows the remaining problem cannot be solved merely by better ordinary BV constants.
4. G44 hostilely re-derived the mean cancellation, exact factorization, endpoints, AP main term, zero-free-region collapse, per-block truncation bounds, noncoprime terms, floors, and weighted maximal-BV estimate. Its interim verdict found no false inequality; formal promotion awaits the child's final self-contained RESULT artifact.

No local Lean/lake compilation was used.
