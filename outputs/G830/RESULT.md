# G830 RESULT — strict-blind hostile duplicate of G784 actual-conductor matched-long theorem

Date: 2026-09-01  
Durable child: `goldbach-g830-260901`  
Durable logical session: `s_b911cf0dad0eb1586097c746`

## Verdict

**HOSTILE DUPLICATE PASS, with a disclosed minor blind-search contamination.**

Before deliberately reading G784, G830 independently derived and froze the same rowwise actual-conductor theorem:

\[
\boxed{
\Delta_*\asymp_A
\min\left\{
\frac1{\log\log N},
\frac{\log\log N}{\log(q_*H)}
\right\},
}
\tag{830.1}
\]

and the same fixed-log conductor/length corridor

\[
\boxed{
\log V\ge C_A\Big((\log\log N)^2+\log q_*\Big),
}
\tag{830.2}
\]

for every physical matched-long row whose complete post-`x` `v`-weight satisfies an explicit fixed-polylog Mellin-seminorm hypothesis. Here `H=(\log N)^{D_A}` is a newly justified Mellin contour height, not the physical ratio frequency `tau`.

At the largest physical long scale

\[
\log V=O_A((\log\log N)^4),
\]

this architecture reaches at best

\[
\boxed{
\log q_*=O_A((\log\log N)^4),
}
\tag{830.3}
\]

improving the ordinary actual-conductor `O_A((loglog N)^3)` design frontier by one power of `loglog N`, but leaving the full synchronized range `log q_*\ll (\log N)^{1/2}` uncovered.

The shifted matched-residue numerator is also only fixed-polylogarithmic:

\[
\boxed{
|L'(\beta_*-2i\tau,\chi_*)|
\le (\log N)^{O_A(1)}
}
\tag{830.4}
\]

through the material polylogarithmic `tau` range. Together with the directly audited Tao--Teräväinen bound

\[
1/L'(\beta_*,\chi_*)\ll1,
\]

the derivative ratio in the double/triple residue does not destroy fixed-log saving.

After the blind freeze was hashed and made read-only, G784 was read deliberately. Its theorem, corridor, Euler-factor cap, reciprocal-`L` argument, shifted numerator bound, and localizer interface agree with the independent G830 derivation. A direct hostile inspection of the current BGTZ v3 TeX also confirms that G784's primitive-character Phragmén--Lindelöf lemma is present and supports its polynomial upper-bound step. **No mathematical defect in G784 was found.**

G830 does **not** prove that every physical row automatically has the needed post-`x` Mellin seminorm, does not delete the extracted matched residue, and does not cover the high-conductor or short-row survivors.

\[
\boxed{\text{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 0. Blind-protocol disclosure

The task required strict blindness before a provisional/frozen derivation. G830 did not intentionally open G784 before freezing. However, during a broad recursive `Select-String` search for `localizer/smooth/seminorm`, two one-line search hits from `outputs/G784/RESULT.md` were returned incidentally among many project-wide hits. They stated only that the literal physical localizers remain inside a row weight and that a rowwise theorem assumes a seminorm property. They contained **no** contour width, conductor formula, error term, or corridor.

The quantitative G830 corridor

\[
\log V\gg_A\max\{(\log\log N)^2,\log(q_*H)\}
\]

had already been derived independently before that broad search. The two lines were quarantined and not used. The independent artifact was then frozen as

`outputs/G830/BLIND_FREEZE.md`

with SHA-256

`4f87f517dcbc715953b68b7c5b3e45cbec03765432d3ae2360676bfda2fbe255`.

Thus the mathematical duplicate is independent in substance, but the formal claim of perfect information-theoretic blindness is repaired to **PASS with disclosed minor search-result contamination**.

---

## 1. Exact matched-long starting point

Let

\[
L:=\log N,\qquad \ell:=\log L,\qquad \delta_*:=1-\beta_*.
\]

On a target-sharing coherent row, use the hostile-certified variables

\[
u=hv,\qquad
g_h=(Bh,C)=h t_h,\qquad
t_h=(B,C/h),
\]

\[
a_h=B/t_h,\qquad
c_h=C/(h t_h),
\qquad
r_h^*:=\frac{q_*}{(q_*,c_h)}\in\{1,2\}.
\tag{830.5}
\]

The exact squarefree sign identity is

\[
\boxed{
\mu(hv)\mu(g_h)=\mu(v)\mu(t_h).
}
\tag{830.6}
\]

Hence no independent `mu(h)` remains to be reused after a positive norm.

After the projector and long-`n` exceptional residues are legally extracted, the remaining moving arithmetic coefficient is exactly

\[
\mu(v)\chi_*(v),\qquad (v,C)=1,
\]

with the positive affine endpoint, dyadic/factor/ratio localizers, one-count coefficient, `h`, and material `tau` dependence retained inside one physical row weight `J(v)=J_{h,\lambda,\tau}(v)`.

The completed target-coprime Dirichlet series is therefore

\[
F_C(s)
:=\sum_{(v,C)=1}\frac{\mu(v)\chi_*(v)}{v^s}
=\frac{G_C(s)}{L(s,\chi_*)},
\tag{830.7}
\]

where

\[
G_C(s)=\prod_{p\mid C}(1-\chi_*(p)p^{-s})^{-1}.
\tag{830.8}
\]

Since `beta_*` is simple,

\[
\boxed{
\operatorname*{Res}_{s=\beta_*}F_C(s)
=\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}.
}
\tag{830.9}
\]

This is the mandatory third-pole factor. It is distinct from the separate gcd-mask factor `Gamma_{h,*}(beta_*)` already present in the matched residue.

---

## 2. Actual-conductor Deuring--Heilbronn gap

Fix a Mellin height

\[
H=L^{D_A}\ge4
\tag{830.10}
\]

with `D_A` fixed only after the desired final logarithmic accuracy and seminorm order are fixed. It is a new contour parameter and is not inferred from physical `tau`.

Set

\[
D_*:=10\log q_*+\log(2H)+107.
\tag{830.11}
\]

The synchronized exceptional scales inherited from G732/G756 give

\[
\delta_*\ll_A L^{-73/100},
\qquad
\log q_*\ll_A L^{1/2}.
\tag{830.12}
\]

Thus

\[
\delta_*D_*\ll_A L^{-23/100}\to0.
\tag{830.13}
\]

In particular, for sufficiently large `N`, the exceptional zero satisfies the BGTZ hypothesis

\[
\beta_*>1-\frac1{10\log q_*}.
\]

Apply Benli--Goel--Twiss--Zaman Corollary 1.1 to the product of Dirichlet `L`-functions modulo the **actual primitive conductor `q_*`**. Every other zero of `L(s,chi_*)` is another zero of that product. Hence for `|Im rho|\le2H`, every other zero with `Re rho>1/2` obeys

\[
1-\Re\rho
\ge
\eta_{\rm DH}
:=
\frac{\log(1/(16\delta_*D_*))}{D_*}.
\tag{830.14}
\]

By (830.13),

\[
\boxed{
\eta_{\rm DH}\gg_A\frac{\ell}{D_*}.
}
\tag{830.15}
\]

This extra factor `ell` over the ordinary `1/log(q_*H)` width is the source of the improved conductor frontier.

---

## 3. The usable shift is smaller than the raw DH gap

One cannot spend all of (830.14), because two nonzero multipliers must remain fixed-polylogarithmic:

1. the finite target-coprime Euler product `G_C(s)`;
2. the analytic upper/lower bounds needed for `1/L(s,chi_*)` after removing the exceptional zero.

Choose

\[
\boxed{
\Delta_*:=c_0\min\left\{\ell^{-1},\frac{\ell}{D_*}\right\},
}
\tag{830.16}
\]

with a sufficiently small absolute `c_0`. By (830.15), after shrinking `c_0`,

\[
20\Delta_*<\eta_{\rm DH}.
\tag{830.17}
\]

The factor `ell/D_*` gives

\[
\Delta_*\log(q_*H)=O_A(\ell),
\tag{830.18}
\]

which makes the primitive-character Phragmén--Lindelöf/convexity cost only `exp(O_A(ell))=L^{O_A(1)}`.

The independent blind derivation initially shifted to `Re s=beta_*-eta`, retaining an explicit `eta^{-1}` reciprocal loss. G784 shifts instead to `Re s=1-Delta_*`. Since

\[
\delta_*=o(\Delta_*),
\tag{830.19}
\]

the distance from this line to the exceptional zero is `asymp Delta_*`, so the reciprocal loss is already fixed-polylogarithmic. The two implementations give the same corridor; G784's is cleaner and is adopted in the final statement.

---

## 4. Target-coprime Euler factor forces the `1/ell` cap

The certified physical geometry has `1\le C\le N`. On a strip

\[
\sigma\ge1-20\Delta_*
\]

put `epsilon=1-sigma`. By (830.16), `epsilon<=c/ell` for a sufficiently small fixed `c`. Then

\[
|G_C(s)|
\le
\prod_{p\mid C}(1-p^{-1+\epsilon})^{-1}.
\tag{830.20}
\]

Split prime divisors of `C` at `L^2`.

For `p\le L^2`, enlarge the sum from primes to all integers:

\[
\sum_{p\mid C,\ p\le L^2}p^{-1+\epsilon}
\le
\sum_{2\le n\le L^2}n^{-1+\epsilon}
=O_c(\ell).
\tag{830.21}
\]

For `p>L^2`, there are at most

\[
\frac{\log C}{2\log L}\le\frac{L}{2\ell}
\]

such distinct prime divisors, and each contributes `L^{-2+o(1)}`. Their total is `o(1)`. Therefore

\[
\boxed{
|G_C(s)|\le L^{O(1)}
\qquad
(\Re s\ge1-20\Delta_*).
}
\tag{830.22}
\]

In particular

\[
0<G_C(\beta_*)\le L^{O(1)}.
\tag{830.23}
\]

This elementary estimate is why the usable displacement has a genuine `Delta_*\ll1/ell` cap even if the exceptional zero creates a much wider formal DH strip.

---

## 5. Reciprocal `L` bound: hostile source audit of G784

Define the exceptional-zero-removed function

\[
M_*(s):=\frac{L(s,\chi_*)}{s-\beta_*},
\tag{830.24}
\]

with its removable nonzero value `L'(beta_*,chi_*)` at the exceptional zero. By (830.17), `M_*` is zero-free in a rectangle slightly larger than

\[
\Re s\ge1-20\Delta_*,
\qquad
|\Im s|\le2H.
\tag{830.25}
\]

After the blind freeze, G830 directly inspected the current BGTZ v3 primary TeX used by G784. Its Lemma `Phragmen` states for a primitive character `psi` and `1/2<=sigma<=1+eta`:

\[
|L(\sigma+it,\psi)|
\le
\Big(A(2q_\psi(1+|t|))^\theta\Big)^{\frac{1+\eta-\sigma}{1/2+\eta}}
\Big(1+\eta^{-1}\Big)^{\frac{\sigma-1/2}{1/2+\eta}},
\tag{830.26}
\]

under its explicit critical-line hypothesis. The same source records the explicit convexity input used for Corollary 1.1. Taking its auxiliary `eta` comparable to `1/log(2q_*H)`, and using (830.18), gives

\[
|L(s,\chi_*)|\le L^{B_0(A)}
\tag{830.27}
\]

through the relevant enlarged strip. Cauchy's estimate then gives a fixed-polylog upper bound for `M_*`.

For each fixed `|t|<=H`, anchor to the right of `1` at

\[
s_R=1+4\Delta_*+it.
\]

Absolute convergence gives

\[
\frac1{|L(s_R,\chi_*)|}
\le\zeta(1+4\Delta_*)
\ll1+\Delta_*^{-1}.
\tag{830.28}
\]

Since `H=L^{D_A}` and `Delta_*^{-1}` is at most a fixed power of `L`, this supplies a fixed-polylog lower anchor for `|M_*(s_R)|`.

Because `M_*` is zero-free in (830.25), `log M_*` is analytic on a fixed-ratio disk joining `s_R` to

\[
s_L=1-\Delta_*+it.
\]

Harnack/Borel--Carathéodory transfers the lower anchor across that disk while (830.27) supplies the upper majorant. Hence

\[
|M_*(1-\Delta_*+it)|^{-1}
\le L^{B_1(A)}.
\tag{830.29}
\]

Using (830.19),

\[
|1-\Delta_*+it-\beta_*|\gg\Delta_*,
\]

so finally

\[
\boxed{
\frac1{|L(1-\Delta_*+it,\chi_*)|}
\le L^{B_2(A)}
\qquad(|t|\le H).
}
\tag{830.30}
\]

Thus the G784 reciprocal argument is source-legal. The independent G830 pre-comparison Harnack proof is equivalent but used a slightly different right anchor and explicitly retained a reciprocal distance factor.

---

## 6. Shifted numerator derivative

The matched double residue contains

\[
L'(\beta_*-2i\tau,\chi_*),
\]

which cannot be dropped from the loss ledger.

For material `|tau|<=L^{D_\tau}`, put

\[
X_\tau:=3q_*(2+|\tau|),
\qquad
r\asymp1/\log X_\tau.
\]

Apply the audited BGTZ primitive-character Phragmén--Lindelöf estimate on the Cauchy circle of radius `r` around `beta_*-2i tau`. Since

\[
\delta_*\log X_\tau=o(1)
\]

through the synchronized H4 range, the whole circle has only fixed-polylogarithmic `L`-size. Cauchy's derivative estimate gives

\[
\boxed{
|L'(\beta_*-2i\tau,\chi_*)|
\le L^{O_{D_\tau}(1)}.
}
\tag{830.31}
\]

The directly read Tao--Teräväinen exceptional-zero argument gives

\[
\boxed{1/L'(\beta_*,\chi_*)\ll1.}
\tag{830.32}
\]

Therefore, for `m=2,3`,

\[
\boxed{
\left|
\frac{L'(\beta_*-2i\tau,\chi_*)}
{L'(\beta_*,\chi_*)^m}
\right|
\le L^{O_A(1)}.
}
\tag{830.33}
\]

No new super-polylogarithmic obstruction arises from the shifted numerator on the feasible row corridor.

---

## 7. Explicit localizer seminorm interface

Let the complete physical row weight `J(v)` be supported on `v\asymp V`. A parent-safe sufficient hypothesis is: for fixed `K=K(A)` and fixed exponent `B_J`, there is a natural row amplitude `\mathcal S_J` such that

\[
\boxed{
\int_0^\infty
|(v\partial_v)^jJ(v)|\,dv
\le
\mathcal S_J V L^{B_J},
\qquad 0\le j\le K.
}
\tag{830.34}
\]

Repeated integration by parts gives

\[
\boxed{
|\widehat J(\sigma+it)|
\ll_K
\mathcal S_J L^{B_J}V^\sigma(1+|t|)^{-K},
}
\tag{830.35}
\]

where

\[
\widehat J(s)=\int_0^\infty J(v)v^{s-1}\,dv.
\]

This is the legal source of the independent Mellin height `H=L^{D_A}` and of arbitrary-log tail/horizontal control.

The earlier hostile-certified G609 theorem proves fixed-polylog mixed seminorms for the smooth physical factor/ratio kernel in product/ratio coordinates and their transport under primitive collapse. However, it does **not automatically prove** (830.34) after the complete `x` integration while the row variable simultaneously moves through `u=hv` and the affine factor `c_h-a_hvx`. A hard moving endpoint cannot be ignored.

Therefore the theorem is genuinely rowwise under (830.34). A physical cell with an unsmoothed breakpoint must first be legally split/localized and the seminorm verified. Neither G784 nor G830 licenses replacement of an arbitrary finite physical row by a global Euler product.

---

## 8. Localized third-contour theorem

Start Mellin inversion on

\[
\sigma_0=1+1/\log V.
\]

There

\[
\sum_{(v,C)=1}\mu(v)\chi_*(v)J(v)
=
\frac1{2\pi i}
\int_{(\sigma_0)}
\frac{G_C(s)}{L(s,\chi_*)}\widehat J(s)\,ds.
\tag{830.36}
\]

Truncate at `|Im s|<=H`, then shift to

\[
\sigma_1=1-\Delta_*.
\]

By (830.17), only the simple exceptional pole is crossed. Its residue is exactly

\[
\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}\widehat J(\beta_*).
\tag{830.37}
\]

Using (830.22), (830.30), and (830.35), the new vertical edge is

\[
\ll
\mathcal S_J
V^{1-\Delta_*}L^{B_3(A,B_J)}.
\tag{830.38}
\]

Because `delta_*=o(Delta_*)`,

\[
V^{1-\Delta_*}
\le
V^{\beta_*}
\exp\left(-\tfrac12\Delta_*\log V\right).
\tag{830.39}
\]

Choosing fixed `K,D_A` sufficiently large in terms of the requested `A` and `B_J` makes the initial tails and horizontal pieces arbitrary-log small. Hence

\[
\boxed{
\begin{aligned}
&\sum_{(v,C)=1}\mu(v)\chi_*(v)J(v)\\
&\qquad=
\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}
\widehat J(\beta_*)
+O_A\!\left(\mathcal S_JV^{\beta_*}L^{-A}\right)
\end{aligned}
}
\tag{830.40}
\]

provided

\[
\Delta_*\log V\ge C_{A,B_J}\ell.
\tag{830.41}
\]

From (830.16),

\[
\frac{\ell}{\Delta_*}
\ll_A
\max\{\ell^2,D_*\},
\]

and `log H=O_A(ell)` is absorbed by `ell^2`. Thus a clean sufficient corridor is

\[
\boxed{
\log V\ge C_{A,B_J}\bigl(\ell^2+\log q_*\bigr).
}
\tag{830.42}
\]

Equivalently,

\[
V\ge \exp(C_A\ell^2)q_*^{C_A}.
\tag{830.43}
\]

This is the independent G830 corridor and is exactly the G784 corridor after comparison.

---

## 9. Corrected matched triple residue

The inherited post-projector/post-`n` residue coefficient contains

\[
\frac{L'(\beta_*-2i\tau,\chi_*)}
{L'(\beta_*,\chi_*)^2}
\mu(v)\chi_*(v)
\]

times the exact physical row integral and outer signs. Applying (830.40) inserts one more factor

\[
\frac{G_C(\beta_*)}{L'(\beta_*,\chi_*)}.
\]

Hence the mandatory corrected triple-residue scalar is

\[
\boxed{
\frac{L'(\beta_*-2i\tau,\chi_*)}
{L'(\beta_*,\chi_*)^3}
G_C(\beta_*),
}
\tag{830.44}
\]

multiplied by the already-certified physical factors

\[
-\frac{q_*}{\varphi(q_*)}
\sigma(r_h^*)\mu(t_h)(ht_h)^{-i\tau}
\chi_*(-B/t_h)\Gamma_{h,*}(\beta_*)
\]

and the literal Mellin moment of the physical row weight.

No sign is created or reused. `G_C(beta_*)` is positive and generally nonzero. Thus (830.40) **extracts** the corrected matched residue with arbitrary-log remainder; it does not delete that residue.

---

## 10. Conductor frontier

Physical H4 provides only

\[
\log V=O_A(\ell^4).
\tag{830.45}
\]

Combining with (830.42), any row accessible to this contour architecture must satisfy

\[
\boxed{
\log q_*=O_A(\ell^4).
}
\tag{830.46}
\]

Conversely, sufficiently long smooth rows with conductor satisfying the corridor admit the localized extraction theorem.

Thus:

- **low/medium actual conductor + long Mellin-admissible row:** corrected third residue is rigorously extractable with arbitrary fixed logarithmic remainder;
- **short row:** retain the finite exceptional `v` functional;
- **high actual conductor relative to `V`:** this contour gives no fixed-log remainder;
- **inside the corridor:** the residue remains a genuine signed main functional and needs further aggregation/cancellation.

The synchronized exceptional family still allows

\[
\log q_*\asymp L^{1/2},
\]

far beyond (830.46), so the whole matched-long branch is not closed.

---

## 11. Post-freeze comparison with G784

After `BLIND_FREEZE.md` was hashed and marked read-only, `outputs/G784/RESULT.md` was read. Its SHA-256 is

`47fb100e9492a5f1c9d1354a4916a3477d1771fda474fb5d744a42ab1aff8b4e`.

### Exact agreements

G784 and the independent G830 freeze agree on all structural points that matter:

1. actual primitive conductor `q_*`, not synchronized `T_{N,A}`, is used in the third contour;
2. BGTZ gives other-zero repulsion `>> ell/(log q_*+log H)`;
3. the usable displacement is capped simultaneously by `1/ell` and `ell/(log q_*+log H)`;
4. the `1/ell` cap comes from the macroscopic target-coprime Euler factor;
5. the reciprocal `L`-factor is fixed-polylog after removing the exceptional zero and using a right-half-plane anchor plus Harnack/Borel--Carathéodory;
6. the shifted numerator derivative is fixed-polylog;
7. the contour height is an independent Mellin height justified by localizer seminorms, not by physical `tau`;
8. the rowwise sufficient corridor is `log V >= C_A(ell^2+log q_*)`;
9. the maximum reachable conductor frontier is `log q_*=O_A(ell^4)`;
10. the corrected residue survives and H4 remains open.

### Harmless implementation difference

The blind G830 derivation shifted to `Re s=beta_*-eta` and retained an explicit `eta^{-1}` loss in the reciprocal. G784 shifts to `Re s=1-Delta_*`; because `delta_*=o(Delta_*)`, the distance to `beta_*` is `asymp Delta_*`, so that reciprocal cost is already a fixed power of `L`. Both give the same final corridor.

### Hostile source check

G830 directly inspected `outputs/G784/sources/benli_src/main-arxiv-v3.tex` after the comparison became legal. The cited primitive-character Phragmén--Lindelöf lemma is present (source lines around 202--217 in the local TeX) and has exactly the shape needed for G784's polynomial upper-bound and Cauchy derivative arguments. No source mismatch was found.

### Duplicate classification

\[
\boxed{
\text{G784 hostile duplicate: PASS.}
}
\]

The only repair is procedural wording: because of the two accidental broad-search snippets described in Section 0, G830 cannot claim perfect strict-blind purity. This does not affect the mathematical duplicate verdict.

---

## 12. Source and provenance ledger

### Primary sources read directly

1. Kübra Benli, Shivani Goel, Henry Twiss, Asif Zaman, *Explicit Deuring--Heilbronn phenomenon for Dirichlet L-functions*, arXiv:2410.06082v3, latest listed arXiv revision 8 Jan 2026 when checked on 2026-09-01. Cached pre-comparison HTML:
   `outputs/G756/sources/benli_goel_twiss_zaman_2410.06082v3.html`, SHA-256
   `679af7661a8f76c082e70bbc0bc36b8785ec08e6dc02dd9fbe28d41298fa771f`.
   Post-freeze hostile audit also inspected G784's cached current v3 TeX `main-arxiv-v3.tex`.
2. Terence Tao and Joni Teräväinen, *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*, arXiv:2107.02158. Cached primary `sieve.tex`, SHA-256
   `c5d099fa00638e27e4ad3ad6702ee328322e36e5be392539953bd447e99b2d93`, read directly for `1/L'(beta_*,chi_*)<<1`.

### Frozen / hostile-certified project inputs used before comparison

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G830.md`, SHA-256 `63c12c7b3be3f6cc9605d5ad7d5c8aa214a8610bd7f1e9e03d74e5300281274e`;
- G732 RESULT, SHA-256 `21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258`;
- G756 RESULT, SHA-256 `c64054ca37afeb3b356aaaaf23dfd89ee5ca4aa27e46dbb2a1d23c026bfe1565`;
- G716 RESULT, SHA-256 `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`;
- G609 RESULT, SHA-256 `40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364`;
- G586 RESULT, SHA-256 `ef0ca489b67e89cd057f4a2b559acfae4fe5aae5627fa53bc0c2a42c84df58b6`;
- G630 RESULT, SHA-256 `375b0dcbbd120101ef8e1087c918167df4053895e7baa12a9070b4478a2ba21b`.

No withdrawn/corrected result was used positively. No target averaging was used. No Lean/lake was run. No push was performed.

---

## 13. Claim-status ledger

| Claim | G830 status |
|---|---|
| exact matched-row sign chronology | hostile-certified inherited input |
| completed target-coprime series `G_C/L` | exact / rechecked |
| BGTZ actual-`q_*` other-zero repulsion | **PROVED application of current primary source** |
| usable shift `min(1/ell,ell/(log q_*+log H))` | **PROVED** |
| target Euler factor fixed-polylog on usable strip | **PROVED elementary lemma** |
| reciprocal `L` fixed-polylog on shifted contour | **PROVED; G784 source audit PASS** |
| shifted numerator derivative fixed-polylog | **PROVED** |
| explicit Mellin-admissible row theorem | **PROVED under seminorm (830.34)** |
| sufficient corridor `log V >= C_A(ell^2+log q_*)` | **PROVED** |
| maximum physical frontier `log q_*=O_A(ell^4)` | **PROVED scale consequence** |
| all physical rows automatically satisfy post-`x` seminorm | **NOT PROVED / explicit interface** |
| corrected matched residue vanishes | **NO** |
| high-conductor matched-long branch deleted | **NO / OPEN** |
| short matched exceptional branch deleted | **NO / OPEN** |
| G784 hostile duplicate | **PASS** |
| perfect strict-blind procedural purity | **REPAIR: minor accidental two-line search contamination disclosed** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

## Bottom line

The matched-long actual-conductor theorem is now independently duplicated and hostilely source-checked. The genuine rowwise usable width is not the raw Deuring--Heilbronn width but

\[
\boxed{
\Delta_*\asymp_A
\min\left\{
(\log\log N)^{-1},
\frac{\log\log N}{\log(q_*H)}
\right\},
}
\]

because both the target-coprime Euler factor and analytic growth must remain fixed-polylogarithmic. This yields the exact order-of-magnitude row corridor

\[
\boxed{
\log V\ge C_A\left((\log\log N)^2+\log q_*\right).
}
\]

The G784 theorem is therefore **independently confirmed**. The remaining wall is no longer the third contour on admissible low/medium-conductor long rows; it is the combination of high actual conductor, short/finitely localized rows, verification of the post-`x` Mellin seminorm on every desired physical cell, and cancellation/control of the extracted matched residue itself.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]
