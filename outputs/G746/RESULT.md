# G746 RESULT — Vaughan–Irving replay confirms prescribed-J=7 equality deletion below 4/7, with a repaired blind provisional ledger

Date: 2026-09-01

Durable child label: `goldbach-g746-260901`

Logical session: `s_c3e22a66c14ebcf968092349`

## Verdict

\[
\boxed{
\textbf{MATHEMATICAL DUPLICATE PASS AFTER LEDGER REPAIR.}
}
\]

For every compact

\[
K\Subset\left(\frac9{16},\frac47\right),
\]

the deterministic prescribed-seven-window exact U1 equality component satisfies

\[
\boxed{
|\mathcal U^{\rm eq}_{J=7,K}(N)|
\ll_K
N^{1-c_K}(\log N)^{C_K}
=o(N/\log N)
}
\tag{746.1}
\]

for some fixed `c_K>0` and `C_K`, at one fixed adversarial even target `N`.

The mechanism is the same theorem-shaped mechanism independently targeted by G746: retain the hard prime `n~P` as Irving's averaged modulus, replace the unique giant-prime indicator by `Lambda/log`, apply Vaughan's identity to the giant-prime variable, and group the physical seven-window residual with the **smaller** synthetic Vaughan factor on Type-II pieces. Irving's fixed-numerator Type-II estimate then has a fixed power margin, while Irving Type I is fixed-power small exactly on the strict substrip

\[
\boxed{\beta<4/7.}
\tag{746.2}
\]

The exact line `beta=4/7` is not promoted. There the Type-I exponent is power-critical. For `beta>4/7`, the same Type-I branch is genuinely power-supercritical.

Thus the explicit survivor of this architecture remains

\[
\boxed{4/7\le\beta<7/12.}
\tag{746.3}
\]

This result is only for deterministic residuals consisting of exactly seven primes in prescribed positive-power windows with the inherited one-count structure. It is not a theorem for unrestricted `Omega(r)=7`, not a whole-U1 closure, and not a proof of Goldbach.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

### Audit qualification

G746 is **not claimed to be a procedurally pristine strict-blind certificate**. Before the provisional freeze, a broad filesystem reference search accidentally displayed a few isolated baseline/provenance lines from `outputs/G721/RESULT.md`. Those snippets did not contain the Vaughan–Irving proof, the Type-I exponent, or the `4/7` derivation, but their exposure literally violates a perfectly sterile `do not read outputs/G721` fence. The complete incident is recorded in `TRACE.md`.

The substantive calculation was nevertheless performed before the intentional G721/Route370/379/380 comparison. Moreover, that blind provisional contained a genuine exponent-normalization mistake which was detected and repaired after comparison rather than silently erased. Accordingly the appropriate classification is:

\[
\boxed{
\textbf{strong independent mathematical/source replay; not sole pristine blind promotion evidence.}
}
\]

---

## 1. Certified pre-G721 equality packet

Put

\[
L=\log N,
\qquad
P=N^\beta,
\qquad
Q_0=N^{1/2},
\]

and work on the strict U1 equality geometry. Hostile-certified Route253/G575 gives

\[
H=\frac{P}{Q_0}=N^{\beta-1/2},
\]

\[
R=H^2=N^{2\beta-1},
\qquad
G=\frac{Q_0}{R}=N^{3/2-2\beta},
\tag{746.4}
\]

with

\[
\boxed{
R=H^2,
\qquad RG=Q_0,
\qquad HRG=P.
}
\tag{746.5}
\]

The physical hard prime is

\[
n\asymp P,
\]

the giant prime is

\[
p\asymp G,
\]

and the residual is

\[
r=t_1\cdots t_7\asymp R,
\]

where `t_1,...,t_7` lie in seven fixed prescribed positive-power prime windows and are counted by the deterministic one-count convention.

All inherited smooth/localizer, gcd, Möbius/kappa, one-count, fixed-target and root-number data are kept inside the exact physical coefficient until the declared absolute Irving estimate.

Route335/G673 hostile-certifies the exact nonprincipal root-number reassembly. The one-copy physical packet uses

\[
\boxed{
K_n(x)=e_n(-Nx)+\frac1{n-1}.
}
\tag{746.6}
\]

Thus the oscillatory term is a reciprocal phase with literal material numerator

\[
a=Nh.
\tag{746.7}
\]

No target averaging is introduced.

Route315/G673 further gives the fully restored positivity-only prescribed-window baseline

\[
|\mathcal U_J^{\rm eq}|
\ll
N L^{(5-J)/2+o(1)}.
\tag{746.8}
\]

Hence `J=7` is exactly the `N/L` boundary. Any genuine fixed logarithmic gain in the original signed linear packet after full restoration would already suffice; a fixed power is therefore more than enough.

---

## 2. Primary Irving theorem interfaces

The positive external input was read directly from the archived primary TeX

`outputs/G584/sources/irving_1301.6372.tex`,

SHA-256

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

This is A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2.

For

\[
W_{a,q}
=
\sum_{l\sim L_1}
\sum_{m\sim M_1}
\alpha_l\beta_m
 e_q(a\overline{lm}),
\]

Irving's fixed-numerator Type-II lemma gives

\[
\boxed{
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
\left(1+\frac{a}{L_1M_1Q}\right)^{1/2}
\left(
Q L_1 M_1^{1/2}
+Q^{1/2}L_1^{5/4}M_1^{3/2}
\right)(aQ)^\epsilon.
}
\tag{746.9}
\]

For Type I, when the complementary long coefficient is constant, Irving gives

\[
\boxed{
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
(L_1M_1+Q^{3/2}L_1)(aQ)^\epsilon.
}
\tag{746.10}
\]

Irving's proof of his prime theorem replaces the prime indicator by `Lambda`, applies Vaughan's identity with `U=V<=x^{1/3}`, and arranges the resulting terms as Type I and Type II. Proper prime powers are treated separately and contribute only the square-root prime-variable scale.

No withdrawn or corrected theorem is used positively.

---

## 3. Coefficient separability and what is actually legal

This is the main source-interface point.

### 3.1 Type II

Irving prints (746.9) for separated coefficients `alpha_l beta_m`. Inspection of the primary proof shows that the argument extends verbatim to an arbitrary bounded joint pair coefficient

\[
\gamma_{l,m}.
\]

For fixed `l`, Irving applies Cauchy to the hard-modulus average of the inner `m` sum. After expansion, the coefficient appears only through products bounded in modulus. In the final removal of common factors with the fixed numerator, `gamma_{l,m}` simply becomes `gamma_{uk,vj}`, still bounded. Therefore the same proof gives (746.9) for bounded joint coefficients. Fixed-depth divisor growth is absorbed into the source `N^{o(1)}`/fixed `epsilon` loss.

This allows the deterministic seven-window one-count, physical `mu(r)`, smooth factors, Vaughan convolution weights and the bounded multiplicity of a grouped product to stay inside the actual Type-II coefficient. No Möbius sign is credited as cancellation after the absolute Irving estimate.

### 3.2 Type I

No arbitrary-joint Type-I theorem is asserted. For a Type-I Vaughan cell, keep the physical residual and the short Vaughan divisor outside the long summation and apply Irving's short-Kloosterman/Type-I estimate to the complementary long variable. That long variable has only constant/smooth/logarithmic weight; ordinary partial summation restores the smooth/log factor.

Thus (746.10) is used with its literal structural hypothesis intact.

### 3.3 Hard-modulus dependence

The exact theorem-facing coefficients are separated from the varying hard modulus by the same bounded-variation/Abel organization already hostile-certified in the pre-G721 equality normalization. The physical hard moduli are primes, whereas Irving sums nonnegative absolute values over all dyadic integer moduli; enlarging to the full Irving modulus family is therefore legal.

---

## 4. Fixed-numerator factor

For a fixed material frequency `h`, the numerator is `a=|Nh|`. Every Vaughan factorization leaves the total reciprocal product equal to

\[
L_1M_1=rp\asymp RG=N^{1/2}.
\]

Taking Irving's modulus scale `Q=P`,

\[
\frac{|a|}{L_1M_1Q}
\ll
\frac{NH}{N^{1/2}P}=1,
\tag{746.11}
\]

because `H=P/N^{1/2}`. A fixed polylogarithmic enlargement of the smooth material support changes this only by a fixed polylogarithm, harmless in the fixed-power region.

If a hard prime `n~P` divides `Nh`, then `n>|h|` forces `n|N`. A fixed target has only `O(1)` such hard primes, and G673's exact nonprincipal reassembly actually vanishes on this exceptional target-divisor layer. It is removed before the Irving application.

---

## 5. Vaughan decomposition of the giant prime

Replace the giant-prime indicator by the `Lambda` weight on the same dyadic giant box and defer proper prime powers to Section 8.

Choose

\[
U=N^\eta,
\qquad
0<\eta\le \nu/3,
\tag{746.12}
\]

where

\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta,
\qquad
\lambda+\nu=\frac12.
\tag{746.13}
\]

Vaughan gives:

- Type I pieces with one synthetic factor `d<=U`;
- genuine Type II pieces in which both synthetic factors are at least `U`.

For Type II, rename the **smaller** synthetic factor `s`. Then

\[
U\le s\le G^{1/2}.
\tag{746.14}
\]

Writing the identity piece as `p=sm`, group

\[
\boxed{\ell=rs.}
\tag{746.15}
\]

The reciprocal denominator is still exactly

\[
\ell m=rsm=rp.
\]

This is only a synthetic factorization inside Vaughan's identity; it does not alter the Goldbach target or the physical residual anatomy.

---

## 6. Type-II fixed-power region

Write

\[
s=N^\delta,
\qquad
\eta\le\delta\le\frac\nu2.
\]

Then

\[
L_1=rs=N^\theta,
\qquad
\theta=\lambda+\delta,
\]

and

\[
M_1=G/s=N^{1/2-\theta}.
\tag{746.16}
\]

Substitution into (746.9) gives two absolute `N` exponents

\[
\boxed{
E_1(\theta)=\beta+\frac14+\frac\theta2,
}
\tag{746.17}
\]

and

\[
\boxed{
E_2(\theta)=\frac\beta2+\frac34-\frac\theta4.
}
\tag{746.18}
\]

Using (746.13), these satisfy the exact identities

\[
\boxed{
1-E_1(\theta)=\frac{\nu-\theta}{2},
\qquad
1-E_2(\theta)=\frac{\theta-\lambda}{4}=rac\delta4.
}
\tag{746.19}
\]

The second margin is at least `eta/4`. For the first,

\[
\theta\le\lambda+\frac\nu2,
\]

so

\[
\nu-\theta
\ge
\frac\nu2-\lambda.
\tag{746.20}
\]

Now

\[
\frac\nu2-\lambda>0
\iff
\beta<\frac7{12}.
\tag{746.21}
\]

Therefore every genuine Type-II cell is fixed-power negligible on any compact strict subcell of the whole previous equality strip `beta<7/12`. In particular Type II is not the obstruction on the requested `beta<4/7` region.

---

## 7. Type I and the exact 4/7 frontier

For Type I, let `d<=U=N^eta`. Group the residual with this short divisor:

\[
L_1=rd\ll N^{\lambda+\eta},
\qquad
L_1M_1=RG=N^{1/2}.
\tag{746.22}
\]

The first term in (746.10) is only

\[
N^{1/2+o(1)}.
\]

The dangerous term is

\[
P^{3/2}L_1
\ll
N^{3\beta/2+\lambda+\eta+o(1)}
=
\boxed{
N^{7\beta/2-1+\eta+o(1)}.
}
\tag{746.23}
\]

Fix a compact

\[
K\Subset(9/16,4/7).
\]

Define

\[
\Delta_K
=
\min_{\beta\in K}
\left(2-\frac{7\beta}{2}\right)>0.
\tag{746.24}
\]

Choose once and for all

\[
0<\eta<
\min\left(
\frac{\nu_{\min}(K)}3,
\frac{\Delta_K}{2}
\right).
\tag{746.25}
\]

Then

\[
\frac{7\beta}{2}-1+\eta
\le
1-\frac{\Delta_K}{2}
\]

uniformly on `K`. Hence every Type-I cell also has a fixed power saving.

At the endpoint,

\[
\left.
\left(\frac{7\beta}{2}-1\right)
\right|_{\beta=4/7}=1.
\tag{746.26}
\]

Thus the architecture is power-critical at `beta=4/7`. For each fixed `beta>4/7`, its Type-I excess over the physical exponent one is

\[
\frac{7\beta-4}{2}>0.
\tag{746.27}
\]

Finite logarithmic prescribed-prime density cannot repair a genuine positive power. This explains the explicit survivor (746.3).

---

## 8. Proper prime powers and principal centering

### 8.1 Proper powers in the giant box

The `Lambda` replacement introduces `p^k~G`, `k>=2`. Bound them absolutely. Their total power scale after the residual and hard-prime families are restored is

\[
P\,R\,G^{1/2}
=N^{\beta+(2\beta-1)+(3/2-2\beta)/2}
=
\boxed{N^{2\beta-1/4}.}
\tag{746.28}
\]

At the old equality endpoint `beta=7/12`,

\[
2\beta-\frac14=\frac{11}{12}<1.
\]

Therefore proper powers are fixed-power negligible throughout the requested substrip, indeed throughout the whole previous strict equality strip.

### 8.2 The centering correction

The second term of (746.6) carries `1/(n-1)`. Relative to the unit reciprocal phase it loses one full hard-modulus factor. After summing the remaining physical variables absolutely, its power scale is at most

\[
N^{1/2}L^{O(1)},
\tag{746.29}
\]

so it is fixed-power negligible.

This correction is handled after the exact root-number reassembly. No root-number or Möbius sign is reused as cancellation after an absolute/positive estimate.

---

## 9. Full restoration

The hostile-certified equality normalization from Route301/G627 has the safe linear fixed-log restoration budget

\[
B_{\rm lin,eq}\le3,
\tag{746.30}
\]

consisting of

- `+1` from the Route125 lift;
- `+2` from the two global arithmetic dyadic scales.

At fixed-log level the hard-prime reassembly, smooth/Abel transfer, material-frequency weighted restoration, gcd layers and bounded shifts cost zero in the certified concrete implementation.

The material-frequency family has power size `H`, but the inherited Poisson normalization supplies the compensating `H^{-1}` at this one-copy stage. Thus restoring all physical `h` costs no polynomial factor. The deterministic seven-window one-count and the fixed-depth Vaughan divisor multiplicities contribute only `N^{o(1)}`.

Consequently the fixed power obtained in Sections 6–7 survives every restoration logarithm. For every compact `K subset (9/16,4/7)` there is a fixed `c_K>0` such that

\[
|\mathcal U^{\rm eq}_{7,K}(N)|
\ll
N^{1-c_K}L^{C_K},
\]

which is (746.1).

No target average, proportional-Gram subtraction, or conjectural affine singular-series centering is used. The estimate acts directly on the already principal-centered one-copy hard-prime reciprocal packet.

---

## 10. What the blind provisional got wrong

Before the intended G721 comparison, G746 froze

`outputs/G746/PROVISIONAL.md`,

SHA-256

`9e170f1e8ff7ec09cd832c49a2487e1497a28421e315461e72e67f9ec24c34af`.

That provisional independently found the correct broad architecture and the correct positive component conclusion, but its purported optimization

\[
U=G^{2/3}P^{-1/3}
\]

and claimed binding saving

\[
1/2-5\beta/6
\]

are **withdrawn**.

Two mistakes were coupled:

1. it compared the Irving sums to the raw support scale `PRG` rather than the actual physical exponent-one normalization;
2. it grouped the residual with the larger synthetic Type-II factor, which is not a uniform orientation for all Vaughan cells.

The error is exposed immediately at `beta=4/7`: the correct Type-I term with the provisional `eta=1/21` has exponent

\[
\frac{7}{2}\frac47-1+\frac1{21}
=1+\frac1{21}>1,
\]

not a positive saving.

The repair is Sections 6–7: group the residual with the smaller Type-II factor and use a sufficiently small fixed `eta` determined by the compact distance to `4/7`. The component theorem on the open substrip survives; the false explicit saving formula and endpoint implication do not.

Keeping this failed intermediate calculation visible is part of the audit trail.

---

## 11. Post-freeze comparison with G721 / Route370

After the provisional was frozen and hashed, G746 intentionally opened:

- G721 RESULT, SHA-256 `921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`;
- Route370, SHA-256 `4e63ed055fd1b59d1f6d790a6ee6e559bdfec01858398c889fade9d4fc774ef6`;
- Route379, SHA-256 `ab692165b4404c9e1fa3e5b81e98a5cb4db8046ee6ce0ebee5bd735ffc54b477`;
- Route380, SHA-256 `956d937042af5b001b5d0b80218bee2d56f2f14e79aaafd1b553692f9e1f0f69`.

The corrected G746 calculation agrees with G721 on every material point relevant to the task:

| Item | G746 final audit |
|---|---|
| equality scales `R=H^2`, `RG=N^1/2`, hard `n~P` | **PASS** |
| keep hard prime as Irving modulus | **PASS** |
| Vaughan only the giant-prime variable | **PASS** |
| fixed numerator `a=Nh` | **PASS** |
| fixed-numerator conductor factor harmless | **PASS** |
| Type-II joint coefficient source legality | **PASS at proof level** |
| arbitrary pair-mask Type I theorem | **NOT claimed** |
| deterministic one-count permits legal Type-I organization | **PASS** |
| group residual with smaller Type-II Vaughan factor | **PASS after provisional repair** |
| all genuine Type-II cells fixed-power safe below old `7/12` wall | **PASS** |
| Type-I exponent `7beta/2-1+eta` | **PASS** |
| fixed-power component frontier `beta<4/7` | **PASS** |
| `beta=4/7` promoted | **NO; power-critical** |
| proper prime powers | **fixed-power negligible** |
| `1/(n-1)` centering term | **fixed-power negligible** |
| full finite-log restoration | **cannot consume fixed power** |
| prescribed J=7 component on compact `(9/16,4/7)` | **PROVED COMPONENT THEOREM / DUPLICATE PASS** |
| unrestricted `Omega(r)=7` | **NOT covered** |
| whole U1 equality | **OPEN** |
| Goldbach | **OPEN** |

The post-freeze comparison therefore strengthens confidence in Route370's mathematical content while also showing why G746 should not be used as the sole pristine strict-blind certification: its audit chronology contains both the narrow accidental pre-freeze snippet exposure and a substantive provisional ledger repair.

---

## 12. Diagnostic exact checks

`outputs/G746/CHECKER.py` verifies the rational exponent identities. Its preserved `CHECKER.txt` records:

- `beta=9/16`: worst Type-II E1 gap `1/32`, Type-I zero-eta gap `1/32`;
- `beta=4/7`: worst Type-II E1 gap `1/56`, but Type-I zero-eta exponent exactly `1`;
- `beta=7/12`: the Type-II upper safe gap reaches zero;
- proper-power exponent at `7/12` equals `11/12`;
- `CHECK=PASS`.

These calculations are diagnostics only; the proof is the exact source/interface and exponent argument above.

---

## 13. Provenance and claim status

### Hostile-certified project inputs

- Route253 — equality geometry and bounded-shift incidence;
- Route291 — prescribed-window density/ratio hierarchy;
- Route301 — `B_lin,eq<=3`, `B_eq=6` restoration ledger;
- Route314 — exact proportional Gram and positive-projector no-go;
- Route315 — positivity-only `J=7` boundary;
- Route330/335 — signed-linear/regularization barriers;
- G575/G627/G645/G673 — detailed hostile-safe geometry, normalization, physical coefficient and root-number reassembly.

### Primary literature used positively

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2; archived TeX SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Used positively only for the fixed-numerator Type-II lemma, Type-I lemma, and Vaughan prime decomposition pattern. The bounded-joint Type-II extension is checked directly from Irving's proof rather than asserted from the printed statement.

### Final statuses

- Vaughan–Irving deletion for deterministic prescribed `J=7`, compact `9/16<beta<4/7`: **proved component theorem / mathematical duplicate PASS**.
- Perfectly sterile strict-blind certification by G746 alone: **not claimed due recorded contamination caveat**.
- Exact `beta=4/7`: **OPEN at log level for this architecture**.
- `4/7<beta<7/12`: **OPEN Type-I survivor**.
- unrestricted residual anatomy: **OPEN / outside scope**.
- whole U1 equality: **OPEN**.
- strong Goldbach conjecture: **OPEN**.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
