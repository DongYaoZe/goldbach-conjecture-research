# G579 RESULT — joint M1 (R,S,e) survivor reduction and full-conductor analytic no-gain certificate

Date: 2026-08-31  
Durable child: `goldbach-g579-260831`

## Verdict

**Positive structural candidate + sharper analytic no-go; no M1 deletion.**

On the maintained principal numerator-gcd determinant top face, the determinant gcd coordinate

\[
e=(a,r)
\]

and the primitive-conductor inducing cofactor

\[
S=q/d
\]

**do commute one-count-wise**. The key reason is exact:

\[
e\mid N,\qquad (N,q)=1
\quad\Longrightarrow\quad
(e,q)=1,
\]

so the e-descent acts only on `(a,r,N)` while the conductor partition acts only on q.

Combining the hostile-certified Route244 e-fibre count with the positive top-face conductor weights gives

\[
\boxed{
\mathfrak D^{top}_{R,S,e}
\ll
\frac{HQR}{eS^2}N^{o(1)}.
}
\tag{1}
\]

This rederives the Route245 candidate corollary at the one-count level. Because the full G564 Fourier-to-top-face transform is still project-candidate ancestry, G579 classifies (1) as a **proved combination conditional on that top-face component formula / strong promotion candidate**, not as an already hostile-certified theorem.

Writing

\[
R=QK^{-\sigma},\qquad S=K^\rho,
\qquad e=K^\eta,
\]

one gets

\[
\boxed{
\frac{\mathfrak D^{top}_{R,S,e}}{Q^2H}
\ll
K^{-(\sigma+2\rho+\eta)}N^{o(1)}.
}
\tag{2}
\]

Hence the only fixed-power-critical principal top collar is

\[
\boxed{
R=QK^{-o(1)},\qquad
S=K^{o(1)},\qquad
e=K^{o(1)}.
}
\tag{3}
\]

The second half of G579 is negative but useful: **near-full conductor does not itself create a new root-number/character-orthogonality saving before the affine mean square.** On the critical collar the primitive conductor is

\[
d=q/S=QK^{-o(1)},
\]

while the entire e-descended affine box has area only

\[
K^{2+o(1)}\ll d.
\]

Root-number multiplication is unitary, different j-values live on different character groups, and for prime full conductor one has the exact reassembly

\[
\boxed{
-\frac1{p-1}
\sum_{\psi\ne\psi_0}
\tau_p(\psi)
\overline{\psi(A)}\psi(B)
=
-e_p(A\bar B)-\frac1{p-1}.
}
\tag{4}
\]

Thus the physical reciprocal phase survives with coefficient one; “full conductor orthogonality” is not an automatic K-power mechanism.

The remaining analytic target is still an actual conductor-weighted affine covariance. Any fixed K-power saving over its trivial second moment would close the principal critical joint cell, but no such theorem is proved here.

Goldbach remains **OPEN**.

---

## 1. Joint one-count reduction

Route244 gives the determinant geometry

\[
ab-qr=N,\qquad
A:=Q/K,\quad a\asymp A,\quad q\asymp Q,\quad |r|\asymp R,
\]

and, for

\[
e=(a,r),
\]

solvability forces

\[
e\mid N.
\]

After writing

\[
a=ea_0,\qquad r=er_0,\qquad N=eN_0,
\]

the physical point mass on a fixed e-layer is

\[
\boxed{QR/e},
\]

so with the inherited H-factor

\[
\boxed{\mathfrak D_{R,e}\ll HQR/e\,N^{o(1)}.}
\tag{5}
\]

On the principal numerator-gcd layer `g=(h,q)=1`, let d be the primitive conductor and

\[
S=q/d.
\]

The determinant-top conductor weights are

\[
\boxed{
w_q(d)=\frac{d\phi^*(d)}{\phi(q)^2}.}
\tag{6}
\]

G579 independently rechecked the multiplicative identities

\[
\boxed{
\sum_{d\mid q}d\phi^*(d)=\phi(q)^2,
}
\tag{7}
\]

and

\[
\boxed{
0\le w_q(d)\le \frac1{\phi(S)^2}\ll S^{-2}N^{o(1)}.
}
\tag{8}
\]

For a dyadic S-cell,

\[
W_S(q):=
\sum_{d\mid q\atop q/d\asymp S}w_q(d)
\ll S^{-2}N^{o(1)},
\tag{9}
\]

because the divisor multiplicity is only `tau(q)=N^{o(1)}`.

Now use the maintained root condition `(N,q)=1`. Since `e|N`,

\[
\boxed{(e,q)=(e,d)=(e,S)=1.}
\tag{10}
\]

Therefore selecting e and selecting the conductor cofactor S do not create any cross-gcd condition or second physical count. Multiplying the scalar positive weight (9) into the exact e-layer count (5) proves (1).

---

## 2. Exact critical collar

Dividing (1) by `Q^2H` gives

\[
\frac{R}{QeS^2}N^{o(1)}.
\]

Hence, with

\[
R=QK^{-\sigma},
\qquad S=K^\rho,
\qquad e=K^\eta,
\]

the gain is

\[
K^{-(\sigma+2\rho+\eta)}.
\]

Thus every fixed-power departure in **any** of the three coordinates is already harmless:

- `R<=QK^{-delta}`;
- or `S>=K^delta`;
- or `e>=K^delta`.

The genuine principal survivor is exactly (3): high determinant quotient, near-full primitive conductor, and small determinant gcd simultaneously.

The full-conductor prime-modulus/e=1/R~Q family has no deterministic saving and remains a hard witness.

---

## 3. Nonunit numerator layers

The maintained M1 root already has `(N,q)=1`; the nonunit numerator issue is `(h,q)>1`.

On an exact layer

\[
g=(h,q),\qquad q=gm,\qquad h=gh_0,
\]

the primitive conductor divides the **descended modulus m**, so the correct inducing cofactor is

\[
\boxed{S=m/d=q/(gd),}
\tag{11}
\]

not `q/d`.

The determinant is likewise descended:

\[
\boxed{ab-mr=N},
\tag{12}
\]

with quotient range extending to `|r|<<Qg` and affine q/m-chain length changing roughly to `Ke/g` when that chain is nonempty.

The e and conductor decompositions remain algebraically compatible because

\[
e\mid N,\quad (N,q)=1
\Longrightarrow
(e,g)=(e,m)=1.
\]

But the principal scale (1) is **not** copied verbatim to all `g>1`; the correct full problem is a joint `(g,R,S,e)` bookkeeping problem. G579 leaves those layers under the exact G514/G545 numerator-gcd treatment rather than silently overpromoting (1).

---

## 4. The true affine survivor after e descent

On a fixed e-layer write

\[
a=ea_0,\qquad r=er_0,\qquad N=eN_0.
\]

The exact affine coordinates are

\[
q_j=q_0+ja_0,
\qquad r_{0,k}=c_0+ka_0,
\]

with lengths

\[
\boxed{J_e\asymp Ke,\qquad K_R\asymp RK/Q.}
\tag{13}
\]

The long entry is

\[
\boxed{
b_{j,k}=B_0+q_0k+c_0j+a_0jk,}
\tag{14}
\]

and the fixed-target shifted determinant survives exactly:

\[
\boxed{
q_{j_1}b_{j_2,k}-q_{j_2}b_{j_1,k}
=(N/e)(j_1-j_2).
}
\tag{15}
\]

On the critical collar,

\[
J_e=K^{1+o(1)},\qquad K_R=K^{1-o(1)}.
\]

Meanwhile

\[
d=q/S=QK^{-o(1)}.
\]

Since throughout strict M1

\[
K\le H<N^{1/12}=Q^{1/6},
\]

one gets

\[
\boxed{
J_eK_R\le K^{2+o(1)}\le Q^{1/3+o(1)}\ll d.
}
\tag{16}
\]

Thus even the whole physical affine rectangle is far shorter than one full primitive-conductor residue space.

This also keeps the survivor far above Route236's old low-conductor frontier

\[
D_{lin}=(Q/H)^{2/3};
\]

no low-conductor artifact has reappeared.

---

## 5. Full conductor does not give a free root-number gain

Three exact obstructions rule out the hoped-for automatic gain.

### 5.1 Unitary root numbers

For primitive characters,

\[
|\tau_d(\psi)|=\sqrt d.
\]

Hence multiplication by `tau_d(psi)/sqrt(d)` is unitary on the primitive-character coefficient vector. A positive L2 norm cannot improve merely because the conductor is full.

### 5.2 Prime full-conductor reassembly

For prime p, all nonprincipal characters are primitive, and exact orthogonality gives (4). The root-number sum reconstructs the physical reciprocal phase plus a power-small correction.

So prime/full-conductor packets explicitly refute the mechanism

> “sum over full-conductor root numbers first and obtain a power saving automatically.”

The identity was independently checked on 296 prime-modulus unit pairs.

### 5.3 Different j means different conductor

On the affine chain, `q_j` varies with j; therefore the near-full primitive conductor `d_j=q_j/S_j` also varies. The characters for distinct j lie in different groups, so there is no common character basis providing ordinary cross-j orthogonality.

CRT can combine a pair only at a product conductor of size roughly `d_1d_2`, after the square is opened. That positive operation recreates the same critical product energy already exposed in the previous M1 character routes.

Together with (16), this shows that conductor-fullness is a useful **localization**, not a cancellation theorem.

---

## 6. Sharper remaining analytic target

Define the positive dyadic conductor selector

\[
W_S(q)=
\sum_{d\mid q\atop q/d\asymp S}w_q(d),
\qquad
W_S(q)\ll S^{-2}N^{o(1)}.
\]

The natural joint affine mean square on one e-layer is

\[
\boxed{
\mathcal M_{R,S,e}
=
\sum_{a_0,c_0}
\sum_{k\asymp K_R}
\left|
\sum_{j\asymp Ke}
\mu(q_j)W_S(q_j)
\beta_K(b_{j,k})W
\right|^2.
}
\tag{17}
\]

The outer-state count is `AR/e^2`, while the inner length is `Ke`. Therefore the complete trivial scale is

\[
\boxed{
\mathcal M_{R,S,e}^{triv}
\ll
ARK^2S^{-4}N^{o(1)},
}
\tag{18}
\]

independent of e at fixed powers.

A sufficient theorem is merely

\[
\boxed{
\mathcal M_{R,S,e}
\ll
ARK^{2-\delta}S^{-4}N^{o(1)}
}
\tag{19}
\]

for any fixed `delta>0`, uniformly on compact critical cells. One outer Cauchy then gives

\[
\boxed{
\mathfrak D^{top}_{R,S,e}
\ll
\frac{HQR}{eS^2}
K^{-\delta/2}N^{o(1)}.
}
\tag{20}
\]

This theorem must preserve:

- fixed adversarial N;
- the physical `mu(q_j)` sign;
- the true semiprime coefficient `beta_K` or its exact centered decomposition;
- the q-dependent conductor selector `W_S(q_j)`;
- the e-descended shifted determinant;
- all smooth/dyadic localizers.

The actually weakest successful estimate may remain linear and exploit more signs than (19); (19) is only a clean sufficient target.

G563's scalar/centered split remains relevant, but full-conductor root-number orthogonality does not solve either piece automatically.

---

## 7. Exact checker

`outputs/G579/checker.py` independently verifies:

- the conductor partition identity and exact `1/phi(S)^2` envelope;
- one-count e/S commutation on fixed determinant tuples;
- `e|N` and automatic `(e,q)=1` on the maintained root;
- Route244 e-fibre point-mass and second-moment ledgers;
- the three-coordinate critical exponent formula;
- separation of near-full conductor from both `K^2` and `D_lin`;
- the prime full-conductor root-number reassembly identity.

Output:

```text
conductor partition/envelope cases: 1018
joint e/S determinant-coordinate checks: 68504
prime full-conductor root-number identities: 296
ALL ASSERTIONS PASSED
```

Finite checking validates algebra/bookkeeping only; it does not prove (19).

---

## Reusable statement

> **G579 joint M1 survivor certificate.** On the maintained `(N,q)=1`, principal-numerator determinant top face, the exact determinant gcd `e=(a,r)` and the positive primitive-conductor cofactor partition commute one-count-wise because `e|N` forces `(e,q)=1`. Hence a dyadic `(R,S,e)` cell has mass `<<HQR/(eS^2)N^{o(1)}`. The sole fixed-power-critical collar is `R=QK^{-o(1)}`, `S=K^{o(1)}`, `e=K^{o(1)}`. On this collar `d=q/S=QK^{-o(1)}` is much larger than the full `K^{2+o(1)}` affine box, and normalized primitive root numbers act unitarily; for prime full conductor they exactly reconstruct the physical reciprocal phase. Thus conductor-fullness supplies no automatic orthogonality gain. A new sign-sensitive cross-modulus affine covariance theorem is still required; a sufficient positive target is `M_{R,S,e}<<ARK^{2-delta}S^{-4}N^{o(1)}` for some fixed `delta>0`. Nonunit numerator layers require the separate descended coordinate `S=(q/g)/d` and are not silently included in the principal bound.

## Goldbach

**OPEN.** G579 narrows and validates the principal M1 joint survivor geometry and refutes one automatic analytic mechanism. It does not prove the required affine covariance estimate, delete all M1, or prove binary Goldbach.
