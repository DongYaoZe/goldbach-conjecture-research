# G956 RESULT — M1 small-shell truncated-divisor four-structure covariance

Date: 2026-09-01
Durable session: `s_2f4a2d5dec9ac71ebed84260`

## Verdict

**PROVED FIXED-POWER DELETION OF THE TRUNCATED-DIVISOR ERROR + SHARPER EXACT CORE REDUCTION. NO FIXED-`K` POWER OR LOGARITHMIC SAVING FOR THE FINAL FOUR-STRUCTURE COVARIANCE.**

Starting from the exact G892 small-shell coefficient

\[
D_\eta(C):=\sum_{\substack{d\mid C\\ d<K^\eta}}\frac{\mu(d)}d,
\qquad 0<\eta<1,
\]

G956 proves that the apparent signed truncated-divisor obstruction is almost entirely nonoscillatory:

\[
\boxed{
D_\eta(C)=\frac{\varphi(C)}C+E_\eta(C),
\qquad
|E_\eta(C)|\le \frac{\tau(C)}{K^\eta}=K^{-\eta+o(1)}.
}
\tag{956.1}
\]

Here the last equality is on the same compact strict M1 fixed-power cells used by G892. Since on the favorable G842 sector `C=c_1c_2` with `(c_1,c_2)=1`,

\[
\boxed{
\frac{\varphi(C)}C
=\frac{\varphi(c_1)}{c_1}\frac{\varphi(c_2)}{c_2}>0.
}
\tag{956.2}
\]

Thus the small-shell primitive-divisor sign has no surviving main oscillation. Its signed part beyond the positive local Euler density is already pointwise smaller by `K^{-eta+o(1)}` before any positive norm is taken.

Consequently the exact G892 small-shell coherent packet splits into:

1. a **divisor-tail error**, which inherits a legal fixed-power component bound
   \[
   \boxed{|\mathcal S_{\rm div-tail}|\ll A R K^{2-\eta+o(1)}};
   \tag{956.3}
   \]
2. a **positive-local-density four-structure core**
   \[
   \boxed{
   \mathcal S_{\rm loc}
   =\sum_X
   \frac{\varphi(C_X)}{C_X}\,
   \Omega_X\,
   \mu(q_X)\mu(q_X+a_X\Delta_X)
   \beta_K^\circ(b_X)
   \overline{\beta_K^\circ(b_X+r_X\Delta_X)},
   }
   \tag{956.4}
   \]
   with
   \[
   a_Xb_X-q_Xr_X=N_0.
   \tag{956.5}
   \]

`Omega_X` is the exact inherited coefficient containing the common one-count selector, `sqrt(M_X)`, the `C_X W_X(r_X/R)` factor, all smooth/gcd/separation localizers, and every kappa/root-number or other sign still legally live at this chronology. G956 does not discard or reuse any of those signs. Formula (956.4) is obtained state-by-state from the same one-counted physical states; no target average or family restoration is introduced.

The reduction is sharper than G892 in an important negative direction. The divisor coefficient itself cannot furnish even a uniform logarithmic saving: if every prime divisor of `C` is at least `K^eta`, then

\[
D_\eta(C)=1
\tag{956.6}
\]

exactly, because the only divisor below `K^eta` is `d=1`. Thus any fixed-`K` power or logarithmic saving for the survivor must come from the **joint covariance of the two physical Möbius factors and the two true centered-semiprime factors (or another still-live physical sign) before positivity**, not from further manipulation of `D_eta`.

Frozen G841 then identifies the precise generic escape barrier. If the centered-semiprime pair is erased or replaced by an arbitrary scalar profile and one asks a generic power-strength affine-Möbius BDH theorem to supply the saving, the untwisted coprime Mertens channel survives. Under the dyadic uniformity stated in G841, such a fixed-power theorem implies a fixed zero-free strip for zeta. The new factor `phi(C)/C` is positive and therefore does not algebraically provide a missing sign that could neutralize that channel. This is a reduction/obstruction, not an impossibility theorem for the true four-structure packet in (956.4).

No external theorem is used positively in G956. The positive statements are exact divisor algebra plus frozen project inputs G892/G842/G841/G563. Hence the task's primary-source audit condition is vacuous here; no literature theorem is silently promoted.

**M1 remains OPEN. Binary Goldbach remains OPEN.**

---

## 1. Provenance and dependency gate

Read and used:

- `00_RESEARCH_PROTOCOL.md`, SHA-256
  `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G956.md`, SHA-256
  `04c310244b932ea1a65172aac516c35936916f145b4daae6a3598441c4680a94`;
- frozen G892 RESULT, SHA-256
  `6357629e4b98a917a4347f5a6a2c8042f08e64e23b5b107e5f199cc6c9b7d3af`;
- frozen G841 RESULT, SHA-256
  `2474605b822623300e4341b6fe3b8171071609eebda950b36e024c49780f690b`;
- frozen G563 RESULT, SHA-256
  `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`;
- frozen G842 RESULT, SHA-256
  `549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8`.

All four RESULT dependencies were read-only at the G956 gate. No unfinished sibling is used positively.

No Lean/lake. No push. No write outside `outputs/G956`. The target `N` remains one fixed adversarial sufficiently large even integer throughout.

---

## 2. Exact G892 starting object and sign chronology

G892 proves on the favorable-coprime G842 sector that the physical small primitive shells flatten exactly to

\[
\mathcal T_C^{d<K^\eta}(\rho)
=CW(r/R)D_\eta(C),
\tag{956.7}
\]

where

\[
D_\eta(C)=\sum_{d\mid C,\ d<K^\eta}\frac{\mu(d)}d.
\tag{956.8}
\]

At fixed physical row `(a,r)`, G892 also proves the exact pair geometry

\[
q_2=q_1+a\Delta,
\qquad
b_2=b_1+r\Delta,
\qquad
ab_1-q_1r=N_0.
\tag{956.9}
\]

Before G956 changes `D_eta`, the theorem-facing small-shell coefficient therefore has the form

\[
D_\eta(C_X)\Omega_X
\mu(q_X)\mu(q_X+a_X\Delta_X)
\beta_K^\circ(b_X)
\overline{\beta_K^\circ(b_X+r_X\Delta_X)}.
\tag{956.10}
\]

This is the chronology G956 preserves. In particular:

- both physical Möbius factors are still signed;
- both centered-semiprime coefficients are still present as their true arithmetic coefficients;
- the common one-count is unchanged;
- kappa/root-number signs are not spent and then reused;
- no character-fiber `L2` norm is inserted before the new pointwise divisor gain.

---

## 3. Exact Euler completion of the truncated divisor coefficient

Put

\[
Y:=K^\eta.
\]

The complete divisor sum is elementary and exact:

\[
\sum_{d\mid C}\frac{\mu(d)}d
=\prod_{p\mid C}\left(1-\frac1p\right)
=\frac{\varphi(C)}C.
\tag{956.11}
\]

Therefore

\[
\begin{aligned}
D_\eta(C)
&=\sum_{d\mid C}\frac{\mu(d)}d
 -\sum_{\substack{d\mid C\\d\ge Y}}\frac{\mu(d)}d\\
&=\frac{\varphi(C)}C+E_\eta(C),
\end{aligned}
\tag{956.12}
\]

with

\[
E_\eta(C):=-\sum_{\substack{d\mid C\\d\ge Y}}\frac{\mu(d)}d.
\tag{956.13}
\]

Now the gain is obtained **pointwise while all four physical arithmetic slots remain untouched**:

\[
|E_\eta(C)|
\le\sum_{\substack{d\mid C\\d\ge Y}}\frac1d
\le\frac{\tau(C)}Y.
\tag{956.14}
\]

On compact strict M1 fixed-power cells, `C\asymp Q^2=N^{1+o(1)}` and `K=N^{\kappa+o(1)}` with fixed positive `kappa` on the cell, so the standard divisor bound gives

\[
\tau(C)=K^{o(1)}.
\tag{956.15}
\]

Hence

\[
\boxed{|E_\eta(C)|\le K^{-\eta+o(1)}.}
\tag{956.16}
\]

Only after (956.16) is secured may the inherited positive envelope be used. This respects the task's sign chronology.

**Classification:** `proved_lemma`.

---

## 4. The Euler main is a positive local density

Frozen G842 proves on the favorable sector

\[
C=c_1c_2,
\qquad (c_1,c_2)=1.
\tag{956.17}
\]

Therefore

\[
\frac{\varphi(C)}C
=\prod_{p\mid c_1c_2}\left(1-\frac1p\right)
=\frac{\varphi(c_1)}{c_1}\frac{\varphi(c_2)}{c_2}.
\tag{956.18}
\]

This factor is real and strictly positive. It may be retained explicitly or absorbed into the positive/smooth outer amplitude, but it cannot be counted as an arithmetic sign.

This observation changes the interpretation of G892's small-shell coefficient. The leading effect of the primitive-divisor Möbius inversion is just the local density of primitive relative frequencies. The genuinely signed residue of that divisor inversion is already the fixed-power error (956.16).

**Classification:** exact algebraic identification.

---

## 5. Legal fixed-power deletion of the divisor-tail part

Insert (956.12) into the exact state sum (956.10):

\[
\mathcal S_{\rm small}=\mathcal S_{\rm loc}+\mathcal S_{\rm div-tail}.
\tag{956.19}
\]

The local-density part is (956.4). The tail part has exactly the same one-counted state family and the same four physical arithmetic coefficients, multiplied only by `E_eta(C_X)`.

By (956.16), every state has gained `K^{-eta+o(1)}` before positivity. Restoring the same inherited G892/G842 physical envelope that has trivial scale `A R K^{2+o(1)}` gives

\[
\boxed{
|\mathcal S_{\rm div-tail}|
\ll A R K^{2-\eta+o(1)}.
}
\tag{956.20}
\]

No Möbius or semiprime sign is used to obtain this bound; those slots are restored only after the divisor-tail gain has already occurred.

This is a new fixed-power **component deletion**, not a solution of the local-density core.

**Classification:** `proved_lemma` relative to the frozen G892 positive envelope.

---

## 6. Why `D_eta` cannot supply the requested logarithmic saving

The task asked for either a fixed `K^{-delta}` or logarithmic saving before positive character-fiber norms. The divisor algebra itself gives a sharp negative answer for the remaining main term.

If

\[
P^-(C):=\min_{p\mid C}p\ge K^\eta,
\tag{956.21}
\]

then every nontrivial divisor of `C` is at least `K^eta`, and hence

\[
\boxed{D_\eta(C)=1.}
\tag{956.22}
\]

Thus there is no pointwise estimate of the form

\[
|D_\eta(C)|\ll (\log K)^{-A}
\quad\hbox{or}\quad
|D_\eta(C)|\ll K^{-\delta}
\tag{956.23}
\]

uniformly in the modulus variable purely from the truncated-divisor structure. This statement concerns the divisor coefficient as a function of `C`; G956 does not claim that every such rough `C` occurs as a complete legal physical state.

More generally, (956.1) shows that after the already-small tail is removed, the remaining coefficient has fixed sign. Therefore any logarithmic saving for the complete G956 core must be produced by the still-live physical covariance in (956.4), not by a second use of primitive-divisor Möbius cancellation.

**Classification:** exact obstruction to a divisor-only saving.

---

## 7. Precise zeta/Mertens interface

Frozen G841 proves an internal reduction for the scalar/raw affine-Möbius model. On the same strict M1 geometry, a generic fixed-power affine-Möbius BDH estimate with the stated dyadic uniformity yields a fixed power bound for smoothed coprime Mertens sums and therefore a fixed zero-free strip for zeta.

G956 does not invoke any external zeta theorem. It uses G841 only to classify the successor route.

The new Euler factor in (956.4) does not introduce a sign:

\[
\varphi(C_X)/C_X>0.
\]

Hence there is no algebraic mechanism by which completing `D_eta` to its Euler main can itself cancel G841's untwisted Mertens channel. Therefore the following strategy remains blocked at exactly the G841 barrier:

1. replace the true centered-semiprime pair by arbitrary scalar/Hilbert coefficients or a positive norm;
2. ask the surviving Möbius pair alone for a uniform fixed `K` power through a generic affine BDH theorem.

Under the uniformity hypotheses made explicit in G841, that generic scalar route would encode the fixed zero-free-strip advance.

This is **not** a proof that the actual G956 packet is impossible. A theorem specialized to

\[
\mu(q)\mu(q+a\Delta)
\beta_K^\circ(b)
\overline{\beta_K^\circ(b+r\Delta)}
\tag{956.24}
\]

could cancel the Mertens channel before positivity and would not be covered by the generic scalar obstruction.

---

## 8. Sharp successor theorem after G956

Fix one compact favorable strict-M1 cell, one sufficiently large adversarial even target `N`, and a fixed `eta>0`. Retain the exact one-count and all still-live physical signs.

A sufficient successor is:

> **M1 positive-local-density four-structure covariance theorem.** There exists a fixed `delta>0` such that
> \[
> \left|
> \sum_X
> \frac{\varphi(C_X)}{C_X}\Omega_X
> \mu(q_X)\mu(q_X+a_X\Delta_X)
> \beta_K^\circ(b_X)
> \overline{\beta_K^\circ(b_X+r_X\Delta_X)}
> \right|
> \ll A R K^{2-\delta+o(1)},
> \tag{956.25}
> \]
> uniformly in the fixed target, with `a_Xb_X-q_Xr_X=N_0`, and with the gain extracted before any positive norm separates the four arithmetic slots.

Any fixed `delta>0` is enough for the G560 bookkeeping after combining with the already available G842/G892 high-shell and G843 collar exponents.

A weaker but still genuinely new milestone would be a theorem proving

\[
\mathcal S_{\rm loc}
\ll A R K^2(\log K)^{-A_0}
\tag{956.26}
\]

for some fixed `A_0>0` while preserving all four structures. G956 does not prove even (956.26).

The non-favorable circle sectors remain a separate restoration gate exactly as in G842/G892.

---

## 9. External-source audit

No external theorem is used positively in any G956 proof.

- The Euler product identity (956.11) is proved algebraically here.
- The divisor-tail estimate (956.14) is elementary.
- The passage to the M1 envelope uses frozen G892/G842 project inputs.
- The zeta/Mertens statement is cited only as the already-proved frozen internal reduction G841, not re-imported from literature.

Therefore there is no external theorem whose corrected/withdrawn status must be relied on for a positive G956 claim.

---

## 10. Finite diagnostics

`outputs/G956/CHECKER.py` verifies finite instances of:

- the exact identity
  \[
  D_\eta(C)=\varphi(C)/C-\sum_{d\mid C,d\ge K^\eta}\mu(d)/d;
  \]
- the elementary tail inequality
  \[
  |E_\eta(C)|\le \tau(C)/K^\eta;
  \]
- `D_eta(C)=1` in sample rough-modulus cases;
- multiplicativity of `phi(C)/C` across coprime factors.

Recorded output:

```text
exact_identity_checks 500
rough_modulus_cases 3
coprime_density_factorization_checks 200
G956_DIAGNOSTICS_PASS
```

These are diagnostics only; the infinite/asymptotic claims are established by the algebra above and frozen project estimates.

---

## 11. Claim ledger

| Claim | G956 status |
|---|---|
| G892 exact small-shell scalar `D_eta(C)` | frozen input |
| `sum_{d|C} mu(d)/d = phi(C)/C` | **PROVED EXACT** |
| `D_eta(C)=phi(C)/C+O(K^{-eta+o(1)})` | **PROVED** on strict fixed-power cells |
| favorable `C=c1 c2`, `(c1,c2)=1` | frozen G842 input |
| Euler main factors as `(phi(c1)/c1)(phi(c2)/c2)` | **PROVED EXACT** |
| divisor-tail component `<< A R K^(2-eta+o(1))` | **PROVED relative to frozen envelope** |
| divisor coefficient alone gives uniform log saving | **NO; exact rough-modulus obstruction** |
| divisor coefficient alone gives uniform fixed K power | **NO; exact rough-modulus obstruction** |
| two Möbius/two centered-semiprime local-density covariance gains fixed K power | **OPEN** |
| same covariance gains a logarithmic factor | **OPEN** |
| generic scalar affine-Möbius fixed-power shortcut | **G841 MERTENS/ZETA BARRIER** |
| true centered four-structure theorem ruled out by G841 | **NO** |
| target averaging used | **NO** |
| sign reused after positivity | **NO** |
| one-count changed | **NO** |
| external theorem used positively | **NO** |
| non-favorable circle sectors restored | **OPEN** |
| M1 closed | **NO / OPEN** |
| Goldbach proved | **NO / OPEN** |

---

## Bottom line

G956 removes a misleading source of apparent oscillation from the G892 survivor.

The truncated primitive-divisor coefficient is not an additional deep Möbius covariance. It equals the positive primitive local density `phi(C)/C` plus a tail that is already smaller by `K^{-eta+o(1)}` pointwise and hence can be deleted legally before positivity.

After that deletion, the hard M1 survivor is even cleaner:

\[
\frac{\varphi(C)}C
\mu(q)\mu(q+a\Delta)
\beta_K^\circ(b)
\overline{\beta_K^\circ(b+r\Delta)},
\qquad ab-qr=N_0,
\]

with the exact one-count/localizers/remaining physical signs attached.

So there is no further divisor-shell trick to seek on the small core. The next theorem must genuinely exploit the joint fixed-target four-structure covariance before positivity. Erasing the centered-semiprime structure and asking generic Möbius BDH for a fixed power returns to G841's Mertens/zeta barrier.

**M1 remains OPEN. Binary Goldbach remains OPEN.**
