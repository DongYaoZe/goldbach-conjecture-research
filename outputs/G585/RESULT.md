# G585 RESULT — near-full-conductor high-R M1: exact joint top-face envelope and primitive-character orthogonality no-go

Date: 2026-08-31  
Durable child: `goldbach-g585-260831`  
Logical session: `s_80cfeb100d38b130ff6b38da`

## Verdict

\[
\boxed{\textbf{POSITIVE STRUCTURAL CERTIFICATION + EXACT ORTHOGONALITY NO-GO / NO M1 CLOSURE}}
\]

G585 does **not** prove a fixed `K^{-delta}` gain on the final M1 top collar, does not delete M1, and does not prove binary Goldbach.

It does prove three reusable facts.

### 1. Independent joint `R/S/e` top-face envelope

On the principal determinant-top packet, if

\[
R=QK^{-\sigma},\qquad S=q/d=K^\rho,\qquad e=(a,r)=K^\eta,
\]

then

\[
\boxed{
\mathfrak D^{top}_{R,S,e}
\ll
\frac{HQR}{e}S^{-2}N^{o(1)}
}
\tag{585.1}
\]

and therefore

\[
\boxed{
\frac{\mathfrak D^{top}_{R,S,e}}{Q^2H}
\ll K^{-(\sigma+2\rho+\eta)}N^{o(1)}.
}
\tag{585.2}
\]

This is independently rederived inside G585 from exact primitive-character/Fourier algebra plus hostile-certified Route244 counting; it does **not** assume Route245/G564 as certified.

Hence every fixed-power cell with

\[
\sigma+2\rho+\eta>0
\]

is automatically subcritical. The only fixed-power-critical determinant-top survivor is simultaneously

\[
\boxed{
R=QK^{-o(1)},\qquad S=K^{o(1)},\qquad e=K^{o(1)}.
}
\tag{585.3}
\]

### 2. Same near-full primitive conductor cannot repeat off-diagonal in the affine `j`-direction

On the gcd-e affine chain

\[
q_j=q_0+a_0j,
\qquad |j|\ll Ke,
\]

the determinant top face forces

\[
\boxed{(a_0,q_j)=1.}
\]

If one primitive conductor `d|q_j` occurred at two distinct indices, then

\[
d\mid a_0(j_1-j_2),
\]

hence, by coprimality,

\[
d\mid(j_1-j_2).
\]

But on the near-full survivor

\[
d=q/S\asymp QK^{-o(1)}\gg Ke,
\]

with limiting exponent margin at least `N^{5/12-o(1)}` because `K<=N^{1/12+o(1)}`. Thus

\[
\boxed{
\text{the same near-full primitive conductor occurs at at most one }j
\text{ in each critical affine row.}
}
\tag{585.4}
\]

So ordinary same-character/same-conductor orthogonality has **no off-diagonal `j` support** to exploit.

### 3. Primitive characters are constant in the affine `k`-direction

The exact grid is

\[
b_{j,k}=B_j+q_jk.
\]

For every `d|q_j`,

\[
b_{j,k}\equiv B_j\pmod d,
\]

and also modulo the inducing cofactor `S=q_j/d`. Therefore the whole induced character, including its local inducing mask, is constant in `k`:

\[
\boxed{
\chi_{\psi,S}(b_{j,k})=\chi_{\psi,S}(B_j).
}
\tag{585.5}
\]

Hence primitive/root-number oscillation is completely blind to the second `K`-direction of the affine grid.

Together, (585.4)--(585.5) give a sharp structural no-go:

\[
\boxed{
\text{near-full primitive-character orthogonality sees neither a repeated }j\text{-character}
\text{ nor any }k\text{-oscillation.}
}
\tag{585.6}
\]

Any successful character-side proof must therefore be genuinely **cross-modulus** and retain the semiprime coefficient/additive phase before exact reassembly, or else prove the centered affine semiprime covariance directly.

**M1 remains OPEN. Goldbach remains OPEN.**

---

## 1. Certified starting geometry

Route244 is hostile-certified. On a strict M1 cell,

\[
Q=N^{1/2},
\qquad A=Q/K,
\]

and the determinant packet is

\[
\boxed{ab-qr=N}
\tag{585.7}
\]

with

\[
a\asymp A,\qquad b\asymp QK,\qquad q\asymp Q,\qquad |r|\asymp R.
\]

Its physical count satisfies

\[
\mathfrak D_R\ll HQRN^{o(1)}.
\]

Thus every fixed-power lower quotient `R<=QK^{-sigma}` with fixed `sigma>0` is already subcritical. Only

\[
R=QK^{-o(1)}
\]

can remain critical.

For

\[
e=(a,r),
\]

Route244/G560 gives `e|N`. Writing

\[
a=e a_0,\qquad r=e r_0,\qquad N=eN_0,
\]

the exact affine grid is

\[
q_j=q_0+a_0j,
\qquad
r_k=c_0+a_0k,
\]

and

\[
\boxed{
b_{j,k}=B_0+q_0k+c_0j+a_0jk=B_j+q_jk.}
\tag{585.8}
\]

The dimensions are

\[
J_e\asymp Ke,
\qquad
K_R\asymp RK/Q.
\]

At `R=QK^{-o(1)}`, the second dimension is `K^{1-o(1)}`. Route244 also gives the fixed-e physical mass

\[
\boxed{
\mathfrak D_{R,e}\ll \frac{HQR}{e}N^{o(1)}.
}
\tag{585.9}
\]

Hence all fixed-power `e>=K^eta` are already easy. Only `e=K^{o(1)}` is live.

---

## 2. Near-full primitive-character contribution before positive Cauchy

On the unit numerator packet, let the squarefree physical modulus be

\[
q=dS,
\qquad (d,S)=1,
\]

where `d` is the true primitive conductor and `S` is the inducing cofactor. For primitive `psi mod d`, the induced character is

\[
\chi_{\psi,S}(n)=\psi(n)1_{(n,S)=1}.
\]

The exact pre-Cauchy nonresonant projection has the form

\[
\boxed{
\mathcal D_{d,\psi}^{nr}
=
\mu(d)\tau_d(\psi)\overline{\psi(N)}
\sum_{S:dS\asymp Q}^{sf}
\frac{\psi(S)}{\phi(dS)}
P_{\psi}^{(S)}T_{1,\psi}^{(S)}
\mathcal C_{dS,\psi}^{nr}.
}
\tag{585.10}
\]

The superscript `(S)` retains the exact inducing-cofactor exclusions. No positive `L^2` energy has yet been taken.

The induced Gauss identity is derived directly by CRT:

\[
\boxed{
\tau_{dS}(\chi_{\psi,S})
=
\mu(S)\psi(S)\tau_d(\psi),
}
\tag{585.11}
\]

so

\[
\boxed{
\mu(dS)\tau_{dS}(\chi_{\psi,S})
=
\mu(d)\psi(S)\tau_d(\psi).
}
\tag{585.12}
\]

This is the exact near-full conductor packet the task asked to reconstruct before positive Cauchy.

---

## 3. Exact conductor Fourier coefficient and top-face scalarization

For fixed `q=dS`, define

\[
F_{q,d}(x;u)
:=
\frac{\mu(q)}{\phi(q)}
\sum_{\psi\bmod d}^{*}
\tau_q(\chi_{\psi,S})
\overline{\chi_{\psi,S}(Nx)}
\chi_{\psi,S}(u).
\]

With periodic Fourier transform

\[
\widehat F_{q,d}(\ell;u)
:=
\sum_{x\bmod q}F_{q,d}(x;u)e_q(-\ell x),
\]

direct CRT and primitive Gauss multiplication give

\[
\boxed{
\widehat F_{q,d}(\ell;u)
=
\mu(d)
\frac{d\,c_S(\ell)}{\phi(q)}
\Pi_d(u\ell\bar N),
}
\tag{585.13}
\]

where

\[
\Pi_d(C)=\sum_{\psi\bmod d}^{*}\psi(C).
\]

The task-owned checker directly enumerates the primitive characters and verifies (585.13) in `44,136` finite cases over odd squarefree composite moduli, with maximum error about `1.1e-12`.

Now impose the determinant top face

\[
\boxed{q\mid u\ell-N.}
\tag{585.14}
\]

Because `(uN,q)=1`, also `(ell,q)=1`. Thus

\[
c_S(\ell)=\mu(S),
\qquad
\Pi_d(1)=\phi^*(d),
\]

and (585.13) becomes the scalar

\[
\boxed{
\widehat F^{top}_{q,d}
=
\mu(q)\frac{d\phi^*(d)}{\phi(q)}.
}
\tag{585.15}
\]

The primitive root number has disappeared completely.

For squarefree q,

\[
\sum_{d\mid q}d\phi^*(d)=\phi(q)^2,
\tag{585.16}
\]

because locally

\[
1+p(p-2)=(p-1)^2.
\]

Therefore the normalized conductor weights are

\[
\boxed{
w_q(d)
=
\frac{d\phi^*(d)}{\phi(q)^2},
\qquad
w_q(d)\ge0,
\qquad
\sum_{d\mid q}w_q(d)=1.
}
\tag{585.17}
\]

This independently rederives the determinant-top conductor partition rather than treating Route245/G564 as certified.

If `S=q/d`, then

\[
w_q(d)
=
\frac{d\phi^*(d)}{\phi(d)^2}rac1{\phi(S)^2}
\le
\frac1{\phi(S)^2}
\ll S^{-2}N^{o(1)}.
\tag{585.18}
\]

---

## 4. Independent triple-coordinate deletion

The weight (585.17) is a **pointwise positive partition of each physical determinant-top tuple** after the common physical sign is factored. Therefore one may impose the exact determinant-gcd selector `e=(a,r)` simultaneously; no duplicate counting is introduced.

Combining (585.18) with the hostile-certified physical e-layer bound (585.9) gives

\[
\boxed{
\mathfrak D^{top}_{R,S,e}
\ll
\frac{HQR}{e}S^{-2}N^{o(1)}.
}
\tag{585.19}
\]

Write

\[
R=QK^{-\sigma},
\qquad
S=K^\rho,
\qquad
 e=K^\eta.
\]

Then

\[
\boxed{
\mathfrak D^{top}_{R,S,e}
\ll
Q^2H
K^{-(\sigma+2\rho+\eta)}N^{o(1)}.
}
\tag{585.20}
\]

Thus any fixed positive amount in **any** of the three coordinates deletes the component. The simultaneous fixed-power-critical survivor is exactly (585.3).

This is a proved G585 structural lemma on the principal determinant-top packet. It supplies an independent derivation of the Route245 parent candidate corollary in that scope.

---

## 5. Exact top-face coprimality `(a,q)=1`

The determinant coordinate arises from

\[
u=pt_1t_2,
\qquad
a=\ell t_2,
\qquad b=pt_1.
\]

On the maintained unit root,

\[
(u,q)=1,
\qquad(N,q)=1.
\]

The top-face congruence `q|u ell-N` therefore forces

\[
(\ell,q)=1.
\]

Since `t_2|u`, also `(t_2,q)=1`. Hence

\[
\boxed{(a,q)=1.}
\tag{585.21}
\]

If `a=e a_0`, then `(a_0,q)=1` as well.

This exact unit relation is the key extra input for testing same-conductor correlations on the affine grid.

---

## 6. Near-full same-conductor off-diagonal is empty

On a fixed gcd-e row,

\[
q_j=q_0+a_0j,
\qquad |j|\ll Ke.
\]

Suppose the same conductor d divides both `q_{j_1}` and `q_{j_2}`. Then

\[
d\mid q_{j_1}-q_{j_2}=a_0(j_1-j_2).
\]

By (585.21), `(a_0,d)=1`, hence

\[
\boxed{d\mid(j_1-j_2).}
\tag{585.22}
\]

In the true near-full collar

\[
d=q/S\asymp QK^{-o(1)}.
\]

Across strict M1,

\[
K\le N^{1/12+o(1)},
\qquad Q=N^{1/2},
\]

and `e,S=K^{o(1)}`. Therefore

\[
\boxed{
\frac d{Ke}
\gg N^{5/12-o(1)}.
}
\tag{585.23}
\]

For large N, every nonzero physical difference satisfies

\[
0<|j_1-j_2|<Ke<d,
\]

contradicting (585.22). Thus

\[
\boxed{
 d\mid q_{j_1},q_{j_2}
\quad\Longrightarrow\quad
j_1=j_2
}
\tag{585.24}
\]

for every near-full conductor in the true top collar.

In particular, an actual primitive character `psi mod d` cannot be the same character at two distinct j-points. Ordinary primitive-character orthogonality therefore has no off-diagonal same-character `j`-pair to exploit.

---

## 7. Primitive characters are constant along k

For fixed j,

\[
b_{j,k}=B_j+q_jk.
\]

If `d|q_j`, then

\[
b_{j,k}\equiv B_j\pmod d.
\]

If `S=q_j/d`, then also

\[
b_{j,k}\equiv B_j\pmod S.
\]

Therefore

\[
\boxed{
\chi_{\psi,S}(b_{j,k})
=
\chi_{\psi,S}(B_j)
\quad\text{for every physical }k.
}
\tag{585.25}
\]

The character phase and the inducing mask are both constant.

So a high-order character moment cannot manufacture oscillation from the k-family: any character-weighted semiprime sum over k differs from the unweighted semiprime count only by a scalar unit phase or by identically zero support.

Together with (585.24), this proves the advertised orthogonality no-go (585.6).

---

## 8. Prime/full-conductor hostile witness

Let `q=p` be prime. Then every nonprincipal character is primitive, the physical Möbius sign is constant `mu(p)=-1`, and exact character/Gauss summation gives

\[
\boxed{
\frac{\mu(p)}{p-1}
\sum_{\psi\ne\psi_0}
\tau_p(\psi)\overline{\psi(A)}\psi(B)
=
-e_p(A\bar B)-\frac1{p-1}.
}
\tag{585.26}
\]

Thus the full primitive family linearly reassembles the original reciprocal phase plus a power-small principal correction.

Its top-face conductor weight is

\[
\boxed{
 w_p(p)
=
\frac{p(p-2)}{(p-1)^2}
=1-\frac1{(p-1)^2}.
}
\tag{585.27}
\]

So the prime/full-conductor family carries asymptotically the entire determinant-top conductor mass. It is a genuine hard witness inside `S=1`.

This rules out any proof mechanism whose only claimed saving is “the full primitive root numbers should cancel after summing the primitive family”. They are an invertible coordinate change unless one proves a new joint cross-modulus/coefficient estimate before the exact reassembly.

---

## 9. Centered semiprime coefficient and high-order moment test

G563 separately deletes the target-forced nonunit layer `(q_j,b_{j,k})>1` by a fixed power. On the remaining unit packet, write the exact decomposition

\[
\beta_K(b)=\lambda_K+\beta_K^{\circ}(b).
\tag{585.28}
\]

No smallness of `beta_K^circ` is assumed.

On the determinant top face, the near-full conductor family has become only the scalar nonnegative weight

\[
\Omega_{near}(q)
:=
\sum_{\substack{d|q\\q/d=K^{o(1)}}}w_q(d),
\qquad 0\le\Omega_{near}(q)\le1.
\tag{585.29}
\]

For prime q, the full-conductor part of `Omega_near` is `1+O(Q^{-2})`.

Therefore the genuine remaining mean square is still, schematically,

\[
\boxed{
\mathcal M_{near}
=
\sum_{a,c,k}
\left|
\sum_j
\mu(q_j)\Omega_{near}(q_j)
\beta_K^{\circ}(b_{j,k})W
\right|^2.
}
\tag{585.30}
\]

The completely trivial scale is still

\[
ARK^2N^{o(1)}.
\]

The weakest sufficient theorem is unchanged:

\[
\boxed{
\mathcal M_{near}
\ll
ARK^{2-\delta}N^{o(1)}
}
\tag{585.31}
\]

for any fixed `delta>0`. One outer Cauchy then gives the physical fixed-power gain `K^{-delta/2}`.

### Why ordinary high-order character moments do not give (585.31)

- Fix j: by (585.25), the character is constant across all k, so it contributes no k-cancellation at any moment order.
- Compare distinct j: by (585.24), the same near-full conductor/character never recurs, so there is no same-character orthogonality off-diagonal.
- Sum all primitive characters at fixed q first: (585.15)--(585.17) reduce them to a scalar top-face weight and return (585.30).

Thus high-order moments can only help if they prove a genuinely **cross-modulus** anticorrelation involving different primitive conductors/root numbers and the semiprime coefficient simultaneously. No such theorem is proved here.

---

## 10. Determinant differences and semiprime overlap

The affine identities include

\[
q_{j_1}b_{j_2,k}-q_{j_2}b_{j_1,k}
=(N/e)(j_1-j_2)
\tag{585.32}
\]

on the gcd-e descended packet, and

\[
b_{j,k_1}-b_{j,k_2}=q_j(k_1-k_2).
\tag{585.33}
\]

G563 proves on compact strict M1 cells that both physical prime factors inside `beta_K` exceed `K^2` by a fixed positive N-power.

Hence on the unit packet:

1. if one physical prime divided both `b_{j,k_1}` and `b_{j,k_2}` with `k_1!=k_2`, then by (585.33) it would divide `k_1-k_2`, impossible because the prime is much larger than the whole k-range;
2. if one physical prime divided both `b_{j_1,k}` and `b_{j_2,k}` with `j_1!=j_2`, then by (585.32) it divides `(N/e)(j_1-j_2)`; since it is much larger than `Ke` and `e=K^{o(1)}`, it cannot divide the internal difference or e, so it must divide the fixed target N.

Thus generic off-diagonal centered semiprime covariance has no shared-prime diagonal: same-row overlaps are impossible and same-column overlaps are fixed-target forced.

This is a structural cleanup only. It does not prove fixed-power cancellation for the remaining disjoint-prime covariance.

---

## 11. Exact theorem interface left open

G585 leaves two equivalent-looking positive routes.

### Route A: cross-modulus primitive-root-number covariance

Stay before the exact primitive-character reassembly and prove a fixed `K`-power gain in the near-full linear packet by coupling different moduli/conductors, their Gauss root numbers, and the semiprime coefficient. The theorem must not reduce to same-character orthogonality, because (585.24) makes that off-diagonal empty.

### Route B: centered semiprime affine covariance

Prove (585.31) directly, retaining the fixed adversarial target, physical Möbius signs, true two-prime factorization and the exact affine grid.

Any fixed positive `delta` is enough. Random-scale `ARK` would be much stronger than necessary.

No current G585 argument proves either route.

---

## 12. Claim classification

| Claim | Status |
|---|---|
| exact induced Gauss identity (585.11) | **proved_lemma** |
| exact conductor Fourier coefficient (585.13) | **proved_lemma / finite-checked** |
| top-face positive conductor partition (585.17) | **proved_lemma** |
| `S^-2` top-face envelope | **proved_lemma** |
| triple `R/S/e` envelope (585.19) | **proved from G585 algebra + certified Route244 count** |
| fixed-power cells with `sigma+2rho+eta>0` | **deleted component** |
| only `R=QK^-o, S=e=K^o` remains fixed-power-critical | **proved structural consequence** |
| top-face `(a,q)=1` | **proved_lemma** |
| same near-full conductor at two distinct j-points | **refuted / impossible** |
| same-character j-off-diagonal | **empty on true top collar** |
| character oscillation along k | **absent exactly** |
| prime/full-conductor family has top weight `1+o(1)` | **proved_lemma** |
| primitive family alone supplies root-number saving | **refuted as a free mechanism by exact reassembly** |
| generic off-diagonal semiprime shared-prime diagonal | **absent/target-forced on unit packet** |
| cross-modulus root-number covariance gain | **open** |
| centered affine mean square (585.31) | **open** |
| M1 deletion | **NO** |
| binary Goldbach | **OPEN** |

---

## 13. Exact checker

`outputs/G585/checker.py` currently reports:

```text
PASS exact induced-conductor Fourier coefficient; cases 44136 maxerr 1.0631335282271054e-12
PASS squarefree top-face conductor partition + S^-2 envelope; 151 moduli
PASS prime full-conductor primitive Gauss reassembly; maxerr 1.985724740697905e-14
PASS top-face (a,q)=1 and near-full conductor no-repeat; 798132 60372
PASS k-invariance modulo every conductor divisor + determinant identities; 1504 rows
PASS near-full d >> K e exponent ledger; limiting margin 5/12
PASS triple top-face envelope exponent: sigma + 2 rho + eta
ALL G585 CHECKS PASS
```

These computations validate finite algebra and exponent bookkeeping only; they are not evidence for Goldbach.

---

## 14. Provenance

Project inputs used:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G585.md`;
- hostile-certified Route244;
- candidate Route245, used only as a comparison after G585 independently rebuilt the relevant algebra;
- G563;
- G564;
- G545;
- G560;
- G531, G549 and G514 for exact ancestry/reconstruction.

No new external literature theorem is used positively in G585. The new results are elementary exact character/CRT/Fourier identities and consequences of hostile-certified project geometry. Therefore no external theorem is promoted without a direct primary-source audit.

## Parent-facing conclusion

G585 independently certifies the joint top-face envelope

\[
\boxed{
\mathfrak D^{top}_{R,S,e}
\ll
\frac{HQR}{e}S^{-2}N^{o(1)},
}
\]

so only the simultaneous subpower collar

\[
R=QK^{-o(1)},\qquad S=K^{o(1)},\qquad e=K^{o(1)}
\]

remains fixed-power critical.

On that true survivor, restricting to full/near-full primitive conductor does **not** unlock ordinary character orthogonality. The determinant top face forces `(a,q)=1`; hence a near-full conductor `d~Q/K^o` can divide at most one modulus on a `Ke`-long affine row. Meanwhile every character modulo `d|q_j` is constant on the entire k-progression `b_{j,k}=B_j+q_jk`. The prime/full-conductor family has weight `1+o(1)` and exactly reassembles the original reciprocal phase.

Therefore the next theorem must be genuinely cross-modulus/root-number-semiprime, or directly prove a fixed-power gain in the centered affine semiprime covariance. The target remains

\[
\boxed{
\mathcal M_{near}\ll ARK^{2-\delta}N^{o(1)}
\quad\text{for some fixed }\delta>0.
}
\]

No such gain is proved in G585.

\[
\boxed{\text{M1 OPEN. Binary Goldbach OPEN.}}
\]
