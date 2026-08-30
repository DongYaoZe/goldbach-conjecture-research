# G514 RESULT — M1 primitive Gauss wall reduces to a signed fixed-determinant incidence

Date: 2026-08-31  
Durable child: `goldbach-g514-260830`

## Verdict

**Positive structural reduction / no fixed-power closure.** G514 does **not** prove the requested `K^{-eta}` gain, delete M1, or prove Goldbach. It does establish two new usable facts:

1. every fixed-order primitive-character sector is fixed-power negligible; and
2. a second Poisson transform in the smooth material frequency `h`, with the exact `(h,q)=1` inclusion-exclusion and the already-deleted `t_2|h` resonance handled legally, reaches the repaired raw critical scale `Q^2H` **without** using the low-conductor positive variance `E_<K`. The surviving signed problem becomes an exact fixed-target determinant surface
   \[
   \boxed{ab-qr=N}
   \]
   with complementary lengths
   \[
   \boxed{a\asymp Q/K,\qquad b\asymp QK,\qquad q\asymp Q,\qquad |r|\ll Q.}
   \]

Thus the missing `K^{-eta}` is a genuine signed/structured determinant-cancellation theorem, not a free consequence of root-number orthogonality, direct Möbius signs, BDH, or current Kuznetsov/Kloosterman technology.

**Goldbach remains OPEN.**

---

## 1. Certified starting point

On a strict M1 nonresonant cell,
\[
Q=N^{1/2},\qquad M=PT_1T_2=N^\beta,\qquad
H=M/Q=N^{\beta-1/2},
\qquad \frac47<\beta<\frac7{12},
\]
and
\[
K=H/T_2=PT_1/Q,\qquad X:=PT_1=QK,\qquad Y:=HT_2,\qquad XY=QH^2.
\tag{514.1}
\]

G496 repairs the old centered-covariance proof by retaining the low conductor energy `E_<K`. G497 independently shows that exact imprimitive Gauss factorization cancels the lift Möbius sign, so the hard character sector is the primitive full-conductor moment
\[
\boxed{
\mathfrak G_{\rm prim}^{nr}
=\sum_{q\asymp Q}^{sf}\frac{\mu(q)}{\phi(q)}
\sum_{\psi\bmod q}^{*}
\tau_q(\psi)\overline{\psi(N)}
P_\psi T_{1,\psi}\,\mathcal C_{q,\psi}^{nr}.
}
\tag{514.2}
\]

The raw critical scale is
\[
\boxed{Q^2H};
\tag{514.3}
\]
a bound `Q^2H K^{-eta}` on fixed-power `K` would be enough to cross the repaired critical wall before the unchanged `H^{-1}` Route125 normalization.

---

## 2. Primitive Gauss orthogonality is an exact reassembly, not a saving

For squarefree `q` and units `A,B mod q`,
\[
\boxed{
\frac{\mu(q)}{\phi(q)}
\sum_{\psi\bmod q}^{*}
\tau_q(\psi)\overline{\psi(A)}\psi(B)
=
\sum_{de=q}
\frac{\mu(d)\mu(e)}{\phi(e)}
 e_d\!\left(A\overline{eB}\right).
}
\tag{514.4}
\]

Apply this pointwise with
\[
A=Nh,\qquad B=pt_1t_2.
\]
Because the identity is pointwise, it preserves the nonresonant selector `t_2\nmid h` exactly.

The top divisor face `e=1,d=q` is
\[
\boxed{
\mu(q)e_q(Nh\overline{pt_1t_2}),
}
\tag{514.5}
\]
which is the original physical signed M1 reciprocal kernel with coefficient one.

Therefore primitive root-number averaging, the finite functional equation, or primitive-character orthogonality cannot by themselves supply the missing power. They are an invertible coordinate change unless cancellation is retained **jointly across the projector faces**.

`outputs/G514/checker.py` verifies (514.4) on 150 unit-pairs over squarefree composite moduli `15,21,35,55,65,77`; the maximum numerical error is below `9.2e-15`.

### Prime-q hostile guardrail

If `q=p` is prime, `mu(p)=-1` is constant and
\[
\boxed{
\frac{\mu(p)}{p-1}
\sum_{\psi\ne\psi_0}
\tau_p(\psi)\overline{\psi(A)}\psi(B)
=-e_p(A\bar B)-\frac1{p-1}.
}
\tag{514.6}
\]
The correction is power-small. Hence a fixed-power argument whose only alleged cancellation source is variation of `mu(q)` cannot explain the primitive prime-modulus subfamily.

This does **not** assert that the prime-q physical sum is large; it only rules out “Möbius sign randomness by itself” as the proof mechanism.

---

## 3. New positive deletion: all bounded-order primitive characters are harmless

Fix an integer `J>=2`. For squarefree q,
\[
\#\{\psi\bmod q:\ \psi\text{ primitive},\ \psi^J=1\}
\le J^{\omega(q)}=N^{o(1)}.
\]
Using `|tau_q(psi)|=q^{1/2}`, the trivial polynomial lengths, and `XY=QH^2`,
\[
\boxed{
\mathfrak G_{\psi^J=1}
\ll Q^{3/2}H^2N^{o(1)}.
}
\tag{514.7}
\]
Relative to (514.3),
\[
\frac{Q^{3/2}H^2}{Q^2H}
=\frac{H}{Q^{1/2}}
=N^{\beta-3/4}
\le N^{-1/6+o(1)}.
\tag{514.8}
\]
After `H^{-1}` restoration the entire bounded-order sector is at most
\[
N^{\beta+1/4+o(1)}\le N^{5/6+o(1)}.
\]

So real, quadratic, and every other **fixed-order** primitive character family can be deleted with a fixed power. The critical mass, if present, is necessarily carried by high-order complex primitive characters.

This is a component deletion, not a whole-M1 theorem.

---

## 4. New critical-scale bypass: Poisson the material h-family before positive moments

The h-variable is the smooth Route125 material Poisson frequency. G493 separately certifies the legality of a second Poisson step after the standard tensor/Mellin separation. G514 applies the same operation to M1, but keeps the arithmetic selectors exact.

Route197/G460 already deletes the exact resonance `t_2|h`, so add that resonance back, transform the full smooth h-family, and subtract the certified small resonance afterward.

The primitive numerator condition contributes
\[
1_{(h,q)=1}
=
\sum_{g\mid(h,q)}\mu(g).
\tag{514.9}
\]
Since q is squarefree, write
\[
q=gd,\qquad h=gk.
\]
The outer sign and the inclusion-exclusion sign cancel on g:
\[
\mu(q)\mu(g)=\mu(d),
\]
and the reciprocal phase descends exactly to
\[
e_d(Nk\overline{pt_1t_2}).
\tag{514.10}
\]

Poisson in k gives, for one separated smooth localizer. With the standard convention `\widehat W(\xi)=\int W(x)e(-x\xi)\,dx`, define the reflected transform `\widehat W^{\sharp}(\xi):=\widehat W(-\xi)`. Then
\[
\boxed{
\sum_k W\!\left(\frac{k}{H/g}\right)e_d(Nk\bar u)
=
\frac Hg
\sum_{\ell\equiv N\bar u\ (d)}
\widehat W^{\sharp}\!\left(\frac{H\ell}{gd}\right),
\qquad u=pt_1t_2.
}
\tag{514.11}
\]
Rapid decay restricts
\[
|\ell|\ll \frac QH N^\varepsilon=:LN^\varepsilon,
\tag{514.12}
\]
independently of g, and the congruence is exactly
\[
\boxed{d\mid \ell u-N.}
\tag{514.13}
\]

For nonzero `ell u-N`, fixed `(g,ell,u)` therefore admits only `N^{o(1)}` divisors `d\asymp Q/g`. The zero case `ell u=N` forces the structured three-prime `u` to divide the fixed target N and is power-small.

A dyadic `g\asymp G` block is bounded absolutely by
\[
G\cdot\frac HG\cdot\frac QH\cdot M\,N^{o(1)}
=\boxed{Q^2H N^{o(1)}}.
\tag{514.14}
\]
Summing logarithmically many g-blocks preserves the same N-power.

### Consequence

Equation (514.14) reaches the repaired critical power scale **directly from the physical signed packet**, without first proving the G496 low-conductor variance estimate `E_<K<<QX`.

Hence `E_<K` is a real obstruction to the centered-character proof architecture, but it is **not a logically necessary prerequisite merely for reaching critical power**. The second-Poisson/divisor-switching coordinate bypasses it at exponent level.

This still does not pay the Route125 logarithmic budget and gives no `K^{-eta}`. It is a critical reduction, not a deletion.

---

## 5. The primitive wall becomes a fixed-determinant problem

On the principal gcd block `g=1`, condition (514.13) is
\[
q\mid \ell pt_1t_2-N.
\]
Set
\[
a:=\ell t_2,\qquad b:=pt_1,\qquad
r:=\frac{ab-N}{q}.
\]
Then
\[
\boxed{ab-qr=N.}
\tag{514.15}
\]

The M1 scale identities turn into
\[
\ell\asymp Q/H,\qquad T_2=H/K,\qquad PT_1=QK,
\]
so
\[
\boxed{
a\asymp Q/K,\qquad
b\asymp QK,\qquad
q\asymp Q,\qquad
r\ll Q.
}
\tag{514.16}
\]
In particular,
\[
\boxed{(Q/K)(QK)=Q^2=N.}
\tag{514.17}
\]
Thus `K` is exactly the aspect ratio of the complementary first-row lengths on the determinant-N surface.

The full gcd expansion has the same first row, while
\[
d\asymp Q/g,\qquad r\ll Qg,
\]
so the descended sectors are determinant-N rectangles with reciprocal second-row aspect ratios.

`checker.py` verifies 108 finite congruence-to-determinant instances and all rational exponent identities.

---

## 6. Sharpened theorem target

After compressing the divisor-bounded representations `a=ell t_2` and `b=pt_1`, while retaining the actual convolution weights, the main `g=1` target is schematically
\[
\boxed{
\mathfrak D_K(N)
=
H\sum_{ab-qr=N}
\alpha_a\beta_b\mu(q)W(a,b,q,r),
}
\tag{514.18}
\]
where
\[
a\asymp Q/K,\qquad b\asymp QK,\qquad q\asymp Q,\qquad |r|\ll Q.
\]
The exact `r=0` face is the already-counted equation `ab=N` and is power-small by the fixed-target divisor ledger. For `r\ne0`, split into dyadic blocks `|r|\asymp R` with `1\le R\ll Q`; the desired theorem must be uniform in `R` rather than assuming `R\asymp Q`.

Here:

- `alpha_a` is the exact short-dual/prime convolution from `(ell,t_2)`;
- `beta_b` is the exact two-prime convolution from `(p,t_1)`;
- `mu(q)` remains inside the determinant sum;
- N is fixed adversarially;
- the Route125 smooth localizers and gcd-descended variants must be uniform.

A sufficient new theorem on a fixed-power cell is
\[
\boxed{
\mathfrak D_K(N)\ll Q^2H K^{-\eta}N^{o(1)}
}
\tag{514.19}
\]
for some fixed `eta>0`. On subpower K, the analogue must provide enough arbitrary logarithmic saving to cover the physical log restoration.

This is equivalent in difficulty to the desired joint primitive-Gauss cancellation, but it exposes the missing geometry more concretely: **complementary-length signed mixing on a large fixed-determinant surface.**

---

## 7. Literature/interface audit

Three primary papers were independently preserved under `outputs/G514/sources/`.

### Harper — general-sequence BDH

Adam J. Harper, *Simple Barban--Davenport--Halberstam type asymptotics for general sequences*, JLMS 112 (2025), e70293, DOI `10.1112/jlms.70293`.

Theorem 1 assumes a Progressions Condition, Non-concentration On Multiples, and Hereditarily Sparse control for one fixed sequence, and its variance has the natural diagonal main scale. It does not supply a selected-residue `N mod q`, `mu(q)`-signed gain below that scale. Applying Cauchy to select the adversarial target is again critical. No `K^{-eta}` follows.

### Blomer--Risager--Shparlinski — varying-modulus complete Kloosterman sums

Valentin Blomer, Morten S. Risager, Igor E. Shparlinski, *Triple sums of Kloosterman sums and the discrepancy of modular inverses*, JLMS 112 (2025), DOI `10.1112/jlms.70291` / arXiv:2411.17823.

Their Theorem 1.1 gives
\[
\mathcal K(M_1,M_2;X)
\ll
\big(M_1M_2X+(M_1M_2)^{2/3}X^{7/6}\big)(M_1M_2X)^{o(1)}
\tag{514.20}
\]
for an average of **complete Kloosterman sums** and explicitly identifies the first term with square-root cancellation in the modulus sum.

The G514 determinant component is not that theorem: it carries the nonsmooth modulus weight `mu(q)` and structured anisotropic entry coefficients. Completing the determinant incidence produces the same full coefficient/dual-array obstruction already found in G497. The theorem does not accept that array as a literal input.

### Dhanda--Haynes--Prasala — fixed determinant counting

Kavita Dhanda, Alan Haynes, Silmi Prasala, *Counting 2 x 2 matrices with fixed determinant and bounded coefficients*, Math. Proc. Camb. Phil. Soc. 181 (2026), 743--750, DOI `10.1017/S0305004126101881`.

Their Theorem 1 gives an unweighted isotropic determinant-counting asymptotic significant down to `X=n^(1/2+delta)`. Their Theorem 2 proves that at the exact critical scale `X=n^(1/2)`, prime and prime-square determinants have a different arithmetic main term from the large-box formula.

This is a strong guardrail against assuming automatic spectral mixing at `sqrt(N)`. The theorem is unweighted and isotropic, whereas G514 needs anisotropic `Q/K x QK` support, prime convolutions, and the signed `mu(q)` component. Enlarging to the isotropic box `X=QK` loses K-powers rather than giving (514.19).

### Kuznetsov / modern bilinear Kloosterman results

The current Blomer--Pascadi/Pascadi and related results audited in G497/G423 remain a kernel mismatch after G514's transform. Completing the signed reciprocal/determinant entry introduces a full Möbius Fourier coefficient, and Cauchy/Parseval returns the critical energy. No source-legal fixed-positive `K` gain was found.

---

## 8. Mechanism verdict table

| Proposed mechanism | Result |
|---|---|
| direct `mu(q)` cancellation | **no standalone gain**; prime q has constant sign |
| primitive root-number orthogonality | **exact reassembly**; physical hard face survives |
| functional equation / unitary root-number transform | **no positive L2 gain by itself** |
| fixed-order primitive characters | **power-negligible component, proved** |
| separate positive moments | **not used; critical and task-forbidden as a sign-destroying step** |
| h-Poisson before Hölder | **positive: direct critical-scale bypass + determinant coordinate** |
| divisor switching | **critical only; no K-power** |
| generic BDH | **diagonal/critical, wrong target quantifier** |
| varying-modulus complete Kloosterman theorem | **wrong coefficient/completion interface** |
| unweighted determinant lattice counting | **wrong component/aspect ratio; critical scale arithmetically non-generic** |
| joint high-order primitive/determinant cancellation | **OPEN; minimal successor theorem** |

---

## 9. Parent-facing conclusion

G514 sharpens Route207/G497 as follows.

The full-conductor primitive Gauss sector has no free root-number saving: its primitive projector literally contains the original M1 reciprocal packet. The real/quadratic/fixed-order character sector is actually harmless, leaving high-order complex primitive characters as the only possible critical character mass.

More importantly, the physical M1 packet admits an exact **aggregate h-Poisson/divisor-switching critical reduction**. This reaches `Q^2H` without the unrepaired low-conductor variance and transforms the remaining subcritical question into
\[
\boxed{ab-qr=N,\qquad a\sim Q/K,\ b\sim QK,\ q\sim Q,\ |r|\ll Q,}
\]
with the exact prime-convolution coefficients and `mu(q)` sign retained.

No audited present theorem supplies the needed `K^{-eta}` on this component. Therefore the next theorem should be formulated either as the original joint primitive-Gauss estimate or, more geometrically, as the signed complementary-length fixed-determinant estimate (514.19).

**M1 remains open. Binary Goldbach remains OPEN.**
