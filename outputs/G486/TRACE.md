# G486 TRACE — small-residual prime-specific attack on the Route213 complement

Date: 2026-08-30
Durable child: `goldbach-g486-260830`
Logical session: `s_d25d82a9b5b265e273e36433`

## 0. Scope and status discipline

Task: attack the small-residual end of the Route213 giant-prime/tiny-residual complement
\[
q=pr\asymp N^{1/2},\qquad p\text{ prime},\qquad r\asymp R=N^\rho,
\]
with
\[
9/16<\beta<7/12,\qquad \lambda=2\beta-1,
\qquad 0\le \rho\le\lambda,
\qquad p\asymp x=N^{1/2-\rho}.
\]
The target is fixed adversarial even `N`; no target average is introduced.

The Route213 local deficit is
\[
E_2-1=\frac{\lambda-\rho}{4},
\qquad
E_2=\frac\beta2+\frac34-\frac\rho4.
\tag{486.1}
\]
Thus an additional prime-specific gain `p^{-sigma}` is sufficient exactly when
\[
\boxed{\sigma>\frac{\lambda-\rho}{4(1/2-\rho)}.}
\tag{486.2}
\]

This child audits whether published prime/Kloosterman technology gives such a gain. The positive result below is a **component theorem candidate**, proved from Irving's published Lemmas 3.2 and 3.4 by a proof-level fixed-cofactor adaptation. It is not a whole U1 deletion and not a Goldbach proof.

## 1. Sources read independently

Project sources:
- `00_RESEARCH_PROTOCOL.md`.
- `synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`.
- `synthesis/PARENT_ROUTE_209_post916_structural_nogo_bundle.md`.
- `synthesis/PARENT_ROUTE_210_wave17_live_map.md`.
- `synthesis/PARENT_ROUTE_213_main_giant_prime_tiny_residual_deficit_map.md`.
- `outputs/G471/RESULT.md` for the exact reciprocity/family normalization and complement anatomy.
- `outputs/G473/RESULT.md` for the certified one-factor complete-Kloosterman normalization obstruction.
- Routes181/185/196 for already certified fixed/subpower-cofactor Irving transfers.

Primary sources inspected:

1. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 (2013), local PDF SHA-256
   `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`, and extracted text SHA-256
   `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.
   Theorems 1.1/1.3 and Lemmas 3.2/3.4 plus the proof of Theorem 1.3 were read directly.
2. R. C. Baker, *Kloosterman sums with prime variable* (2012), local PDF SHA-256
   `2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`.
3. E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes* (2011), local PDF SHA-256
   `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.
4. Fouvry–Kowalski–Michel trace-functions-over-primes source, local TeX SHA-256
   `71a2fe608e44a5313d07d4b3b7066a82b68cc237913df74af7caad9b7ea6ab1e`; theorem `primesumthm` was read directly.
5. Korolev arXiv:1610.09171 source, local TeX SHA-256
   `7fec569881822e0efc731e2875301e2553e3bf1d7e426c04beb841d78f17a9e5`; Lemmas 5–6 and the theorem deductions were inspected.

## 2. Exact reciprocity orientation and theorem-facing packet

Route205/G471 uses additive reciprocity
\[
e_{pr}(K\bar n)
=e_n(-K\overline{pr})\,e\!\left(\frac{K}{prn}\right).
\tag{486.3}
\]
Here the grouped balanced Type-III variable is
\[
n=d\ell k\asymp Q:=N^\beta,
\]
with divisor/log-bounded grouped coefficient `eta_n=N^{o(1)}`. The physical modulus complement is uniquely `q=pr`, because the giant prime `p` is unique.

Fix one residual `r` and one material frequency `h`, and put `A=-Nh`. The main reciprocal prime sum for a theorem modulus `n` is then
\[
S_n^{(r)}(A;x)
=\sum_{p\sim x\atop p\ {m prime},\ (rp,n)=1}
W_{r,n,h}(p/x)
 e_n(A\overline{rp}),
\qquad x=N^{1/2-\rho}.
\tag{486.4}
\]
The smooth reciprocity factor in (486.3) has bounded variation: the Route125/205 material range has
\[
|A|=|Nh|\ll N^{\beta+1/2},
\]
whereas
\[
r x Q\asymp N^{\rho}N^{1/2-\rho}N^\beta=N^{\beta+1/2}.
\tag{486.5}
\]
Thus Irving's conductor factor after the cofactor insertion is uniformly `O(1)` up to subpower losses.

The original material-frequency count cancels the inherited Poisson prefactor exactly at power scale, as in G471/Route205. The exponents below are therefore fully frequency-restored packet exponents.

## 3. Direct headline prime theorems do not delete any Route213 cell

If one simply treats (486.4) by a max-over-n theorem and then restores the residual family `r~R`, the exact exponents are as follows.

### 3.1 Baker Theorem 2

Baker gives
\[
Q^{11/10}x^{4/5}+Qx^{11/12}.
\]
After the `R=N^rho` family is restored:
\[
B_1=\frac25+\frac{11}{10}\beta+\frac15\rho,
\qquad
B_2=\beta+\frac{11}{24}+\frac1{12}\rho.
\tag{486.6}
\]
At the easiest corner `(beta,rho)=(9/16,0)` these are
\[
\frac{163}{160},\qquad \frac{49}{48},
\]
so both are already supercritical and worsen with `rho`.

### 3.2 Fouvry–Shparlinski Theorem 3.3

The two restored exponents are
\[
F_1=\frac3{10}+\frac{13}{10}\beta+\frac25\rho,
\qquad
F_2=\frac5{12}+\frac{13}{12}\beta+\frac16\rho.
\tag{486.7}
\]
At `(9/16,0)` they equal
\[
\frac{33}{32},\qquad \frac{197}{192}.
\]
Again no Route213 cell is deleted.

### 3.3 Irving Theorem 1.1

Theorem 1.1 states
\[
\sum_{n\sim Q}\max_{(a,n)=1}|S_n(a;x)|
\ll
Q^{5/4}x^{5/8}+Qx^{9/10}+Q^{7/6}x^{13/18}.
\]
After restoring `r`:
\[
I_1=\frac54\beta+\frac5{16}+\frac38\rho,
\quad
I_2=\beta+\frac9{20}+\frac1{10}\rho,
\quad
I_3=\frac76\beta+\frac{13}{36}+\frac5{18}\rho.
\tag{486.8}
\]
At `(9/16,0)` these are
\[
\frac{65}{64},\qquad\frac{81}{80},\qquad\frac{293}{288}.
\]
Thus even Irving's stronger max-over-residue prime theorem misses the small-residual endpoint.

The exact rational endpoint calculations are preserved in `prime_specific_check.py` / `.txt`.

## 4. Positive mechanism: rerun Irving Theorem 1.3 with the fixed residual inserted before Lemmas 3.2/3.4

The key difference is that on each fixed `(r,h)` packet, the integer numerator `A=-Nh` is fixed. Irving Theorem 1.3 is proved precisely by Vaughan plus the fixed-numerator Lemmas 3.2 and 3.4. Instead of first converting `A\bar r` into a modulus-dependent numerator, retain
\[
e_n(A\overline{r p})
\]
and insert the fixed factor `r` into the Vaughan variables.

This is a proof-level extension, not a black-box invocation of the printed Theorem 1.3 statement.

### 4.1 Vaughan decomposition

Replace the prime indicator by `Lambda`; prime powers are handled separately below. For Type II write
\[
p=lm,\qquad LM\asymp x.
\]
As in Irving's proof, interchange the two Type-II variables so that
\[
L\ge \sqrt x,
\qquad M\asymp x/L.
\tag{486.9}
\]
The two coefficient sequences are divisor-bounded, so this relabeling is harmless.

### 4.2 Type II: absorb `r` into the smaller variable

Set `m'=rm`. The new coefficient on `m'` is the original divisor-bounded coefficient supported on multiples of `r`; hence it remains `N^{o(1)}` in sup/divisor norm. The phase is literally
\[
e_n(A\overline{l m'}),
\]
so Irving Lemma 3.2 applies with lengths `L` and `rM`.

Its two terms give
\[
T_{II}(L)
\ll N^{o(1)}
\left(
 r^{1/2}Qx^{1/2}L^{1/2}
 +r^{3/2}Q^{1/2}x^{3/2}L^{-1/4}
\right).
\tag{486.10}
\]
The literal conductor is
\[
\left(1+\frac{|A|}{r xQ}\right)^{1/2}=O(1)
\tag{486.11}
\]
by (486.5).

For Type-II blocks `sqrt(x)<=L<=x/U`, (486.10) is uniformly
\[
\ll N^{o(1)}
\left(
 r^{1/2}QxU^{-1/2}
 +r^{3/2}Q^{1/2}x^{11/8}
\right).
\tag{486.12}
\]

### 4.3 Type I: absorb `r` into the coefficient-bearing variable

In Irving's Type I pieces the second coefficient is exactly `1`, which is required by Lemma 3.4. Therefore put `l'=rl`, leaving the long `m`-coefficient equal to `1`. Lemma 3.4 gives for `L<=U`
\[
T_I\ll N^{o(1)}\left(r x+rQ^{3/2}U\right).
\tag{486.13}
\]

This asymmetric use is legal: Type I and Type II are separate Vaughan components, so `r` need not be assigned to the same variable in both classes.

### 4.4 Optimize the Vaughan cutoff

Balance the first term of (486.12) with the second term of (486.13):
\[
r^{1/2}QxU^{-1/2}=rQ^{3/2}U.
\]
This gives
\[
\boxed{U=r^{-1/3}Q^{-1/3}x^{2/3}.}
\tag{486.14}
\]
In the eventual G486 positive region, `U>=1` follows from
\[
\rho<(1-\beta)/3,
\]
and `U<=x^{1/3}` follows from `x<=rQ`, automatic for `beta>1/2`. Hence the cutoff is source-admissible with fixed margins.

For one fixed residual `r`, the entire nonzero prime packet is therefore
\[
\boxed{
\sum_{n\sim Q}|S_n^{(r)}(A;x)|
\ll N^{o(1)}
\left(
 r^{2/3}Q^{7/6}x^{2/3}
 +r^{3/2}Q^{1/2}x^{11/8}
 +r x
\right).
}
\tag{486.15}
\]
The grouped Type-III coefficient `eta_n` costs only `N^{o(1)}` because it is divisor/log bounded.

## 5. Restore the complete residual family

Now sum (486.15) absolutely over the unique residual family `r~R=N^rho`. No Mobius cancellation in `r` is claimed or needed. With
\[
Q=N^\beta,\qquad x=N^{1/2-\rho},
\]
the three fully restored exponents are
\[
\boxed{
J_1=\frac76\beta+\frac13+\rho,
}
\tag{486.16}
\]
\[
\boxed{
J_2=\frac12\beta+\frac{11}{16}+\frac98\rho,
}
\tag{486.17}
\]
\[
\boxed{J_3=\frac12+\rho.}
\tag{486.18}
\]
The first two are `<1` exactly when
\[
\rho<\frac{4-7\beta}{6},
\qquad
\rho<\frac{5-8\beta}{18},
\tag{486.19}
\]
respectively. The two ceilings cross at `beta=7/13`, below the Route213 strip. Hence throughout `beta>9/16` the first inequality is binding.

Therefore G486 obtains the explicit open component deletion
\[
\boxed{
\frac9{16}<\beta<\frac47,
\qquad
0\le\rho<\frac{4-7\beta}{6},
}
\tag{486.20}
\]
with fixed positive margins from every displayed boundary.

Consequences:
- bounded/polylog residuals (`rho=0` at power scale) are deleted for every compact substrip
  \[
  9/16<\beta<4/7;
  \]
- a fixed positive residual power `rho_0` is deleted on
  \[
  \boxed{
  0<\rho_0<1/96,
  \qquad
  9/16<\beta<\frac{4-6\rho_0}{7}.
  }
  \tag{486.21}
  \]
At the lower Route213 wall,
\[
\rho_{\max}\to\frac1{96}.
\]

At `(beta,rho)=(9/16,0)`, the new exponents are
\[
J_1=\frac{95}{96},
\qquad
J_2=\frac{31}{32}.
\tag{486.22}
\]
At `beta=4/7,rho=0`, `J_1=1`, so no endpoint saving is claimed.

## 6. Exact comparison with the Route213 prime-specific threshold

Since `J_1` is the binding new exponent, its extra saving over the Route213 hard branch is
\[
\Delta_1=E_2-J_1
=\frac5{12}-\frac23\beta-\frac54\rho.
\tag{486.23}
\]
Measured in units of the giant prime `p=N^{1/2-rho}`, this is the effective prime-specific exponent
\[
\sigma_{486}
=\frac{\Delta_1}{1/2-\rho}.
\tag{486.24}
\]
Comparing with the required threshold (486.2),
\[
\sigma_{486}>rac{\lambda-\rho}{4(1/2-\rho)}
\]
is equivalent exactly to
\[
\boxed{\rho<\frac{4-7\beta}{6}.}
\tag{486.25}
\]
Thus the positive triangle is not merely subcritical against `N`: it beats the precise Route213 local deficit.

At the limiting lower corner,
\[
\sigma_{486}=\frac1{12},
\qquad
\sigma_{\rm required}=\frac1{16}.
\tag{486.26}
\]
At `(4/7,0)` both meet at `1/14`, explaining the right boundary.

The secondary new term has
\[
\Delta_2=E_2-J_2=\frac1{16}-\frac{11}{8}\rho,
\]
and beats the deficit when
\[
\rho<(5-8\beta)/18,
\]
which is strictly weaker than (486.25) in the entire target strip.

## 7. Remaining source and error audits

### 7.1 Prime powers

The Vaughan replacement introduces prime powers. Their absolute restored size is at most
\[
R\,Q\,x^{1/2}N^{o(1)},
\]
with exponent
\[
\beta+\frac14+\frac\rho2<1
\]
throughout (486.20). Hence they are power-small.

### 7.2 Coprimality and nonprimitive numerator

The original inverse condition supplies `(rp,n)=1`. For fixed `r`, restrict the Irving modulus family to `(r,n)=1`; enlarging to all admissible moduli only increases the nonnegative theorem left side.

Irving Theorem 1.3 / Lemma 3.2 is stated for **any fixed integer `a>0`**, not only `(a,n)=1`. Thus `A=Nh` needs no separate primitive-numerator descent. This is an important advantage over max-over-primitive-residue interfaces.

### 7.3 Smooth weights and variable prime endpoints

The physical product localization `pr~N^{1/2}` makes the prime interval depend on fixed `r`. For each fixed `r`, it is still a dyadic interval of length `x~N^{1/2}/r`. Irving's proof works after ordinary dyadic subdivision/partial summation; the inherited smooth reciprocity factor has bounded variation by (486.5). These operations cost only `N^{o(1)}`.

### 7.4 Sign and family count

For squarefree complement moduli, `mu(pr)=-mu(r)` because the giant prime is unique and does not divide `r`. The sign is retained algebraically up to the final absolute sum over `r`; G486 does **not** use residual-Mobius cancellation. Each physical modulus has one giant-prime/residual representation, so there is no factor-selection multiplicity.

### 7.5 Zero/principal term

G486 attaches only to the Route205/213 nonzero off-zero packet. It does not discard or recompute a local `h=0` term. The Route125/135 global zero/principal bookkeeping remains inherited and separate.

## 8. Other requested technologies

### FKM trace functions over primes

The generic trace-weight prime theorem is nontrivial only for prime-sum length
\[
X>p_{mod}^{3/4+\varepsilon}.
\]
The giant-prime variable cannot use this directly because the theorem modulus after (486.3) is the generally composite Type-III product `n`. Alternatively, keeping the giant prime `p` as the prime modulus and applying FKM to the actual Type-III prime factor `ell~N^{beta/3}` would require
\[
\frac\beta3>\frac34(1/2-\rho).
\]
This is impossible throughout `rho<=2beta-1`, `beta<7/12`; even the necessary comparison would force `beta>27/44`, outside the parent strip. So no G486 deletion comes from the generic FKM prime-trace theorem.

### Korolev

Korolev's power-saving Theorem 5/Lemma 6 concerns multiplicative coefficients or bilinear divisor-bounded sums for **prime modulus** and gives a gain `p^{-c epsilon^4}` with an unspecified absolute `c>0`. It is structurally relevant after reversing to the giant prime modulus, but it does not provide an explicit numerical exponent that can be certified against (486.2), and the third Type-III factor plus complete prime-modulus family must still be restored. Therefore no explicit G486 cell is promoted from this source.

### Complete Kloosterman / FKM-style completion

A one-factor completion modulo the giant prime is already unattractive at the small-residual endpoint because each balanced Type-III factor has length `N^{beta/3}<p^{1/2}`; the elementary complete/Weil bound is then no better than the trivial incomplete sum. More sophisticated one-factor complete-Kloosterman architectures were audited in G473: after exact completion/family normalization, current MQW/Pascadi/Blomer–Pascadi interfaces do not recover the needed gain. In particular, a generic `p^{-1/32}` headline is already smaller than the Route213 requirement `p^{-1/16}` at `(9/16,0)`, before restoration losses.

### Vaughan orientation

The positive G486 argument **does** use Vaughan, but it is not the Route202 no-free-lunch recombination. It stops before recombination and attaches genuine analytic estimates: Lemma 3.2 to Type II and Lemma 3.4 to Type I, with the residual cofactor assigned differently in the two component classes. Hence it earns the powers in (486.15) rather than reconstructing the original von Mangoldt projector tautologically.

## 9. Exact checker

`outputs/G486/prime_specific_check.py` uses Python `fractions.Fraction` and verifies:
- all direct Baker/FS/Irving-1.1 endpoint exponents;
- `J_1=95/96`, `J_2=31/32` at `(9/16,0)`;
- the exact ceilings `rho_1=1/96`, `rho_2=1/36` at the lower wall;
- the crossover `beta=7/13` below the target strip;
- exact equivalence of the new saving with the Route213 threshold;
- effective lower-corner `p^{-1/12}` versus required `p^{-1/16}`.

The preserved run ends with `ALL EXACT G486 ASSERTIONS PASS`.

## 10. Classification

- Direct Baker / Fouvry–Shparlinski / Irving Theorem 1.1 on the complete small-residual family: **refuted as a post-9/16 deletion mechanism by exact exponents**.
- FKM generic trace-prime attachment on a physical Type-III prime factor: **source-range mismatch**.
- Korolev: **potentially relevant but quantitatively uncertified** because the power exponent is not explicit enough for (486.2) and family restoration remains.
- Current tested complete-Kloosterman black boxes: **no certified G486 cell**.
- Irving Theorem-1.3 proof with positive-power fixed residual inserted into Lemmas 3.2/3.4: **positive literature-dependent component candidate**, yielding (486.20).
- Bounded/polylog residual case: contained in the candidate and consistent with the already hostile-certified subpower fixed-cofactor Irving architecture of Route185.
- Whole Route213 complement / U1 / Goldbach: **OPEN**.
