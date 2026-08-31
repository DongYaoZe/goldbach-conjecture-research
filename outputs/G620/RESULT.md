# G620 RESULT — blind hostile duplicate certifies the H4 outer E/L pole and extends it through the repaired r_g=2 collar

Date: 2026-08-31
Durable child: `goldbach-g620-260831`
Logical session: `s_178177bf7dfcefb70f560637`

## Verdict

**PASS + STRICT 2-ADIC COLLAR STRENGTHENING.**

G620 independently reproduces the structural core of G613/Route282 without reading them before the blind freeze: after exact H4 primitive gcd collapse, the physical outer `mu(u)mu(g)` signs do not kill the exceptional real-character direction. The target-sharing part is finite, while the genuinely moving part is exactly

\[
\mu(v)\chi(v).
\]

Its bare Dirichlet series is

\[
\boxed{
F_\tau(s)=\frac{E_{B,C,\chi,\tau}(s)}{L(s,\chi)},
}
\]

and, whenever the coherent local support is nonempty,

\[
\boxed{E_{B,C,\chi,\tau}(\beta_0)\ne0}
\]

for every real material `tau`, where `beta_0` is the simple exceptional real zero.

The post-freeze comparison shows a genuine strengthening. G613/Route282 state this on the stronger subbranch

\[
q_0\mid c.
\]

Starting instead from hostile-certified Route279, G620 proves the same nonvanishing finite-Euler-over-`L` structure on the entire repaired coherent branch

\[
\boxed{
Q_*:=\frac{q_0}{(q_0,2)}\mid c,
}
\]

i.e. including the surviving primitive-real 2-adic collar `r_g=q_0/(q_0,c)=2`. Thus G620 is an independent blind duplicate of Route282 on `q_0|c` and an exact extension through the Route279 `r_g=2` collar.

This is a **bare outer arithmetic pole lemma**, not a complete localized H4 asymptotic. The actual H4 exceptional main still carries the `(M,g)=1` mask, physical localizers, the `m=C-Bun` support, the inner matched exceptional residues, endpoint restrictions, and material-frequency integration. No whole H4 deletion is proved.

**Goldbach remains OPEN.**

---

## 1. Hostile-certified starting point

For one heavy-H4 physical row, hostile-certified Route261 gives

\[
q=Bu=ga,\qquad C=gc,\qquad M=c-an,\qquad (a,c)=1,
\]

and for every real material ratio frequency `tau`,

\[
\boxed{
\mathcal P_{Bu}^{(\tau)}(C-Bun)
=
1_{\mu^2(g)=1}1_{(M,g)=1}
\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
}
\tag{620.1}
\]

The physical outer H4 coefficient also contains `mu(u)`. No positive norm is taken in the argument below, so both physical Möbius signs are retained exactly once.

Hostile-certified Route279 supplies the possible unique primitive real exceptional character `chi`, conductor

\[
q_0=2^\nu q_{\rm odd},\qquad \nu\in\{0,2,3\},
\]

with simple real exceptional zero `beta_0`, and the repaired coherent condition

\[
\boxed{
Q_*:=q_0/(q_0,2)\mid c.
}
\tag{620.2}
\]

The primary KMT source explicitly records the possible exceptional zero as real and simple and attached to a real nonprincipal character; Guo's primary exceptional-modulus section supplies the one-conductor bookkeeping used by Route279. No withdrawn or corrected positive theorem is used here.

---

## 2. Exact same-character phase on the whole repaired coherent branch

Assume (620.2). Since `(a,c)=1`, every prime dividing `q_0` is absent from `a`, so

\[
(a,q_0)=1.
\]

On the full-conductor unit layer `(n,q_0)=1`, the same exceptional-character phase is pointwise coherent:

\[
\boxed{
\chi(c-an)=\varepsilon_\chi(a,c)\chi(n),
\qquad |\varepsilon_\chi(a,c)|=1.
}
\tag{620.3}
\]

Moreover its moving `a`-dependence is exactly a character factor:

\[
\boxed{
\varepsilon_\chi(a,c)=\eta_\chi(c)\chi(a),
\qquad |\eta_\chi(c)|=1,
}
\tag{620.4}
\]

where `eta_chi(c)` depends only on the finite conductor/target-sharing data.

For every odd conductor prime, `p|c`, hence locally

\[
\chi_p(c-an)=\chi_p(-a)\chi_p(n).
\]

The only distinction between the strong `q_0|c` branch and the repaired Route279 branch occurs at the primitive 2-part. G620 independently derives the complete unit-phase table.

### Conductor 4

For `chi_4` and odd `a,n`,

\[
\frac{\chi_4(c-an)}{\chi_4(a)\chi_4(n)}
=
\begin{cases}
-1,&c\equiv0\pmod4,\\
+1,&c\equiv2\pmod4.
\end{cases}
\tag{620.5}
\]

### Conductor 8, `chi_8=(2/\cdot)`

\[
\frac{\chi_8(c-an)}{\chi_8(a)\chi_8(n)}
=
\begin{cases}
+1,&c\equiv0\pmod8,\\
-1,&c\equiv4\pmod8.
\end{cases}
\tag{620.6}
\]

### Conductor 8, `chi_{-8}=(-2/\cdot)`

\[
\frac{\chi_{-8}(c-an)}{\chi_{-8}(a)\chi_{-8}(n)}
=
\begin{cases}
-1,&c\equiv0\pmod8,\\
+1,&c\equiv4\pmod8.
\end{cases}
\tag{620.7}
\]

Thus the repaired `r_g=2` collar still has unit-size same-character coherence. The 2-adic phase can flip sign, but it does not vanish.

The persisted finite checker exhaustively verifies (620.5)--(620.7) on all unit residues modulo 4 and 8.

**Classification:** `proved_lemma` from finite character algebra.

---

## 3. Exact target-sharing / moving-direction factorization

For squarefree `u`, split uniquely

\[
\boxed{
u=h v,
\qquad h=(u,\operatorname{rad} C),
\qquad h\mid\operatorname{rad} C,
\qquad (v,C)=1.
}
\tag{620.8}
\]

Because `v` has no target prime,

\[
g=(Bhv,C)=(Bh,C)=:g_h
\tag{620.9}
\]

is independent of `v`. Put

\[
a_h=Bh/g_h,\qquad c_h=C/g_h.
\]

Then

\[
a=a_hv,\qquad c=c_h.
\]

On an admissible coherent row, `q_0` is supported inside `C`, so `(v,q_0)=1`. By complete multiplicativity of `chi` and (620.4),

\[
\varepsilon_\chi(a_hv,c_h)
=\varepsilon_\chi(a_h,c_h)\chi(v).
\tag{620.10}
\]

Also `mu(u)=mu(h)mu(v)`. Hence the complete bare physical outer exceptional coefficient factors exactly as

\[
\boxed{
\mu(u)\mu(g_h)g_h^{-i\tau}
\varepsilon_\chi(a_hv,c_h)
=A_\tau(h)\mu(v)\chi(v),
}
\tag{620.11}
\]

where

\[
\boxed{
A_\tau(h)
=
\mu(h)\mu(g_h)g_h^{-i\tau}
\varepsilon_\chi(a_h,c_h).
}
\tag{620.12}
\]

For every admissible `h`,

\[
|A_\tau(h)|=1.
\]

This answers the principal G620 question: target-sharing primes contribute only a finite signed factor; the moving target-coprime direction is literally `mu(v)chi(v)`. Shared target primes can neutralize rather than multiply Möbius randomness because the same prime may enter both `u` and `g`.

**Classification:** `proved_lemma`.

---

## 4. Bare outer Dirichlet series

Let `H_al` be the finite set of squarefree `h|rad(C)` satisfying the bare coherent conditions

\[
\mu^2(g_h)=1,
\qquad
Q_*\mid c_h=C/g_h.
\tag{620.13}
\]

Define the bare repaired-coherent coefficient

\[
\omega_\tau(u)
=
1_{\mu^2(u)=1}
1_{\mu^2((Bu,C))=1}
1_{Q_*\mid C/(Bu,C)}
\mu(u)\mu((Bu,C))(Bu,C)^{-i\tau}
\varepsilon_\chi\!\left(\frac{Bu}{(Bu,C)},\frac{C}{(Bu,C)}\right).
\tag{620.14}
\]

Then, initially for `Re(s)>1`, (620.11) gives

\[
\begin{aligned}
F_\tau(s)
&:=\sum_{u\ge1}\frac{\omega_\tau(u)}{u^s}\\
&=
\left(\sum_{h\in H_{\rm al}}\frac{A_\tau(h)}{h^s}\right)
\sum_{(v,C)=1}\frac{\mu(v)\chi(v)}{v^s}.
\end{aligned}
\tag{620.15}
\]

The moving Euler product is exact:

\[
\boxed{
\sum_{(v,C)=1}\frac{\mu(v)\chi(v)}{v^s}
=
\frac{1}{L(s,\chi)}
\prod_{p\mid C}(1-\chi(p)p^{-s})^{-1}.
}
\tag{620.16}
\]

Thus

\[
F_\tau(s)=\frac{E_{B,C,\chi,\tau}(s)}{L(s,\chi)},
\tag{620.17}
\]

where the numerator is a finite target factor.

---

## 5. The complete finite target factor cannot cancel at `beta_0`

The blind provisional already proved nonvanishing after freezing one target-sharing pattern. Post-freeze hostile comparison suggested the stronger question: can the **sum over all admissible target-sharing patterns** cancel?

It cannot.

Every condition defining `H_al` is prime-local. The coefficient (620.12) is also a product of local unit phases, up to one harmless global unit. Therefore

\[
\boxed{
\sum_{h\in H_{\rm al}}A_\tau(h)h^{-s}
=
\zeta_\tau
\prod_{p\mid C}
\left(\sum_{e\in\mathcal E_p}z_{p,e}(\tau)p^{-es}\right),
}
\tag{620.18}
\]

where

- `|zeta_tau|=1`;
- each nonempty local exponent set `E_p` is a subset of `{0,1}`;
- every allowed local coefficient satisfies
  \[
  |z_{p,e}(\tau)|=1.
  \]

If the global coherent support is nonempty, every local `E_p` is nonempty. Hence a local factor is either one nonzero monomial or a two-term polynomial

\[
z_{p,0}+z_{p,1}p^{-s}.
\]

At the real exceptional zero `beta_0>0`,

\[
\boxed{
|z_{p,0}+z_{p,1}p^{-\beta_0}|
\ge1-p^{-\beta_0}>0.
}
\tag{620.19}
\]

This proof is insensitive to the 2-adic sign flip in the `r_g=2` collar and also to the material factor `p^{-i\tau}`, because both have modulus one.

The second finite factor in (620.16) is also nonzero at `beta_0`:

\[
1-\chi(p)p^{-\beta_0}\ne0
\]

for every `p`, since either `chi(p)=0` or `|chi(p)p^{-\beta_0}|<1`.

Consequently, whenever the repaired coherent support is nonempty,

\[
\boxed{
E_{B,C,\chi,\tau}(\beta_0)\ne0.
}
\tag{620.20}
\]

Because `beta_0` is a simple zero,

\[
\boxed{
\operatorname*{Res}_{s=\beta_0}F_\tau(s)
=
\frac{E_{B,C,\chi,\tau}(\beta_0)}{L'(\beta_0,\chi)}
e0.
}
\tag{620.21}
\]

Thus the complete finite target-sharing reassembly cannot algebraically kill the exceptional outer pole.

**Classification:** `proved_lemma`, using the primary-source simple-zero input.

---

## 6. Exact p-adic / squarefree-g empty-row classification

Fix a prime `p` and write

\[
b=v_p(B),\qquad d=v_p(C),\qquad e=v_p(u)\in\{0,1\}
\]

on the physical `mu(u)` support. Then

\[
r:=v_p(g)=\min(b+e,d),
\quad
\alpha:=v_p(a)=b+e-r,
\quad
\gamma:=v_p(c)=d-r.
\tag{620.22}
\]

### 6.1 Physical squarefreeness

If `v_p(u)>=2` for any prime, the physical `mu(u)` coefficient is zero.

Route261's exact squarefree-g gate is

\[
\boxed{r\le1.}
\tag{620.23}
\]

For a fixed local choice `e`, the row is squarefree-g empty iff

\[
\boxed{d\ge2\quad\text{and}\quad b+e\ge2.}
\tag{620.24}
\]

### 6.2 Repaired coherent conductor condition

For `p|Q_*`, put

\[
\lambda_p=v_p(Q_*)\ge1.
\]

The repaired coherent condition is

\[
\gamma=d-r\ge\lambda_p.
\tag{620.25}
\]

Since `lambda_p>=1`, this forces `r=b+e<d`. Combining (620.23) and (620.25) gives the exact equivalent criterion

\[
\boxed{
 b+e\le1,
 \qquad
 b+e\le d-\lambda_p.
}
\tag{620.26}
\]

Therefore the repaired coherent branch is locally empty at `p|Q_*` iff no `e in {0,1}` satisfies (620.26), equivalently

\[
\boxed{
 b\ge2
 \quad\text{or}\quad
 b>d-\lambda_p.
}
\tag{620.27}
\]

The `p|u` local choice survives exactly when

\[
\boxed{b=0,\qquad d\ge\lambda_p+1.}
\tag{620.28}
\]

For odd `p|q_0`, `lambda_p=v_p(q_0)=1`. At `p=2`,

\[
\lambda_2=
u-1
\]

on the repaired Route279 branch. Hence the strong `q_0|c` formula of G613 is recovered by replacing `lambda_2=nu-1` with `nu`; G620 adds exactly the one-2-adic-valuation collar permitted by Route279.

### 6.3 Exact `(M,g)=1` local zeros

When `r=1`, the primitive-collapse mask also requires `p∤M=c-an`. There are exactly three valuation patterns.

1. If `d>=2`, squarefree-g forces `b+e=1`. Then `alpha=0`, `gamma=d-1>=1`, and
   \[
   M\equiv-an\pmod p,
   \qquad
   \boxed{p|M\iff p|n.}
   \tag{620.29}
   \]
2. If `d=1` and `b+e>=2`, then `gamma=0`, `alpha>=1`, so
   \[
   M\equiv c\not\equiv0\pmod p;
   \]
   this prime creates no `(M,g)` zero.
3. If `d=1` and `b+e=1`, then `a,c` are both units and
   \[
   \boxed{p|M\iff n\equiv c\bar a\pmod p.}
   \tag{620.30}
   \]

The persisted finite checker verifies these alternatives for `p=2,3,5,7` over all tested valuation patterns.

### 6.4 Full-conductor exceptional unit layer

The primitive `q_0` exceptional mode itself lives on

\[
(n,q_0)=1.
\]

If a conductor prime divides `n`, the same full-conductor character factor vanishes or drops conductor; this is an exceptional-channel deletion, not a whole H4 row estimate.

**Classification:** (620.23)--(620.30) are exact algebraic/local component conditions.

---

## 7. Blind comparison with G613 / Route282 / Route286

The strict blind order was respected. `outputs/G620/PROVISIONAL.md` was written and set read-only before any read of G613, Route282, or Route286.

Frozen blind provisional SHA-256:

`99b52a3f76306a885047619de065b0a578a1d240ad4c2d504e89f8ce93b0d440`.

Only after that freeze were the comparison files opened.

### Agreement

G613 independently has the same core factorization on `q_0|c`:

\[
\mu(u)\mu(g)g^{-i\tau}\chi(-Bu/g)
=A_\tau(h)\mu(v)\chi(v),
\]

and the same finite-Euler-over-`L` conclusion with nonzero numerator at `beta_0`. Its nonvanishing argument is the same robust local inequality (620.19). This independently validates the blind G620 core.

G613's strong-alignment p-adic criterion

\[
b+e\le1,
\qquad b+e\le d-v_p(q_0)
\]

is exactly the specialization of (620.26) from `Q_*|c` to `q_0|c`.

### Strengthening

Route282 explicitly notes that G613 does **not** cover the whole `r_g=2` collar. G620's blind derivation began from the hostile-certified repaired Route279 condition and proves that the same outer `E/L` obstruction survives there too. The key facts are:

1. the primitive real 2-adic same-character coefficient remains unit magnitude on `c=2 mod4` or `c=4 mod8`;
2. all finite target-sharing local coefficients still have modulus one;
3. the complete finite local polynomial at `beta_0` cannot vanish by (620.19).

Thus the structural candidate Route282 is independently duplicated on its stated strong branch and can be sharpened to the whole hostile-certified Route279 coherent `r_g in {1,2}` branch.

**Classification:** `proved structural strengthening`, conditional only on the already hostile-certified Route261/279 and primary exceptional-zero inputs.

---

## 8. Why this is not a localized H4 asymptotic

The identity

\[
F_\tau(s)=E_{B,C,\chi,\tau}(s)/L(s,\chi)
\]

is deliberately a bare arithmetic coefficient theorem. It does **not** justify shifting a Perron contour for the physical H4 packet or claiming a third-pole asymptotic.

The true physical exceptional main still contains:

- `1_{(M,g)=1}`, which can couple the moving `v` residue to the inner `n`;
- the exact `m=C-Bun` support and factor/ratio localizers;
- the projector exceptional residue at `s=beta_0-i tau`;
- the long-`n` `mu(n)chi(n)` exceptional residue;
- the progression normalization and finite gcd/residue masks;
- endpoint restrictions and material `tau` integration;
- finite target-sharing restoration before any sectorwise conclusion.

Therefore the pole lemma proves a **no-free-lunch obstruction**: the outer Möbius signs cannot be invoked as generic cancellation. It does not prove that the physical exceptional main is large, small, or asymptotic to a particular explicit quantity.

The honest successor remains an exceptional-main-aware signed outer theorem: extract the complete localized matched-pole main on the repaired coherent branch, then prove its restored signed outer sum is arbitrary-log small or that it cancels by an exact physical recombination. A theorem controlling only the centered nonexceptional remainder is insufficient.

---

## 9. Finite diagnostics

`outputs/G620/check_g620.py` is diagnostic only. Its final run reports

```text
TWO_ADIC_PHASE_TABLE_PASS
LOCAL_M_GCD_TABLE_PASS
REPAIRED_PADIC_CRITERION_PASS
FINITE_COLLAR_q0=4_tested=2139_minabs=0.359668686289
FINITE_COLLAR_q0=8_tested=1071_minabs=0.388192586192
FINITE_COLLAR_q0=8_tested=1071_minabs=0.295670184893
ALL_G620_DIAGNOSTICS_PASSED
```

These finite checks support the exact local algebra but are not used as proof of any infinite Goldbach statement.

---

## 10. Claim classification

| Claim | G620 classification |
|---|---|
| Route261 all-`tau` primitive collapse | **hostile-certified input** |
| Route279 repaired coherent branch `q_0/(q_0,2)|c` | **hostile-certified input** |
| primitive exceptional zero real/simple | **primary-source input** |
| exact mod-4/mod-8 repaired-collar phase | **proved independently** |
| outer target-sharing / moving `mu(v)chi(v)` factorization | **proved independently** |
| bare outer Dirichlet series is finite factor / `L(s,chi)` | **proved independently** |
| complete finite target factor is nonzero at `beta_0` | **proved independently** |
| G613/Route282 strong branch `q_0|c` | **blindly duplicated / PASS** |
| extension through Route279 `r_g=2` collar | **proved strengthening** |
| repaired p-adic criterion (620.26) | **proved exact** |
| squarefree-g and `(M,g)` empty-row tables | **proved exact** |
| outer physical Möbius signs automatically delete exceptional main | **NO** |
| bare pole lemma implies complete localized H4 asymptotic | **NO** |
| whole H4 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

---

## 11. Primary/source provenance

Positive source hashes used by G620:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- task G620: `65ab6f74a4f22a03db6345bd1e11417336f04dce338c1cb377befc88630e3105`;
- hostile-certified Route261: `799db30e92ec56584904115084e312bbe330a7183305c6d9eae002d7911c8426`;
- hostile-certified Route279: `6f1a88dfaf51df7e77e266726d46306a42236dd3f77ba430709cf36a7e1277dc`;
- Guo 2026 exceptional-modulus primary section: `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`;
- KMT `mainthms.tex`: `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`;
- KMT `multiplicative.tex`: `e40aabffe29a72de54ee4c898b803c13fd4cde0f2bee7cc973d0022fe3bd19f0`;
- KMT `linnik.tex`: `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.

Post-freeze comparison only:

- G613 RESULT: `7bea6a0e6a1a9e202a3fe1cc8fe24750075afa3316d916b9001b9d3b8ecd46bd`;
- Route282: `eee8212466d6e7e68e3cb9ddfa38054a5d95d7d86861d5d721b5378e0a84729f`;
- Route286: `7eb6ea1543173eba55b63534f50c895723dd402667707cf55f8997bf0d57ab2c`.

No Lean/lake command was used. No push was performed. All writes are confined to `outputs/G620/`.

## Bottom line

The G613 outer-pole phenomenon survives an independent strict-blind hostile replay. More strongly, the exact outer `E/L` obstruction is not confined to `q_0|c`: after the repaired primitive-real 2-adic anatomy is kept, it persists throughout the full Route279 coherent branch `q_0/(q_0,2)|c`. The finite target-sharing reassembly cannot cancel the pole at the real exceptional zero.

This sharpens the theorem interface but does not close H4.

**Goldbach remains OPEN.**
