# G486 RESULT — prime-specific Irving deletion at the tiny-residual end of Route213

Date: 2026-08-30
Durable child: `goldbach-g486-260830`

## Verdict

**Positive literature-dependent component candidate.** At the Route213 giant-prime/tiny-residual complement
\[
q=pr\asymp N^{1/2},\qquad p\text{ prime},\qquad r\asymp N^\rho,
\]
with
\[
9/16<\beta<7/12,\qquad \lambda=2\beta-1,\qquad 0\le\rho\le\lambda,
\]
there is an explicit nonempty small-residual deletion obtained by rerunning the **fixed-numerator proof of Irving Theorem 1.3** with the physical residual `r` inserted before Lemmas 3.2/3.4:
\[
\boxed{
\frac9{16}<\beta<\frac47,
\qquad
0\le\rho<\frac{4-7\beta}{6},
}
\tag{1}
\]
with fixed positive margin from every boundary.

This is a tagged Route205/213 off-zero component result, not a whole-anatomy theorem. **Goldbach remains OPEN.**

## 1. Exact theorem-facing geometry

Route205 additive reciprocity gives
\[
e_{pr}(K\bar n)
=e_n(-K\overline{pr})e\!\left(\frac{K}{prn}\right),
\]
where the balanced Type-III product
\[
n=d\ell k\asymp Q=N^\beta
\]
becomes the averaged theorem modulus. The complement has
\[
r=N^\rho,\qquad p\asymp x=N^{1/2-\rho}.
\]
Fix `r` and one nonzero material frequency `h`, and set `A=-Nh`. The reciprocal prime packet is
\[
S_n^{(r)}(A;x)
=
\sum_{p\sim x\atop p\ {m prime},\,(rp,n)=1}
W(p/x)e_n(A\overline{rp}).
\tag{2}
\]
The grouped `n`-coefficient is divisor/log bounded and therefore `N^{o(1)}` pointwise.

The material-frequency range satisfies
\[
|A|\ll N^{\beta+1/2}
\asymp r x Q,
\]
so Irving's conductor factor remains `O(1)` up to subpower loss. The original Route125/205 material-frequency count cancels the inherited Poisson prefactor, exactly as in Route205/G471.

## 2. Why the obvious prime theorems fail

After restoring all `r~N^rho`, the direct Baker exponents are
\[
\frac25+\frac{11}{10}\beta+\frac15\rho,
\qquad
\beta+\frac{11}{24}+\frac1{12}\rho.
\]
At the easiest corner `(beta,rho)=(9/16,0)` they are
\[
163/160,\qquad49/48.
\]

Fouvry--Shparlinski gives
\[
\frac3{10}+\frac{13}{10}\beta+\frac25\rho,
\qquad
\frac5{12}+\frac{13}{12}\beta+\frac16\rho,
\]
which become
\[
33/32,\qquad197/192
\]
at the same corner.

Irving Theorem 1.1 gives
\[
\frac54\beta+\frac5{16}+\frac38\rho,
\quad
\beta+\frac9{20}+\frac1{10}\rho,
\quad
\frac76\beta+\frac{13}{36}+\frac5{18}\rho,
\]
whose lower-corner values are
\[
65/64,\qquad81/80,\qquad293/288.
\]

All are already supercritical at `rho=0` and worsen as `rho` grows. The positive result therefore does **not** come from a black-box max-over-residue prime theorem.

## 3. Fixed-numerator Vaughan/Irving proof extension

Irving Theorem 1.3 is proved from Vaughan's identity using the fixed-integer-numerator Lemmas 3.2 and 3.4. Keep the factor `r` inside the inverse instead of converting it into a modulus-dependent numerator.

For a Type-II block
\[
p=lm,\qquad LM\asymp x,
\]
interchange the two divisor-bounded variables so that `L>=sqrt(x)` and put the fixed cofactor into the smaller factor:
\[
m'=rm.
\]
Irving Lemma 3.2 then gives
\[
T_{II}(L)
\ll N^{o(1)}
\left(
 r^{1/2}Qx^{1/2}L^{1/2}
 +r^{3/2}Q^{1/2}x^{3/2}L^{-1/4}
\right).
\tag{3}
\]

For Type I, preserve the required coefficient `beta_m=1` by putting `r` into the coefficient-bearing short variable `l`. Irving Lemma 3.4 gives
\[
T_I\ll N^{o(1)}(rx+rQ^{3/2}U).
\tag{4}
\]

Choose
\[
U=r^{-1/3}Q^{-1/3}x^{2/3}.
\tag{5}
\]
It is admissible throughout the final strict region. Combining (3)--(5) yields, for one fixed residual,
\[
\boxed{
\sum_{n\sim Q}|S_n^{(r)}(A;x)|
\ll N^{o(1)}\left(
 r^{2/3}Q^{7/6}x^{2/3}
 +r^{3/2}Q^{1/2}x^{11/8}
 +rx
\right).
}
\tag{6}
\]

This is a proof-level extension of Irving's published argument, not a claim that the printed Theorem 1.3 literally contains a positive-power cofactor.

## 4. Full residual-family restoration

Sum (6) absolutely over the unique residuals `r~R=N^rho`. With
\[
Q=N^\beta,\qquad x=N^{1/2-\rho},
\]
the three restored powers are
\[
\boxed{J_1=\frac76\beta+\frac13+\rho,}
\tag{7}
\]
\[
\boxed{J_2=\frac12\beta+\frac{11}{16}+\frac98\rho,}
\tag{8}
\]
\[
\boxed{J_3=\frac12+\rho.}
\tag{9}
\]
The first two save when
\[
\rho<\frac{4-7\beta}{6},
\qquad
\rho<\frac{5-8\beta}{18}.
\]
Their ceilings cross at `beta=7/13`, below the Route213 strip, so the first condition binds throughout. This proves the candidate region (1).

At the lower wall,
\[
J_1(9/16,0)=95/96,
\qquad
J_2(9/16,0)=31/32,
\]
and the limiting positive residual ceiling is
\[
\boxed{\rho<1/96.}
\]
Thus for every fixed
\[
0<\rho_0<1/96
\]
there is an explicit positive-power deletion
\[
\boxed{
9/16<\beta<\frac{4-6\rho_0}{7}.
}
\tag{10}
\]
Bounded or polylogarithmic residuals correspond to `rho=0` at power scale and are covered throughout
\[
\boxed{9/16<\beta<4/7.}
\tag{11}
\]

## 5. Exact Route213 threshold comparison

Route213's only hard Irving branch is
\[
E_2=\frac\beta2+\frac34-\frac\rho4,
\qquad
E_2-1=\frac{\lambda-\rho}{4}.
\]
The binding G486 gain relative to it is
\[
\Delta_1=E_2-J_1
=\frac5{12}-\frac23\beta-\frac54\rho.
\]
In giant-prime units, the effective prime-specific saving is
\[
\sigma_{486}=\frac{\Delta_1}{1/2-\rho}.
\]
The task's exact requirement is
\[
\sigma>\frac{\lambda-\rho}{4(1/2-\rho)}.
\]
These compare as
\[
\boxed{
\sigma_{486}>\frac{\lambda-\rho}{4(1/2-\rho)}
\iff
\rho<\frac{4-7\beta}{6}.
}
\tag{12}
\]
So (1) is exactly a deletion of the Route213 deficit, not merely an unrelated subcritical estimate.

At the limiting lower corner,
\[
\sigma_{486}=1/12,
\qquad
\sigma_{required}=1/16.
\]
At `(beta,rho)=(4/7,0)` both meet at `1/14`, and the theorem margin disappears.

## 6. Error, sign, and quantifier audit

- **Prime powers:** after Vaughan, their complete restored size has exponent
  \[
  \beta+1/4+\rho/2<1
  \]
  in (1), hence power-small.
- **Numerator:** Irving Theorem 1.3 / Lemma 3.2 permits any fixed integer numerator `a>0`; no primitive `(A,n)=1` hypothesis is needed. Thus fixed adversarial `N` and each fixed `h` are legal.
- **Coprimality:** restrict the theorem modulus family to `(r,n)=1`; the theorem's nonnegative modulus average can then be enlarged harmlessly.
- **Weights:** the `pr~N^{1/2}` cutoff gives an `r`-dependent dyadic prime interval, handled for each fixed `r` by ordinary partial summation/dyadic localization. The reciprocity factor has bounded variation because `|A|/(rxQ)=O(1)`.
- **Physical sign:** for the squarefree complement `mu(pr)=-mu(r)`. The sign is retained until the final absolute residual sum; no residual-Mobius cancellation is claimed.
- **Family multiplicity:** the Route205 complement has a unique giant prime, hence one `p*r` representation per physical modulus.
- **Zero/principal term:** G486 is an off-zero Route205/213 attachment only. It does not discard a local zero mode; Route125/135 zero/principal bookkeeping remains separate.

## 7. Other technology audited

**FKM.** Its generic trace-weight prime theorem is nontrivial only for prime-sum length `X>p_mod^(3/4+eps)`. The theorem modulus after Route205 reciprocity is the generally composite Type-III product `n`, so it cannot use the giant `p` directly. Applying it instead to the actual Type-III prime factor of length `N^(beta/3)` with giant-prime modulus would require
\[
\beta/3>\tfrac34(1/2-\rho),
\]
which is impossible in the Route213 strip (`rho<=2beta-1`, `beta<7/12`). No cell follows.

**Korolev.** The prime-modulus bilinear lemma gives `p^{-c eps^4}` for divisor-bounded bilinear coefficients, but the absolute constant `c>0` is not numerically explicit enough to certify the threshold (12), and the remaining Type-III/modulus families still require restoration. No explicit G486 region is promoted from it.

**Complete Kloosterman.** At tiny `rho`, each balanced Type-III factor is shorter than `sqrt(p)`, so elementary completion/Weil is not a gain. The more sophisticated one-factor complete-Kloosterman architecture was already normalized adversarially in G473 and does not supply a matched theorem. A generic `p^{-1/32}` headline is in any case smaller than the required `p^{-1/16}` at `(9/16,0)` even before restoration.

**Vaughan.** The G486 use of Vaughan is not a pure cutoff recombination. It attaches genuine analytic estimates to Type II and Type I before recombination, so Route202's Vaughan conservation/no-free-lunch certificate does not invalidate this mechanism.

## Primary-source ledger

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2: Theorems 1.1/1.3, Lemmas 3.2/3.4 and proof of Theorem 1.3. Local PDF SHA-256: `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.
- R. C. Baker, *Kloosterman sums with prime variable*: Theorem 2. Local PDF SHA-256: `2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`.
- E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*: Theorem 3.3. Local PDF SHA-256: `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.
- Fouvry--Kowalski--Michel trace weights vs primes, theorem `primesumthm`. Local source SHA-256: `71a2fe608e44a5313d07d4b3b7066a82b68cc237913df74af7caad9b7ea6ab1e`.
- Korolev arXiv:1610.09171, especially Lemma 6. Local source SHA-256: `7fec569881822e0efc731e2875301e2553e3bf1d7e426c04beb841d78f17a9e5`.

## Reusable statement

**Fixed-residual Irving prime lemma (G486 candidate).** In the Route205 reciprocal orientation, for a fixed residual `r=N^{rho+o(1)}`, fixed nonzero material numerator `A`, theorem modulus `Q=N^{beta+o(1)}`, and giant prime length `x=N^{1/2-rho+o(1)}`, the proof of Irving Theorem 1.3 yields
\[
\sum_{n\sim Q}|S_n^{(r)}(A;x)|
\ll N^{o(1)}\left(
 r^{2/3}Q^{7/6}x^{2/3}
 +r^{3/2}Q^{1/2}x^{11/8}
 +rx
\right),
\]
provided the inherited smooth weights are reduced by bounded-variation/partial-summation decomposition. Summing the unique residual family deletes every compact cell in (1).

This statement should receive an independent hostile source/interface audit before parent promotion because it is a proof-level positive-power cofactor extension, not a verbatim theorem statement.

## Goldbach

The result removes a genuine open subset of the **tagged giant-prime/tiny-residual Route213 complement** if the Route205 ancestry is accepted. It does not treat the remaining larger-`rho` complement, transition collars, other U1 components, M1/M2/H4, or the full Goldbach problem.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
