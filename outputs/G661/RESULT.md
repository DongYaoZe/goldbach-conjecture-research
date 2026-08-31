# G661 RESULT — H4 exceptional short-v branch without a fictitious third contour

Date: 2026-08-31  
Durable child: `goldbach-g661-260831`

## Verdict

\[
\boxed{\textbf{SHORT }v:\ \textbf{FINITE ENTIRE TRANSFORM, NO THIRD POLE; RETAIN FINITE EXCEPTIONAL MAIN}}
\]

**PROVED SHORT-v NO-FICTITIOUS-POLE LEMMA + EXACT FINITE-MAIN REPLACEMENT. No uniform short-v cancellation is proved. H4 remains OPEN. Goldbach remains OPEN.**

G661 resolves Route303's second source gap at the structural/theorem-interface level.

The decisive point is elementary but important: once the **actual physical short-`v` localizer** is retained, the target-coprime `v` transform is a **finite Dirichlet polynomial**. It is therefore entire and has no pole at the inherited exceptional zero `\beta_0`. The pole of the global bare identity `E(s)/L(s,\chi)` cannot be copied into a finite physical packet.

Consequently:

1. a genuinely short `v` state, including `V=O(1)`, must **not** undergo a fictitious third contour crossing;
2. the short branch is not automatically negligible: deterministic state counting gives only `O(V_*\tau(\operatorname{rad}C))` states below a cutoff and no current per-state theorem converts that into the required arbitrary-log H4 saving;
3. finite Euler cancellation is unavailable uniformly, and the inherited support does not exclude populated singleton `v=1` states with coefficient `\mu(1)\chi(1)=1`;
4. the bare `r_g=1/r_g=2` recombination already fails to cancel (`1-2^{-\beta_0-i\tau}\ne0`), and after physical localizers are restored the paired rows have different `g,c`, factor windows and endpoints, so no exact physical involution follows;
5. therefore the correct short-branch object is an **explicit finite signed exceptional main** after the earlier legal exceptional extraction(s), with `h`, `v`, `\tau`, endpoints and gcd mask kept literally.

No whole-H4 deletion follows.

---

## 1. Certified H4 exceptional coordinate

On the coherent primitive H4 branch, inherit

\[
q=Bu=ga,\qquad C=gc,\qquad M=c-an,\qquad (a,c)=1,
\tag{661.1}
\]

and the hostile-certified all-material-frequency collapse

\[
\boxed{
\mathcal P_{Bu}^{(\tau)}(gM)
=1_{\mu^2(g)=1}1_{(M,g)=1}
\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
}
\tag{661.2}
\]

Let `\chi` be the possible primitive real exceptional character of conductor `q_0`, with inherited simple real zero `\beta_0`. Direct Dirichlet-series algebra gives the projector factor

\[
-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)}
\tag{661.3}
\]

and, if a source-legal physical contour crossing is made, its residue is

\[
\boxed{
\rho_{\rm proj}(\tau)
=-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
}
\tag{661.4}
\]

The long-`n` same-character coefficient is `\mu(n)\chi(n)`, with global series

\[
\sum_{n\ge1}\frac{\mu(n)\chi(n)}{n^s}=\frac1{L(s,\chi)}.
\tag{661.5}
\]

For squarefree physical `u`, split uniquely

\[
\boxed{
u=hv,\qquad h=(u,\operatorname{rad}C),\qquad h\mid\operatorname{rad}C,\qquad (v,C)=1.}
\tag{661.6}
\]

Then

\[
g_h=(Bhv,C)=(Bh,C),\qquad a_h=Bh/g_h,\qquad c_h=C/g_h,
\tag{661.7}
\]

so `a=a_hv`, `c=c_h`. On a coherent row

\[
r_h:=q_0/(q_0,c_h)\in\{1,2\},
\]

Route303's repaired local character relation can be written

\[
\boxed{
\kappa(a_hv,c_h;q_0)=\sigma(r_h)\chi(-a_h)\chi(v),
\qquad \sigma(1)=1,\quad \sigma(2)=-1.
}
\tag{661.8}
\]

Hence the moving **bare** arithmetic coefficient is exactly a fixed `h,\tau` factor times

\[
\boxed{\mu(v)\chi(v).}
\tag{661.9}
\]

For the infinite unlocalized sequence one indeed has

\[
\sum_{(v,C)=1}\frac{\mu(v)\chi(v)}{v^s}
=
\frac1{L(s,\chi)}
\prod_{p\mid C}(1-\chi(p)p^{-s})^{-1}.
\tag{661.10}
\]

Route303 correctly calls this a third bare `1/L` direction. G661 determines what survives after the **short physical localizer** is imposed.

---

## 2. G661 main lemma: a physical short-v transform is entire

Fix:

- one physical H4 tensor/cell `\lambda`;
- one coherent target-sharing state `h`;
- one material frequency `\tau`;
- one short-`v` regime, such as `V=X/h\le V_*`.

Let

\[
\mathcal V^{\rm sh}_{h,\lambda}
\tag{661.11}
\]

be the **exact finite set** of `v` surviving the physical support. It includes, without relaxation:

- the dyadic/smooth `u=hv` localizer;
- `(v,C)=1`;
- squarefree Möbius support;
- the short-length cutoff;
- factor/product windows;
- affine positivity endpoints;
- all exact inherited selectors.

Let `W_{h,\lambda,\tau}(v)` be any fixed physical coefficient obtained after freezing all variables except a newly proposed third Mellin variable `s`. Define

\[
D^{\rm sh}_{h,\lambda,\tau}(s)
:=
\sum_{v\in\mathcal V^{\rm sh}_{h,\lambda}}
\mu(v)\chi(v)W_{h,\lambda,\tau}(v)v^{-s}.
\tag{661.12}
\]

Each term is

\[
W(v)e^{-s\log v},
\]

an entire function of `s`, and the sum is finite. Therefore

\[
\boxed{D^{\rm sh}_{h,\lambda,\tau}(s)\text{ is entire}.}
\tag{661.13}
\]

In particular,

\[
\boxed{D^{\rm sh}_{h,\lambda,\tau}\text{ has no pole at }s=\beta_0.}
\tag{661.14}
\]

### Consequence

The exceptional pole in (661.10) is a property of the **infinite completed series**. It is not inherited by a finite physical interval merely because the coefficients agree on that interval.

Thus, for every genuinely short physical state,

\[
\boxed{\text{a third contour crossing through }\beta_0\text{ is not a legal description of the finite }v\text{ packet}.}
\tag{661.15}
\]

This is especially decisive for `V=O(1)`, but it holds for every finite short block below whatever threshold a future long-`v` theorem requires.

**Classification:** `proved_lemma`, exact and theorem-free.

---

## 3. Deterministic short-state sparsity

The physical outer variable satisfies `u\asymp X`, with `X=N^{o(1)}`. Use a representative dyadic support

\[
X\le u=hv\le2X.
\]

Fix a cutoff `v\le V_*`. For each integer `v`, the target-sharing variable `h` must satisfy

\[
h\mid\operatorname{rad}C,
\qquad X/v\le h\le2X/v.
\]

There are at most `\tau(\operatorname{rad}C)` possible divisors `h`. Hence

\[
\boxed{
\#\{(h,v):hv\asymp X,\ h\mid\operatorname{rad}C,\ (v,C)=1,\ v\le V_*\}
\ll V_*\tau(\operatorname{rad}C).
}
\tag{661.16}
\]

Similarly, on one dyadic short block `v\asymp V`,

\[
\boxed{\#\text{physical target-sharing states}\ll V\tau(\operatorname{rad}C).}
\tag{661.17}
\]

This is the strongest deterministic sparsity supplied by the split alone.

It does **not** prove H4 negligibility. The current geometry allows only subpower control of the relevant outer/divisor families. A subpower number of states is not automatically smaller than every prescribed logarithmic error if an individual state carries a coherent exceptional main.

A sufficient trivialization criterion would be a new per-state envelope `\mathcal E_{\max}` satisfying

\[
V_*\tau(\operatorname{rad}C)\mathcal E_{\max}
\ll_A \text{physical H4 scale}\cdot(\log N)^{-A}.
\tag{661.18}
\]

No audited theorem gives (661.18) uniformly on the bad exceptional branch.

**Classification:** (661.16)–(661.17) `proved_lemma`; arbitrary-log deletion from them alone `open`.

---

## 4. Why finite Euler cancellation is not available

The short physical `v` packet is not an Euler-product support:

1. it is a finite interval/cell, not a multiplicatively closed set;
2. the primitive slope is `a_hv`, so the analytic weight changes with `v`;
3. the endpoint `c_h-a_hvn>0` changes with `v`;
4. factor/ratio localizers depend on the physical row `hv`;
5. the exact gcd mask is `1_{(c_h-a_hvn,g_h)=1}`.

Therefore no coefficientwise finite Euler identity is obtained by truncating (661.10).

There is also a sharp universal obstruction: the inherited H4 conditions do not exclude a populated state with

\[
\boxed{v=1.}
\tag{661.19}
\]

For such a state,

\[
\boxed{\mu(1)\chi(1)=1.}
\tag{661.20}
\]

So no general assertion that “the finite short `v` sum cancels by `\mu(v)\chi(v)`” can be valid without a new condition relating the physical weights or support.

A finite exact diagnostic, used only as a sanity check, found populated `v=1` rows in a small target-sharing model and verified the unique split identities in 3900 small squarefree cases. The proof is the exact structural argument above, not the computation.

**Classification:** universal finite-Euler cancellation `refuted as a general mechanism`.

---

## 5. Recombination across h and r_g does not provide an exact short-main cancellation

G630/G638/Route303 already test the most favorable bare arithmetic pairing. In the unique natural `r_g=1/r_g=2` toggle state the unlocalized local factor is

\[
\boxed{1-2^{-s-i\tau}.}
\tag{661.21}
\]

At the exceptional point,

\[
|1-2^{-\beta_0-i\tau}|
\ge1-2^{-\beta_0}>0,
\tag{661.22}
\]

so the bare poles do not cancel.

For the finite physical branch, toggling the target-sharing factor changes

\[
h,\quad g_h,\quad c_h,\quad \text{rescaled factor windows},\quad \text{and the affine endpoint}.
\]

Thus the two physical localized integrals are not scalar copies of each other. The bare character sign cannot be reused as a cancellation after those weights have changed.

G661 found no exact involution pairing the complete short mains, and no audited theorem supplies signed cancellation after summing the actual `h,r_g,\tau` family.

**Classification:** bare no-cancellation `hostile-certified imported`; complete physical recombination `open / no identity found`.

---

## 6. Exact finite exceptional main that replaces the fictitious third residue

The short branch should be written **before** introducing any third `v` residue.

For each coherent `h`, put

\[
g_h=(Bh,C),\qquad a_h=Bh/g_h,\qquad c_h=C/g_h,
\qquad r_h=q_0/(q_0,c_h)\in\{1,2\}.
\tag{661.23}
\]

Define

\[
\boxed{
A_{h,\tau}
:=
\frac{q_0}{\varphi(q_0)}
\rho_{\rm proj}(\tau)
\sigma(r_h)\mu(h)\mu(g_h)g_h^{-i\tau}\chi(-a_h).
}
\tag{661.24}
\]

Let

\[
\mathscr W_{\lambda,\tau}(hv,n;g_h)
\]

be the exact transformed physical weight, extended by zero outside the original factor/product support and affine endpoint. It retains the one-count coefficient and all legal ratio/frequency localization.

Then, **if the preceding projector exceptional contour crossing is source-legally justified**, the mandatory short-`v` same-character residue functional is

\[
\boxed{
\begin{aligned}
\mathfrak S^{(1)}_{\lambda,\rm sh}
={}&
\int_{\mathbb R}
\sum_{h\in\mathcal H_{\rm coh}}
A_{h,\tau}
\sum_{v\in\mathcal V^{\rm sh}_{h,\lambda}}
\mu(v)\chi(v)\\
&\times
\sum_n
\mu(n)\chi(n)
1_{(c_h-a_hvn,g_h)=1}
(c_h-a_hvn)^{\beta_0-i\tau-1}
\mathscr W_{\lambda,\tau}(hv,n;g_h)
\frac{d\tau}{2\pi}.
\end{aligned}}
\tag{661.25}
\]

Equation (661.25) keeps, literally:

- the finite `v` sum;
- `\mu(v)\chi(v)`;
- the target-sharing `h` state;
- `\mu(h)\mu(g_h)g_h^{-i\tau}`;
- the `r_g=1/2` character sign;
- the material `\tau` kernel;
- the exact gcd mask;
- the exact affine endpoint and factor localizers.

There is no third continuous residue in (661.25).

This is the honest short-branch replacement for the global `E/L` heuristic.

---

## 7. If the long-n second pole is later extracted: the v-main is still finite

G639 correctly warns that the exact gcd mask can create auxiliary twists, and its complete conductor-range ledger is a separate Route303 gap. G661 therefore does not silently discard those twists.

Suppose a source-legal theorem later extracts the long-`n` exceptional pole **with every mask-descendant character retained**. Denote the exact resulting localized density by

\[
\mathcal J^{\rm mask}_{h,\lambda,\tau}(v;C),
\tag{661.26}
\]

and let `B_{h,\tau}` denote the corresponding explicit physical coefficient, with any auxiliary exceptional directions separately indexed.

Then the correct short-`v` post-double-residue main is

\[
\boxed{
\mathfrak S^{(2)}_{\lambda,\rm sh}
=
\int_{\mathbb R}
\sum_{h\in\mathcal H_{\rm coh}}
B_{h,\tau}
\sum_{v\in\mathcal V^{\rm sh}_{h,\lambda}}
\mu(v)\chi(v)
\mathcal J^{\rm mask}_{h,\lambda,\tau}(v;C)
\frac{d\tau}{2\pi}.
}
\tag{661.27}
\]

The inner `v` sum in (661.27) is still finite. Its third-Mellin transform is still entire. Therefore

\[
\boxed{
\text{even after two legal exceptional extractions, short }v\text{ gives a finite exceptional main, not a third continuous residue.}
}
\tag{661.28}
\]

A complete proof has only three honest options for (661.27):

1. prove a direct signed bound making it negligible;
2. prove an exact physical recombination with another retained main;
3. keep it explicitly in the final exceptional-main ledger.

Current audited inputs prove neither option 1 nor option 2 uniformly.

---

## 8. Compatible long-v successor theorem

G661 does not deny the possibility of a genuine third exceptional transform when `V` is sufficiently long. It enforces a length split.

A future theorem should print an explicit admissible threshold `V_0` from its own conductor/height/zero-free analysis and prove, only for `V\ge V_0`, a fully localized formula of the form

\[
\sum_{\substack{v\asymp V\\(v,C)=1}}
\mu(v)\chi(v)\mathcal J_{h,\tau}(v;C)
=
\frac1{L'(\beta_0,\chi)}
\int v^{\beta_0-1}\mathcal J_{h,\tau}(v;C)\,dv
+
\text{controlled remainder},
\tag{661.29}
\]

with fixed adversarial target, exact gcd mask, endpoints, material frequency and auxiliary conductor ranges all verified.

For

\[
V<V_0,
\]

the finite main (661.25) or (661.27) must remain. This removes the logical gap in Route303 without overpromoting any current source.

---

## 9. Primary-source audit

G661 read the following primary cached source text directly.

### Klurman–Mangerel–Teräväinen

`outputs/G661/sources/kmt_linnik.tex`  
SHA-256:

`39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.

The source explicitly states the relevant possible exceptional zero is real and simple and belongs to a unique real character in its stated setting.

`outputs/G661/sources/kmt_mainthms.tex`  
SHA-256:

`48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

### Guo

`outputs/G661/sources/guo_exceptional_modulus.tex`  
SHA-256:

`698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`.

Used only for the inherited organization of one possible primitive real exceptional conductor across its explicitly controlled KMT family. It is **not** used to manufacture a short-`v` contour theorem.

No external theorem is invoked positively for the finite-entire lemma, state count, or singleton no-go.

---

## 10. Input provenance

```text
086cebbccb5cfafd66d91c1ab80c836291f1598e9f85eecac00744fc5a1ce04b  tasks/G661.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
cbaca321fa4f357f70b7760badd6e92d9220435c775ac978ef9b03caf30cda89  Route288
10796c83044e52dfa91f70e966692242e80f1bd3a3306e3f4c3c44257bed0ec5  Route303
375b0dcbbd120101ef8e1087c918167df4053895e7baa12a9070b4478a2ba21b  outputs/G630/RESULT.md
291c906c1a5bb93ece27762cb5bc38b56eabf992a4332627a6b2db7d0e5082ce  outputs/G638/RESULT.md
2d967f9c1525249f91a332a61623f86a2a1e130af9a3a6d101c5e69f82809012  outputs/G639/RESULT.md
```

---

## 11. Claim classification

| Claim | G661 classification |
|---|---|
| target-sharing split `u=hv` with `(v,C)=1` | **exact imported/rechecked algebra** |
| bare moving coefficient is `A(h,\tau)\mu(v)\chi(v)` | **hostile-certified input / rechecked** |
| global bare series has `E/L` direction | **exact global Dirichlet algebra** |
| finite physical short-`v` transform is entire | **proved_lemma** |
| finite short-`v` packet has a third pole at `\beta_0` | **FALSE** |
| deterministic short-state count `\ll V_*\tau(rad C)` | **proved_lemma** |
| state count alone gives arbitrary-log H4 deletion | **NO / open** |
| universal finite Euler cancellation | **NO; refuted as a general mechanism** |
| singleton `v=1` is structurally excluded | **NO** |
| bare `r=1/r=2` pole cancellation | **refuted by Route303** |
| exact physical `h/r_g` short-main recombination | **not found / open** |
| finite main (661.25) must be retained after a legal first exceptional extraction | **proved theorem-interface statement** |
| finite main (661.27) replaces a third residue after a future legal double extraction | **proved theorem-interface statement, conditional on that extraction** |
| long-`v` localized third-pole theorem | **OPEN / source-dependent** |
| complete localized H4 exceptional-main theorem | **OPEN** |
| whole H4 deletion | **NO** |
| binary Goldbach | **OPEN** |

---

## 12. Bottom line

Route303's second source gap now has a clean resolution rule:

\[
\boxed{
\begin{array}{ll}
\text{long }V:& \text{a future theorem may justify a third exceptional residue;}\\[2mm]
\text{short }V:& \text{the physical transform is finite and entire, so keep the finite signed main.}
\end{array}}
\]

There is no source-legal path from a global `E/L` identity to a continuous third residue on `V=O(1)`. Deterministic sparsity and the visible Möbius signs do not currently make the short exceptional main uniformly negligible.

Thus G661 repairs the theorem interface but does not close H4.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

No Lean/lake was run. No push was performed.
