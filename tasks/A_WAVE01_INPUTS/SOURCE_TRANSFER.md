# Route443 新增解析传递（只读原文）

原件：outputs/PARENT_2026-09-05_SOURCEGATE/SOURCE_TRANSFER.md。
这些是本批待独立审计的父级推导。

# Route443 source-transfer proof and shrink-paid repair

Date: 2026-09-05. Parent continuation of Route442.
This is a proof from explicitly listed analytic inputs. It is not a blind duplicate, and it does not prove binary Goldbach.

## 1. Statement and input boundary

Put
\[
\vartheta(t)=\min\{(1+t)/2,\ (32-34t)/39,\ 57/64-3t/2\},
\quad \varepsilon=10^{-10},\quad \lambda=20\varepsilon.
\]
Write \(\phi=f/(2e^\gamma)\), \(\Phi=F/(2e^\gamma)\) for the linear sieve functions.
The old bad-semiprime coefficient \(K(a)\) is defined in G895 equations (895.1)--(895.2).

The inputs to this note are:

1. Lichtman's Proposition 5.2, Definition 1.3, and the modified upper/lower linear sieve weights of section 6.1. The source is [arXiv:2309.08522v1](https://arxiv.org/html/2309.08522v1). Proposition 3.2 supplies the complementary two-large-variable estimate.
2. The explicit material decomposition, rough Siegel--Walfisz maintenance, divisor-tail normalization and source interval separation in G851--G853; the two-log removal of G852; the AP-specific prime-power and terminal-survivor cleanup of G854.
3. The once-counted physical subtraction and the baseline bad-count bound of G895. In particular, \(K(a)\) is the limiting coefficient; it is not a literal finite-size sieve formula at zero source margin.
4. Classical PNT/Mertens and the linear-sieve differential system. Li's published \(1.9728\) lower bound is needed only at the final subtraction, not for the local transfer proof.

The new content below supplies the previously unstated packet-independent modulus factorization, complete old second-prime coverage, freezing error, local normalization, and fixed-source-loss accounting. None of the imported project modules is declared re-proved by this note.

**Transfer proposition.** On either the postpeak region of Route442 or the rising region of rising_repair.py, the complete two-Buchstab replacement, under inputs 1--4, changes the bad-count upper coefficient to at most
\[
K(a)-E_{\mathcal R,\lambda}+
\lambda(s_0^{-2}-s_1^{-2})+o(1),
\tag{1}
\]
where
\[
E_{\mathcal R,\lambda}=
4\iint_{\mathcal R}
\frac{W_\lambda(s)}{s v^2}
\{\Phi(u_0(s,v))-\Phi(u_1(s,v))\}\,ds\,dv,
\tag{2}
\]
\[
W_\lambda(s)=\log\frac{1+s-2\lambda}{1-s+2\lambda},\qquad
u_0=\frac{\vartheta(s)-\lambda-s-v}{v},\quad
u_1=\frac{\vartheta(s+v)-\lambda-s-v}{v}.
\]
Here \(1/a>\vartheta(s)-\lambda\) on the retained first strip, as checked by the finite certificates. All target bounds are for a single fixed sufficiently large even \(N\).

## 2. Physical count and exact signs

Take a positive box of ordered prime pairs \((r,q)\), \(r\le q\), with \(x\le rq<2x\), \(rq<N\). Let \(\mathcal A\) be the multiset of \(N-rq\). Unique factorization makes the map \((r,q)\mapsto rq\) injective, including a square exactly once. Consequently
\[
|\mathcal A_d|\ll x/d+1. \tag{3}
\]
This is a deterministic count, not a distribution estimate.

Set \(P_N(y)=\prod_{p<y,\ p\nmid N}p\). For an exposed prime \(\ell\), and first packet lower endpoint \(L_0\le\ell\),
\[
-S(\mathcal A_\ell,\ell)=-S(\mathcal A_\ell,L_0)+E_1,\quad E_1\ge0.
\]
With \(z=x^{1/20}\),
\[
S(\mathcal A_\ell,L_0)
=S(\mathcal A_\ell,z)
-\sum_{z\le p<L_0,\ p\nmid N}S(\mathcal A_{\ell p},p).
\tag{4}
\]
For a second packet \(Y_0\le p<Y_1\le L_0\),
\[
S(\mathcal A_{\ell p},p)
=S(\mathcal A_{\ell p},Y_0)-E_2,\quad
E_2=\sum_{Y_0\le t<p}S(\mathcal A_{\ell pt},t)\ge0.
\tag{5}
\]
A lower bound for the initial term of (4) and upper bounds for every second term therefore give the correct lower bound for the subtracted first layer. Positive \(E_1\) is retained in the global upper bound. Freezing \(p\) at \(Y_0\) only weakens the useful lower bound, by \(E_2\).

## 3. Two elementary factorization lemmas

**Support restriction.** For any convolution \(\omega=\alpha*\beta\), restrict each factor to integers whose prime divisors belong to a fixed set \(\mathcal S\). Then
\[
\alpha_{\mathcal S}*\beta_{\mathcal S}
=\omega\,1_{\mathcal S\text{-smooth}}.
\]
For a smooth integer all divisors are smooth; for a nonsmooth integer every factor pair has a nonsmooth member. This proves the identity and preserves size and 1-boundedness. Take \(\mathcal S=\{p<Y_0:p\nmid N\}\).

**Unique exposed-prefix fusion.** Suppose \(a(p)\) is 1-bounded on a fixed prime packet above \(Y_0\), and \(b(d)\) is 1-bounded with all prime factors below \(Y_0\). In
\[
c(n)=\sum_{pd=n}a(p)b(d)
\]
there is at most one nonzero term: \(p\) is the unique largest prime factor. The same statement holds for any fixed-length ordered list of distinct exposed primes above \(Y_0\); they are recovered as the largest prime factors. The remaining factor need not itself be squarefree. Packet inequalities must be fixed before this construction; a factorization depending on the running prime is not justified by this lemma.

## 4. Actual fixed arrays for the source theorem

Freeze \(L_0\le\ell<L_1\), \(Y_0\le p<Y_1\le L_0\), and choose one common residual sieve weight of level
\[
D=T/(L_1Y_1),\qquad T=x^\Theta,
\tag{6}
\]
with cutoff \(Y_0\). Both its coefficients and each selected factorization are independent of the running \(\ell,p\).

At the old level, use source caps \(Q_2=L_1\), \(Q_1Q_3=T/L_1\). If \(p\) goes into slot 1, factor the residual weight with capacities \(D_1=Q_1/Y_1,\ D_3=Q_3\), then use
\[
\gamma_1(n)=\sum_{pd_1=n}b(p)\alpha(d_1),\quad
\gamma_2(n)=a(n)1_{n\text{ prime in the }\ell\text{ packet}},\quad
\gamma_3(n)=\beta(n).
\]
If \(p\) goes into slot 3, use the symmetric construction.

At the improved level use \(Q_2=L_1Y_1\), \(Q_1Q_3=D\) and
\[
\gamma_2(n)=\sum_{\ell p=n}a(\ell)b(p).
\]
Ordered disjoint packets make this array 1-bounded. The support-restriction lemma makes all residual factors small-prime-supported, and unique fusion makes each displayed array 1-bounded.

Apply each algebraic sieve inequality first, then aggregate its remainders over exposed primes. The aggregate is exactly
\[
\sum_{q_1,q_2,q_3}
\gamma_1(q_1)\gamma_2(q_2)\gamma_3(q_3)
\Delta(q_1q_2q_3).
\tag{7}
\]
It is not a sum of absolute values over individual \(\ell,p\). Only packet/material labels are subjected to triangle inequalities, and their polylogarithmic count is paid by the arbitrary-logarithmic source saving.

## 5. Complete coverage and literal source inequalities

For the old first exponent \(s\), let
\[
d=\vartheta(s)-\lambda-s,\quad A=\nu-2\varepsilon,\quad C=d-\nu+2\varepsilon.
\]
Thus \(A+C=d\). For every \(1/20\le v<s\), put \(p\) into the larger slot. On
\[
1/9+10^{-6}\le s\le7/50
\]
its unused capacity is at least
\[
\max(A,C)-v\ge d/2-v
\ge(\vartheta(s)-\lambda-3s)/2
\ge74999999/10^9>0.
\tag{8}
\]
This covers the entire expanded second-prime strip, not only the favorable numerical region.

For either source assignment let \(t\) be the exponent of the slot-2 prime product and put
\[
\Theta=\vartheta(t)-20\varepsilon,\quad
A=\nu-2\varepsilon,\quad
C=\vartheta(t)-t-\nu-18\varepsilon,\quad \kappa=7/32.
\]
The four inequalities in Proposition 5.2 have reserves
\[
\varepsilon,\quad28\varepsilon,\quad22\varepsilon,\quad(247/8)\varepsilon.
\]
Indeed, after bounding the growing residue contribution by \(x^{\kappa+\varepsilon}\),
\[
2\nu+t+2C\le1-36\varepsilon,
\]
\[
\kappa+\varepsilon+\nu+A+5t+2C\le2-37\varepsilon,
\]
\[
2\kappa(\nu+C-t)+\nu+A+5t+2C
\le2-(367/8)\varepsilon.
\]
Each is precisely one defining affine bound for \(\vartheta\). All actual dyadic caps may be decreased; their exponents in the combined inequalities are positive. The postpeak strong residual-capacity minimum is \(162479/15000000000>0\); rising-region capacity is also strictly positive. Common packet endpoint choices change these exponents by \(o(1)\), below the displayed reserves for sufficiently large \(x\).

For the imported no-medium branch, the product \(M\) of at most ten small material factors is at most \(x^{40\varepsilon}\). The total modulus level is at most \(x^{153/256-20\varepsilon}\), below the two-large-variable level \((x/M)^{2/3-3\varepsilon}\) by
\[
53/768-29\varepsilon/3+120\varepsilon^2>0.
\]
Unique exposed-prefix recovery keeps the aggregate coefficient 1-bounded. Thus the source's absolute modulus estimate applies without needing a separate well-factorability assertion in this branch.

## 6. Frozen cutoff errors

Take packet relative width \(\eta=(\log x)^{-B}\). From (3), over a dyadic first-prime scale \(L\), the first near-diagonal error is
\[
\sum E_1\ll\eta x+\eta L^2.
\]
For second-prime scale \(Y\), there are \(O(\eta^{-1})\) packets with \(O((\eta Y)^2)\) pairs \(p,t\) in each. Summing (3) with modulus \(\ell pt\) gives
\[
\sum E_2\ll\eta x+\eta LY^2.
\]
Throughout the full strip \(s\le7/50,\ v<s\),
\[
LY^2\le x^{21/50+o(1)},\qquad L^2\le x^{7/25+o(1)}.
\]
The polylogarithmic number of other ranges is paid by choosing \(B\) after the required error exponent.

Level (6) differs from \(T/(\ell p)\) by a factor between 1 and \((1+\eta)^2\). The normalized sieve argument changes by \(O(\eta/\log x)\), uniformly because cutoff exponents are at least \(1/20\). Sieve functions are locally Lipschitz on the bounded argument range. Thus packet level/cutoff rounding is a vanishing error. It does not absorb the fixed \(\lambda\) loss.

## 7. Local main term and recurrence

Every sieve prime lies below the physical prime factors. For squarefree \(d\) coprime to \(N\), exactly \(\varphi(d)\) among the \(\varphi(d)^2\) ordered unit residue pairs solve \(rq=N\bmod d\). Thus \(g(d)=1/\varphi(d)\).

With
\[
C(N)=\prod_{p>2}(1-(p-1)^{-2})
\prod_{p>2,\ p\mid N}(p-1)/(p-2),
\]
Euler-product algebra and Mertens give
\[
V_N(y)=\prod_{3\le p<y,\ p\nmid N}(1-(p-1)^{-1})
\sim 2e^{-\gamma}C(N)/\log y.
\]
The omitted prime divisors of \(N\) above \(y\ge x^{1/20}\) cause a uniform \(1+o(1)\) factor. Multiplying by \(F=2e^\gamma\Phi\), or by \(f=2e^\gamma\phi\), gives the factor \(4C(N)\). There is no orientation factor 2.

Set \(d_s=\vartheta(s)-\lambda-s\). From the sieve differential system,
\[
\frac{d}{dv}\left(\frac{\phi(d_s/v)}v\right)
=-\frac{\Phi((d_s-v)/v)}{v^2}.
\]
Thus the complete old second-prime integral reconstructs the first lower-sieve main term. Replacing the upper level only on \(\mathcal R\) gives exactly the positive gain (2).

The physical prime-pair change of variables \(t=rq,\ \rho=\log r/\log t\) has density
\[
\frac{dt}{\log t}\frac{d\rho}{\rho(1-\rho)}.
\]
The sieve provides the second logarithm. With \(L=1-\rho\), integration from \(1/2\) to \(\vartheta(s)-\lambda\) yields \(W_\lambda(s)\). G895/G854 supply the stated fixed-\(N\) cleanup at the remaining physical endpoints.

## 8. One bound pays both fixed-shrink effects

For each \(s,L\) in the old favorable region define
\[
c_0=\frac4{s^2}\left[\phi((\vartheta(s)-s)/s)-\phi((L-s)/s)\right]_+,
\]
\[
c_\lambda=\frac4{s^2}\left[\phi((\vartheta(s)-\lambda-s)/s)-\phi((L-s)/s)\right]_+.
\]
All first-layer arguments here lie at most 4; \(\phi\) is nondecreasing and \(1/2\)-Lipschitz there. Positive-part truncation is 1-Lipschitz. Hence
\[
0\le c_0-c_\lambda\le2\lambda/s^3.
\]
This includes \(L\in(\vartheta(s)-\lambda,\vartheta(s))\), where the new correction is zero. The old outer weight is at most
\[
\int_{1/2}^{\min(1/a,\vartheta(s))}
\frac{dL}{L(1-L)}
\le\log\frac{1+s}{1-s}<1.
\]
Therefore the total loss is at most
\[
\int_{s_0}^{s_1}2\lambda s^{-3}\,ds
=\lambda(s_0^{-2}-s_1^{-2}).
\tag{9}
\]
This proves (1), including the outer-slice accounting. Other baseline regions keep their inherited limiting bounds; their independent compact/source margins are chosen sufficiently small relative to the fixed positive final gap.

## 9. Numerical consequences and validation boundary

The prior Route442 certificate gives, on the postpeak region,
\[
E_{\rm post,\lambda}>0.000660795521136.
\]
With (9), its corrected coefficient at \(a=1.750984\) lies below \(1.9728\) by more than \(4.0278\cdot10^{-6}\).

The present rising certificate uses
\[
s_0=1/9+10^{-6},\quad s_1=147/1280-3\cdot10^{-6},
\]
\[
(1-s)/11+10^{-6}\le v\le25/128-s-10^{-6}.
\]
Here \(u_1=u_0+1/2\). Its 16256 rational rectangles, bounded with the parent positive-series derivative envelope, give
\[
E_{\rm rise,\lambda}>11927107/10^{12}.
\]
At the unchanged old exponent \(a=1.75105467531\), the explicit loss is
\[
2183751251986000/211018164044676005627289,
\]
and the corrected margin exceeds
\[
1638481/10^{12}.
\]
The certificate encloses a finite lower sum and the baseline integral separately; it does not claim a tiny enclosure for the full two-dimensional gain integral.

Accordingly, the old point has a much more robust coefficient repair, and the Route442 stronger point now has an assembled analytic insertion proof from the declared inputs. Both statements still need independent adversarial review of this new assembly. A review gate is not silently counted as a proved independent duplicate.

After importing Li's published fixed-target Chen-count lower theorem, strict subtraction gives the corresponding restricted representation under the above input boundary. The permitted semiprime factor remains; binary Goldbach is still OPEN.

## 10. Evidence

Fine-grained reasoning records: TRACE.md, S001--S017.
Finite certificate: rising_repair.py, rising_repair.json, rising_repair.log.
Prior independent scalar engine: ../PARENT_2026-09-05_POSTPEAK/independent_certificate.py.
No frozen child result was modified or executed as this certificate's engine.
