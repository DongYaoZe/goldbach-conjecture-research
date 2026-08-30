# G447 RESULT — joint Gauss-character moment: spectral/hybrid-large-sieve attack

Date: 2026-08-30  
Durable child: `goldbach-g447-260830`  
Logical session: `s_5d492a0dc8dc94b65fe96b2b`

## Executive verdict

**BLOCKED AT THE CURRENT THEOREM INTERFACE / NO NONEMPTY `beta` SUBSTRIP CERTIFIED.**

Assuming only certified Route125/162 and the Route190 theorem target, I do not find a current primitive-character spectral large sieve, Gauss-weighted hybrid large sieve, reciprocity theorem, Kuznetsov interface, or character large-values theorem that yields

\[
\mathfrak G\ll Q^2H\,N^{-\eta}
\]

on any fixed open substrip of

\[
\frac47<\beta<\frac7{12}.
\]

The obstruction can be made exact. On the primitive-character layer,

\[
\epsilon_\chi:=\frac{\tau_q(\chi)}{\sqrt q},\qquad |\epsilon_\chi|=1,
\]

so the factor

\[
\mu(q)\epsilon_\chi\overline{\chi(N)}
\]

is a **unitary diagonal phase in the family index**. Every ordinary positive quadratic large-sieve/spectral-large-sieve step is therefore literally unchanged when this factor is retained. The standard multiplicative large sieve is already diagonal-saturated at the exact M2 scales.

Moreover, summing the character phase exactly does not create a second independent source of oscillation: it returns the original reciprocal exponential. For prime conductor `q`, `(mN,q)=1`,

\[
\frac1{q-1}\sum_{\substack{\chi\bmod q\\ \chi\ne\chi_0}}
\tau_q(\chi)\overline{\chi(N)}\chi(m)
=
 e_q(N\overline m)+\frac1{q-1}.
\tag{0.1}
\]

Thus the single Gauss/root-number factor is the multiplicative Fourier transform of the reciprocal phase, not an extra random sign that an `L^2` norm can exploit.

The weakest genuinely new analytic input isolated by G447 is therefore a **signed, phase-sensitive first-moment hybrid large sieve** for the structured product polynomial, gaining any fixed power over Cauchy + the multiplicative large sieve. In `Q`-units, a sufficient primitive-core theorem is

\[
\boxed{
\left|
\sum_{q\sim Q}^{\mathrm{sf}}
\frac{\mu(q)}{\phi(q)}
\sum_{\chi\bmod q}^{*}
\tau_q(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}
\right|
\ll Q^{2-\delta}H
}
\tag{0.2}
\]

for **any fixed `delta>0`**, uniformly on a compact M2 `beta`-substrip and for the legal Route125 separated smooth localizers. Since `Q=N^{1/2}`, this is exactly Route190's desired `N^{-eta}` gain with `eta=delta/2`.

Goldbach and M2 deletion remain open.

---

## 1. Exact M2 scales and one combined polynomial

Route190 gives

\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2},\qquad
P_1P_2=U=QH=N^\beta,
\qquad \frac47<\beta<\frac7{12}.
\]

Set

\[
A_\chi:=H_\chi P_{1,\chi}P_{2,\chi}.
\]

After expanding the product, this is one Dirichlet polynomial

\[
A_\chi=\sum_{m\asymp L}a_m\chi(m),
\qquad
L=HU=QH^2=N^{2\beta-1/2}.
\tag{1.1}
\]

In `Q`-units,

\[
H=Q^{2\beta-1},\qquad
U=Q^{2\beta},\qquad
L=Q^{4\beta-1},
\]

so

\[
Q^{9/7}<L<Q^{4/3}<Q^2.
\tag{1.2}
\]

The representation multiplicity `m=h p_1p_2` is divisor-type. The prime-product ordering, dyadic splits and legal smooth tensor separation change `\|a\|_2` only by logarithmic/subpower factors. At fixed-power level,

\[
\|a\|_2^2\asymp L\,N^{o(1)},
\qquad
\|a\|_2\asymp L^{1/2}=Q^{1/2}H\,N^{o(1)}.
\tag{1.3}
\]

This is consistent with Route190's independently stated diagonal second-moment scales.

---

## 2. Why an ordinary large sieve cannot see the Gauss phase

On primitive characters,

\[
\left|\frac{\tau_q(\chi)}{\sqrt q}\right|=1.
\]

Define

\[
w_{q,\chi}
:=
\frac{\mu(q)}{\phi(q)}\tau_q(\chi)\overline{\chi(N)}.
\]

For squarefree `q\asymp Q`, primitive `chi`,

\[
|w_{q,\chi}|^2\asymp \frac1q.
\]

Since there are `\asymp q` primitive characters per typical modulus,

\[
\sum_{q\sim Q}^{\mathrm{sf}}
\sum_{\chi\bmod q}^{*}|w_{q,\chi}|^2
\asymp Q\,N^{o(1)}.
\tag{2.1}
\]

Cauchy followed by the multiplicative large sieve gives

\[
|\mathfrak G^{*}|
\le
Q^{1/2+o(1)}
\left(
\sum_{q\sim Q}\sum_{\chi\bmod q}^{*}|A_\chi|^2
\right)^{1/2}
\]

and

\[
\sum_{q\sim Q}\sum_{\chi\bmod q}^{*}|A_\chi|^2
\ll
(Q^2+L)\|a\|_2^2N^{o(1)}.
\tag{2.2}
\]

Because `L<Q^2`, (1.3) and (2.2) yield

\[
|\mathfrak G^{*}|
\ll
Q^{1/2}\cdot Q\cdot Q^{1/2}H\,N^{o(1)}
=
\boxed{Q^2H\,N^{o(1)}}.
\tag{2.3}
\]

This is exactly the Route190 wall.

The key point is stronger than a numerical failure: if a theorem's left side is a positive quadratic norm in the family values `A_chi`, multiplying every family value by the phase

\[
\mu(q)\epsilon_\chi\overline{\chi(N)}
\]

leaves that norm **identically unchanged**. Therefore a standard multiplicative, hybrid, or automorphic spectral large sieve cannot obtain a gain merely because the Gauss factor was “retained” syntactically.

The same wall is diagonally saturated. Expanding the second moment, the identical tuple

\[
(h,p_1,p_2)=(h',p_1',p_2')
\]

already contributes at the fixed-power scale

\[
Q^2L=Q^3H^2,
\]

whose square root, after the outer family weight norm `Q^{1/2}`, is `Q^2H`. Any method that first passes to a positive second moment has no fixed-power room left.

---

## 3. Exact character inversion: one Gauss factor is the reciprocal phase

For all characters modulo `q`, the standard Gauss/character orthogonality identity gives

\[
\frac1{\phi(q)}
\sum_{\chi\bmod q}
\tau_q(\chi)\overline{\chi(N)}\chi(m)
=
 e_q(N\overline m)
\tag{3.1}
\]

on the primitive numerator layer `(mN,q)=1`, with the usual conductor corrections on imprimitive layers.

The prime-modulus primitive calibration is especially transparent. If `q` is prime, every nonprincipal character is primitive and `\tau_q(\chi_0)=-1`, hence (0.1) follows exactly.

Consequences:

1. summing over `chi` **before** a norm simply returns the Route125 reciprocal exponential;
2. taking a norm **before** summing over `chi` destroys the phase and lands at (2.3);
3. a successful theorem must exploit cancellation jointly across `q`, `chi`, and the structured polynomial values, rather than treating the root number as an independent random coefficient.

This is the basic dichotomy behind the G447 obstruction.

A recent root-number-restricted moment result makes the same exceptional case visible from another direction. Adam Earnst (arXiv:2603.22124, 2026) studies moments twisted by powers of the root number for primitive characters of prime conductor. His discussion explicitly notes that the `k=\pm1` diagonal case is the difficult exceptional one; for example `k=\pm1`, `m_1=m_2` gives an `O(q)` contribution which is not individually small enough, whereas higher root-number powers lead to hyper-Kloosterman structures. G447 contains exactly **one** Gauss/root-number factor. That paper therefore does not supply the missing inequality; it independently exposes the same first-power diagonal obstruction.

---

## 4. Direct Bettin–Chandee remains above the critical wall

Doing the exact character inversion in (3.1) returns the trilinear reciprocal block

\[
\sum_{q\sim Q}\mu(q)
\sum_{h\sim H}
\sum_{u\sim U}c_u\,
 e_q(Nh\overline u),
\qquad U=QH=N^\beta.
\tag{4.1}
\]

Apply Bettin–Chandee directly with

\[
A=H,\qquad M=U,\qquad N_{BC}=Q,\qquad \vartheta=N.
\]

The perturbation factor is harmless because

\[
\frac{NH}{UQ}=1.
\]

Prime/semiprime support changes `L^2` norms only by logarithms. The two resulting `N`-exponents for `\mathfrak G` are

\[
E_{BC,1}=\frac{39}{20}\beta,
\qquad
E_{BC,2}=2\beta-\frac1{16}.
\tag{4.2}
\]

The desired `Q^2H` scale has exponent

\[
E_{\rm wall}=\beta+\frac12.
\tag{4.3}
\]

For the first BC term,

\[
E_{BC,1}-E_{\rm wall}
=
\frac{19}{20}\beta-\frac12>0
\]

throughout `beta>4/7`; it ranges from

\[
\frac3{70}
\quad\text{at }\beta=\frac47
\]

to

\[
\frac{13}{240}
\quad\text{at }\beta=\frac7{12}.
\]

The second term also lies above the wall, by `beta-9/16`, throughout the open G447 strip. Thus exact inversion followed by the strongest already-certified direct reciprocal-fraction theorem yields no G447 substrip.

---

## 5. Additive reciprocity followed by BC is worse

Apply additive reciprocity to the character-inverted kernel:

\[
 e_q(N\overline m)
=
 e_m(-N\overline q)\,
 e\!\left(\frac{N}{mq}\right),
\tag{5.1}
\]

where the final smooth phase is a legal perturbation after Route125 separation. Now `m\asymp L=QH^2`.

Applying BC with the dummy third length `A=1`, inverted variable `q\asymp Q`, denominator `m\asymp L`, gives

\[
E_{rec,1}=\frac{11}{5}\beta-\frac18,
\qquad
E_{rec,2}=2\beta-\frac1{16}.
\tag{5.2}
\]

Relative to `E_wall=beta+1/2`, the binding first term is worse by

\[
\frac65\beta-\frac58,
\]

namely `17/280` at `beta=4/7` and `3/40` at `beta=7/12`. Reciprocity therefore does not expose a hidden BC-winning corridor.

---

## 6. Wright's fixed-factor theorem does not rescue the `h` factor

A natural optimistic attempt is to use (5.1) **before multiplying `h` into the denominator**, fix one `h\asymp H`, and regard it as Wright's fixed denominator factor `R=h`, with

\[
M=Q,\qquad N_W=U=QH,\qquad A=1,\qquad R\asymp H.
\]

This grants the method the most favorable possible interpretation of the short `h` polynomial: exact coprimality and all fixed-factor hypotheses are assumed on the primitive layer, and the `h` family is restored only after the theorem is applied.

Substitution into Wright's primary theorem gives five power exponents for the restored `h` family:

\[
\frac{17}{8}\beta-\frac18,
\quad
\frac52\beta-\frac5{16},
\quad
\frac{39}{20}\beta,
\quad
\frac{12}{5}\beta-\frac9{40},
\quad
\frac{21}{8}\beta-\frac38.
\tag{6.1}
\]

The fourth term is the largest throughout the G447 strip. Its excess over `beta+1/2` is

\[
\frac75\beta-\frac{29}{40},
\]

which is already `3/40` at `beta=4/7` and grows to `11/120` at `beta=7/12`.

Hence even the artificially favorable “each `h` is a fixed denominator factor” implementation of Wright has no winning substrip. The cached Wright source has an exponent discrepancy in one `A`-factor between theorem/proof displays, but here `A=1`, so that issue is immaterial to this negative calculation.

---

## 7. Completion + Kuznetsov reproduces the same wall

After exact character inversion, combine `h,p_1,p_2` into `m` and write

\[
S_q:=\sum_{m\asymp L}a_m e_q(N\overline m).
\]

For fixed `q`, aggregate coefficients by residue

\[
A_q(r):=\sum_{m\equiv r\pmod q}a_m.
\]

Finite Fourier completion has the schematic exact form

\[
S_q
=
\frac1q\sum_{k\bmod q}
\widehat A_q(k)\,S(N,k;q),
\tag{7.1}
\]

where `S(N,k;q)` is the complete Kloosterman sum and

\[
\widehat A_q(k)=\sum_m a_m e_q(-km).
\]

Two exact Plancherel facts show the wall:

\[
\sum_{k\bmod q}|S(N,k;q)|^2=q\phi(q)\asymp q^2
\tag{7.2}
\]

for `(N,q)=1`, and

\[
\sum_{k\bmod q}|\widehat A_q(k)|^2
=q\sum_{r\bmod q}|A_q(r)|^2.
\tag{7.3}
\]

Even granting the most favorable possible residue energy

\[
\sum_r|A_q(r)|^2\asymp L\,N^{o(1)},
\]

Cauchy in `k` gives

\[
|S_q|\ll (qL)^{1/2}N^{o(1)}.
\]

Summing `q\asymp Q` gives

\[
Q(Q L)^{1/2}
=
Q\bigl(Q\cdot QH^2\bigr)^{1/2}
=
\boxed{Q^2H}.
\tag{7.4}
\]

Thus completion plus square-root Kloosterman/Plancherel cancellation lands **exactly** on the same critical wall.

There is a second structural obstruction to a standard Kuznetsov rescue: `\widehat A_q(k)` depends on the modulus `q` and occupies the full dual residue range. It is not a single `q`-independent coefficient sequence to which the usual spectral large sieve applies. This is precisely the completion obstruction already recorded in certified Route125.

Blomer–Pascadi's current 2026 exceptional-Maass spectral large sieve is an `L^2` theorem at a fixed automorphic level with coefficients against Maass Fourier coefficients. It improves exceptional-spectrum control after a Kuznetsov conversion; it is not a varying-Dirichlet-modulus root-number first-moment theorem, and (7.1) does not satisfy its coefficient interface without first paying the full-dual `q`-dependent normalization above.

---

## 8. Current character large-values technology attacks the wrong amplitude scale

The current v2 of Bin Chen, Vishal Gupta and Yung Chi Li, arXiv:2507.08296v2 (revised 2026-07-27), proves new large-value estimates for Dirichlet polynomials twisted by primitive characters. Its genuinely improved regime concerns values `V=L^sigma` with `sigma` around `7/10` to `4/5` (the Guth–Maynard large-value range), for a **fixed modulus** `q`.

G447's critical Cauchy wall is instead generated by the **bulk natural scale**

\[
|A_\chi|\asymp L^{1/2}
\]

inside a family of varying moduli `q\sim Q`. At `sigma=1/2`, ordinary second-moment orthogonality is exactly what is saturated by the diagonal. A theorem improving only the rare upper tail near `L^{3/4}` does not reduce the total signed first moment at its bulk scale.

The factor polynomials separately are even farther from that large-values setup: `H=Q^{2\beta-1}` is very short, while the current theorem is designed for long Dirichlet polynomials relative to the character modulus. Combining all factors makes the polynomial long enough, but it does not change the decisive amplitude mismatch `L^{1/2}` versus the theorem's high-value regime.

Therefore current large-values technology does not yield a fixed-power improvement of (2.3).

---

## 9. Character-sum reciprocity / root-number identities are identities, not the missing inequality

Kwan–Leung, *Character sum, reciprocity, and Voronoi formula* (Bull. LMS 57 (2025), arXiv:2410.11193), gives a strong four-variable character-sum reciprocity identity and a spectral derivation of Voronoi formulae with character twists. The paper carefully tracks root numbers and shows how they are transformed in a modular-form setting.

That result is valuable structural evidence that root-number phases can survive spectral transformations, but its theorem is an **identity for automorphic/Voronoi data**, not an inequality of the form (0.2) for arbitrary Route125 factor coefficients over `q\sim Q`. Mapping G447 to its spectral framework would still require introducing automorphic Fourier coefficients/trace-formula data that the current polynomial does not possess. No fixed-power bound for the G447 first moment follows directly.

Likewise, recent root-number-restricted `L`-function moment theorems exploit approximate functional equations, mollifier structure and/or higher root-number powers. They do not provide a general signed hybrid large sieve for the `k=1` structured polynomial in G447.

---

## 10. What new theorem is actually needed

The cleanest theorem target should **not** be stated for arbitrary coefficients; arbitrary coefficient duality may itself saturate the operator norm. G447 has extra multiplicative structure that a useful theorem should retain.

Let

\[
H=Q^{2\beta-1},
\qquad
P_1\asymp P_2\asymp Q^\beta,
\qquad
\frac47+\varepsilon_0\le\beta\le\frac7{12}-\varepsilon_0,
\]

and let

\[
H_\chi=\sum_{h\sim H}a_h\chi(h),
\quad
P_{i,\chi}=\sum_{p_i\sim P_i}b_{i,p_i}\chi(p_i)
\]

with the exact Route125 smooth/tensor-separated coefficient classes and prime support.

### Minimal primitive-core hybrid theorem

A sufficient genuinely new theorem is

\[
\boxed{
\sum_{q\sim Q}^{\mathrm{sf}}
\frac{\mu(q)}{\phi(q)}
\sum_{\chi\bmod q}^{*}
\tau_q(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}
\ll
Q^{2-\delta}H
}
\tag{10.1}
\]

for some `delta=delta(epsilon_0)>0`, uniformly for fixed adversarial `N` and all legal separated localizers.

Equivalently, if `a_m` is the structured convolution coefficient from (1.1), this is a phase-sensitive improvement

\[
\boxed{
|\mathfrak G^{*}|
\ll
Q^{3/2-\delta}\|a\|_2
}
\tag{10.2}
\]

over the ordinary Cauchy + large-sieve norm `Q^{3/2}\|a\|_2`.

The essential new content is **not** a better positive second moment. It is signed cancellation coupling

\[
\mu(q),\quad \epsilon_\chi,\quad \overline{\chi(N)},\quad
H_\chi,\quad P_{1,\chi},\quad P_{2,\chi}
\]

before any operation removes their relative phase.

Possible theorem languages that would genuinely qualify are:

- a root-number/Gauss-weighted hybrid **first-moment** large sieve with a fixed-power gain for factorized coefficients;
- a Kuznetsov-type inequality that accepts the modulus-dependent full-dual arrays `\widehat A_q(k)` and still cancels across squarefree `q` with the `mu(q)` sign;
- a large-values theorem controlling the **natural `L^{1/2}` bulk jointly across varying moduli** and preserving the signed root-number weight, not merely the `L^{3/4}` tail;
- a direct reciprocal-semiprime theorem for (4.1) improving the BC wall on this special prime-product coefficient class.

Any of these with an arbitrarily small fixed `delta>0` would meet Route190's analytic target on a compact substrip.

---

## 11. Restoration of Route125 localizers and frequencies

The negative audit above was carried out on one legal separated dyadic block, but no hidden polynomial family factor was dropped.

- `h` is restored over its full nonzero material range `h\asymp H`; the `H` count is explicit in every scale calculation.
- Both prime factors are restored with `P_1P_2=QH`; their ordering/multiplicity costs are divisor/logarithmic only.
- The squarefree modulus family has `q\asymp Q`; no averaging over the fixed adversarial Goldbach target `N` is used.
- Legal Route125 smooth tensor separation and dyadic localizers contribute only `N^{o(1)}`/polylogarithmic multiplicity, so they cannot turn any of the positive exponent deficits above into a fixed-power gain.
- Primitive numerator/gcd descent layers are not the obstruction and remain under the certified Route190 descent ledger. G447 does **not** claim an imprimitive-character conductor-lift theorem; that bookkeeping must be controlled separately before any primitive-core breakthrough is promoted to full M2 deletion.
- The Poisson `h=0` main/zero mode is not part of this nonzero joint moment and is not deleted here.

Thus the obstruction is stable under all legal Route125 restoration.

---

## 12. Claim status

### Proved/algebraically checked within stated inputs

- The M2 combined length is `L=QH^2=Q^{4beta-1}` and `L<Q^2` throughout the strip.
- Primitive Gauss/root-number multiplication is unitary and invisible to every positive quadratic family norm.
- Cauchy + multiplicative large sieve gives exactly `Q^2H N^{o(1)}`.
- The prime-conductor identity (0.1) exactly converts the first Gauss-weighted character moment back to the reciprocal additive phase.
- Direct BC, reciprocity + BC, and the favorable fixed-`h` Wright mapping all have explicit positive exponent deficits throughout `4/7<beta<7/12`.
- Fixed-modulus completion plus Kloosterman Plancherel gives exactly `Q^2H` even under favorable residue energy.

### Literature-dependent

- Bettin–Chandee trilinear Kloosterman-fraction theorem.
- Wright fixed-factor Kloosterman-fraction theorem.
- Blomer–Pascadi 2026 bilinear Kloosterman / exceptional-spectrum spectral large sieve.
- Chen–Gupta–Li current character large-values theorem.
- Earnst 2026 root-number-restricted Dirichlet `L`-function moments.
- Kwan–Leung character-sum reciprocity/Voronoi identity.

### Open

- Any fixed-power phase-sensitive estimate (10.1)/(10.2).
- Full conductor-lift control needed to pass from a primitive-core theorem to the literal all-character Route190 moment.
- M2 deletion and Goldbach.

---

## 13. Primary/current sources audited

1. S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, Adv. Math. 328 (2018), cached primary TeX, theorem `thm:boundTri`.
2. Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177, current cached primary TeX.
3. Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (2026), current cached primary TeX, including `thm:large-sieve`.
4. Bin Chen, Vishal Gupta and Yung Chi Li, *Large Value Estimates for Dirichlet Polynomials with Characters and Zero Density of Dirichlet L-Functions*, arXiv:2507.08296v2, revised 2026-07-27.
5. Adam Earnst, *Non-Vanishing of Dirichlet L-functions at the central point with restricted root number*, arXiv:2603.22124 (2026).
6. Chung-Hang Kwan and Wing Hong Leung, *Character sum, reciprocity, and Voronoi formula*, Bull. London Math. Soc. 57 (2025), 3797–3823; arXiv:2410.11193.

No Lean/lake was used. No push was performed.
