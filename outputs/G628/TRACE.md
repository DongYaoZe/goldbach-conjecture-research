# G628 TRACE — direct attack on the U1 prime-residual equality missing logarithm

Date: 2026-08-31
Durable child: `goldbach-g628-260831`
Logical session: `s_bf230e2fd1f0b70add340223`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`
Write scope: `outputs/G628/` only

## 0. Task discipline

Task packet: `tasks/G628.md`.

The task starts from the repaired Route276 prime-residual equality component and asks for any source-legal extra fixed logarithmic saving at **energy level** before the Route125 lift.  The exact restrictions are kept throughout:

- one fixed adversarial even target `N`;
- no averaging over Goldbach targets;
- physical prime residual `r~R` with one-count decomposition `q=rp`;
- both giant-prime forms retained;
- bounded nonzero shift and complete zero-shift compensation retained;
- `mu(r)=-1` on the physical prime-residual component, so no residual Mobius sign may be reused;
- no Lean/lake and no push.

Goldbach is treated as OPEN throughout.

## 1. Project and primary-source ledger

Direct project files read independently before theorem matching:

- `00_RESEARCH_PROTOCOL.md`
  SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G628.md`
  SHA-256 `6D5EAD6C9339D535671607296CD2C398EA8A12E8053AC3FD22D84A6475BE1F15`
- Route125, `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`
  SHA-256 `353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085`
- Route253, `synthesis/PARENT_ROUTE_253_hostile_certified_U1_equality_centered_incidence_interface.md`
  SHA-256 `43E2A30FB44228AFF8979AFF6E4CC87E8F4A06928D5AA394546B524BB478C089`
- Route262, `synthesis/PARENT_ROUTE_262_hostile_certified_U1_equality_nonzero_shift_two_prime_sieve.md`
  SHA-256 `2D568A8BD77426111B0BED8F6080C09D0D3F02FDF7BED5784B129677F67F723E`
- Route276, `synthesis/PARENT_ROUTE_276_repaired_U1_prime_residual_equality_borderline.md`
  SHA-256 `70686A3759E04BAD942BB5B79D6FDF4CD44BDE7D6D28FBF5E53316F622CD76B7`
- G550 RESULT
  SHA-256 `F30C153F3F415B25DA5EAE0D28D3D073A5004C6164664F7FB74DC2C80585549E`
- G562 RESULT
  SHA-256 `EB0855136AD881C54C71AA38F0AE4196523D912F14328A26C37E96C38496DFEE`
- G575 RESULT
  SHA-256 `9B6FDC073149784138BA6C4BD7B173E239B06DBA3DAA07D27285D1DDBC524B43`
- G597 RESULT
  SHA-256 `8E1D235A6B8AA27AA40972A5338EE6EAB21D3745F18F9A0F7F5408060875983E`
- G604 RESULT
  SHA-256 `07EB8188A77DAF797E34BD1BE23E517ADCB4E2AD422703C8732F0130935B8484`
- G605 RESULT
  SHA-256 `840F54149A65FBDF4064B6088CFE3ED57F58AEE4168FA3312C88BEC74440B1A7`
- G583 RESULT (explicit smooth Poisson coefficient restoration)
  SHA-256 `6C99D57D7EEB1EB3A689A5EB508E13EA616ACD435F92117D6C034875C983DE1B`

Positive sieve input checked directly in the primary notes:

- R. C. Vaughan, *Math 571, Chapter 4: The Selberg Sieve* (2025), cached as
  `outputs/G590/sources/vaughan_selberg_sieve_2025.pdf`,
  SHA-256 `8C4FBD674D0FE5DAF8F9B88D8DED5DEC530220B944DAEA10CB271095265B330A`.
  The notes derive the fixed-dimensional Selberg upper sieve and the twin-prime / prime-k-tuple application.  G628 uses it only in the already-audited dimension-two upper-bound role inherited from Route262/G597.

Current literature checked as theorem-interface comparison, not as positive input:

- Natalie Evans, *Correlations of Almost Primes*, arXiv:2102.12297v3 (`https://arxiv.org/abs/2102.12297`); Math. Proc. Camb. Phil. Soc. 174 (2023), 301--344, DOI 10.1017/S0305004122000251.  The paper proves Hardy--Littlewood-type correlations for `E2(n) E2(n+h)` on average over additive shifts, and prime--E2 analogues.  It does not state the fixed-target unequal-slope affine theorem isolated below.
- The same paper records the Mikawa / Matomaki--Radziwill--Tao almost-all additive prime-pair shift results as background.  They are used only as no-go comparisons because G628 forbids target averaging and its live forms have unequal slopes.

No withdrawn/corrected theorem is used positively.

## 2. Exact equality scales and inherited log ledger

Work on a compact strict cell

\[
\frac9{16}<\beta<\frac7{12}.
\]

The hostile-certified equality geometry is

\[
Q_0=N^{1/2},\qquad P=N^\beta,
\qquad H=\frac{P}{Q_0}=N^{\beta-1/2},
\]

\[
R=N^{2\beta-1}=H^2,
\qquad G=N^{3/2-2\beta},
\]

with the exact exponent identities

\[
RG=Q_0,
\qquad HRG=P.
\tag{2.1}
\]

Throughout the strip `G/R` is a fixed positive power of `N`; at the upper endpoint its exponent tends to `1/6`.  Thus the residual-prime box and giant-prime box are disjoint by a fixed power.

The physical prime-residual component is

\[
q=rp,\qquad r\asymp R\text{ prime},\qquad p\asymp G\text{ prime}.
\tag{2.2}
\]

Route276/G605 gives the raw centered energy scale

\[
\boxed{
\mathcal E_{\rm raw}^{pr,cent}
\ll Q_0P L^{-4}\ell(N),
}
\tag{2.3}
\]

where `L=log N` and `ell(N)` is at most an iterated-log factor.

The four negative logarithms are already identified:

1. two giant-prime linear forms: dimension-two Selberg upper sieve, `L^-2`;
2. two energy copies of residual `r` prime: `L^-2`.

The exact Route125 macroscopic lift costs one positive factor `L` at linear level, hence `L^2` at energy level.  The inherited energy-to-linear base normalization is

\[
\frac{Q_0}{\sqrt H}(Q_0P)^{1/2}=N.
\tag{2.4}
\]

Thus `L^-4` at energy level becomes `L^-2` after square root and then `L^-1` after the lift: exactly the `N/L` boundary.

G605 writes a genuinely new energy saving as `S(N)`:

\[
\mathcal E_{\rm raw}^{pr,cent}
\ll Q_0P\frac{\ell(N)}{L^4S(N)}.
\]

With residual linear restoration mass `M_eq(N)`, the exact sufficient condition is

\[
\boxed{
\frac{S(N)}{\ell(N)M_{eq}(N)^2}\to\infty.
}
\tag{2.5}
\]

On one optimally normalized cell, any fixed

\[
\mathcal E_{\rm raw}^{pr,cent}\ll Q_0P L^{-4-\delta},\qquad \delta>0,
\tag{2.6}
\]

would suffice.

## 3. Prime-residual nonzero-shift anatomy

The exact character incidence on the live nonzero shifts is

\[
h_2r_1p_1-h_1r_2p_2=kn,
\qquad n\asymp P\text{ prime},
\qquad 0<|k|\ll1.
\tag{3.1}
\]

Put

\[
q_i=r_ip_i.
\tag{3.2}
\]

G597 proves on the prime-residual restriction:

\[
r_1\ne r_2,
\qquad (r_1,r_2)=1,
\qquad p_1\ne p_2,
\tag{3.3}
\]

and

\[
(h_2r_1,h_1r_2)=(h_1,h_2)=:e,
\qquad e\mid k.
\tag{3.4}
\]

Because `r_i~R`, `p_i~G`, and the boxes are disjoint by a fixed power, no residual prime can equal a giant prime.  Combining with (3.3), all prime factors of `q_1` and `q_2` are distinct.  Hence

\[
\boxed{(q_1,q_2)=1.}
\tag{3.5}
\]

The incidence is now

\[
\boxed{q_1h_2-q_2h_1=kn.}
\tag{3.6}
\]

This simple coordinate is the starting point for the new G628 lemmas.

## 4. New lemma A: h-fibre rigidity

### Lemma G628.A

Fix a constant `B>=0`.  For sufficiently large `N`, fix one legal nonzero-shift tuple `(q_1,q_2,n,k)` satisfying (3.5)--(3.6).  Then

\[
\#\left\{
(h_1,h_2):
|h_i|\le H L^B,
\ q_1h_2-q_2h_1=kn
\right\}\le1.
\tag{4.1}
\]

### Proof

Suppose `(h_1,h_2)` and `(h_1',h_2')` are two solutions.  Subtraction gives

\[
q_1(h_2-h_2')=q_2(h_1-h_1').
\]

By `(q_1,q_2)=1`, there is an integer `t` with

\[
h_1-h_1'=q_1t,
\qquad h_2-h_2'=q_2t.
\tag{4.2}
\]

But `q_i\asymp Q_0`, while

\[
\frac{HL^B}{Q_0}=N^{\beta-1}L^B=o(1)
\tag{4.3}
\]

uniformly on every compact strict beta cell.  For large `N`, the diameter of the h-box is smaller than `min(q_1,q_2)`, so `t=0`.

This proves (4.1).

### Consequence

After fixing the two physical restricted semiprimes, there is **no long h progression** on which one can apply a standard one-variable BDH, Poisson, or large-sieve theorem.  Any such theorem would have to act before the outer semiprime variables are frozen and therefore becomes a joint covariance theorem rather than ordinary h-dispersion.

This is stronger than saying merely that `H` is short: the exact Diophantine fibre has cardinality at most one.

## 5. New lemma B: reverse parameterization is unequal-slope affine E2

Let

\[
e=(h_1,h_2)\mid k,
\qquad h_i=e a_i,
\qquad (a_1,a_2)=1.
\tag{5.1}
\]

Then (3.6) becomes

\[
\boxed{a_2q_1-a_1q_2=(k/e)n.}
\tag{5.2}
\]

If one solution `(q_1^0,q_2^0)` exists, all integer solutions are

\[
q_1=q_1^0+a_1t,
\qquad q_2=q_2^0+a_2t.
\tag{5.3}
\]

The arithmetic condition is that **both** affine forms in `t` lie in the restricted E2 family

\[
\mathcal Q_{R,G}:=\{rp:r\asymp R\text{ prime},\ p\asymp G\text{ prime}\}.
\tag{5.4}
\]

Thus h-first ordering produces an affine-E2 correlation, not a prime pair after a standard fixed shift.

### Equal-slope branch is empty

If `a_1=a_2`, coprimality forces `a_1=a_2=1` or `-1`.  Hence `|h_1|=|h_2|=e<=|k|=O(1)`.  But then from (3.6)

\[
|q_1h_2-q_2h_1|\ll_k Q_0,
\]

whereas

\[
|kn|\asymp P=H Q_0,
\]

and `H` tends to infinity by a fixed power.  Contradiction for large `N`.

Therefore

\[
\boxed{a_1\ne a_2\quad\text{on every live nonzero-shift tuple}.}
\tag{5.5}
\]

This eliminates the literal `E2(m)E2(m+h)` geometry from the live packet.

## 6. h-phase check: both oscillations are critical

One might still hope that the pre-incidence h-sum has oscillation even without a long Diophantine fibre.

The pre-triangle packet inherited from G550/G562 has phase factors schematically

\[
e_n(-Nh\overline{rp})
\ e\!\left(\frac{Nh}{rpn}\right).
\tag{6.1}
\]

### Archimedean factor

Using `rp=q\asymp Q_0` and `n\asymp P`,

\[
\frac{N}{qn}\asymp\frac{N}{Q_0P}=\frac1H.
\tag{6.2}
\]

Hence over `|h|\ll H` the phase changes only by `O(1)` turns.  A first-derivative/geometric-sum estimate has no fixed logarithmic reserve to offer.

### Modular factor

G562 proves that Poisson reversal in `h` reconstructs the exact physical equation

\[
qb+nf=N,
\qquad b\asymp Q_0,
\qquad f\asymp N/P.
\tag{6.3}
\]

The modular residue is `b\equiv N\bar q (mod n)`.  Therefore its h-frequency is `b/n`, and

\[
H\frac bn\asymp H\frac{Q_0}{P}=1.
\tag{6.4}
\]

Thus the modular phase is also exactly at critical one-oscillation scale on the physical packet.  Poisson does not discover a hidden long frequency average; it reassembles the original additive equation.

## 7. Candidate mechanism 1 — dispersion across h

The strongest possible one-variable interpretations are now exhausted:

1. fix `q_1,q_2,n,k`: Lemma G628.A says at most one h-pair;
2. use the pre-incidence phase: both phase lengths are critical by (6.2)--(6.4);
3. reverse Poisson: exact reassembly `qb+nf=N`;
4. average h before q: the object becomes the affine-E2 covariance (5.2), no longer a one-variable h theorem.

Verdict:

\[
\boxed{\text{ordinary h-dispersion gives no free fixed logarithm.}}
\]

A theorem that couples h with the E2 variables may still work, but it is precisely the new joint theorem interface described below.

## 8. Candidate mechanism 2 — prime-pair / E2 centered covariance

This is the remaining constructive route.

Coefficient-blindly, one physical restricted-E2 copy has

\[
\#\{h\}\cdot\#\{r\text{ prime}\}\cdot\#\{p\text{ prime}\}
\asymp
H\frac{R}{L}\frac{G}{L}
=\frac{P}{L^2}
\tag{8.1}
\]

up to smooth/local factors.

For prime modulus `n\asymp P`, the principal/uniform density `1/(n-1)` therefore predicts a two-copy scale

\[
\frac{(P/L^2)^2}{P}=\frac{P}{L^4}.
\tag{8.2}
\]

G597's positive Selberg support is also

\[
\mathcal I_{n,k}^{pr,\ne0}
\ll P L^{-4}(\log\log N)^{O(1)}.
\tag{8.3}
\]

Thus the required fifth log is **not** another sparsity factor.  It is a relative cancellation between the actual incidence and the uniform/principal prediction.

In the exact character language from G575,

\[
\frac1{n-1}\sum_{\chi\ne\chi_0}|T_n(\chi)|^2
=
\sum_{1,2}a_{n,1}\overline{a_{n,2}}
\left(
1_{h_1q_2\equiv h_2q_1\ (n)}-\frac1{n-1}
\right).
\tag{8.4}
\]

After the complete prime-residual `k=0` diagonal is compensated, G628 asks for a fixed-log improvement in the remaining nonzero part of (8.4).

### Evans comparison

Evans' `Correlations of Almost Primes` proves E2--E2 Hardy--Littlewood asymptotics for almost all additive shifts `m,m+h`, and gives stronger results for a restricted E2 family when one factor is restricted.  This confirms that centered almost-prime covariance can sometimes be proved after a substantial shift average.

It does not supply (8.4):

- every live G628 nonzero tuple has **unequal slopes** by (5.5);
- the target `N` is fixed and adversarial;
- the required theorem is uniform on the particular growing slope family arising from h;
- the physical restricted factor boxes are fixed-power `R,G`, not merely an arbitrary full E2 indicator in a same-slope additive translate;
- an almost-all shift theorem cannot be substituted for one fixed target-generated affine correlation.

Therefore Evans is the closest positive analogy found, but only an interface/no-go comparison.

Verdict: **promising theorem direction, no current source-legal black box found.**

## 9. Candidate mechanism 3 — Selberg and large-sieve refinements

### 9.1 Selberg log dimension is exhausted

The source-legal dimension-two upper sieve supplies exactly the two giant-prime logs.  Primality of `r_1,r_2` supplies exactly two more.  There is no fifth independent local primality condition in the physical one-count component.

A more optimized positive Selberg weight can alter constants and local singular factors, but a coefficient-blind upper-bound sieve does not subtract the principal/uniform mass in (8.4).  The desired improvement is therefore beyond a re-tuning of the same dimension-four density ledger.

This is an architecture no-free-lunch statement, not a theorem forbidding every possible signed sieve.

### 9.2 Separate character L2 is exactly diagonal

The possible Burgess/prime-character loophole can be removed without invoking any delicate pointwise prime-character theorem.

Let `n\asymp P` be prime.  Since `G<n`, for arbitrary coefficients `b_p` supported on primes `p\asymp G`, character orthogonality gives exactly

\[
\frac1{n-1}\sum_{\chi\bmod n}
\left|\sum_{p\asymp G}b_p\chi(p)\right|^2
=
\sum_{p\asymp G}|b_p|^2,
\tag{9.1}
\]

because two support primes congruent modulo `n` must be equal.  The same identity holds for an `r\asymp R` prime polynomial.

Thus a positive all-character second moment has its full diagonal mass exactly.  Pointwise Burgess-type cancellation for some characters, even if available, cannot by itself reduce this total L2 mass.  Any successful argument must show that the large modes of the h-, r-, and p-pieces **avoid one another jointly**.

But the actual inherited coefficient is

\[
a_n(h,r,p)=c_h\mu(r)w_n(h,r,p),
\]

with a joint one-count/smooth weight `w_n`; G575 explicitly does not assume factorization.  It is therefore illegal to replace the true packet by three independent character polynomials and multiply separate estimates.

### 9.3 Root number and residual sign

On prime `n`, nonprincipal characters are primitive and the normalized Gauss/root-number factor has modulus one.  In a positive L2 moment it changes no norm.

On the physical prime residual

\[
\mu(r)=-1.
\]

The sign is constant, exactly as the task warns.  It cannot be counted as an additional cancellation after positivity.

Verdict: **standard positive Selberg/large-sieve technology does not supply the fifth log.  A signed joint large-sieve refinement would itself be the missing covariance theorem.**

## 10. Candidate mechanism 4 — joint zero-shift Gram before positivity

G562/G575 classify the general zero shift as a proportional family.  G597 shows that on the physical prime-residual restriction it collapses further to

\[
\boxed{h_1=h_2,\qquad r_1=r_2,\qquad p_1=p_2.}
\tag{10.1}
\]

So the entire proportional Gram is literal diagonal.

This is a genuine structural gain and must be used: principal-character centering alone does **not** remove it, because (8.4) assigns a zero-shift diagonal pair the coefficient

\[
1-\frac1{n-1}.
\]

Therefore a separate geometric/physical diagonal compensation is necessary.

However, once the diagonal (10.1) is removed exactly, it is gone; it cannot be counted again as a negative saving for the nonzero shifts.  The live nonzero piece is still (3.6), and its support and uniform prediction are both at `P/L^4` scale.

If the physical centering is not exact, G605 gives the independent error condition

\[
\boxed{
\mathcal E_{0,err}
=o\left(\frac{Q_0P}{L^4M_{eq}(N)^2}\right).
}
\tag{10.2}
\]

Verdict: **zero-shift treatment is necessary but not sufficient.**

## 11. Combined no-free-lunch statement

The four attempted mechanisms exhibit an exact **length/covariance complementarity**:

1. h length disappears after the E2 variables are frozen (Lemma G628.A);
2. the long parameter reappears only after h is fixed, where the task becomes unequal-slope restricted-E2 correlation;
3. if residual primes are fixed, the long parameter is the giant-prime pair parameter, but `mu(r_1)mu(r_2)` is then a constant;
4. if one passes to a positive character norm, individual prime-polynomial energies are exact diagonals and the only potentially useful negative term is the centered principal/uniform subtraction;
5. the zero-shift diagonal can be removed, but that merely exposes the nonzero covariance and does not shrink it.

Thus every tested standard order separates the available length from the available centered sign/covariance.  None provides an independent fixed logarithm.

This proves a no-free-lunch for the requested mechanisms **as currently instantiated**.  It is not an impossibility theorem for a future coupled dispersion/spectral method.

## 12. Minimal successor theorem

The safest literal theorem remains

\[
\boxed{
\mathcal E_{\rm raw}^{pr,cent}
\ll Q_0P L^{-4-\delta}
}
\tag{12.1}
\]

for some fixed `delta>0`, uniformly on each normalized compact U1 equality cell, with:

- fixed adversarial even `N`;
- physical one-count `q=rp`;
- `r~R` prime and `p~G` prime on both energy copies;
- the actual material `c_h` weights and their smooth tails;
- the actual joint `Gamma/w_n` coefficient, not a fictitious product array;
- normalized Gauss/root-number phase;
- bounded `k!=0`;
- exact principal/uniform centering;
- exact prime-residual zero-shift diagonal compensation (or an error satisfying (10.2)).

By the inherited Route125 ledger, (12.1) gives

\[
|\mathcal U_{pr}|
\ll N L^{-1-\delta/2+o(1)}
=o(N/L)
\]

on an optimally normalized cell.

A structural formulation is:

> **Fixed-target unequal-slope restricted-E2 covariance theorem.**  For the exact affine family
> \[
> a_2q_1-a_1q_2=(k/e)n,
> \quad q_i=r_ip_i\in\mathcal Q_{R,G},
> \]
> with the U1 equality scales, actual growing coprime unequal slopes, and fixed target-generated right side, prove that the centered correlation beats its natural `P/L^4` scale by `L^-delta` uniformly in the physical packet.

This theorem is narrower than an arbitrary Hardy--Littlewood affine-E2 conjecture but stronger than current same-slope almost-all shift results in exactly the direction G628 requires.

## 13. Diagnostic finite checker

`outputs/G628/checker.py` is diagnostic only.  It verifies:

- the rational endpoint exponent identities `R=H^2`, `RG=Q0`, `HRG=P`;
- fixed-power separation `G>R` and `Q0>>H`;
- toy instances of the h-fibre uniqueness lemma;
- toy prime-residual zero-shift literal-diagonal rigidity under the size hypothesis;
- the log ledger `energy -4 -> square root -2 -> Route125 lift -1`.

The first run intentionally exposed that two selected toy semiprime moduli shared a prime; those toy moduli were replaced by coprime ones.  The rerun output was

```text
PASS equality identities and fixed-power scale separations
PASS h-fibre uniqueness on exact toy boxes
PASS zero-shift literal-diagonal toy rigidity
PASS log ledger: raw -4 -> sqrt -2 -> Route125 lift -1
ALL G628 DIAGNOSTICS PASS
```

No numerical observation is used as proof.

## 14. Final classification

- new h-fibre rigidity: **proved lemma**;
- new unequal-slope affine-E2 reformulation: **proved algebraic/Diophantine reformulation**;
- equal-slope live branch: **proved empty**;
- h-phase automatic fixed-log gain: **refuted as a free mechanism by exact critical scaling / inherited Poisson reassembly**;
- positive Selberg fifth log: **not available in the existing dimension ledger**;
- separate positive character L2 gain: **refuted as a free mechanism by exact orthogonality diagonal**;
- root-number / prime-residual Mobius gain after positivity: **none**;
- zero-shift diagonal compensation: **necessary and structurally available; not a nonzero-shift saving**;
- current additive-shift E2 literature: **useful analogy, theorem-interface mismatch**;
- fixed extra `L^-delta` from current sources: **none found**;
- exact missing theorem: **fixed-target unequal-slope restricted-E2 centered covariance**;
- Goldbach conjecture: **OPEN**.

