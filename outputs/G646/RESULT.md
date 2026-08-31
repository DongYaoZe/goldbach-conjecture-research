# G646 RESULT — affine-E2 covariance has an unremoved arithmetic main

Date: 2026-08-31
Durable child: `goldbach-g646-260831`
Logical session: `s_dddc15cf5222be27fee3dbfa`

## Verdict

\[
\boxed{
\textbf{SHARPENED NEGATIVE / ARITHMETIC-MAIN OBSTRUCTION + TWO-STAGE THEOREM TARGET.}
}
\]

G646 does **not** obtain the extra fixed logarithm requested by Route293. Instead it identifies a sharper obstruction that is already present before any delicate large-sieve or bilinear estimate is attempted.

On every legal prime-residual affine cell, the two giant-prime equation has the exact singular series

\[
\boxed{
\mathfrak S(A,B,C)
=2C_2
\prod_{\substack{\ell\mid ABC\\\ell>2}}
\frac{\ell-1}{\ell-2},
}
\tag{646.1}
\]

and G646 proves the uniform fixed gap

\[
\boxed{
\mathfrak S(A,B,C)>
\frac{33}{32}>1.
}
\tag{646.2}
\]

Therefore principal-character **uniform** centering does not coincide with the natural arithmetic centering of the affine prime-pair problem. Even an ideal Hardy–Littlewood-strength positive asymptotic, if one merely subtracts the uniform main, leaves a same-order term

\[
(\mathfrak S-1)\times(\text{archimedean main}).
\]

Thus a coefficient-blind Selberg/positive-asymptotic refinement cannot furnish the fifth logarithm. Any successful proof must additionally cancel or explicitly compensate the affine singular-series main with the actual signed material/root-number coefficient.

This splits the Route293 theorem deficit into two logically distinct stages:

1. **signed arithmetic-main cancellation/compensation**;
2. **singular-series-centered covariance saving**.

Neither stage is currently proved. No U1 component is deleted. Goldbach remains **OPEN**.

---

## 1. Exact live geometry

Work on a fixed compact strict equality cell

\[
\frac9{16}<\beta<\frac7{12},
\]

with

\[
Q_0=N^{1/2},\qquad
P=N^\beta,\qquad
H=N^{\beta-1/2},
\]

\[
R=H^2=N^{2\beta-1},\qquad
G=N^{3/2-2\beta},
\]

and

\[
RG=Q_0,\qquad HRG=P.
\tag{646.3}
\]

On the physical prime-residual support

\[
q_i=r_ip_i,
\qquad r_i\asymp R\text{ prime},
\qquad p_i\asymp G\text{ prime}.
\]

Route293/G628 gives

\[
(q_1,q_2)=1.
\]

For bounded nonzero shift, write

\[
e=(h_1,h_2)\mid k,
\qquad h_i=e a_i,
\qquad(a_1,a_2)=1,
\]

and put

\[
c=k/e\ne0.
\]

The exact unequal-slope relation is

\[
\boxed{a_2q_1-a_1q_2=c n,}
\tag{646.4}
\]

where `n~P` is prime.

For fixed residual primes define

\[
A=a_2r_1,\qquad
B=a_1r_2,\qquad
C=cn.
\tag{646.5}
\]

Then the two giant primes satisfy

\[
\boxed{Ap_1-Bp_2=C.}
\tag{646.6}
\]

and hostile-certified Route262/G590 gives

\[
(A,B)=1,
\qquad
(AB,C)=1.
\tag{646.7}
\]

Given one solution, all integer solutions are

\[
p_1=u_0+Bt,
\qquad
p_2=v_0+At.
\tag{646.8}
\]

The containing t-interval has length

\[
X\asymp \frac{G}{\max(|A|,|B|)}.
\]

On a normal material cell this is

\[
X=N^{3-5\beta+o(1)},
\tag{646.9}
\]

a fixed positive power throughout strict U1 equality.

---

## 2. Uniform arithmetic-main gap

Route262/G590 already proves the exact local root count

\[
\nu(\ell)=
\begin{cases}
1,&\ell\mid ABC,\\
2,&\ell\nmid ABC,
\end{cases}
\tag{646.10}
\]

with `2|ABC`, hence the exact singular series (646.1).

Every exceptional factor in (646.1) is greater than one, so

\[
\mathfrak S(A,B,C)\ge2C_2.
\]

Now

\[
C_2
=\frac34
\prod_{\ell\ge5\text{ prime}}
\left(1-\frac1{(\ell-1)^2}\right).
\]

Using

\[
\prod_j(1-x_j)\ge1-\sum_jx_j
\]

for `0<=x_j<1`, and

\[
\sum_{\ell\ge5\text{ prime}}\frac1{(\ell-1)^2}
\le
\sum_{m=4}^{\infty}\frac1{m^2}
<\frac5{16},
\]

we obtain

\[
C_2>\frac34\frac{11}{16}=\frac{33}{64}.
\]

Therefore

\[
\boxed{
\mathfrak S(A,B,C)-1>\frac1{32}
}
\tag{646.11}
\]

for **every** admissible affine cell.

Classification: **proved lemma**.

The numerical twin-prime constant is not needed.

---

## 3. Exact nonuniform-mode decomposition

Let

\[
m=\operatorname{rad}(AB).
\]

For a prime `ell` not dividing `AB`, the local factor is

\[
1+\frac{c_\ell(C)}{(\ell-1)^2},
\]

where `c_ell` is the Ramanujan sum. For `ell|AB`, the local factor is `ell/(ell-1)`. Hence

\[
\boxed{
\mathfrak S(A,B,C)
=
\frac m{\phi(m)}
\sum_{\substack{d\ge1\\(d,m)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{646.12}
\]

Because `m` is squarefree,

\[
\frac m{\phi(m)}
=\sum_{s|m}\frac{\mu^2(s)}{\phi(s)}.
\]

Thus

\[
\boxed{
\mathfrak S(A,B,C)
=
\sum_{s|m}\frac{\mu^2(s)}{\phi(s)}
\sum_{\substack{d\ge1\\(d,m)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{646.13}
\]

The unique term `(s,d)=(1,1)` equals exactly `1`. All remaining terms are the small-prime arithmetic covariance which principal/uniform centering does not remove.

Classification: **proved exact identity**.

### Exact parity mode

Since `2|ABC` and `(AB,C)=1`, exactly one of the following occurs:

- `2|AB`, giving the nontrivial divisor mode `s=2,d=1` with coefficient `+1`;
- `2|C`, giving the nontrivial Ramanujan mode `s=1,d=2` with coefficient `+1`.

So after the uniform mode there is always an exact same-scale positive parity mode. The odd-prime Euler factors renormalize this to the final positive gap (646.11).

This is the precise local reason that “Selberg sieve + subtract the principal character” is not a fifth-log mechanism.

---

## 4. The arithmetic bias is coherent in the prime modulus

Here

\[
C=cn,
\]

with bounded nonzero `c` and prime `n~P`.

For every `d<n` with `(d,n)=1`,

\[
(cn,d)=(c,d),
\]

hence

\[
\boxed{c_d(cn)=c_d(c).}
\tag{646.14}
\]

Therefore the dominant low Ramanujan modes do not oscillate as `n` varies through its prime box. Prime-modulus averaging cannot by itself cancel the arithmetic main.

The large primes `r_1,r_2,n` entering (646.1) contribute only factors

\[
1+O(R^{-1})+O(P^{-1}).
\]

Thus the coherent bias is controlled essentially by small primes dividing `a_1a_2c`.

Classification: **proved elementary reduction**.

---

## 5. Consequence for centered Selberg / positive asymptotics

The exact principal-character projector removes the uniform residue prediction

\[
\frac1{n-1}.
\]

It does **not** remove (646.13).

To see the obstruction sharply, suppose only as an ideal comparison that one had the affine Hardy–Littlewood asymptotic

\[
\mathcal I(A,B,C)
=
\mathfrak S(A,B,C)\mathcal V(A,B,C)
+O(\mathcal V L^{-\delta}),
\tag{646.15}
\]

where `mathcal V` is the matching uniform archimedean prime-pair main.

Uniform centering gives

\[
\mathcal I-\mathcal V
=
(\mathfrak S-1)\mathcal V
+O(\mathcal V L^{-\delta}).
\tag{646.16}
\]

By (646.11), on a positive coefficient-blind cell the first term remains a fixed proportion of the original two-prime main. It has **no additional logarithmic saving**.

Hence:

\[
\boxed{
\text{even an ideal positive affine prime-pair asymptotic is insufficient if it is centered only by the uniform principal mode.}
}
\tag{646.17}
\]

This is a stronger no-go than the previous statement that the Selberg upper sieve only supplies `L^-2`: the natural arithmetic main itself is not the uniform main.

Scope guardrail: the physical U1 coefficient is signed/complex. G646 does **not** prove that the physical covariance has a positive lower bound. A signed theorem could cancel the arithmetic main. Equation (646.17) rules out coefficient-blind positive centered-sieve/asymptotic architectures, not every possible method.

---

## 6. Why positive slope dispersion and separate character norms do not repair this

The fixed gap (646.11) is pointwise. Therefore no **positive** averaging over slope/residual pairs can make `mathfrak S-1` vanish.

Any useful slope dispersion must retain the actual signed material/root-number coefficient.

The current project only certifies

\[
|c_h|\ll(1+|h|/H)^{-12},
\qquad
H^{-1}\sum_h|c_h|(1+|h|/H)^3\ll1,
\]

with no zero-mean or multiplicative orthogonality against the small-prime modes in (646.13). G628 further shows that both h-phases have only `O(1)` oscillations on the material scale.

Likewise, separate all-character `L^2` moments in the `r` or `p` prime variables are exact diagonal identities because their lengths are below prime modulus `n`. Such positive norms remove precisely the joint signed information that Stage A below would need.

So a tailored large sieve must be a **joint affine arithmetic-mode covariance theorem**, not a product of separate positive large sieves.

---

## 7. Compressed fixed-shift coordinate

Put

\[
m_i=a_iq_i=a_ir_ip_i.
\]

Then (646.4) becomes

\[
\boxed{m_1-m_2=cn.}
\tag{646.18}
\]

with `m_i~P/e`.

This makes the missing object look like a fixed additive correlation of two weighted three-factor convolutions: one dense material factor and two prime factors. It is **not** Evans' pure `E_2(m)E_2(m+h)` sequence because the exact coprimality `(a_1,a_2)=1`, one-count weights, smooth material coefficients and root-number phases remain.

The coordinate is still useful because it makes the arithmetic main unavoidable: a Hardy–Littlewood singular series is the natural main term for the fixed additive relation.

No checked current theorem accepts this exact weighted fixed-target packet with the required arbitrary logarithmic covariance remainder.

---

## 8. Primary literature comparison

Natalie Evans, *Correlations of Almost Primes*, Math. Proc. Camb. Phil. Soc. 174 (2023), 301–344, arXiv:2102.12297v3, proves Hardy–Littlewood-type `E_2` correlations for almost all additive shifts in specified ranges. Its main term explicitly contains the singular series.

It does not apply to G646 because G646 has:

- fixed adversarial target rather than an almost-all shift theorem;
- unequal growing slopes before compression;
- a dense material factor and exact one-count/coprimality weights after compression;
- a macroscopic shift `cn~P/e` generated by the fixed prime modulus;
- the actual root-number/material coefficient.

The source is used only as a comparison. No G646 positive step imports it.

---

## 9. Sharpened minimal theorem

Route293 asks directly for

\[
\mathcal E_{\rm raw}^{pr,cent}
\ll Q_0P L^{-4-\delta}.
\]

G646 shows that a proof must address two separate terms.

### Stage A — signed arithmetic-main cancellation / compensation

Let `W` denote the exact signed/complex physical coefficient after zero-shift compensation, and let `mathcal V(A,B,C)` be the matching uniform archimedean prime-pair volume.

A sufficient first statement is

\[
\boxed{
\left|
\sum_{\rm legal\ cells}
W\bigl(\mathfrak S(A,B,C)-1\bigr)\mathcal V(A,B,C)
\right|
\ll
Q_0P L^{-4-\delta}.
}
\tag{646.19}
\]

Using (646.13), this is exactly cancellation of the complete nontrivial `(s,d)ne(1,1)` divisor/Ramanujan spectrum.

### Stage B — singular-series-centered fluctuation

After separating the arithmetic main, prove

\[
\boxed{
\left|
\sum_{\rm legal\ cells}
W\Bigl(
\mathcal I(A,B,C)-
\mathfrak S(A,B,C)\mathcal V(A,B,C)
\Bigr)
\right|
\ll
Q_0P L^{-4-\delta}.
}
\tag{646.20}
\]

A single theorem may prove both jointly, but a correct proof cannot silently replace `mathfrak S` by `1`.

A possible future architecture is a small-prime/W-tricked arithmetic projector inserted before positivity, together with an exact restoration/evaluation of its removed main. G646 does not construct such a projector.

---

## 10. Logarithmic consequence

If (646.19) and (646.20) hold for any fixed `delta>0`, then the Route293 raw target follows:

\[
\mathcal E_{\rm raw}^{pr,cent}
\ll Q_0P L^{-4-\delta}.
\]

On an optimally normalized fixed cell, the compulsory Route125 lift then gives

\[
|\mathcal U_{pr}|
\ll N L^{-1-\delta/2+o(1)}
=o(N/L),
\]

with the existing Route276/G605 restoration condition applied when the symbolic iterated-log and linear restoration factors are restored.

G646 proves neither (646.19) nor (646.20).

---

## 11. Exact checker

`outputs/G646/check_g646.py` checks:

- 87,472 exact local-root and Euler/Ramanujan-mode identities;
- six finite Euler-product identities;
- 199 rational U1 exponent ledgers;
- the exact fixed-gap target `mathfrak S-1>1/32`;
- `R=H^2`, `RG=Q0`, `HRG=P`, and affine parameter exponent `3-5 beta`.

Current output:

```text
local-root/mode identities checked: 87472
finite Euler-product cases checked: 6
U1 exponent ledgers checked: 199
uniform singular-series gap proof target: S(A,B,C)-1 > 1/32
G646 exact structural checks: PASS
```

Finite checks are diagnostic only.

---

## Parent-facing promotion

The maintained Route293 theorem interface should be sharpened as follows:

> **U1 prime-residual affine-E2 covariance has a deterministic arithmetic-main layer.** Principal/uniform character centering and zero-shift compensation do not remove the small-prime affine singular series. On every admissible affine prime-pair cell `mathfrak S(A,B,C)>33/32`. Therefore positive Selberg/Hardy–Littlewood asymptotics cannot by themselves supply the missing logarithm. A successor theorem must either jointly cancel the signed singular-series bias with the physical material/root-number coefficient, or explicitly subtract/restore that arithmetic main and then prove a fixed-log remainder.

This is a genuine sharpening of the obstruction but **not** a deletion.

## Status

- affine singular-series fixed gap: **proved lemma**;
- exact divisor/Ramanujan decomposition: **proved identity**;
- parity arithmetic-mode obstruction: **proved structural lemma**;
- positive centered-sieve fifth-log mechanism: **ruled out as an architecture**;
- signed arithmetic-main cancellation: **OPEN**;
- singular-series-centered fixed-log covariance: **OPEN**;
- U1 equality: **OPEN**;
- binary Goldbach: **OPEN**.
