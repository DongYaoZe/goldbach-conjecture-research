# G63 TRACE — hostile audit of the stable pure tail and long-Lambda endpoint

Date: 2026-08-29  
Durable child id: `goldbach-g63-260829`  
Logical session: `s_04cea8e823e2260efa1f9995`  
Active run: `r_735efdbfad157db585d56db2`

## 0. Scope / hard constraints

Task packet: `tasks/G63.md`.  I obeyed the child isolation rule: every new file is under `outputs/G63`.  I did not run Lean/lake and did not push.

The durable session was started in Goal mode and bound with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g63-260829 --session-id s_04cea8e823e2260efa1f9995
```

which returned

```text
goldbach-g63-260829 session=s_04cea8e823e2260efa1f9995
```

## 1. Inputs actually read

Mandatory project material:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G63.md`;
- Routes 010, 014, 033, 039, 040, 041, 042, 043, 044, 045;
- `outputs/G55/RESULT.md`, `G56/RESULT.md`, `G61/RESULT.md`, `G62/RESULT.md`;
- Route006 exact triangular criterion, because G63 explicitly asks about its actual localization.

Two later cross-references were also read because a mandatory input points to them or they are the immediate geometry continuation:

- `PARENT_ROUTE_046_long_Lambda_survivor.md`;
- `PARENT_ROUTE_047_motohashi_BV_correction.md`.

This matters because Route044 now contains an explicit withdrawal and directs the reader to Route047.  G63 does **not** independently re-audit Motohashi 1976; it merely does not repeat a claim that Route044 itself has withdrawn.

Primary sources:

1. James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, local source archive `literature/maynard_2006.08250_source.tar`, member `Uniform.tex`.
   SHA-256 of archive:
   `C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`.
   Read literally: `prpstn:MainProp`, the source sentence about the sign of `delta`, `prpstn:Triple` and proof context, `lmm:ExtendedTypeII`, and nearby Type-II/Zhang reduction material.

2. Jared Lichtman, local source archive `literature/lichtman_2309.08522_source.tar`, member `primesAPGold2.tex`.
   SHA-256:
   `A9DDB5EB9B402AA9B934DFDF5CF8F347BEA64DBD2C82B6DD58299AC144A8425F`.
   Read literally: `proposition:DoubleDivisor`, `lemma:Fundamental`, `proposition:MainProp`, and the Heath--Brown reduction context.

3. Henryk Iwaniec, *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), 2337--2354, DOI 10.4171/RMI/1381.  Local PDF `literature/iwaniec_2022_large_sieve_prime_moduli.pdf`, SHA-256:
   `86C22DD08687EFFB6E458E45C33EF4220F3F02860575EB488D87BE6DB29A568B`.
   I checked the publisher PDF visually/textually as well as the local file.  Relevant items: (1.4), Theorems 2--4, especially Theorem 4 and its crop `1-log n/log N` at `N=Q^2`.

## 2. Stable-tail algebra re-derived from scratch

Put

\[
H(n)=1_{n>1},\qquad L(1)=0,\quad L(n)=\log n\ (n>1).
\]

For the compressed pure sector,

\[
F_s(n)=\sum_{b_1\cdots b_s=n\atop b_i>1}\log b_1
      =(L*H^{*(s-1)})(n).
\]

At each fixed integer `n`, `H^{*r}(n)=0` once `r>Omega(n)`, so all geometric sums below are coefficientwise finite; there is no convergence issue.  Since `delta_1+H=1` (the constant-one arithmetic function) and `1^{-1}=mu` under Dirichlet convolution,

\[
\sum_{r\ge0}(-H)^{*r}=\mu.
\]

Therefore

\[
\begin{aligned}
\sum_{s\ge4}(-1)^{s-1}F_s
&=-L*H^{*3}*\sum_{r\ge0}(-H)^{*r}\\
&=-L*H^{*3}*\mu\\
&=-(L*\mu)*H^{*3}\\
&=-\Lambda*H^{*3}.
\end{aligned}
\]

The finite identity is equally exact.  The tail after `K` is

\[
\sum_{s\ge K+1}(-1)^{s-1}F_s=(-1)^K\Lambda*H^{*K},
\]

hence

\[
\boxed{\sum_{s=1}^K(-1)^{s-1}F_s
=\Lambda+(-1)^{K+1}\Lambda*H^{*K}.}
\]

### Prime powers / small Omega

For `n=p^e`,

\[
H^{*r}(p^e)=\binom{e-1}{r-1}
\]

and

\[
(\Lambda*H^{*3})(p^e)
=\binom{e-1}{3}\log p,
\]

so the stable tail equals

\[
-\binom{e-1}{3}\log p.
\]

It is zero for `e<4`, but **not** for proper prime powers with `e>=4`.  For squarefree `Omega(n)=4`, the tail is just `-F_4=-6\log n`; for `Omega<4` it is zero.  These checks agree with the general convolution identity.

Reproducibility: `stable_tail_probe.py` checks the stable tail for every `n<=500`, the finite identity for `K<=7`, prime powers through exponent 8, and finds errors only at floating roundoff (`<2e-13`).  Output: `stable_tail_probe.txt`.

## 3. Localization: what commutes with the cross-s collapse and what does not

This is the first place where a correct pointwise identity can be misused.

### 3.1 Safe before/through the `s`-sum

Any external factor `W(n,k,N)` depending on the **total integer** `n` and external parameters, but not on a chosen factorization or on `s`, may multiply the identity pointwise:

\[
W(n,k,N)\sum_{s\ge4}(-1)^{s-1}F_s(n)
=-W(n,k,N)(\Lambda*H^3)(n).
\]

Thus the following Route006 features do **not** break the algebraic identity, provided the cross-`s` sum is performed first:

- the moving endpoint `1_{n<Y_k}`;
- the congruence `1_{n\equiv N (mod k)}` or its centered version;
- the reflected factor `mu(N-n)`;
- `log(k/(N-n))`;
- a dyadic block condition on the external modulus `k`;
- a dyadic/smooth condition on the total product `n`.

The Route006 functional is linear in the arithmetic function replacing `Lambda(n)`, so the completed stable tail may be inserted **as a whole**.

Also safe is a fixed convolutional localization of the first three `H` slots while the geometric remainder stays completely unlocalized.  If `A_1,A_2,A_3` are fixed arithmetic weights replacing those three slots, then

\[
\sum_{s\ge4}(-1)^{s-1}L*A_1*A_2*A_3*H^{*(s-4)}
=-\Lambda*A_1*A_2*A_3.
\]

This is the algebraic reason one may first collapse and then smoothly partition the three final `H` factors.

### 3.2 Unsafe / changes the collapsed first factor

The following operations cannot be frozen independently in each `s`-layer and then identified with a cell of `-Lambda*H^3`:

1. **Pre-localizing the distinguished logarithmic `L` slot.**  If `L` is replaced by `L_I`, the collapse is
   \[
   -(L_I*\mu)*H^3,
   \]
   not `-(Lambda_I)*H^3`.  The coefficient `L_I*mu` generally has composite support.  The probe gives the decisive toy example
   \[
   (L_{\{2\}}*\mu)(6)=-\log2,\qquad \Lambda(6)=0.
   \]
   Therefore the short-`Lambda` slot used below must be localized **after** the cross-`s` collapse, not identified with a pre-existing dyadic HB log slot.

2. **Localizing every `H` slot in an `s`-dependent way.**  Replacing all later copies of `H` by a restricted `H_I` changes the geometric inverse from `mu=(delta+H)^{-1}` to `(delta+H_I)^{-1}`.  Existing factor-by-factor dyadic boxes whose number of labels changes with `s` do not cancel cellwise.

3. **`s`-dependent ordering/subproduct/largest-factor cuts.**  Unless they can be expressed as a common total-product weight or as fixed initial convolution factors with an untouched geometric tail, they destroy the exact geometric series.

Operationally: **sum the pure `s>=4` layers at the arithmetic-function level first; only then partition the resulting four slots `Lambda,H,H,H`.**

## 4. Maynard `prpstn:Triple`: literal source audit

Maynard's proposition states

\[
QR=x^{1/2+\delta},\qquad N_1N_2N_3M\asymp x,
\]

and requires

\[
M<\min\left(
\frac{R}{x^{4\delta}(\log x)^C},
\frac{Q^{1/2}}{x^{2\delta}(\log x)^C}
\right),
\tag{T}
\]

with `C=C(A)`.  The residual coefficient satisfies only

\[
|\alpha_m|\le\tau(m)^A;
\]

there is no Siegel--Walfisz condition on this residual.  The other three variables carry smooth functions supported on `[1,2]` with polylogarithmic derivative bounds.  The conclusion is

\[
\sum_{q\sim Q}\sum_{r\sim R}\sup_{(a,qr)=1}|\Delta(a;qr)|
\ll_A x/(\log x)^A.
\]

The proof explicitly handles a tiny displayed `N_i` by the individual double-divisor lemma, so there is no hidden lower bound on the three `H` slot lengths.

### 4.1 `delta=0` is legal for `Triple`

The source says immediately after `prpstn:MainProp`:

> Proposition MainProp (and the subsequent propositions in this section) does not require that `delta>0`.

`prpstn:Triple` is one of those subsequent propositions.  Therefore Route045 was right to use the root case `delta=0`; there is **no** positive-delta requirement in `Triple` itself.  It is better not to describe this as an “epsilon absorption”: the proposition has the explicit `x^{4delta}`, `x^{2delta}` losses and a logarithmic margin, not a hidden source epsilon.

By contrast, Maynard's later **Lemma** `lmm:ExtendedTypeII` literally starts `Let delta,A>0`; one must not transfer the preceding proposition sentence to this lemma.

### 4.2 Exact root/polylog short-Lambda range

At exact separated balance `Q=R=x^{1/4}` and `delta=0`, (T) becomes

\[
M<x^{1/8}/(\log x)^C,
\]

because the `Q^{1/2}` branch is limiting.

More generally write

\[
Q=x^{1/4}(\log x)^u,\qquad R=x^{1/4}(\log x)^v.
\]

Then `x^delta=(log x)^{u+v}` and the two ceilings are

\[
x^{1/4}(\log x)^{-4u-3v-C},
\qquad
x^{1/8}(\log x)^{-3u/2-2v-C}.
\]

For any fixed polylog-balanced box in `(u,v)`, this is safely summarized as

\[
\boxed{M<x^{1/8}/(\log x)^{C'}}
\]

for a sufficiently enlarged fixed `C'`.  For a merely unspecified `x^{o(1)}` root displacement, the exact formula (T), not a universal fixed `C'`, is the safe statement.

### 4.3 `alpha_m=Lambda(m)/log x`

After the stable-tail collapse, the distinguished slot really is `Lambda`.  On a dyadic positive-power scale, `Lambda(m)/log x` is divisor-bounded; if one wants a completely trivial uniform normalization use `Lambda(m)/(2log x)`.  Restoring the normalization costs one logarithm and is absorbed by asking for a larger theorem accuracy `A`.

The three `H` slots have unit arithmetic coefficient and can be partitioned into Maynard's smooth displayed slots.  Prime restrictions on the two modulus factors are harmless because the desired balanced prime-pair family is a subset of Maynard's nonnegative absolute `(q,r)` sum.  Route006 already discards `(k,N)>1` at power-saving cost, so the Goldbach residue is primitive on the relevant block.

**Standalone AP verdict:** the post-compression bare centered AP cell of `Lambda*H^3` is covered whenever the `Lambda` slot satisfies (T), in particular by `M<x^{1/8}/log^{C'}x` in the polylog-balanced root box.

### 4.4 Important scope correction: this is not by itself a Route006 deletion

The actual Route006 discrepancy contains

\[
\mu(N-n)\log\frac{k}{N-n}\,1_{n<Y_k}
\]

multiplying the `Lambda(n)` progression sum.  The endpoint and smooth logarithm are total-product weights and do not damage the algebraic collapse.  But the arithmetic factor `mu(N-n)` is a **coupled reflected coefficient depending on the entire product** `n=mn_1n_2n_3`.  It is neither the residual coefficient `alpha_m` nor one of Maynard's three smooth displayed weights.

Therefore `prpstn:Triple` does not directly estimate the Route006 weighted stable-tail discrepancy.  A prior exact transformation is needed to remove/replace the reflected coefficient.  Route045's theorem-interface statement for the bare AP cell is correct; interpreting it as a complete deletion of the stable-tail contribution to Route006 is too strong.

The mandatory Route044 file has since withdrawn its own low-divisor obstruction and points to Route047, which complements the stable tail differently: its low-`d` term is proposed to be handled by Motohashi BV, leaving a fixed-reflection prime--`Lambda*H^3` correlation.  That remaining shifted-prime object is not a `Triple` AP problem either.  I record this only as current project scope; G63 did not re-audit Motohashi.

## 5. Long-Lambda four-factor survivor

For the bare post-compression AP model write the exponent cell

\[
(a,b_1,b_2,b_3),\qquad a+b_1+b_2+b_3=1,
\]

where `a` belongs to `Lambda`.

Use the relative-open simplex box

\[
\boxed{
0.175<a,b_1<0.185,\qquad
0.315<b_2,b_3<0.325,
\qquad a+b_1+b_2+b_3=1.
}
\tag{U_L}
\]

It contains `(0.18,0.18,0.32,0.32)`.

At the center, all oriented nontrivial subproduct exponents are exactly

\[
0.18,\ 0.32,\ 0.36,\ 0.50.
\]

The task-local script `long_lambda_survivor_audit.py` enumerates these and the modulus assignments below.

### 5.1 Triple

The best balanced-semiprime assignment is separated `Q=R=x^{1/4}`, giving arbitrary residual power `<1/8` before the mandatory logarithmic shrink.  Here `a>0.175>1/8`.  Grouping the Lambda slot with another factor only increases the arbitrary residual.  Putting `Lambda` in one of the three displayed slots is not a use of `Triple`, whose displayed slots are smooth unit-weight variables.

### 5.2 Maynard individual DoubleDivisor / Lichtman DoubleDivisor

Even if one **over-generously** permits any two of the four factors to be the two displayed unit variables, the smallest possible residual is obtained by displaying the two large `H` factors and has exponent

\[
1-(0.32+0.32)=0.36.
\]

At a root modulus, Maynard's individual binary-divisor condition translates to residual exponent `<1/4` (with strict theorem margin); Lichtman's averaged DoubleDivisor gives the same zero-slack residual ceiling from

\[
Q\le(x/M)^{2/3-3\epsilon}.
\]

Thus the box fails by a fixed margin even before respecting the fact that a `Lambda` coefficient cannot simply be relabelled as one of Lichtman's unit rough displayed divisor variables.

### 5.3 Lichtman MainProp

G58 source-audited all six balanced-semiprime modulus assignments.  The only zero-slack useful `N` windows are

\[
(0,1/32)\cup(1/4,9/32),
\]

with source epsilon shrinkage.  In `(U_L)`, even if **every** original-factor subproduct is generously granted as an analytically legal `N`, the oriented subproducts lie in neighborhoods of

\[
0.18,\ 0.32,\ 0.36,\ 0.50,
\]

all a fixed distance from those windows.  Hence no coefficient/SW reinterpretation can rescue the geometry.

### 5.4 Fundamental / direct Type I

Lichtman's `lemma:Fundamental` needs a single unweighted rough variable of length at least `q x^epsilon`.  Every individual factor in `(U_L)` is `<x^{0.325}` while `q=x^{1/2+o(1)}`.  Products are not the single unweighted variable of that lemma.  Direct integer progression counting has the same length failure.

### 5.5 Maynard `ExtendedTypeII`

The literal lemma requires

\[
Q_2<x^{1/16-10\delta-10\epsilon}
\]

and

\[
\max(x^{1/10+11\delta+10\epsilon}/Q_2,\ Q_2x^{14\delta+10\epsilon})
<Q_3< x^{1/10-3\delta-5\epsilon}/Q_2^{3/5}.
\]

Assign the two indivisible balanced modulus primes (each exponent `1/4`) in every way among `Q1,Q2,Q3`, allowing bundling.  At the zero-slack closure:

- if `Q2` receives a prime, `u_2>=1/4>1/16` and fails;
- if `Q2=1`, then the displayed strict condition becomes `x^{1/10}<Q3<x^{1/10}` and is empty.

The script enumerates all nine assignments and finds none.  Positive source epsilon/delta only worsens this.  Also, unlike `Triple`, the lemma itself literally assumes `delta>0`; exact delta zero cannot be silently substituted.

### 5.6 Maynard MainProp / SecondProp / Zhang

The earlier G58/G61 primary-source audit remains decisive on the balanced semiprime modulus anatomy:

- `prpstn:MainProp` requires the small modulus role `R<=x^{1/10-o(1)}`; two `x^{1/4}` primes cannot provide it, and `R=1` misses the lower polylog scale at delta zero;
- `SecondProp` needs a genuine small third modulus slot; a balanced prime in that role is much too large and the `1`-slot alternatives fail the lower relation;
- `Zhang` has `Q1^7 Q2^12<x^{4-o(1)}`; separated balance gives exponent `19/4>4`, while bundling in `Q1` makes its `N` interval empty at root scale.

### 5.7 Route033 / all-gap

Medium-prime extraction can delete the part of an `H` factor carrying a prime in the active medium range, and G55/G56 verify the arbitrary long coefficient treatment in that sector.  It does not delete the simultaneous all-gap remainder.  G58's four-factor independent gap-sieve estimate is only `x/log^{8/5}x` after the two explicit logarithms, missing the local `o(x/log^2x)` target.  Therefore `(U_L)` has a genuine all-gap theorem-interface survivor.

**Verdict:** a relative-open long-Lambda survivor remains for the presently sourced separate-cell toolkit.

## 6. Iwaniec 2022 endpoint: crop no-go survives a Lambda weight

Iwaniec Theorem 2 works below endpoint with

\[
N\le Q^2(\log Q)^{-8},\qquad D=Q/\sqrt N,
\]

and a true-order factor schematically `Q^2/log D` under its coefficient support condition.  This degenerates as `N` approaches `Q^2`.

At the exact endpoint, Theorem 4 sets `N=Q^2` and proves the `Q^2/log Q` family constant only for

\[
a_n\left(1-\frac{\log n}{\log N}\right).
\tag{crop}
\]

### 6.1 Fixed multiplicative distance below endpoint

On `n` in a fixed multiplicative interval immediately below `N=Q^2`,

\[
1-\frac{\log n}{\log N}=\Theta(1/\log Q).
\]

To estimate an uncropped coefficient `c_n`, one must take `a_n=c_n/(crop)`.  The theorem's right side contains `sum |a_n|^2`, hence pays `Theta(log^2 Q)`.  The nominal `Q^2/log Q` becomes an effective `Q^2 log Q`, worse than the classical endpoint constant.

A natural `Lambda` factor does **not** cancel this.  If `c_n` already has size `~log x`, that same factor is present in both the desired norm and `sum|c_n/crop|^2`; the estimate is homogeneous.  Partial summation can move a slowly varying `log m`, but it cannot manufacture the total-product vanishing factor `(crop)`, which goes to zero at `n=N`.

### 6.2 Power-unbalanced 2+2 split

There is one refinement to Route043 worth recording.  If one pair has length `U=P^{2-eta}` with fixed `eta>0`, using Theorem 4 with the *actual* prime parameter `P` gives a crop bounded away from zero and hence a genuine `P^2/log P` constant on that short pair.  However the complementary pair has length `V=P^{2+eta}`.  Matching Theorem 4 to that length requires theorem parameter `P_L=sqrt V`; the actual primes `p~P` are only a subset of the theorem's larger family, but the long sequence is now at `P_L^2` and again sits at the cropped endpoint.  Removing its crop costs a logarithm, giving an effective constant `V log P_L`.

Under the direct two-side Cauchy/tensor use, the logarithms cancel:

\[
\sqrt{(P^2/\log P)(V\log P_L)}
\asymp \sqrt{P^2V}
\]

up to constants because `log P_L` and `log P` are comparable.  Thus moving a fixed power off the 2+2 endpoint does not create a net logarithmic gain for the direct tensor route.  Enlarging the long-side parameter by another fixed power to make its crop bounded away from zero incurs a fixed power loss instead.

This argument is deliberately generous: it grants Iwaniec's coefficient condition (1.8) to the localized `Lambda*H` pair.  Failure therefore does not depend on proving that support condition for the actual pair coefficient.

**Verdict:** Route043's direct black-box Iwaniec no-go is verified, and a Lambda logarithm/partial summation does not repair the crop.  This does not rule out a new bilinear theorem inspired by Iwaniec's method.

## 7. Pointwise negativity does not transport through centering / Route010--014

Let

\[
Q=\Lambda*H^3\ge0,\qquad G=-Q\le0.
\]

For a reduced residue `a mod q`, the centered discrepancy is

\[
\Delta_Q(a;q)=\sum_{n\equiv a(q)}Q(n)-\frac1{\phi(q)}\sum_{(n,q)=1}Q(n).
\]

There is no sign constraint on this difference.  The small-n probe explicitly finds, for the same `q=3` and `n<=250`, one residue with positive `Delta_Q` and one with negative `Delta_Q`.  Therefore `Delta_G=-Delta_Q` also has both signs.  The outer Route006 factor `mu(k)` adds another sign.

Routes010/014 say that a Goldbach counterexample forces the **full** dyadic Route006 discrepancy to be sufficiently negative.  They do not assign a separate signed budget to the stable pure tail.  Hence the pointwise inequality `G<=0` cannot be compared directly with their negative block constants after AP centering.

Before centering, the finite Bonferroni identities do give genuine pointwise majorants/minorants of `Lambda` (odd `K` upper, even `K` lower).  That fact is real but is a different one-sided architecture; it does not turn the centered stable-tail error into a favorable sign.

Route047's complement identity (not independently audited here) makes one part of the actual stable-tail `S2` contribution the shifted-prime term

\[
-\sum_{p<N}(\log p)Q(N-p)\le0.
\]

Even that sign is not a free Route010/014 improvement: it is generally large, it is not the centered block by itself, and the counterexample witness already requires negative mass.  The low-divisor/cross-layer pieces still have to be combined exactly.

## 8. Reproducibility files created

- `stable_tail_probe.py`
- `stable_tail_probe.txt`
- `long_lambda_survivor_audit.py`
- `long_lambda_survivor_audit.txt`

No file outside `outputs/G63` was created or edited by this child.

## 9. Bottom-line hostile classification

- Stable-tail identity `sum_{s>=4}(-1)^{s-1}F_s=-Lambda*H^3`: **VERIFIED EXACT**.
- Finite Bonferroni identity: **VERIFIED EXACT**.
- Prime-power and small-Omega behavior: **VERIFIED; no hidden annihilation for `p^e`, `e>=4`**.
- Identity under Route006 external total-product weights: **VERIFIED if cross-s recombination happens before factorwise localization**.
- Existing independent `s`-layer dyadic cells inherit the identity cellwise: **REFUTED**.
- Pre-localized HB logarithmic slot becomes a localized Lambda slot: **REFUTED**; it becomes `L_I*mu`.
- Maynard Triple permits `delta=0`: **VERIFIED from primary source**.
- Bare AP short-Lambda range `M<x^(1/8)/log^C` at exact balanced root: **VERIFIED**, with the exact delta/polylog formula above.
- Triple by itself deletes the actual Route006 weighted stable tail: **REFUTED AS A DIRECT TRANSFER** because of the coupled reflected `mu(N-n)` coefficient.
- Maynard ExtendedTypeII rescues the balanced semiprime long-Lambda box: **REFUTED by all modulus-slot assignments**.
- Iwaniec endpoint crop is neutralized by the Lambda logarithm/partial summation: **REFUTED**.
- Direct Iwaniec prime-large-sieve tensor supplies the missing log: **REFUTED**.
- Relative-open long-Lambda survivor near `(0.18,0.18,0.32,0.32)`: **VERIFIED as a theorem-interface survivor for the bare post-compression AP model**.
- Pointwise `-Lambda*H^3<=0` yields a signed centered-AP or Route010/014 improvement: **REFUTED**.
- Goldbach conjecture: **OPEN**.
