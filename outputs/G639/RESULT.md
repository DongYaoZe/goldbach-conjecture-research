# G639 RESULT — hostile source/localizer audit of the G630 exceptional third-pole functional

Date: 2026-08-31

Status: **REPAIR. G630's bare exceptional arithmetic core PASSES, but the complete `(M,g)=1` pole ledger and the localized third-pole extraction require source/range repairs. H4 remains OPEN. Goldbach remains OPEN.**

## Executive verdict

G639 independently audited G630/Route295 against the hostile-certified H4 reductions and the cited Guo/Klurman--Mangerel--Teräväinen exceptional-character sources.

The main algebraic obstruction found by G630 survives hostile checking:

1. On the repaired `r_g=2` branch, a primitive row can survive only for
   \[
   \boxed{v_2(C)\in\{\nu-1,\nu\}},
   \qquad q_0=2^\nu q_{\rm odd},\quad \nu\in\{2,3\}.
   \]
2. Every surviving same-character 2-adic row has
   \[
   \boxed{\kappa(a,c;q_0)=-\chi(-a)},
   \qquad |\kappa|=1,
   \]
   and is compatible with the primitive parity conditions.
3. After the exact squarefree split `u=hv`, the **bare arithmetic coefficient** factors as a finite target-sharing factor times `mu(v)chi(v)`, so its formal Dirichlet series is
   \[
   \boxed{F_{2,\tau}(s)=E_{2,\tau}(s)/L(s,\chi)},
   \qquad E_{2,\tau}(\beta_0)\ne0.
   \]
4. In the one natural state where `r_g=1` and `r_g=2` are paired by toggling the factor `2`, the exact bare local factor is
   \[
   \boxed{1-2^{-s-i\tau}},
   \]
   and it cannot vanish at `s=beta0` for real `tau`.

Thus G639 finds **no algebraic cancellation of the exceptional direction** in the physical Möbius signs or in the repaired 2-adic collar.

Two promotion-level repairs are nevertheless required.

### Repair A — the `(M,g)=1` mask

G630's displayed principal-component multipliers for the inherited `chi` pole are correct and nonzero. But when `p|g`, `p\nmid q0`, and `p\nmid ac`, expanding the excluded residue modulo `p` also creates nonprincipal twists `chi psi`. G630 declares all of those analytic at `beta0` by the inherited Landau--Page uniqueness window.

The Guo source read by G639 proves one global exceptional conductor only for its specified KMT family, whose primitive conductors are bounded by
\[
\mathcal Q_R=e^{R^\rho}R^2.
\]
The physical H4 inputs read here give only
\[
g\le Bu\ll BX=N^{o(1)},
\]
not the stronger assertion that every conductor induced by `chi psi` lies below `mathcal Q_R` or in another explicitly common Landau--Page window containing `beta0`.

Therefore the factors written by G630 are source-certified as the coefficient of the **original `chi` pole**, but G639 does not certify that they exhaust every exceptional residue created by the mask on all H4 rows. A conductor-range lemma, or a direct source theorem covering the auxiliary twists, is still required.

### Repair B — the proposed third pole is not uniformly extractable from the physical `v` range

The identity `F=E/L` is a global bare Dirichlet-series statement. It does not by itself give an asymptotic for the physically localized sum after `u=hv`.

Actual H4 has
\[
u\asymp X,\qquad X=N^{o(1)},
\]
and for fixed target-sharing `h`,
\[
v\asymp V:=X/h.
\]
There is no inherited lower bound forcing `V` to be macroscopic, a fixed power of the exceptional conductor, or even to tend to infinity uniformly. Since the fixed adversarial target may share essentially the whole squarefree `u` factor, admissible states with `V=O(1)` are not excluded by the sources audited here.

Consequently, the third-pole display in G630 is correctly interpreted only as a **residue template**. KMT and Guo do not prove a localized fixed-target theorem of the form
\[
\sum_{v\asymp V}\mu(v)\chi(v)J(v)
=
\frac1{L'(\beta_0,\chi)}
\int v^{\beta_0-1}J(v)\,dv
+O_A(V(\log N)^{-A})
\]
uniformly down to the physical shortest `V`, with the actual `h,tau`, endpoint and gcd-mask dependence.

Therefore Route295 remains a **structural candidate**, not a proved exceptional-main extraction.

---

## 1. Source boundary used in this audit

G639 read directly:

- `outputs/G610/sources/guo_exceptional_modulus.tex`;
- `outputs/G610/sources/kmt_mainthms.tex`;
- `outputs/G610/sources/kmt_linnik.tex`;
- hostile-certified Routes 250, 261, 278, 279 and 288;
- G552/G567/G596/G610/G630 and the H4 scale ledger in G499;
- candidate Route295.

The Guo source gives one possible primitive real exceptional conductor throughout the explicitly constructed KMT family and bounds it by
\[
q_0\le e^{R^\rho}R^2,
\]
with an ineffective lower bound `q0 >>_A R^A`. The KMT source retains one possible exceptional real-character main in the Möbius progression theorem and invokes the usual near-one uniqueness/simple-real-zero alternative in its stated conductor range.

Neither source evaluates the H4 fixed-target three-stage Mellin residue functional. G639 therefore imports only the exceptional-character existence/uniqueness information within the printed/project-verified ranges; it does not reverse KMT's progression variance into a new localized contour theorem.

---

## 2. Primitive collapse and projector pole — PASS at the algebraic level

The hostile-certified coordinate is
\[
q=Bu=ga,\qquad C=gc,\qquad M=c-an,\qquad (a,c)=1,
\]
with exact all-material-frequency collapse
\[
\boxed{
\mathcal P_{Bu}^{(\tau)}(gM)
=
1_{\mu^2(g)=1}1_{(M,g)=1}
\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
}
\]

For a primitive character `chi`, direct coefficient separation gives
\[
\boxed{
\sum_{M\ge1}
\frac{\chi(M)\mathcal P_1^{(\tau)}(M)}{M^s}
=-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)}.
}
\]
If `L(beta0,chi)=0` is simple, the denominator has the exact pole
\[
s=\beta_0-i\tau
\]
with residue
\[
\boxed{
-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
}
\]
The outer Möbius-character series is exactly
\[
\sum_n\frac{\mu(n)\chi(n)}{n^s}=\frac1{L(s,\chi)},
\]
so its pole residue is `1/L'(beta0,chi)`.

**Classification:** the transforms and residue algebra are **proved exact** once the simple exceptional zero is given; existence/uniqueness/simplicity of the inherited possible zero are **literature/project-source dependent**. A complete physical contour shift with arbitrary-log remainder is a different statement and is not certified by these identities.

---

## 3. Exact `r_g=2` 2-adic support — PASS

Let
\[
q_0=2^\nu q_{\rm odd},\qquad \nu\in\{2,3\}
\]
on `r_g=2`, and write
\[
t=v_2(Bu),\qquad C_2=v_2(C).
\]
Since
\[
g=(Bu,C),\qquad c=C/g,
\]
`r_g=2` means
\[
v_2(c)=\nu-1.
\]
Because `c` is even and `(a,c)=1`, `a=Bu/g` is odd. Hence `t<C2`, so `v2(g)=t` and
\[
t=C_2-(\nu-1).
\]
The exact primitive collapse requires `g` squarefree, hence `t<=1`. Therefore
\[
\boxed{C_2\in\{\nu-1,\nu\}.}
\]

More precisely:

- `C2=nu-1` forces `t=0`, hence `B,u` odd;
- `C2=nu` forces `t=1`, so exactly one factor `2` occurs in `Bu` on nonzero `mu(u)` support;
- `C2<nu-1` cannot supply the half conductor;
- `C2>=nu+1` forces `4|g`, contradicting squarefree primitive support.

This is an exact component deletion and needs no analytic theorem.

---

## 4. Same-character phase and parity — PASS

The repaired conductor-4 and conductor-8 local tables give respectively
\[
\kappa_4(a,c)=\chi_{-4}(-a)(-1)^{c/2},
\]
when `a` is odd and `2|c`, and
\[
\kappa_8(a,c)=\chi(-a)(-1)^{c/4},
\]
when `a` is odd and `4|c`.

On `r_g=2`, `v2(c)=nu-1`, so the displayed exponent is odd in either case. Thus
\[
\boxed{\kappa(a,c;q_0)=-\chi(-a)}.
\]
G639 also ran an independent finite conductor-4/8 diagnostic; no mismatch occurred. The finite check is only diagnostic support for the exact local-table argument.

On the full-conductor exceptional unit layer, `n` is odd. Since `c` is even and `a` odd,
\[
M=c-an
\]
is odd. Hence the `2`-part of `(M,g)=1` is automatic, and the surviving row is compatible with odd `k,E'` after `E=gE'`.

**Classification:** **proved exact**.

---

## 5. Bare `E/L` nonvanishing — PASS, with a localization guardrail

For squarefree `u`, split
\[
u=hv,\qquad h=(u,\operatorname{rad}C),\qquad (v,C)=1.
\]
Then
\[
g=(Bhv,C)=(Bh,C)=g_h,
\]
so `g_h`, `c_h=C/g_h`, and the target-sharing support are fixed once `h` is fixed. On the coherent branch all conductor primes divide `C`, hence `(v,q0)=1`, and
\[
\kappa(a_hv,c_h;q_0)=-\chi(-a_h)\chi(v).
\]
Therefore the **bare** outer coefficient has the exact factorization
\[
\boxed{
\omega_{2,\tau}(hv)=A_{2,\tau}(h)\mu(v)\chi(v).
}
\]

If one removes the physical dyadic/localizer restriction and forms its global Dirichlet series, the finite `h` support factors primewise and gives
\[
\boxed{
F_{2,\tau}(s)=E_{2,\tau}(s)/L(s,\chi).
}
\]
Every populated local `h` polynomial is either one nonzero monomial or a two-term polynomial
\[
\zeta_0+\zeta_1p^{-s},\qquad |\zeta_0|=|\zeta_1|=1.
\]
At real `s=beta0>0`, its modulus is at least `1-p^{-beta0}`. The finite target Euler corrections are also nonzero. Hence
\[
\boxed{E_{2,\tau}(\beta_0)\ne0.}
\]

This proves a genuine **bare arithmetic no-cancellation theorem**. It does not prove that a compact physical `v` interval has a residue asymptotic; that distinction is the central localizer repair in Section 8.

---

## 6. Bare `r_g=1/r_g=2` recombination — PASS in its stated state

Assume
\[
v_2(C)=\nu,\qquad B\ \text{odd},
\]
and fix odd target-coprime squarefree `v`. Pair
\[
u_1=v,\qquad u_2=2v.
\]
Then `u1` is `r_g=1`, `u2` is `r_g=2`,
\[
g_2=2g_1,
\]
and their primitive slopes agree. Both Möbius signs flip,
\[
\mu(u_2)=-\mu(u_1),\qquad \mu(g_2)=-\mu(g_1),
\]
so their product does not change. The repaired same-character coefficient flips once, while `g^{-i tau}` contributes `2^{-i tau}`. Thus the bare arithmetic coefficient ratio is exactly
\[
-2^{-i\tau}.
\]
After the Mellin factor `u^{-s}` is inserted, the local factor is
\[
\boxed{1-2^{-s-i\tau}}.
\]
At `s=beta0`,
\[
|2^{-\beta_0-i\tau}|=2^{-\beta_0}<1,
\]
so the factor is nonzero for every real `tau`.

**Classification:** **proved exact bare-arithmetic no-go** on the stated toggle state. The two physical rows have different `g/c` data and rescaled factor localizers, so this identity is not a theorem that their localized H4 integrals cancel or fail to cancel after all analytic weights are restored.

---

## 7. `(M,g)=1` mask — principal `chi` coefficient PASS, complete-pole claim REQUIRES REPAIR

Let `p|g`, `p\nmid q0`. For the contribution retaining the original exceptional character `chi`, G630's local multipliers are correct:

- if `p|a`, the mask is automatic and `gamma_p=1`;
- if `p\nmid a` and `p|c`, then excluding `p|n` gives
  \[
  \boxed{\gamma_p(\beta_0)=(1-\chi(p)p^{-\beta_0})^{-1}};
  \]
- if `p\nmid ac`, one nonzero residue class modulo `p` is removed. Its principal-character component gives
  \[
  \boxed{
  \gamma_p(\beta_0)
  =1-\frac1{(p-1)(1-\chi(p)p^{-\beta_0})}.
  }
  \]

For the inherited near-one `beta0`, these displayed factors are nonzero. Thus the `(M,g)=1` mask does **not** annihilate the coefficient of the original `chi` pole.

However, in the last case the exact residue-class expansion also contains nonprincipal characters `psi mod p`, producing twists of `chi` by `psi`. To assert that the displayed `Gamma` is the complete residue at `beta0`, one must know that every primitive character induced by those twists is analytic at `beta0`.

The cited Guo/KMT global uniqueness is proved over the conductor family explicitly constructed there, bounded by `mathcal Q_R=e^{R^rho}R^2`. The H4 scale ledger used here gives only `p|g<=Bu=N^{o(1)}`. No source read in G639 proves that every auxiliary conductor `cond(chi psi)` lies in that same uniqueness range, nor supplies a larger uniqueness window still containing the inherited `beta0`.

Therefore G639 certifies
\[
\boxed{\Gamma^{(\chi)}_{g,a,c}(\beta_0)\ne0}
\]
for the **original-chi pole coefficient**, but downgrades the stronger statement “the complete mask contributes only this finite factor” to **open/source-dependent** without an added conductor-range lemma.

This repair does not restore a cancellation; it prevents an unjustified claim that no other exceptional twist contributes.

---

## 8. Which contour shifts are actually certified?

The following distinctions are mandatory.

### 8.1 Exact meromorphic pole algebra — certified

The formulas
\[
-L'(s-i\tau,\chi)/L(s+i\tau,\chi),
\qquad 1/L(s,\chi)
\]
and their residues at the simple zero `beta0` are exact. Thus **if** a legal Mellin/Perron contour is shifted across the corresponding pole, those residues must be included.

### 8.2 Standalone smooth localizer — conditional contour template

For a standalone smooth Mellin weight, the usual contour manipulation identifies the same pole term subject to the needed vertical-line bounds, truncation and zero bookkeeping. G630 correctly says “subject to the standard contour hypotheses”; the cited KMT/Guo results do not themselves furnish the complete H4 remainder theorem.

### 8.3 Fully localized projector + outer-`n` double residue — mandatory formula, not a proved asymptotic

G630's formulas retaining the exact H4 kernel, the positive affine endpoint, `(M,g)=1`, `mu(u)mu(g)`, and the material `tau` kernel correctly describe the residue that would arise after two justified exceptional contour crossings. But no source audited in G639 proves
\[
\text{physical exceptional term}
=
\text{that localized double residue}
+O_A(XY(\log N)^{-A})
\]
uniformly over all H4 cells.

Route278 certifies only a **complete aggregate** deletion of very small and very large ratio frequencies after the actual mixed-seminorm kernel is retained. It cannot be used to erase exceptional residue pieces sector by sector.

### 8.4 Third outer-`v` pole — template only

After `u=hv`, the moving coefficient is indeed `mu(v)chi(v)`, but the physical localized density depends on `h,v,tau` and the endpoint. The third displayed pole in G630 is therefore an honest theorem target, not a current theorem.

---

## 9. The subpower `v` range blocks a uniform third-pole extraction

H4 gives only
\[
X=N^{o(1)},\qquad u\asymp X.
\]
For one target-sharing state,
\[
v\asymp V=X/h.
\]
Because `h=(u,rad C)` is a divisor of the fixed adversarial target support, there is no general lower bound in the inherited packet such as
\[
V\ge q_0^\eta,
\qquad
V\ge \exp(R^\eta),
\qquad\text{or even}\qquad V\to\infty
\]
uniformly in `h`.

This is not a cosmetic problem. For `V=O(1)`, an exact finite weighted sum cannot in general equal a continuous `beta0` residue density plus an arbitrarily small logarithmic error merely because the *global* generating Dirichlet series has a pole. For intermediate subpower `V`, one likewise needs quantitative reciprocal-`L` control in a conductor/height range matched to `V` and to the moving localizer.

The KMT progression variance theorem and Guo's exceptional-modulus organization do not supply that transform theorem. They identify which real character main may survive in their AP problem; they do not turn every short fixed-target `mu(v)chi(v)` interval into a Siegel-zero residue asymptotic.

Hence a whole-`h` third-pole extraction from G630 is **not source-legal at present**.

---

## 10. Weakest source-legal exceptional-main theorem still missing

G639 sharpens Route295's successor requirement as follows.

A sufficient new theorem may be split into two regimes.

### Long-`v` exceptional transform

For every populated coherent H4 state for which the physical target-coprime interval has `v~V` above an explicit admissible threshold, prove uniformly in fixed adversarial target, `h`, material `tau`, exact gcd mask, and legal factor/ratio localizers that
\[
\sum_{\substack{v\asymp V\\(v,C)=1}}
\mu(v)\chi(v)\,\mathcal J_{h,\tau}(v;C)
=
\frac1{L'(\beta_0,\chi)}
\int v^{\beta_0-1}\mathcal J_{h,\tau}(v;C)\,dv
+
O_A(\mathcal S_{h,V}(\log N)^{-A}),
\]
with the correct physical scale `mathcal S_{h,V}`, while also tracking every auxiliary character generated by `(M,g)=1` in a source-certified conductor range.

### Short-`v` remainder

For states below that threshold, do **not** insert a fictitious continuous third residue. Either keep the finite `v` sum explicit and prove its restored contribution negligible/cancelling by another method, or include it as a separate exceptional main to be controlled in the final signed `h,tau` aggregate.

An alternative theorem could bypass the third contour entirely by proving arbitrary-log cancellation directly for the complete signed localized double-residue functional summed over `h,v,tau`.

Anything weaker that treats only the centered nonexceptional H4 remainder is insufficient.

---

## 11. Claim classification

| Claim | G639 verdict |
|---|---|
| Route261 primitive collapse | **hostile-certified imported input** |
| projector transform `-L'/L` | **proved exact algebra** |
| projector exceptional pole/residue | **proved exact residue algebra + source-dependent simple zero** |
| outer `mu(n)chi(n)` series `1/L` | **proved exact algebra** |
| `r_g=2` support `v2(C) in {nu-1,nu}` | **PASS / proved exact** |
| surviving parity compatibility | **PASS / proved exact** |
| `kappa=-chi(-a)` on `r_g=2` | **PASS / proved exact** |
| bare `u=hv` coefficient `A(h)mu(v)chi(v)` | **PASS / proved exact** |
| bare `F=E/L` | **PASS / proved exact** |
| bare `E(beta0)!=0` | **PASS / proved exact** |
| bare `r=1/r=2` factor `1-2^{-s-i tau}` | **PASS / proved exact in stated toggle state** |
| original-`chi` coefficient of `(M,g)=1` mask is nonzero | **PASS / proved pole algebra** |
| all nonprincipal mask twists analytic at `beta0` on every H4 row | **REPAIR / not source-certified in the full physical conductor range** |
| localized projector/outer-`n` double-residue formula | **conditional mandatory residue formula; full remainder theorem OPEN** |
| third outer-`v` residue extraction uniform in all `h` | **OPEN / current template only** |
| complete localized exceptional main with arbitrary-log remainder | **OPEN** |
| whole H4 deletion | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Bottom line

G639 does **not** overturn G630's central arithmetic lesson:

\[
\boxed{
\text{the repaired coherent H4 exceptional direction is not killed by the visible Möbius/2-adic arithmetic signs.}
}
\]

But the next step must not promote the formal third pole into a physical asymptotic merely from the identity `E/L`. The exact target-sharing split can leave an arbitrarily short `v` interval, and the periodic gcd mask can introduce auxiliary twists whose conductors are not yet shown to remain inside the inherited Guo/KMT uniqueness family.

Accordingly Route295 should be maintained as:

\[
\boxed{
\text{bare arithmetic no-cancellation: certified; complete localized third-pole functional: candidate/open.}
}
\]

**H4 remains OPEN. Goldbach remains OPEN.**
