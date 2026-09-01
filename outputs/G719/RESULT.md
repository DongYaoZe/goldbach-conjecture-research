# G719 RESULT — hostile source audit of the M1 two-circle/Burgess near-miss

Date: 2026-08-31
Durable child: `goldbach-g719-260831`
Logical session: `s_cc827b5690def20b48e96452`

## Verdict

**HOSTILE REPAIR. THE TWO-CIRCLE ALGEBRA SURVIVES; THE BURGESS EXPONENT ARITHMETIC IS SOURCE-CORRECT AS A FIXED-MODULUS FORMAL CALCULATION; THE CLAIMED PHYSICAL `a0`-BURGESS MODE DOES NOT ACTUALLY OCCUR ON THE AFFINE M1 PACKET. LOW PRODUCT-CONDUCTOR/PRINCIPAL CHARACTER MODES ARE LOWER-DIMENSIONAL AND CAN BE DELETED AS A NORMALIZED CHARACTER-MASS SECTOR, BUT THE HIGH-CONDUCTOR COMPLEMENT STILL REASSEMBLES THE HARD PHYSICAL SELECTOR. NO `K^{-delta}` M1 CLOSURE. Goldbach remains OPEN.**

G719 audits frozen G710 and candidate Route364 against the hostile-certified M1 geometry and D. R. Heath-Brown's primary Burgess source.

The main conclusions are:

1. G710's two physical delta equations are exact, but they should be understood on an **ambient pre-physical sum** in which `b_1,b_2,r_0` are not already parameterized by a common `k`. On that ambient sum,
   \[
   E_i=a_0b_i-q_i r_0-N_0=0\qquad(i=1,2)
   \]
   are exactly equivalent to the original common-`k` one-count line.
2. The determinant is exactly the remaining delta after the difference circle is collapsed. If `Delta=j_2-j_1`, then on `E_1-E_2=0`,
   \[
   \boxed{q_2b_1-q_1b_2-N_0\Delta=\Delta E_1.}
   \]
   Thus a determinant detector inserted **before** `E_1=0` is not tautological; it is merely another detector for the still-live second delta. G710's broad one-frequency no-go wording needs this repair.
3. The exact tautology threshold is equation-specific. Once `E_i=0` is already imposed,
   \[
   a_0b_i\equiv N_0\pmod{q_i},
   \]
   so every additive or multiplicative detector of that same congruence is termwise `1`. If only the other/difference delta is imposed, a detector for the remaining equation can still be nontrivial.
4. For a fresh simultaneous multiplicative detector at fixed squarefree `q_1,q_2`, let
   \[
   g=(q_1,q_2),\qquad L=[q_1,q_2].
   \]
   The product map from character pairs modulo `q_1,q_2` onto characters modulo `L` is surjective with exact kernel size `phi(g)`. If `phi^*(d)` denotes the number of primitive characters of squarefree conductor `d`, then the number of detector pairs whose product character has true conductor exactly `d|L` is
   \[
   \boxed{\phi(g)\phi^*(d).}
   \]
   Hence all character/conductor family counts are explicit; no hidden `phi(q_1)phi(q_2)` loss occurs after the normalized detector is restored.
5. The exact product-principal resonant family has `phi(g)` pairs, normalized mass
   \[
   \boxed{\frac1{\phi(L)}}.
   \]
   More generally, for any fixed `rho>0`, the product-conductor collar
   \[
   d\le L K^{-\rho}
   \]
   has total normalized character mass
   \[
   \boxed{\ll K^{-\rho}N^{o(1)}.}
   \]
   Therefore this low-conductor/resonant **character-mode sector is independently deletable** from the maintained trivial M1 envelope. It is not the hard part.
6. Heath-Brown's primary source is actually stronger than G710 needed for the formal nonresonant calculation. For a nonprincipal character modulo squarefree `L`, Burgess applies directly with modulus `L`; one does not need to assume that the true primitive conductor is near-full. With
   \[
   A=N^{1/2-\kappa},\qquad K=N^\kappa,\qquad \kappa\le1/12,
   \]
   the normalized fixed-modulus error for `r=3` is
   \[
   \boxed{A^{-1}|S|\ll N^{-1/18+\kappa/3+o(1)}g^{-1/9}
   \le N^{-1/36+o(1)}g^{-1/9}.}
   \]
   The normalized character count costs no extra power.
7. The formal Burgess gain still cannot reconstruct the sparse two-congruence selector by triangle inequality. The principal CRT density is `A/phi(L)`, so at the endpoint the nonprincipal Burgess error is larger by
   \[
   \boxed{N^{35/36+o(1)}g^{-10/9}}
   \]
   (equal to G710's `N^{35/36+o(1)}` when `g=K^{o(1)}`).
8. More importantly, the physical affine packet does **not** contain an `A`-long interval for any fixed detector character/modulus. The exact row relation is
   \[
   \boxed{q_2-q_1=a_0\Delta.}
   \]
   Once `q_1,q_2` and their detector characters are fixed, the admissible `a_0` values are divisor pairs of the fixed integer `q_2-q_1`; there are only
   \[
   \boxed{\tau(|q_2-q_1|)=N^{o(1)}}
   \]
   possibilities, not an interval of length `A`. If instead `a_0` varies through its physical interval, the moduli and hence the characters vary with it. Heath-Brown's theorem is a fixed-character/fixed-modulus interval theorem and does not cover that varying-modulus sparse family.
9. The same obstruction survives grouping by a fixed near-full primitive product character. Under G710's own near-full-conductor hypothesis, the number of inducing lifts and factorizations of the product modulus is only `N^{o(1)}`, and each fixed modulus pair again leaves divisor-many `a_0`. Thus a fixed product character sees only `N^{o(1)}` physical `a_0` states, not the Burgess interval.
10. The inherited Route248/277 primitive-character resonance is also lower-dimensional. If the two near-full primitive conductors are `d_1,d_2` and `h=(d_1,d_2)`, the true conductor of their product satisfies
    \[
    C\ge \frac{d_1d_2}{h^2}.
    \]
    Hence a fixed-power conductor deficit forces a fixed-power shared-conductor gcd and falls into Route277's already-certified high-overlap deletion. A principal product would force essentially the same near-full conductor on both rows and is absent on the live off-diagonal core.

The correct conclusion is therefore sharper than Route364 but still negative for M1:

- **the low-conductor resonant character modes are not the obstruction;**
- **the formal nonprincipal Burgess exponent is real;**
- **the physical packet has no source-legal fixed-character `a_0` interval on which to spend it.**

A successor would need a genuinely varying-modulus/affine-divisor Burgess or vector-valued character covariance theorem that keeps the two physical deltas, both centered semiprime structures, both Möbius signs, and the common one-count quotient before positivity.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Certified starting packet and source status

G719 uses the hostile-certified M1 ancestry:

\[
Q=N^{1/2},\qquad A=Q/K,
\qquad R=QK^{-o(1)},
\qquad K_R=K^{1-o(1)},
\]
with maintained trivial centered scale
\[
\boxed{A R K^2N^{o(1)}}.
\]

Routes248/277/289/304/343 permit the hard packet to impose:

- near-full inherited primitive conductors `d_i=q_iK^{-o(1)}`;
- low shared physical/conductor gcd and huge lcm;
- large row separation `|Delta|=K^{1-o(1)}`;
- own/cross unit conditions;
- no shared physical semiprime prime;
- the exact common-`k`/common-`u` one-count selector;
- deletion of high determinant excess valuations;
- all true centered semiprime and exterior Möbius signs retained until a positive norm actually erases them.

Frozen G710 RESULT was independently hash-checked before use:

`9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b`.

Route364 is still a **candidate** synthesis, not a hostile-certified theorem.

---

## 2. Correct ambient meaning of the two physical delta constraints

On one primitive affine fibre write
\[
q_j=q_0+a_0j,\qquad B_j=B_0+c_0j,
\qquad a_0B_0-q_0c_0=N_0.
\]
Then for every row
\[
\boxed{a_0B_j-q_jc_0=N_0.}
\]

Fix two rows `j_1,j_2`, put
\[
q_i=q_{j_i},\qquad B_i=B_{j_i},\qquad \Delta=j_2-j_1,
\]
and let `b_1,b_2,r_0` range independently in the ambient physical boxes. Define
\[
E_i=a_0b_i-q_i r_0-N_0.
\]

Subtracting the base identity gives
\[
E_i=a_0(b_i-B_i)-q_i(r_0-c_0).
\]
On the maintained primitive unit face `(a_0,q_i)=1`, `E_i=0` is equivalent to the existence of an integer `k_i` such that
\[
b_i=B_i+q_i k_i,
\qquad
r_0=c_0+a_0k_i.
\]
Because the same `r_0` occurs in both equations, `k_1=k_2`. Therefore
\[
\boxed{1_{E_1=0}1_{E_2=0}}
\]
is exactly the pre-parameterized form of the physical **common-`k`** selector.

This repairs one ambiguity in G710. If one has already written
\[
b_i=B_i+q_i k,\qquad r_0=c_0+a_0k,
\]
with a common `k`, then `E_i=0` is an identity and the two-circle integral is tautological from the outset. The two-circle formulation has analytic content only on the ambient sum before this common-`k` parameterization is imposed.

**Classification:** `proved_lemma / wording repair`.

---

## 3. Exact determinant-collapse identity and the real flatness threshold

The exact two-circle identity is
\[
1_{E_1=0}1_{E_2=0}
=
\int_0^1\int_0^1 e(\alpha E_1-\beta E_2)\,d\alpha\,d\beta.
\]
With
\[
\xi=\alpha-\beta,\qquad \eta=\beta,
\]
we have
\[
\alpha E_1-\beta E_2=\xi E_1+\eta(E_1-E_2).
\]

The difference delta is
\[
E_1-E_2=a_0(b_1-b_2)-r_0(q_1-q_2).
\]
Since
\[
q_2-q_1=a_0\Delta,
\]
`E_1-E_2=0` gives
\[
\boxed{b_2-b_1=r_0\Delta.}
\]
Then
\[
\begin{aligned}
q_2b_1-q_1b_2
&=(q_1+a_0\Delta)b_1-q_1(b_1+r_0\Delta)\\
&=\Delta(a_0b_1-q_1r_0)\\
&=N_0\Delta+\Delta E_1.
\end{aligned}
\]
Therefore on the difference-delta surface
\[
\boxed{
q_2b_1-q_1b_2-N_0\Delta=\Delta E_1.
}
\tag{719.1}
\]

This sharpens G710's interpretation:

- collapsing the difference circle does **not** make the remaining determinant detector flat;
- before `E_1=0`, determinant detection is exactly another representation of the still-live second delta;
- only after the determinant equality itself has been selected does Route343/G694 post-determinant flatness apply.

Likewise, if `E_1=0` is imposed first, a detector of `E_1` is flat but the `E_2` equation remains live.

Thus the correct no-free-lunch statement is:

> **A detector is tautological only for an equality/congruence that has already been imposed. Collapsing one of two circle directions does not by itself make every detector for the remaining direction tautological.**

**Classification:** `proved_lemma / repair of overbroad no-go wording`.

---

## 4. Exact multiplicative detector and character-family map

On the maintained unit face define
\[
\mathcal D_i(a_0,b_i)
:=
1_{a_0b_i\equiv N_0\ (q_i)}
=
\frac1{\phi(q_i)}
\sum_{\chi_i\bmod q_i}
\chi_i(a_0b_i\overline{N_0}).
\tag{719.2}
\]

The exact equality `E_i=0` is stronger than (719.2): it also fixes the quotient
\[
r_0=(a_0b_i-N_0)/q_i.
\]
Thus multiplicative characters can detect the divisibility part of the delta, but the common quotient equality still has to be retained.

For the double detector put
\[
g=(q_1,q_2),\qquad L=[q_1,q_2].
\]
After absorbing a possible complex conjugation into the second character, the `a_0` factor is the product character
\[
\psi=\chi_1\chi_2\quad\text{mod }L.
\]

Because `q_1,q_2` are squarefree, write
\[
q_1=g m_1,\qquad q_2=g m_2,
\]
with `g,m_1,m_2` pairwise coprime. The map
\[
\widehat{(\mathbb Z/q_1\mathbb Z)^*}
\times
\widehat{(\mathbb Z/q_2\mathbb Z)^*}
\longrightarrow
\widehat{(\mathbb Z/L\mathbb Z)^*},
\qquad
(\chi_1,\chi_2)\mapsto\chi_1\chi_2,
\]
is surjective. On the common factor `g`, one may choose `chi_1` arbitrarily and then `chi_2` is forced for a prescribed product; hence
\[
\boxed{\#\ker=\phi(g).}
\tag{719.3}
\]
Equivalently,
\[
\phi(q_1)\phi(q_2)=\phi(g)\phi(L).
\]

If `d|L` is squarefree, the number of characters modulo `L` with true primitive conductor exactly `d` is
\[
\phi^*(d)=\prod_{p\mid d}(p-2),
\]
with the usual zero at an impossible `2`-factor. Therefore
\[
\boxed{
\#\{(\chi_1,\chi_2):\operatorname{cond}(\chi_1\chi_2)=d\}
=\phi(g)\phi^*(d).
}
\tag{719.4}
\]

This is the exact missing character/conductor family count in G710's schematic Burgess discussion.

**Classification:** `proved_lemma`.

---

## 5. Sharp resonant and low-product-conductor sets

### 5.1 Exact principal-product resonance

Taking `d=1` in (719.4), there are exactly
\[
\boxed{\phi(g)}
\]
character pairs whose product is principal modulo `L`.

They are explicitly:

- principal on the `m_1` and `m_2` exclusive factors;
- a character `xi mod g` on the common factor in the first slot;
- the inverse character in the second slot.

Their normalized mass is
\[
\boxed{
\frac{\phi(g)}{\phi(q_1)\phi(q_2)}
=\frac1{\phi(L)}.
}
\tag{719.5}
\]

The sum over the kernel characters also imposes the expected CRT compatibility
\[
b_1\equiv b_2\pmod g.
\]
On the exact physical two-delta support this congruence is automatic because `a_0,N_0` are units modulo `g` and both `a_0b_i` equal `N_0` modulo `g`.

Thus the true principal-product resonance is precisely the principal CRT baseline, not a mysterious extra family.

### 5.2 Fixed-power low-conductor collar

For `D<=L`, the normalized mass of product characters of conductor at most `D` is
\[
M(D)
=
\frac1{\phi(L)}
\sum_{\substack{d\mid L\\d\le D}}\phi^*(d).
\]
Since `phi^*(d)<=d`,
\[
\sum_{d\mid L,d\le D}\phi^*(d)\le D\tau(L).
\]
Also, for squarefree `L`,
\[
\frac{L}{\phi(L)}
=\prod_{p\mid L}\frac p{p-1}
\le 2^{\omega(L)}=\tau(L).
\]
Hence
\[
\boxed{
M(D)\le \frac D L\tau(L)^2.
}
\tag{719.6}
\]
Because `L` is polynomially bounded in `N`, `tau(L)=N^{o(1)}`. Therefore for every fixed `rho>0`,
\[
\boxed{
M(LK^{-\rho})\ll K^{-\rho}N^{o(1)}.
}
\tag{719.7}
\]

Consequently the product-character sector
\[
\operatorname{cond}(\psi)\le LK^{-\rho}
\]
is lower-dimensional enough to delete by absolute normalized character mass from the maintained `ARK^2N^{o(1)}` envelope.

This is a genuine component statement about an **artificial character projector**, not a physical support deletion. It does not use any Möbius or semiprime sign and does not permit those signs to be reused later.

### 5.3 Source-side meaning of “resonant”

Heath-Brown's Burgess estimate applies to every **nonprincipal** character modulo squarefree `L`. A nonprincipal character of small true conductor is not a Burgess exceptional mode; if anything, reducing to its true conductor only improves the modulus factor. Thus G710's phrase “low-conductor/resonant” should be sharpened:

- the only genuine Burgess resonance is the **principal product character**;
- a fixed-power low-conductor collar is useful because its normalized family mass is small, not because Burgess fails there.

**Classification:** `proved_lemma + source-interface repair`.

---

## 6. Primary Burgess source audit and the complete formal nonresonant ledger

Primary source read directly:

D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2 (2012).

Primary PDF SHA-256:

`6c97675278fa084b75741481c0e959b5926661a09d977a466afa0d84bd46e22f`.

Cached primary text SHA-256:

`fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d`.

The introduction states the standard Burgess estimate: for a nonprincipal character `chi mod q`,
\[
\sum_{N<n\le N+H}\chi(n)
\ll_{r,\epsilon}
H^{1-1/r}q^{(r+1)/(4r^2)+\epsilon},
\tag{719.8}
\]
uniformly in the starting point, provided either `q` is cube-free or `r<=3`.

Here `L=[q_1,q_2]` is squarefree. Thus (719.8) is available for every nonprincipal product character modulo `L`, without requiring a near-full primitive conductor hypothesis.

Formally freeze `q_1,q_2` and suppose `a_0` ranged over a genuine consecutive interval of length
\[
A=N^{1/2-\kappa},\qquad K=N^\kappa.
\]
Since
\[
L=\frac{q_1q_2}{g}=N^{1+o(1)}g^{-1},
\]
`r=3` gives
\[
\frac1A|S_\psi|
\ll
A^{-1/3}L^{1/9+o(1)}
=
N^{-1/18+\kappa/3+o(1)}g^{-1/9}.
\tag{719.9}
\]
At the hostile endpoint `kappa=1/12`,
\[
\boxed{
A^{-1}|S_\psi|
\ll N^{-1/36+o(1)}g^{-1/9}.
}
\tag{719.10}
\]

For `r=2`,
\[
A^{-1}|S_\psi|
\ll N^{-1/16+\kappa/2+o(1)}g^{-3/16},
\]
which gives `N^{-1/48+o(1)}` at the endpoint. The `r=3` choice is better there. On smaller `kappa`, `r=2` can be better; this does not affect the audit.

### Exact character-family cost

By (719.3), the normalized double detector has total mass one. Therefore triangle-summing the **entire nonprincipal product-character family** after a uniform Burgess estimate does not cost `phi(q_1)phi(q_2)` or `phi(L)`:
\[
\frac1{\phi(q_1)\phi(q_2)}
\sum_{\psi\ne1\text{ pair}}|S_\psi|
\le
\max_{\psi\ne1}|S_\psi|.
\]

Thus G710's source-side fixed-power exponent is not lost to the raw number of character modes. The family-count audit **passes** at this purely formal fixed-modulus level.

### Sparse-selector mismatch with exact gcd factor

The principal CRT density is
\[
\frac{A}{\phi(L)}
=A L^{-1}N^{o(1)}.
\]
At the endpoint, comparing (719.10) with this density gives
\[
\boxed{
\frac{A N^{-1/36}g^{-1/9}}{A/L}
=N^{35/36+o(1)}g^{-10/9}.
}
\tag{719.11}
\]
For `g=K^{o(1)}` this is exactly G710's `N^{35/36+o(1)}` gap.

Hence the modewise-triangle reconstruction failure in G710 survives the hostile family-count audit.

**Classification:** `literature-dependent formal estimate + proved family ledger`; not yet a physical M1 estimate.

---

## 7. Fatal physical attachment gap: fixed character and `A`-length cannot coexist

The formal calculation in Section 6 is not the actual affine M1 sum.

The hostile-certified affine geometry has
\[
\boxed{q_2-q_1=a_0\Delta,}
\qquad
|\Delta|=K^{1-o(1)}.
\tag{719.12}
\]

A detector character pair is attached to fixed moduli `q_1,q_2`. Once those moduli are fixed, (719.12) restricts `a_0` to divisor pairs of the one fixed integer `q_2-q_1`:
\[
a_0\mid(q_2-q_1),
\qquad
\Delta=(q_2-q_1)/a_0.
\]
Therefore
\[
\boxed{
\#\{a_0:\text{physical for fixed }q_1,q_2\}
\le \tau(|q_2-q_1|)=N^{o(1)}.
}
\tag{719.13}
\]
This set is not a consecutive interval.

Thus there are two mutually exclusive choices:

1. **Freeze the modulus/character so Burgess is source-legal.** Then the physical `a_0` support is divisor-sparse, not length `A`.
2. **Let `a_0` run through its physical interval of length `A`.** Then `q_i=q_0+a_0j_i`, the lcm `L`, and the product character all vary with `a_0`; Heath-Brown's fixed-character theorem does not apply.

Heath-Brown's mean-value theorem in the same paper still keeps one fixed primitive character/modulus while varying interval starting points. It is not a varying-modulus theorem and does not repair this mismatch.

### Grouping by a fixed product character does not restore the interval

Suppose one groups by a fixed primitive product character `psi` of the type hypothesized in G710, with
\[
C_\psi=N^{1-o(1)}.
\]
A modulus `L` inducing this character has cofactor `L/C_\psi=N^{o(1)}`. For each such `L`, the number of squarefree factorizations into `(q_1,q_2)` with lcm `L` is at most `3^{\omega(L)}=N^{o(1)}`. For each fixed pair, (719.13) leaves divisor-many `a_0`. Hence a fixed near-full product character occurs on only
\[
\boxed{N^{o(1)}}
\]
physical `a_0` states.

There is still no Burgess interval.

This is the decisive hostile repair to G710/Route364: equation (710.4) is a correct **hypothetical fixed-character interval estimate**, but G710 did not exhibit such an interval inside the actual M1 geometry.

**Classification:** `refuted physical theorem attachment / source-interface repair`.

---

## 8. Inherited primitive-character resonance versus fresh detector resonance

The M1 packet already has a hostile-certified top-face primitive-conductor partition from Route248. This is distinct from the fresh congruence detector in Section 4 and must not be conflated with it.

Let the two inherited primitive conductors be `d_1,d_2`, both near `Q`, and put
\[
h=(d_1,d_2).
\]
For primitive characters on squarefree conductors, every prime exclusive to one conductor remains in the product conductor. Cancellation can occur only at primes in `h`. Therefore, if `c|h` is the local cancellation divisor,
\[
\operatorname{cond}(\psi_1\overline{\psi_2})
=\frac{[d_1,d_2]}{c}
\ge
\frac{[d_1,d_2]}h
=
\boxed{\frac{d_1d_2}{h^2}}.
\tag{719.14}
\]

On the Route277 survivor
\[
h<K^\gamma,
\qquad d_i=QK^{-o(1)},
\]
so
\[
\operatorname{cond}(\psi_1\overline{\psi_2})
\gg N K^{-2\gamma-o(1)}.
\]
Conversely, a fixed-power conductor deficit
\[
\operatorname{cond}\le N K^{-\rho}
\]
forces
\[
h\ge K^{\rho/2-o(1)},
\]
which is exactly a high-shared-conductor component covered by Route277's certified graph deletion if the overlap threshold is chosen below `rho/2`.

A principal inherited product would require the two near-full conductors to coincide and all common local characters to cancel. The live off-diagonal low-overlap packet has no such state.

Thus the **inherited** character resonance is already lower-dimensional. But those primitive characters were scalarized in the determinant-top conductor partition; one cannot silently reuse them as a new Burgess family after that positive projection. Reopening them would require the full pre-scalarization weights and still faces Section 7's affine fixed-character mismatch.

**Classification:** `proved conductor geometry using hostile-certified Route248/277 inputs`.

---

## 9. What the resonant deletion does and does not buy

Choose fixed `rho>0` and insert the fresh double-character identity before or after the physical deltas. Split it into
\[
\mathcal P_{low}+\mathcal P_{high}=1,
\]
where `P_low` contains product conductors at most `LK^{-rho}`.

By (719.7),
\[
|\mathcal P_{low}|\ll K^{-\rho}N^{o(1)}
\]
uniformly. Therefore the low/resonant character-mode contribution is bounded by
\[
\boxed{A R K^{2-\rho}N^{o(1)}}
\]
at the maintained coefficient-blind/trivial envelope.

So the answer to the task's resonant-set question is:

\[
\boxed{\textbf{YES: fixed-power low product-conductor character modes are lower-dimensional enough to delete.}}
\]

But this does **not** close M1. On the exact physical support every individual congruence detector is termwise `1`, so after deleting a `K^{-rho}` fraction of character mass the high-conductor complement still has value
\[
1+O(K^{-\rho}N^{o(1)}).
\]
It reassembles essentially the entire original selector. Burgess would have to be used before this flatness occurs, where the varying-modulus obstruction of Section 7 appears.

The resonant modes are therefore not the live wall; the live wall is the high-conductor **varying-modulus affine covariance**.

---

## 10. Sharpened successor theorem

The surviving theorem must combine two facts that classical Burgess treats separately:

- the character/modulus changes with the physical `a_0` through
  \[
  q_i=q_0+a_0j_i,
  \qquad q_2-q_1=a_0\Delta;
  \]
- the two exact quotient/delta constraints must remain coupled to both centered semiprime coefficients and the exterior Möbius pair.

A sufficient theorem would provide, after deleting any fixed low-product-conductor collar, a bound of the schematic form
\[
\boxed{
\mathfrak F_{high}
\ll A R K^{2-\delta}N^{o(1)}
}
\]
for some fixed `delta>0`, where the high product-character projector is inserted **before** the relevant physical delta becomes on-shell and the theorem is uniform over the affine family of varying squarefree moduli.

This is not a standard Burgess interval sum, not a fixed-modulus character large sieve, and not the already-flat post-determinant detector.

Status: **OPEN**.

---

## 11. Exact diagnostic checker

`outputs/G719/CHECKER.py` verifies finite/algebraic bookkeeping only:

- the two `E_i` equations reconstruct the common-`k` affine line;
- the determinant collapse identities;
- the product-character map has kernel size `phi(g)`;
- exact product-conductor pair counts are `phi(g)phi^*(d)`;
- the principal-product pair count is `phi(g)`;
- the low-conductor mass inequality;
- fixed `(q_1,q_2)` gives divisor-many `(a_0,Delta)` pairs;
- Burgess endpoint exponents `r=2:-1/48`, `r=3:-1/36`;
- the formal Burgess-versus-principal gap `35/36`.

Current output:

```text
CHECK=PASS
two_delta_common_k=PASS
product_character_map_kernel_phi_g= 4
product_character_target_count_phi_L= 48
principal_product_pair_count= 4
burgess_relative_r2= -1/48 r3= -1/36
burgess_vs_principal_gap_r3= 35/36
fixed_q_pair_a0_fibre_bound=tau(q2-q1)=N^o(1)
```

Finite diagnostics are not proofs of any asymptotic statement.

---

## 12. Claim classification

| Claim | G719 verdict |
|---|---|
| G710 frozen provenance | **PASS / hash-valid frozen input** |
| Route364 | **candidate under hostile audit** |
| exact ambient two-delta/common-k reconstruction | **proved_lemma** |
| determinant is remaining delta after difference-circle collapse | **proved_lemma** |
| detector of an already imposed `E_i` is termwise flat | **PASS / proved_lemma** |
| collapsing one circle automatically makes every remaining detector flat | **REPAIRED: false if read that broadly** |
| exact double-character product-map kernel `phi(g)` | **proved_lemma** |
| product-conductor pair count `phi(g)phi^*(d)` | **proved_lemma** |
| principal product resonance normalized mass `1/phi(L)` | **proved_lemma** |
| low product-conductor collar mass `<=K^-rho N^o` | **proved_lemma** |
| low/resonant character-mode sector independently deletable | **proved component bound at trivial envelope** |
| Heath-Brown Burgess statement used by G710 | **primary-source PASS** |
| all nonprincipal product chars mod squarefree `L` formally gain Burgess power | **literature-dependent formal estimate** |
| extra character/conductor family count destroys Burgess exponent | **NO; normalization removes raw family count** |
| formal endpoint `N^-1/36` relative saving | **PASS for fixed-modulus interval model** |
| modewise Burgess reconstructs sparse selector | **REFUTED / gap `N^(35/36)`** |
| actual M1 has an `A`-long fixed-character `a_0` interval | **REFUTED** |
| G710 equation (710.4) is a physical M1 estimate | **REPAIR: hypothetical only** |
| inherited primitive-character low-conductor resonance | **lower-dimensional / Route277-deletable** |
| high-conductor varying-modulus two-delta covariance | **OPEN** |
| full `K^-delta` M1 gain | **OPEN** |
| M1 | **OPEN** |
| Goldbach | **OPEN** |

---

## 13. Provenance

Project inputs and exact hashes are recorded in `outputs/G719/SOURCE_HASHES.txt`.

Key inputs:

- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G719.md` — `8b2e86ea39a9023288300b45aea169d101d080e78b5c7a2b113dd46eeb2c92a2`;
- frozen G710 RESULT — `9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b`;
- candidate Route364 — `d600da7dc1186122b1cf07bd56e724a4e79a3f5251860b044384c5ec5c8830da`;
- hostile-certified Route248 — `fd55e48003aaf71cf09e69db3b1a6bf1e1fca1cf076762647fa4a9b7274d6989`;
- hostile-certified Route277 — `414786ea68f74155bcb7e24ec88a52181aa80c62cf22a4fdf6df5146d669dc44`;
- hostile-certified Route289 — `683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0`;
- hostile-certified Route304 — `259ae83e07899314348ece0758307275c51669242186b0e4c7f0b03a61bf80c8`;
- hostile-certified Route343 — `ca9e5738d378b4a60dce2b242b983be0ed6d679cd74bf85a631e722d0381a4a6`;
- G585 corroboration — `d5665d91b1d41a0e74a533b1b2ad445d16563226f4e64f02f97fc08c02256e09`.

Primary positive source:

- D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2;
- PDF SHA-256 `6c97675278fa084b75741481c0e959b5926661a09d977a466afa0d84bd46e22f`;
- cached extracted text SHA-256 `fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d`.

No withdrawn/corrected theorem is used positively. No target averaging is used. No Lean/lake. No push.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]
