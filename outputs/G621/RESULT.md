# G621 RESULT — the repaired `r_g=2` H4 collar has its own nonvanishing outer `E/L` pole; the 2-adic repair does not delete it

Date: 2026-08-31
Durable child: `goldbach-g621-260831`
Logical session: `s_0ec790d0974f4665fa8bb05e`

## Verdict

**NEW EXACT `r_g=2` COLLAR OUTER-POLE LEMMA + COMPLETE CONDUCTOR-4/8 LOCAL TABLE + EXACT EMPTY-ROW DELETIONS / NO COLLAR DELETION / NO WHOLE-H4 CLOSURE. Goldbach remains OPEN.**

G621 extends hostile-certified Route279 and the parent-checked fully aligned Route282/G613 result from the strict branch

\[
q_0\mid c
\qquad (r_g=1)
\]

to the genuinely extra repaired coherent collar

\[
\boxed{
\frac{q_0}{(q_0,2)}\mid c,
\qquad q_0\nmid c,
\qquad r_g=2.
}
\tag{621.1}
\]

Write the possible primitive real exceptional conductor as

\[
q_0=2^\nu d,
\qquad \nu\in\{2,3\},
\qquad d\ \text{odd squarefree},
\tag{621.2}
\]

and retain the exact H4 primitive-collapse coordinates

\[
g=(Bu,C),\qquad Bu=ga,\qquad C=gc,\qquad (a,c)=1.
\tag{621.3}
\]

Then (621.1) is exactly

\[
d\mid c,
\qquad v_2(c)=\nu-1.
\tag{621.4}
\]

On this collar the repaired Route279 character eigenrelation sharpens to the explicit sign

\[
\boxed{
\chi(c-an)=-\chi(-a)\chi(n)
\quad\text{for every integer }n.
}
\tag{621.5}
\]

Thus the collar differs from the fully aligned branch by one exact 2-adic sign, not by attenuation.

Now split every squarefree outer variable uniquely as

\[
u=hv,
\qquad h\mid \operatorname{rad}(C),
\qquad (v,C)=1.
\tag{621.6}
\]

Put

\[
g_h=(Bh,C),\qquad a_h=Bh/g_h,\qquad c_h=C/g_h.
\tag{621.7}
\]

The collar support depends only on `h`. Since `(v,C)=1` and every conductor prime divides `2C` on (621.1), `(v,q_0)=1`, and (621.5) gives

\[
-\chi(-a_hv)=-\chi(-a_h)\chi(v).
\]

Therefore the complete **bare physical outer collar coefficient**, retaining the physical signs and material ratio phase, factors exactly as

\[
\boxed{
\mu(u)\mu(g_h)g_h^{-i\tau}\,[-\chi(-Bu/g_h)]
=A_{2,\tau}(h)\mu(v)\chi(v),
}
\tag{621.8}
\]

where

\[
\boxed{
A_{2,\tau}(h)
=-\mu(h)\mu(g_h)g_h^{-i\tau}\chi(-Bh/g_h).
}
\tag{621.9}
\]

After imposing squarefree `g_h` and exact `r_g=2` support, the bare collar outer Dirichlet series is therefore

\[
\boxed{
F_{2,\tau}(s)
:=\sum_u \frac{\omega_{2,\tau}(u)}{u^s}
=\frac{E_{2,B,C,\chi,\tau}(s)}{L(s,\chi)}.
}
\tag{621.10}
\]

If the collar support is nonempty, then for every real material `tau`,

\[
\boxed{
E_{2,B,C,\chi,\tau}(\beta_0)\ne0.
}
\tag{621.11}
\]

Hence, using the directly checked published KMT input that the possible exceptional zero is real and simple,

\[
\boxed{
\operatorname*{Res}_{s=\beta_0}F_{2,\tau}(s)
=\frac{E_{2,B,C,\chi,\tau}(\beta_0)}{L'(\beta_0,\chi)}\ne0.
}
\tag{621.12}
\]

So the repaired collar is **not** deletable by the outer `mu(u)mu(g)` signs, and its new 2-adic local factor does **not** cancel the exceptional outer pole.

There is an even sharper recombination check. In the unique fixed `(B,C)` 2-adic boundary where an aligned row and a collar row coexist,

\[
v_2(B)=0,\qquad v_2(C)=\nu,
\tag{621.13}
\]

the aligned state is `2∤u`, while the collar state is `2|u`. Their exact bare 2-adic outer factor is

\[
\boxed{1-2^{-s-i\tau}.}
\tag{621.14}
\]

At the exceptional real zero,

\[
|1-2^{-\beta_0-i\tau}|
\ge 1-2^{-\beta_0}>0.
\tag{621.15}
\]

Thus even the natural local recombination of `r_g=1` and `r_g=2` does not annihilate the bare exceptional pole.

This is a structural theorem for the exact arithmetic outer coefficient. It is **not** a complete third-pole asymptotic for the physical H4 packet: the actual exceptional main still contains `u`-dependent localized integrals, `(M,g)=1`, endpoint constraints, exterior logarithmic amplitudes, finite residue factors, and the material `tau` integration. Those remain explicit in the successor theorem.

---

## 1. Certified starting point and what G621 adds

Hostile-certified Route279 supplies two facts that G621 uses as certified project inputs.

First, after exact primitive collapse,

\[
\mathcal P_{Bu}^{(\tau)}(C-Bun)
=
1_{\mu^2(g)=1}1_{(M,g)=1}
\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M),
\qquad M=c-an.
\tag{621.16}
\]

Second, for the possible primitive real exceptional character, the maximally coherent affine branch is not only `q0|c`; it is exactly

\[
q_0/(q_0,2)\mid c,
\qquad r_g\in\{1,2\}.
\tag{621.17}
\]

Route282/G613 then proves the exact outer `E/L` reassembly only on the fully aligned `r_g=1` subbranch. G621 does not reuse that conclusion by extrapolation. It derives the `r_g=2` outer factor independently, including the exact 2-adic physical signs.

The new question is therefore precisely whether the half-conductor 2-adic collar changes the outer pole ledger. The answer is no: it contributes a different finite 2-adic factor, but that factor is nonzero at `beta0`.

---

## 2. Prime-by-prime collar support at odd conductor primes

Fix an odd prime `p|d`. Write

\[
C_p=v_p(C),\qquad b_p=v_p(B),\qquad
\varepsilon_p=v_p(u)\in\{0,1\},
\qquad t_p=b_p+\varepsilon_p.
\]

On the `r_g=2` collar every odd conductor prime is fully aligned, so `p|c`. Because

\[
v_p(g)=\min(t_p,C_p),
\]

the condition `p|c=C/g` forces `v_p(g)<C_p`, hence

\[
v_p(g)=t_p.
\]

Squarefree `g` and `p|c` are therefore exactly

\[
\boxed{
t_p\le1,
\qquad t_p\le C_p-1.
}
\tag{621.18}
\]

In particular:

| `b_p` | `C_p` | surviving `epsilon_p=v_p(u)` |
|---:|---:|---|
| `0` | `0` | none |
| `0` | `1` | `0` only |
| `0` | `>=2` | `0` or `1` |
| `1` | `0,1` | none |
| `1` | `>=2` | `0` only |
| `>=2` | any | none |

On every surviving row `p∤a`, and the same-character local coefficient is exactly

\[
\boxed{\kappa_p(a,c)=\chi_p(-a),\qquad |\kappa_p|=1.}
\tag{621.19}
\]

Thus the new collar has **no odd-prime attenuation**. Its only distinction from `r_g=1` lies at the primitive 2-primary conductor.

---

## 3. Exact primitive conductor-4 table

Let `chi_{-4}` be the primitive quadratic character modulo `4`. Direct summation over the two units gives

\[
\kappa_4(a,c)
=\frac12\sum_{r\bmod4}^{*}
\chi_{-4}(r)\chi_{-4}(c-ar).
\]

For primitive `(a,c)` one has the complete table

\[
\boxed{
\kappa_4(a,c)=
\begin{cases}
\chi_{-4}(-a),&a\ \text{odd},\ 4\mid c,\\[1mm]
\chi_{-4}(a)=-\chi_{-4}(-a),&a\ \text{odd},\ c\equiv2\pmod4,\\[1mm]
0,&\text{otherwise}.
\end{cases}}
\tag{621.20}
\]

The second line is exactly the `r_g=2` collar. Its literal values are

| `a mod 4` | collar `c mod 4` | `kappa_4` |
|---:|---:|---:|
| `1` | `2` | `+1` |
| `3` | `2` | `-1` |

Moreover the Fourier coefficient is pointwise, not merely averaged:

\[
\boxed{
\chi_{-4}(c-an)
=-\chi_{-4}(-a)\chi_{-4}(n)
\quad(v_2(c)=1)
}
\tag{621.21}
\]

for every integer `n`. Nonunit layers vanish on both sides.

---

## 4. Exact primitive conductor-8 tables

There are two primitive real quadratic characters modulo `8`, denoted `chi_8=(2/\cdot)` and `chi_{-8}=(-2/\cdot)`.

For `chi_8`, direct unit summation gives

\[
\boxed{
\kappa_8(a,c)=
\begin{cases}
\chi_8(-a),&a\ \text{odd},\ 8\mid c,\\
-\chi_8(a)=-\chi_8(-a),&a\ \text{odd},\ c\equiv4\pmod8,\\
0,&\text{otherwise}.
\end{cases}}
\tag{621.22}
\]

Thus on the collar `c=4 mod 8`,

| `a mod 8` | `1` | `3` | `5` | `7` |
|---:|---:|---:|---:|---:|
| `kappa_8` | `-1` | `+1` | `+1` | `-1` |

For `chi_{-8}`,

\[
\boxed{
\kappa_{-8}(a,c)=
\begin{cases}
\chi_{-8}(-a),&a\ \text{odd},\ 8\mid c,\\
\chi_{-8}(a)=-\chi_{-8}(-a),&a\ \text{odd},\ c\equiv4\pmod8,\\
0,&\text{otherwise}.
\end{cases}}
\tag{621.23}
\]

and on the collar

| `a mod 8` | `1` | `3` | `5` | `7` |
|---:|---:|---:|---:|---:|
| `kappa_{-8}` | `+1` | `+1` | `-1` | `-1` |

Again the relation is pointwise:

\[
\boxed{
\chi(c-an)
=-\chi(-a)\chi(n)
\quad(v_2(c)=2),
}
\tag{621.24}
\]

for either primitive conductor-8 character and every integer `n`.

Combining (621.19), (621.21), and (621.24) by CRT proves the unified full-conductor collar identity (621.5).

**Classification:** `proved_lemma`; no external character theorem is needed.

---

## 5. Complete 2-adic physical support table with `g`, Möbius signs, and material `tau`

Let

\[
b=v_2(B),\qquad C_2=v_2(C),\qquad
\varepsilon=v_2(u)\in\{0,1\},
\qquad t=b+\varepsilon.
\]

On the collar, `v_2(c)=nu-1`. Since the collar has positive 2-adic valuation in `c`, one has `v_2(g)=t`; squarefree `g` forces `t<=1`. Hence the exact condition is

\[
\boxed{
C_2-t=\nu-1,
\qquad t=b+\varepsilon\le1.
}
\tag{621.25}
\]

There are exactly three possible local rows:

| `b=v2(B)` | `C_2=v2(C)` | forced `epsilon=v2(u)` | `v2(g)` | `mu_2(u)mu_2(g)` | `g^{-i tau}` 2-part | collar phase / `chi(-a)` | `h^{-s}` 2-part | net 2-factor / `chi(-a)` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `0` | `nu-1` | `0` | `0` | `+1` | `1` | `-1` | `1` | `-1` |
| `0` | `nu` | `1` | `1` | `+1` | `2^{-i tau}` | `-1` | `2^{-s}` | `-2^{-s-i tau}` |
| `1` | `nu` | `0` | `1` | `-1` | `2^{-i tau}` | `-1` | `1` | `+2^{-i tau}` |

All other 2-adic rows are empty.

Concretely:

- conductor `4` (`nu=2`) requires `v2(C)=1` or `2`;
- conductor `8` (`nu=3`) requires `v2(C)=2` or `3`;
- `v2(B)>=2` deletes the entire collar;
- if `v2(C)=nu-1`, then `B` and `u` are both forced odd;
- if `v2(C)=nu`, then either `B` is odd and `u` is forced even, or `v2(B)=1` and `u` is forced odd.

This table retains exactly the physical `mu(u)mu(g)` sign and the material factor `g^{-i tau}`. No sign is reused after a norm.

**Classification:** `proved_lemma`.

---

## 6. Exact `h-v` factorization on the collar

For squarefree `u`, define `h` and `v` by (621.6). Because every prime of `v` is coprime to `C`,

\[
(Bu,C)=(Bhv,C)=(Bh,C)=g_h.
\tag{621.26}
\]

Thus squarefree-`g` support and `r_g=2` depend only on the finite target-sharing variable `h`. Let

\[
\mathcal H_2
=\{h\mid\operatorname{rad}(C):
\mu^2(g_h)=1,\ q_0/(q_0,C/g_h)=2\}.
\tag{621.27}
\]

For `h in H_2`, `(a_h,q_0)=1`, where `a_h=Bh/g_h`. Since `(v,C)=1`, also `(v,q_0)=1`, and the collar character identity gives

\[
\chi(c_h-a_hvn)
=-\chi(-a_h)\chi(v)\chi(n).
\tag{621.28}
\]

Removing the long-`n` character factor leaves exactly (621.8)--(621.9).

This is the key collar analogue of G613: the primes of `u` that share the target are finite and absorbed into `h,g_h`, while the genuinely moving target-coprime direction is again

\[
\boxed{\mu(v)\chi(v).}
\tag{621.29}
\]

The fact that some collar rows require `2|u` causes no contradiction with `chi(u)=0`; the conductor prime `2` belongs to `h` and is canceled by the same factor in `g_h`. The moving variable `v` remains odd and coprime to `q_0`.

**Classification:** `proved_lemma`.

---

## 7. The collar outer `E/L` theorem

Define the bare collar coefficient

\[
\omega_{2,\tau}(u)
:=1_{\mu^2(u)=1}
1_{\mu^2((Bu,C))=1}
1_{\,q_0/\gcd(q_0,\,C/(Bu,C))=2}
\mu(u)\mu((Bu,C))(Bu,C)^{-i\tau}
\varepsilon_\chi(Bu/(Bu,C),C/(Bu,C)),
\tag{621.30}
\]

where on the collar

\[
\varepsilon_\chi(a,c)=-\chi(-a).
\]

For `Re(s)>1`, (621.8) gives

\[
F_{2,\tau}(s)
=\left(\sum_{h\in\mathcal H_2}A_{2,\tau}(h)h^{-s}\right)
\sum_{(v,C)=1}\frac{\mu(v)\chi(v)}{v^s}.
\tag{621.31}
\]

The moving Euler product is

\[
\sum_{(v,C)=1}\frac{\mu(v)\chi(v)}{v^s}
=\prod_{p\nmid C}(1-\chi(p)p^{-s})
=\frac1{L(s,\chi)}
\prod_{p\mid C}(1-\chi(p)p^{-s})^{-1}.
\tag{621.32}
\]

Therefore

\[
E_{2,B,C,\chi,\tau}(s)
=\left(\sum_{h\in\mathcal H_2}A_{2,\tau}(h)h^{-s}\right)
\prod_{p\mid C}(1-\chi(p)p^{-s})^{-1},
\tag{621.33}
\]

which proves (621.10).

### Nonvanishing at the exceptional zero

The set `H_2` is defined by primewise conditions, so its finite `h`-sum factors locally. At `p=2`, the collar table in Section 5 permits exactly one local exponent for any fixed nonempty `(B,C)` collar row. Hence the 2-local polynomial is a single nonzero monomial.

At every odd target prime, and also at target primes not dividing `q_0`, the allowed squarefree `h` exponent set is a nonempty subset of `{0,1}`. After a fixed common scalar is removed, every allowed local coefficient has modulus one: the only factors are Möbius signs, character values, and `p^{-i tau}`. Therefore every local polynomial is either one nonzero monomial or

\[
A_0+A_1p^{-s},
\qquad |A_0|=|A_1|=1.
\]

At real `sigma>0`,

\[
|A_0+A_1p^{-\sigma}|
\ge1-p^{-\sigma}>0.
\tag{621.34}
\]

The correction factor `1-chi(p)p^{-sigma}` is also nonzero. Thus if `H_2` is nonempty,

\[
E_{2,B,C,\chi,\tau}(\beta_0)\ne0
\]

for every real `tau`, proving (621.11).

No uniform lower bound in the varying fixed target `C` is claimed. The statement is exact nonvanishing for each populated collar component.

**Classification:** `proved_lemma`, with the simple-zero residue conclusion using the directly checked published KMT/Landau--Page input.

---

## 8. The neighboring `r_g=1` row does not cancel the collar

The only `(B,C)` 2-adic geometry in which one choice of `v2(u)` is fully aligned and the other lies in the collar is

\[
v_2(B)=0,\qquad v_2(C)=\nu.
\]

The two local states are:

1. `v2(u)=0`: `v2(g)=0`, `v2(c)=nu`, aligned phase `+chi(-a)`, net normalized factor `+1`;
2. `v2(u)=1`: `v2(g)=1`, `v2(c)=nu-1`, collar phase `-chi(-a)`, physical `mu(u)mu(g)=+1`, net normalized factor `-2^{-s-i tau}`.

Hence their exact bare local recombination is (621.14):

\[
1-2^{-s-i\tau}.
\]

Since `beta0>0`, this cannot vanish at `s=beta0`. In particular, the collar is not an opposite-sign copy that cancels the Route282/G613 fully aligned outer pole.

For comparison, when `v2(B)=0` and `v2(C)>=nu+1`, both local `u` choices are fully aligned and the corresponding 2-factor is `1+2^{-s-i tau}`, also nonzero at `beta0`.

Thus the **bare full coherent branch `r_g in {1,2}`** has a nonvanishing finite 2-adic Euler factor on every nonempty local support. This is an arithmetic outer-coefficient statement only; the physical localized weights of the two branches must still be retained separately unless an exact weight-level recombination is proved.

**Classification:** `proved_lemma`.

---

## 9. Exact collar deletions

The `r_g=2` exceptional collar is exactly empty in any of the following situations.

1. `q_0` is odd (`nu=0`), since then `r_g=2` cannot be a maximally coherent 2-adic residual branch.
2. Some odd `p|d` violates (621.18), equivalently for the given row
   \[
   v_p(B)+v_p(u)>1
   \quad\text{or}\quad
   v_p(B)+v_p(u)>v_p(C)-1.
   \]
3. At `p=2`, the row is not one of the three rows in Section 5; in particular `v2(B)>=2` is fatal, and `v2(C)` must be `nu-1` or `nu`.
4. Any prime, conductor or not, gives `v_p((Bu,C))>=2`, because Route279's primitive collapse kills nonsquarefree `g` before the exceptional analysis.

For existence over the outer `u` family, the 2-adic criterion simplifies to:

\[
\boxed{
\begin{array}{ll}
v_2(C)=\nu-1:& v_2(B)=0,\ \text{and only odd }u\text{ survive};\\[1mm]
v_2(C)=\nu:& v_2(B)=0\text{ with only even }u,\ 
\text{or }v_2(B)=1\text{ with only odd }u;\\[1mm]
\text{otherwise}:& \text{no collar support.}
\end{array}}
\tag{621.35}
\]

These are genuine component deletions. They do not delete the surviving collar core.

---

## 10. Clean surviving collar witnesses

The nondeletability is visible without any large finite target factor.

### Conductor 4

Take

\[
q_0=4,\qquad B=1,\qquad C=2.
\]

The collar forces `u` odd, `g=1`, `c=2`, `a=u`, and

\[
\varepsilon_{\chi_{-4}}(u,2)=\chi_{-4}(u).
\]

Hence the bare collar series is exactly

\[
\boxed{
F_{2,0}(s)=\frac1{L(s,\chi_{-4})}.
}
\tag{621.36}
\]

### Conductor 8

Take

\[
q_0=8,\qquad B=1,\qquad C=4.
\]

Again the collar forces `u` odd and `g=1`. For `chi_8`,

\[
F_{2,0}(s)=-\frac1{L(s,\chi_8)},
\tag{621.37}
\]

while for `chi_{-8}`,

\[
F_{2,0}(s)=\frac1{L(s,\chi_{-8})}.
\tag{621.38}
\]

Thus the extra repaired collar contains literal pure `1/L` witnesses. It cannot be declared a bookkeeping artifact or an automatically negligible parity face.

---

## 11. Relation to the two previously extracted exceptional poles

Route279 already certifies the twisted primitive-projector transform

\[
-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)},
\tag{621.39}
\]

whose exceptional pole is at `s=beta0-i tau` with residue

\[
-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
\tag{621.40}
\]

The coherent long-`n` direction produced by (621.5) is again `mu(n)chi(n)`, with transform `1/L(s,chi)`. The only collar change is the exact phase `-chi(-a)` rather than `chi(-a)`.

G621 now shows that the **remaining bare outer `u,g` arithmetic** also has its own nonvanishing `1/L(s,chi)` pole on `r_g=2`.

This does **not** justify calling the physical H4 term a proven “triple pole.” The outer `u` sum in the actual packet is short/subpower and is multiplied by a localized double-residue density depending on `u`. Formula (621.10) proves an arithmetic transform obstruction, not a complete contour asymptotic for that weighted finite packet.

---

## 12. Exact weakest exceptional-main-aware successor theorem

Let `H_2` be the collar support (621.27), and let

\[
\mathcal J^{(2)}_{\tau,h}(v;C)
\]

denote the **fully localized physical exceptional double-residue density** after the projector pole and the coherent long-`n` pole have been extracted. It must retain, without normalization loss:

- the exact `q0/phi(q0)` progression density;
- the projector residue `-L'(beta0-2 i tau,chi)/L'(beta0,chi)`;
- the inherited `(M,g_h)=1` and unit restrictions;
- the exact factor/ratio localizer and endpoint conditions;
- all exterior logarithmic amplitudes and finite residue factors.

Then the repaired collar has the theorem-facing shape

\[
\boxed{
\mathcal E_{r=2}^{(\tau)}
=\sum_{h\in\mathcal H_2}A_{2,\tau}(h)
\sum_{\substack{v\asymp X/h\\(v,C)=1}}
\mu(v)\chi(v)\,
\mathcal J^{(2)}_{\tau,h}(v;C).
}
\tag{621.41}
\]

The **weakest sufficient successor theorem** is therefore:

1. uniformly extract the additional `v`-exceptional main forced by the pole (621.12) from (621.41), with an arbitrary-log centered remainder;
2. when `r_g=1` and `r_g=2` are recombined, retain the exact boundary factor `1-2^{-s-i tau}` rather than declaring opposite-sign cancellation;
3. prove that the complete explicit coherent main, after the finite `h` sum, material-`tau` integration, and parent-route restoration, is either exactly canceled by another retained physical exceptional main or is
   \[
   O_A(XY(\log N)^{-A});
   \]
4. prove the centered nonexceptional remainder at the same H4 budget.

A theorem controlling only the nonexceptional remainder, or only the `r_g=1` subbranch, is insufficient after Route279's repair.

This is strictly weaker than asking for a generic fixed-shift Möbius/prime theorem: it permits the exceptional modes explicitly and asks only for control after the exact matched mains are retained.

**Classification:** successor theorem remains `open`.

---

## 13. Finite diagnostics

`outputs/G621/checker.py` is diagnostic only. It uses only the Python standard library and verifies:

- all collar character rows for conductor `4`, `chi_8`, and `chi_{-8}`;
- the pointwise identity (621.5) on complete residue systems;
- the exact three-row 2-adic valuation support for `nu=2,3`;
- 25,468 direct `h-v` factorization cases with nonzero material `tau`;
- nonvanishing of `1-2^{-beta-i tau}` on representative positive `beta` and material frequencies.

The preserved output is

```text
LOCAL_COLLAR_CHARACTER_CASES 10
VALUATION_SUPPORT_ROWS 6
HV_FACTORIZATION_CASES 25468
BOUNDARY_NONVANISH_CASES 12
ALL_G621_DIAGNOSTICS_PASSED
```

No finite check is used as proof of an infinite Goldbach statement.

---

## 14. Primary-source and version discipline

The only external positive theorem needed by the new collar outer-pole proof beyond hostile-certified Route279 is the standard exceptional-zero input: the possible exceptional primitive real character has a real simple zero, so `L'(beta0,chi) != 0`. G621 directly re-read the published Klurman--Mangerel--Teräväinen primary TeX preserved in the workspace. Its explicit-formula argument states that the possible Landau--Page exceptional zero is real and simple and unique in the relevant conductor window. The published article is *Multiplicative functions in short arithmetic progressions*, Proc. London Math. Soc. 127 (2023), DOI `10.1112/plms.12546`.

A local Guo v3 archive was also inspected because Route279 used the one-exceptional-conductor architecture. The new G621 algebra does **not** positively depend on that revision: the exact collar character table, physical support, `h-v` factorization, and `E/L` nonvanishing are all derived from Route279 plus elementary arithmetic and the published KMT simple-zero input. This avoids importing any theorem whose public revision status is uncertain.

---

## 15. Claim classification

| Claim | G621 classification |
|---|---|
| Route279 repaired coherence `r_g in {1,2}` | **hostile-certified project input** |
| Route282/G613 fully aligned `r_g=1` bare `E/L` pole | **parent-checked input; independently analogous algebra rederived where needed** |
| collar identity `chi(c-an)=-chi(-a)chi(n)` | **proved lemma** |
| conductor-4 collar table | **proved lemma** |
| both conductor-8 collar tables | **proved lemma** |
| odd conductor-prime support criterion (621.18) | **proved lemma** |
| complete 2-adic physical support table Section 5 | **proved lemma** |
| collar `h-v` factorization (621.8) | **proved lemma** |
| bare collar series `F_2=E_2/L` | **proved lemma** |
| `E_2(beta0)` can vanish on nonempty collar support | **NO; proved nonvanishing** |
| `r_g=2` collar is deleted by `mu(u)mu(g)` | **NO** |
| 2-adic collar cancels neighboring aligned row | **NO at bare arithmetic level; exact factor `1-2^{-s-i tau}` is nonzero at `beta0`** |
| complete weighted physical `r_g=1` + `r_g=2` main is proved nonzero | **NOT CLAIMED** |
| complete physical third-pole H4 asymptotic | **OPEN / not claimed** |
| weakest successor theorem (621.41) | **OPEN / sufficient target** |
| whole H4 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

---

## 16. Provenance

SHA-256 values frozen during G621:

- `tasks/G621.md`: `cac255d95a219ec8c5a70e8ac920e6ad92559fe1f48ae4c97ff85ae8d4df4e03`;
- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Route279: `6f1a88dfaf51df7e77e266726d46306a42236dd3f77ba430709cf36a7e1277dc`;
- Route282: `eee8212466d6e7e68e3cb9ddfa38054a5d95d7d86861d5d721b5378e0a84729f`;
- G613 RESULT: `7bea6a0e6a1a9e202a3fe1cc8fe24750075afa3316d916b9001b9d3b8ecd46bd`;
- G610 RESULT: `bc52ebc223a2edcd82aa35c2a2e1fa352235fe2d37342b2ac566cae41a5c7fc8`;
- preserved KMT source archive: `fd7f866a7a9feb16a2341fbb62b66e1272cae6401a3b8aad963cfecc026cc7b6`;
- preserved local Guo v3 archive: `9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3` (not required positively for the new lemma).

No Lean/lake command was run. No push was performed. All G621-owned writes are under `outputs/G621/`.

## Bottom line

The repaired `r_g=2` 2-adic collar is a genuine additional exceptional hard core. Prime-by-prime, its conductor-4/8 phase differs from full alignment by exactly one sign. After the exact physical `g=(Bu,C)` collapse, squarefree support, material `g^{-i tau}` phase, and `mu(u)mu(g)` signs are retained, the target-sharing part is finite and the moving target-coprime direction is again `mu(v)chi(v)`.

Consequently the collar's bare outer transform is

\[
\frac{\text{nonzero finite target Euler factor}}{L(s,\chi)},
\]

with a genuine pole at the same exceptional zero. The only aligned/collar local recombination produces `1-2^{-s-i tau}`, which is nonzero at `s=beta0`.

So the repair enlarges the exceptional-main-aware successor theorem; it does not supply a cancellation or deletion mechanism.

**Goldbach remains OPEN.**
