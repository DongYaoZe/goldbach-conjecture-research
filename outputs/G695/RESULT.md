# G695 RESULT — full near-primitive composite-conductor M2 logarithmic-saving attack

Date: 2026-08-31  
Durable child: `goldbach-g695-260831`  
Logical session: `s_a2c063e86baa8533f09a1afb`

## Verdict

\[
\boxed{\textbf{PARTIAL POSITIVE COMPOSITE-CONDUCTOR COMPONENT THEOREM + SHARP FULL-FAMILY NO-GO; NO WHOLE M2 DELETION}}
\]

G695 attacks the strongest maintained M2 wall after the G679 logarithmic-boundary refinement: squarefree near-primitive conductors
\[
r=Q^{1-o(1)},\qquad Q=N^{1/2},
\]
including the positive-density composite sector, while preserving the signed Gauss/root-number factor, the material polynomial `H_chi`, both physical prime polynomials, the fixed adversarial target, and the exact small quotient / numerator / coprimality descendants.

The full requested `L^{-delta}` gain is **not** proved. The main positive result is a genuine composite-conductor subfamily deletion obtained by combining exact CRT factorization with Iwaniec's prime-moduli large sieve **before** losing the conductor factorization.

On the balanced M2 strip
\[
\frac47<\beta<\frac7{12},\qquad
H=Q^{2\beta-1},\qquad P=Q^\beta,\qquad U=P^2=QH,
\]
fix a squarefree primitive-conductor cell in which

- one designated conductor prime satisfies
  \[
  p_0\asymp R:=Q^{3/5};
  \]
- `J-1` further conductor primes lie in fixed prescribed positive-power dyadic windows;
- the remaining squarefree cofactor is unrestricted apart from the exact one-count, unit, target, and smooth shell conditions;
- roles are made deterministic, so there is no factorization multiplicity.

Then, for one normalized separated tensor, G695 proves
\[
\boxed{
\mathfrak G_J
\ll
Q^2H\,(\log\log Q)\,L^{-(J+1)+C_{\rm tens}},
}
\tag{0.1}
\]
before restoring the single macroscopic Route125 positive logarithm. Here `C_tens` denotes only the fixed predeclared tensor/localizer normalization budget. After that physical logarithm and the exact `H^{-1}` Route125 normalization,
\[
\boxed{
\mathcal B_J
\ll
N\,(\log\log N)\,L^{-J+C_{\rm tens}+C_{\rm desc}},
}
\tag{0.2}
\]
where `C_desc` is the fixed logarithmic budget for the exact small-quotient / numerator / coprimality descendant restoration.

Thus:

- the `J=1` giant-prime-factor cell is only a logarithmic **boundary** component;
- the clean `J=2` cell already gives
  \[
  \boxed{N(\log\log N)L^{-2}=o(N/L)}
  \]
  before any extra fixed descendant budget;
- for any fixed legal restoration budget and any requested fixed logarithmic saving, choosing a sufficiently large **fixed** `J` gives arbitrary logarithmic smallness on that prescribed-factor component.

A concrete uniform `J=2` cell is
\[
\boxed{
p_0\asymp Q^{3/5},\qquad q\asymp Q^{1/10},\qquad w\asymp Q^{3/10},\qquad r=p_0qw.
}
\tag{0.3}
\]
The Iwaniec length condition has a fixed margin throughout M2:
\[
\frac35-\beta\ge\frac1{60},
\qquad
\frac65-2\beta\ge\frac1{30}.
\tag{0.4}
\]

The essential hostile limitation is that (0.1)--(0.3) are **prescribed factor-scale component estimates**, not a covering theorem for unrestricted composite `r`. Summing the free conductor-prime scales restores the logarithms which made the component small. The positive-density squarefree composite sector therefore remains critical. No current audited theorem supplies the required cross-scale, cross-conductor signed covariance.

Goldbach remains OPEN.

---

## 1. Maintained near-primitive starting point

The hostile-certified Route194 conductor decomposition gives, schematically,
\[
\boxed{
\mathfrak G_{\rm near}
=
\sum_{r\sim Q}^{sf}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi},
}
\tag{1.1}
\]
with
\[
H_\chi=\sum_{h\asymp H}a_h\overline{\chi(h)},
\qquad
P_{i,\chi}=\sum_{p\asymp P}b_i(p)\chi(p).
\tag{1.2}
\]
The exact conductor decomposition has already removed every fixed polynomial conductor drop. Route206 compresses the lift quotient to a polylogarithmic family for any prescribed logarithmic accuracy. Route249/G571 repairs the small quotient and numerator/coprimality descent and requires the exact `(m,t,c)` family to remain visible.

The normalized primitive Gauss coefficient has size
\[
\left|\frac{\tau_r(\chi)}{\phi(r)}\right|
=
\frac{\sqrt r}{\phi(r)}
\ll
Q^{-1/2}\log\log Q
\tag{1.3}
\]
uniformly for squarefree `r\asymp Q`. The unit-modulus root-number and physical `mu(r)` phase remain attached until a positive moment is explicitly taken.

The generic conductor-aware estimate is still critical:
\[
\mathfrak G_{\rm near}\ll Q^2H L^{O(1)}.
\tag{1.4}
\]
G679 showed that the prime-conductor slice can reach the literal `N/L` physical boundary but that squarefree composite conductors are not sparse enough to inherit that prime-modulus argument wholesale.

**Classification:** hostile-certified project input.

---

## 2. A correction to the tempting `HP` grouping

An initially tempting composite-factor strategy is to combine `H_chi` with one prime polynomial and try to use a prime-modulus large sieve at length `HP`. That is **not** a legal ordinary Dirichlet-polynomial grouping.

The orientations in (1.2) are opposite:
\[
H_\chi P_{1,\chi}
=
\sum_{h,p}a_hb_1(p)\chi(p)\overline{\chi(h)}
=
\sum_{h,p}a_hb_1(p)\chi(p\bar h),
\tag{2.1}
\]
where `bar h` is a residue-class inverse depending on the modulus. There is no modulus-independent coefficient sequence supported on integers `n\ll HP` to which Iwaniec's theorem can be applied.

Consequently the weaker-looking threshold
\[
p_0>Q^{(3\beta-1)/2+\varepsilon}
\]
which would follow formally from `HP<p_0^2` is **not justified by this route**.

The legal grouping is instead the two same-orientation prime polynomials:
\[
P_{1,\chi}P_{2,\chi}
=
\sum_{u\asymp U}c_u\chi(u),
\qquad U=P^2=Q^{2\beta}.
\tag{2.2}
\]
For separated prime boxes, unique factorization gives
\[
\boxed{
\sum_u|c_u|^2\ll U L^{-2+C_0}.
}
\tag{2.3}
\]
Hence a designated prime conductor factor must satisfy
\[
U<p_0^2Q^{-\varepsilon},
\qquad\text{i.e.}\qquad
\boxed{p_0>Q^{\beta+\varepsilon}}.
\tag{2.4}
\]
The fixed choice `p_0\asymp Q^{3/5}` works uniformly because `beta<7/12<3/5`.

**Classification:** proved interface correction.

---

## 3. Exact squarefree CRT character factorization

Let
\[
r=p_0s,\qquad (p_0,s)=1,
\]
with `p_0` prime and `r` squarefree. Every primitive character modulo `r` factors uniquely as
\[
\chi=\chi_0\chi_s,
\]
where `chi_0` is nonprincipal modulo `p_0` and `chi_s` is primitive modulo `s`.

The primitive Gauss factor also factors by CRT up to unit phases. G695 does **not** use those phases as random signs. Once Cauchy is taken, only (1.3) is used and the phase is declared spent.

For fixed `(s,chi_s)`, (2.2) becomes
\[
\sum_u c_u\chi_s(u)\chi_0(u).
\tag{3.1}
\]
Crucially, unlike (2.1), the coefficient sequence
\[
c_u\chi_s(u)
\]
is independent of the varying prime modulus `p_0` and has the same `L^2` norm as `c_u` on unit support. This is the exact interface needed for a prime-modulus large sieve.

The physical prime support `u=p_1p_2` is automatically free of every prime below
\[
z=\exp((\log\log R)/5)
\]
for large `N`, because `p_i\asymp Q^\beta` with fixed positive `beta`.

**Classification:** proved CRT/interface lemma.

---

## 4. Positive primary-source input: Iwaniec 2022

The only external theorem used positively in the G695 component gain is Henryk Iwaniec,

> *The large sieve with prime moduli*, Rev. Mat. Iberoam. 38 (2022), 2337--2354.

Primary local PDF SHA-256:

`86C22DD08687EFFB6E458E45C33EF4220F3F02860575EB488D87BE6DB29A568B`.

Theorem 2 states, in the paper's notation, that for a sequence of length `X` supported on integers coprime to a prescribed product of sufficiently small primes, prime moduli `p<=R` satisfy a true-order large-sieve estimate of scale
\[
\frac{R^2}{\log D}\sum|a_n|^2,
\qquad
D=\frac{R}{\sqrt X},
\tag{4.1}
\]
provided `X<=R^2z^{-2}` with the printed subpower `z`.

For G695,
\[
R=Q^{3/5},\qquad X=U=Q^{2\beta},
\]
so at the worst endpoint `beta=7/12`,
\[
R^2/U=Q^{1/30}.
\tag{4.2}
\]
This fixed power dominates the printed `z^2` condition, and
\[
\log D\asymp\log Q.
\tag{4.3}
\]
The standard Gauss-transform gives the corresponding nonprincipal-character form. Restricting from `p<=2R` to the positive subfamily `p\asymp R` only decreases the left side.

The scalar theorem extends to Hilbert-valued coefficients by applying it coordinatewise and summing nonnegative inequalities. G695 uses this only with coordinates `(s,chi_s)`; no new literature theorem is asserted.

**Classification:** literature theorem + proved vector-valued extension.

---

## 5. Prescribed conductor-factor family

Fix `J>=1`. Let `F_J` be one deterministic conductor cell with
\[
r=p_0q_2\cdots q_Jw\asymp Q,
\tag{5.1}
\]
where

- `p_0\asymp Q^{3/5}` is prime;
- each `q_i` is prime in one fixed prescribed positive-power dyadic window;
- all factors are pairwise coprime and squarefree;
- `w` lies in the forced complementary interval;
- the role/order convention is deterministic;
- all inherited fixed-target/unit/localizer conditions are imposed literally.

For `J=2`, the concrete cell (0.3) uses
\[
p_0\asymp Q^{3/5},\quad q_2\asymp Q^{1/10},\quad w\asymp Q^{3/10}.
\tag{5.2}
\]

Elementary prime upper bounds give
\[
\boxed{
\#F_J\ll_J QL^{-J}.
}
\tag{5.3}
\]
Writing `s=r/p_0\asymp S=Q/R`, the same direct count with `phi^*(s)<=s` gives
\[
\boxed{
\sum_{s\in S_J}\phi^*(s)\ll_J S^2L^{-(J-1)}.
}
\tag{5.4}
\]
No cancellation is used in (5.3)--(5.4). Squarefree, target-divisor, and coprimality exclusions only decrease these positive counts. A giant designated prime dividing the fixed `N` has only `O(1)` possibilities and is power-negligible relative to the prime window.

**Classification:** proved elementary family-count lemma.

---

## 6. Material `H` moment on the component

Because
\[
H<r\asymp Q,
\]
full character orthogonality modulo one fixed `r` is diagonal on the supported `h` interval. Since primitive characters are a subset of all characters,
\[
\sum_{\chi\bmod r}^{*}|H_\chi|^2
\le
\phi(r)\sum_h|a_h|^2.
\tag{6.1}
\]
For one normalized tensor `sum|a_h|^2<<H L^{C_H}`. Summing (6.1) over (5.3) gives
\[
\boxed{
M_H(F_J)
:=\sum_{r\in F_J}\sum_{\chi\bmod r}^{*}|H_\chi|^2
\ll
Q^2H\,L^{-J+C_H}.
}
\tag{6.2}
\]
This gain is purely prescribed-conductor sparsity. It does not use `mu(r)` or the root number.

**Classification:** proved moment bound.

---

## 7. Semiprime character moment via the designated giant conductor prime

For fixed `(s,chi_s)`, apply Iwaniec Theorem 2 to (3.1). By (2.3)--(4.3),
\[
\sum_{p_0\asymp R}^{prime}
\sum_{\chi_0\bmod p_0\atop\chi_0\ne\chi_0^{\rm princ}}
\left|\sum_uc_u\chi_s(u)\chi_0(u)\right|^2
\ll
\frac{R^2}{L}\frac{U}{L^2}L^{C_P}.
\tag{7.1}
\]
Now sum coordinatewise over the admissible `(s,chi_s)`. Equation (5.4) yields
\[
\boxed{
M_U(F_J)
:=
\sum_{r\in F_J}\sum_{\chi\bmod r}^{*}
|P_{1,\chi}P_{2,\chi}|^2
\ll
Q^2U\,L^{-(J+2)+C_P}.
}
\tag{7.2}
\]
The logarithms have distinct origins:

1. `J-1` from the additional prescribed conductor-prime windows in `s`;
2. one from Iwaniec's true-order prime-modulus theorem in `p_0`;
3. two from the `L^2` norm of the two physical prime coefficients.

The complementary CRT character `chi_s(u)` is retained exactly until (7.1); it is not discarded or replaced by an arbitrary bounded weight. Since it has modulus at most one on unit support, it leaves the coefficient norm unchanged.

**Classification:** literature-dependent proved component bound.

---

## 8. Cauchy ledger and the `J=2` deletion

At this point G695 takes a positive Cauchy step. This is where the physical signs are explicitly spent. Using (1.3), (6.2), and (7.2),
\[
\begin{aligned}
|\mathfrak G_J|
&\ll
Q^{-1/2}(\log\log Q)
M_H(F_J)^{1/2}M_U(F_J)^{1/2}\\
&\ll
Q^{-1/2}(\log\log Q)
\left(Q^2H L^{-J}\right)^{1/2}
\left(Q^2U L^{-(J+2)}\right)^{1/2}
L^{C_{\rm tens}}.
\end{aligned}
\tag{8.1}
\]
Since
\[
U=QH,
\]
the power ledger is exact:
\[
Q^{-1/2}\sqrt{Q^2H\,Q^2U}=Q^2H.
\tag{8.2}
\]
The logarithmic ledger is also exact:
\[
\frac{J+(J+2)}2=J+1.
\tag{8.3}
\]
Hence (0.1):
\[
\boxed{
|\mathfrak G_J|
\ll
Q^2H(\log\log Q)L^{-(J+1)+C_{\rm tens}}.
}
\tag{8.4}
\]

Restore the one macroscopic positive Route125 logarithm and then the exact `H^{-1}` normalization. On the clean normalized cell,
\[
\boxed{
\mathcal B_J
\ll
N(\log\log N)L^{-J}.
}
\tag{8.5}
\]
Thus
\[
J=1:\quad \mathcal B_1\ll N(\log\log N)/L
\]
is only boundary strength under the crude composite totient maximum, while
\[
\boxed{
J=2:\quad \mathcal B_2\ll N(\log\log N)/L^2=o(N/L).
}
\tag{8.6}
\]
The `loglog` is harmless compared with the spare full logarithm.

For a complete fixed descendant/tensor restoration costing `L^{C_*}`, choose fixed `J>C_*+1+A` to obtain `O(NL^{-A})` on that prescribed-factor component. This is possible because the additional conductor-prime windows may be assigned arbitrarily small but fixed positive exponents while leaving a positive-power residual cofactor.

No `mu(r)` or root-number sign is reused after (8.1).

**Classification:** proved component theorem conditional only on the cited Iwaniec theorem.

---

## 9. Why this does not cover the unrestricted composite conductor family

The deletion above depends essentially on **prescribed factor scales**.

For one free macroscopic conductor-prime factor, the range
\[
Q^{\beta+\varepsilon}\lesssim p_0\lesssim Q
\]
contains `asymp L` ordinary constant-ratio dyadic scales. The component estimate (8.4) has the same fixed-power size on each scale because `R^2S^2=Q^2`. Restoring those scales by triangle inequality consumes the prime-density logarithm.

Every additional prescribed conductor-prime factor behaves similarly: its `L^{-1}` in (5.3)--(5.4) comes from fixing its scale. Allowing its scale to range freely restores a logarithmic/harmonic integral and removes that gain.

This is the same structural phenomenon previously seen in fixed-`Omega` residual decompositions elsewhere in the project: a product of `J` primes in prescribed windows can have `L^{-J}` density, whereas a freely scaled fixed-`Omega=J` family has only the classical one-prime-density scale up to powers of `loglog`.

Moreover, on a fixed `Omega(r)=J` conductor sector,
\[
\mu(r)=(-1)^J
\]
is constant. Therefore the physical Möbius sign cannot repair the factor-scale restoration **within that sector**.

G695 does not rule out a genuinely joint cross-scale theorem which sums the conductor factors before positivity. It proves only that the present cellwise CRT + prime-large-sieve mechanism is not a full covering argument.

**Classification:** proved architecture limitation; no impossibility claim for new cross-scale technology.

---

## 10. Primitive-character sparsity gives no uniform logarithm

For odd squarefree `r`, the number of primitive characters is exactly
\[
\boxed{
\phi^*(r)=\prod_{p\mid r}(p-2),
}
\tag{10.1}
\]
so
\[
\boxed{
\frac{\phi^*(r)}{\phi(r)}
=
\prod_{p\mid r}\left(1-\frac1{p-1}\right).
}
\tag{10.2}
\]
This ratio can be very close to one. If every prime divisor satisfies `p>=z`, then
\[
1-\frac{\phi^*(r)}{\phi(r)}
\ll
\sum_{p\mid r}\frac1{p-1}
\ll
\frac{\omega(r)}z.
\tag{10.3}
\]
For example, on conductors whose prime factors all exceed `(log Q)^2`, the right side is `o(1)` uniformly because `omega(r)<=log Q/log 3`.

Thus restricting to primitive characters does **not** provide a uniform `L^{-delta}` factor on composite conductors. This agrees with the exact root-number/projector identity from G476: the full-conductor divisor-projector face has coefficient one and reconstructs the original reciprocal kernel.

**Classification:** proved exact local no-free-log lemma.

---

## 11. Vector-valued positive large sieves cannot exploit the signed outer phase

Let `v_{r,chi}` be any Hilbert-valued coefficient object. For unit complex numbers `z_{r,chi}`,
\[
\sum_{r,\chi}\|z_{r,\chi}v_{r,\chi}\|^2
=
\sum_{r,\chi}\|v_{r,\chi}\|^2.
\tag{11.1}
\]
The normalized root-number phase and `mu(r)` are exactly such unit multipliers on the primitive family.

Therefore a vector-valued large sieve is useful in G695 only because it retains the CRT **factor coordinates** long enough to exploit sparse prime moduli. Once the method has become a positive Hilbert norm, it is mathematically incapable of extracting additional cancellation from `mu(r)epsilon_r(chi)` itself.

A full solution of the positive-density composite sector must therefore retain cross-conductor interference before such a norm, or prove a genuinely centered mixed same-character estimate rather than a direct-sum large sieve.

**Classification:** proved norm-invariance guardrail.

---

## 12. Centered conductor projectors do not delete the full-conductor face

For squarefree primitive conductor `r`, the exact root-number projector has the divisor expansion
\[
K_r(A,B)
=
\sum_{dm=r}\frac1{\phi(m)}
 e_d(A\overline{mB}),
\tag{12.1}
\]
and after restoring the physical sign,
\[
\mu(r)K_r(A,B)
=
\sum_{dm=r}
\frac{\mu(d)\mu(m)}{\phi(m)}
 e_d(A\overline{mB}).
\tag{12.2}
\]
The `m=1,d=r` face is exactly
\[
\boxed{\mu(r)e_r(A\bar B)}.
\tag{12.3}
\]
Thus CRT/primitive centering is an exact reparametrization, not an attenuation theorem. Estimating the proper divisor faces positively and separately leaves (12.3) untouched.

This does not preclude cancellation of (12.3) against the centered proper faces in the full signed aggregate. It says that any such cancellation must be proved jointly; it is not supplied by projector algebra alone.

**Classification:** inherited exact identity, independently used as a guardrail.

---

## 13. Exact descendants and one-count restoration

The G695 component theorem is compatible with the hostile-certified corrected descendant ledger.

- Polynomially large conductor lifts are already power-small by Route194.
- The surviving lift quotient is polylogarithmic by Route206.
- Primitive and fixed-small proper quotient faces share the common-frequency geometry of Route249/G571.
- The complete numerator/coprimality descendant retains the exact `(t,c)` layers; G695 does not replace them by a single unproved gcd formula.
- On the designated giant conductor prime `p_0\asymp Q^{3/5}`, every fixed/polylog descendant factor is automatically smaller by a fixed power. Any exceptional overlap with the fixed target has only `O(1)` giant-prime possibilities and is power-negligible.
- Unit/gcd masks either remain inside the fixed `(s,chi_s)` coordinate or reduce support. They are not converted into arbitrary factorization-dependent weights inside Iwaniec's theorem.
- Family restoration may cost a fixed power of `L`; equation (8.5) is therefore stated for arbitrary fixed `J`, allowing that fixed budget to be absorbed on prescribed-factor components.

No descendant sign is used after the Cauchy step in §8.

**Classification:** compatibility audit / component-uniform structural statement.

---

## 14. Weakest remaining full theorem after G695

The unrestricted composite near-primitive wall is still
\[
\mathfrak G_{\rm comp}
=
\sum_{r\sim Q\atop r\ sf,\ composite}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi},
\tag{14.1}
\]
with all exact small quotient/numerator/coprimality descendants and localizers.

A sufficient new theorem is any true fixed logarithmic saving
\[
\boxed{
\mathfrak G_{\rm comp}
\ll
Q^2H L^{-\delta}
}
\tag{14.2}
\]
relative to the fully restored critical normalization, for some fixed `delta>0` exceeding the declared restoration margin. An arbitrary-log version is cleaner.

After G695, the theorem should preferably be viewed as one of the following equivalent strategic targets:

1. a **cross-factor-scale vector large sieve before positivity**, retaining the signed conductor/root-number phase rather than summing prescribed CRT cells by triangle inequality;
2. a **mixed same-character covariance theorem** coupling `H_chi` and the semiprime polynomial across squarefree composite primitive conductors;
3. a **centered common-frequency / large-prime-factor theorem** covering composite divisor conductors and the exact CRT weights jointly;
4. a direct signed conductor theorem exploiting cancellation across different `Omega(r)` sectors before the constant signs on each fixed-`Omega` layer are separated.

No current audited primary theorem proves (14.2).

---

## 15. Claim classification

| Claim | G695 status |
|---|---|
| strongest maintained M2 wall is near-primitive primitive conductor `r=Q^(1-o(1))` | **hostile-certified input** |
| polynomial conductor drops are power-small / lift tail polylog-compressible | **hostile-certified input** |
| grouping `H_chi P_chi` as an ordinary length-`HP` coefficient is legal | **REFUTED** |
| legal Iwaniec grouping is `P1_chi P2_chi`, length `U=P^2` | **proved interface lemma** |
| `p_0~Q^(3/5)` satisfies Iwaniec length condition on full M2 strip | **proved exact exponent ledger** |
| Iwaniec 2022 Theorem 2 applies to the semiprime coefficient after fixing complementary CRT character | **literature-dependent PASS** |
| scalar prime-modulus theorem extends coordinatewise to `(s,chi_s)` Hilbert family | **proved** |
| prescribed `J` conductor-prime factor cell has `#F_J<<Q/L^J` | **proved elementary upper bound** |
| `H` moment gains `L^-J` on that cell | **proved** |
| semiprime moment gains `L^-(J+2)` including physical prime norm | **proved / Iwaniec-dependent** |
| clean cubic cell gains `L^-(J+1)` | **proved** |
| physical `J=2` clean cell is `o(N/L)` | **proved component theorem** |
| arbitrary fixed log restoration can be beaten by sufficiently large fixed prescribed `J` | **proved component consequence** |
| prescribed-factor cells cover unrestricted composite conductors without scale loss | **NO** |
| primitive-character cardinality gives a uniform negative log | **NO; exact local no-go** |
| positive vector large sieve can exploit `mu(r)` / root-number unit phases after norming | **NO; exact norm invariance** |
| centered primitive projector removes full-conductor reciprocal face | **NO; coefficient-one face survives** |
| unrestricted composite near-primitive `L^-delta` theorem | **OPEN** |
| whole M2 deletion | **NO** |
| Goldbach | **OPEN** |

---

## 16. Provenance

Direct project inputs used:

- `tasks/G695.md`, SHA-256 `a371a779f2f4b90366324941dd0d04ee998637a031ad3d68349684c3e91b603a`.
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- Route194 hostile-certified repaired M2 conductor critical, SHA-256 `e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58`.
- Route206 hostile-certified polylog lift compression, SHA-256 `3c015cc956e009b8cb7852cc600ff182b1cf0b99812c08384e75121709f40fc1`.
- Route218 post-compression obstruction map, SHA-256 `2d7124e02209cf6ef2af2fe83d549b0efa7401f293310083c1a2066fcf942096`.
- Route249 hostile-certified repaired common-frequency small quotients, SHA-256 `11564b68aa26e732550cb61da477218d66d9da610653be02f657848afc59e099`.
- Route338 candidate logarithmic boundary refinement, SHA-256 `8e45694c560d88fc25146e122f0e2a5596952e086f192416886dc2f466bebb07`.
- G679, SHA-256 `db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3`.
- G476 root-number saturation, SHA-256 `0aeebf8e1ee2b0447fa538d9db5014a13d956ed43c46b71757e91a1325f45359`.

Positive primary source:

- Iwaniec 2022 prime-moduli large sieve PDF, SHA-256 `86c22dd08687effb6e458e45c33ef4220f3f02860575eb488d87be6db29a568b`.

No withdrawn/corrected theorem is used positively. No target average is introduced. No Lean/lake is used. No push is performed.

---

## Bottom line

Composite near-primitive conductors are not analytically featureless. If one **pins** a conductor prime factor above the physical prime length, exact CRT lets Iwaniec's prime-modulus theorem act on the grouped physical semiprime polynomial while the complementary primitive character is retained as a Hilbert coordinate. Every additional prescribed macroscopic conductor-prime window then contributes another genuine density logarithm. This proves real composite-conductor component deletions, and sufficiently factorized prescribed cells are arbitrary-log small.

But the gain is tied to prescribed factor scales. Restoring all possible factor scales consumes those logarithms, primitive-character sparsity is not uniformly small, and positive vector norms cannot see the signed Möbius/root-number phase. The positive-density unrestricted squarefree composite family therefore remains the strongest live part of the M2 logarithmic wall.

\[
\boxed{\textbf{No whole M2 deletion is proved. Goldbach remains OPEN.}}
\]
