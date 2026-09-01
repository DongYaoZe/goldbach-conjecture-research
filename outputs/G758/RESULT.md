# G758 RESULT — hostile source audit of G719/G737 M1 Burgess and product-conductor collar

Date: 2026-09-01
Durable logical session: `s_fffa7d28496c606cac68c113`

## Verdict

**PASS WITH TWO SCOPE/PROVENANCE REPAIRS.** The mathematics underlying the G719/G737 fresh-detector character decomposition, fixed-modulus Burgess exponent arithmetic, low product-conductor collar bound, varying-modulus mismatch, on-shell high-projector equivalence, and inherited primitive-conductor interaction survives hostile reconstruction. No fixed-power estimate for the complete high/nonresonant physical M1 sector is obtained. M1 remains OPEN. Goldbach remains OPEN.

The two repairs are:

1. The statement
   \[
   M_{\le LK^{-\rho}}(L)\ll K^{-\rho}N^{o(1)}
   \]
   is always the safe asymptotic form. Calling it an actual fixed `N^{-\delta}` deletion requires the intended **compact fixed-power strict-M1 cell**
   \[
   K=N^{\kappa+o(1)},\qquad \kappa\ge \kappa_0>0.
   \]
   If `K=N^{o(1)}` were allowed, `N^{o(1)}` could swallow a fixed power of `K`. This is the same scope clarification already hostile-certified in G607 for Route277.
2. G719 and G737 are genuinely frozen/hash-valid. Route277's current synthesis file has the exact provenance hash quoted by G719/G737, but is not filesystem read-only. It should therefore be described as the **hash-validated current hostile-certified Route277 synthesis**, not as a frozen source merely by virtue of the word “certified.” This is provenance wording only; the mathematical input was independently hostile-checked in G606/G607.

Subject to those repairs, the core conclusions of G719/G737 stand.

---

## 1. Source audit: Burgess input

Primary source checked directly:

D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2 (last revised 8 May 2012).

Local primary PDF SHA-256:

`6c97675278fa084b75741481c0e959b5926661a09d977a466afa0d84bd46e22f`.

Local extracted primary text SHA-256:

`fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d`.

The primary introduction states for a non-principal character modulo `q`

\[
S(N;H)\ll_{\varepsilon,r}
H^{1-1/r}q^{(r+1)/(4r^2)+\varepsilon},
\]

uniformly in the interval start, provided either `q` is cube-free or `r<=3`. The current arXiv record still identifies v2 as the current version; it records only minor changes/addition of a reference, not withdrawal or correction.

Because the fresh product modulus `L=[q_1,q_2]` is squarefree on the physical Möbius support, the standard Burgess estimate is source-legal for every nonprincipal product character modulo `L`. In particular, one does **not** need the product character to have near-full primitive conductor merely to invoke this fixed-modulus bound.

**Status:** `literature / source PASS`.

---

## 2. Fixed-modulus Burgess exponent arithmetic

Put

\[
A=N^{1/2-\kappa},\qquad K=N^\kappa,
\qquad L=\frac{q_1q_2}{g}=N^{1+o(1)}g^{-1},
\quad g=(q_1,q_2).
\]

For `r=3`, Burgess gives

\[
A^{-1}|S|\ll A^{-1/3}L^{1/9+o(1)}
=N^{-1/18+\kappa/3+o(1)}g^{-1/9}.
\]

At `\kappa=1/12`, this is

\[
\boxed{N^{-1/36+o(1)}g^{-1/9}}.
\]

For `r=2`, the endpoint is `N^{-1/48+o(1)}g^{-3/16}`. Thus G719/G737 correctly prefer `r=3` at the hostile endpoint.

The principal CRT density is `A/\phi(L)=A L^{-1}N^{o(1)}`. Comparing the `r=3` Burgess error to that density yields

\[
\boxed{N^{35/36+o(1)}g^{-10/9}},
\]

so modewise Burgess followed by triangle reconstruction is vastly too weak to recover the sparse selector.

**Status:** `proved arithmetic / PASS`.

---

## 3. Fresh detector character family and exact conductor mass

For fixed squarefree `q_1,q_2`, let

\[
g=(q_1,q_2),\qquad L=[q_1,q_2].
\]

The character product map

\[
\widehat{(\mathbb Z/q_1\mathbb Z)^*}\times
\widehat{(\mathbb Z/q_2\mathbb Z)^*}
\to
\widehat{(\mathbb Z/L\mathbb Z)^*}
\]

is surjective. At every common prime, one local character is free and the other is forced, so

\[
\boxed{\#\ker=\phi(g)}.
\]

For squarefree `d|L`, the number of characters modulo `L` of exact primitive conductor `d` is

\[
\phi^*(d)=\prod_{p|d}(p-2),
\]

with `\phi^*(1)=1` and the expected zero when an impossible conductor contains `2`. Therefore the exact number of detector pairs with product conductor `d` is

\[
\boxed{\phi(g)\phi^*(d)},
\]

and its normalized detector mass is

\[
\boxed{m_d=\frac{\phi^*(d)}{\phi(L)}}.
\]

The product-principal family consequently has exactly `\phi(g)` pairs and normalized mass `1/\phi(L)`.

An independent G758 finite local-character enumeration checked these identities on sample squarefree pairs including moduli with a factor `2`; no hidden exceptional factor appeared.

**Status:** `proved_lemma / PASS`.

---

## 4. Low product-conductor collar

For `D<=L`,

\[
M_{\le D}(L)
:=\frac1{\phi(L)}\sum_{\substack{d|L\\d\le D}}\phi^*(d).
\]

Using `\phi^*(d)\le d`, at most `\tau(L)` divisors, and

\[
\frac{L}{\phi(L)}\le\tau(L)
\]

for squarefree `L`, one obtains exactly

\[
\boxed{
M_{\le D}(L)\le \frac DL\tau(L)^2.
}
\]

Hence for fixed `\rho>0`,

\[
\boxed{
M_{\le LK^{-\rho}}(L)
\ll K^{-\rho}N^{o(1)}.
}
\]

Because each character factor has modulus at most one, the low projector satisfies the same uniform pointwise bound before any use of Möbius or centered-semiprime cancellation. Multiplication by the maintained coefficient-blind/trivial M1 envelope therefore gives

\[
\boxed{
|\mathcal M_{\rm fresh,low}|
\ll A R K^{2-\rho}N^{o(1)}.
}
\]

No physical sign is reused in this argument.

### Scope repair

This is unconditionally a fixed **`K^{-\rho}`** suppression modulo `N^{o(1)}`. It is a fixed **`N^{-\delta}`** suppression only on compact fixed-power cells `K=N^{\kappa+o(1)}`, `\kappa\ge\kappa_0>0`. G719/G737 are being used in precisely that strict-M1 regime, so the intended application passes; the unrestricted wording should not be exported to subpower `K`.

**Status:** `proved component deletion / PASS WITH SCOPE REPAIR`.

---

## 5. Varying-modulus mismatch

The physical affine geometry contains

\[
\boxed{q_2-q_1=a_0\Delta}.
\]

A Burgess character is attached to a fixed modulus. If `q_1,q_2` are frozen, then admissible physical `a_0` satisfy

\[
a_0\mid(q_2-q_1),
\]

so there are at most

\[
\boxed{\tau(|q_2-q_1|)=N^{o(1)}}
\]

physical `a_0` values, not a consecutive interval of length `A`.

Conversely, if `a_0` runs over the physical length-`A` affine family, then `q_1,q_2`, `L`, and the detector character vary with `a_0`. Heath-Brown's standard Burgess theorem is a fixed-character/fixed-modulus interval theorem and does not attach to that family. His mean-value theorem still fixes one primitive character/modulus while varying separated interval starts, so it also does not repair this mismatch.

Grouping by a fixed near-full product character cannot restore an `A`-long fibre: an inducing modulus has only a subpower cofactor in that scenario; squarefree factorizations and then physical `a_0` divisors contribute only `N^{o(1)}` states.

**Status:** `proved source-interface obstruction / PASS`.

---

## 6. Exact high-projector equivalence

On the exact physical support,

\[
x_i=a_0b_i\overline{N_0}\equiv1\pmod{q_i}.
\]

Therefore every fresh detector character factor is literally one. For any subset `S` of detector pairs, its normalized projector equals the normalized cardinality of `S` coefficientwise on every physical state.

For the low-conductor collar,

\[
\boxed{
\mathcal P_{\le D}|_{\rm phys}=M_{\le D}(L),
\qquad
\mathcal P_{>D}|_{\rm phys}=1-M_{\le D}(L).
}
\]

Taking `D=LK^{-\rho}` gives

\[
\boxed{
\mathcal P_{>LK^{-\rho}}|_{\rm phys}
=1+O(K^{-\rho}N^{o(1)}).
}
\]

Thus the fully restored high projector is not a lower-dimensional physical subset. It is coefficientwise almost the original selector. Consequently

\[
\mathcal M_{\rm hard}-\mathcal M_{\rm high}
=\mathcal M_{\rm fresh,low}
\]

and any fixed-power theorem for `\mathcal M_high` would already imply the corresponding fixed-power theorem for the original hard M1 packet up to the independently deleted collar.

This identity is exact and does not rely on Burgess.

**Status:** `proved_lemma / PASS`.

---

## 7. Interaction with inherited primitive-conductor partitions

The inherited primitive characters from the determinant-top conductor partition are distinct from the fresh congruence-detector characters and must not be silently reused after a positive scalarization.

Let their near-full squarefree primitive conductors be `d_1,d_2`, and put `h=(d_1,d_2)`. At every prime exclusive to one conductor, the product character remains nonprincipal locally. Cancellation can occur only at common primes. Hence

\[
\operatorname{cond}(\psi_1\overline{\psi_2})
\ge \frac{[d_1,d_2]}h
=\boxed{\frac{d_1d_2}{h^2}}.
\]

G758 independently enumerated thousands of primitive local-character states and verified this floor exactly.

On the determinant-top collar `d_i=QK^{-o(1)}`. Therefore

\[
\operatorname{cond}(\psi_1\overline{\psi_2})
\le NK^{-\rho}
\]

forces

\[
\boxed{h\ge K^{\rho/2-o(1)}}.
\]

The hash-validated hostile-certified Route277/G606/G607 graph estimate deletes `h\ge K^\gamma` for fixed `0<\gamma<\rho/2` on compact fixed-power cells. A principal inherited product would require no exclusive prime and hence essentially identical near-full conductors; that lies in the high-overlap sector and is absent from the live low-gcd off-diagonal core.

### Non-reuse rule

The inherited deletion and fresh low-projector deletion may be imposed sequentially/combined by component decomposition, but their savings must **not** be multiplied without a separate argument. The inherited primitive characters were already consumed in the positive conductor partition; reopening them as a Burgess family would require returning to the pre-scalarization expression. G719/G737 respect this restriction.

**Status:** `proved conductor geometry + hostile-certified component deletion / PASS`.

---

## 8. Provenance status

Verified current SHA-256 values:

- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G758.md`: `f28cb95855c3b82ddedc75147dc9b1e71cd9ba3301d59517ad142642aa735a51`;
- frozen G710 RESULT: `9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b`;
- frozen hostile G719 RESULT: `e1c154fffc1db0e092a47ade0c7decbc313bbe8db1cf61c8d2cf3b47518d8d6d`;
- frozen G737 RESULT: `9a7fa05cca7ea971cafcff53fc16ec3649e30641cc56d4b29b031c582694777c`;
- current Route277 synthesis: `414786ea68f74155bcb7e24ec88a52181aa80c62cf22a4fdf6df5146d669dc44`;
- Heath-Brown primary PDF: `6c97675278fa084b75741481c0e959b5926661a09d977a466afa0d84bd46e22f`;
- Heath-Brown cached primary text: `fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d`.

Filesystem audit: G710/G719/G737 RESULT files are read-only and their stored hashes match. Route277's synthesis hash matches the provenance quoted by G719/G737 but the synthesis file itself is not read-only; treat it as hash-validated current certified synthesis, not frozen immutable evidence.

---

## 9. Final claim table

| Claim | G758 hostile verdict |
|---|---|
| Heath-Brown standard Burgess statement used in G719/G737 | **PASS / primary-source correct** |
| applicability to nonprincipal character modulo squarefree `L` | **PASS** |
| formal `r=3` endpoint gain `N^{-1/36}g^{-1/9}` | **PASS** |
| selector reconstruction gap `N^{35/36}g^{-10/9}` | **PASS** |
| fresh product-map kernel `phi(g)` | **PASS / exact** |
| conductor-`d` pair count `phi(g)phi^*(d)` | **PASS / exact** |
| principal mass `1/phi(L)` | **PASS / exact** |
| collar mass `M(D)<=D/L tau(L)^2` | **PASS / exact** |
| `M(LK^-rho)<<K^-rho N^o` | **PASS** |
| interpret collar as `N^-delta` without lower fixed-power bound on `K` | **REPAIR / not uniform** |
| low fresh collar deletion at maintained trivial envelope | **PASS** |
| fixed physical modulus gives an `A`-long Burgess interval | **REFUTED** |
| varying physical `a0` remains within fixed-modulus Burgess | **REFUTED** |
| on-shell high projector is `1-M_low(L)` | **PASS / exact** |
| fully restored high projector is a smaller physical sector | **REFUTED** |
| inherited product conductor `>=d1 d2/h^2` | **PASS / exact** |
| inherited fixed-power deficit forces high shared conductor | **PASS** |
| Route277 deletion usable on compact fixed-power cells | **PASS / hostile-certified ancestry** |
| fresh and inherited character savings may be multiplied automatically | **NO / forbidden without new argument** |
| complete high/nonresonant physical M1 fixed-power deletion | **OPEN** |
| M1 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 10. Bottom line

G758 finds no hidden character-family loss and no source error that rescues or destroys the G719/G737 picture. The low product-conductor modes are genuinely cheap. The high fresh projector is genuinely almost the original selector on physical support. Classical Burgess has genuine fixed-modulus power room but no source-legal fixed-character interval inside the actual affine M1 packet.

The remaining theorem is still a new high-conductor **varying-modulus, pre-flatness covariance estimate** retaining both physical delta/common-quotient constraints, both centered semiprime structures, and the physical Möbius signs until positivity legally erases them.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]
