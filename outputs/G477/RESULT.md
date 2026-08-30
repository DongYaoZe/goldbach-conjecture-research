# G477 RESULT — M2 pre-Cauchy diagonal/off-diagonal classification

Date: 2026-08-30  
Durable child: `goldbach-g477-260830`

## Verdict

**Exact centered-dispersion reduction + sharp no-free-lunch certificate for positive-moment architectures. No fixed-power M2 gain is proved. Goldbach remains OPEN.**

G477 expands the hostile-certified Route194 near-primitive M2 Gauss-character packet far enough to answer the requested diagonal question.

The answer is:

\[
\boxed{\text{the first self-diagonal is not an actual main term of the signed M2 block.}}
\]

It is also **not** the Route125 Poisson zero mode and **not** the principal-character term. It is created only after passing to a positive character/residue second moment. The principal character supplies a different, explicitly centered mean which is already fixed-power small by Route194/G448.

Nevertheless this positive-moment diagonal is a real obstruction for the proof architecture: if one separates by Cauchy/Hölder and then discards the centered off-diagonal correlation, the self-diagonal alone reproduces the exact critical physical scale

\[
\boxed{N^{1+o(1)}}.
\]

Thus there is no free fixed-power gain from “removing the diagonal.” To cross the Route194 wall one must prove a genuinely centered off-diagonal ratio-dispersion theorem, or retain the original signed joint Gauss phase by another method.

A crucial limitation is equally important: the self-diagonal is **not a lower bound for the true centered joint moment**. The off-diagonal terms enter with the principal-centering sign, and an exact uniform-ratio model cancels the entire centered moment despite a nonzero self-diagonal. Therefore G477 is an architecture no-go, not an impossibility theorem for the Route194 joint moment.

---

## 1. Route194 normalization

Work on a compact balanced residual-free M2 strip

\[
\frac47<\beta<\frac7{12}.
\]

The certified Route194 scales are

\[
Q=N^{1/2},
\qquad
H=N^{\beta-1/2+o(1)},
\qquad
P_1,P_2=N^{\beta/2+o(1)},
\]

and

\[
U:=P_1P_2=N^{\beta+o(1)}=QH.
\tag{477.1}
\]

The original Route125 material-frequency normalization is

\[
\boxed{H^{-1}}.
\tag{477.2}
\]

After the exact conductor repair of Route194, every polynomial conductor drop is already fixed-power negligible. Hence the only fixed-power critical family has primitive conductor

\[
r=QN^{-o(1)},
\]

including the primitive slice. G477 analyzes that slice first, because it already exposes the diagonal/off-diagonal architecture sharply.

Let `a_h`, `b_1(p)`, `b_2(p)` denote one legal separated smooth localizer. All coefficient norms and derivative costs below are understood with the inherited `N^{o(1)}` / polylogarithmic Route125 ledger.

For a prime modulus `q~Q` on the Route194 primitive-numerator layer `(Nh,q)=1` (hence in particular `(N,q)=1`), every nonprincipal character is primitive. Define

\[
H_\chi=\sum_{h\sim H}a_h\overline{\chi(h)},
\qquad
P_{i,\chi}=\sum_{p\sim P_i}b_i(p)\chi(p),
\tag{477.3}
\]

and

\[
Z_q(\chi)
:=
\tau_q(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}.
\tag{477.4}
\]

The primitive character contribution for this `q` is

\[
\frac1{q-1}\sum_{\chi\ne\chi_0}Z_q(\chi).
\tag{477.5}
\]

The outer Route194 factor `mu(q)` is `-1` on prime `q`; it plays no role in the positive moment below.

---

## 2. Keep the Gauss variable coupled: exact linear identity

Write

\[
\tau_q(\chi)=\sum_{x\in\mathbb F_q^\times}\chi(x)e_q(x).
\]

Then

\[
Z_q(\chi)
=
\sum_{x,h,p_1,p_2}
A(h,p_1,p_2)e_q(x)
\chi(xp_1p_2)\overline{\chi(Nh)},
\tag{477.6}
\]

where

\[
A(h,p_1,p_2):=a_hb_1(p_1)b_2(p_2).
\]

Define the coupled residue function on `t in F_q^*`

\[
\boxed{
C_q(t)
:=
\sum_{h,p_1,p_2}
A(h,p_1,p_2)
 e_q\!\left(tNh\overline{p_1p_2}\right).
}
\tag{477.7}
\]

Equivalently, before solving the Gauss variable,

\[
C_q(t)
=
\sum_{\substack{x,h,p_1,p_2\\xp_1p_2\equiv tNh\pmod q}}
A(h,p_1,p_2)e_q(x).
\tag{477.8}
\]

Thus `Z_q(chi)` is exactly the multiplicative Fourier transform of `C_q`:

\[
Z_q(\chi)
=
\sum_{t\in\mathbb F_q^\times}C_q(t)\chi(t).
\tag{477.9}
\]

Fourier inversion gives

\[
\boxed{
\frac1{q-1}\sum_{\chi\ne\chi_0}Z_q(\chi)
=C_q(1)-\overline C_q,
}
\tag{477.10}
\]

where

\[
\overline C_q
:=\frac1{q-1}\sum_{t\ne0}C_q(t).
\]

Since `Nh overline{p_1p_2}` is a unit modulo `q`, the elementary Ramanujan identity

\[
\sum_{t\ne0}e_q(tz)=-1
\qquad(z\ne0)
\]

gives the exact principal mean

\[
\boxed{
\overline C_q
=-\frac{T}{q-1},
\qquad
T:=\sum_{h,p_1,p_2}A(h,p_1,p_2).
}
\tag{477.11}
\]

This is the first important classification:

> **The primitive Route194 packet is already an exact centered fixed-residue discrepancy.**

The principal character is precisely the subtracted mean. It is not the later positive-moment self-diagonal.

---

## 3. The principal term is removable and fixed-power small

At power level

\[
|T|\ll HUN^{o(1)}.
\]

For one `q`, (477.11) has size at most

\[
\frac{HU}{Q}N^{o(1)}=H^2N^{o(1)}.
\]

Restoring the full `q~Q` family and then (477.2) gives

\[
H^{-1}\cdot Q\cdot H^2N^{o(1)}
=QH N^{o(1)}
=U N^{o(1)}
=N^{\beta+o(1)}.
\tag{477.12}
\]

Since `beta<7/12`, this is a large fixed-power saving.

This agrees with Route194/G448's general principal-conductor calculation.

Therefore:

\[
\boxed{\text{the principal character is not the M2 wall.}}
\]

Also, all `h` here are material nonzero Poisson frequencies. The Route125 `h=0` Poisson mode is a different object. The second-moment diagonal below must not be reclassified as a zero mode.

---

## 4. Exact coupled second moment before separate Cauchy

Now form the primitive positive moment

\[
\mathcal M_q
:=
\sum_{\chi\ne\chi_0}|Z_q(\chi)|^2.
\tag{477.13}
\]

Do **not** replace the Gauss factor by `sqrt(q)` first. Expanding (477.6) gives two Gauss variables `x_1,x_2` and two full M2 tuples. Character orthogonality yields

\[
\begin{aligned}
\mathcal M_q
={}&
\sum_{\substack{x_1,x_2\\h_1,h_2\\p_1,p_2,r_1,r_2}}
A(h_1,p_1,p_2)\overline{A(h_2,r_1,r_2)}
 e_q(x_1-x_2)\\
&\times
\left[
(q-1)
\mathbf 1_{
 x_1p_1p_2h_2\equiv
 x_2r_1r_2h_1\ (q)}
-1
\right].
\end{aligned}
\tag{477.14}
\]

The fixed target `N` has canceled **exactly** from the positive moment.

This is a major no-free-lunch warning:

\[
\boxed{
\text{passing to the positive primitive moment erases the fixed-target phase }N.
}
\tag{477.15}
\]

Any cancellation depending on the adversarial target can only survive if one stays before this positive-moment reduction or proves a stronger joint theorem.

---

## 5. Sum the coupled Gauss variables exactly

For a fixed pair of arithmetic tuples, put

\[
c
\equiv
r_1r_2h_1\overline{p_1p_2h_2}\pmod q.
\]

The congruence in (477.14) is `x_1=cx_2`. Therefore

\[
\sum_{x_2\ne0}e_q((c-1)x_2)
=
\begin{cases}
q-1,&c=1,\\
-1,&c\ne1.
\end{cases}
\]

The `-1` principal subtraction in (477.14) contributes one further exact unit-group Gauss product. The complete arithmetic-pair kernel is therefore

\[
\boxed{
q\left[
(q-1)
\mathbf 1_{h_1r_1r_2\equiv h_2p_1p_2\ (q)}
-1
\right].
}
\tag{477.16}
\]

Thus

\[
\boxed{
\mathcal M_q
=q\left[(q-1)D_q-|T|^2\right],
}
\tag{477.17}
\]

with

\[
D_q
:=
\sum_{\substack{h_1,h_2,p_1,p_2,r_1,r_2\\
 h_1r_1r_2\equiv h_2p_1p_2\ (q)}}
A(h_1,p_1,p_2)\overline{A(h_2,r_1,r_2)}.
\tag{477.18}
\]

This is the requested first exact diagonal/off-diagonal classification before separate Cauchy.

---

## 6. Equivalent centered variance identity

Parseval applied to (477.9) gives

\[
\boxed{
\mathcal M_q
=(q-1)
\sum_{t\ne0}
|C_q(t)-\overline C_q|^2.
}
\tag{477.19}
\]

Combining (477.17) and (477.19), define

\[
\mathcal V_q
:=
\sum_{t\ne0}|C_q(t)-\overline C_q|^2.
\]

Then exactly

\[
\boxed{
\mathcal V_q
=q\left(D_q-\frac{|T|^2}{q-1}\right).
}
\tag{477.20}
\]

This is the clean centered dispersion identity sought in the task.

The subtraction

\[
\frac{|T|^2}{q-1}
\]

is the uniform residue-class baseline. It is the principal-character centering, not the self-diagonal.

---

## 7. First full-congruence diagonal and off-diagonal shifts

The full congruence in (477.18) is equivalent to

\[
\boxed{
 h_1r_1r_2-h_2p_1p_2=kq.
}
\tag{477.21}
\]

Because

\[
h_i\asymp H,
\qquad
p_1p_2,r_1r_2\asymp U=QH,
\]

we have

\[
\boxed{|k|\ll H^2N^{o(1)}.}
\tag{477.22}
\]

### 7.1 `k=0`: true integer equality

The integer diagonal is

\[
h_1r_1r_2=h_2p_1p_2.
\tag{477.23}
\]

Throughout M2,

\[
H\ll P_i
\]

by a fixed power. Hence none of the large M2 primes can divide either `h_i`. Unique factorization forces

\[
\boxed{h_1=h_2,\qquad r_1r_2=p_1p_2.}
\tag{477.24}
\]

If the two prime boxes are disjoint/oriented, this is literally

\[
r_1=p_1,\qquad r_2=p_2.
\]

If they overlap, the only additional possibility is the permutation

\[
r_1=p_2,\qquad r_2=p_1.
\]

The square `p_1=p_2` atom is excluded by the primitive squarefree M2 anatomy; if temporarily inserted in a factorized localizer it is a separately subtractable lower-dimensional diagonal, as already audited in Route194/G446.

Thus there is no hidden large family of `k=0` factorizations.

### 7.2 `k != 0`: shifted off-diagonal

The genuine off-diagonal is

\[
\boxed{
 h_1r_1r_2-h_2p_1p_2=kq,
\qquad
0<|k|\ll H^2N^{o(1)}.
}
\tag{477.25}
\]

This is a six arithmetic-variable product-difference family with a short shift parameter `k`. The fixed target `N` is absent.

No theorem used in G477 gives a fixed-power saving for the centered aggregate of (477.25) after subtracting the uniform baseline in (477.20).

---

## 8. What exactly is the “diagonal”?

The task asks whether the diagonal is a main term, removable zero/principal term, or positive-moment artifact. The exact answer is:

### Not an actual main term of the original signed block

The original linear Route194 packet contains one tuple `(h,p_1,p_2)` and one Gauss/character phase. There is no pair `(h_1,p_1,p_2),(h_2,r_1,r_2)` until one forms (477.13).

So (477.23) does not exist as a distinguished component of the original signed linear expression.

### Not the Poisson zero mode

M2 is being analyzed on the material nonzero frequency family `h~H`. The `h=0` Route125 zero mode is separate and already belongs to the earlier zero/principal ledger.

### Not the principal character

The principal character is exactly the mean (477.11), whose physical contribution is (477.12), power-saving.

### Yes: a positive-moment artifact

The self/permutation diagonal is created when the exact joint phase is replaced by a positive second moment. It is therefore a **positive-moment artifact** in the literal structural sense.

However it is not harmless: once the off-diagonal signs in (477.16) are discarded, that artifact is exactly critical.

---

## 9. Critical self-diagonal power ledger

Let

\[
\mathcal L
:=
\sum_{h,p_1,p_2}|A(h,p_1,p_2)|^2.
\]

At fixed-power scale

\[
\mathcal L=HU\,N^{o(1)}.
\tag{477.26}
\]

Using `U=QH`,

\[
\boxed{\mathcal L=QH^2N^{o(1)}.}
\tag{477.27}
\]

For prime `q`, the self/permutation diagonal in (477.14)--(477.17) has coefficient `q(q-2)` and therefore contributes at scale

\[
\boxed{
\mathcal M_{q,\mathrm{self}}
\asymp Q^2\mathcal L
=Q^3H^2N^{o(1)}.
}
\tag{477.28}
\]

Now apply the standard positive-moment step to the linear primitive average:

\[
\left|
\frac1{q-1}\sum_{\chi\ne\chi_0}Z_q(\chi)
\right|
\le
(q-1)^{-1/2}\mathcal M_q^{1/2}.
\tag{477.29}
\]

If one has discarded the centered off-diagonal cancellation, (477.28) gives exactly

\[
\boxed{QH\,N^{o(1)}}
\tag{477.30}
\]

per modulus.

Restoring `Q` moduli and then `H^{-1}` gives

\[
H^{-1}\cdot Q\cdot QH
=
\boxed{Q^2=N}.
\tag{477.31}
\]

This is precisely the Route194 critical wall.

Therefore:

\[
\boxed{
\text{any proof that takes this positive moment and then pays the self-diagonal nonnegatively has no fixed-power room.}
}
\tag{477.32}
\]

This is the sharp no-free-lunch certificate obtained by G477.

The same conclusion survives all inherited polylogarithmic smooth/frequency factors; Route194/G450 already records that the physical logarithmic lift consumes the standard prime-density logarithm, leaving only `N^{1+o(1)}` rather than `o(N/log N)`.

---

## 10. The diagonal is not a lower bound for the true centered moment

One must not overstate (477.28).

Equation (477.20) contains

\[
D_q-\frac{|T|^2}{q-1}.
\]

The self-pairs form only part of `D_q`. The off-diagonal collisions can interact with the principal baseline.

Indeed there is an exact algebraic counterexample: put one equal-weight atom in every nonzero ratio class modulo `q`. Then

\[
D_q=q-1,
\qquad
T=q-1,
\]

and

\[
D_q-\frac{|T|^2}{q-1}=0,
\]

even though the self-diagonal is nonzero.

The task-local checker verifies this exactly.

Thus

\[
\boxed{
\mathcal M_{q,\mathrm{self}}
\text{ is not a lower bound for }\mathcal M_q.
}
\tag{477.33}
\]

Consequently G477 does **not** prove that the Route194 joint moment is intrinsically of size `Q^2H`. A genuinely centered off-diagonal theorem could still save a fixed power.

This distinction is essential: the result is a no-free-lunch theorem for a proof architecture, not an impossibility theorem for M2 cancellation.

---

## 11. Why the off-diagonal baseline is large

For flat positive weights, the raw number/mass of M2 tuples is at power scale

\[
L\asymp HU=QH^2.
\]

There are `q-1~Q` ratio classes, so the uniform collision baseline has scale

\[
\frac{L^2}{Q}
\asymp QH^4.
\tag{477.34}
\]

The self-pair count is only

\[
L\asymp QH^2.
\tag{477.35}
\]

Thus the uniform off-diagonal main density is larger than the self-diagonal by a factor `H^2`.

The principal centering in (477.20) is already responsible for canceling this huge uniform background. Reaching the ordinary critical variance corresponds heuristically to a Poisson-size residual of order the self-diagonal.

A fixed-power gain beyond Route194 would require **subcritical centered variance**, not merely recognition of the uniform main term.

This is why “subtract the principal term” is not a new solution: that subtraction is already exact in (477.20).

---

## 12. General squarefree primitive modulus

The prime-modulus slice gives the cleanest identity, but the structure is not special to primes.

For a squarefree modulus `q`, define the primitive-character kernel on units

\[
\Phi_q(c)
:=
\sum_{\chi\bmod q}^{*}\chi(c).
\]

By Möbius inversion from ordinary character orthogonality,

\[
\boxed{
\Phi_q(c)
=
\sum_{\substack{d\mid q\\c\equiv1\ (d)}}
\mu(q/d)\phi(d).
}
\tag{477.36}
\]

For primitive `chi`, `|tau_q(chi)|^2=q`. Hence after the exact Gauss variable is retained and then summed,

\[
\boxed{
\mathcal M_q^{*}
=q
\sum_{y_1,y_2}
A(y_1)\overline{A(y_2)}
\Phi_q\!\left(
\frac{u_1h_2}{u_2h_1}
\right),
}
\tag{477.37}
\]

where `u_i` denotes the corresponding semiprime product.

The `d=q` term is the full congruence

\[
h_1u_2\equiv h_2u_1\pmod q,
\]

while the proper divisors `d<q` are inclusion-exclusion centering terms imposed by primitive projection.

Thus the prime formula (477.16) is the special case

\[
\Phi_q(c)=(q-1)1_{c=1}-1.
\]

No new physical main term appears at composite squarefree `q`.

---

## 13. Near-primitive conductor lifts

Route194/G448 proves every polynomial lift quotient `s=q/r>=Q^delta` is already fixed-power small. The live family has

\[
r=QN^{-o(1)},
\qquad s=N^{o(1)}.
\]

For fixed `s`, the exact conductor decomposition contributes the unit twist `chi^*(s)` and the coprimality exclusions `(h p_1p_2,s)=1`. In a positive second moment the unit twist disappears, while the exclusions only restrict the tuple family.

Therefore the same primitive-conductor collision kernel (477.36)--(477.37) survives at fixed-power scale, now modulo `r~Q`.

So the G477 no-free-lunch certificate applies to the whole **near-primitive** Route194 wall up to subpower bookkeeping. Polynomially imprimitive conductors remain easier and are not reopened.

---

## 14. A sufficient centered-dispersion theorem

G477 does not prove a fixed gain, but it produces an explicit theorem target strictly before separate Cauchy.

On prime moduli define the centered variance from (477.20):

\[
\mathcal V_q
=
q\left(D_q-\frac{|T|^2}{q-1}\right).
\]

The standard critical scale after summing `q~Q` is

\[
\sum_{q\sim Q}\mathcal V_q
\asymp Q^3H^2N^{o(1)}
\tag{477.38}
\]

at the level delivered by ordinary character-energy arguments.

A sufficient new theorem is: for some fixed `eta>0`, uniformly on every compact M2 strip and every legal separated Route125 localizer,

\[
\boxed{
\sum_{q\sim Q}^{\rm prime}
\mathcal V_q
\ll
Q^3H^2N^{-2\eta}.
}
\tag{477.39}
\]

Then

\[
\begin{aligned}
H^{-1}\sum_{q\sim Q}|C_q(1)-\overline C_q|
&\le
H^{-1}Q^{1/2}
\left(\sum_q\mathcal V_q\right)^{1/2}\\
&\ll
H^{-1}Q^{1/2}
Q^{3/2}H N^{-\eta}\\
&=
Q^2N^{-\eta}
=
\boxed{N^{1-\eta}}.
\end{aligned}
\tag{477.40}
\]

This is more than enough for `o(N/log N)`.

Equivalently, in primitive-character language it suffices to prove

\[
\boxed{
\sum_{q\sim Q}\mathcal M_q^{*}
\ll
Q^4H^2N^{-2\eta}
}
\tag{477.41}
\]

for the near-primitive packet, while retaining the exact primitive-centering kernel rather than bounding its diagonal and off-diagonal separately by absolute values.

For the full Route194 family one needs the analogous conductor-uniform statement for `r=QN^{-o(1)}` and subpower lifts.

---

## 15. Exact form of the new off-diagonal target

Using (477.21), the new theorem is a centered short-shift product-difference estimate. Schematically one must control

\[
\sum_{q\sim Q}
q
\sum_{\substack{h_1,h_2,p_1,p_2,r_1,r_2\\
 h_1r_1r_2-h_2p_1p_2=kq}}
A_1\overline{A_2}
\]

for

\[
|k|\ll H^2,
\]

after subtracting the exact uniform/principal baseline.

The crucial features are:

1. both semiprime factors stay present;
2. the short frequency variables `h_1,h_2` stay present;
3. the modulus is `Q=N^{1/2}`;
4. the shift range is only `H^2=N^{2\beta-1+o(1)}`;
5. the fixed target `N` has disappeared after the positive moment;
6. the estimate must be genuinely centered.

No current certified theorem invoked by G477 gives the fixed power demanded by (477.39).

---

## 16. Sharp no-free-lunch statement

### G477 positive-moment no-free-lunch lemma

On the hostile-certified Route194 near-primitive M2 packet, suppose a proof:

1. expands the exact Gauss-character expression;
2. passes to a nonnegative primitive character/residue second moment;
3. separates the fixed residue from the full residue/character family by Cauchy or Hölder; and
4. does **not** prove a signed/centered cancellation between the full-congruence collision term and the principal/inclusion-exclusion off-diagonal terms.

Then the identity/permutation self-diagonal has fixed-power size (477.28), and after the exact character-family, modulus-family, and `H^{-1}` restorations the resulting bound is at best

\[
\boxed{N^{1+o(1)}}.
\tag{477.42}
\]

Therefore no fixed-power M2 deletion follows from that architecture.

This includes the ordinary maneuver “identify the diagonal, call it a main term, and subtract the principal character”: the principal subtraction has already happened before (477.20), and the diagonal is a different object.

### Scope guardrail

The lemma does **not** assert a lower bound for the true signed Route194 moment or for the exact centered variance. A new centered dispersion estimate such as (477.39), a mixed prime-prime/frequency large-values theorem, or direct cancellation in the original linear Gauss-character moment could still succeed.

---

## 17. Exact checker

`outputs/G477/coupled_gauss_check.py` independently verifies on small prime moduli:

1. the exact character/Gauss expansion;
2. the centered linear identity (477.10);
3. Parseval (477.19);
4. the collision formula (477.17);
5. the fully coupled Gauss kernel (477.16);
6. the `k=0` unique-factorization diagonal on disjoint prime boxes with `H<P_i`;
7. an exact uniform-ratio example where the centered moment vanishes despite a nonzero self-diagonal;
8. the fixed-power identity `U=QH` and the resulting critical `H^{-1} * Q moduli -> Q^2=N` ledger.

Final output before freeze:

```text
G477 coupled Gauss/centering checks: PASS
prime-modulus primitive linear identity: PASS
primitive second moment = centered residue variance: PASS
Gauss-coupled kernel q[(q-1)1_collision-1]: PASS
integer k=0 diagonal classification: PASS, solutions= 16
uniform-ratio cancellation shows self-diagonal is not a lower bound: PASS
critical self-diagonal power ledger H^-1 * Q moduli -> Q^2=N: PASS
```

These finite calculations check algebra only. They are not evidence for binary Goldbach.

---

## 18. Provenance and claim status

Project sources used:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G477.md`;
- Route125 for the log-lift/Poisson normalization and `H^{-1}` restoration;
- Route162 for the primitive squarefree M2 anatomy;
- Route194 for the hostile-certified repaired conductor-critical target;
- G446 for the exact conductor repair and the warning against an illegal all-character large sieve;
- G448 for the exact near-primitive conductor localization and principal-character bound;
- G450 for the separate-moment no-free-lunch map and its scope guardrails.

The character orthogonality, prime-modulus centered identity, coupled Gauss kernel, integer diagonal classification, and sufficient centered-dispersion target are derived directly in G477 rather than imported as a black box.

Claim classifications:

| Statement | Status |
|---|---|
| exact primitive prime-modulus centered linear identity | **proved_lemma** |
| principal character is the centered mean and power-small | **proved from identity + inherited Route194 normalization** |
| exact coupled Gauss second-moment kernel | **proved_lemma** |
| fixed target `N` cancels from the positive collision moment | **proved_lemma** |
| `k=0` diagonal is identity/permutation only | **proved_lemma on legal M2 scale separation** |
| diagonal is an actual main term of original signed M2 | **refuted** |
| diagonal is Route125 Poisson zero mode | **refuted** |
| diagonal is principal-character term | **refuted** |
| diagonal is created by positive moment | **proved structural classification** |
| self-diagonal gives exact critical power if off-diagonal centering is discarded | **proved_lemma / no-free-lunch architecture certificate** |
| self-diagonal lower-bounds true centered moment | **refuted in general by exact algebraic example** |
| fixed-power centered dispersion gain | **OPEN; not proved here** |
| M2 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

---

## Parent-facing reusable statement

> **G477 pre-Cauchy M2 dispersion lemma.**  
> On the Route194 near-primitive balanced M2 packet, the primitive prime-modulus character sum is exactly the centered fixed residue `C_q(1)-mean C_q`. Keeping the Gauss variable coupled and expanding the first positive moment gives the exact kernel
> \[
> q\left((q-1)1_{h_1r_1r_2\equiv h_2p_1p_2\,(q)}-1\right).
> \]
> The full congruence is
> \[
> h_1r_1r_2-h_2p_1p_2=kq,
> \qquad |k|\ll H^2,
> \]
> and `k=0` forces only the identity/permutation semiprime diagonal. This diagonal is neither a physical main term nor a Poisson/principal term; it is created by the positive moment. If the centered off-diagonal correlation is then discarded, the self-diagonal reproduces the exact Route194 critical scale `N^{1+o(1)}` after all family and `H^{-1}` restorations. But it is not a lower bound for the true centered moment. A fixed-power M2 gain therefore requires a genuinely centered ratio-dispersion theorem, e.g. (477.39), or a direct joint Gauss theorem before positive separation.

## Goldbach

**OPEN.** G477 identifies the first exact M2 diagonal/off-diagonal structure and narrows the next theorem target. It does not delete M2 and does not prove Goldbach.
