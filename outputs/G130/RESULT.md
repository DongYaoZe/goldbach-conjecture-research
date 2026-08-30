# G130 RESULT — annular cutoff transport from 1/4^- to 1/3

Date: 2026-08-29  
Durable child: `goldbach-g130-260829`  
Logical session: `s_8c8f714771d753ceecbed6c4`

**Status: the exact cutoff difference is derived and the complete unfiltered physical annulus is unconditionally arbitrary-logarithmically small, by a non-tautological low-k support + whole-block Route011 argument. However, the exact centered difference is not pointwise just a divisor annulus: it also contains an off-divisor mean shell. More importantly, the global annulus bound is not sectorwise. Route057/G108/Route011 do not control the individual signed semiprime/Omega3 crossing cells, and the G123 semiprime survivor with p~N^(1/6), q~N^(5/6) is completely invisible to the annulus. No Goldbach closure results.**

No Lean/lake command was run. No push was performed. G130 writes only under `outputs/G130/`.

---

## 1. Setup and one necessary epsilon qualification

Put

\[
\eta_1=\frac14-\varepsilon,\qquad
\eta_2=\frac13,\qquad
\alpha_i=N^{\eta_i},\qquad
x_i(m)=\left\lceil\frac{m}{\alpha_i}\right\rceil-1.
\]

Both cutoffs are admissible fixed powers by G97/G98, since `0<eta_i<1/2`.

The task describes `eta_1=1/4^-` as the phase in which the only negative rough layer is `Omega=3`. This requires

\[
\eta_1\ge\frac15,
\]

so for the clean near-quarter phase I take

\[
\boxed{0<\varepsilon\le\frac1{20}.}
\tag{1.1}
\]

This also implies `epsilon<1/12`, which will be used below to show that an `alpha_1`-rough divisor annulus contains only singleton prime divisors. If one allows a larger epsilon, the general subset formula in Section 4 remains exact, but additional rough Omega layers and, once `epsilon>=1/12`, composite annulus divisors appear. The singleton-crossing picture must then be enlarged.

---

## 2. Exact primitive centered coefficient difference

For squarefree `m=N-n`, the exact primitive Route006 physical coefficient at cutoff `alpha` is

\[
P^*_{N,\alpha}(m)
=\mu(m)
\sum_{\substack{k\mid m\\k\le x_\alpha(m)\\(k,N)=1}}
\mu(k)\log\frac{k}{m},
\tag{2.1}
\]

and the complete switched mean coefficient is

\[
J_{N,\alpha}(m)
=\sum_{\substack{k\le x_\alpha(m)\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}.
\tag{2.2}
\]

Thus the exact primitive centered coefficient is

\[
\boxed{
C_{N,\alpha}(m)=P^*_{N,\alpha}(m)-\mu(m)J_{N,\alpha}(m).
}
\tag{2.3}
\]

Since `alpha_2>alpha_1`, we have `x_2(m)<=x_1(m)`. Subtracting (2.3) at the two cutoffs gives

\[
\boxed{
\begin{aligned}
C_{N,\alpha_2}(m)-C_{N,\alpha_1}(m)
={}&A^*_{12,N}(m)+B_{12,N}(m),\\
A^*_{12,N}(m)
={}&\sum_{\substack{d\mid m\\\alpha_1<d\le\alpha_2\\(m/d,N)=1}}
\mu(d)\log d,\\
B_{12,N}(m)
={}&\mu(m)
\sum_{\substack{x_2(m)<k\le x_1(m)\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}.
\end{aligned}}
\tag{2.4}
\]

The endpoint signs are exact:

- `d=alpha_1`, if integral, is low already at the first cutoff and is excluded;
- `d=alpha_2`, if integral, is high at the first cutoff but low at the second, so it belongs to the annulus;
- equivalently `k<m/alpha` is exactly `k<=ceil(m/alpha)-1`.

### Hostile correction to the proposed slogan

The **exact centered difference is not pointwise a divisor annulus**. It is the divisor annulus `A^*_{12,N}` **plus the off-divisor mean shell** `B_{12,N}`. The latter sums over all primitive `k` in the moving interval, not only `k|m`.

This is the same centering issue certified by G91/G119/G120. Any exact pointwise formula that writes the centered cutoff difference as only

\[
\sum_{\alpha_1<d\le\alpha_2,\ d\mid m}\mu(d)\log d
\]

is false before the complete mean is evaluated.

If the globally negligible nonprimitive physical packet is restored, the physical part becomes

\[
A_{12}(m)=
\sum_{\substack{d\mid m\\\alpha_1<d\le\alpha_2}}
\mu(d)\log d,
\tag{2.5}
\]

with the difference between (2.5) and `A^*_{12,N}` absorbed by the fixed-power nonprimitive error. This restoration is global, not a pointwise primitive identity.

---

## 3. Bulk form: why the singular-series parity term cancels

On the G119/G120 fixed-power bulk where both coefficient estimates apply,

\[
J_{N,\alpha_i}(m)
=-\mathfrak S(N)+O_{\varepsilon,A}(\log^{-A}N),
\]

and therefore

\[
C_{N,\alpha_i}(m)
=W_{\rm high,\alpha_i}(m)
+\mathfrak S(N)\mu(m)+o(1).
\tag{3.1}
\]

The parity term is independent of the cutoff, so on this bulk

\[
C_{N,\alpha_2}(m)-C_{N,\alpha_1}(m)
=A_{12}(m)+o(1).
\tag{3.2}
\]

This is only an **asymptotic bulk simplification** of the exact formula (2.4). Short `x_2(m)` ranges are absorbed globally by the same fixed-power support argument as in G97/G98/G121; they should not be assigned (3.2) pointwise.

---

## 4. Exact ordered-exponent classification of the physical annulus

Let

\[
m=p_1p_2\cdots p_r
\]

be squarefree, with

\[
p_1<\cdots<p_r,
\qquad
\beta_j=\frac{\log p_j}{\log N},
\qquad
\beta_S=\sum_{j\in S}\beta_j.
\]

Then the unrestricted physical annulus coefficient has the exact cell formula

\[
\boxed{
\frac{A_{12}(m)}{\log N}
=
\sum_{\varnothing\ne S\subseteq\{1,\dots,r\}}
{\bf 1}_{\eta_1<\beta_S\le1/3}
(-1)^{|S|}\beta_S.
}
\tag{4.1}
\]

Thus the exponent simplex is cut by the subset-sum hyperplanes

\[
\beta_S=\eta_1,
\qquad
\beta_S=\frac13.
\]

Odd-cardinality annulus divisors contribute negatively; even-cardinality annulus divisors positively. Equation (4.1) is the honest exact classification for arbitrary nonrough cells. Any attempt to replace the alternating subset sum by a sign-definite quantity needs a new estimate.

### Near-quarter rough simplification

Assume (1.1) and suppose `m` is `alpha_1`-rough. Then every `beta_j>eta_1`, and for every pair

\[
\beta_i+\beta_j>2\eta_1
=\frac12-2\varepsilon
>\frac13.
\]

Hence **no annulus divisor can contain two or more prime factors**. Therefore

\[
\boxed{
A_{12}(m)
=-\sum_{\substack{p\mid m\\\alpha_1<p\le\alpha_2}}
\log p.
}
\tag{4.2}
\]

This is the clean `1/4^- -> 1/3` crossing law.

---

## 5. What is actually reclassified when the cutoff is raised

A fixed integer never changes its total `Omega`. In particular an `Omega=3` complement does **not** become a semiprime. The precise statement is instead:

- each crossed singleton prime `p` creates an annular incidence `(d,k)=(p,m/p)`;
- for an `Omega=3` complement, the quotient `m/p` is a semiprime;
- at the level of the whole packet, old rough `Omega=2` cells become nonrough semiprime cells, while old rough `Omega=3` cells become nonrough `Omega=3` cells.

This distinction matters; there is no pointwise `Omega=3 -> Omega=2` bijection available for cancellation.

Let

\[
L_c(m)=
\sum_{\substack{p\mid m\\\alpha_1<p\le\alpha_2}}
\log p.
\]

For an `alpha_1`-rough squarefree composite, (4.2) and the full-centered formula give the following transport.

### Omega = 2

At `eta_1` the cell is rough and

\[
C_1=+\mathfrak S(N)+o(1).
\]

If no prime crosses, it stays rough and positive. If one prime `p` crosses while the other factor `q>alpha_2`, then

\[
\boxed{
C_2=\mathfrak S(N)-\log p+o(1),
\qquad
C_2-C_1=-\log p+o(1).
}
\tag{5.1}
\]

For fixed-power `p`, this is negative for large `N`. Thus the cutoff transport itself creates a new negative **nonrough semiprime** cell out of a previously favorable rough semiprime.

If both primes cross, then `m<=N^{2/3}` and the whole reflected support is power-small; this is not the macroscopic obstruction.

### Omega = 3 — the negative rough layer requested in the task

At `eta_1` the cell is rough and

\[
C_1=-\mathfrak S(N)+o(1).
\]

At least one prime must cross by `eta_2=1/3`, because three primes all strictly above `N^{1/3}` would have product `>N`. If the crossed set is `P_c`, then

\[
\boxed{
C_2=-\mathfrak S(N)-L_c(m)+o(1),
\qquad
C_2-C_1=-L_c(m)+o(1).
}
\tag{5.2}
\]

For each crossed `p`, the annular complementary factor `m/p` is a semiprime. The negative rough `Omega=3` layer has therefore **not disappeared by cancellation**; it has become a nonrough `Omega=3` layer with an additional negative logarithmic derivative.

A concrete fixed-exponent geometry, far outside Route057's quarter-quarter-half core, is

\[
\beta_1=\frac13-3\delta,
\qquad
\beta_2=\frac13+\delta,
\qquad
\beta_3=\frac13+\delta,
\tag{5.3}
\]

with fixed small `delta>0` chosen so that `beta_1>eta_1`. Then `sum beta_i=1-delta<1`, only `p_1` crosses, and

\[
A_{12}(m)=-\log p_1,
\qquad
m/p_1=p_2p_3\asymp N^{2/3+2\delta}.
\tag{5.4}
\]

This is a macroscopic high-`k` `Omega=3` crossing that Route057 does not cover.

### Omega = 4

For `eta_1 in [1/5,1/4)`, rough `Omega=4` is allowed and is positive at the first cutoff:

\[
C_1=+\mathfrak S(N)+o(1).
\]

At `eta_2`, at least two of its primes must lie at or below `N^{1/3}`. In the near-quarter regime only singleton divisors lie in the annulus, so

\[
C_2=+\mathfrak S(N)-L_c(m)+o(1).
\tag{5.5}
\]

This can also become negative. It is not one of the negative rough layers at `eta_1`, but it is another reason a cutoff transport cannot be treated as merely deleting old rough negativity.

---

## 6. New global lemma: the entire unfiltered physical annulus is small without using S1(alpha2)-S1(alpha1)

Let `P(alpha)` denote the complete squarefree physical high-divisor sum, with the standard nonprimitive bookkeeping restored. Then

\[
T_{12}:=P(\alpha_2)-P(\alpha_1)
\]

is exactly

\[
\boxed{
T_{12}
=
\sum_{\alpha_1<d\le\alpha_2}
\mu(d)\log d
\sum_{k<N/d}
\mu^2(dk)\Lambda(N-dk),
}
\tag{6.1}
\]

up to the already audited proper-prime-power convention common to both physical representations.

Crucially, I do **not** estimate (6.1) by recombining it with the low-divisor sum `S1`. Instead split the actual complementary modulus `k` at

\[
K_0=\sqrt N(\log N)^R,
\]

where `R` is chosen large enough for the fixed-power Route011 theorem at **both** `eta_1` and `eta_2`.

### 6.1 Low k: annulus-specific support is stronger than the G108 boundary bound

If `k<K_0` and `d<=alpha_2=N^{1/3}`, then

\[
m=dk<\alpha_2K_0
=N^{5/6}(\log N)^R.
\tag{6.2}
\]

Even more directly, the number of `(d,k)` incidences is at most `alpha_2 K_0`. With the two logarithmic weights,

\[
|T_{12}^{k<K_0}|
\ll
\alpha_2K_0(\log N)^2
\ll
N^{5/6}(\log N)^{R+2}
=O_A\!\left(\frac N{\log^A N}\right)
\tag{6.3}
\]

for every fixed `A`.

This uses the same support philosophy as G108 but exploits the sharper annulus fact `d<=alpha_2`, rather than the general Route062 boundary bound `d<=alpha^2`.

### 6.2 High k: difference of legal whole physical Route011 blocks

Partition `k>=K_0` into common dyadic blocks `I_H=[H,2H)`, clipping only at the natural top endpoint. On each block,

\[
T_{12,H}=P_H(\alpha_2)-P_H(\alpha_1).
\tag{6.4}
\]

G44's repaired Route011 proof separately makes the whole block mean small and the whole block physical sum small; G97/G98 certify the same fixed-power argument for every fixed `0<eta<1/2`. Hence, after asking for two extra logarithms of saving,

\[
P_H(\alpha_i)
=O_{A,\varepsilon}\!\left(\frac N{\log^{A+3}N}\right)
\]

for every high block and both `i=1,2`. If a block lies beyond the top range for `alpha_2`, its `P_H(alpha_2)` term is simply empty; the partial-top-block audit in G44 covers the other endpoint.

There are only `O(log N)` blocks, so

\[
\boxed{
T_{12}^{k\ge K_0}
=O_{A,\varepsilon}\!\left(\frac N{\log^A N}\right).
}
\tag{6.5}
\]

Combining (6.3) and (6.5),

\[
\boxed{
P(\alpha_2)-P(\alpha_1)
=O_{A,\varepsilon}\!\left(\frac N{\log^A N}\right).
}
\tag{6.6}
\]

This is a genuine non-tautological annulus estimate from audited inputs. It uses support below the root/polylog threshold and ordinary-prime AP distribution inside **whole unfiltered** high-`k` blocks. It never writes the annulus as `-(S1(alpha_2)-S1(alpha_1))` and never completes the full divisor identity.

### 6.3 Mean shell and centered difference

G97/G98/G119/G120 give, for each fixed cutoff,

\[
M_\triangle(N;\alpha_i)
=-\mathfrak S(N)C_\mu(N)
+O_{A,\varepsilon}\!\left(\frac N{\log^A N}\right).
\]

Therefore

\[
M_\triangle(N;\alpha_2)-M_\triangle(N;\alpha_1)
=O_{A,\varepsilon}\!\left(\frac N{\log^A N}\right).
\tag{6.7}
\]

Together with (6.6), this recovers

\[
\boxed{
\mathcal E_\triangle(N;\alpha_2)
-
\mathcal E_\triangle(N;\alpha_1)
=O_{A,\varepsilon}\!\left(\frac N{\log^A N}\right),
}
\tag{6.8}
\]

now with the physical annulus itself separately controlled.

---

## 7. Why this does not give the sectorwise cancellation sought by G130

Equation (6.6) is strong globally but is **not** the desired signed sector theorem.

### 7.1 Route011 is whole-block only

The high-`k` step bounds

\[
P_H(\alpha_2)-P_H(\alpha_1)
\]

only after all factor geometries, all `Omega` layers, and all annulus divisor parities in that original block remain together. G108/G123 explicitly forbid replacing this by a semiprime-restricted, least-prime-restricted, boundary-restricted, or `Omega=3`-restricted Route011 statement.

Thus (6.6) may be powered by cancellation **between exactly the cells whose individual signs we need to understand**.

### 7.2 G118 rules out the “small modulus means small packet” repair

G118 constructs factor-restricted transition packets whose AP moduli are inside classical BV but whose sieve main is of order `N`. BV controls the discrepancy around that main; it does not make the physical packet negligible. Therefore one cannot isolate an annular cell from (6.6) and appeal to its small base modulus.

### 7.3 Route057 removes only a narrow root core

Route057 can excise the polylog-balanced quarter-quarter-half `Omega=3` physical core at low-side price `o(N/log N)`. It does not cover a fixed-width exponent region such as (5.3), nor any `Omega=2` crossing. Hence Route057 does not turn the global annulus estimate into sectorwise control.

### 7.4 The mean shell has no factorwise pointwise cancellation

The exact centered difference (2.4) contains `B_{12,N}(m)`, an all-`k` mean shell. Its global sum is small by the whole mean theorem, but there is no exact `Omega`-restricted or factor-restricted zero. Re-centering a selected annular family would recreate the G91/G118 forbidden restricted-mean problem.

### 7.5 No exact Omega3-to-semiprime pairing exists

Raising the cutoff preserves `Omega(m)`. The only semiprime naturally attached to an `Omega=3` crossing is the quotient `m/p`. Pairing that quotient with a distinct `Omega=2` complement would require a new relation involving the reflected prime weight

\[
\Lambda(N-m),
\]

and no exact involution preserving that weight has been found. Summing all annulus divisors until such a relation appears simply reconstructs the complete low/high divisor identity, which Task 5 correctly forbids as analytic progress.

Hence the answer to Task 4 is bifurcated:

\[
\boxed{\text{the entire unfiltered annular scalar is controlled,}}
\]

but

\[
\boxed{\text{the useful sign-resolved / sectorwise annular packet is not controlled.}}
\]

---

## 8. Minimal survivors

There are two useful senses of “survivor,” and they should not be conflated.

### 8.1 Minimal survivor **inside the annular crossing packet**: Omega = 2

Take

\[
p\asymp N^\beta,
\qquad
q\asymp N^{1-\beta-\sigma},
\qquad
m=pq\asymp N^{1-\sigma},
\tag{8.1}
\]

where

\[
\eta_1<\beta\le\frac13,
\qquad
0<\sigma\ll1,
\qquad
1-\beta-\sigma>\frac12.
\]

Then at `eta_1` both primes are rough and

\[
C_1=+\mathfrak S(N)+o(1).
\]

At `eta_2`, `p` is low and `q` is high, so

\[
\boxed{
C_2=\mathfrak S(N)-\log p+o(1)<0,
\qquad
A_{12}(pq)=-\log p.
}
\tag{8.2}
\]

The annular complementary modulus for `d=p` is `k=q>sqrt N`, so the cell is not killed by low-`k` support. It is contained in a high-`k` whole Route011 block, but Route011 gives no estimate for this semiprime-restricted cell. Route057 is irrelevant because `Omega=2`.

This is the **minimal-Omega unresolved annular cell**.

### 8.2 Minimal survivor of the **whole cutoff-comparison strategy**: the G123 common semiprime

More decisively, choose

\[
\boxed{
p\asymp N^{1/6},
\qquad
q\asymp N^{5/6},
\qquad
m=pq\asymp cN<N.
}
\tag{8.3}
\]

For the near-quarter range (1.1),

\[
p<\alpha_1<\alpha_2<q.
\]

Thus the same divisor `p` is already low at **both** cutoffs. There is no annulus incidence at all:

\[
\boxed{A_{12}(pq)=0.}
\tag{8.4}
\]

At both cutoffs the primitive squarefree bulk coefficient is

\[
\boxed{
C_{N,\alpha_i}(pq)
=\mathfrak S(N)-\log p+o(1)
=\mathfrak S(N)-\frac16\log N+o(\log N)<0.
}
\tag{8.5}
\]

So the cutoff comparison cannot even see the current G123 minimal survivor. Even a hypothetical perfect sectorwise estimate for every annulus crossing would leave (8.3) unchanged.

This is the strongest obstruction to interpreting cutoff transport as a route to closure.

---

## 9. Explicit rejection of the tautological route

For a fixed squarefree composite `m`, one may of course combine

\[
W_{\rm low,\alpha}(m)+W_{\rm high,\alpha}(m)=0
\]

at the two cutoffs and identify the annulus with the opposite change of the low divisor sum. Globally this says schematically

\[
P(\alpha_2)-P(\alpha_1)
=-(S_1(\alpha_2)-S_1(\alpha_1))
\]

up to the already tracked prime-power bookkeeping.

That identity is exact but analytically circular for G130: it merely moves the same divisor mass from one half of the hyperbola to the other. I did **not** use it to prove (6.6).

Likewise, completing the ordered-exponent subset sum (4.1) over all divisors until it collapses to the full Möbius-log identity is not a sectorwise estimate and should not be counted as progress.

---

## 10. Classification of the requested claims

| Claim | G130 verdict |
|---|---|
| Exact centered cutoff difference is a pure divisor annulus | **refuted**; exact formula is annulus + off-divisor mean shell (2.4) |
| Exact physical cutoff difference is divisor annulus `(alpha1,alpha2]` | **proved exact**, with primitive gcd qualifier before global restoration |
| General ordered-exponent classification | **proved exact** by subset formula (4.1) |
| Near-quarter rough annulus contains only singleton primes | **proved for `epsilon<1/12`; clean task phase uses `epsilon<=1/20`** |
| Old rough Omega3 becomes a semiprime pointwise | **refuted wording**; Omega is invariant; its crossed quotient is semiprime |
| Old rough Omega3 at eta1 becomes nonrough Omega3 at eta2 | **proved exact**; coefficient shifts by `-sum crossed log p` |
| Old rough positive Omega2 can become negative nonrough semiprime | **proved exact**; coefficient `S(N)-log p+o(1)` |
| Whole unfiltered physical annulus is `O_A(N/log^A N)` | **proved from audited inputs**, via low-k support + whole physical Route011 blocks |
| This physical-annulus bound merely uses `S1(alpha2)-S1(alpha1)` | **no**; the proof in Section 6 avoids that tautology |
| Whole centered cutoff difference is arbitrary-log small | **proved / independently rederived** |
| Route057 is needed for the global annulus bound | **no**; it is unnecessary globally |
| Route057 + G108 + Route011 control each signed annular sector | **no** |
| Factor-restricted high-k Route011 is legal | **refuted by G108/G123; whole blocks only** |
| Small annular AP modulus makes a selected physical packet small | **refuted by G118-type main-term obstruction** |
| Minimal unresolved annular total-Omega geometry | **Omega=2 one-cross semiprime**, (8.1)-(8.2) |
| Minimal survivor of the whole cutoff-comparison strategy | **p~N^(1/6), q~N^(5/6)** with zero annulus difference and coefficient (8.5) |
| Goldbach conjecture | **open** |

---

## 11. What this audit adds to Route069

The cutoff-averaging idea has one rigorous positive output and one hard limitation.

**Positive:** the `1/4^- -> 1/3` **physical annulus itself** is globally arbitrary-logarithmically small by an independent route: annulus-specific low-`k` support plus the repaired fixed-power whole physical Route011 theorem. This is stronger information than merely quoting global alpha-invariance, because it isolates the physical difference without evaluating it as a low-divisor difference.

**Limitation:** this small scalar does not identify where the cancellation occurs. The exact sign cells show that raising the cutoff simultaneously

- makes some formerly positive rough semiprimes negative,
- makes the already-negative rough `Omega=3` layer more negative on crossed cells,
- can make positive rough `Omega=4` cells negative,
- and leaves the `p~N^(1/6),q~N^(5/6)` semiprime obstruction completely unchanged.

Therefore cutoff transport/averaging may still improve a future theorem interface, but **current Route057/G108/Route011 machinery does not extract a parity-sensitive sectorwise gain from the annulus**. A genuinely new signed cross-cell estimate would still be required.

Goldbach remains open.

---

## 12. Reproducibility

`outputs/G130/annulus_check.py` independently checks the exact primitive formula (2.4) at

\[
N=10^6,\qquad \eta_1=0.24,\qquad \eta_2=1/3.
\]

It verifies 3041 squarefree `m<=5000`; the maximum numerical discrepancy between the two sides is

\[
3.552713678800500929\times10^{-15}.
\]

It also checks every `alpha_1`-rough squarefree composite `m<=200000` in that finite model and finds no annulus divisor with `Omega(d)>=2`, consistent with the exact inequality `2 eta_1>1/3`.

Captured output: `outputs/G130/annulus_check.txt` (`PASS`). Computation is corroboration only; the proofs above are algebraic/analytic.
