# G905 RESULT — limiting coefficient functional for iterated legal Buchstab/switching corrections

Date: 2026-09-01

Status: **proved structural functional + exact source-interface obstruction; no new numerical exponent beyond frozen G856 is certified. Goldbach remains OPEN.**

## 1. Executive conclusion

Work throughout at one fixed adversarial sufficiently large even target `N`. No averaging over target values of `N` is used.

The strongest frozen input is G856. With

\[
\tau(a)=\frac{a-1}{a},\qquad L=1-\rho,
\]

it proves the local corrected coefficient

\[
C_1(L)=\frac4L-\Delta(L),
\]

where

\[
\Delta(L)=4\int_{\sigma(L)}^{19/96}
\frac{h(\vartheta(s)/s-1)-h(L/s-1)}{s^2}\,ds,
\]

\[
\sigma(L)=\max\left\{\frac19,2L-1\right\},
\]

\[
\vartheta(s)=\min\left\{\frac{1+s}{2},\frac{32-34s}{39},\frac{57}{64}-\frac{3s}{2}\right\},
\]

and

\[
h(u)=0\quad(u\le2),\qquad h(u)=\frac{\log(u-1)}u\quad(2<u\le4).
\]

The global coefficient is

\[
K_1(a)=\int_{\tau(a)}^{1/2}
\frac{4/(1-\rho)-\Delta(1-\rho)}{\rho(1-\rho)}\,d\rho
=4(2-a-\log(a-1))-E(a).
\]

Frozen G856 interval-certifies the unique crossing

\[
\boxed{1.7510558011<a_*<1.7510558012}
\]

of `K_1(a)=1.9728`.

G905 asks whether the correction can simply be iterated. The answer is more subtle than either “yes, subtract `Delta` repeatedly” or “no, the distribution theorem stops after one layer”.

The correct conclusions are:

1. **Naive repetition is illegal.** The same physical Buchstab layer cannot be counted twice, and the next Buchstab children have the opposite outer sign.
2. **The correct limiting object is a coupled sign-aware upper/lower Bellman functional**, not a scalar map `C -> C-Delta`.
3. **A hostile source reread invalidates the earlier provisional claim that no multi-exposed distribution theorem is available.** Runbo Li's published 2026 paper contains fixed-target distribution lemmas with modulus factor `b=p_1p_2` and, in the general clause, `p_1p_2p_3...`, together with a well-factorable/rough sieve factor. On an exact admissible diagnostic cell it supplies enough modulus exponent to cross the formal two-exposed lower-sieve threshold.
4. Therefore G905 does **not** prove an immediate fixed point `C_m=C_1` for all `m>=1`. That earlier draft claim is withdrawn.
5. What remains unproved is the **attachment theorem**: an exact one-count-preserving identification of the positive second-Buchstab leaves arising from the repaired G856 architecture with the hypotheses and signed upper/lower roles of Li's switching/non-switching distribution lemmas, followed by evaluation of the resulting coupled functional over the full legal cell partition.
6. Because that attachment has not been established, the strongest **certified numerical exponent remains the frozen G856 value** `a_*`. G905 does not claim a smaller exponent.
7. A robust structural barrier survives: if one retains G856's first exposed-prime geometry `s>1-2rho`, then even an ideal one-layer total-modulus exponent `Theta=1` still requires `s<1/3` for a nontrivial dimension-one lower sieve, hence `rho>1/3` and
   \[
   \boxed{a>3/2}.
   \]
   Thus distribution improvement alone cannot drive this unchanged outer geometry toward `a=1`; a genuinely different first-stage geometry/switching architecture is eventually necessary.

---

## 2. Frozen input ledger

Fresh hashes were checked before this result was written. All listed `RESULT.md` files are read-only and their current hashes match their stored `RESULT.sha256` files.

| input | SHA-256 | role |
|---|---|---|
| G796 | `33b96003b023326fba3c3c0e47064c0f1fa5bd44cb62923cc0ca9605e77d6200` | switched/well-factorable baseline `4/L` |
| G798 | `e4cba68cab215c864cf55637cce992abc1ff921121762d80f58bf4ed299442fd` | repaired distribution transfer and `vartheta(s)` |
| G801 | `38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289` | physical Buchstab/sign chronology |
| G803 | `1888019c85b1d582687239af7a9aaf6effe1367ab404ffbdcf9739a5d76511f8` | hostile normalization/sign audit support |
| G805 | `9b34fd26b5974cebfa2844b4dd8e41f0f75e23bddd23b3224680c4ccccad2355` | independent classical BV fallback `8/L` |
| G856 | `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5` | repaired first correction and certified root |

No returned/unfrozen sibling result is needed positively.

---

## 3. Primary/current-source ledger

### 3.1 Lichtman large-modulus source

Primary source: Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522. A current 2026-09-01 status check found the arXiv record active, with no withdrawal/correction notice on the record used here.

Local primary source archive:

`literature/lichtman_2309.08522_source.tar`

SHA-256:

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

The source defines the one-variable level

\[
\vartheta_\alpha(t)=\min\left\{
\frac{1+t}{2},
\frac{1-(3/2-2\theta)t}{1+\theta},
1-\frac{\alpha\theta+3t}{2}
\right\},
\]

and the multi-variable well-factorable level `vartheta_alpha(t1,t2,t3)` used below. G905 uses the exact formula only for a source-interface diagnostic; the repaired first correction itself is imported from G798/G856.

### 3.2 Runbo Li fixed-target lower bound and distribution lemmas

Primary published paper: Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, *Mathematical Reports* 28(78), 1–2 (2026), 39–61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

A current 2026-09-01 check found the published article and no correction/retraction affecting the theorem used here.

Local published PDF:

`outputs/G806/sources/li_2026_published.pdf`

SHA-256:

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Theorem 1.1 states the fixed-target lower bound

\[
D_{1,2}(N)\ge 1.9728\,C(N)\frac{N}{(\log N)^2}.
\]

A second local copy used for readable extraction of Section 2 is

`outputs/G128/runbo_li_chen_2026.pdf`

with SHA-256

`1c0b3b34e42f55f6dde4612def89316bf11c9555eefeac1a27827e12d3292e15`.

The crucial hostile-audit fact is that Section 2 does **not** stop at an unstructured one-prime modulus. Lemma 2.1 explicitly contains an `r=2` clause with

\[
b=p_1p_2,
\]

and a total modulus `q=bc<=D`, where the complementary factor is supported on a rough/sieve product and the estimate is for the fixed target residue involving `N`. The general clause allows `b=p_1\cdots p_r`, and its strengthened level can depend on the first three prime exponents. Lemma 2.2 gives the corresponding switching-side distribution statement. The paper states that these are the distribution inputs for its Goldbach theorem.

Therefore the assertion “there is no available two-exposed fixed-target distribution theorem” is false and is not used in the final G905 result.

### 3.3 Related current source archive

The current local archive

`literature/runbo_li_2602.20917v6.tar`

has SHA-256

`b0fc912e5fa29b6d14a6d17de487e67c703a9cad87888ab39e9464a3d97ae392`.

It was read only as a current multi-variable distribution/sieve reference and is not used to promote a stronger fixed-target exponent in G905.

---

## 4. Physical sign chronology

Let `X(C,z)=S(C,z)` denote a nonnegative sieve count. For `Y<ell`, Buchstab gives

\[
S(\mathcal A_\ell,Y)-S(\mathcal A_\ell,\ell)
=\sum_{Y\le p<\ell}S(\mathcal A_{\ell p},p).
\tag{4.1}
\]

The G856 correction sits under a physical outer minus sign. Therefore

\[
-S(\mathcal A_\ell,\ell)
=-S(\mathcal A_\ell,Y)
+\sum_{Y\le p<\ell}S(\mathcal A_{\ell p},p).
\tag{4.2}
\]

Consequences:

- the first lower-bound improvement of the positive count `S(A_ell,ell)` is favorable because that count is subtracted in the terminal upper bound;
- the newly exposed child in (4.2) has **positive** outer sign;
- lower-bounding that positive child cannot improve an upper bound;
- a second gain requires either a better **upper** certificate for that positive child or a further exact identity/switch which introduces a fresh negative leaf whose lower certificate can be improved;
- any Möbius/Heath–Brown sign already erased by an absolute value or discrepancy norm is dead and may not be resurrected.

Hence

\[
C_2(L)\ne \frac4L-2\Delta(L)
\]

unless an entirely new exact disjoint decomposition independently proves such a formula. No such formula is proved here.

---

## 5. The correct limiting coefficient functional

### 5.1 States

A state `v` consists of:

- an exact disjoint physical leaf `X_v>=0`;
- its outer sign `eps_v in {+1,-1}` in the terminal bad-semiprime upper bound;
- its geometric cell/history (including exposed ordered prime exponents and current sifting cutoff);
- a source-valid upper certificate `U_v` and lower certificate `L_v`, with
  \[
  0\le L_v\le X_v\le U_v;
  \]
- a record of every physical cell and sign already consumed, so no population is reused.

For coefficient weight `w_v>=0`, the signed upper-envelope contribution is

\[
\Phi_v=
\begin{cases}
w_vU_v,&\epsilon_v=+1,\\
-w_vL_v,&\epsilon_v=-1.
\end{cases}
\]

Thus

\[
\Phi(\mathcal S)=K_{\rm core}
+\sum_{\epsilon_v=+1}w_vU_v
-\sum_{\epsilon_v=-1}w_vL_v.
\tag{5.1}
\]

### 5.2 Coupled Buchstab Bellman update

For an exact Buchstab identity on a state `v`, schematically

\[
X_v(z_2)=X_v(z_1)-\sum_{p\in I(z_1,z_2)}X_{v,p}(p),
\qquad z_1<z_2,
\tag{5.2}
\]

an upper certificate is obtained from an upper parent and lower children,

\[
U_v(z_2)
\le
U_v(z_1)-\sum_{p\in I}L_{v,p}(p),
\tag{5.3}
\]

whereas a lower certificate is obtained from a lower parent and upper children,

\[
L_v(z_2)
\ge
L_v(z_1)-\sum_{p\in I}U_{v,p}(p).
\tag{5.4}
\]

Taking the best legal cut/switch and retaining the old certificate as an option gives the Bellman refinement

\[
\mathcal U_{m+1}(v,z_2)
=\min\left\{
\mathcal U_m(v,z_2),
\inf_{\mathfrak a\in\mathfrak A_v}
\left[
\mathcal U_m(v,z_1(\mathfrak a))
-\sum_{c\in\mathrm{child}(\mathfrak a)}\mathcal L_m(c)
\right]
\right\},
\tag{5.5}
\]

\[
\mathcal L_{m+1}(v,z_2)
=\max\left\{
\mathcal L_m(v,z_2),
\sup_{\mathfrak a\in\mathfrak A_v}
\left[
\mathcal L_m(v,z_1(\mathfrak a))
-\sum_{c\in\mathrm{child}(\mathfrak a)}\mathcal U_m(c)
\right]
\right\},
\tag{5.6}
\]

with `0<=L<=U` enforced and `mathfrak A_v` containing only source-compatible, sign-correct, disjoint actions. A Chen switch is treated as another exact action in `mathfrak A_v`; its source theorem must match the resulting coefficients and modulus family literally.

The limiting coefficient functional is therefore

\[
K_\infty(a)=
K_{\rm core}(a)
+\sum_{\epsilon_v=+1}w_v\,\mathcal U_\infty(v)
-\sum_{\epsilon_v=-1}w_v\,\mathcal L_\infty(v),
\tag{5.7}
\]

where

\[
\mathcal U_\infty(v)=\inf_m\mathcal U_m(v),
\qquad
\mathcal L_\infty(v)=\sup_m\mathcal L_m(v).
\tag{5.8}
\]

This is the appropriate formal answer to “iterate all legal corrections”.

### Lemma G905.1 — monotonicity

For every legal refinement,

\[
\mathcal U_{m+1}(v)\le\mathcal U_m(v),
\qquad
\mathcal L_{m+1}(v)\ge\mathcal L_m(v),
\]

and hence

\[
\boxed{K_{m+1}(a)\le K_m(a).}
\tag{5.9}
\]

#### Proof

Each positive leaf enters (5.1) as `+wU`, so replacing `U` by a smaller valid upper certificate cannot increase the envelope. Each negative leaf enters as `-wL`, so replacing `L` by a larger valid lower certificate cannot increase the envelope. Exact disjoint refinement preserves the represented physical count, and retaining the previous certificate as an allowed action makes the inequalities monotone. Since the represented physical bad count is nonnegative, valid coefficient envelopes are bounded below. Thus the pointwise monotone limits in (5.8) exist as infimum/supremum values. This proves (5.9). □

The natural fixed point is not “after one Buchstab step”; it is the Bellman closure in which no source-compatible exact action improves any `U` or `L` certificate.

---

## 6. Multi-exposed distribution is not the immediate obstruction

For exposed prime exponents

\[
s>t>0,
\]

suppose a fixed-target theorem controls total modulus exponent `Theta_2(s,t)`, with the two exposed primes already included in that modulus. The residual lower-sieve level is

\[
D_{\rm rem}\le N^{\Theta_2-s-t},
\]

and at cutoff `N^t` the dimension-one lower-sieve parameter is

\[
u_2=\frac{\Theta_2-s-t}{t}.
\]

A nontrivial lower linear sieve needs `u_2>2`, hence the exact necessary threshold

\[
\boxed{\Theta_2(s,t)>s+3t.}
\tag{6.1}
\]

More generally, for ordered exposed exponents `s_1>...>s_j>0`,

\[
u_j=\frac{\Theta_j-\sum_{i=1}^j s_i}{s_j},
\]

so a favorable lower-sieve leaf requires

\[
\boxed{\Theta_j(s_1,\dots,s_j)>
\sum_{i=1}^j s_i+2s_j.}
\tag{6.2}
\]

These are theorem-interface conditions; they do **not** assign a negative sign to a positive Buchstab child.

### Exact source-compatible diagnostic cell

Runbo Li's Section 2 sets, for the Goldbach distribution input,

\[
\theta_1=\frac7{32},\qquad \alpha=1,
\]

and permits the roughness parameter

\[
u=\frac1{500}.
\]

Use the exact test cell

\[
s=\frac9{50},\qquad t=\frac3{25},\qquad u=\frac1{500}.
\]

The balance condition for the strengthened multi-variable branch is satisfied because

\[
s=\frac9{50}<\frac{25}{128}
=\min\left\{\frac{1-7/32}{4-3(7/32)},\frac{1-7/32}{4}\right\}.
\]

Evaluating the source's `vartheta_1(s,t,u)` formula exactly gives

\[
\boxed{\Theta_2=\vartheta_1\left(\frac9{50},\frac3{25},\frac1{500}\right)
=\frac{19101}{32000}=0.59690625.}
\tag{6.3}
\]

By contrast the one-variable level at `s=9/50` is

\[
\vartheta_1(s)=\frac{59}{100}=0.59,
\]

so the multi-variable branch gains the exact amount

\[
\frac{19101}{32000}-\frac{59}{100}
=\boxed{\frac{221}{32000}}>0.
\tag{6.4}
\]

The lower-sieve threshold is

\[
s+3t=\frac9{50}+\frac9{25}=\frac{27}{50}=0.54,
\]

and therefore

\[
\Theta_2-(s+3t)
=\frac{19101}{32000}-\frac{27}{50}
=\boxed{\frac{1821}{32000}}>0.
\tag{6.5}
\]

Equivalently,

\[
u_2=\frac{\Theta_2-s-t}{t}>2.
\]

Thus the exponent budget itself is **not** an obstruction on this exact two-exposed test cell.

Classification: (6.3)–(6.5) are an exact source-interface diagnostic, not a new Goldbach coefficient estimate. G905 has not proved that this exact cell is attached with the favorable sign/weight to every corresponding G856 second-generation leaf.

---

## 7. The actual unresolved bridge

The remaining bridge is not “find any theorem with `p_1p_2` in the modulus”. Such a theorem exists. The unresolved statement is substantially more specific.

A successor proof must establish, for the exact repaired G856 physical leaves:

1. **Leaf identification.** Map every second-generation cell `(L,s,t,...)` to a precise Li/Lichtman distribution clause, including order restrictions, roughness factor, coprimality with the fixed adversarial `N`, and dyadic smoothing.
2. **Coefficient compatibility.** Verify that the coefficient sequence after the exact Buchstab/Chen switch is one of the well-factorable/signed sequences covered by the source theorem; no post-absolute-value sign may be reused.
3. **One-count.** Preserve the original orientation of each bad semiprime exactly once. No cell may occur in both the first `Delta` saving and a later saving except through a literal disjoint identity.
4. **Sign role.** Positive children need upper certificates; negative children need lower certificates. The `r=2` distribution lemma alone does not decide this sign role.
5. **Full cell partition.** The Bellman update must be integrated over the complete source-compatible cell region, including boundaries and discarded/freeze bands, not merely one favorable sample point.
6. **Net coefficient.** Only after 1–5 may one compute a genuine `K_2(a)`, compare it to `K_1(a)`, and iterate further.

G905 does not prove these six steps. Therefore it cannot certify a numerical `K_2<K_1` or a new restricted exponent.

This is the sharp obstruction returned by G905.

---

## 8. Exact wall hierarchy

These walls answer different questions and must not be conflated.

### 8.1 Current certified first-correction support

G856's repaired correction is certified for

\[
\rho>\frac{21}{50},
\]

which is

\[
\boxed{a>\frac{50}{29}\approx1.724137931.}
\tag{8.1}
\]

The current root `a_*≈1.7510558` lies safely above this support wall.

### 8.2 Current ordinary switched baseline

The frozen ordinary `4/L` transfer requires

\[
\rho>\frac{103}{256},
\]

so

\[
\boxed{a>\frac{256}{153}\approx1.673202614.}
\tag{8.2}
\]

If one extends a correction below `21/50` while retaining the same baseline proof, this wall must also be crossed or replaced.

### 8.3 Formal one-layer geometry with current `vartheta(s)`

The G856 favorable first exposed-prime corridor uses

\[
s>1-2\rho.
\]

The lower-sieve usefulness condition is

\[
\vartheta(s)>3s.
\]

The terminal active branch satisfies

\[
\frac{57}{64}-\frac{3s}{2}>3s
\iff s<\frac{19}{96}.
\]

For a nonempty corridor one therefore needs

\[
1-2\rho<\frac{19}{96}
\iff
\rho>\frac{77}{192},
\]

hence

\[
\boxed{a>\frac{192}{115}\approx1.669565217.}
\tag{8.3}
\]

This is a **formal same-geometry/current-vartheta wall**, not a certified extension of the coefficient to that exponent. In particular it lies below the ordinary-baseline wall (8.2).

### 8.4 Ideal one-layer total-modulus exponent

For an idealized first-layer total exponent `Theta=1`, the remaining lower-sieve parameter is

\[
u=\frac{1-s}{s}.
\]

Nontrivial lower sieve requires

\[
u>2\iff s<\frac13.
\]

Combined with `s>1-2rho`,

\[
\rho>\frac13,
\]

so

\[
\boxed{a>\frac32.}
\tag{8.4}
\]

More generally, if an improved one-layer theorem has useful exposed-prime endpoint

\[
s_*:=\sup\{s:\Theta_{\rm new}(s)>3s\},
\]

then the unchanged first-stage geometry needs

\[
\rho>\frac{1-s_*}{2},
\qquad
\boxed{a>\frac{2}{1+s_*}}.
\tag{8.5}
\]

To target a given exponent `a_t` via this unchanged geometry one needs

\[
\boxed{s_*>\frac{2}{a_t}-1.}
\tag{8.6}
\]

Since even `Theta<=1` forces `s_*<=1/3`, equations (8.4)–(8.6) show why distribution strength alone cannot approach `a=1` within the same outer architecture.

---

## 9. What is currently proved about the limiting restricted exponent?

Define a hypothetical Bellman-closed coefficient `K_infty(a)` by (5.7), but only after every legal action has been proved to satisfy the exact source and sign hypotheses.

G905 proves:

- `K_infty(a)<=K_1(a)` once additional legal actions are actually attached, because of monotonicity;
- the one-step G856 crossing is `a_*` as above;
- there exists at least one exact two-exposed parameter cell where Li's proved modulus exponent clears the formal lower-sieve threshold, so current distribution theory does not force an immediate depth-one fixed point;
- retaining the unchanged G856 outer geometry eventually hits the structural `a>3/2` wall even under ideal `Theta=1`.

G905 does **not** prove a numerical value for the genuine Bellman fixed point, because the complete signed leaf-to-source attachment has not been established. Consequently it would be incorrect to report either

\[
K_\infty=K_1
\]

or a new crossing below `a_*`.

The strongest theorem-level numerical statement remains

\[
\boxed{1.7510558011<a_*<1.7510558012.}
\]

The strongest structural statement toward `a=1` is:

> A future improvement can exploit already-proved multi-exposed distribution on some cells, but to push materially toward `1` one must both solve the sign/one-count attachment problem and ultimately replace the first-stage geometry responsible for the `3/2` ideal barrier.

---

## 10. Hostile sign / one-count audit

1. `N` is fixed and adversarial throughout.
2. The bad semiprime orientation from the frozen chain is counted once; G905 introduces no alternate orientation.
3. `Delta(L)` is used exactly once, on the physical first-generation negative Buchstab contribution certified by G856.
4. The second-generation child in (4.2) remains positive and is never relabeled negative.
5. The existence of Li's `r=2` distribution theorem is **not** converted automatically into a coefficient saving.
6. No Möbius, Heath–Brown, root-number, or switching sign erased inside an absolute discrepancy estimate is reused.
7. The exact diagnostic (6.3)–(6.5) certifies only exponent-budget feasibility, not physical-cell attachment.
8. No target average is promoted to a fixed-target statement.
9. No source correction/withdrawal issue found in the current primary-source checks is silently ignored.

---

## 11. Claim-status ledger

### `proved_lemma`

- coupled upper/lower Bellman functional (5.5)–(5.8) is the sign-correct formal iteration of exact Buchstab refinements;
- legal refinement gives monotonicity `K_{m+1}<=K_m`;
- naive repeated subtraction of `Delta` is invalid;
- two-exposed lower-sieve interface `Theta_2>s+3t` and general interface (6.2);
- exact wall conversions (8.1)–(8.6).

### `literature + exact source-interface check`

- Runbo Li's published 2026 Section 2 contains `r=2`, `b=p_1p_2` fixed-target distribution clauses and general multi-prime clauses;
- at `(s,t,u)=(9/50,3/25,1/500)`, the source formula gives exactly `Theta_2=19101/32000`, clearing `s+3t` by `1821/32000`.

### `project_verified` imported

- G856 first correction and coefficient root bracket;
- G796/G798/G801/G805 baseline/distribution/sign modules as listed in Section 2.

### `open`

- exact attachment of the G856 positive second-generation leaves to Li's switching/non-switching distribution clauses over the full legal cell partition;
- a rigorously evaluated `K_2(a)`;
- the true Bellman fixed-point coefficient/exponent;
- any certified exponent below the G856 root from this iteration;
- binary Goldbach.

---

## 12. Parent-facing conclusion

G905 changes the interpretation of the next step.

The first repaired correction is not an endlessly repeatable scalar saving, but neither is it presently proved to be a terminal fixed point. The correct iteration is a **coupled sign-aware Bellman problem**. A hostile reread of Runbo Li's 2026 published distribution lemmas shows that multi-exposed modulus control already exists and is quantitatively strong enough on at least one exact admissible test cell to beat the formal two-exposed lower-sieve threshold. Thus the immediate bottleneck has moved from “distribution exponent does not exist” to “attach the theorem to the exact physical second-generation leaves without violating sign, weight, support, coprimality, or one-count”.

No new numerical restricted exponent is certified in G905. The current frozen best remains

\[
\boxed{1.7510558011<a_*<1.7510558012.}
\]

For a substantial future push, the next mathematically concrete task is to construct and hostilely audit the full second-generation attachment/partition and evaluate one Bellman update. For a push eventually below `3/2`, the outer G856 geometry itself must be replaced rather than merely supplied with a stronger distribution exponent.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
