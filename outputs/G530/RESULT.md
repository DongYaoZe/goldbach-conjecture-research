# G530 RESULT — Route224 random prime variance is GRH-scale at deep conductors; no hostile fixed-power subrange closes unconditionally

Date: 2026-08-31
Durable child: `goldbach-g530-260831`
Logical session: `s_41dba46918d719db6f0b3261`

## Executive verdict

Let
\[
T:=T_1,\qquad
V_T(D):=
\sum_{d\sim D}\sum_{\chi\bmod d}^{*}
\left|\sum_{t\sim T}\delta_t\chi(t)\right|^2,
\]
where `delta_t` is the actual smooth prime-supported Route125 tensor coefficient. The maintained Route224 sufficient target is
\[
\boxed{V_T(D)\ll D^2T\,N^{o(1)}}
\tag{R}
\]
for
\[
D\le K\le T^{1/3}.
\]

G530 finds **no unconditional fixed-power subrange of the hostile band** in which (R) follows from the audited prime large sieve, classical/modern BDH, Vaughan mean values, Gallagher PNT, zero-density, or the current 2026 character large-value theorem.

More importantly, G530 finds that (R) is substantially stronger than the one-factor theorem actually needed by M1. From
\[
\mathcal E_D
\ll \frac{P^2}{D}V_T(D)N^{o(1)},
\qquad PT=QK,
\]
the positive M1 covariance already closes if
\[
\boxed{
V_T(D)\ll \frac{DQT}{P}\,N^{o(1)}.
}
\tag{W}
\]
Compared with (W), the random target (R) has spare factor
\[
\frac{Q}{PD}.
\]
At the hostile top
\[
Q=K^6,\qquad P=K^4,\qquad T=K^3,
\]
and `D=K^vartheta`, this spare is
\[
K^{2-\vartheta}\ge K.
\]
Thus (R) deliberately demands at least one full extra power of K beyond what is needed even at `D=K`, and nearly `K^2` deep in the low spectrum.

This distinction changes the research diagnosis.

1. **The standalone random target is already GRH-scale for very small conductors.** For bounded nonprincipal primitive conductor, (R) asks
   \[
   |T_\chi|\ll T^{1/2}N^{o(1)}.
   \]
   Siegel--Walfisz gives only `T exp(-c sqrt(log T))`, not square-root cancellation. Under GRH, by contrast, (R) follows immediately.
2. **No audited unconditional theorem reaches (R) anywhere inside `D<=T^(1/3)` at fixed power.** Generic large sieve only reaches random scale at `D>=T^(1/2-o(1))`; the other audited theorems do not remove this power mismatch.
3. **For the weaker M1 target (W), the generic large sieve closes exactly the near-K collar**
   \[
   D\ge K N^{-o(1)},
   \]
   including `D>=K(log N)^(-B)`, but no fixed-power-separated band `D<=K^(1-delta)`.
4. **Exceptional-character removal is not enough.** Landau--Page isolates at most one extremely near-one quadratic character, while the positive variance can also be large because of mesoscopic complex or ordinary-real characters. Current zero-density/large-value inputs stratify such rare events but do not prove the required mass bound.
5. **A normalization error in the inherited frontier must be corrected.** On a fixed-power `K=N^kappa` cell, merely knowing fixed/polylogarithmic conductors satisfy Siegel--Walfisz does **not** make their whole product energy harmless: the `K/d` conductor multiplicity is a fixed power and is not paid by `exp(-c sqrt(log N))` or arbitrary fixed log savings. Polylogarithmic K is harmless, and the full subpower-K regime is harmless in the project's `N^{o(1)}` sense, but fixed-power K with small nonprincipal conductor is not deleted by SW alone.

Therefore Route224's clean random-scale theorem remains an attractive **strong sufficient theorem**, but it should not be treated as the logically minimal M1 obstruction. The more economical one-factor target is (W), and the logically weaker positive-variance target is the direct same-character product moment assigned to G532.

**No M1 deletion and no Goldbach proof follows. Goldbach remains OPEN.**

---

## 1. Exact M1 scale ledger and coefficient

The strict M1 nonresonant geometry inherited from G454/G460/G512 is
\[
Q=N^{1/2},\qquad X=PT=QK,
\]
with
\[
\boxed{T>K^3,\qquad P>K^4,\qquad Q>K^6,\qquad K<N^{1/12}.}
\tag{1.1}
\]
At the limiting hostile ratios,
\[
\boxed{Q=K^6,\qquad P=K^4,\qquad T=K^3,\qquad X=K^7.}
\tag{1.2}
\]

The repaired primitive low-conductor energy is
\[
\mathcal E_{<K}
=
\sum_{2\le d<K}
rac{N^{o(1)}}d
\sum_{\chi\bmod d}^{*}|P_\chi T_\chi|^2,
\tag{1.3}
\]
up to the already-audited induced local-coprimality corrections, where each smooth tensor component factors as
\[
P_\chi=\sum_{p\sim P}\alpha_p\chi(p),
\qquad
T_\chi=\sum_{t\sim T}\delta_t\chi(t).
\tag{1.4}
\]

The key structural points are retained.

- `delta_t` and `alpha_p` are prime-supported smooth/bounded-variation tensor coefficients of `N^{o(1)}` size/mass; they are not adversarial arbitrary sequences, but they contain no hidden character-dependent centering.
- The principal conductor `d=1` is absent exactly because the physical residue array was centered before character decomposition.
- On the hostile three-prime fiber, `kappa(pt_1t_2)=-8` is constant. The positive variance has already lost the outer Möbius sign, so no unspent physical sign may be credited to (R).
- The induced modulus multiplicity is genuinely `N^{o(1)}/d`; it is not `1/Q` and may not be silently discarded.
- Restoring the induced local exclusion `(t,q/d)=1` is harmless at the unary random scale: since `t` is prime, only prime divisors of the inducing cofactor are deleted, giving an `N^{o(1)}` correction per character, far below `T^{1/2}` on a fixed-power T-scale.
- When a theorem is stated for `psi(x,chi)` rather than primes only, proper prime powers contribute at most `T^{1/2}N^{o(1)}` per character; after squaring and summing `O(D^2)` primitive characters this is `D^2T N^{o(1)}`, exactly within (R). Thus prime-power removal is not the obstruction.
- The even target `N` remains adversarial and fixed throughout. No averaging over Goldbach targets is introduced by the conductor/character variance audit.

---

## 2. Random variance versus the theorem actually needed

On a dyadic conductor block `d~D`, trivial control on the P-factor gives
\[
\mathcal E_D
\ll
\frac{P^2}{D}V_T(D)N^{o(1)}.
\tag{2.1}
\]
The repaired positive covariance needs `\mathcal E_D\ll QX N^{o(1)}` with
\[
QX=QPT.
\]
Thus the exact one-factor sufficient condition is
\[
\boxed{
V_T(D)\ll \frac{DQT}{P}N^{o(1)}.
}
\tag{2.2}
\]

The Route224 random target
\[
V_T(D)\ll D^2T N^{o(1)}
\tag{2.3}
\]
implies (2.2) whenever `PD<=Q`, which holds with the strong M1 margin
\[
\frac{PK}{Q}\le N^{-1/12}.
\]
But the amount of spare is important:
\[
\frac{DQT/P}{D^2T}
=
rac{Q}{PD}.
\tag{2.4}
\]
At (1.2), `D=K^vartheta` gives
\[
\boxed{
rac{Q}{PD}=K^{2-\vartheta}.}
\tag{2.5}
\]

Symmetrically, if one randomizes the longer P-prime factor, the one-factor sufficient target is
\[
V_P(D)\ll
rac{DQP}{T}N^{o(1)},
\]
while `D^2P` has spare
\[
\frac{Q}{TD}=K^{3-\vartheta}
\]
at the hostile top.

Hence randomizing either unary prime factor is a strong convenience, not the logical endpoint of the positive M1 architecture.

---

## 3. The fixed/polylogarithmic-conductor normalization correction

Vaughan's 2025 author lecture notes, Theorem 2, give the character Siegel--Walfisz estimate
\[
\psi(x,\chi)-\delta(\chi)x
\ll_A x\exp(-c\sqrt{\log x})
\tag{3.1}
\]
uniformly for `q<=(log x)^A`.

For primitive nonprincipal `chi`, `delta(chi)=0`. Partial summation transfers (3.1) to the actual smooth prime weights, but the scale remains
\[
|T_\chi|\ll T\exp(-c\sqrt{\log T})N^{o(1)}.
\tag{3.2}
\]
For bounded D, (R) instead requires
\[
|T_\chi|^2\ll T N^{o(1)},
\tag{3.3}
\]
that is, square-root-scale prime-character cancellation. The ratio between (3.2) squared and (3.3) is `T^(1-o(1))`.

So:
\[
\boxed{
\text{Siegel--Walfisz does not prove the standalone random variance even for fixed }d\ge2.
}
\tag{3.4}
\]
This is not a technical loss of logarithms: (R) at bounded conductor is calibrated at GRH scale.

There is also a correction to the previous whole-product conclusion. G513's exact one-character normalization is
\[
\frac{\mathcal E_\chi}{QX}
=
\frac Kd
\left|\frac{P_\chi}{P}\right|^2
\left|\frac{T_\chi}{T}\right|^2N^{o(1)}.
\tag{3.5}
\]
Applying Siegel--Walfisz on both prime factors gives only
\[
\frac Kd\exp(-c'\sqrt{\log N}).
\tag{3.6}
\]
If `K=N^kappa` with fixed `kappa>0`, this is
\[
N^{\kappa-o(1)}/d,
\]
not a negligible quantity. Arbitrary fixed powers of `log N` do not pay a fixed power of N either.

Thus the safe corrected statement is:

- if `K` is polylogarithmic, the low-conductor spectrum is harmless;
- more generally, SW by itself pays the K-factor under a condition such as `log K=o(sqrt(log N))`;
- the project's broader `K=N^{o(1)}` deletion follows from the generic full-energy `N^{o(1)}` allowance, not from proving random variance or from SW at each fixed conductor;
- on a fixed-power K cell, fixed/polylogarithmic **nonprincipal** conductors remain part of the positive-energy theorem problem unless another input is supplied.

This corrects the inherited fixed-power wording without disturbing the separately certified principal removal, near-K collar, induced-coprimality repair, or subpower-K global estimate.

---

## 4. Primitive large sieve: exact exponent barrier

The primitive multiplicative large sieve states schematically
\[
\sum_{d\le D}\frac d{\phi(d)}
\sum_{\chi\bmod d}^{*}
\left|\sum_n a_n\chi(n)\right|^2
\ll (T+D^2)\sum_n|a_n|^2.
\tag{4.1}
\]
For the certified tensor normalization,
\[
\sum_t|\delta_t|^2\ll T N^{o(1)}.
\tag{4.2}
\]
Therefore for `D<=T^(1/3)`,
\[
\boxed{V_T(D)\ll T^2N^{o(1)}.}
\tag{4.3}
\]
Prime density may improve fixed logarithms in a particular normalization, but not the power exponent.

To obtain (R) from (4.3) requires
\[
T^2\ll D^2T N^{o(1)},
\]
i.e.
\[
\boxed{D\ge T^{1/2-o(1)}.}
\tag{4.4}
\]
This has no overlap with `D<=T^(1/3)`.

For the weaker M1 target (2.2), (4.3) requires
\[
T^2\ll
rac{DQT}{P}N^{o(1)}.
\]
Using `PT=QK`, this is exactly
\[
\boxed{D\ge K N^{-o(1)}.}
\tag{4.5}
\]
Hence the generic large sieve recovers the known near-K conductor collar and nothing fixed-power deeper.

---

## 5. Barban--Davenport--Halberstam: small-Q error dominates

For primes, the classical BDH upper bound has the schematic form
\[
G(T,D)\ll DT\log T+
rac{T^2}{(\log T)^A}.
\tag{5.1}
\]
On a dyadic conductor block, character orthogonality multiplies progression variance by a factor of order D. After harmless prime/log normalization, the first term corresponds to the desired random scale `D^2T N^{o(1)}`, while the second gives
\[
\frac{DT^2}{(\log T)^A}N^{o(1)}.
\tag{5.2}
\]
To absorb it into `D^2T` requires
\[
\boxed{D\ge T(\log T)^{-A},}
\tag{5.3}
\]
far outside the hostile fixed-power range.

This is not an artifact of an old formulation. Adam Harper's 2025 JLMS paper, *Simple Barban--Davenport--Halberstam type asymptotics for general sequences*, explicitly reviews Hooley's prime variance formula with an `O_A(T^2/log^A T)` error and notes that this only gives the asymptotic when the modulus parameter is at least `T log^{-A}T`. Harper's own general Theorem 1 assumes `D>sqrt(2T)`, and his immediate prime application is stated for roughly `T^0.51<=D<=T`.

Thus current general-sequence BDH technology does not enter `D<=T^(1/3)`.

---

## 6. Vaughan's Basic Mean Value: useful for the product, not enough for unary random L2

Vaughan's 2025 notes, Theorem 4, state
\[
\mathcal T(T,D)
:=
\sum_{d\le D}\frac d{\phi(d)}
\sum_{\chi\bmod d}^{*}
\sup_{y\le T}|\psi(y,\chi)|
\ll
(T+T^{5/6}D+T^{1/2}D^2)(\log TD)^3,
\tag{6.1}
\]
and the source remarks that `T^(5/6)D` can be sharpened to `T^(4/5)D`.

Converting this first moment to a second moment using the trivial maximum for one prime sum gives, up to logarithmic factors,
\[
V_T(D)\ll
T^2+T^{9/5}D+T^{3/2}D^2.
\tag{6.2}
\]
Against `D^2T`, these terms demand conditions at or beyond square-root scale and yield no subrange in `D<=T^(1/3)`.

The same theorem is genuinely useful for the **two-prime product energy**, because there one may spend the second normalized factor and use inequalities such as
\[
U_\chi^2V_\chi^2\le N^{o(1)}\min(U_\chi,V_\chi).
\]
This explains why G513 obtained a nontrivial product-energy estimate without obtaining (R). The two statements must not be conflated.

---

## 7. Gallagher PNT and the exceptional mode

Ramaré's author-hosted *Chennai Lectures 2010*, Theorem 11.2, gives an effective Gallagher prime-number theorem of the form
\[
\sum_{q\le D}\sum_{\chi\bmod q}^{*}
|\widetilde\psi(x,\chi)-\widetilde\psi(x-h,\chi)|
\ll
\Delta h\exp\!\left(-a_2\frac{\log x}{\log D}\right)
\tag{7.1}
\]
provided
\[
D^{a_0}\le x/D\le h\le x,
\qquad e^{\sqrt{\log x}}\le D,
\tag{7.2}
\]
for effective absolute constants `a0,a1,a2`. The factor `Delta` records the possible exceptional zero.

For `x~T`, the M1 relation `D<=T^(1/3)` proves (7.2)'s first inequality only if the unspecified source constant happened to satisfy `a0<=2`; this numerical fact is not stated and cannot be assumed.

More fundamentally, if `D=T^theta` with fixed `theta>0`, the saving in (7.1) is
\[
\exp(-a_2/\theta),
\]
only a constant. It cannot provide the fixed power needed for either (R) or a deep `K/D` deficit after L1-to-L2 conversion.

Gallagher is therefore important for isolating exceptional-zero anatomy, not a random-scale variance theorem at the hostile exponent ratios.

---

## 8. Exceptional-character removal does not reduce the whole positive family to one character

Landau--Page gives at most one very-near-one exceptional primitive character at a given scale; if present it is real quadratic. This is a useful exact structural fact, but it does not imply that every character producing a large prime twist is that exceptional character.

For the random target, put
\[
D=T^\theta,\qquad 0<\theta\le1/3.
\]
If one character has
\[
|T_\chi|\asymp T^\beta,
\]
then its square alone exceeds the entire random budget `D^2T` when
\[
\boxed{\beta>\frac12+\theta.}
\tag{8.1}
\]
At `theta=1/3`, a single `T^(5/6+epsilon)` twist can consume the complete budget; as `theta->0`, the threshold tends to square-root size.

The classical Page strip is much narrower than the set of potential large values described by (8.1). Complex primitive characters have no real Siegel zero, but they can still lie in the large-value family that an unconditional **positive** second-moment theorem must control. Ordinary real characters outside the Page strip must also be counted.

Hence:
\[
\boxed{
\text{projecting one Page/Siegel character does not prove (R).}
}
\tag{8.2}
\]
A successful exceptional-mode strategy must be paired with a quantitative mass theorem for every remaining large value.

---

## 9. Zero density and latest 2026 large values

Zero-density estimates count zeros/large events; (R) is a mass second moment. A count estimate does not suffice if even one surviving large character can consume the budget.

The current revision checked here is Bin Chen, Vishal Gupta and Yung Chi Li, *Large Value Estimates for Dirichlet Polynomials with Characters and Zero Density of Dirichlet L-Functions*, arXiv:2507.08296v2, revised 27 July 2026.

Their character large-value theorem treats
\[
D_M(t,\chi)=\sum_{M<n\le2M}a_n\chi(n)n^{it},\qquad |a_n|\le1,
\]
for primitive characters modulo a fixed q and a well-spaced set of `(t,chi)`. The new higher terms improve the critical `M^(3/4)` large-value range and lead to the zero-density exponent
\[
\sum_{\chi\bmod q}N(\sigma,T_h,\chi)
\ll_\varepsilon(qT_h)^{7(1-\sigma)/3+\varepsilon},
\]
improving Huxley's `12/5` exponent.

However every displayed large-value bound retains the classical first term
\[
\boxed{|\mathcal W|\ll(qT_h)^{o(1)}\left(M^2V^{-2}+\cdots\right).}
\tag{9.1}
\]
In G530, `M~T_1`, analytic height is `T_h=O(1)`, and `M>>q^3`. Integrating the distribution function, the first term still permits a second moment of order `M^2N^{o(1)}` per modulus. Across `q~D` this is
\[
D M^2N^{o(1)},
\]
while (R) permits only
\[
D^2M N^{o(1)}.
\]
The miss is
\[
\boxed{M/D\ge T_1^{2/3}.}
\tag{9.2}
\]
Prime support can alter logarithmic density in this generic theorem, but does not remove (9.2) without an additional prime-specific input.

So the 2026 large-value/zero-density advance is a potentially useful **rare-character stratification tool**, not a direct proof of Route224.2.

---

## 10. Exactly which ranges close unconditionally

### 10.1 The standalone random target

Inside
\[
2\le D\le K\le T^{1/3}
\]
with fixed-power ratios, the answer from the audited sources is:
\[
\boxed{\text{no nonempty fixed-power }D/T\text{ subrange is certified for (R).}}
\tag{10.1}
\]

The comparison thresholds are:

| input | scale/range where it can reach random variance | overlap with `D<=T^(1/3)` |
|---|---:|---:|
| primitive large sieve | `D>=T^(1/2-o(1))` | none |
| classical BDH random term after error | essentially `D>=T log^{-A}T` | none |
| Harper 2025 general theorem | theorem assumes `D>sqrt(2T)` | none |
| Vaughan basic mean value + trivial L2 conversion | at/beyond square-root scale | none |
| Gallagher | no certified `1/3` exponent hypothesis; fixed-power saving only constant | none proved |
| Chen--Gupta--Li 2026 large values | retains `M^2V^-2` term | none proved |
| Landau--Page alone | removes at most one extreme quadratic mode | insufficient |

The principal `d=1` component is not a subrange to estimate: it is absent exactly by centering.

For fixed nonprincipal d, (R) itself demands GRH-scale square-root prime cancellation and is not a consequence of Siegel--Walfisz.

### 10.2 The weaker M1 one-factor target

For (W), generic large sieve closes exactly when
\[
D\ge K N^{-o(1)}.
\tag{10.2}
\]
This recovers the certified near-K collar
\[
D\ge K(\log N)^{-B}
\]
and its `N^{o(1)}` variants. No fixed `delta>0` band
\[
D\le K^{1-\delta}
\]
is obtained.

### 10.3 Subpower K

The complete low-conductor M1 energy is already acceptable when `K=N^{o(1)}` because the generic bound loses only a factor K relative to `QX`; this is a whole-energy statement in the project's asymptotic bookkeeping. It does **not** mean the unary random variance (R) has been proved.

---

## 11. Conditional GRH calibration

Under GRH for the relevant primitive Dirichlet L-functions, the explicit formula gives
\[
|T_\chi|\ll T^{1/2}(\log N)^{O(1)}
\tag{11.1}
\]
for every relevant primitive character. Since
\[
\sum_{d\sim D}\#\{\chi\bmod d:\chi\text{ primitive}\}
\ll D^2,
\]
we obtain
\[
\boxed{V_T(D)\ll D^2T(\log N)^{O(1)},}
\tag{11.2}
\]
which is exactly (R).

Thus (R) is correctly viewed as a random/GRH-scale spectral theorem. G530 uses GRH only as a calibration, never as an unconditional input.

---

## 12. Corrected theorem hierarchy for the parent

The positive M1 frontier should distinguish the following levels.

### Target R — strong random unary variance
\[
V_T(D)\ll D^2T N^{o(1)}.
\tag{12.1}
\]
This is Route224.2. It is elegant, gives a large spare, and would solve the low-conductor problem. But at deep D it is stronger than necessary and approaches GRH strength.

### Target W — weakest unary variance after trivializing P
\[
\boxed{
V_T(D)\ll \frac{DQT}{P}N^{o(1)}.
}
\tag{12.2}
\]
At the hostile top, with `D=K^vartheta`, this permits
\[
V_T(D)\ll K^{5+\vartheta}N^{o(1)}
=T^{5/3+\vartheta/3}N^{o(1)}.
\]
A single T-character becomes individually dangerous only above
\[
\boxed{\beta>\frac56+\frac\vartheta6}
\tag{12.3}
\]
if `|T_chi|=T^beta`. This is much more tolerant than Target R's threshold `1/2+vartheta/3`.

This is the appropriate one-factor benchmark against which future zero-density or prime-large-value estimates should first be tested.

### Target B — direct same-character product variance
\[
\sum_{d\sim D}\frac1d
\sum_{\chi\bmod d}^{*}|P_\chi T_\chi|^2
\ll QPT N^{o(1)}.
\tag{12.4}
\]
This can exploit the fact that a character must be simultaneously biased on two separated prime scales. It is logically weaker than forcing either unary factor to random scale. This target is the subject of the separate G532 child and is not claimed here.

The signed fixed-determinant `ab-qr=N` route is transverse and belongs to G533.

---

## 13. What G530 changes in Route224

The safe parent-level correction is:

> **Corrected M1 low-conductor statement.** The strong random-scale prime spectral variance `V_T(D)<<D^2T N^{o(1)}` remains an open sufficient theorem for `D<=K<=T^(1/3)`, but no audited unconditional fixed-power subrange of that hostile interval is currently covered. In particular, Siegel--Walfisz does not prove this unary random variance for fixed/polylogarithmic nonprincipal conductors, and on fixed-power K it also does not by itself pay the `K/d` multiplicity in the full product energy. The generic large sieve recovers only `D=K N^{-o(1)}` for the weaker one-factor M1 target. A more economical successor theorem is `V_T(D)<<DQT/P N^{o(1)}`, or better a direct same-character product mean value. Exceptional-character projection and modern zero-density/large-value estimates may be ingredients for these weaker targets, but they do not currently close them by themselves.**

This correction does **not** affect:

- exact principal centering;
- the high-conductor `d>=K` repair;
- induced-character multiplicity/coprimality bookkeeping;
- the near-K collar;
- the subpower-K whole-energy deletion;
- the independent signed determinant route.

---

## 14. Primary/source provenance

Project sources read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G530.md`;
- Route224, Route227, Route222;
- G511 RESULT/TRACE/SOURCES;
- G512 RESULT/TRACE;
- G513 RESULT/TRACE;
- relevant G454/G460 coefficient and M1 scale derivations.

External/primary theorem interfaces checked:

1. Robert C. Vaughan, *Math 571 Chapter 6: The Bombieri--Vinogradov Theorem*, author lecture notes, 13 Jan 2025: Theorem 2 (character Siegel--Walfisz), Theorem 4 (Basic Mean Value), and the following-page `x^(4/5)Q` refinement remark.
2. Olivier Ramaré, *Chennai Lectures 2010*, Chapter 11: Theorem 11.1 (Landau--Page framework) and Theorem 11.2 (Gallagher PNT with `Q^(a0)<=x/Q<=h`).
3. Adam J. Harper, *Simple Barban--Davenport--Halberstam type asymptotics for general sequences*, J. London Math. Soc. 112 (2025), e70293: introduction's prime/Hooley comparison and Theorem 1 (`Q>sqrt(2x)`).
4. Bin Chen, Vishal Gupta, Yung Chi Li, *Large Value Estimates for Dirichlet Polynomials with Characters and Zero Density of Dirichlet L-Functions*, arXiv:2507.08296v2 (27 Jul 2026): Theorems 1.1--1.2 and the retained `M^2V^-2` mean-value term.
5. Montgomery--Vaughan primitive multiplicative large sieve, through the already hostile-certified G496/G512 conductor repair.
6. Landau--Page uniqueness/type of the extreme exceptional character, independently audited in G513 via Ford--Maynard--Tao, arXiv:1511.04468, Lemma 2.1.

All imported theorems are used only at their stated interfaces; unspecified constants are not assigned favorable numerical values.

---

## 15. Claim classification

| claim | status |
|---|---|
| Route224 random target is sufficient for M1 | **proved from inherited exact energy normalization** |
| Route224 random target is logically minimal | **refuted; (W) is strictly weaker** |
| random target follows from SW for fixed/polylog d | **refuted as an inference** |
| fixed/polylog d whole-product energy is deleted by SW on fixed-power K | **refuted as an inference** |
| principal d=1 | **removed exactly by centering** |
| primitive large sieve reaches random target in `D<=T^(1/3)` | **no** |
| classical/Harper BDH reaches it there | **no** |
| Vaughan Basic Mean Value reaches unary random L2 there | **no** |
| Gallagher gives a verified 1/3-range random theorem | **no** |
| Page/Siegel projection alone closes remaining positive family | **no** |
| Chen--Gupta--Li 2026 large-values theorem directly closes it | **no; `M^2V^-2` remains** |
| any audited unconditional fixed-power D/T subrange inside `D<=T^(1/3)` proves random target | **none found** |
| generic tools close weaker M1 target for `D=K N^-o(1)` | **yes** |
| generic tools close fixed-power-separated `D<=K^(1-delta)` | **no** |
| GRH implies random target | **conditional yes** |
| M1 whole route | **OPEN** |
| Goldbach conjecture | **OPEN** |

No Lean/lake command was used. No push was performed. All G530-owned writes are under `outputs/G530/`.
