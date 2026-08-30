# G261 RESULT — Heath--Brown creates real multilinearity, but only the clean Type-I wedge is currently controllable

Date: 2026-08-30  
Durable child: `goldbach-g261-260830`  
Logical session: `s_72d26dac54b682cea512a50a`  
Session run: `r_2fd9795ee43673341e7b73ea`

## Verdict

**PARTIAL REGION + THEOREM NEAR-MISS / NEGATIVE CERTIFICATE.**

Apply the Heath--Brown identity with justified depth

\[
\boxed{K=3}
\]

to the prime variable in the reflected prime-selector face

\[
\mathcal P_R(N)
=(\Lambda\oplus\nu_R)(N)
=\sum_q c_R(q)
\sum_{m<N/q}\mu(m)\Lambda(N-qm).
\]

This does produce genuinely multilinear fixed-target packets. On a dyadic prime block `[x,2x]`, the j-th Heath--Brown term has the exact shape

\[
\sum_{\substack{
 a_1\cdots a_j b_1\cdots b_j+qm=N\\
 a_i\le(2x)^{1/3}\\
 x<a_1\cdots a_jb_1\cdots b_j\le2x}}
\mu(a_1)\cdots\mu(a_j)\mu(m)\log b_1,
\tag{1}
\]

up to the fixed coefficient `(-1)^{j-1} binom(3,j)`. In the `j=3` term there are legitimate boxes with three power-scale variables `b_1,b_2,b_3\asymp x^{1/3}` after `N` is fixed.

There is a real positive region. If one prime-side variable `v` can be left as a smooth/constant/logarithmic free factor and the product `h` of all the other prime-side variables satisfies

\[
\boxed{
\frac{h}{(h,q)}
\le
\frac{(N/q)^{1/2}}{(\log (N/q))^{B}},
}
\tag{2}
\]

then varying `v` makes the reflected Möbius variable `m` run through one residue class modulo `h/(h,q)`. Maximal all-residue Möbius Bombieri--Vinogradov plus Abel summation therefore gives arbitrary logarithmic saving after the standard fixed-order divisor-weight bookkeeping. For `q=1`, every such localized box is

\[
\boxed{O_A(N/\log^A N)}
\tag{3}
\]

for every fixed `A`, after taking `B=B(A)` sufficiently large.

However, the balanced Heath--Brown Type-II/III boxes do **not** map to the current Type-I/II/III dispersion theorems. The first hard Type-II form is

\[
\boxed{
T_{II}(N)=
\sum_{u\asymp U}\alpha_u
\sum_{v\asymp V}\beta_v\mu(N-uv),
\qquad
U,V\asymp N^{1/2},
}
\tag{4}
\]

where both `alpha` and `beta` are nontrivial fixed-depth convolution coefficients. The first hard Type-III witness is the cube-root packet

\[
\boxed{
T_{III}(N)
\sim
\sum_{v_1,v_2,v_3\asymp N^{1/3}}
(\log v_1)\mu(N-v_1v_2v_3).
}
\tag{5}
\]

Fixing two variables in (5) produces a Möbius progression with modulus about `N^{2/3}`, outside classical Möbius-BV. Grouping two variables to bring the modulus down to `N^{1/3}` puts a non-smooth divisor/convolution coefficient on the quotient, so the unweighted Möbius-BV theorem no longer applies. Expanding that coefficient restores the trilinear form.

D. H. J. Polymath's deep “Type I/II/III” machinery is a theorem about **arithmetic-progression discrepancies averaged over moduli**. It is not a theorem for the fixed-target correlations (4)--(5). Route121 also prevents one from treating the selector `q` as a freely available substitute averaging family: on selector-retained shares every nonzero `q>1` correction vanishes termwise, and ordinary `q`-localization isolates the `q=1` atom.

The most obvious special rescue for (5) is to recombine its cube-root factors into a `d_3`-like reflected additive convolution. I checked this against Jared Duker Lichtman's primary shifted-prime/Mobius source: its higher divisor--Mobius theorem averages the additive shift entering `mu(n+h)` over `h<=H`, and explicitly emphasizes that this shift averaging is needed. It therefore does not specialize to `mu(N-n)` for one adversarial fixed `N`. The related Matomaki--Radziwill--Tao long-shift results cached in the project likewise give almost-all-shift / almost-all-N conclusions, not an every-target theorem. So the `d_3` reassembly is a genuine near-hit but not a current fixed-N closure.

Thus Heath--Brown gives genuine multilinearity and a nontrivial controllable Type-I wedge, but no current audited Type-II/III or dispersion theorem closes the surviving fixed-`N` power-scale packets. Goldbach remains open.

---

## Averaging source

### Positive Type-I region

Write a localized Heath--Brown box as

\[
hv+qm=N,
\tag{6}
\]

where `v` is the clean free factor and `h` is the product of the other prime-side factors. Put

\[
g=(h,q),\qquad h_0=h/g.
\]

If `g\nmid N`, the cell is empty. If `g\mid N`, varying `v` is equivalent to varying

\[
m=\frac{N-hv}{q}
\]

in one residue class modulo `h_0` (after dividing the equation by the common gcd in the standard way).

The exact averaging source is therefore:

\[
\boxed{\text{the reflected Möbius variable }m\text{ along one AP as the clean factor }v\text{ varies}.}
\]

The fixed target `N` only determines the residue class. It is not averaged.

For a logarithmic free weight, after `m=N-hv` in the `q=1` case,

\[
\log v=\log\frac{N-m}{h},
\]

which has endpoint size and total variation `O(\log N)`. Abel summation therefore reduces the weighted progression to maximal partial Möbius sums.

### Hard Type-II/III region

No currently legal averaging source has been identified that removes fixed `N`.

- In (4), `u` and `v` are genuine averaging variables, but after converting one side into a progression the other side leaves a nontrivial coefficient `beta_{(N-m)/u}` rather than a bounded-variation scalar weight.
- In (5), fixing two long variables gives modulus `\asymp N^{2/3}`; grouping variables to get a smaller modulus creates a divisor-convolution coefficient.
- The selector `q` is not a generic outer modulus average on the hard support because Route121 isolates the `q=1` atom there.

So the surviving problem has internal long-variable averaging, but **current theorems do not turn that averaging into a fixed-target cancellation estimate**.

---

## Fixed-N audit

The clean Type-I estimate genuinely survives fixing `N` because Murty--Vatwani Proposition 3 maximizes over **all** residue classes:

\[
\sum_{r\le X^{1/2}/(\log X)^B}
\max_{a\pmod r}\max_{Y\le X}
\left|
\sum_{\substack{n\le Y\\n\equiv a\pmod r}}
\mu(n)
\right|
\ll_A \frac{X}{(\log X)^A}.
\tag{7}
\]

Thus the residue `N mod r` may depend on the fixed Goldbach target without violating the theorem. No averaging over Goldbach targets is introduced.

The Type-II/III step fails for exactly the opposite reason. Polymath's Theorem 1.1 and its Type-I/II/III reductions estimate sums of prime AP discrepancies over an outer modulus family. Their deep dispersion/Kloosterman averaging is not an estimate for

\[
\mu(N-uv)
\quad\text{or}\quad
\mu(N-v_1v_2v_3)
\]

with one prescribed `N`.

The fixed-target obstruction cannot be hidden in the selector band. Current Route121 proves that, on a selector-retained share `y`, the whole exact selector coefficient is already the `q=1` coefficient; no `q>1` correction is supported at that same share. Moreover the support gap `{1}\cup(R,Q_A]` lets an ordinary smooth multiplicative localizer select `q=1` alone.

Therefore a localization-stable theorem for the Heath--Brown packets would already have to solve the singleton fixed-target `q=1` problem.

---

## Quantitative ledger

Put

\[
L=\log N,
\qquad
R=\exp((\log\log(3N))^3).
\]

The required target is

\[
\boxed{o(N/L).}
\tag{8}
\]

### Heath--Brown depth and factor lengths

For `K=3`, on `[x,2x]`,

\[
\Lambda
=3\mu_{\le}*L
-3\mu_{\le}^{*2}*1*L
+\mu_{\le}^{*3}*1^{*2}*L,
\tag{9}
\]

where

\[
\mu_{\le}(a)=\mu(a)1_{a\le(2x)^{1/3}}.
\]

Thus the `j=3` term has six multiplicative factors, three of which are truncated at cube-root scale and three of which are unrestricted `1,1,L` factors.

After ordinary dyadic localization the number of boxes is at most

\[
O(L^6).
\]

This is only a fixed polylogarithmic loss.

### Coefficient norms

- individual Möbius coefficients: `<=1`;
- the logarithmic factor: `<=L`;
- grouped fixed-depth convolution coefficients: `tau_C(n)L^{O(1)}` pointwise for fixed `C`;
- their dyadic `L^2` norms: `\ll X L^{O(1)}` on a scale `X` by standard fixed divisor moments.

Hence arbitrary-log Möbius-BV has enough slack to pay all fixed K=3 coefficient and localization losses in the clean Type-I region.

### Selector lengths

Current Route118 already proves that, after the high-q tail,

\[
q=1
\quad\text{or}\quad
R<q\le Q_A,
\qquad
Q_A=\exp(O_A((\log\log N)^4))=N^{o(1)}.
\]

It also certifies the actual-modulus Type-I threshold

\[
\frac d{(d,q)}
\le
\frac{(N/q)^{1/2}}{(\log(N/q))^B}.
\]

The Heath--Brown clean-factor lemma has the same progression geometry with the grouped complementary product `h` replacing `d`.

### Clean Type-I size

For q=1 and prime-side scale `hv\asymp N`, the condition

\[
h\le N^{1/2}L^{-B}
\]

is equivalent to a clean free factor

\[
v\ge N^{1/2}L^B.
\]

The aggregate of such boxes is `O_A(N/L^A)` for arbitrary fixed A.

This is a nontrivial power-scale region, not merely a boundary estimate.

### Balanced Type-II size

For

\[
U,V\asymp N^{1/2},
\]

the trivial absolute bound for (4), including fixed divisor/log weights, is

\[
N L^{O(1)},
\]

which is far above (8).

A Cauchy audit is informative but not itself a proof. Suppose

\[
\sum_{u\sim U}|\alpha_u|^2\ll U L^C,
\qquad
|\beta_v|\ll L^C.
\]

Then

\[
|T_{II}|^2
\le
\left(\sum_u|\alpha_u|^2\right)
\sum_u\left|\sum_v\beta_v\mu(N-uv)\right|^2.
\tag{10}
\]

The diagonal `v_1=v_2` alone contributes to `|T_{II}|` at most

\[
\frac{N}{\sqrt V}L^{O(C)}.
\tag{11}
\]

At `V\asymp N^{1/2}`, this is

\[
N^{3/4}L^{O(C)}=o(N/L).
\]

So the diagonal/Cauchy loss would be acceptable. The missing off-diagonal cancellation is

\[
\boxed{
\sum_{u\sim U}
\mu(N-u v_1)\mu(N-u v_2),
\qquad v_1\ne v_2,
}
\tag{12}
\]

averaged over `v_1,v_2`. A logarithmic saving in the corresponding second moment would suffice, but no audited theorem gives it uniformly for every fixed `N` in the needed growing-slope ranges.

### Balanced Type-III size

For `V_1,V_2,V_3\asymp N^{1/3}`:

- fixing two variables gives progression modulus `V_1V_2\asymp N^{2/3}`;
- classical maximal Möbius-BV only reaches `N^{1/2}L^{-B}`;
- grouping two factors reduces the visible modulus to `N^{1/3}` but replaces the clean coefficient by a `d_2`-type convolution weight, outside (7).

Thus the cube-root packet is not controlled by the classical Type-I mechanism.

### Prime powers

Since `|nu_R|<=1`, proper prime powers on the prime side contribute at most

\[
O(\sqrt N L^2),
\]

which is power-negligible relative to (8). They are not the obstruction.

---

## Primary-source ledger

### 1. Heath--Brown identity and the Type-I/II/III AP interface

**D. H. J. Polymath**, *New equidistribution estimates of Zhang type*, Algebra & Number Theory **8** (2014), no. 9, 2067--2199; arXiv:1402.0811v3.

Primary source checked directly.

- **Lemma 3.3, equation (3.3), arXiv PDF p.16 (PDF P15):** for every integer `K>=1`, the exact identity
  \[
  \Lambda=\sum_{j=1}^K(-1)^{j-1}\binom Kj
  \mu_{\le}^{*j}*1^{*(j-1)}*L
  \]
  holds on `[x,2x]`, with `mu_<=` truncated at `(2x)^{1/K}`.
- **Theorem 1.1, arXiv PDF pp.2--3:** exponent of distribution `1/2+7/300` for `Lambda` in APs to restricted smooth squarefree moduli, with a sum over the modulus family and CRT-compatible invertible residues; the implied constant is independent of the permitted residue classes.
- **Overview, pp.3--4 and Section 3:** the Heath--Brown identity is used to reduce that AP-distribution problem to Type I/II/III families. The deep estimates therefore have an outer AP-modulus/discrepancy architecture.

Uniformity audit: strong in the allowed residue classes, but the theorem is **not** a statement for every fixed additive target `N` in (4)--(5). Its Type-II/III estimates cannot be imported by terminology alone.

### 2. Maximal all-residue Möbius Bombieri--Vinogradov

**M. Ram Murty and Akshaa Vatwani**, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. **33** (2018), 111--123.

Primary source checked directly.

- **Proposition 3, printed p.115 (PDF P4), citing Siebert--Wolke:** for every fixed `A>0`, some `B=B(A)` gives
  \[
  \sum_{q\le x^{1/2}/(\log x)^B}
  \max_{a\pmod q}\max_{y\le x}
  \left|
  \sum_{n\le y,\ n\equiv a\pmod q}\mu(n)
  \right|
  \ll_A x(\log x)^{-A}.
  \]

Residue audit: **all** residue classes, primitive or nonprimitive. This is why fixed `N` is harmless in the clean Type-I lemma.

### 3. Shifted divisor--Mobius near-hit (interface audit only)

**Jared Duker Lichtman**, *Averages of the Mobius Function on Shifted Primes*, Q. J. Math. **73** (2022), 729--757. Cached primary TeX checked directly at `outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`.

Its divisor-correlation theorem averages

\[
\sum_{h\le H}
\left|
\sum_{n\le X}\mu(n+h)\prod_i d_{k_i}(n+a_i)
\right|
\]

under `log H/log_2 X -> infinity`; the source explicitly emphasizes the need to average the shift `h` entering Mobius. The reflected cube-root HB packet instead fixes the additive target and contains `mu(N-n)`. Thus this theorem is a near-hit in coefficient type but has the wrong averaging direction. It is used here only to certify that the obvious shifted-divisor shortcut does not give the required every-fixed-N bound.

No other external theorem is used to claim a new estimate in this result. Current parent Routes111/117/118/120/121/122 are used as already-audited project inputs for selector support, prior Type-I removal, divisor-weight bookkeeping, and the fixed-target polynomial-Möbius near-miss.

---

## Reusable statement

### Lemma — clean-free-factor Heath--Brown Type-I deletion

Fix a Heath--Brown depth `K=3` and a fixed-order dyadic/smooth localization. Consider a q-cell of a resulting packet in which the prime-side product is `hv`, where:

1. `v` carries a coefficient of bounded variation after the linear substitution into the reflected variable (this includes a smooth dyadic factor, the constant-one factor, or `log v`);
2. the grouped coefficient of `h` is fixed-order divisor-bounded;
3. the exact equation is
   \[
   hv+qm=N;
   \]
4. the actual progression modulus satisfies
   \[
   h/(h,q)\le (N/q)^{1/2}(\log(N/q))^{-B}.
   \]

Then, after summing the modulus family in the same aggregate manner as the maximal all-residue Möbius-BV theorem and paying fixed polylogarithmic/divisor losses, for every fixed `A` one may choose `B=B(A)` such that the packet is

\[
\boxed{O_A(N/\log^A N).}
\]

For `q=1`, this is an unconditional proved lemma from Murty--Vatwani Proposition 3 plus Abel summation and standard divisor-weight pruning. The averaging variable is the reflected Möbius variable `m`; `N` remains fixed.

### No-go — current blockwise Type-II/III machinery

After K=3 Heath--Brown decomposition, the surviving balanced boxes include forms (4) and (5). In those boxes one cannot simultaneously make the visible progression modulus square-root-small and leave an unweighted/bounded-variation Möbius progression. Current Polymath/Zhang-style Type-I/II/III theorems control a different object: AP discrepancies averaged over moduli.

Therefore:

\[
\boxed{
\text{“apply Heath--Brown, then invoke current Type II/III estimates”}
\text{ is not a legal closure of }\mathcal P_R(N)
}
\]

for every fixed even `N`.

A genuinely sufficient new theorem would be a fixed-target bilinear second-moment estimate strong enough to give, uniformly for hard `UV\asymp N`,

\[
\sum_{u\sim U}
\left|\sum_{v\sim V}\beta_v\mu(N-uv)\right|^2
\ll
UV^2(\log N)^{-C}
\]

with enough fixed `C` to absorb the coefficient and dyadic losses; or an equivalent signed fixed-target trilinear theorem for (5). Such a theorem is substantially closer to the Route111/122 two-Möbius obstruction than to a routine AP Type-III estimate.

---

## Goldbach

\[
\boxed{\text{OPEN}.}
\]

G261 proves a reusable fixed-N Type-I deletion for clean Heath--Brown factors and identifies genuine two-/three-long-variable hard packets. It does **not** prove the necessary fixed-target Type-II/III cancellation, and it does not close the reflected prime-selector face or binary Goldbach.
