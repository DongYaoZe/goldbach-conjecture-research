# G404 RESULT — Baker Type-II residual absorption gives a uniform `R^{-11/48}` gain and closes the post-G396 one-medium collar

Date: 2026-08-30  
Durable child: `goldbach-g404-260830`  
Logical session: `s_e3e5b80cb9c993820c75d5f4`

## Verdict

**POSITIVE NEW THEOREM-INTERFACE LEMMA / CANDIDATE COMPONENT CLOSURE. Independent hostile duplication is required before parent promotion. Goldbach remains OPEN.**

Start from exactly the post-G396 selector-compressed primitive squarefree one-medium residual

\[
\boxed{
\frac7{13}<\beta<\frac{13}{24},
\qquad
1-\beta\le\tau\le12\beta-6,
}
\tag{404.1}
\]

with

\[
Q=N^{1/2},\qquad P=N^\tau,\qquad R=N^\rho,
\qquad \rho=\beta-\tau,
\]

and the fixed-target reciprocal family schematically

\[
\sum_{q\sim Q}\mu(q)
\sum_{r\sim R}\kappa(r)
\sum_{p\sim P\atop p\ {m prime}}
(\log p)W(q,r,p)
 e_q(A_q\overline{rp}).
\tag{404.2}
\]

G396 observed that if Baker's prime theorem is applied **after freezing `r`**, its critical second term is

\[
QP^{11/12}R,
\]

and a replacement

\[
QP^{11/12}R^{1-\sigma}
\]

would close the collar whenever

\[
\sigma>
\frac{12\beta-6-\tau}{12(\beta-\tau)}.
\tag{404.3}
\]

The required value is uniformly below `1/24`, approaching `1/24` only at the limiting corner `beta -> 13/24^-`, `tau -> 1-beta`.

G404 obtains a much stronger gain **without assuming any factorization of `r`**. The key is to reopen Baker's own Heath–Brown Type-II decomposition and insert the full signed residual **before** Baker's Hölder/reciprocal-energy step.

For every Type-II block `p=mn`, absorb `r` into the shorter HB variable:

\[
\boxed{u=rm.}
\]

Then Baker 2012 Lemmas 9 and 10, applied to the new two-variable reciprocal sum in `(u,n)`, give the exact four-term bound

\[
Q^{9/8}(PR)^{3/4}
+QP^{11/12}R^{3/4}
+QP^{7/8}R
+Q^{7/8}PR,
\tag{404.4}
\]

up to `N^{o(1)}` and the already-audited smooth/gcd/frequency restoration.

Throughout (404.1), every term in (404.4) is bounded by

\[
\boxed{
QP^{11/12}R^{37/48}N^{o(1)}.
}
\tag{404.5}
\]

Hence the requested Baker-compatible residual gain is achieved with

\[
\boxed{
\sigma=\frac{11}{48},
}
\tag{404.6}
\]

which is far stronger than `1/24`.

The limiting term in this four-term envelope is `QP^(7/8)R`; at the formal corner

\[
(\beta,\tau)=\left(\frac{13}{24},\frac{11}{24}\right)
\]

its effective residual gain relative to Baker's `QP^(11/12)R` is exactly `R^{-11/48}`. Thus `11/48` is the **sharp uniform sigma certified by this particular four-term derivation**; no global optimality claim is made.

Baker's Type-I pieces may still restore `r` absolutely. Their actual pre-envelope bounds remain power-saving on every fixed-margin cell with `beta<13/24`. Prime powers are also power-saving. Nonprimitive phase descent either improves all four Baker-energy powers or, after sufficiently deep descent, is trivially negligible.

Therefore, **conditional on the already-stated G396/Route162 starting anatomy and its smooth selector-compression interface, the entire remaining one-medium collar (404.1) is deleted with a fixed power saving on every fixed-margin cell.**

This does **not** delete the separate all-tiny survivor, does not establish a whole-H5 theorem, and does not prove Goldbach.

---

## 1. Why the old `R` loss was artificial at Type II

The earlier Baker mapping treated `r` as an outer parameter. For each fixed residual one applied Baker Theorem 2 to

\[
\sum_{p\sim P\atop p\ {m prime}}
(\log p)e_q(A_q\bar r\bar p),
\]

then restored

\[
\sum_{r\sim R}|\kappa(r)|=R N^{o(1)}.
\]

This produces

\[
Q^{11/10}P^{4/5}R+QP^{11/12}R.
\tag{404.7}
\]

The second term is critical precisely on the G396 upper collar.

But Baker's primary proof shows that `QP^(11/12)` is not an indivisible prime-only object. It arises from the **Type-II reciprocal energy** after Heath–Brown decomposition. The signed residual can be inserted before that energy estimate.

This is the new opening.

---

## 2. Primary Baker source and the exact proof ingredients

Primary source independently inspected:

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. **156.4** (2012), 351–372.

Cached primary PDF SHA-256:

`2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`.

### 2.1 Heath–Brown decomposition

Printed pp.361–362, equations (2.24)–(2.25). Baker decomposes a `Lambda` sum over an interval `x<n<=(1+delta)x` into `O((log x)^6)` Type-I and Type-II sums.

A Type-II block has

\[
S_{II}(q,a)
=\sum_{m\sim M_0}\sum_{n\sim N_0}
 a_m b_n f(mn),
\tag{404.8}
\]

with divisor-bounded coefficients,

\[
M_0N_0\asymp x,
\]

and, after Baker chooses the Heath–Brown parameter `lambda=1/3` and uses symmetry,

\[
\boxed{x^{1/2}\lesssim N_0\lesssim x^{2/3},\qquad M_0\le N_0.}
\tag{404.9}
\]

For G404, `x=P` and

\[
f(mn)=e_q(A_q\bar r\overline{mn}).
\]

### 2.2 Baker Lemma 9

Printed p.363. Let `J_K(q)` count

\[
\bar n_1+\bar n_2\equiv\bar n_3+\bar n_4\pmod q,
\qquad 1\le n_i\le K.
\]

For `M_0,N_0<=q` and primitive numerator,

\[
\boxed{
|S_{II}(q,a)|
\ll q^{1/8+\varepsilon}(M_0N_0)^{1/2}
J_{M_0}(q)^{1/8}J_{N_0}(q)^{1/8}.
}
\tag{404.10}
\]

Baker explicitly states that the prime-modulus restriction in Garaev's source proof is irrelevant here.

### 2.3 Baker Lemma 10

Printed p.363:

\[
\boxed{
\sum_{q\sim Q}J_K(q)
\ll (K^2Q+K^4)K^\varepsilon.
}
\tag{404.11}
\]

Baker's Lemma 11 is obtained from (404.10)–(404.11) by Hölder.

### 2.4 Where `11/12` actually enters

In Baker's proof of Theorem 2, printed pp.363–364, Lemma 11 gives the Type-II envelope

\[
Q^{9/8}P^{3/4}+QP^{3/4}N_0^{1/4}.
\]

The Type-II upper range `N_0<=P^(2/3)` turns the second term into

\[
QP^{11/12}.
\]

This is the critical `11/12`.

By contrast, Baker's Type-I Case 2 before the final common display is bounded by

\[
Q^{9/8}P^{3/4}+Q^{11/10}P^{4/5}.
\tag{404.12}
\]

Thus the critical `QP^(11/12)` can be attacked specifically at Type II; Type I need not be altered.

---

## 3. Reusable two-variable Baker-energy lemma

### Lemma G404.A

Let `U,V<=Q`. Let `alpha_u,beta_v` be divisor-bounded complex coefficients on dyadic intervals. Then uniformly in arbitrary integer moduli `q~Q` and primitive numerators,

\[
\boxed{
\begin{aligned}
&\sum_{q\sim Q}\max_{(a,q)=1}
\left|
\sum_{u\sim U}\sum_{v\sim V\atop(uv,q)=1}
\alpha_u\beta_v e_q(a\overline{uv})
\right|\\
&\quad\ll N^{o(1)}\Big[
Q^{9/8}(UV)^{3/4}
+Q U^{3/4}V
+Q UV^{3/4}
+Q^{7/8}UV
\Big].
\end{aligned}
}
\tag{404.13}
\]

### Proof

Apply Baker Lemma 9 to each `q`. Dyadic intervals may be enlarged to the corresponding initial intervals in the `J_K` counts. Sum over `q` and use Hölder:

\[
\sum_{q\sim Q}J_U(q)^{1/8}J_V(q)^{1/8}
\le
Q^{3/4}
\left(\sum J_U\right)^{1/8}
\left(\sum J_V\right)^{1/8}.
\]

By Baker Lemma 10,

\[
\left(\sum J_U\right)^{1/8}
\ll N^{o(1)}(U^{1/4}Q^{1/8}+U^{1/2}),
\]

and similarly for `V`. Multiplying by the Lemma-9 prefactor

\[
Q^{1/8}(UV)^{1/2}
\]

and expanding gives the four terms in (404.13). QED.

This is an internally proved corollary of the cited primary Baker lemmas; it is not a conjectural external theorem.

---

## 4. Absorb the whole signed residual before energy

In one G404 Type-II block write

\[
p=mn,
\qquad m\sim M_0,\quad n\sim N_0,
\qquad M_0N_0\asymp P,
\]

with (404.9).

The phase is

\[
e_q(A_q\overline{rmn}).
\]

Set

\[
\boxed{u=rm,\qquad U=RM_0,\qquad V=N_0.}
\tag{404.14}
\]

Then the coefficient on `u` becomes

\[
\boxed{
c_u=\sum_{rm=u}\kappa(r)a_m\,\omega(r,m),
}
\tag{404.15}
\]

where `omega` denotes the one-variable pieces of the smooth/tensor-separated Route125 and selector weights.

Because

\[
|\kappa(r)|=|\mu*\mu(r)|\le\tau(r)
\]

and Baker's `a_m` is divisor-bounded,

\[
|c_u|\le u^{o(1)}.
\tag{404.16}
\]

No lower bound on `omega(r)` or factorability of `r` appears. In particular, **prime residuals are fully included.**

### Smooth-coupling audit

The one-medium selector from G396/Route162 makes the selected medium tag unique; on the surviving one-medium fiber the residual support is a one-variable condition on `r`. The remaining smooth factor `log p/log(pr)` and Route125 amplitudes are handled by the same smooth Mellin/tensor separation already used in G396.

For example, a product Mellin twist becomes

\[
m^{it}=(u/r)^{it}=u^{it}r^{-it},
\]

so the `r`-part remains inside `c_u` and the `u` factor is still one-variable. Thus (404.15) is legitimate after tensor separation; no hidden dependence on the other HB variable is introduced.

---

## 5. Literal length hypotheses are satisfied

Write

\[
N_0=N^\eta.
\]

From (404.9),

\[
\boxed{\tau/2\le\eta\le2\tau/3.}
\tag{404.17}
\]

Then

\[
V=N^\eta,
\qquad
U=RM_0=N^{\beta-\eta},
\qquad
UV=RP=N^\beta.
\tag{404.18}
\]

On the G404 collar,

\[
V\le N^{2\tau/3}<N^{1/3},
\]

while

\[
U\le N^{\beta-\tau/2}
\le N^{3\beta/2-1/2}
<N^{5/16}.
\tag{404.19}
\]

Both are therefore strictly shorter than

\[
Q=N^{1/2}.
\]

So Baker Lemma 9 applies literally on the primitive root; no theorem-range extrapolation is used.

---

## 6. Exact Type-II exponent ledger

Apply Lemma G404.A with (404.18). The four physical powers are

\[
\boxed{E_A=\frac9{16}+\frac{3\beta}{4},}
\tag{404.20}
\]

\[
\boxed{E_B(\eta)=\frac12+\frac{3\beta}{4}+\frac\eta4,}
\tag{404.21}
\]

\[
\boxed{E_C(\eta)=\frac12+\beta-\frac\eta4,}
\tag{404.22}
\]

\[
\boxed{E_D=\frac7{16}+\beta.}
\tag{404.23}
\]

Using (404.17),

\[
E_B\le\frac12+\frac{3\beta}{4}+\frac\tau6,
\tag{404.24}
\]

\[
E_C\le\frac12+\beta-\frac\tau8.
\tag{404.25}
\]

At the limiting upper beta face, their worst hostile landmarks are

\[
E_A\to\frac{31}{32},
\qquad
E_B\to\frac{95}{96},
\qquad
E_C\to\frac{63}{64},
\qquad
E_D\to\frac{47}{48}.
\tag{404.26}
\]

Hence all four have a genuine fixed-power saving on every fixed-margin cell in (404.1).

---

## 7. Stronger result in exactly the requested `sigma` language

From `M_0=P/N_0` and (404.17), (404.13) may be enveloped by

\[
\boxed{
Q^{9/8}(PR)^{3/4}
+QP^{11/12}R^{3/4}
+QP^{7/8}R
+Q^{7/8}PR.
}
\tag{404.27}
\]

We compare each term to

\[
\boxed{QP^{11/12}R^{37/48}.}
\tag{404.28}
\]

### Term 1

Need

\[
Q^{1/8}P^{-1/6}R^{-1/48}\le1,
\]

i.e.

\[
P^8R\ge Q^6.
\]

On exponent scale this is

\[
\beta+7\tau\ge3.
\]

Since `tau>=1-beta`, the left minus `3` is at least

\[
4-6\beta>0.
\]

### Term 2

It is already stronger than (404.28) by

\[
R^{-1/48}.
\]

### Term 3 — the limiting one

Need

\[
P^{-1/24}R^{11/48}\le1,
\]

i.e.

\[
P^2\ge R^{11}.
\]

This is exactly

\[
13\tau\ge11\beta.
\]

But `tau>=1-beta`, so it follows from

\[
13(1-\beta)\ge11\beta
\iff
\beta\le\frac{13}{24}.
\]

### Term 4

Need

\[
P^4R^{11}\le Q^6,
\]

i.e.

\[
11\beta-7\tau\le3.
\]

At the worst lower `tau=1-beta`, this asks

\[
18\beta-7\le3,
\]

which follows already from `beta<5/9`, hence throughout G404.

Therefore

\[
\boxed{
\mathcal T_{II}
\ll QP^{11/12}R^{37/48}N^{o(1)}.
}
\tag{404.29}
\]

Relative to Baker's old second term,

\[
QP^{11/12}R,
\]

this is

\[
\boxed{R^{-11/48}.}
\]

Thus

\[
\boxed{\sigma=11/48.}
\]

At the formal limiting lower edge

\[
\beta=13/24,\qquad \tau=1-\beta=11/24,
\]

Term 3 has equality in `P^2=R^11`; its effective sigma is exactly `11/48`. Hence this is the sharp uniform value delivered by the present four-term estimate.

Since

\[
\frac{11}{48}>\frac1{24},
\]

G396's requested residual gain is exceeded by a wide margin.

---

## 8. Baker Type I is already safe after absolute residual restoration

The new insertion is only needed for Type II.

### Type-I Case 1

Baker's actual bound is

\[
Q^{11/10}P^{4/5}.
\]

Restore `r` absolutely:

\[
Q^{11/10}P^{4/5}R.
\]

The physical exponent is

\[
E_{I,1}
=\frac{11}{20}+\beta-\frac\tau5.
\tag{404.30}
\]

This is largest at `tau=1-beta`, where

\[
E_{I,1}\le\frac7{20}+\frac{6\beta}{5}<1
\]

for every fixed positive margin below `beta=13/24`.

Equality occurs only at the excluded limiting face `beta=13/24`; no endpoint theorem is claimed.

### Type-I Case 2

Before Baker loosens everything into the Theorem-2 common envelope, the relevant extra term is

\[
Q^{9/8}P^{3/4}.
\]

After residual restoration,

\[
E_{I,2}
=\frac9{16}+\beta-\frac\tau4
\le\frac5{16}+\frac{5\beta}{4}
<\frac{95}{96}+o(1).
\tag{404.31}
\]

Thus Type I does not reopen the collar.

The `SI'` logarithmic variant is handled by Baker's stated partial-summation reduction and only changes logarithmic factors.

---

## 9. Genuine-prime versus `Lambda`: prime powers are negligible

The selected Route139/G396 prime carries the genuine weight `log p`. Replace it by a `Lambda` sum in the same smooth dyadic interval and subtract prime powers.

The prime-power support has cardinality `P^(1/2+o(1))`. Even restoring `q` and `r` trivially gives

\[
QRP^{1/2}N^{o(1)},
\]

whose exponent is

\[
E_{pp}=\frac12+\beta-\frac\tau2.
\]

Since `tau>=1-beta`,

\[
E_{pp}\le\frac{3\beta}{2}<\frac{13}{16}.
\tag{404.32}
\]

So the Heath–Brown use of `Lambda` is legitimate and the prime-power correction is negligible.

No condition that `r` have many factors is used anywhere.

---

## 10. Nonprimitive phase descent does not create a new bad branch

Let

\[
D=(A_qj,q)=N^{\lambda+o(1)},
\qquad q=Dq'.
\]

After exact descent, the numerator is primitive modulo `q'`.

### 10.1 Descended modulus still long enough

If

\[
U,V\le q',
\]

apply Lemma G404.A to the `q'` family. Since the number of descended moduli is `Q/D`, the four positive powers of `Q` in (404.13) improve by respectively

\[
N^{-9\lambda/8},
\quad N^{-\lambda},
\quad N^{-\lambda},
\quad N^{-7\lambda/8}.
\]

So descent helps.

### 10.2 Deep descent

If

\[
q'<\max(U,V),
\]

then from (404.19) and `V<N^(1/3)` one necessarily has

\[
\lambda>\frac16.
\]

Use the trivial full descended-family bound

\[
(Q/D)UVN^{o(1)}
=N^{1/2-\lambda+\beta+o(1)}.
\]

Then

\[
1/2-\lambda+\beta
<1/3+\beta
<7/8.
\tag{404.33}
\]

Thus deep descent is strongly power-saving.

As in G396, divisors `D|A_qj`, dyadic gcd cells, and the material-frequency family have only `N^{o(1)}` aggregate multiplicity. The fixed Goldbach target remains pointwise; no average over `N` appears.

---

## 11. Why the newer complete-Kloosterman literature is not the source of the gain

The task asked for current reciprocal/bilinear literature as well. The following were checked:

- Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, GAFA (published 21 Aug 2026);
- Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311;
- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177;
- Bettin–Chandee and Maynard primary sources already used elsewhere in the project.

The Pascadi / Blomer–Pascadi results concern bilinear forms in **complete Kloosterman sums** for a fixed modulus. Completing the G404 incomplete reciprocal variable introduces an additional Fourier variable and a Kloosterman kernel such as `S(h,A bar r;q)`; the varying inverse image `bar r mod q` is not a short interval variable of those theorems. No direct `R^{-sigma}` attachment follows by substitution.

Wright's partially fixed factor is a fixed denominator/progression-modulus factor, not the varying signed residual in `overline{rp}`. Maynard's factorization is likewise of the physical progression modulus.

These mismatches remain valid, but they are no longer obstructions: the needed gain is already obtained inside Baker's original Type-II energy.

No theorem from withdrawn DRZ arXiv:2601.00292v1 is used.

---

## 12. Exact finite checker

`outputs/G404/check_g404.py` is dependency-free and checks:

1. coefficient-by-reciprocal-residue equality before and after exact `u=rm` absorption on several finite moduli;
2. the exact limiting energy landmarks
   \[
   31/32,\ 95/96,\ 63/64,\ 47/48;
   \]
3. the exact `sigma=11/48` envelope inequalities;
4. the G396 required sigma is `<1/24` on sampled rational open cells;
5. all Type-I, Type-II, and prime-power exponents remain `<1` on a dense exact-rational hostile scan.

Draft-time output:

```text
exact absorption identity: PASS
sampled minimum effective sigma: 91/396 0.2297979797979798
uniform certified sigma: 11/48 0.22916666666666666
G396 required limiting sigma: 1/24 0.041666666666666664
limiting energy landmarks: 31/32, 95/96, 63/64, 47/48
G404 checks passed
```

The numerical grid is only a guardrail. The theorem uses the exact symbolic inequalities in Sections 6–10.

---

## 13. Classification and scope

- Baker Lemmas 9–10 and the relevant Heath–Brown ranges: **literature, independently primary-audited**;
- Lemma G404.A, equation (404.13): **proved lemma from Baker 9–10 + Hölder**;
- exact `u=rm` residual absorption with divisor-bounded coefficient: **proved algebraic lemma**;
- legal Type-II lengths `U,V<Q`: **proved exponent check**;
- Type-II envelope (404.27): **proved from Lemma G404.A**;
- uniform Baker-compatible residual gain `sigma=11/48`: **proved theorem-interface consequence inside the stated G404 collar**;
- Type-I restoration: **proved from Baker's actual pre-envelope proof bounds**;
- prime-power error: **proved trivial bound**;
- nonprimitive phase descent: **proved harmless by the two-branch ledger above**;
- deletion of the full post-G396 one-medium collar, conditional on the stated G396/Route162 selector-compressed starting anatomy: **candidate component closure; hostile duplicate required**;
- deletion of the all-tiny core: **NO**;
- complete H5: **NO**;
- Goldbach conjecture: **OPEN**.

## Parent-facing reusable statement

> **G404 Baker-Type-II residual-absorption lemma.**  
> In the selector-compressed primitive squarefree one-medium Route162/G396 anatomy with
> \[
> 7/13<\beta<13/24,
> \quad 1-\beta\le\tau\le12\beta-6,
> \quad Q=N^{1/2},\ P=N^\tau,\ R=N^{\beta-\tau},
> \]
> keep the signed residual `kappa(r)` inside Baker's Heath–Brown Type-II block and absorb `r` into the shorter HB factor before Lemma 9. Then all Type-II blocks satisfy
> \[
> \boxed{
> \mathcal T_{II}
> \ll QP^{11/12}R^{37/48}N^{o(1)}
> }
> \]
> uniformly after the standard fixed-target primitive descent and smooth tensor restoration. Baker Type I, restored absolutely in `r`, is separately power-saving for every fixed margin `beta<13/24`. Hence the entire post-G396 one-medium collar is power-saving. The argument assumes no useful factorization of `r` and includes prime residuals.

**Goldbach remains OPEN.**
