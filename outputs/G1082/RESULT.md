# G1082 RESULT — parity-preserving insertion covariance after square deletion

Date: 2026-09-02  
Durable child: `goldbach-g1082-260901`  
Logical session: `s_a993020ad330863d33ee4ad0`

## Verdict

\[
\boxed{\textbf{NEW FULL-CENTERED LIOUVILLE CROSS-PRODUCT NORMAL FORM}}
\]

and

\[
\boxed{\textbf{THREE NEW FIXED-POWER TARGET/GCD EXCESS DELETIONS}}
\]

but

\[
\boxed{\textbf{NO FIXED }K\textbf{ POWER OR LOGARITHMIC BOUND FOR THE FINAL COVARIANCE.}}
\]

G1082 starts from the valid statewise part of frozen G1020 after its internal semiprime-square deletion.  For one fixed adversarial sufficiently large even target `N`, on a primitive determinant-gcd-descended M1 row write

\[
q_{j_2}=q_{j_1}+a_0\Delta,\qquad
b_{j_2}=b_{j_1}+r_*\Delta,
\]

with

\[
a_0b_j-q_jr_*=N_0,\qquad (a_0,r_*)=1,
\tag{1082.1}
\]

and hence

\[
q_{j_2}b_{j_1}-q_{j_1}b_{j_2}=N_0\Delta.
\tag{1082.2}
\]

After G1020's square layer is removed, put

\[
\gamma_K(n):=\beta_K^{\ne}(n)-\lambda_K.
\tag{1082.3}
\]

Here `beta_K^ne` is the true one-count prime-times-prime coefficient with the internal repeated-prime layer removed, and `lambda_K` is the inherited scalar one-point centering profile.  The hard covariance still contains

\[
\mu(q_1)\mu(q_2)\gamma_K(b_1)\overline{\gamma_K(b_2)}
\tag{1082.4}
\]

with the exact one-count, localizers, determinant/common-quotient chronology and every still-live kappa/root-number sign retained outside the displayed factor.

The main new G1082 facts are:

1. Let `lambda_L(n)=(-1)^{Omega(n)}` be the Liouville function.  Define the **Liouville-compensated centered insertion profile**
   \[
   \widetilde\gamma_K(n):=\lambda_L(n)\gamma_K(n).
   \tag{1082.5}
   \]
   Since `beta_K^ne` is supported on products of two distinct primes,
   \[
   \boxed{
   \widetilde\gamma_K(n)=\beta_K^{\ne}(n)-\lambda_K\lambda_L(n).
   }
   \tag{1082.6}
   \]

2. Define generalized crossed products for **every** zero/one/two-insertion state, not only the actual--actual level,
   \[
   \boxed{x_1:=q_2b_1,\qquad x_2:=q_1b_2.}
   \tag{1082.7}
   \]
   They always satisfy the fixed-target shift
   \[
   \boxed{x_1-x_2=N_0\Delta.}
   \tag{1082.8}
   \]
   On the physical Möbius support `q_i` is squarefree, so `mu(q_i)=lambda_L(q_i)`.  Complete multiplicativity then gives the exact identity
   \[
   \boxed{
   \mu(q_1)\mu(q_2)\gamma_K(b_1)\overline{\gamma_K(b_2)}
   =
   \lambda_L(x_1)\lambda_L(x_2)
   \widetilde\gamma_K(b_1)\overline{\widetilde\gamma_K(b_2)}.
   }
   \tag{1082.9}
   \]
   No coprimality assumption on `q_i,b_i` is needed for (1082.9).  This is the exact extension of G1020's parity-preserving actual--actual fusion to the **complete coherent centered product**.

3. The transformation does not fake parity breaking.  If (1082.6) is expanded and the zero-insertion term is isolated, then
   \[
   \lambda_L(x_1)\lambda_L(x_2)
   \lambda_L(b_1)\lambda_L(b_2)
   =\mu(q_1)\mu(q_2),
   \tag{1082.10}
   \]
   so the raw scalar Möbius/Mertens channel returns exactly.  Thus (1082.9) is useful only if `widetilde gamma_K` remains coherent until a gain is obtained.

4. G1082 proves a new exact target-gcd lemma.  On a fixed physical row let
   \[
   d_*:=(r_*,N_0).
   \tag{1082.11}
   \]
   From `(a_0,r_*)=1` and (1082.1),
   \[
   \boxed{(b_j,r_*)=d_*}
   \tag{1082.12}
   \]
   for every row point.  Therefore for every nonzero integer `Delta`,
   \[
   \boxed{
   (b_j,b_{j+\Delta})
   =d_*\left(\frac{b_j}{d_*},\Delta\right).
   }
   \tag{1082.13}
   \]

5. For any fixed small `theta>0`, the complete component with
   \[
   (r_*,N_0)>K^\theta
   \tag{1082.14}
   \]
   is
   \[
   \boxed{\ll ARK^{2-\theta+o(1)}.}
   \tag{1082.15}
   \]
   This is a state-counting deletion before any sign is used.

6. Frozen G623 supplies the primitive unit-root relation `(a_0,q_j)=1`.  Hence (1082.1) also gives the exact full-state identity
   \[
   \boxed{(q_j,b_j)=(q_j,N_0).}
   \tag{1082.16}
   \]
   Consequently the row-pair component on which either side has
   \[
   (q_i,b_i)>K^\theta
   \tag{1082.17}
   \]
   is likewise
   \[
   \boxed{\ll ARK^{2-\theta+o(1)}.}
   \tag{1082.18}
   \]
   Importantly, this deletion is valid for scalar counterterm states as well as actual semiprime insertions; it does not rely on opening `beta_K^ne`.

7. On the complement of (1082.14), the component with
   \[
   (b_1,b_2)>d_*K^\theta
   \tag{1082.19}
   \]
   is also
   \[
   \boxed{\ll ARK^{2-\theta+o(1)}.}
   \tag{1082.20}
   \]
   Therefore the surviving full-centered packet may impose
   \[
   d_*\le K^\theta,\qquad
   (q_i,b_i)\le K^\theta,\qquad
   (b_1,b_2)\le K^{2\theta}.
   \tag{1082.21}
   \]

8. Combining (1082.21) with the inherited low-common-gcd hard collar `(q_1,q_2)=K^{o(1)}`, the generalized crossed products satisfy the prime-wise elementary bound
   \[
   (x_1,x_2)
   \mid
   (q_1,q_2)(q_1,b_1)(q_2,b_2)(b_1,b_2),
   \tag{1082.22}
   \]
   and hence
   \[
   \boxed{(x_1,x_2)\le K^{4\theta+o(1)}.}
   \tag{1082.23}
   \]
   This is the first G1020-style almost-coprime crossed-product normal form that remains legal across the **zero/one/two centered insertion levels**, because the scalar levels are controlled by target-gcd state counting rather than by pretending they carry actual semiprime unit conditions.

These results sharpen the theorem interface but do not estimate the remaining covariance.  The surviving sign is now a Liouville parity correlation on almost-coprime crossed products with an exact macroscopic fixed-target shift, but its coefficient is the special compensated profile (1082.6).  Removing that profile by triangle inequality or a positive norm restores exactly the G841/G1019 scalar Mertens gate.

There is also a binding ancestry correction.  Frozen hostile G1078 (`1BBDB3...`) rejects G1018's claimed promotion of its local all-sector Ramanujan transform to a physical `ARK^2 Q^{-1}` deletion: the unfolded state was specialized to the physical locus before the physical one-count was restored.  Therefore G1082 **does not import G1020's G1018-dependent statement that the all-sector identity/local-density core has already been legally isolated.**  Equations (1082.1)--(1082.23) are statewise physical algebra/counting and survive this correction, but a whole-M1 theorem must apply them only after a legal physical two-delta recombination/restoration.

Thus the sharp successor is a **physical-first Liouville-compensated crossed-product covariance theorem** stated in Section 8 below.  G1082 does not prove that theorem.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Dependency gate and hostile ancestry correction

G1082 is not STRICT BLIND.  The following directly read project inputs were frozen/read-only when used:

```text
810D7D6CF67736884A55579C2806B57688DD610F6AB801085E5694204481DA34  outputs/G1020/RESULT.md
1BBDB38021C22DC22EB5B509F0BE5BA466512B0B560D2DD5FEFA16738D50874D  outputs/G1078/RESULT.md
13758A89E846565F65ADAFFF6E891692E3C360124C07E3DF0F309ED6FAC2BB86  outputs/G1019/RESULT.md
2474605B822623300E4341B6FE3B8171071609EEBDA950B36E024C49780F690B  outputs/G841/RESULT.md
69BAAB4BADFB397505FEF847C1F6CA8AC50B700B7BAB03F5F78A9904E75C130E  outputs/G623/RESULT.md
54976B7E58C124BAF65DA0C4BB326D084AEBFBEEC4D75A7FB3C2040EA1157022  outputs/G678/RESULT.md
0328C4CE3030C1B6D6717D94553CA39A7745D7C96142E6FEF66DA15BB93194E9  outputs/G560/RESULT.md
89455220C28F216B87849F4989EB9F89BE303FAC41F4B4F117FFDD3ACE7181FA  outputs/G1016/RESULT.md
C2F245649A32B28E94F8E1FF2EA04996BD4BE29C37DF6D23548396901512FBD8  outputs/G736/RESULT.md
```

Protocol SHA-256:

`67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.

Task SHA-256:

`7704EFFD9F75DE0CF489B5D0BC084720548B43A36105E65F6CE873E33860C6A7`.

During G1082, `outputs/G1079/RESULT.md` and `outputs/G1083/RESULT.md` appeared but were **not read-only**.  They were treated as unfinished sibling material and are not used positively in any G1082 claim.

### Binding hostile correction

G1078 proves that G1018's local unfolded transform is algebraically valid but its physical closure is not.  For an independently unfolded state the distinguished term is

\[
W(r_0/R)c_{c_1}(E_1)c_{c_2}(E_2),
\]

and becomes `W phi(c_1)phi(c_2)` only after imposing both physical equations `E_1=E_2=0`.  Taking an absolute value before the complete two-delta recombination and then restoring the physical one-count is exactly the transfer error isolated by G1016.

Accordingly G1082 separates two kinds of G1020 content:

- the square-support deletion and crossed-product affine identities are statewise physical statements whose proofs use G623-style physical row counts and remain available;
- the claim that an all-sector identity/local-density packet has already been legally isolated via G1018 is **not** imported.

No G1082 estimate below assumes the invalid shellwise `ARK^2` physical envelope.

---

## 2. Exact full-centered Liouville fusion

Let

\[
\lambda_{\rm L}(n):=(-1)^{\Omega(n)}
\]

be Liouville's completely multiplicative parity function.  This notation is kept distinct from the scalar semiprime centering profile `lambda_K`.

After the repeated-prime square layer is deleted, G1020 leaves

\[
\gamma_K=\beta_K^{\ne}-\lambda_K.
\]

Every integer in the support of `beta_K^ne` has exactly two distinct prime factors, so

\[
\lambda_{\rm L}(n)\beta_K^{\ne}(n)=\beta_K^{\ne}(n).
\tag{2.1}
\]

Define

\[
\widetilde\gamma_K:=\lambda_{\rm L}\gamma_K.
\]

Then (2.1) gives (1082.6) exactly.

On a state with `mu(q_1)mu(q_2) != 0`, both `q_i` are squarefree and therefore

\[
\mu(q_i)=\lambda_{\rm L}(q_i).
\tag{2.2}
\]

Now put `x_1=q_2b_1`, `x_2=q_1b_2`.  Complete multiplicativity gives

\[
\begin{aligned}
&\lambda_{\rm L}(x_1)\lambda_{\rm L}(x_2)
 \widetilde\gamma_K(b_1)\overline{\widetilde\gamma_K(b_2)}\\
&=\lambda_{\rm L}(q_2b_1)\lambda_{\rm L}(q_1b_2)
  \lambda_{\rm L}(b_1)\lambda_{\rm L}(b_2)
  \gamma_K(b_1)\overline{\gamma_K(b_2)}\\
&=\lambda_{\rm L}(q_1)\lambda_{\rm L}(q_2)
  \lambda_{\rm L}(b_1)^2\lambda_{\rm L}(b_2)^2
  \gamma_K(b_1)\overline{\gamma_K(b_2)}\\
&=\mu(q_1)\mu(q_2)
  \gamma_K(b_1)\overline{\gamma_K(b_2)}.
\end{aligned}
\]

This proves (1082.9).

### Important guardrail

No gcd hypothesis was used.  In particular the identity remains true on scalar counterterm states for which there is no actual semiprime factorization to which one could attach G623's physical cross-unit event.

The zero-insertion term makes the limitation transparent.  Expanding

\[
\widetilde\gamma_K=\beta_K^{\ne}-\lambda_K\lambda_{\rm L}
\]

and selecting `|lambda_K|^2 lambda_L(b_1)lambda_L(b_2)` gives, after the outer crossed-product parity is restored, exactly

\[
|\lambda_K|^2\mu(q_1)\mu(q_2).
\]

Thus the transformation does not prove a new Liouville/Chowla estimate and does not remove the Mertens channel.  Its value is theorem design: **all insertion levels now live in one exact fixed-shift coordinate without first splitting the centering.**

Classification: `proved_lemma / exact algebra`.

---

## 3. Exact affine target-gcd identities

Work on one fixed determinant gcd layer `e`.  Frozen G623 gives

\[
J_e\asymp Ke,\qquad
\#\{(a_0,c_0,k)\}_e\ll \frac{AR}{e^2}N^{o(1)},
\tag{3.1}
\]

and on the fixed-power-critical collar `e=K^{o(1)}`, `K_R=K^{1-o(1)}`.  For fixed `(a_0,c_0,k)` put

\[
r_*:=c_0+a_0k.
\tag{3.2}
\]

Then `(a_0,r_*)=1` and the row has

\[
q_j=q_0+a_0j,\qquad b_j=b_*+r_*j,
\tag{3.3}
\]

with (1082.1).

### Lemma 3.1 — target divisor in the row slope

Let

\[
d_*=(r_*,N_0).
\]

Modulo `r_*`, (1082.1) gives

\[
a_0b_j\equiv N_0\pmod{r_*}.
\]

Since `(a_0,r_*)=1`, multiplication by `a_0` is a unit modulo `r_*`, so

\[
(b_j,r_*)=(N_0,r_*)=d_*.
\]

Now

\[
b_{j+\Delta}=b_j+r_*\Delta.
\]

Write `b_j=d_*B`, `r_*=d_*R_*`.  The preceding equality implies `(B,R_*)=1`.  Therefore

\[
\begin{aligned}
(b_j,b_{j+\Delta})
&=(b_j,r_*\Delta)\\
&=d_*(B,R_*\Delta)\\
&=d_*(B,\Delta),
\end{aligned}
\]

which proves (1082.13).

### Lemma 3.2 — own modulus/value gcd is target-forced

Frozen G623 supplies `(a_0,q_j)=1` on the primitive live row.  Reducing (1082.1) modulo `q_j` gives

\[
a_0b_j\equiv N_0\pmod{q_j}.
\]

Hence

\[
(q_j,b_j)=(q_j,N_0).
\]

This is an exact statewise identity.  It is stronger for G1082 than the older actual-semiprime nonunit deletion because it remains meaningful on the scalar counterterm levels.

Classification: `proved_lemma / exact algebra from frozen primitive row geometry`.

---

## 4. Fixed-power deletion of large `(r_*,N_0)`

Fix `0<theta<1` and put

\[
H=K^\theta.
\]

For fixed `(a_0,c_0)`, the variable `k` runs through an interval of length `K_R=K^{1-o(1)}` and

\[
r_*=c_0+a_0k,\qquad (a_0,c_0)=1.
\]

If `d|r_*`, then `(d,a_0)=1`.  For each divisor `d|N_0` with `d>H`, the congruence

\[
c_0+a_0k\equiv0\pmod d
\]

therefore occupies one residue class modulo `d`.  Hence the number of `k` with `(r_*,N_0)>H` is at most

\[
\sum_{\substack{d|N_0\\d>H}}
\left(\frac{K_R}{d}+1\right)
\ll K_RH^{-1}N^{o(1)}.
\tag{4.1}
\]

Here only the standard divisor bound for a polynomial-size integer is used.

For every bad `k` bound both centered row factors and all fixed-complexity inherited weights pointwise by `N^{o(1)}` and pay all `J_e^2` row pairs.  Using G623's `(a_0,c_0)` count,

\[
\begin{aligned}
\mathcal S_{d_*>H,e}
&\ll
\frac{A^2}{e^2}
\frac{K_R}{H}
J_e^2N^{o(1)}\\
&\ll
\frac{A^2K_R}{e^2}
\frac{(Ke)^2}{H}N^{o(1)}\\
&\ll ARK^2H^{-1}N^{o(1)}.
\end{aligned}
\tag{4.2}
\]

Restoring the fixed-power-critical `e=K^{o(1)}` family costs only `N^{o(1)}`.  Thus

\[
\boxed{
\mathcal S_{(r_*,N_0)>K^\theta}
\ll ARK^{2-\theta+o(1)}.
}
\tag{4.3}
\]

No physical sign is used in this bound.  After the sparse component is isolated, all signs may be discarded on this component and are never reused.

Classification: `proved_lemma / new fixed-power component deletion`.

---

## 5. Fixed-power deletion of large own gcd `(q_j,b_j)`

From Lemma 3.2,

\[
(q_j,b_j)=(q_j,N_0).
\]

Fix an outer `(a_0,c_0,k)` state.  If a divisor `d|N_0`, `d>H`, divides `q_j`, then `(d,a_0)=1` and

\[
q_0+a_0j\equiv0\pmod d
\]

has one residue class modulo `d`.  Thus among `J_e` row points the number with `(q_j,b_j)>H` is

\[
\ll J_eH^{-1}N^{o(1)}.
\tag{5.1}
\]

The number of ordered row pairs for which either endpoint is bad is therefore

\[
\ll J_e^2H^{-1}N^{o(1)}.
\tag{5.2}
\]

Multiplying by the fixed-`e` outer count (3.1),

\[
\boxed{
\mathcal S_{\max_i(q_i,b_i)>K^\theta}
\ll ARK^{2-\theta+o(1)}.
}
\tag{5.3}
\]

This is a genuinely **full-centered** deletion.  It does not require `beta_K^ne(b_i)` to be nonzero and therefore controls the zero-insertion counterterm states which could not be assigned an actual physical semiprime unit condition.

Classification: `proved_lemma / new fixed-power component deletion`.

---

## 6. Fixed-power deletion of excess common `b` gcd

Now restrict to `(r_*,N_0)=d_*\le H`.  By (1082.13), for fixed `j` and nonzero `Delta`,

\[
(b_j,b_{j+\Delta})>d_*H
\]

implies

\[
\left(\frac{b_j}{d_*},\Delta\right)>H.
\]

Every such `Delta` has a divisor `s>H` with

\[
s\mid b_j/d_*,\qquad s\mid\Delta.
\]

For `|Delta|\ll J_e`, divisor-union counting gives

\[
\#\{\Delta:(b_j,b_{j+\Delta})>d_*H\}
\ll
\sum_{\substack{s|b_j/d_*\\s>H}}
\left(\frac{J_e}{s}+1\right)
\ll J_eH^{-1}N^{o(1)}.
\tag{6.1}
\]

Summing over `j` gives `J_e^2H^{-1}N^{o(1)}` ordered row pairs.  Restoring the fixed-`e` outer family therefore yields

\[
\boxed{
\mathcal S_{(b_1,b_2)>d_*K^\theta}
\ll ARK^{2-\theta+o(1)}.
}
\tag{6.2}
\]

The same proof includes the large-separation subset; no cancellation from small `Delta` is being used.

Combining Sections 4--6, outside a total fixed-power error one may impose

\[
(r_*,N_0)\le H,
\quad
(q_i,b_i)\le H,
\quad
(b_1,b_2)\le H^2.
\tag{6.3}
\]

Classification: `proved_lemma / new fixed-power component deletion`.

---

## 7. Almost-coprime crossed products for the complete centered packet

The inherited hard low-shared M1 core has

\[
(q_1,q_2)=K^{o(1)}.
\tag{7.1}
\]

For arbitrary positive integers the elementary prime-wise inequality

\[
(ab,cd)\mid(a,c)(a,d)(b,c)(b,d)
\tag{7.2}
\]

holds.  Apply it to

\[
a=q_2,\quad b=b_1,\quad c=q_1,\quad d=b_2.
\]

Then

\[
(x_1,x_2)\mid
(q_1,q_2)(q_2,b_2)(b_1,q_1)(b_1,b_2).
\tag{7.3}
\]

On (6.3) and (7.1),

\[
\boxed{
(x_1,x_2)\le H^4K^{o(1)}=K^{4\theta+o(1)}.
}
\tag{7.4}
\]

Since `theta>0` may be chosen arbitrarily small before a future fixed-power theorem, the full coherent centered survivor has an arbitrarily thin crossed-product common-gcd collar.

This statement must not be confused with G1020's stronger exact actual--actual identity `(x_1,x_2)=(q_1,q_2)`, which used actual distinct-semiprime own/cross-unit and no-shared-prime support.  G1082's (7.4) is weaker numerically but applies legally to the **zero/one/two insertion packet** because all missing unit information was replaced by statewise target-gcd deletions.

Classification: `proved reduction`.

---

## 8. Sharp successor theorem after G1082

The requested final covariance is still open.  The cleanest theorem interface is now the following.

> **Physical-first Liouville-compensated crossed-product covariance theorem (G1082-LC).**  Fix one compact strict-M1 cell and one sufficiently large adversarial even target `N`.  First perform the legal physical two-delta/common-one-count recombination required by hostile G1016/G1078; do not assign a physical `ARK^2` envelope to an independently unfolded shell.  On the resulting physical large-separation low-excess packet, delete the G1020 square layer and the G1082 components (1082.14), (1082.17), (1082.19).  Retain every exact one-count/gcd/localizer/circle factor and every kappa/root-number sign still live at this chronology.  Put
> \[
> x_1=q_2b_1,\quad x_2=q_1b_2,\quad
> \widetilde\gamma_K=\beta_K^{\ne}-\lambda_K\lambda_{\rm L}.
> \]
> Then for some fixed `delta>0`, prove
> \[
> \boxed{
> \left|
> \sum_{X\in\mathscr X_{1082}}
> W_X
> \lambda_{\rm L}(x_{1,X})\lambda_{\rm L}(x_{2,X})
> \widetilde\gamma_K(b_{1,X})
> \overline{\widetilde\gamma_K(b_{2,X})}
> \right|
> \ll ARK^{2-\delta}N^{o(1)}.
> }
> \tag{1082.LC}
> \]
> The sum keeps
> \[
> x_1-x_2=N_0\Delta,
> \quad |\Delta|>K^{1-\epsilon},
> \quad gh_{q_1}(\Delta)\le K^{\eta+o(1)},
> \quad (x_1,x_2)\le K^{4\theta+o(1)}.
> \]
> The gain must be obtained **before** expanding `widetilde gamma_K` into actual/scalar insertion terms and before any positive norm erases the compensated profile.

By the exact identity (1082.9), theorem (1082.LC) is exactly a Mertens-safe re-expression of the remaining centered physical covariance, not a generic arbitrary-coefficient strengthening.

A future proof may exploit the prescribed factorizations `x_1=q_2b_1`, `x_2=q_1b_2`, the almost-coprime collar, the macroscopic fixed-target difference, or a relative-trace/dispersion mechanism.  What it may **not** do is:

1. expand the zero/one/two insertion levels and bound them separately at power strength;
2. replace `widetilde gamma_K` by an arbitrary positive `L^2` vector and later reuse centering;
3. claim that Liouville fusion itself supplies a second parity sign;
4. use G1018's rejected unfolded-shell physical one-count restoration.

No frozen audited theorem read by G1082 proves (1082.LC).

---

## 9. Diagnostics

`outputs/G1082/CHECKER.py` is stdlib-only.  The recorded run checks:

- 5,000 exact full-centered Liouville cross-product identities with arbitrary integer stand-ins for the centered amplitudes;
- 5,998 random primitive affine determinant/gcd identities;
- 800 exact divisor-union bounds for the `Delta`-gcd deletion;
- 800 exact target-gcd `k`-family union bounds;
- 5,000 exact own-gcd identities `(q_j,b_j)=(q_j,N_0)` on primitive unit-root rows;
- 5,000 prime-wise crossed-product gcd product bounds.

Recorded headline:

```text
G1082_CHECKER_PASS
```

These computations are diagnostics only.  The asymptotic component bounds are proved by the divisor-counting arguments in Sections 4--6.

---

## 10. Claim ledger

| Claim | G1082 status |
|---|---|
| G1020 internal semiprime square-support lemma | **retained only on legally restored physical rows; no G1018 all-sector restoration imported** |
| G1020 actual--actual crossed-product shift/parity algebra | **frozen + independently rederived** |
| G1018 all-sector unfolded-to-physical `Q^-1` closure | **REJECTED by frozen hostile G1078** |
| full-centered Liouville-compensated identity (1082.9) | **NEW PROVED LEMMA** |
| Liouville fusion creates a fresh independent parity cancellation | **NO / REFUTED by exact zero-insertion recovery** |
| `(b_j,r_*)=(N_0,r_*)` | **NEW PROVED LEMMA** |
| `(b_j,b_{j+Delta})=d_*(b_j/d_*,Delta)` | **NEW PROVED LEMMA** |
| `(q_j,b_j)=(q_j,N_0)` on primitive unit-root row | **NEW PROVED LEMMA** |
| `(r_*,N_0)>K^theta` component | **NEW fixed-power deletion `K^-theta+o(1)`** |
| either own gcd `(q_i,b_i)>K^theta` | **NEW fixed-power deletion `K^-theta+o(1)`** |
| excess common `b` gcd `(b_1,b_2)>d_*K^theta` | **NEW fixed-power deletion `K^-theta+o(1)`** |
| full-centered crossed products may satisfy `(x_1,x_2)<=K^(4theta+o(1))` | **NEW PROVED REDUCTION** |
| final G1082-LC covariance has fixed `K` power | **OPEN** |
| final covariance has a fixed logarithmic saving | **OPEN** |
| M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. External-source and chronology audit

G1082 uses **no external literature theorem positively** in a new claim.  All new positive statements are elementary complete-multiplicativity, affine gcd algebra, divisor-union counting, and restoration against frozen physical family counts.

No target average is introduced.  No physical sign is reused after a positive bound.  The new sparse gcd components are selected first, then bounded absolutely, and their signs are never invoked again.  The remaining covariance retains the exact centered insertion profile and all still-live physical signs until any future decisive gain.

No Lean/lake command was run.  No push was performed.  All G1082 writes are confined to `outputs/G1082`.

## Parent-facing bottom line

G1020's crossed-product idea can be extended through the scalar counterterms without splitting centering.  The right exact device is not another Möbius factor but Liouville parity:

\[
\widetilde\gamma_K=\beta_K^{\ne}-\lambda_K\lambda_{\rm L},
\]

for which the complete centered covariance becomes a fixed-shift Liouville correlation on

\[
x_1=q_2b_1,\qquad x_2=q_1b_2,
\qquad x_1-x_2=N_0\Delta.
\]

The zero-insertion Mertens channel is still present exactly if this compensated profile is expanded, so the transformation is not a proof by itself.  However G1082 adds a genuine structural cleanup which was missing from G1020: even scalar counterterm states have target-forced gcds.  Large `(r_*,N_0)`, large own `(q_i,b_i)`, and excess `(b_1,b_2)` gcd layers are each `K^{-theta+o(1)}` sparse on the full physical ledger.  After those deletions the **complete** insertion packet, not just actual--actual states, has almost-coprime crossed products `(x_1,x_2)<=K^{4theta+o(1)}`.

The remaining theorem is therefore narrower: prove one physical-first, fixed-target, large-separation, low-excess Liouville-compensated crossed-product covariance before expanding the compensated profile.  That theorem is not currently proved.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]
