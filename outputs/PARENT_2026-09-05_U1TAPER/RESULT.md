# Route445 — buffered Barban–Vehov cutoff and a complete logarithmic ledger

Status: parent component derivation from the explicitly stated project and literature inputs, awaiting independent adversarial review. The finite investigation requested in Route444 NEXT is complete to the scope stated below. No new reciprocal saving or Goldbach proof is claimed.

Continues Route444 at commit 2eae7e3. Small-step records: TRACE U016–U026. Exact checks: exact_checks.py and exact_checks.json.

## 1. What this investigation establishes

The modified Vaughan decomposition keeps both the Type-I power margin and the Type-II support buffer. On the long complementary variable its actual tapered coefficient has the second moment
\[
 \sum_{M<n\le2M}c(n)^2
 =\frac{M}{D}
 +O\!\left(\frac{M+Z_1^2}{D^2}\right),
 \qquad D=\log(Z_1/Z_0).
 \tag{1}
\]
Consequently the long coefficient has squared norm \(O_\eta(M/\log N)\), uniformly after deleting nonunits. This is a real improvement over a generic divisor bound.

The complete operator estimate nevertheless stays at exponent 1: the short prime's squared von Mangoldt weight costs a logarithm. The two factors consume one another. The lowest short-\(c\) interval also has an exact formula, but a positive ratio-energy bound there consumes its extra logarithm. These statements concern what the displayed estimates prove; they do not rule out cancellation in the actual signed packet.

## 2. Declared inputs and notation

Fix a compact \(K\subset(9/16,7/12)\), \(\beta\in K\), and
\[
 P=N^\beta,\qquad Q=N^{1/2},\qquad H=P/Q.
\]
We use the inherited G857/G858/G981/G1043 physical one-count, separation, reciprocal completion and fixed-target gcd inputs, in the corrected buffered form of Route444. Each separated atom retains all discrete \((q,h)\) data. In particular, G923's deliberately favorable separated notation is not taken as permission to erase the actual joint \((q,h)\) selectors documented by G981 §2.

For normalized atoms the remaining one-variable cutoffs have bounded size; smooth/Stieltjes/Fourier restoration and original physical coefficients are retained as separate factors, at most \(N^{o(1)}\) for the power ledger. An \(N^{o(1)}\) factor is not silently treated as a fixed logarithm when testing a logarithmic saving. We first work on \(|h|\asymp H\); other material blocks and the rapidly decaying tail use the inherited normalization.

Choose a fixed
\[
 0<\eta\le1/60,\qquad
 Z_0=N^{1/12+\eta},\quad
 Z_1=N^{1/12+2\eta},\quad
 R=N^{1/6-3\eta}.
 \tag{2}
\]
Thus \(D=\eta\log N\). Constants may depend on \(\eta,K\) and the fixed physical atom family.

New literature inputs, only in the fixed arithmetic-progression modulus 1 case:

- Sebastian Zuniga Alterman, *On a logarithmic sum related to the Selberg sieve*, arXiv:2005.04280v6, Theorem 1: the logarithmic lcm quadratic form \(\Sigma_1(Y)=\log Y+O(1)\). [Primary PDF](https://arxiv.org/pdf/2005.04280).
- V. Kumar Murty, *The Barban–Vehov Theorem in Arithmetic Progressions*, Hardy–Ramanujan Journal 41 (2018), pp.157–171, Proposition 2.4, at \(r=1\):
\[
 \sum_{n\le X}\Lambda_Y(n)\Lambda_Z(n)
 =X\log\min(Y,Z)+O(X+YZ).
 \tag{3}
\]
Here our \(\Lambda_Y(n)=\sum_{d\mid n}\mu(d)\log(Y/d)_+\). Murty's \(\Lambda_i(d)\) denotes the coefficient inside that divisor sum, not our whole sum. [Primary PDF, Proposition 2.4](https://hrj.episciences.org/5118/pdf).

These are classical Barban–Vehov weights. The unit-projector identity used in Route444 also appears in Zuniga Alterman Lemma 3.2. This note claims the project attachment and calculations, not novelty for those classical facts. Ordinary PNT/Chebyshev estimates for prime logarithmic sums and the already-declared Davenport input are retained.

## 3. Exact modified Vaughan identity

Put
\[
 w(d)=\frac{\log(Z_1/d)_+-\log(Z_0/d)_+}{D},
 \qquad \alpha(d)=\mu(d)w(d),\qquad
 c=(\mu-\alpha)*\mathbf1 .
 \tag{4}
\]
For any arithmetic function \(\alpha\), associativity gives
\[
 \boxed{\Lambda
 =\alpha*\log-\alpha*\mathbf1*\Lambda_{\le R}
  +\Lambda_{\le R}+c*\Lambda_{>R}.}
 \tag{5}
\]
Indeed \(\log=\mathbf1*\Lambda\), so the first two terms combine to
\(\alpha*\mathbf1*\Lambda_{>R}\). Adding the last term gives
\(\mu*\mathbf1*\Lambda_{>R}=\Lambda_{>R}\).

The weight is 1 for \(d\le Z_0\) and 0 for \(d\ge Z_1\). Therefore
\[
 c(n)=0\quad(n\le Z_0),\qquad
 c(n)=-\frac{\Lambda_{Z_1}(n)-\Lambda_{Z_0}(n)}D\quad(n>1).
 \tag{6}
\]
In particular \(c(p)=-1\) on primes \(p\ge Z_1\). The exceptional integer 1 in the second formula is explicitly excluded.

## 4. Support, ratio geometry, and harmless terms

Write \(z_i=\log_N Z_i\), \(r=\log_N R\). Then
\[
 r-z_1=1/12-5\eta\ge0,\qquad
 z_1+r=1/4-\eta .
\]
The full Type-I short product is at most \(Z_1R\). The Route444 use of Irving's Type-I input therefore yields
\[
 P+Q^{3/2}Z_1R\ll N^{1-\eta+o(1)}.
 \tag{7}
\]
No Type-I middle range is unnecessarily relabeled as a covariance problem.

Every surviving genuine Type-II term has both factors \(>Z_0\) and its \(\Lambda\) factor \(>R\). On orienting \(U\le V\), \(UV\asymp P\),
\[
 U/H\gg N^\eta,\qquad V/Q\ll N^{-\eta}.
 \tag{8}
\]
Thus for \(|h|\le H(\log N)^B\), reduced ratios \(h/u=a/b\) satisfy
\(b\ge N^{\eta-o(1)}\).

For bad target-gcd moduli, the inherited deletion is
\(N^{\beta+3/8+o(1)}\), at most \(N^{23/24+o(1)}\).
For good moduli \(d=(N,q)\le N^{1/8}\), the congruence
\[
 q/d\mid h_1u_2-h_2u_1
\]
lifts to equality on every compact strict cell. Indeed the difference is
\(O(N^{3\beta/2-1/2}(\log N)^B)=o(N^{3/8})\).
This uses the strict upper endpoint, not equality at \(\beta=7/12\).

On short-prime support equality of ratios is injective because distinct primes are coprime and \(|h|<u\). Proper short \(\Lambda\) powers retain the gain \(R^{-1/4}\), with
\[
 r/4\ge\eta\quad(\eta\le1/60).
\]
Proper long \(\Lambda\) powers retain the top exponent \(15/16\).
The divisor bound \(|c(n)|\le2\tau(n)\) is sufficient in these harmless terms. All these descendants remain
\[
 O(N^{1-\eta+o(1)}).
 \tag{9}
\]
This narrower tapered family is an alternative to Route444's sharper maximum sharp-cutoff power range; it does not improve that range.

## 5. Long complementary second moment, including the counting error

For any integer interval \(I=(x,x+M]\),
\[
 \sum_{n\in I}\Lambda_Y(n)^2
 =M\Sigma_1(Y)+O(Y^2).
 \tag{10}
\]
Expand the square and count multiples of \([d,e]\). The counting error per pair is bounded absolutely, while
\[
 \sum_{d\le Y}\log(Y/d)\le Y.
\]
This proves the stated error directly, without any physical-\(q\) uniformity assumption.

By (6), \((a-b)^2\le2a^2+2b^2\), and the fixed-modulus input,
\[
 \sum_{n\in I}c(n)^2
 \ll_\eta \frac M{\log N}+
              \frac{Z_1^2}{(\log N)^2},
 \tag{11}
\]
when 1 is not in \(I\).

For a dyadic interval (3) gives the sharper expression (1). In the four signed terms the main coefficient is
\[
 \log Z_1+\log Z_0-2\log Z_0=D.
\]
The prefix errors at \(M\) and \(2M\) are \(O(M+Z_1^2)\); division by \(D^2\) proves (1).

If the prime is the short variable, \(M=V\gg\sqrt P\) and
\[
 \beta/2-2z_1\ge9/32-7/30=23/480>0.
 \tag{12}
\]
Hence (11) is \(O_\eta(V/\log N)\). For every physical \(q\),
\[
 \sum_{\substack{v\asymp V\\(v,q)=1}}|c(v)|^2
 \le\sum_{v\asymp V}|c(v)|^2
 \ll_\eta V/\log N.
 \tag{13}
\]
We import no growing-\(q\) constant and assert no unit-projected version of the asymptotic main term.

The order in (13) cannot be improved for the unweighted coefficient alone by an extra logarithm. Every prime in \((V,2V]\) contributes 1. If \(q\le N^C\), only \(O_C(1)\) such primes divide \(q\), since \(V\) is a fixed power of \(N\). PNT gives a lower bound \(\gg V/\log N\). This does not assert a lower bound after arbitrary physical weights or inside the signed reciprocal sum.

## 6. Prime-weighted completion: why this is still neutral

For a normalized atom with prime on the short side, use the inherited completion
\[
 T_q=\frac1{Hq}\sum_{z,k\bmod q}
     \Gamma_q(z)\widehat B_q(k)S(z,k;q).
 \tag{14}
\]
Here \(\Gamma_q\) pushes the actual short-prime coefficient through
\((h,p)\mapsto Nh\bar p\bmod q\), and \(\widehat B_q\) is the unnormalized additive transform of the unit-projected long \(c\) coefficient.

Injectivity and the prime logarithmic square give
\[
 \|\Gamma_q\|_2^2\ll
 H\sum_{p\asymp U}(\log p)^2\ll HU\log U.
 \tag{15}
\]
Since \(V<q\) by a fixed power, Parseval and (13) give
\[
 \|\widehat B_q\|_2^2
 =q\sum_{\substack{v\asymp V\\(v,q)=1}}|B_q(v)|^2
 \ll_\eta qV/\log N.
 \tag{16}
\]
Using \(UV\asymp HQ\) and \(q\asymp Q\), their norm product is \(O_\eta(Hq)\).
The complete Kloosterman matrix has operator norm \(q\), so
\[
 |T_q|\ll_\eta q .
 \tag{17}
\]
Positive summation over \(O(Q)\) moduli is \(O_\eta(N)\), before any further physical restoration. The displayed ledger contains no negative logarithm and no fixed power saving. A change of normalization that moves the prime logarithm outside the coefficient does not remove its total cost.

The actual signed covariance can be smaller; (17) is an upper-bound limitation of this argument, not a no-go theorem for all methods.

## 7. Short complementary variable: exact boundary and retained limitation

The interval argument (11) is useful when \(M\) exceeds \(Z_1^2\) by a power. It is not automatically sharp throughout the short-\(c\) branch. In particular, we do not discard its \(Z_1^2\) error when \(M\) is close to \(Z_0\).

One entire boundary cell can instead be treated exactly. If
\[
 Z_0<n\le\min(2Z_0,Z_1),
\]
the only divisor of \(n\) exceeding \(Z_0\) is \(n\) itself. Thus
\[
 \boxed{c(n)=\mu(n)\frac{\log(n/Z_0)}D,\qquad
 |c(n)|\le\frac{\log2}D.}
 \tag{18}
\]
For fixed \(\eta>0\), eventually \(Z_1>2Z_0\), so this covers the first dyadic cell.

For \(1\le|h|\le H\), \(u\in(U,2U]\), \(U>H\), the number of ratio coincidences is
\[
 \#\{h_1u_2=h_2u_1\}\ll HU(1+\log H).
 \tag{19}
\]
To see this, write \(h_i=ag_i,u_i=bg_i\), with \((a,b)=1\).
The dyadic \(u\) restriction makes \(g_1,g_2\) comparable. In a block \(g_i\asymp G\), there are \(O(G^2)\) pairs, \(O(H/G)\) possible \(a\), and \(O(U/G)\) possible \(b\). Each block contributes \(O(HU)\), and there are \(O(1+\log H)\) blocks. Negative \(h\) costs a constant.

On good moduli and the boundary cell, (18)–(19) imply
\[
 \|\Gamma_c\|_2^2\ll
 \frac{HU(1+\log H)}{D^2}.
 \tag{20}
\]
The long prime Fourier norm is \(\ll qV\log V\) in square. Thus the remaining factor in the norm product is
\[
 \frac{\sqrt{(1+\log H)\log V}}D,
 \tag{21}
\]
which has constant order in a fixed power cell. This positive ratio bound again yields no total saving. We did not estimate the actual signed Möbius ray sums sharply.

Graham's all-prefix Barban–Vehov theorem is a natural classical input for the remaining short-\(c\) moment range. Its original repository PDF returned 403 in this investigation. Murty's introduction states the result, but this note only imports the independently readable Proposition 2.4 for (1). The middle short range and its signed ratio energy are not labeled closed.

## 8. Additive cancellation survives the taper exactly

Using \(b_t=(\mu_{>t})*\mathbf1\), including its value 0 at 1, we have
\[
 w(d)=\frac1D\int_{Z_0}^{Z_1}1_{d\le t}\frac{dt}t,
 \qquad
 c(n)=\frac1D\int_{Z_0}^{Z_1}b_t(n)\frac{dt}t.
 \tag{22}
\]
Route444's projected Davenport-convolution proof is uniform in this fixed power window: the lower endpoint is at least \(Z_0\), and all remaining scales are polynomial in \(N\). Averaging its bound gives, for every fixed \(A,C>0\),
\[
 \sup_{\xi\in\mathbb R}
 \left|\sum_{\substack{m\le M\\(m,q)=1}}c(m)e(\xi m)\right|
 \ll_{A,\eta,C}M(\log N)^{-A}
 \tag{23}
\]
for \(M\ge Z_0\), \(M,q\le N^C\). When \(t\ge M\), the integrand is zero. Intervals and polylogarithmic variation follow by subtraction and partial summation.

This controls additive tests, not the phase \(e_q(Nh\overline{pm})\). No conversion from one to the other has been assumed.

## 9. Exact audit and status

The checker uses formal \(\log p\) variables, multiplies (5) by \(D\), and compares degree-two polynomials with exact integer coefficients. It does not round logarithms. Results:

| Audit | Cases passed |
|---|---:|
| Actual logarithmic-taper Vaughan identities | 10,800 |
| Coefficient vanishing below the plateau | 60 |
| Exact lowest-boundary coefficient formula | 60 |
| Large-prime coefficient \(-1\) | 308 |
| Direct interval moment versus lcm expansion | 20 |
| Rational exponent checks | 84 |

Finite checks support the written algebra; they do not establish an infinite covariance theorem. Strict endpoint use, growing-\(q\) constants, prime logarithms, actual \((q,h)\) dependence and the short-variable counting error were separately reviewed in the text.

The next theorem still needs a fixed incremental saving for the actual signed packet, for example
\[
 \left|\mathcal T_{\mathrm{prime},c}\right|
 \ll_K N H^{-\theta}N^{o(1)}
 \quad\text{for some fixed }\theta>0,
 \tag{24}
\]
with all physical restoration included. A sufficiently strong quantified logarithmic alternative would also need its full restoration budget verified.

Route445 finishes the taper investigation and leaves the global Goal active at that explicit successor. U1, M2, H4, I30 and M1 retain their unclosed covariance cores. Binary Goldbach remains OPEN.
