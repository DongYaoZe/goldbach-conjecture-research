# G737 RESULT — exact resonant-mode mass and the high-conductor Burgess projector no-free-lunch theorem

Date: 2026-09-01
Durable child: `goldbach-g737-260831`
Logical session: `s_f68fe59f7c12487198610544`

## Verdict

**EXACT CHARACTER/CONDUCTOR MODE DECOMPOSITION + FIXED-POWER DELETION OF EVERY FIXED LOW-PRODUCT-CONDUCTOR COLLAR + EXACT HIGH-PROJECTOR EQUIVALENCE. THE REQUESTED COMPLETE-PHYSICAL NONRESONANT BURGESS DELETION IS NOT PROVED: AFTER FAMILY RESTORATION THE HIGH-CONDUCTOR PROJECTOR IS `1-o(1)` OF THE ORIGINAL HARD SELECTOR, AND CLASSICAL BURGESS HAS NO FIXED-CHARACTER PHYSICAL INTERVAL ON WHICH TO ACT. M1 remains OPEN. Goldbach remains OPEN.**

G737 starts from frozen G710 but uses frozen hostile audit G719 as the controlling repair. The useful conclusion is sharper than the original “resonant versus nonresonant” slogan.

For one fresh double multiplicative detector at fixed squarefree physical moduli `q1,q2`, put

\[
g=(q_1,q_2),\qquad L=[q_1,q_2].
\]

After absorbing any covariance conjugation into the second character, the product map from detector pairs `(chi1,chi2)` to the product character `psi=chi1 chi2 (mod L)` is surjective with kernel size `phi(g)`. If `phi^*(d)` denotes the number of primitive characters of squarefree conductor `d`, then the number of detector pairs with true product conductor exactly `d|L` is

\[
\boxed{\phi(g)\phi^*(d)}.
\tag{737.1}
\]

Hence the exact normalized product-conductor mass is

\[
\boxed{
m_d=\frac{\phi^*(d)}{\phi(L)}.
}
\tag{737.2}
\]

The genuine Burgess resonance is only the product-principal mode `d=1`. It has physical detector dimension `phi(g)` and normalized mass

\[
\boxed{m_1=\frac1{\phi(L)}}.
\tag{737.3}
\]

For any `D<=L`, define the low-product-conductor collar mass

\[
M_{\le D}(L)
:=\frac1{\phi(L)}
\sum_{\substack{d|L\\d\le D}}\phi^*(d).
\tag{737.4}
\]

Then

\[
\boxed{
M_{\le D}(L)\le \frac DL\tau(L)^2.
}
\tag{737.5}
\]

Therefore for every fixed `rho>0`, choosing

\[
D=LK^{-\rho}
\]

gives uniformly

\[
\boxed{
M_{\le LK^{-\rho}}(L)
\ll K^{-\rho}N^{o(1)}.
}
\tag{737.6}
\]

This is a genuine fixed-power deletion after complete physical-family restoration: the low fresh-detector sector contributes at most

\[
\boxed{
\mathcal M_{\rm fresh,low}
\ll A R K^{2-\rho}N^{o(1)}
}
\tag{737.7}
\]

against the maintained coefficient-blind M1 envelope `A R K^2 N^{o(1)}`. No Möbius or centered-semiprime sign is reused in proving (737.7); it is an absolute normalized character-mass deletion.

The main new G737 point is that the complementary “Burgess-nonresonant” projector is **not** a smaller physical sector. On the exact physical congruence support define

\[
x_i=a_0b_i\overline{N_0}\pmod{q_i}.
\]

The physical delta equation implies `x_i=1`. Hence every detector character is literally `1`, and the low/high conductor projectors satisfy exactly

\[
\boxed{
\mathcal P_{\le D}|_{\rm phys}=M_{\le D}(L),
\qquad
\mathcal P_{>D}|_{\rm phys}=1-M_{\le D}(L).
}
\tag{737.8}
\]

With `D=LK^{-rho}` this gives

\[
\boxed{
\mathcal P_{>LK^{-\rho}}|_{\rm phys}
=1+O(K^{-\rho}N^{o(1)}).
}
\tag{737.9}
\]

Thus, if `M_hard` is the hostile-certified hard signed M1 packet and `M_high` is obtained by inserting the complete restored high-product-conductor projector, then

\[
\boxed{
\mathcal M_{\rm hard}-\mathcal M_{\rm high}
=\mathcal M_{\rm fresh,low},
}
\tag{737.10}
\]

and consequently

\[
\boxed{
|\mathcal M_{\rm hard}-\mathcal M_{\rm high}|
\ll A R K^{2-\rho}N^{o(1)}.
}
\tag{737.11}
\]

Therefore a fixed-power theorem for the **fully restored** high/nonresonant sector would already be a fixed-power theorem for the original hard M1 packet, up to the independently deleted collar. More precisely, if for some fixed `delta>0`

\[
|\mathcal M_{\rm high}|
\ll A R K^{2-\delta}N^{o(1)},
\]

then

\[
|\mathcal M_{\rm hard}|
\ll A R K^{2-\min(\delta,\rho)}N^{o(1)}.
\tag{737.12}
\]

So the nonresonant problem does not become easier merely by deleting the resonant character mass. This is an exact no-free-lunch/equivalence lemma, not a statement that no future varying-modulus theorem can succeed.

A second, distinct resonance already present in the inherited primitive-character partition is also lower-dimensional. If the two near-full primitive conductors are `d1,d2`, `h=(d1,d2)`, then the true product conductor satisfies

\[
\boxed{
\operatorname{cond}(\psi_1\overline{\psi_2})
\ge \frac{d_1d_2}{h^2}.
}
\tag{737.13}
\]

Since `d_i=QK^{-o(1)}` on the determinant-top packet, a fixed-power inherited product-conductor deficit

\[
\operatorname{cond}(\psi_1\overline{\psi_2})
\le N K^{-\rho}
\]

forces

\[
\boxed{h\ge K^{\rho/2-o(1)}.}
\tag{737.14}
\]

Choosing any fixed `gamma<rho/2`, hostile-certified Route277 deletes this sector by

\[
\boxed{
\ll A R K^{2-\gamma+o(1)}.
}
\tag{737.15}
\]

Thus both meaningful notions of character resonance are lower-dimensional:

1. the **fresh detector** principal/low-conductor modes are small by normalized character mass;
2. the **inherited primitive-character** low-product-conductor modes force high shared conductor and are already Route277-deletable.

The live wall is the high-conductor varying-modulus affine covariance, not resonance.

Finally, Heath-Brown's primary Burgess theorem does give real fixed-power room in the hypothetical fixed-modulus interval model. For every nonprincipal character modulo the squarefree product modulus `L`, and `r=3`,

\[
\sum_{n\in I}\psi(n)
\ll |I|^{2/3}L^{1/9+\varepsilon}.
\tag{737.16}
\]

With `|I|=A=N^{1/2-\kappa}`, `K=N^\kappa`, `\kappa\le1/12`, the formal endpoint relative saving is

\[
\boxed{N^{-1/36+o(1)}g^{-1/9}.}
\tag{737.17}
\]

The normalized character family count does not destroy this exponent. But the actual affine M1 geometry has

\[
\boxed{q_2-q_1=a_0\Delta.}
\tag{737.18}
\]

Freezing `q1,q2` and hence the detector character leaves only divisor-many physical `a0` states,

\[
\#\{a_0\}\le\tau(|q_2-q_1|)=N^{o(1)},
\tag{737.19}
\]

not an interval of length `A`. Letting `a0` vary through its physical interval makes `q1,q2,L` and the detector character vary with it. Heath-Brown's theorem is a fixed-modulus/fixed-character theorem and does not imply a bound for this varying-modulus affine family. Grouping by a fixed near-full product character still leaves only `N^{o(1)}` physical `a0` states, as proved in G719.

Therefore G737 does **not** claim the requested fixed-power deletion of the complete high/nonresonant physical sector. Such a theorem would already solve the present hard M1 covariance up to the fixed-power resonant deletions above.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Certified starting packet and the controlling hostile repair

The hard strict-M1 packet has fixed-power scales

\[
Q=N^{1/2},\qquad A=Q/K,
\qquad R=QK^{-o(1)},
\qquad K=N^\kappa,\quad \kappa<1/12,
\tag{737.20}
\]

and maintained trivial centered mean-square envelope

\[
\boxed{A R K^2N^{o(1)}}.
\tag{737.21}
\]

Hostile-certified Routes277/289/304/343 permit the live packet to impose large row separation, low shared physical/conductor gcd, huge lcm, full cross-unit conditions, no shared semiprime prime, the exact common-one-count selector, and low determinant-excess valuation.

Frozen G710 introduced the pre-determinant two-circle/mixed-character idea and a formal Burgess saving. Frozen hostile G719 then made two indispensable repairs:

- a fixed detector modulus/character does not coexist with an `A`-long physical `a0` interval;
- low product-conductor detector modes are nevertheless exactly countable and fixed-power small in normalized character mass.

G737 accepts those repairs and pushes the second point through complete physical restoration via (737.8)--(737.12).

---

## 2. Exact fresh-detector character dimension

On the unit face, multiplicative detection of the divisibility part of the two physical deltas is

\[
1_{a_0b_i\equiv N_0\ (q_i)}
=
\frac1{\phi(q_i)}
\sum_{\chi_i\bmod q_i}
\chi_i(a_0b_i\overline{N_0}).
\tag{737.22}
\]

The full physical equation is stronger because it also fixes the common quotient; G737 never drops that one-count condition.

Write

\[
q_1=gm_1,\qquad q_2=gm_2,
\]

with `g,m1,m2` pairwise coprime. The product map on character groups is surjective onto characters modulo `L=[q1,q2]`. A prescribed product character has exactly `phi(g)` preimages, because the character on the common factor may be chosen freely in the first slot and then is forced in the second.

For squarefree `d`,

\[
\phi^*(d)=\prod_{p|d}(p-2)
\tag{737.23}
\]

counts primitive characters of exact conductor `d` (with the expected zero if an impossible squarefree conductor contains `2`). This proves (737.1).

Thus at fixed physical `(q1,q2)`:

- total detector-pair dimension is `phi(q1)phi(q2)=phi(g)phi(L)`;
- exact conductor-`d` dimension is `phi(g)phi^*(d)`;
- exact normalized conductor-`d` mass is `phi^*(d)/phi(L)`.

**Classification:** `proved_lemma`.

---

## 3. Fresh resonance and low-conductor collar

The product-principal mode is `d=1`, so its pair dimension is `phi(g)` and its normalized mass is `1/phi(L)`. This is the only actual exception to the nonprincipal hypothesis of Burgess. A nonprincipal character of small true conductor is not a Burgess resonance; if reduced to its primitive conductor, its modulus factor only becomes easier.

For the broader low-conductor collar, use `phi^*(d)<=d` and at most `tau(L)` divisors:

\[
\sum_{\substack{d|L\\d\le D}}\phi^*(d)
\le D\tau(L).
\]

For squarefree `L`,

\[
\frac{L}{\phi(L)}
=\prod_{p|L}\frac p{p-1}
\le 2^{\omega(L)}=\tau(L).
\]

Dividing gives (737.5). Since all physical moduli are polynomially bounded in `N`, `tau(L)=N^{o(1)}`.

The normalized low projector has absolute value at most its normalized number of terms, so before taking any advantage of physical signs,

\[
|\mathcal P_{\le D}|
\le M_{\le D}(L).
\tag{737.24}
\]

Multiplying this uniform bound by the complete coefficient-blind physical envelope and restoring all `(a,c,k,j1,j2)` / gcd / common-quotient families proves (737.7). This is why the fixed-power deletion survives complete family restoration without a hidden character-count loss.

**Classification:** `proved component deletion`.

---

## 4. New exact high-projector equivalence after physical restoration

This is the main G737 addition to G719.

On the exact physical support the two congruences in (737.22) hold. Therefore every character factor in every detector pair equals one. For any subset `S` of detector pairs,

\[
\frac1{\phi(q_1)\phi(q_2)}
\sum_{(\chi_1,\chi_2)\in S}
\chi_1(x_1)\chi_2(x_2)
=
\frac{|S|}{\phi(q_1)\phi(q_2)}.
\tag{737.25}
\]

Taking `S` to be the conductor collar gives the first identity in (737.8). The complement gives the second.

This point is stronger than saying that “the high sector reassembles the selector” heuristically: coefficientwise on every physical state,

\[
\mathcal P_{>LK^{-\rho}}
=1-M_{\le LK^{-\rho}}(L).
\]

The scalar depends on the physical modulus pair through `L`, but the uniform estimate (737.6) is enough after all families are restored. Hence (737.10)--(737.12).

**Consequence.** There is no logical route of the form

> delete a small resonant character family, then use ordinary fixed-character Burgess on the high family, then restore the physical deltas.

After restoration, the high family is almost the original selector. Before restoration, the modulus varies with the physical short parameter and fixed-character Burgess no longer attaches.

This does not exclude a genuinely new varying-modulus/vector-valued Burgess theorem.

**Classification:** `proved_lemma / no-free-lunch equivalence`.

---

## 5. Formal Burgess gain and why it remains nonphysical

Primary source: D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2.

The source states for a nonprincipal character modulo `q`

\[
S(N;H)
\ll_{r,\varepsilon}
H^{1-1/r}q^{(r+1)/(4r^2)+\varepsilon},
\tag{737.26}
\]

uniformly in the interval start, provided `q` is cube-free or `r<=3`. Since the detector modulus `L` is squarefree, the formal estimate applies to every nonprincipal product character modulo `L`.

At fixed `(q1,q2)`, normalized summation over all detector characters does not incur an extra polynomial family count: the normalized total character mass is one. Thus the source-side fixed-modulus exponent arithmetic from G719 is correct.

For `r=3`, `A=N^{1/2-kappa}` and `L=N^{1+o(1)}/g`,

\[
A^{-1}|S|
\ll N^{-1/18+\kappa/3+o(1)}g^{-1/9},
\]

giving (737.17) at `kappa=1/12`.

But a physical modulus pair satisfies (737.18). Freezing it makes the `a0` support divisor-sparse; varying `a0` varies the modulus and character. Heath-Brown's mean-value theorem in the same source still holds for one fixed primitive character/modulus with separated interval starts, so it does not repair this attachment mismatch.

Thus (737.17) is a **formal fixed-modulus comparison**, not a physical G737 component theorem.

**Classification:** `literature-dependent formal estimate + refuted direct physical attachment`.

---

## 6. Inherited primitive-character resonance: conductor descent lands in Route277

The fresh detector characters above are auxiliary. The M1 ancestry also contains an earlier primitive-character conductor partition; those characters must not be silently reused after a positive scalarization step.

Nevertheless their resonance geometry can be classified structurally. Let their squarefree primitive conductors be `d1,d2`, and let `h=(d1,d2)`. Every prime exclusive to one conductor must remain in the product conductor. At a common prime cancellation may occur, so if `c|h` is the product of locally cancelled common primes,

\[
\operatorname{cond}(\psi_1\overline{\psi_2})
=\frac{[d_1,d_2]}{c}
\ge \frac{[d_1,d_2]}h
=\frac{d_1d_2}{h^2}.
\]

This proves (737.13). On the top collar `d_i=QK^{-o(1)}`, so (737.14) follows from any fixed-power product-conductor deficit.

Route277 already gives

\[
|\mathcal M_{h\ge K^\gamma}|
\ll A R K^{2-\gamma+o(1)}
\]

for every fixed positive `gamma`. Hence choose `gamma<rho/2` to obtain (737.15).

A principal inherited product would require essentially identical near-full conductors and local inverse characters. The hostile-certified live off-diagonal low-overlap packet has no such state.

**Classification:** `proved conductor geometry + hostile-certified component deletion`.

---

## 7. What survives after both resonant cleanups

After choosing fixed `rho>0` and a compatible Route277 overlap threshold, the surviving character-side hard core may impose simultaneously:

1. fresh product conductor
   \[
   \operatorname{cond}(\chi_1\chi_2)>LK^{-\rho};
   \]
2. inherited primitive-product conductor not suffering a fixed-power deficit;
3. low shared physical/conductor gcd and huge lcm;
4. large row separation `|Delta|=K^{1-o(1)}`;
5. full own/cross unit conditions and no shared semiprime prime;
6. the exact two physical deltas/common quotient or equivalently the exact common-one-count determinant selector;
7. both centered semiprime structures and both exterior Möbius signs until any positive norm legitimately erases them.

This survivor is **not** of small character mass: by (737.9) its fresh high-conductor character mass is `1-K^{-rho+o(1)}` on shell. Its remaining difficulty is geometric: the conductor and character vary with the affine physical parameter.

Therefore the useful dimensional reduction supplied by G737 is confined to the resonant/low-conductor sectors. The nonresonant survivor remains full-dimensional at the physical selector level.

---

## 8. Sharp successor theorem

A sufficient new theorem must act before character flatness and survive varying-modulus restoration. Schematically, after deleting the fixed low-conductor collars, it would prove for some fixed `delta>0`

\[
\boxed{
|\mathfrak F_{\rm var-high}|
\ll A R K^{2-\delta}N^{o(1)},
}
\tag{737.27}
\]

where:

- `q_i=q_0+a_0j_i` and therefore the squarefree detector modulus varies with `a0`;
- the two physical delta/common-quotient constraints remain coupled;
- the two centered semiprime coefficients and two Möbius signs are still present before positivity;
- the estimate is uniform for the high product-conductor projector.

By Section 4, a theorem stated only after complete physical restoration is essentially the original M1 theorem. To gain something from the character transform, the new input must exploit cross-modulus covariance **before** the character detector becomes coefficientwise flat.

No such theorem is imported by G737.

Status: **OPEN**.

---

## 9. Exact diagnostics

`outputs/G737/check_g737.py` is diagnostic only. It independently finite-checks:

- the product-character map and exact conductor counts `phi(g)phi^*(d)`;
- principal-product normalized mass `1/phi(L)`;
- exact on-shell low/high projector mass decomposition;
- the bound `M(D)<=(D/L)tau(L)^2` on sample squarefree moduli;
- the inherited product-conductor floor `cond >= d1 d2/h^2` on 4,605 abstract primitive local-character states;
- formal Burgess endpoint exponents `r=2:-1/48`, `r=3:-1/36`.

Final checker output:

```text
fresh q1=15 q2=21 g=3 L=105 kernel=2 principal_mass=0.0208333333333 PASS
fresh q1=35 q2=55 g=5 L=385 kernel=4 principal_mass=0.00416666666667 PASS
fresh q1=33 q2=65 g=1 L=2145 kernel=1 principal_mass=0.00104166666667 PASS
fresh q1=77 q2=91 g=7 L=1001 kernel=6 principal_mass=0.00138888888889 PASS
inherited d1=15 d2=21 h=3 floor=35 PASS
inherited d1=35 d2=55 h=5 floor=77 PASS
inherited d1=35 d2=65 h=5 floor=91 PASS
inherited d1=55 d2=77 h=11 floor=35 PASS
inherited d1=77 d2=91 h=7 floor=143 PASS
inherited_product_conductor_states=4605
burgess_formal_endpoint_r2=-1/48 r3=-1/36 PASS
ALL_G737_DIAGNOSTICS_PASSED
```

No finite computation is used to prove an infinite Goldbach statement.

---

## 10. Claim classification

| Claim | G737 status |
|---|---|
| frozen G710 Burgess near-miss | **input, superseded in physical interpretation by frozen hostile G719** |
| G719 product-character family count / varying-modulus repair | **frozen hostile input, independently finite-rechecked where algebraic** |
| fresh product-map kernel `phi(g)` | **proved_lemma** |
| exact conductor-`d` detector dimension `phi(g)phi^*(d)` | **proved_lemma** |
| product-principal resonance normalized mass `1/phi(L)` | **proved_lemma** |
| low fresh product-conductor collar `<=LK^-rho` | **fixed-power component deletion** |
| low-collar deletion survives complete physical family restoration | **proved_lemma** |
| on-shell high projector equals `1-M_low(L)` | **proved_lemma / exact** |
| fully restored high sector is lower-dimensional | **NO; refuted by exact projector identity** |
| fixed-power fully restored high-sector theorem would imply hard-M1 fixed-power theorem | **proved_lemma** |
| Heath-Brown Burgess formula for squarefree detector modulus | **primary-source literature input** |
| formal fixed-modulus endpoint relative gain `N^-1/36 g^-1/9` | **proved from primary source under the formal fixed-modulus model** |
| actual M1 has an `A`-long fixed-character interval | **NO / frozen hostile G719 repair** |
| classical Burgess proves the complete physical nonresonant deletion | **NO** |
| inherited product-conductor deficit forces high shared conductor | **proved_lemma** |
| inherited resonant deficit sector | **Route277-deletable fixed-power component** |
| high-conductor varying-modulus four-structure covariance | **OPEN** |
| whole M1 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 11. Provenance

Project/source hashes:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G737.md`: `d04647f6751dc7e3c1d5506db63dcb8d333c3d4e925f870e14e76c5f5839fa5f`;
- frozen G710 RESULT: `9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b`;
- frozen hostile G719 RESULT: `e1c154fffc1db0e092a47ade0c7decbc313bbe8db1cf61c8d2cf3b47518d8d6d`;
- Route277: `414786ea68f74155bcb7e24ec88a52181aa80c62cf22a4fdf6df5146d669dc44`;
- Route289: `683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0`;
- Route304: `259ae83e07899314348ece0758307275c51669242186b0e4c7f0b03a61bf80c8`;
- Route343: `ca9e5738d378b4a60dce2b242b983be0ed6d679cd74bf85a631e722d0381a4a6`;
- candidate Route364: `d600da7dc1186122b1cf07bd56e724a4e79a3f5251860b044384c5ec5c8830da` (planning/candidate status only);
- strict-M1 G563 context: `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`;
- G737 checker: `f45b13c59f9816d828a16682270d9188f630c0226baf9a87b1c30cffd81e7804`.

Primary positive source read directly:

- D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2, cached primary text SHA-256 `fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d`.

No-match comparison only: Kaisa Matomäki and Joni Teräväinen, *Products of Primes in Arithmetic Progressions*, arXiv:2301.07679v3, cached primary text SHA-256 `c954a2a6243e3f25e20c601c09cd17e73ed481edfdb54b0e6acc52d769f6676f`. Its representation/dense-model results are not used positively. No withdrawn/corrected theorem is used positively. No target averaging is used. No Lean/lake. No push.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]
