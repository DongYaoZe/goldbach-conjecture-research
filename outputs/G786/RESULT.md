# G786 RESULT — M1 small Ramanujan modes: affine Möbius Fourier theorem

Date: 2026-09-01
Durable session: `s_dfdf9fd0683790351179fbeb`

## Verdict

**PARTIAL POSITIVE REDUCTION + FIXED-MODE OBSTRUCTION. NO CURRENT SOURCE-LEGAL FIXED-`K`-POWER CLOSURE.**

G786 proves two exact/source-free facts about the small Ramanujan arithmetic-main gate left by G738 and corrected by the hostile audit G757.

1. Every Ramanujan Fourier denominator `s` is exactly a refinement of the short affine Möbius row into progressions modulo `a s`. This is a finite discrete-Fourier/CRT identity, not a heuristic analogy.
2. Elementary Parseval plus Cauchy deletes, with a genuine fixed `K`-power, all arithmetic-main modes whose effective Fourier denominator `s` is at least `K^eta` for any fixed `eta>0`. A similar elementary divisor-moment argument deletes modes with `r_0=(r,N_0)>=K^eta`. Thus the small-mode arithmetic main can be compressed to `r_0,s <= K^eta`, with a fixed-power loss outside this collar.

The remaining bounded/very-small modes are a genuine hard core. For a fixed prime `ell`, the corresponding Gram term is an explicit nonnegative variance of Möbius sums in the `ell` refined affine subprogressions (or an untwisted positive energy when `ell|N_0`). Consequently a large sieve over the collection of small modes cannot, by itself, average away the fixed modes.

Direct primary-source checks do not supply the missing fixed-power theorem. Klurman--Mangerel--Teräväinen give almost-all-modulus short-AP variance with logarithmic-strength savings in the relevant depth parameter; their paper explicitly notes a Möbius specialization of size `(log(depth))^{-2+o(1)}`, not a fixed power of the depth. The 2026 Matomäki--Radziwiłł--Shao--Tao--Teräväinen almost-all-short-interval Fourier/nilsequence theorem gives `H/log^A X` for Möbius on consecutive intervals and does not become a power-saving theorem for the sparse affine row `q_0+a j` at modulus `a≈Q/K`. The semiprime-preserving route is harder still: frozen G563 proves that both physical semiprime prime factors exceed `K^2` by a fixed power on strict M1 cells, so opening one factor does not expose a long `j`- or `k`-progression.

Therefore G786 does **not** prove the G757 small-mode main bound or the centered four-structure remainder bound. It identifies a smaller successor theorem: a fixed-depth, bounded-mode affine Möbius Fourier/covariance estimate, or a genuinely joint four-structure theorem that extracts cancellation before either centered semiprime coefficient is normed away.

**M1 remains OPEN. Binary Goldbach remains OPEN.**

---

## 1. Certified starting point and bookkeeping correction

Use the hostile-certified affine M1 packet from G738/G757. On each primitive low-excess row,

\[
q_j=q_0+a j,\qquad B_j=B_0+cj,\qquad b_{j,k}=B_j+q_jk,
\]

with

\[
aB_0-q_0c=N_0,
\]

and for `j_2-j_1=Delta`,

\[
q_2b_1-q_1b_2=N_0\Delta.
\tag{1.1}
\]

The physical packet keeps the fixed adversarial even target `N`, both physical Möbius factors, both centered one-count semiprime coefficients, the common physical `k/u` selector, and all inherited low-gcd/unit/excess localizers. No target averaging is introduced here.

G738 proved the exact Ramanujan Gram identity on the full unmasked factorized row square. For squarefree `r>1`, put

\[
r_0=(r,N_0),\qquad s=r/r_0.
\]

Then the `r` mode has the form

\[
\frac{1}{\varphi(r_0)\varphi(s)^2}
\sum_{h\bmod s}^{*}
\left|
\sum_{j\in I} A_j\,1_{(s,q_j)=1}e_s(-hj)
\right|^2,
\tag{1.2}
\]

where `|I|asymp K` and `A_j` contains the physical `mu(q_j)` together with only the legal one-point/profile/smooth data at this arithmetic-main stage. Pairwise survivor masks must be restored by their separately certified support estimates; they are not assumed to preserve PSD.

G757 found a bookkeeping error in G738's final three-piece wording. With the small-mode counterterm `C_L` and `R_L:=physical-C_L`, the exact identity is

\[
physical=C_L+R_L.
\tag{1.3}
\]

The large candidate-main tail is already absorbed in `R_L`; it must not be added a second time. G786 uses this corrected two-piece architecture. The estimates below concern the **arithmetic-main component** `C_L`; they are not asserted as an extra physical component outside (1.3).

---

## 2. Exact affine Fourier-refinement lemma

Fix an integer `s>=1` and arbitrary complex coefficients `a_j` supported on an interval `I` of `j`-length at most `C K`. Put

\[
F_s(h):=\sum_{j\in I}a_j\,1_{(s,q_j)=1}e_s(-hj),
\qquad h\bmod s,
\tag{2.1}
\]

and for each `v mod s`,

\[
T_v:=\sum_{\substack{j\in I\\j\equiv v\pmod s}}
a_j\,1_{(s,q_j)=1}.
\tag{2.2}
\]

Then

\[
F_s(h)=\sum_{v\bmod s}T_v e_s(-hv).
\]

Finite Fourier Parseval gives the exact identity

\[
\boxed{
\sum_{h\bmod s}|F_s(h)|^2
=s\sum_{v\bmod s}|T_v|^2.
}
\tag{2.3}
\]

The congruence class `j=v+s t` gives

\[
\boxed{q_j=q_0+a v+a s t.}
\tag{2.4}
\]

Thus `T_v` is exactly a short affine Möbius/profile sum in one residue class modulo `a s`. No assumption `(a,s)=1` is needed for (2.4). The unit mask `(s,q_j)=1` is retained literally.

**Classification:** (2.3)--(2.4) are `proved_lemma` by finite Fourier orthogonality.

### Consequence

The small Ramanujan Fourier variable is not an independent source of oscillation floating above the row. It simply resolves the original modulus-`a` affine row into the finer modulus `a s`. For fixed `s`, the refined row still has length `asymp K/s`, so a theorem that attacks the fixed mode by Möbius cancellation is a fixed-depth Möbius-in-large-AP theorem, not an ordinary consecutive-short-interval theorem.

---

## 3. Exact fixed-prime variance formulas

The obstruction is clearest for one fixed prime `ell`.

### 3.1 `ell` does not divide `N_0`

For `r=ell`, one has `r_0=1`, `s=ell`. Let

\[
T_v=\sum_{\substack{j\in I\\j\equiv v\pmod\ell}}
A_j\,1_{(\ell,q_j)=1}.
\]

Since the primitive residues modulo a prime are all `h=1,...,ell-1`, (2.3) gives

\[
\boxed{
\frac{1}{(\ell-1)^2}
\sum_{h=1}^{\ell-1}|F_\ell(h)|^2
=
\frac{\ell\sum_{v\bmod\ell}|T_v|^2-
|\sum_vT_v|^2}{(\ell-1)^2}.
}
\tag{3.1}
\]

This is exactly the nonnegative variance created by splitting the modulus-`a` row into the `ell` progressions modulo `a ell`.

### 3.2 `ell` divides `N_0`

Now `r_0=ell`, `s=1`; the mode is

\[
\boxed{
\frac{1}{\ell-1}
\left|\sum_{j\in I}A_j\right|^2.
}
\tag{3.2}
\]

This is the untwisted positive row energy.

Equations (3.1) and (3.2) show why an additive large sieve over many small Ramanujan modes cannot be a complete mechanism: a fixed mode is itself nonnegative and can already have the full `K^2` coherent scale. There is no cancellation between different `r` after the PSD reorganization that can erase such a mode for free.

This statement is about the arithmetic-main Gram spectrum. It does not rule out a new theorem in which the physical centered semiprime remainder cancels against that main before the two pieces are separated; such a theorem would have to retain all four arithmetic structures and is outside the PSD-only mechanism.

---

## 4. New fixed-power deletion inside the small-mode arithmetic main

Although fixed modes remain hard, all **growing effective Fourier denominators** can be removed elementarily.

Assume the inherited one-point/profile amplitudes satisfy the standard row energy bound

\[
\sum_{j\in I}|A_j|^2\ll K^{1+o(1)}.
\tag{4.1}
\]

This is the scale already used in the G738 arithmetic-main normalization; logarithmic/divisor weights are absorbed in `N^{o(1)}=K^{o(1)}` on a compact strict M1 cell.

From (2.3) and Cauchy in each residue class,

\[
\begin{aligned}
\sum_{h\bmod s}|F_s(h)|^2
&=s\sum_v|T_v|^2\\
&\le s\left(1+\frac{C K}{s}\right)
\sum_{j\in I}|A_j|^2\\
&\ll (K+s)K^{1+o(1)}.
\end{aligned}
\tag{4.2}
\]

The primitive-`h` sum in (1.2) is no larger than the complete sum.

Let `1<=Y<=L<=K^rho` with fixed `rho<1`. Summing (4.2) over squarefree modes with `s>=Y`, and using

\[
\sum_{d\mid\operatorname{rad}(N_0)}\frac1{\varphi(d)}
=\frac{\operatorname{rad}(N_0)}{\varphi(\operatorname{rad}(N_0))}
=N^{o(1)},
\tag{4.3}
\]

as well as the elementary estimates

\[
\sum_{s\ge Y}\frac1{\varphi(s)^2}
\ll Y^{-1+o(1)},
\qquad
\sum_{s\le L}\frac{s}{\varphi(s)^2}
\ll L^{o(1)},
\tag{4.4}
\]

one obtains, per outer state,

\[
\boxed{
\mathcal E_{s\ge Y}
\ll K^{2+o(1)}Y^{-1}+K^{1+o(1)}.
}
\tag{4.5}
\]

Restoring the inherited `asymp AR` outer scale gives

\[
\boxed{
\mathcal M_{\rm main}^{s\ge K^\eta,\ r\le K^\rho}
\ll AR K^{2-\eta+o(1)}+AR K^{1+o(1)}.
}
\tag{4.6}
\]

Hence every fixed `eta>0` gives a genuine fixed-`K`-power deletion of the growing-`s` portion of the small-mode arithmetic main.

### 4.1 The `r_0` collar

A parallel elementary weighted-divisor argument handles large `r_0`. For any fixed `0<theta<1`,

\[
\sum_{\substack{d\mid\operatorname{rad}(N_0)\\d\ge Y}}
\frac1{\varphi(d)}
\le
Y^{-\theta}
\prod_{p\mid N_0}\left(1+\frac{p^\theta}{p-1}\right)
\le Y^{-\theta}N^{o(1)}.
\tag{4.7}
\]

Combining (4.7) with (4.2)--(4.4),

\[
\boxed{
\mathcal M_{\rm main}^{r_0\ge K^\eta,\ r\le K^\rho}
\ll ARK^{2-\eta\theta+o(1)}.
}
\tag{4.8}
\]

Thus, for every small fixed `eta>0`, the unresolved arithmetic-main spectrum can be compressed to

\[
\boxed{r_0<K^\eta,\qquad s<K^\eta.}
\tag{4.9}
\]

The exponents may be made small, but not zero. Fixed `r_0,s` survive.

**Classification:** (4.5)--(4.9) are `proved_lemma / fixed-power component deletion` within the G738/G757 arithmetic-main gate. They do not estimate the centered four-structure remainder and are not added as a third physical component to (1.3).

---

## 5. Why current Möbius short-AP theorems do not close the fixed modes

Write the ambient Möbius variable as `q≈Q` and the original affine modulus as

\[
a\asymp A=Q/K.
\]

For fixed `s`, (2.4) has modulus `a s` and length `asymp K/s`. Thus the relevant depth is still a fixed positive power `K` on a strict M1 cell.

### 5.1 Klurman--Mangerel--Teräväinen

Primary source checked directly:

O. Klurman, A. P. Mangerel, J. Teräväinen, *Multiplicative functions in short arithmetic progressions*, Proc. London Math. Soc. 127 (2023), 366--446, DOI `10.1112/plms.12546`, arXiv:1909.12280v5.

Their short-AP/hybrid results control variance for typical/almost-all moduli. The theorem parameter satisfies

\[
\varepsilon\ge (\log(x/Q_{\rm mod}))^{-1/200}.
\]

At our depth `x/Q_mod≈K`, choosing the smallest legal `epsilon` gives only logarithmic strength. Their own remarks state that a Möbius specialization can be adapted to a saving

\[
(\log K)^{-2+o(1)},
\]

not `K^{-delta}`.

The exceptional-set tradeoff also does not manufacture the missing power: the theorem's exceptional set is `<<Q_mod x^{-epsilon^{200}}`. At the smallest admissible `epsilon`, `epsilon^{200}≈1/log K`; because `K=x^{kappa+o(1)}` on a strict cell, `x^{-1/log K}` is only a fixed constant-scale factor rather than a new `K^{-delta}`. Taking `epsilon` fixed makes the exceptional set power-small but the variance saving only a fixed constant. Taking `epsilon=K^{-delta}` is outside the theorem's allowed range.

**G786 verdict:** excellent near miss / no fixed-`K`-power attachment to the fixed modes.

### 5.2 Matomäki--Radziwiłł--Shao--Tao--Teräväinen 2026

Primary source checked directly:

K. Matomäki, M. Radziwiłł, X. Shao, T. Tao, J. Teräväinen, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, Invent. Math. 244 (2026), 967--1091, DOI `10.1007/s00222-026-01408-6`.

Their Theorem 1.1(i) gives, for almost all **consecutive** intervals `(x,x+H]` with `H>=X^{1/3+epsilon}`, Möbius discorrelation from nilsequences (hence linear phases) of size

\[
H/\log^A X.
\]

This does not match the G786 row. The points `q_0+a j` have spacing `a≈Q/K` and span an interval of size `asymp Q`; the short variable is the index `j`, not a consecutive integer interval in the Möbius argument. In the strict top geometry inherited from G563, `A>Q^{5/6+eta_0}`, hence `K<Q^{1/6-eta_0}`. The minimum consecutive interval length `Q^{1/3+epsilon}` in the 2026 theorem is therefore much larger than the entire number of row points `K` and contains essentially no useful density of a modulus-`A` progression at the short scale. The stated saving is logarithmic in any case.

**G786 verdict:** no literal theorem specialization to (2.1), and no fixed-`K` power.

No external theorem is used positively in G786's new lemmas. The positive results in Sections 2--4 are elementary finite Fourier/Cauchy/divisor estimates, so the literature above is used only to audit proposed closing mechanisms.

---

## 6. Why opening the semiprime structures does not repair the fixed-mode wall

The exact G757 physical remainder keeps

\[
\mu(q_1),\quad \mu(q_2),\quad
\beta_K^\circ(b_1),\quad
\overline{\beta_K^\circ(b_2)}
\]

simultaneously, together with both physical equations and the common one-count selector.

A tempting route is to open one prime in each semiprime coefficient and then use bilinear/short-interval cancellation. Frozen G563 rules out the naive version on every compact strict M1 cell. If

\[
\beta_K(b)=\sum_{pt=b}\omega_P(p)\omega_T(t),
\]

then both physical factors satisfy fixed-margin bounds

\[
P/K^2\ge N^{1/6+eta_P},\qquad
T/K^2\ge N^{1/12+eta_T}.
\tag{6.1}
\]

Thus an opened physical prime modulus is larger than the entire `K x K` row box by a fixed power. Fixing that prime leaves at most one `j` or one `k` on a one-dimensional fiber; the problem becomes a sparse modular-hyperbola incidence, not a long progression to which a standard Möbius short-interval theorem can be attached.

Likewise, applying Cauchy to either centered semiprime coefficient before a gain is extracted destroys one of the four arithmetic structures. The protocol forbids subsequently reusing the erased sign/centering as a second cancellation mechanism.

Therefore the semiprime-preserving successor is genuinely joint: it must estimate the two Möbius rows and the two centered semiprime rows before separate positive norms.

---

## 7. Exact successor theorem packet

G757's corrected exact physical decomposition is

\[
\mathfrak F_{\rm physical}
=\mathfrak F_{\rm main}^{\le L}
+\mathfrak F_{\rm rem}^{\le L},
\qquad L=K^\rho.
\tag{7.1}
\]

G786 supplies a fixed-power deletion inside `F_main` reducing it, for any fixed small `eta>0`, to the collar

\[
r_0<K^\eta,\qquad s<K^\eta.
\tag{7.2}
\]

The remaining theorem options are:

### Gate A — bounded-mode affine Möbius Fourier theorem

For the arithmetic-main spectrum in (7.2), prove for some fixed `delta_M>0`

\[
\boxed{
|\mathfrak F_{\rm main}^{r_0,s<K^\eta}|
\ll ARK^{2-\delta_M}N^{o(1)}.
}
\tag{7.3}
\]

The fixed-prime formulas (3.1)--(3.2) show that this requires genuine fixed-depth cancellation in the refined large-modulus Möbius rows; a sum over the Ramanujan modes alone cannot provide it.

### Gate B — joint four-structure small-mode theorem

Avoid separating main and remainder analytically and prove directly, before either centered semiprime structure is normed away, a fixed-power bound for the exact G757 bracketed packet

\[
\mu(q_1)\mu(q_2)
\left[
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}
-C_L(q_1,q_2;b_1,b_2)
\right]
\tag{7.4}
\]

with both physical delta constraints, the exact common-`k/u` selector, and all inherited masks active.

A sufficient target remains

\[
\boxed{
|\mathfrak F_{\rm rem}^{\le K^\rho}|
\ll ARK^{2-\delta_R}N^{o(1)}.
}
\tag{7.5}
\]

No theorem checked by G786 proves (7.3) or (7.5).

---

## 8. Finite diagnostic

`outputs/G786/checker.py` checks the exact finite identities used above:

1. DFT/Parseval refinement (2.3) for randomized short rows and moduli;
2. prime-mode variance identity (3.1);
3. exact affine refinement `q_{v+s t}=q_0+a v+a s t` and the induced congruence modulo `a s`.

The checker is diagnostic only. The infinite bounds in Section 4 follow from the displayed elementary estimates, not from finite computation.

---

## 9. Claim classification

| Claim | G786 status |
|---|---|
| G757 corrected two-piece physical bookkeeping | **frozen hostile-certified input** |
| exact Fourier/CRT refinement (2.3)--(2.4) | **PROVED LEMMA** |
| fixed-prime variance identity (3.1) | **PROVED LEMMA** |
| `ell|N_0` untwisted energy (3.2) | **PROVED LEMMA** |
| growing Fourier denominator `s>=K^eta` in arithmetic main | **FIXED-POWER NEGLIGIBLE COMPONENT** |
| large `r_0>=K^eta` in arithmetic main | **FIXED-POWER NEGLIGIBLE COMPONENT** |
| bounded/very-small Ramanujan modes | **OPEN** |
| additive large sieve over modes alone closes fixed modes | **NO / fixed-mode obstruction** |
| KMT short-AP theorem supplies fixed `K^{-delta}` | **NO / logarithmic-strength near miss** |
| 2026 MRSTT almost-all short intervals literally cover sparse affine row | **NO** |
| opening one semiprime prime exposes a long row | **NO / refuted by frozen G563 factor-size geometry** |
| centered four-structure small-mode remainder | **OPEN** |
| whole low-excess M1 core | **OPEN** |
| M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 10. Provenance

Frozen project evidence read and hash-validated:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `tasks/G786.md` — SHA-256 `8B05EAFFACD69A6D785A12CA0E347974242A67D29BD6C9D0F8F758163FAF3B96`.
- `outputs/G738/RESULT.md` — SHA-256 `21D599EC4CFD706E3FC5E9E79F8F9111F3F0A5C0AAF2AD074B4DE365C611B334`.
- `outputs/G757/RESULT.md` — SHA-256 `7A8A09179D8DC6272E8E522C18A0BCFD94F138A3CD06DCBE02067426C147FDD9`.
- `outputs/G563/RESULT.md` — SHA-256 `584A9B3E454E69F7D3DEFA759B10C93EE956BCBA56C5F4DC1D016CA558A6BD36`.

Primary external sources directly checked for theorem-interface comparison:

- Klurman--Mangerel--Teräväinen, *Multiplicative functions in short arithmetic progressions*, Proc. London Math. Soc. 127 (2023), DOI `10.1112/plms.12546`, arXiv:1909.12280v5.
- Matomäki--Radziwiłł--Shao--Tao--Teräväinen, *Higher uniformity of arithmetic functions in short intervals II. Almost all intervals*, Invent. Math. 244 (2026), DOI `10.1007/s00222-026-01408-6`.

No external theorem is used positively for the new G786 lemmas.

---

## Parent-facing conclusion

G786 does not close the small Ramanujan gate, but it sharpens its location.

The Fourier variable `h/s` is exactly equivalent to splitting the affine row `q_0+a j` into progressions modulo `a s`. Parseval is already strong enough to discard every mode with a growing denominator `s>=K^eta`, and a parallel divisor-moment estimate discards growing `r_0=(r,N_0)`. What remains is not a diffuse range of `K^rho` Ramanujan modes: it is a bounded/very-small-mode fixed-depth Möbius progression problem.

For a fixed prime mode the Gram term is an explicit positive refined-progression variance, so a large sieve across modes cannot provide the missing cancellation by itself. Current short-AP and short-interval Möbius theorems give logarithmic or mismatched almost-all cancellation, while opening the centered semiprime structures hits the frozen `P,T>K^2` sparsity wall.

The next serious target is therefore either a **bounded-mode power-strength affine Möbius BDH/Fourier theorem at depth `K`**, or a **joint four-arithmetic-structure theorem** that couples those fixed modes to both centered semiprime structures before any positive norm.

\[
\boxed{\textbf{M1 OPEN. Binary Goldbach OPEN.}}
\]
