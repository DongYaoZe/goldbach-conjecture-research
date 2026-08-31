# G638 RESULT — blind hostile duplicate of H4 r_g={1,2} no-cancellation and third-pole anatomy

Date: 2026-08-31  
Durable child: `goldbach-g638-260831`  
Logical session: `s_5501ce0fa7d803ab4bbbf8bf`

## Verdict

**BLIND HOSTILE PASS / STRUCTURAL CONFIRMATION.**

G638 independently reproduces the central G630 conclusion before reading G630 or Route295/298:

1. on the complete coherent exceptional branch `r_g in {1,2}`, the only genuinely mixed 2-adic `r_g=1/r_g=2` recombination has exact bare local factor
   \[
   \boxed{1-2^{-s-i\tau}};
   \]
2. at the exceptional pole `s=beta0>0`, this factor is nonzero for every real material `tau` because
   \[
   |1-2^{-\beta_0-i\tau}|\ge 1-2^{-\beta_0}>0;
   \]
3. after the squarefree target-sharing split `u=hv`, `(v,C)=1`, the moving coefficient is exactly
   \[
   \boxed{\mu(v)\chi(v)},
   \]
   and hence the bare outer series has another
   \[
   \boxed{E_{B,C,\chi,\tau}(s)/L(s,\chi)}
   \]
   direction with nonzero finite factor at `beta0`;
4. therefore the outer target-coprime variable supplies a **third exceptional pole direction**, in addition to the primitive-projector pole and the long-`n` same-character pole;
5. this is exact pole algebra only. A complete localized matched/third-pole asymptotic with `(M,g)=1`, factor/ratio localizers, endpoints, and the actual `tau` kernel remains **OPEN**.

After the blind provisional was frozen, comparison with `outputs/G630/RESULT.md`, Route295 and Route298 found **no contradiction**. The central factor `1-2^{-s-i tau}`, the nonzero `E/L` pole, the surviving `r_g=2` support and the third-pole theorem interface agree.

**No H4 closure is claimed. Goldbach remains OPEN.**

---

## 1. Blind-fence record

Before reading any of the forbidden comparison material, G638 read only the certified starting routes and pre-G630 definitions needed to unpack them:

- Route261 — all-`tau` primitive collapse and recentering;
- Route279 — repaired coherent exceptional double-pole anatomy;
- Route288 — full coherent outer `E/L` pole;
- pre-G630 Route250/251/282 definitions for the physical gcd and target-sharing split.

It did **not** read `outputs/G630`, Route295, Route298, or syntheses derived from them before the provisional freeze.

The frozen blind provisional is

`outputs/G638/BLIND_PROVISIONAL.md`

with SHA-256

`17b546ec70ceb46dceecaebd7a815d1f9ec97f709d2bed95c18bce237cd23b3c`.

Only after this file was made read-only and hashed was the comparison material opened.

---

## 2. Certified H4 coordinate and the two pre-existing pole directions

On one heavy-H4 row, Route261 gives

\[
q=Bu=ga,\qquad C=gc,\qquad C-qn=gM,\qquad (a,c)=1,
\]

and

\[
\boxed{
\mathcal P_q^{(\tau)}(gM)
=1_{\mu^2(g)=1}1_{(M,g)=1}
\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
}
\]

The physical outer coefficient also contains `mu(u)`, so the signed factor retained throughout is

\[
\boxed{\mu(u)\mu(g)g^{-i\tau}.}
\]

For the possible primitive real exceptional character `chi` of conductor

\[
q_0=2^\nu d,\qquad d\text{ odd},\qquad \nu\in\{0,2,3\},
\]

with simple real zero `beta0`, Route279 gives the primitive-projector Dirichlet factor

\[
-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)}
\]

with pole at

\[
s=\beta_0-i\tau
\]

and residue

\[
\boxed{
-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
}
\]

On the coherent same-character reflected branch, the long `n` coefficient is `mu(n)chi(n)`, hence

\[
\sum_n\frac{\mu(n)\chi(n)}{n^s}=\frac1{L(s,\chi)},
\]

giving the second exceptional pole direction at `s=beta0`.

G638 keeps these two directions explicit and asks whether the remaining outer variable introduces a third one.

---

## 3. Exact coherent mod-4/8 phase

The repaired coherent condition is

\[
Q_*:=q_0/(q_0,2)\mid c,
\]

equivalently

\[
r_g:=q_0/(q_0,c)\in\{1,2\}.
\]

For `r_g=1`,

\[
\chi(c-an)=\chi(-a)\chi(n).
\]

For `r_g=2`, necessarily `nu in {2,3}` and the only missing conductor factor is one factor of 2. G638 directly checks the primitive real character tables:

- modulo 4, `c=2 mod 4` gives
  \[
  \chi_4(c-an)=-\chi_4(-a)\chi_4(n);
  \]
- for both primitive real characters modulo 8, `c=4 mod 8` gives the same minus sign.

Thus on every repaired unit row

\[
\boxed{
\chi(c-an)=-\chi(-a)\chi(n)
\qquad (r_g=2).
}
\]

The diagnostic `blind_local_check.py` checks all odd residue classes for conductor 4 and both conductor-8 characters.

---

## 4. Target-sharing split and exact moving coefficient

For nonzero physical `mu(u)`, split uniquely

\[
\boxed{
u=hv,
\qquad h\mid\operatorname{rad}(C),
\qquad (v,C)=1.
}
\]

Then

\[
g_h=(Bhv,C)=(Bh,C)
\]

is independent of `v`. Put

\[
a_h=Bh/g_h,
\qquad c_h=C/g_h.
\]

The complete **bare arithmetic coefficient** on the coherent branch is

\[
\sigma(r_g(h))
\mu(hv)\mu(g_h)g_h^{-i\tau}
\chi\!\left(-\frac{Bhv}{g_h}\right),
\]

where

\[
\sigma(1)=+1,
\qquad
\sigma(2)=-1.
\]

Because `(v,C)=1`, every conductor prime dividing the coherent target is coprime to `v`, and the coefficient factors exactly as

\[
\boxed{
A_\tau(h)\,\mu(v)\chi(v),
}
\]

with

\[
A_\tau(h)
=
\sigma(r_g(h))
\mu(h)\mu(g_h)g_h^{-i\tau}
\chi(-a_h).
\]

This is an exact coefficient identity before the physical localized integral and `(M,g_h)=1` mask are absorbed.

---

## 5. Exact 2-adic recombination table

Assume `nu in {2,3}` and write

\[
b=v_2(B),\qquad c_2=v_2(C),\qquad \epsilon=v_2(h)\in\{0,1\}.
\]

Since `v` is target-coprime, it is odd. On a nonempty squarefree primitive row,

\[
\gamma:=v_2(g_h)=b+\epsilon\le1,
\]

and

\[
v_2(c_h)=c_2-b-\epsilon.
\]

The row is

\[
\begin{cases}
r_g=1,&c_2-b-\epsilon\ge\nu,\\
r_g=2,&c_2-b-\epsilon=\nu-1,\\
\text{incoherent},&c_2-b-\epsilon<\nu-1.
\end{cases}
\]

The physical 2-adic Möbius sign is

\[
(-1)^{\epsilon+\gamma}=(-1)^b,
\]

so it is independent of the toggle `epsilon`. The remaining row factors are

\[
2^{-i\tau(b+\epsilon)}
\quad\text{and}\quad
2^{-s\epsilon}
\]

from `g^{-i tau}` and the outer Dirichlet weight `h^{-s}`.

Set

\[
x=2^{-s-i\tau}.
\]

After dividing out the common odd/unit character factor, the exact nonempty local table is:

| `v2(B)` | `v2(C)` | rows | normalized local factor |
|---:|---:|---|---|
| 0 | `nu-1` | only `r_g=2` | `-1` |
| 0 | `nu` | one `r_g=1` + one `r_g=2` | `1-x` |
| 0 | `>=nu+1` | both `r_g=1` | `1+x` |
| 1 | `nu` | only `r_g=2` | `+2^{-i tau}` |
| 1 | `>=nu+1` | only `r_g=1` | `-2^{-i tau}` |
| `>=2` | any | squarefree `g` impossible | empty |

Therefore the **only** genuine `r_g=1/r_g=2` pair occurs when

\[
\boxed{v_2(B)=0,\qquad v_2(C)=\nu,}
\]

and its local polynomial is

\[
\boxed{1-2^{-s-i\tau}.}
\]

At the exceptional pole,

\[
\boxed{
|1-2^{-\beta_0-i\tau}|
\ge1-2^{-\beta_0}>0.
}
\]

Hence the two coherent rows **cannot cancel their bare exceptional pole**.

This is the central blind G638 result.

---

## 6. Why the tempting sign cancellation is false

If one compares only the character phases, the two paired rows have opposite signs. That is insufficient.

Moving from the fully aligned row to its half-aligned partner toggles the target-sharing factor 2:

\[
h\mapsto2h,
\qquad
g_h\mapsto2g_h.
\]

The two physical Möbius signs both flip,

\[
\mu(2h)=-\mu(h),
\qquad
\mu(2g_h)=-\mu(g_h),
\]

so their product does **not** change sign. The repaired character phase flips once, while `g^{-i tau}` contributes `2^{-i tau}` and the outer Dirichlet weight contributes `2^{-s}`.

Thus the exact ratio is

\[
\boxed{-2^{-s-i\tau},}
\]

not `-1`, and the recombined factor is `1-2^{-s-i tau}` rather than zero.

---

## 7. The `(M,g)=1` mask is retained and does not provide a universal deletion

The full primitive collapse contains

\[
1_{(M,g)=1},
\qquad M=c-an.
\]

G638 does **not** erase this mask when forming the bare outer Euler factor.

On the coherent 2-adic unit layer, `n` and `a` are odd while `c` is even, so

\[
M=c-an\equiv1\pmod2.
\]

Thus the 2-part of the mask is automatic even on an even-`g` `r_g=2` row.

After the provisional comparison, G638 independently rederived the same-pole odd-prime local mask factors recorded in G630. For `p|g`, `p\nmid q0`:

- if `p|a`, the mask is automatic and the factor is `1`;
- if `p\nmid a` and `p|c`, the same-pole multiplier is
  \[
  \boxed{\gamma_p(s)=\frac1{1-\chi(p)p^{-s}};}
  \]
- if `p\nmid ac`, excluding the one nonzero residue `n=c\bar a mod p` and retaining only the principal mod-`p` component of that exclusion gives
  \[
  \boxed{
  \gamma_p(s)
  =1-\frac1{(p-1)(1-\chi(p)p^{-s})}.
  }
  \]

Nonprincipal mod-`p` twists are different character directions. The directly read KMT/Guo primary exceptional-window material gives one possible real primitive exceptional character in the relevant near-1 window, so these twists do not recreate the same pole at `beta0`.

In the inherited near-1 window every displayed same-pole factor is nonzero. Therefore the exact gcd mask changes the residue by a finite nonzero factor; it does not yield a hidden algebraic cancellation.

This post-provisional mask audit is consistent with, but was not needed to obtain, the frozen blind factor `1-2^{-s-i tau}`.

---

## 8. The target-coprime variable gives a third 1/L direction

For each fixed target-sharing `h`, the moving coefficient is literally `mu(v)chi(v)` with `(v,C)=1`. Hence for `Re s>1`, directly from the Euler product,

\[
\begin{aligned}
\sum_{(v,C)=1}\frac{\mu(v)\chi(v)}{v^s}
&=\prod_{p\nmid C}(1-\chi(p)p^{-s})\\
&=\frac1{L(s,\chi)}
\prod_{p\mid C}(1-\chi(p)p^{-s})^{-1}.
\end{aligned}
\]

Summing the finite target-sharing `h` states therefore gives

\[
\boxed{
F_\tau(s)=\frac{E_{B,C,\chi,\tau}(s)}{L(s,\chi)}.
}
\]

The finite target factor is nonzero at `beta0`:

- the mixed 2-adic factor is `1-2^{-beta0-i tau}` and is nonzero;
- the same-branch factor `1+2^{-beta0-i tau}` is also nonzero;
- singleton local factors are nonzero;
- every remaining two-term target factor is bounded below by `1-p^{-beta0}>0` after normalization;
- the Euler corrections `(1-chi(p)p^{-beta0})^{-1}` are nonzero because `|chi(p)p^{-beta0}|<1`.

Thus

\[
\boxed{E_{B,C,\chi,\tau}(\beta_0)\ne0.}
\]

Since `beta0` is simple,

\[
\boxed{
\operatorname*{Res}_{s=\beta_0}F_\tau(s)
=\frac{E_{B,C,\chi,\tau}(\beta_0)}{L'(\beta_0,\chi)}\ne0.
}
\]

This is the **third exceptional pole direction**:

1. the primitive projector contributes the `-L'/L` pole;
2. the long-`n` same-character Möbius sequence contributes `1/L`;
3. the outer target-coprime `v` sequence contributes another `1/L`.

This does **not** by itself prove that the physical H4 term equals the product of three independent residues.

---

## 9. Localizers and material tau: exact scope of the result

The physical H4 contribution still contains:

- the signed one-count factor `mu(u)mu(g)`;
- `1_{(M,g)=1}`;
- the exact factor-window and ratio localizers;
- the Route261 row transformations `E=gE'`, `E0 -> E0/g`, and ratio scale `R -> gR`;
- physical endpoints, including `M=c-an>0`;
- the material inverse ratio transform in `tau`;
- the primitive-projector residue
  \[
  -L'(\beta_0-2i\tau,\chi)/L'(\beta_0,\chi);
  \]
- the long-`n` exceptional residue;
- the finite target/gcd factors above.

The two paired 2-adic rows have different `h`, `g`, primitive target and rescaled factor windows. Therefore `1-2^{-s-i tau}` is an exact **bare arithmetic recombination factor**, not an assertion that two physical localized integrals are scalar multiples of each other.

No pointwise or integrated cancellation in `tau` is claimed. The actual tau kernel must survive any future matched-pole extraction.

Consequently the surviving theorem target is a **complete localized third-pole extraction/recombination theorem**, not another nonexceptional centering lemma.

---

## 10. Post-provisional comparison with G630 / Route295 / Route298

Only after the frozen blind provisional was hashed did G638 read the comparison material.

### Agreement

G630 independently states the same central identities:

- `r_g=2` survives only in its precise two 2-adic target states;
- the repaired phase is `-chi(-a)`;
- `u=hv` gives `A_{2,tau}(h)mu(v)chi(v)`;
- the bare outer series is `E_{2,tau}(s)/L(s,chi)` with `E(beta0)!=0`;
- the natural `r_g=1/r_g=2` toggle has exact factor
  \[
  1-2^{-s-i\tau};
  \]
- the physical gcd mask does not kill the same pole;
- the target-coprime outer variable is the third exceptional pole direction;
- the fully localized third-pole formula remains a theorem target, not an established asymptotic.

Route295 summarizes exactly this candidate interface, and Route298 keeps the complete localized matched/third-pole main as an open H4 front.

### Precision reconciliation

The blind table in Section 5 describes the **full coherent** branch. Thus for `v2(C)>=nu+1` it correctly lists only `r_g=1` rows. G630's sharper `r_g=2`-only support theorem says that an `r_g=2` row itself can occur only for

\[
\boxed{v_2(C)\in\{\nu-1,\nu\}.}
\]

These statements are consistent, not contradictory.

### Hostile verdict

No post-provisional source revealed a sign error, missing factor 2, or accidental cancellation in the blind derivation. The blind central conclusion therefore **passes** comparison.

---

## 11. Primary-source audit

G638 directly read the cached primary KMT/Guo texts after the blind provisional.

### KMT

`outputs/G610/sources/kmt_linnik.tex`  
SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.

The source explicitly states that in the relevant zero-free alternative there is at most one exceptional zero, and that it is **real and simple** and belongs to a real character.

`outputs/G610/sources/kmt_mainthms.tex`  
SHA-256 `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

This is the primary KMT theorem source used by the inherited exceptional-character architecture.

### Guo

`outputs/G610/sources/guo_exceptional_modulus.tex`  
SHA-256 `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`.

The source retains one possible primitive real exceptional conductor across the whole outer family and explicitly embeds all relevant bad-zero windows into one Landau--Page uniqueness window.

No primary source is used to claim the unresolved third-pole asymptotic.

---

## 12. Diagnostics and provenance

`outputs/G638/blind_local_check.py` performs finite exact diagnostics only. It checks:

- every odd mod-4 residue for the `r_g=1/2` phase;
- every odd residue for both primitive real mod-8 characters;
- the normalized 2-adic target-sharing table;
- the exact mixed local polynomial `1-2^{-s-i tau}`.

Current output begins:

`G638 blind exact local diagnostics: PASS`.

Blind input hashes:

- Route261: `799db30e92ec56584904115084e312bbe330a7183305c6d9eae002d7911c8426`;
- Route279: `6f1a88dfaf51df7e77e266726d46306a42236dd3f77ba430709cf36a7e1277dc`;
- Route288: `cbaca321fa4f357f70b7760badd6e92d9220435c775ac978ef9b03caf30cda89`.

Post-provisional comparison hashes:

- G630 RESULT: `375b0dcbbd120101ef8e1087c918167df4053895e7baa12a9070b4478a2ba21b`;
- Route295: `8a0476faf58fbb5394f6bd7f232fc0e6c9c602fbe43b52618adb4d20717995c4`;
- Route298: `00bfaee41534993391a987de2e337f9eddceab4a7f924d3075cd263d8ae3b2f0`.

Finite checks are diagnostic, not proof of the infinite conjecture.

---

## 13. Claim classification

| Claim | G638 classification |
|---|---|
| mod-4/8 `r_g=2` phase is `-chi(-a)` | **proved exact** |
| full coherent squarefree target-sharing coefficient factors as `A_tau(h)mu(v)chi(v)` | **proved exact** |
| exact mixed 2-adic factor is `1-2^{-s-i tau}` | **proved exact** |
| that factor is nonzero at `s=beta0` for all real `tau` | **proved exact** |
| bare `r_g=1/r_g=2` exceptional-pole cancellation | **refuted** |
| target-coprime outer direction gives another `1/L(s,chi)` | **proved exact Dirichlet algebra** |
| finite target factor is nonzero at `beta0` | **proved pole algebra**, using certified coherent support and direct local bounds |
| possible exceptional zero is real/simple/unique in inherited window | **literature-dependent; primary KMT/Guo read directly** |
| `(M,g)=1` same-pole mask gives a universal zero | **refuted at pole algebra level** |
| product of three bare exceptional directions automatically equals the physical H4 asymptotic | **not proved** |
| arbitrary-log remainder for the fully localized third-pole extraction | **OPEN** |
| whole H4 deletion | **OPEN** |
| Goldbach | **OPEN** |

---

## Bottom line

The hostile duplicate confirms that the repaired coherent H4 branch is not rescued by an `r_g=1/r_g=2` sign cancellation.

The most cancellation-friendly local pairing produces

\[
\boxed{1-2^{-\beta_0-i\tau}\ne0,}
\]

not zero. The target-coprime outer variable then recreates the exceptional character sequence one level farther out:

\[
\boxed{\mu(v)\chi(v)\quad\Longrightarrow\quad E_\tau(s)/L(s,\chi).}
\]

Therefore the correct maintained obstruction is a **localized matched/third-pole main**, not a missing bare arithmetic cancellation.

**H4 remains OPEN. Binary Goldbach remains OPEN.**
