# G728 RESULT — unary-theta obstruction to a half-integral-weight spectral attack on the H4 square-discriminant root

Date: 2026-09-01
Durable child: `goldbach-g728-260831`
Logical session: `s_81ed5b1c49bb13120a8a86a7`

## Executive verdict

\[
\boxed{\textbf{SHARP SPECTRAL NO-GO FOR THE NAIVE ROUTE; NEW THETA-CENTERED SUCCESSOR INTERFACE.}}
\]

G728 attacks the Route362 square-discriminant coordinate using theta series, half-integral-weight Kuznetsov, Salié/root sums, Shimura--Waldspurger packaging, and quadratic-form spectral intuition. It finds no fixed negative logarithmic saving for H4 and no Goldbach closure.

The main new conclusion is sharper than the earlier statement that “no current half-integral-weight black box attaches.” The exact Route362 equality-square selector lands in the **exceptional unary-theta channel itself**.

On the hostile-certified primitive H4 packet, put

\[
P=akgh,
\qquad
\Delta=(c_2-Ps)^2-4PM,
\]

so every physical tuple satisfies

\[
\boxed{\Delta=z^2.}
\tag{728.1}
\]

The root detector is exactly unary-theta support:

\[
\theta(\tau)=\sum_{z\in\mathbb Z}e(z^2\tau),
\qquad
[ q^m]\theta=\#\{z\in\mathbb Z:z^2=m\}.
\tag{728.2}
\]

If one Fourier-detects the roots modulo an auxiliary modulus `c`, the natural root sum is

\[
\boxed{
\mathcal R_\ell(m;c)
:=
\sum_{x\bmod c\atop x^2\equiv m\,(c)}
 e\!\left(\frac{2\ell x}{c}\right).
}
\tag{728.3}
\]

Louvel's primary formula expresses this in Salié sums as

\[
\mathcal R_\ell(m;c)
=
\sum_{d\mid(\ell,c)}
\sqrt{\frac dc}\,\overline\varepsilon_{c/d}
K_2\!\left(m,\frac{\ell^2}{d^2};c\right).
\tag{728.4}
\]

Therefore, when `m=Delta=z^2` is an exact square, **both half-integral spectral indices in every term of (728.4) are squares**:

\[
\boxed{
m=z^2,
\qquad
\ell^2/d^2=(\ell/d)^2.
}
\tag{728.5}
\]

This is precisely the exceptional case in the current half-integral spectral theory.

Andersen--Duke's current corrected arXiv v2 proves its strong plus-space Kloosterman average only when the fundamental parts of the two indices are **not both `1`**. In their proof the lowest eigenvalue is

\[
\lambda_0=\frac{3}{16},
\qquad
u_0=y^{1/4}\theta
\]

(or its conjugate), and they state explicitly that the Fourier coefficients of this mode are supported on squares. Their assumption that the two indices are not both squares is exactly what removes the `j=0` term. Thus the Route362 root channel is not in the generic Kuznetsov remainder treated by their theorem; it activates the bottom theta mode that the theorem deliberately excludes.

Louvel's first-moment theorem makes the same obstruction arithmetic rather than merely spectral. For (728.3),

\[
\sum_{c\le X}\mathcal R_\ell(m;c)
=C(m,\ell)X+O_{m,\ell,\varepsilon}(X^{3/4+\varepsilon}),
\tag{728.6}
\]

where the primary source gives

\[
C(m,\ell)=0
\quad\text{when }m\text{ is nonsquare},
\]

but a positive explicit constant when `m` is a square (in particular `C(m,1)=8/\pi^2`). Louvel identifies the mechanism with the exceptional eigenvalue `3/16` and an explicit unary-theta basis. So a modulus average of the quadratic roots exhibits a **linear main term in exactly the square case** rather than automatic square-root cancellation.

The current same-sign uniform theorem of Qihang Sun reinforces the point. Its Kloosterman average is stated as

\[
\text{exceptional spectral contribution}
+
\text{controlled remainder},
\]

and the `r=i/4` / eigenvalue `3/16` part must be subtracted explicitly before one can expect the strongest Linnik--Selberg-type cancellation. This is the correct modern theorem interface for Route362 as well.

Consequently:

> **G728 theta-channel obstruction.** Introducing a root modulus and applying half-integral Kuznetsov/Salié spectral orthogonality does not by itself create a saving for the Route362 exact-square selector. The exact root is a coherent unary-theta contribution. Any theorem that bounds only the cusp/continuous remainder after removing that contribution has not estimated the original physical packet until the theta term is separately and legally compensated.

The physical coefficient

\[
\lambda(M)\lambda(M+c_2s)
\tag{728.7}
\]

survives outside this root spectralization. There is no certified antisymmetry in the two legal roots `z` and `-z`, and no physical identity showing that the complete unary-theta projection cancels. Thus the theta main term remains weighted by the same two-Liouville covariance that H4 was trying to estimate. Spectralizing the root has recognized the hard family; it has not erased its sign problem.

Shimura/Waldspurger does not repair this. After the unary-theta mode is removed, Andersen--Duke use the Baruch--Mao correspondence to lift the remaining half-integral Maass forms to weight-zero cusp forms and express their fundamental Fourier coefficients by twisted central `L`-values. For square indices the cusp coefficients propagate from fundamental part `d=1` through Hecke relations. But the bottom theta vector is separate from this cuspidal Shimura package, and (728.7) is an external moving physical coefficient rather than a Fourier coefficient of one fixed automorphic form. A positive spectral Cauchy that forces it into a legal norm spends the Liouville sign and returns the unsaved H4 energy.

The quadratic-form geometry gives the same warning. Route362 is

\[
(c_2-Ps)^2-z^2=4PM,
\]

i.e.

\[
\boxed{(C_--z)(C_-+z)=4PM.}
\tag{728.8}
\]

The binary form `U^2-V^2` is split over `Q` and has square discriminant. Andersen--Duke's quadratic-root Weyl-sum theorem is stated for a **positive nonsquare discriminant**. The nonsplit real-quadratic/class-group/closed-geodesic spectral family therefore does not specialize to Route362: at square discriminant the form degenerates to the already-known divisor-pair factorization.

Hence the strongest honest successor is no longer “apply half-integral Kuznetsov to the discriminant roots.” It is a **theta-centered signed relative trace theorem**. One would need an exact physical decomposition

\[
\mathcal H_{d,e}
=
\mathcal M_{\theta,d,e}
+
\mathcal H^{\perp\theta}_{d,e},
\tag{728.9}
\]

where the full physical one-count/localizer/root-number coefficient and the unsquared sign (728.7) are retained, followed by both:

1. a legal physical compensation or a genuine signed estimate
   \[
   \mathcal M_{\theta,d,e}
   \ll
   \mathfrak S_{d,e}L^{-\delta};
   \tag{728.10}
   \]
2. a cusp/continuous spectral estimate
   \[
   \mathcal H^{\perp\theta}_{d,e}
   \ll
   \mathfrak S_{d,e}L^{-\delta}
   \tag{728.11}
   \]

for some fixed `delta>0`, without averaging the Goldbach target `N`.

Current Kuznetsov/Sun-type technology is relevant to (728.11) **after** an exact theorem-facing transform is built. It does not supply (728.10), and no current project identity shows that `M_theta` is an already-compensated main term. In the naked root detector the theta coefficient is exactly the square selector, so simply projecting it away would delete the physical family rather than estimate it.

Thus G728 strengthens the Route362 audit in a useful negative direction:

\[
\boxed{
\text{the square-discriminant spectral channel has a coherent theta main mode;}
\quad
\text{no free spectral orthogonality remains to supply the H4 log.}
}
\]

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Certified primitive starting point

Use the hostile-certified Route345 primitive packet. On one hard target-gcd state `(d,e)`, write

\[
g=(E,E'),\qquad h=(n,n'),\qquad (g,h)=1,\qquad r=ghs,
\]

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY'.
\]

The exact endpoint relations are

\[
X'-X=ahs,
\qquad
Y'-Y=-kgs,
\]

\[
kgX+ahY=kgX'+ahY'=c_2,
\]

and the primitive determinant is

\[
XY'-X'Y=-c_2s.
\]

With

\[
M=XY'=\frac{En'}{gh},
\]

Route345 gives

\[
M+c_2s=X'Y
\]

and the full endpoint Möbius sign compresses exactly to

\[
\boxed{
\mu(E)\mu(E')\mu(n)\mu(n')
=
\lambda(M)\lambda(M+c_2s).
}
\tag{728.12}
\]

No target average is used. The natural unsaved state scale is

\[
\mathfrak S_{d,e}\asymp\frac{Y^2}{d^2eK}.
\tag{728.13}
\]

G728 independently rechecked the Route362 algebra before consulting frozen G715. G715 subsequently confirms the same factor-switch with two important scope clarifications: the converse root reconstruction uses inherited primitive coprimality, and `z -> z+2P` is an auxiliary fixed-`(g,h,k,s)` root lattice, not the same slice as the original Route345 `M` progression. G728 adopts both repairs.

---

## 2. Exact quadratic/root coordinate

Put

\[
P=akgh.
\]

For fixed `(g,h,k,s,M)`, the endpoint variable satisfies

\[
\boxed{
kgX^2+(Ps-c_2)X+ahM=0.
}
\tag{728.14}
\]

Its discriminant is

\[
\Delta=(c_2-Ps)^2-4PM.
\]

On the physical packet,

\[
\boxed{
\Delta=(kgX-ahY')^2=z^2.
}
\tag{728.15}
\]

The two algebraic roots correspond to the two signs of `z` and there are at most two legal physical roots. The finite checker rederives these identities in `9,504` generated exact endpoint configurations.

The exact factorization

\[
C_-=c_2-Ps,
\]

\[
C_--z=2ahY',
\qquad
C_-+z=2kgX
\]

gives

\[
(C_--z)(C_-+z)=4PM.
\tag{728.16}
\]

Thus the discriminant-square relation is a split factorization, not a new nonsplit quadratic field.

**Classification:** `proved_lemma` from the certified packet.

---

## 3. Unary theta is the exact square-support object

Define the classical theta series

\[
\theta(\tau)=\sum_{z\in\mathbb Z}e(z^2\tau).
\]

Its Fourier coefficient is elementary:

\[
\rho_\theta(m)
:=
\#\{z\in\mathbb Z:z^2=m\}
=
\begin{cases}
2,&m>0\text{ a square},\\
1,&m=0,\\
0,&\text{otherwise}.
\end{cases}
\tag{728.17}
\]

So the naked Route362 equality-square detector is literally a unary-theta coefficient. With a root-dependent physical weight one has

\[
\sum_{z^2=\Delta}W_{\rm phys}(\ldots,z),
\tag{728.18}
\]

which is a weighted version of the same square-supported distribution. Congruence restrictions in `z` can be Fourier-expanded into theta functions with characteristics/twists; they do not by themselves imply orthogonality to the entire unary-theta subspace.

Louvel's primary Theorem 2.2 is useful here because it gives an explicit orthogonal basis of the weight-`1/2` modular-form space by unary theta functions with quadratic twists, scalings and Ramanujan-type restrictions. Thus the exceptional space is larger than one naked `theta(z)` when levels/congruences are introduced. A future claim that physical localizers “remove theta” must prove orthogonality to the relevant complete exceptional basis, not merely to one constant mode.

**Classification:** elementary theta identity + `literature` for the explicit exceptional basis.

---

## 4. Root Fourier transform forces square-square Salié indices

For a modulus `c` and root frequency `ell`, define (728.3). Louvel's exact identity is (728.4).

If the Route362 physical equality holds, `m=Delta=z_0^2` is a square. Every divisor `d|ell` gives

\[
\frac{\ell^2}{d^2}=(\ell/d)^2,
\]

also a square. Therefore the half-integral Kloosterman/Salié input generated by every root Fourier mode is square-square.

There is also an elementary coherent-root interpretation. If `m=t^2` as an integer, then for **every** modulus `c`,

\[
x\equiv t\pmod c,
\qquad
x\equiv -t\pmod c
\]

are quadratic roots. For `c>2|t|` they are distinct. Thus the exact global roots survive every auxiliary modulus; introducing a modulus does not randomize them. The checker verifies this coherence in `2,976` finite `(t,c)` cases.

This is the arithmetic shadow of the unary-theta mode.

**Classification:** `proved_lemma` for square-square anatomy and coherent global roots; Louvel identity is `literature`.

---

## 5. Andersen--Duke: why the strongest plus-space bound excludes this channel

Primary source used: Andersen--Duke, *Modular invariants for real quadratic fields and Kloosterman sums*, current corrected arXiv `1801.08174v2`.

Their Theorem 1.3 treats plus-space Kloosterman sums with

\[
m=v^2d',\qquad n=w^2d,
\]

where `d,d'` are fundamental discriminants **not both equal to 1**. It gives a power-saving average over the Kloosterman modulus.

The reason for that hypothesis is explicit in their proof. In the Maass spectrum the lowest eigenvalue is

\[
\lambda_0=3/16,
\]

corresponding to

\[
u_0=y^{1/4}\theta
\]

or its conjugate. Its Fourier coefficients are supported on squares. Andersen--Duke state that since their `m,n` are not both squares, this `j=0` contribution does not occur; only then do they proceed to `j>=1` and the Shimura/Baruch--Mao package.

For (728.5), however,

\[
d=d'=1.
\]

So the exact Route362 root modes are precisely outside the hypothesis of the theorem because the theta mode is present.

This is not a technical epsilon issue. It is a spectral main-component issue.

**Classification:** `literature-dependent source-interface theorem`; application to Route362 is an exact hypothesis check.

---

## 6. Louvel: square roots have a linear first-moment main term

Louvel studies the same quadratic-root exponential sum (728.3). His Corollary 1.2 gives

\[
\sum_{c\le X}\mathcal R_\ell(m;c)
=C(m,\ell)X+O_{m,\ell,\varepsilon}(X^{3/4+\varepsilon}).
\tag{728.19}
\]

The constant vanishes for nonsquare `m` and is positive explicitly for square `m`; at `ell=1`,

\[
C(m,1)=8/\pi^2
\qquad(m\text{ square}).
\tag{728.20}
\]

The paper explains the mechanism spectrally: weight `1/2` has exceptional eigenvalue `3/16`, and the corresponding square-integrable space is identified with weight-`1/2` modular forms; an explicit theta basis computes the residue/main term.

Thus even after **granting** an auxiliary modulus average that Route362 does not naturally possess, the exact-square channel can have order-`X` bias. The spectral method only puts the coherent square roots into a named exceptional main term.

For the H4 problem the remaining hope would be cancellation of the coefficients multiplying this main term across `(g,h,k,s,M)`. But those coefficients include exactly (728.12). Such cancellation is not supplied by Louvel's root theorem; it is again a Liouville covariance.

**Classification:** `literature` + `proved interface consequence`.

---

## 7. Current same-sign Kuznetsov bounds confirm the required subtraction

Primary source used: Qihang Sun, *Uniform bounds for Kloosterman sums of half-integral weight, same-sign case*, current PDF dated 15 April 2025 (arXiv `2309.05233`).

Sun's Theorem 1.3 writes the modulus average as an explicit sum over exceptional spectral parameters

\[
r_j\in i(0,1/4]
\]

plus a uniform error. His Linnik--Selberg reformulation explicitly subtracts the `r_j=i/4` / eigenvalue `3/16` terms.

Therefore current uniform technology does allow one to say:

> once every exceptional theta contribution has been exactly identified and removed, the remaining modulus average has strong spectral control.

What it does **not** say is that the theta contribution is negligible in a signed physical problem. Route362 has no certified physical compensation for it.

Moreover the original H4 packet contains no free independent Kloosterman-modulus average. Creating one by root congruence/completion must itself be an exact signed transform; taking absolute values or a positive spectral norm in that precursor step spends (728.12).

**Classification:** `literature comparison / no direct attachment`.

---

## 8. Shimura--Waldspurger packages the complement, not the theta selector

Andersen--Duke's proof after `j=0` is removed illustrates exactly where Shimura/Waldspurger helps.

For `j>=1`, the half-integral Maass eigenform has a weight-zero Shimura lift `v_j`. Its square-multiple Fourier coefficients satisfy a Hecke relation of the shape

\[
w\rho_j(dw^2)
=
\rho_j(d)
\sum_{\ell\mid w}\ell^{-1}\mu(\ell)\chi_d(\ell)a_j(w/\ell),
\tag{728.21}
\]

and Baruch--Mao expresses the fundamental coefficient `rho_j(d)` through

\[
L(1/2,v_j\times\chi_d).
\tag{728.22}
\]

Baruch--Mao's primary paper is explicitly a cuspidal Shimura/Waldspurger correspondence. It is an effective package for the **cuspidal complement**.

At square indices `d=1`, (728.21) propagates the cusp coefficients from the trivial fundamental part. This does not absorb the unary theta vector into a weight-zero cusp form; Andersen--Duke treat it separately before invoking Baruch--Mao.

Even perfect Lindelöf/Ramanujan control of (728.22) would therefore only improve the post-theta spectral remainder. It does not make the physical theta projection small. Nor does it transform

\[
\lambda(M)\lambda(M+c_2s)
\]

into an automorphic Fourier coefficient: that two-point Liouville factor moves with the physical state and remains external.

**Classification:** `literature/source-interface`; no H4 saving follows.

---

## 9. Quadratic-form/class-group spectral methods degenerate at square discriminant

The Route362 equation is

\[
U^2-V^2=4PM
\]

with `U=C_-` and `V=z`. The form

\[
Q(U,V)=U^2-V^2
\]

factors over `Q` and has conventional discriminant

\[
0^2-4(1)(-1)=4,
\]

a square.

So the geometric object is split. It is not a nonsplit real quadratic torus/class-group packet.

This distinction appears directly in the primary source. Andersen--Duke's quadratic Weyl sum

\[
T_m(d',d;c)
=
\sum_{b\bmod c\atop b^2\equiv D\,(c)}(\cdots)
\]

is related by Kohnen's identity to half-integral Kloosterman sums, but their Theorem 2.2 assumes

\[
\boxed{D\text{ positive and nonsquare}.}
\]

The Route362 equality has the opposite anatomy: its discriminant parameter is literally an exact square on every legal physical tuple. Factoring the split form returns

\[
(C_--z)(C_-+z)=4PM,
\]

the primitive divisor-pair structure already known from G708/G715.

Thus real-quadratic geodesic/class-group equidistribution is not a hidden source of H4 cancellation here.

**Classification:** `proved algebra + literature hypothesis audit`.

---

## 10. Sign discipline: where a spectral Cauchy fails

The hard sign is

\[
\lambda(M)\lambda(M+c_2s).
\]

The root/theta transformation acts in `z` or in an auxiliary modulus. It does not itself oscillate this Liouville factor.

Suppose one obtains a spectral expansion schematically

\[
\mathcal H
=
\mathcal M_\theta
+
\sum_j A_j B_j
+
\text{continuous spectrum}.
\]

A Cauchy/large-sieve step of the form

\[
\left|\sum_j A_jB_j\right|
\le
\left(\sum_j|A_j|^2\right)^{1/2}
\left(\sum_j|B_j|^2\right)^{1/2}
\]

is legal for the cusp remainder, but once the physical Liouville coefficient has entered `|A_j|^2`, its sign is gone. G728 claims no later Liouville cancellation from that copy.

The more serious problem is `M_theta`: it is not controlled by the cusp large sieve at all. The naked square selector has nonzero theta projection by construction. No inherited kappa/root-number identity proves that the complete physical coefficient is orthogonal to every unary-theta vector.

So the source-safe proof order is:

1. derive an exact signed spectral identity;
2. isolate the entire exceptional theta space;
3. prove or physically compensate its signed coefficient **before positivity**;
4. only then use Kuznetsov/large-sieve tools on the orthogonal complement.

No current project route supplies step 3.

---

## 11. What would count as a real spectral breakthrough

Let

\[
\mathcal H_{d,e}
=
\sum_{\Omega_{\rm quad}(d,e)}
\lambda(M)\lambda(M+c_2s)
\sum_{z^2=\Delta\atop z\text{ legal}}
W_{\rm phys}(g,h,k,s,M,z).
\tag{728.23}
\]

A future spectral route should not merely prove a Kloosterman estimate. It needs an exact transform producing

\[
\mathcal H_{d,e}
=
\mathcal M_{\theta,d,e}
+
\mathcal C_{d,e}
+
\mathcal E_{d,e}
\tag{728.24}
\]

with:

- `M_theta` the complete exceptional unary-theta contribution, including all level/congruence theta variants forced by physical selectors;
- `C` the cuspidal half-integral spectrum;
- `E` the continuous spectrum;
- the physical Liouville/kappa/root-number coefficient retained unsquared until each component is legitimately estimated.

A sufficient theorem is, for some fixed `delta>0`,

\[
\boxed{
|\mathcal M_{\theta,d,e}|
+|\mathcal C_{d,e}|
+|\mathcal E_{d,e}|
\ll
\mathfrak S_{d,e}L^{-\delta}.
}
\tag{728.25}
\]

The existing half-integral Kuznetsov literature makes the `C+E` portion plausible **if** a theorem-facing modulus transform with suitable lengths can first be built. But the theta term requires either:

- an exact physical compensation identity analogous to subtracting a genuine diagonal/main term, or
- a new signed Liouville-theta covariance theorem.

Without one of those, (728.25) is essentially the original H4 sign problem with its square-support geometry made explicit.

This is the sharp G728 successor interface.

---

## 12. Why simply “projecting off theta” is not a proof

There is a tempting but invalid syllogism:

1. theta is the troublesome exceptional mode;
2. project to the orthogonal complement;
3. apply strong Kuznetsov bounds;
4. conclude H4 saving.

Step 2 changes the physical quantity unless the removed projection is known to be an independently compensated main term.

For the naked root detector,

\[
[ q^\Delta]\theta
=
\#\{z:z^2=\Delta\},
\]

so the theta projection is not an accidental nuisance; it is the actual equality-square support. With physical weights it becomes the weighted exact-root main component.

Thus a “theta-centered H4 energy” is meaningful only after the parent derives a physical identity specifying what is subtracted and where it is restored. No such identity is certified at present.

**Classification:** `proved logical guardrail`.

---

## 13. Independent diagnostics

`outputs/G728/CHECKER.py` verifies only exact algebraic/finite statements:

- unary theta support for `10,000` indices;
- `2,976` checks that an exact square has the coherent roots `±t mod c` for every sufficiently large tested modulus;
- `473` divisor/frequency checks that Louvel's second Salié index `ell^2/d^2` is always square;
- `9,504` independently generated Route362 endpoint states satisfying the quadratic, discriminant-square and split factorization identities.

Final output:

```text
CHECK=PASS
theta_support_checks=10000
coherent_exact_square_root_checks=2976
square_square_index_checks=473
route362_quadratic_checks=9504
spectral conclusion checked algebraically: exact-square root modes are square-square; analytic theta-main-term claim is source-dependent, not finite-verified
```

The checker is diagnostic only. The `3/16` theta spectrum, Salié first moment and Kuznetsov estimates are primary-source inputs, not computational claims.

---

## 14. Relation to G715

G728 performed the theta/Salié source audit independently before using G715 as a post-analysis hostile comparison.

Frozen G715 (`RESULT.md` SHA-256 `4d88f10b...`) had already established:

- Route362 algebra passes with a converse-coprimality repair;
- the `z` root lattice must not be confused with the physical `M` progression;
- the quadratic form is split;
- no current root/Kuznetsov black box directly attaches;
- Louvel warns of exceptional square main terms.

G728 strengthens that spectral conclusion in one precise way:

\[
\boxed{
\text{Louvel root Fourier modes of the exact Route362 square are square-square,}
}
\]

and Andersen--Duke identify square-square as exactly the channel in which the bottom unary-theta mode survives. Sun's current uniform theorem then shows the proper modern treatment: retain/subtract the exceptional spectrum explicitly and bound only the remainder.

So G715's “no literal theorem attachment” becomes the sharper G728 statement:

> **the naive spectral transform has the wrong main spectrum; a new theta-centered signed identity is a prerequisite.**

---

## 15. Claim classification

| Claim | G728 status |
|---|---|
| Route345 primitive two-Liouville packet | hostile-certified input |
| Route362 quadratic/discriminant factor-switch | **proved/rechecked; G715 hostile PASS with repairs** |
| discriminant form is split `U^2-V^2` | **proved_lemma** |
| naked exact-square selector is unary-theta support | **proved_lemma / elementary** |
| root Fourier sum is Louvel `S(m,ell;c)` | **exact definition/interface** |
| Louvel root sum -> Salié indices `(m,ell^2/d^2)` | **literature / primary exact formula** |
| Route362 equality makes every such pair square-square | **proved_lemma** |
| Andersen--Duke strong plus-space bound includes square-square channel | **NO; explicit hypothesis excludes it** |
| reason for exclusion is bottom `3/16` theta mode | **literature / explicitly stated in proof** |
| Louvel square root first moment has linear main term | **literature** |
| current Sun theorem automatically kills exceptional theta spectrum | **NO; it retains/subtracts it explicitly** |
| Shimura/Waldspurger controls post-theta cusp spectrum | **literature / YES** |
| Shimura/Waldspurger makes physical Liouville theta coefficient small | **NO** |
| nonsquare real-quadratic/class-group root theorem directly applies | **NO; split/square discriminant** |
| auxiliary modulus average alone yields H4 fixed-log saving | **NO; theta main term survives** |
| projecting away theta without physical compensation is legal | **NO** |
| theta-centered signed relative-trace target (728.25) | **OPEN / sharp successor** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 16. Primary-source provenance

Primary sources read directly and cached under `outputs/G728/sources`:

1. **Andersen--Duke**, *Modular invariants for real quadratic fields and Kloosterman sums*, current corrected arXiv `1801.08174v2` PDF. G728 deliberately uses the current v2 rather than relying on the published version's erroneous regularization equivalence. Relevant points: Theorem 1.3; Theorem 2.2; proof of the Maass contribution where `lambda_0=3/16`, `u_0=y^{1/4}theta`, and square support is explicitly removed by the “not both squares” hypothesis.
2. **Benoît Louvel**, *The first moment of Salié sums*, arXiv `1107.5282v2`. Both PDF and primary TeX were inspected. Relevant points: root sum (1.3), exact Salié relation (1.4), Corollary 1.2, exceptional `3/16` discussion, Theorem 2.2 theta basis.
3. **Ehud Moshe Baruch -- Zhengyu Mao**, *Central value of automorphic L-functions*, arXiv `math/0301115`. Relevant to the cuspidal Shimura/Waldspurger package, not to the unary-theta exceptional vector.
4. **Qihang Sun**, *Uniform bounds for Kloosterman sums of half-integral weight, same-sign case*, arXiv `2309.05233`, current PDF dated 15 April 2025. Relevant point: Theorem 1.3 retains exceptional spectral terms explicitly; the strongest reformulation subtracts the eigenvalue `3/16` contribution.

Project comparison:

- Route362 candidate synthesis;
- hostile-certified Route345;
- G708 structural derivation;
- frozen hostile G715 post-analysis comparison.

No withdrawn/corrected result is used positively. No target average is introduced. No Lean/lake command was run. No push was performed. All G728 writes are under `outputs/G728`.

---

## Parent-facing conclusion

Route362's square-discriminant coordinate is spectrally meaningful, but in the opposite way from the optimistic first intuition.

The exact root condition

\[
(c_2-akghs)^2-4akghM=z^2
\]

is unary-theta support. Fourier-transforming quadratic roots gives Salié/half-integral Kloosterman indices that are **square-square on every physical Route362 tuple**. The best current plus-space theorem explicitly excludes this case because the lowest `3/16` theta mode survives; Louvel's first moment shows that the same square channel can carry a linear positive main term.

Therefore spectral orthogonality across an auxiliary root modulus does not itself expose a new negative logarithm. It first isolates a coherent theta main term carrying the exact root selector. Shimura/Waldspurger and modern Kuznetsov estimates are potentially strong only on the orthogonal cusp/continuous remainder.

A real spectral breakthrough now has a precise prerequisite: construct an exact physical theta-centered signed relative trace in which the complete exceptional theta contribution is either compensated or itself shown to have Liouville cancellation **before** positivity. No current theorem or project identity supplies that step.

\[
\boxed{\textbf{H4 remains OPEN. Goldbach remains OPEN.}}
\]
