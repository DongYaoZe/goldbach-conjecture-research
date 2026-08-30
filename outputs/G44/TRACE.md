# G44 TRACE — hostile audit of Route011 high-k BV wedge

Date: 2026-08-28
Session: s_3fee4ff77971ea3bca3e3cf8
LWS child: goldbach-g44-260828

## 0. Inputs and hard constraints

Read:
- `00_RESEARCH_PROTOCOL.md`
- `tasks/G44.md`
- `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md`
- dependency check only: `synthesis/PARENT_ROUTE_006_exact_triangular_signed_criterion.md`
- dependency check only: `outputs/G38/RESULT.md`
- primary/local source check: `outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`, especially Lemma 1 and Section 3.1.

No local Lean/lake compilation. No push. Write scope restricted to `outputs/G44`.

## 1. Block mean M_H: exact re-derivation

Route011 defines
\[
M_H=\sum_{\substack{k\in I_H\\(k,N)=1}}\frac{\mu(k)}{\varphi(k)}
\sum_{n<N-\alpha k}\Lambda(n)\mu(N-n)\log\frac{k}{N-n},
\]
where `I_H=[H,2H)\cap[2,K)` and `K=(N-1)/alpha`.

Put `m=N-n`. Since `Lambda(n)` vanishes at `n<=1`, every contributing `m<=N-2`, hence `m/alpha<K`; the extra top cutoff `k<K` is therefore automatically enforced by `k<m/alpha` after swapping. The strict condition
\[
n<N-\alpha k
\]
is equivalent to `k<m/alpha`. For integer `k`, this is exactly
\[
k\le x_m:=\lceil m/\alpha\rceil-1.
\]
Thus for a real dyadic parameter H the exact block is
\[
J_{H,m}=\sum_{\substack{\lceil H\rceil\le k\le U_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m},
\quad
U_m:=\min\{x_m,\lceil2H\rceil-1\},
\]
provided `U_m>=ceil(H)`, otherwise zero. Equivalently
\[
J_{H,m}=F_N(U_m;m)-F_N(\lceil H\rceil-1;m),
\]
where
\[
F_N(R;m)=\sum_{\substack{k\le R\\(k,N)=1}}\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}.
\]
For every `R>=N^{1/3}` one has, using Huang–Li Lemma 1,
\[
F_N(R;m)
=-\sum_{k\le R}\frac{\mu(k)}{\varphi(k)}\log\frac Rk
-\log\frac mR\sum_{k\le R}\frac{\mu(k)}{\varphi(k)}
=-\mathfrak S(N)+O(\log N e^{-c\sqrt{\log R}}).
\]
The `log(m/R)` factor is `O(log N)` uniformly. If the block is nonempty and `H>=sqrt(N) log^R N`, then both cutoffs `U_m` and `ceil(H)-1` are `asymp H` and hence `>=N^{1/3}` for sufficiently large N. Therefore the two `-S(N)` terms cancel even for a partial top block and even when only one/few integers enter the block. This yields
\[
J_{H,m}\ll \log N\,e^{-c'\sqrt{\log N}}.
\]
Summing against `Lambda(N-m)` uses `sum_{n<=N} Lambda(n)=O(N)` (Chebyshev suffices), so
\[
M_H\ll N\log N e^{-c'\sqrt{\log N}}=O_A(N/log^A N).
\]

Verdict so far: the mean-cancellation claim is valid after making the floor/ceiling formula explicit. No uncancelled `-S(N)` survives. The parent text's `R_m=min(x_m,ceil(2H)-1)` is acceptable because the `K` cutoff is redundant after the swap.

## 2. Physical block and squarefree expansion

For the progression part, write `m=N-n=kd`. The strict triangular condition gives `d>alpha`, and `k in [H,2H)` plus `dk<N` gives `d<N/H`. The identity
\[
\mu(k)\mu(kd)=\mu^2(kd)\mu(d)
\]
holds for all k,d: if kd is squarefree it is immediate; if kd is not squarefree both sides vanish. Also `log(k/(kd))=-log d`.

After adding back the raw `(k,N)>1` terms (which force `n` to a prime power of a prime dividing N and are power-negligible), the block is
\[
P_H=-\sum_{\alpha<d<N/H}\mu(d)\log d
\sum_{\substack{H\le k<2H\\dk<N}}\mu^2(dk)\Lambda(N-dk)+\text{negligible}.
\]

Expand exactly
\[
\mu^2(dk)=\sum_{b^2\mid dk}\mu(b).
\]
Because `mu(d)` forces d squarefree and `mu(b)` forces b squarefree, set
\[
g=(b,d),\qquad b=gc,
\]
so `g|d`, `(c,d)=1`, and g,c are squarefree. Write d=g d' with `(g,d')=1`. Then
\[
b^2=g^2c^2\mid dk=g d'k
\iff gc^2\mid k,
\]
since `(gc^2,d')=1`. Hence
\[
k=gc^2\ell,
\qquad q=dgc^2=[d,b^2].
\]
This confirms the exact G38 factorization.

## 3. Exact prime interval and endpoints

From `H<=gc^2 ell<2H` and `q=dgc^2`,
\[
dH\le q\ell<2dH.
\]
With `n=N-q ell`, this is exactly
\[
N-2dH<n\le N-dH.
\]
The positivity condition `n>0` replaces the lower endpoint by `max(0,N-2dH)`. Thus
\[
\max(0,N-2dH)<n\le N-dH,
\quad n\equiv N\pmod q,
\]
and the real endpoints are genuinely independent of g,c. The interval length is exactly
\[
W_H(d)=\begin{cases}dH,&d\le N/(2H),\\N-dH,&N/(2H)<d<N/H.\end{cases}
\]
No integer-floor correction is needed if AP sums are written with real endpoints via `psi(y;q,a)`; the difference of main terms is exactly the real interval length divided by phi(q).

## 4. AP main-term algebra

For squarefree d, g|d, `(c,d)=1`,
\[
\varphi(dgc^2)=\varphi(d)\,g\,c\varphi(c).
\]
Therefore
\[
\sum_{g\mid d}\frac{\mu(g)}{\varphi(dgc^2)}
=\frac{1}{\varphi(d)c\varphi(c)}\sum_{g\mid d}\frac{\mu(g)}g
=\frac{1}{dc\varphi(c)}.
\]
Also the c-series is absolutely convergent:
\[
\sum_{(c,d)=1}\frac{\mu(c)}{c\varphi(c)}
=\prod_{p\nmid d}\left(1-\frac1{p(p-1)}\right)=:\mathcal A_d.
\]
For `mu(d)!=0`, write
\[
\mathcal A_d=\mathcal A_0 h(d),\qquad
h(p)=\left(1-\frac1{p(p-1)}\right)^{-1}=1+O(p^{-2}).
\]
Hence
\[
F(s):=\sum_{d\ge1}\frac{\mu(d)\mathcal A_d}{d^s}
=\mathcal A_0\prod_p(1-h(p)p^{-s})
=\zeta(s)^{-1}H(s),
\]
where H(s) is analytic and bounded in a fixed half-plane containing the classical zero-free region near Re(s)=1 because `h(p)-1=O(p^{-2})`. Standard Perron/zero-free-region arguments therefore give
\[
A_1(x):=\sum_{d\le x}\mu(d)\mathcal A_d\log d
\ll x\exp(-c\sqrt{\log x}).
\]
Partial summation also gives the corresponding `1/d`-weighted bound.

For `D=N/H`, the desired d-sum is over `alpha<d<D`. On `d<=D/2`, `W_H(d)/d=H`; on `D/2<d<D`, it is `N/d-H`. Since throughout the nonempty high-H range `alpha<=D<=sqrt(N) polylog(N)` and both `log alpha` and `log D` are comparable to `log N`, splitting at D/2 and using A_1(x) plus partial summation gives
\[
\sum_{\alpha<d<D}\mu(d)\mathcal A_d\log d\,W_H(d)/d
\ll N e^{-c'\sqrt{\log N}}.
\]

Important bookkeeping issue found: Route011 derives the *infinite* g/c-collapsed main term before performing the polylog truncation needed for BV. That order is not literally justified. The repair is to truncate first, apply BV to the truncated set, and then extend the truncated main term from g<=G,c<=C to all g,c; the extension tails are controlled by the same absolute estimates used for the physical tails. This is a presentation/order gap, not yet a false inequality.

## 5. Large-g / large-c truncation on one H-block

Let `D=N/H`. Use the trivial progression bound
\[
\sum_{\ell<N/(dgc^2)}\Lambda(N-dgc^2\ell)
\le \frac{N\log N}{dgc^2}.
\]
For the full d-range `alpha<d<D` (not a single dyadic d-block),
\[
\sum_{d<D}\frac1d\sum_{g\mid d}\frac1g\ll\log D\ll\log N,
\]
because after writing `d=gr` the sum is bounded by
\[
\sum_{g\le D}\frac1{g^2}\sum_{r\le D/g}\frac1r\ll\log D.
\]
Similarly,
\[
\sum_{d<D}\frac1d\sum_{\substack{g\mid d\\g>G}}\frac1g
\ll \frac{\log D}{G}.
\]
Therefore the actual per-H-block tails satisfy, with room to spare,
\[
T_{g>G}\ll \frac{N(\log N)^3}{G},
\qquad
T_{c>C}\ll \frac{N(\log N)^3}{C}.
\]
(The G38 formulas with `(log N)^2` were for one dyadic d-block; summing the O(log N) possible d-blocks inside a fixed H-block costs one extra log. Route011 explicitly allowed harmless fixed extra log powers, so this is not a refutation.)

Thus for a requested final saving A it is enough, for example, to take
\[
G=(\log N)^u,\quad C=(\log N)^v,
\qquad u,v\ge A+8.
\]
The same estimates (indeed slightly easier, since `1/phi(q) << loglog(q)/q`) control the difference between the truncated AP main term and the fully extended g/c main term. Hence the ordering repair from Section 4 is quantitatively valid on each individual H-block.

## 6. Weighted maximal Bombieri–Vinogradov bookkeeping

After restricting `g<=G`, `c<=C`, all moduli satisfy
\[
q=dgc^2\le DGC^2,
\qquad D=N/H.
\]
For `(q,N)=1`, define
\[
E^*(q):=\max_{y\le N}\left|\psi(y;q,N)-\frac y{\phi(q)}\right|.
\]
The discrepancy of the interval `(L_d,U_d]` is bounded by `2E^*(q)`.

For a fixed modulus q, the number of triples `(d,g,c)` with d,g,c squarefree, `g|d`, `(c,d)=1`, and `q=dgc^2` is at most `tau_3(q)`. More precisely, primes with exponent 1 in q are forced into `d\setminus g`, while each prime with exponent 2 has only two choices: it lies in g or in c. Hence the multiplicity is `2^{omega_2(q)}<=tau_3(q)`. Since `log d<=log N`, the truncated BV error is bounded by
\[
|E_{BV,H}|
\ll \log N\sum_{q\le Q}\tau_3(q)E^*(q),
\qquad Q=DGC^2.
\]
This is exactly the Huang–Li Section 3.1 type weighted-multiplicity problem.

Use the trivial bound `E^*(q)<<N log N/q`. Then
\[
\left(\sum_{q\le Q}\tau_3(q)E^*(q)\right)^2
\le
\left(\sum_{q\le Q}\tau_3(q)^2E^*(q)\right)
\left(\sum_{q\le Q}E^*(q)\right)
\]
and
\[
\sum_{q\le Q}\tau_3(q)^2E^*(q)
\ll N\log N\sum_{q\le Q}\frac{\tau_3(q)^2}{q}
\ll N(\log N)^{10}.
\]
(The standard divisor-square mean gives `sum tau_3^2(q)/q << log^9 Q`.) Consequently, if maximal BV is invoked with output saving B,
\[
\sum_{q\le Q}E^*(q)\ll N/(\log N)^B,
\]
then
\[
E_{BV,H}\ll N(\log N)^{6-B/2}.
\]
So choosing, say,
\[
B=2A+20
\]
gives more than the required `N/log^A N` saving.

Let `beta(B)` denote any modulus-loss exponent in a standard maximal Bombieri–Vinogradov theorem strong enough to guarantee the above B-saving whenever
\[
Q\le \sqrt N/(\log N)^{\beta(B)}.
\]
It is therefore enough that
\[
DGC^2\le \sqrt N/(\log N)^{\beta(2A+20)}.
\]
Since `D=N/H` and `G=log^u N`, `C=log^v N`, a valid dependency is
\[
R(A)\ge \beta(2A+20)+u+2v,
\]
for example with `u=v=A+8`. Then one may choose any fixed Route006 `L>R(A)`.

This proves a per-H-block bound, not merely an aggregate-over-H tail bound: no sum over H was used in the BV estimate, and the truncation estimates above were also derived directly for one fixed H.

Primary-source cross-check: Huang–Li, arXiv:2005.03811 / CANT IV (2021), Section 3.1, performs the same multiplicity-to-`tau_3` reduction and the same Cauchy step for moduli `[b^2,d]`; their displayed bound uses the maximal-in-y Elliott–Halberstam formulation. Replacing their assumed EH level by the classical maximal Bombieri–Vinogradov level is legitimate once Q is reduced to `sqrt(N)/log^{beta(B)}N`.

## 7. Noncoprime terms

The cleanest hostile check is to remove them before squarefree expansion. If `(dk,N)>1` and `n=N-dk` has `Lambda(n)!=0`, then for some prime `p|N`, `n=p^j`. For each such prime power, the number of possible d in `alpha<d<D` is trivially at most D, and each raw summand has magnitude at most `(log N)^2`. Also
\[
\sum_{p\mid N}\sum_{j:p^j<N}\Lambda(p^j)\ll \omega(N)\log N\ll(\log N)^2.
\]
Hence the entire raw noncoprime contribution is at worst
\[
\ll D(\log N)^3
\le \sqrt N(\log N)^3,
\]
which is `O_A(N/log^A N)` for every fixed A. (One can sharpen this heavily using divisibility, but it is unnecessary.) Since every prime divisor of `q=[d,b^2]` also divides `dk` on the support `b^2|dk`, `(q,N)>1` is contained in this raw noncoprime set. Thus BV is only applied to reduced residues.

## 8. Strict endpoints, floors, and empty blocks

- `k<m/alpha` is exactly `k<=ceil(m/alpha)-1`.
- `k<2H` is exactly `k<=ceil(2H)-1`.
- `k>=H` is exactly `k>=ceil(H)`.
- The top constraint `k<K=(N-1)/alpha` is redundant after swapping because every contributing `n>=2` gives `m<=N-2` and hence `k<m/alpha<K`.
- The AP interval is `(max(0,N-2dH),N-dH]`; using `psi(y)` with real y handles both strict/closed endpoints exactly.
- If `H>=K`, the block is empty. If `H<K`, then `D=N/H>alpha*N/(N-1)>alpha`, so the d-range is nonempty in principle and all zero-free-region endpoints remain of square-root size up to fixed polylogarithms.
- If a c,g choice has no admissible ell, the exact AP interval contains no integer in the residue class. After truncation `gc^2<=GC^2<<H` for sufficiently large N, there are in fact many possible ell; regardless, the identity `AP sum = W/phi(q)+discrepancy` remains exact, and BV controls the compensating discrepancy.

No endpoint or floor error of order comparable to the target was found.

Finite-test note: the first run of `audit_checks.py` stopped at `(N,d,g,c,H)=(50,1,1,1,3)` with direct ell list `[3,4,5]` and AP-recovered list `[5,4,3]`. This was only an enumeration-order mismatch; the two sets are identical. The test was corrected to compare sorted lists. This failed run is intentionally preserved in `audit_checks.txt`/TRACE rather than hidden.

## 9. Hostile finding: the AP main term in Route011 drops necessary coprimality with N

A genuine proof defect appears between Sections 4 and 5 of Route011.

Section 4 correctly says that maximal BV is applied only when `(q,N)=1`, while `(q,N)>1` is a separate prime-power-negligible contribution. But after making that separation, the actual AP main term is restricted by
\[
(q,N)=1,
\qquad q=dgc^2.
\]
Since `g|d`, this is equivalent to
\[
(d,N)=1,\qquad(c,N)=1.
\]
Therefore the c-Euler product in the *actual* BV main term is not Route011 (8). It is
\[
\sum_{\substack{(c,dN)=1}}\frac{\mu(c)}{c\varphi(c)}
=\prod_{p\nmid dN}\left(1-\frac1{p(p-1)}\right).
\]
Moreover the outer d-sum itself is restricted to `(d,N)=1`. Thus Route011 equation (9), as an identification of the AP main term, is false as written. The unrestricted identity (8) is algebraically true in isolation, but it is not the c-sum left after the noncoprime APs have been removed.

This is not merely cosmetic. Because N is even, the erroneous unrestricted product includes the p=2 local factor. That changes the behavior of the `1/d`-weighted coefficient series at s=1 and artificially makes its limiting derivative vanish. With the correct `(dc,N)=1` restriction, the `1/d`-weighted logarithmic sum has a nonzero Huang–Li singular-series limit.

### 9.1 Corrected coefficient

Let
\[
\mathcal A(N):=\prod_{p\nmid N}\left(1-\frac1{p(p-1)}\right)
\]
(for even N this is the same as Huang–Li's product over `p>2,p\nmid N`), and for squarefree `(d,N)=1` define
\[
h(d)=\prod_{p\mid d}\left(1-\frac1{p(p-1)}\right)^{-1}.
\]
Then
\[
\prod_{p\nmid dN}\left(1-\frac1{p(p-1)}\right)=\mathcal A(N)h(d).
\]
The corrected full main term is therefore
\[
P_{H,\mathrm{main}}^{\mathrm{corr}}
=-\mathcal A(N)\sum_{\substack{\alpha<d<D\\(d,N)=1}}
\mu(d)h(d)\log d\,\frac{W_H(d)}d,
\qquad D=N/H.
\]

### 9.2 The corrected 1/d partial sum has a constant, not decay

For a prime `p\nmid N`,
\[
\frac{h(p)}p=\frac{p-1}{p^2-p-1}
=\frac{g_N(p)}{\varphi(p)},
\]
where `g_N` is exactly Huang–Li's Lemma 2 coefficient. Hence Huang–Li Lemma 2 gives, uniformly when `log N << log R`,
\[
\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)h(d)\log(1/d)}d
=\mathfrak S(N)+O(e^{-c\sqrt{\log R}}).
\]
Equivalently, if
\[
V_N(R):=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\frac{\mu(d)h(d)\log d}{d},
\]
then
\[
V_N(R)=-\mathfrak S(N)+O(e^{-c\sqrt{\log R}}),
\]
not `O(e^{-c sqrt(log R)})`.

The unweighted logarithmic partial sum
\[
U_N(R):=\mathcal A(N)
\sum_{\substack{d\le R\\(d,N)=1}}
\mu(d)h(d)\log d
\]
still satisfies
\[
U_N(R)\ll R e^{-c\sqrt{\log R}}
\]
by the same classical zero-free-region contour method: its Dirichlet series factors as `1/zeta(s)` times an N-dependent Euler product of exactly the tame type estimated in Huang–Li's proof of Lemma 2. The local factors at primes dividing N contribute at most `exp(O((log N)^{1/4}))` on the shifted contour, dominated by the `exp(-c sqrt(log R))` gain because `log R asymp log N` here.

### 9.3 The lemma survives because the singular-series constants cancel between endpoints

Write `D=N/H`. If `D>=2alpha`, the corrected weighted d-sum equals
\[
H\{U_N(D/2)-U_N(\alpha)\}
+N\{V_N(D)-V_N(D/2)\}
-H\{U_N(D)-U_N(D/2)\}.
\]
The two occurrences of `V_N` have the same limiting constant `-S(N)`, so it cancels in the difference. Each remaining error is `O(N e^{-c' sqrt(log N)})`.

If `alpha<D<2alpha`, the whole range lies in the second piece and the sum is
\[
N\{V_N(D)-V_N(\alpha)\}
-H\{U_N(D)-U_N(\alpha)\},
\]
where the same constant cancellation occurs. Thus
\[
P_{H,\mathrm{main}}^{\mathrm{corr}}
\ll N e^{-c'\sqrt{\log N}}.
\]

So the *proof as written* is invalid at Route011 (9), but the per-dyadic high-k lemma is repairable without new hypotheses. The corrected proof must keep coprimality with N and use Huang–Li Lemma 2 for the `1/d` term, rather than a target-independent decaying weighted sum.

## 10. Revised interim verdict and dependency structure

- Mean cancellation: valid.
- Exact `b=gc`, `k=gc^2 ell`, `q=dgc^2`: valid.
- g,c-independent physical endpoints: valid.
- Route011 AP main term (9): **invalid as written** because `(q,N)=1` was separated and then the resulting `(d,N)=(c,N)=1` restrictions were dropped.
- Corrected AP main: still `O_A(N/log^A N)` because Huang–Li Lemma 2 supplies a common `-S(N)` limit for the `1/d` partial sums, which cancels between the two endpoints.
- Large-g/large-c tails: per-H-block `O(N log^3 N/G + N log^3 N/C)` and hence arbitrarily small with fixed polylog cutoffs.
- Weighted maximal BV: genuinely per H-block, with multiplicity at most `tau_3(q)` and Cauchy exactly as in Huang–Li Section 3.1.
- Noncoprime terms and floors/endpoints: power-negligible / exact.

A safe explicit dependency schema is:
\[
u=v=A+8,\qquad B=2A+20,
\]
let `beta(B)` be any exponent such that maximal BV with saving `log^{-B}N` holds for
\[
q\le \sqrt N/(\log N)^{\beta(B)},
\]
and take
\[
\boxed{R(A)=\beta(2A+20)+3A+24+10}
\]
(the last `+10` is harmless slack; the essential term is `beta(B)+u+2v`). Then choose the fixed Route006 parameter `L>R(A)`.

Thus the candidate high-k BV-small statement appears **valid after a nontrivial repair**, but Route011 should not be promoted in its present written form.

## 11. Final artifact hash

`RESULT.md` SHA256:
`8606edbafc69f3c77f0a08d79c367fdc06fee3a208b315279c064bf8f668ae4f`
