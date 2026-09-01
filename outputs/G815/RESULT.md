# G815 RESULT — equality-specific Irving modulus-separation repair for G721

Date: 2026-09-01  
Durable child: `goldbach-g815-260901`  
Logical session: `s_70d20ac3e1b75fbd8d957a73`

## Verdict

\[
\boxed{\textbf{POSITIVE INTERFACE REPAIR — G747'S HARD-}n\textbf{ BLOCKER IS DISCHARGED ON THE INTERIOR G721 CELLS.}}
\]

G747 correctly blocked G721 because the equality packet had only been recorded schematically as

\[
\alpha_n(h,r,p)=c_h\mu(r)w_n(h,r,p),
\]

with `w_n` allowed to contain arbitrary hard-modulus dependence. Irving's Lemma 3.2 does not accept an arbitrary coefficient array depending on its running modulus.

G815 returns to the actual pre-Irving J=7 packet and proves the missing equality-specific separation statement. The repair is slightly stronger and cleaner than a literal finite-rank approximation: after the unique reciprocal/Kloosterman phase is kept as Irving's kernel, every other surviving dependence on the running hard prime `n` is either

1. an arithmetic layer that is actually independent of `n`;
2. a target-forced exceptional layer containing at most one hard prime;
3. the already-separated hard-prime `Lambda(n)`/prime support; or
4. a fixed-dimensional smooth/local factor of bounded Hardy--Krause variation.

The fourth class admits an **exact multidimensional Abel/Stieltjes projective separation**. Each Stieltjes atom has only a scalar interval weight in `n`, while the theorem-facing `(ell,m)` coefficient array is independent of `n`. Its total projective variation is a fixed power of `log N` (and in the concrete G583/G603 normalization is no worse than the already-certified fixed-log restoration). No approximation error is needed.

Consequently Irving's Type-II proof, together with the G482 bounded joint-pair extension, applies to each separated atom. The Type-I cells remain legal because after the same Abel transfer the long variable carries only an interval restriction and the source-compatible constant/log-smooth coefficient. The reciprocal phase

\[
e_n(-Nh\overline{\ell m})
\]

is **not** tensorized or removed: it remains exactly the Kloosterman-fraction kernel on which Irving acts.

Therefore the sole blocking defect identified by G747 is repaired. Combining G815 with G747's independently checked conditional exponent ledger restores the source-legal component range

\[
\boxed{K\Subset(9/16,4/7)}
\]

for deterministic prescribed-J=7 equality cells, with fixed-power savings absorbing every fixed polylogarithmic separation/restoration cost.

This is a **proved interface repair / repaired component theorem**, not a self-declared hostile certification of the whole route. A successor hostile replay should check the new Abel-projective lemma in the integrated route before promoting Route370 globally.

The endpoint

\[
\boxed{\beta=4/7}
\]

remains OPEN for this architecture: Irving Type I gives exponent `1+eta` for every fixed Vaughan width `U=N^eta`, exactly as G747 warned. Nothing in G815 changes that endpoint obstruction.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Exact equality packet and the location of the defect

Fix one adversarial even target `N`. On the maintained strict equality strip put

\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad
H=P/Q_0=N^{\beta-1/2},
\]

\[
R=H^2=N^\lambda,\qquad \lambda=2\beta-1,
\]

\[
G=Q_0/R=N^\nu,\qquad \nu=\frac32-2\beta,
\qquad \lambda+\nu=\frac12.
\tag{1.1}
\]

Frozen G550/G562/G706/G720 give the actual one-copy pre-triangle packet, after the already-certified central/share reductions, in the form

\[
\frac1H
\sum_{0<|h|}c_h
\sum_{n\asymp P}\eta_n
\sum_{r\asymp R}\mu(r)
\sum_{p\asymp G}^{p\ \mathrm{prime}}
\Gamma_{n,h}(r,p)
 e_n(-Nh\overline{rp})
 e\!\left(\frac{Nh}{rpn}\right),
\tag{1.2}
\]

with deterministic prescribed-seven-window one-count in the `r` family. The material coefficients satisfy the concrete G583 bound

\[
|c_h|\ll (1+|h|/H)^{-12}.
\tag{1.3}
\]

G747's objection was exact: if `Gamma_{n,h}` is treated as an arbitrary array in `(n,r,p)`, Irving's modulus average cannot be applied.

The repair starts by refusing that black-box interpretation. In the maintained chronology the fast arithmetic `n`-dependence has already been isolated explicitly as

\[
\boxed{e_n(-Nh\overline{rp}).}
\tag{1.4}
\]

The Archimedean partner in (1.2) is a smooth factor, not a second modular arithmetic code. Root numbers have already been reassembled into the centered reciprocal kernel before this stage. Thus one must audit the remainder of `Gamma_{n,h}` item by item rather than preserve the deliberately over-permissive notation `w_n`.

---

## 2. Arithmetic hard-`n` dependence disappears before Irving

### Lemma G815.A — arithmetic `n`-independence inventory

On every fixed J=7 equality/Vaughan cell used by G721, after excluding the already-certified principal and proper-power pieces, every **discrete arithmetic** selector outside the reciprocal phase (1.4) is independent of the running hard modulus `n`, except for the target-forced layer `n|N`, which contains at most one hard prime.

### Proof

The possible sources are exhausted as follows.

#### 2.1 Deterministic one-count

The physical one-count chooses the prescribed residual/giant factorization

\[
q=rp,
\]

or after Vaughan the corresponding residual/synthetic-factor representation. It is a condition on the physical factor windows and their product. It is not an arithmetic predicate in `n`. This is the same deterministic pair-mask principle certified by G482 and rechecked for the equality packet in G776.

#### 2.2 Coprimality with the reciprocal variables

On the strict equality scales,

\[
rp\asymp Q_0<P\asymp n.
\]

The hard variable is prime. Hence on the physical support

\[
(n,rp)=1
\tag{2.1}
\]

automatically. After Vaughan, `p=sm` and `rsm\asymp Q_0`, so the same statement holds for the theorem-facing product.

#### 2.3 Primitive material numerator

Because

\[
|h|\ll H(\log N)^B,
\qquad H<P
\]

by a fixed power on every compact strict strip, a hard prime `n\asymp P` cannot divide a nonzero material frequency `h` for sufficiently large `N`. Thus

\[
n\mid Nh\Longrightarrow n\mid N.
\tag{2.2}
\]

Since `P>N^{1/2}`, a fixed integer `N` has at most one prime divisor in the hard box `[P,2P]`. This is a lower-dimensional exceptional layer, not a positive-density modulus-dependent mask.

#### 2.4 Numerator gcd layers inside Irving

Gcds between the fixed numerator `a=Nh` and the reciprocal variables are exactly the gcd layers treated in Irving's own proof: `(ell,a)=u`, then `(m,a/u)=v`. They depend on `(h,ell,m,N)`, not on the running modulus `n`, and the transformed pair coefficients remain modulus-independent.

#### 2.5 Root numbers / centered character coordinate

Frozen G673 proves the exact nonprincipal reassembly

\[
K_n(x)=e_n(-Nx)+\frac1{n-1}.
\tag{2.3}
\]

Thus a normalized root number is not an additional coefficient available inside `Gamma_{n,h}` at the pre-Irving reciprocal stage. Its arithmetic content is already the explicit reciprocal kernel. The principal correction `1/(n-1)` is a separate fixed-power-small term, as hostile-certified in G747, and need not be sent through Irving.

#### 2.6 Hard-prime Vaughan reassembly

The hard `n` family is not left as an arbitrary grouped coefficient. G720/G635 certify the equality reassembly to a genuine von-Mangoldt/prime family, with the complementary Type-I contribution fixed-power negligible and proper hard prime powers negligible. On prime support, the remaining `log n` is a scalar one-variable factor. After absolute values it may be removed by partial summation or simply bounded by `O(log N)` before enlarging the prime moduli to all `n\asymp P`.

#### 2.7 Fixed target and original Route125 gcds

The target `N` is fixed throughout. Original Route125 gcd variables divide fixed physical factors or `N` and are restored through absolutely summable powers; they do not encode a new running-`n` arithmetic mask.

These cases exhaust the discrete layers listed in the hostile packet description. Hence the only nonexceptional `n`-dependence left outside (1.4) is smooth/local.

\[
\boxed{\text{Lemma G815.A proved.}}
\]

---

## 3. The remaining joint hard-`n` weight is smooth of fixed variation

After applying Vaughan to the giant prime coordinate and fixing one dyadic cell, write

\[
p=sm,
\qquad \ell=rs,
\qquad \ell m\asymp Q_0.
\tag{3.1}
\]

All arithmetic convolution/one-count data may be placed in a joint array

\[
D_h(r,s,m),
\tag{3.2}
\]

independent of `n`. G747 already hostile-certified that after grouping `rs=ell` these coefficients have only fixed-depth divisor/logarithmic growth and that the Type-I long variable has the required source-compatible shape, conditional only on the missing hard-modulus separation.

The remaining factor can be written on a normalized compact cell as

\[
F_h\!\left(\frac nP,\frac rR,\frac sS,\frac mM\right),
\tag{3.3}
\]

where `F_h` consists of the Route125 smooth/local amplitude, interval/share localizers and the Archimedean reciprocity factor

\[
\exp\!\left(2\pi i\frac{Nh}{rsmn}\right).
\tag{3.4}
\]

The crucial scale identity is

\[
\frac{NH}{Q_0P}=1.
\tag{3.5}
\]

Hence on `rsm\asymp Q_0`, `n\asymp P`, if `u=|h|/H`, then

\[
\left|\frac{Nh}{rsmn}\right|\ll u.
\tag{3.6}
\]

Every mixed logarithmic derivative of (3.4) of total order `j` is bounded by

\[
C_j(1+u)^j.
\tag{3.7}
\]

The concrete Route125 cutoffs are `C^{12}` (G583), and the already-normalized lift/share factors have bounded total variation after the G603 two-dimensional Abel transfer. Therefore the four theorem-facing normalized coordinates in (3.3) have Hardy--Krause variation

\[
V_{HK}(F_h)\ll (\log N)^{C_*}(1+|h|/H)^4
\tag{3.8}
\]

for some fixed `C_*`; in the concrete Abel normalization the smooth part itself contributes no new uncontrolled subpower factor.

This estimate needs only first mixed derivatives, not an arbitrary high-order Fourier truncation.

---

## 4. Exact Abel/Stieltjes projective separation

### Lemma G815.B — exact modulus-separation lemma

Let `F_h` be as in (3.3) and let `D_h(r,s,m)` be any fixed-depth arithmetic array independent of `n`. For the G721 Type-II cell, the weighted reciprocal sum

\[
\mathcal W_h
=
\sum_{n\asymp P}
\sum_{r,s,m}
D_h(r,s,m)
F_h(n/P,r/R,s/S,m/M)
 e_n(-Nh\overline{rsm})
\tag{4.1}
\]

is an exact Stieltjes superposition, with total measure mass

\[
\ll V_{HK}(F_h),
\tag{4.2}
\]

of sums in which

1. the `n` variable is restricted only to an interval inside the hard dyadic box;
2. the theorem-facing `(ell,m)` pair array, after `ell=rs`, is independent of `n`;
3. all one-count, prescribed-window, gcd and Vaughan arithmetic data remain inside that modulus-independent pair array;
4. the reciprocal phase remains exactly `e_n(-Nh\overline{ell m})`.

The analogous statement for Type I leaves the long `m` coefficient equal to `1` on an interval (up to the source-compatible logarithmic factor removed by one-dimensional Abel summation).

### Proof

Apply the standard multidimensional Abel/Stieltjes identity to the four normalized variables of `F_h`. Repeatedly in one coordinate,

\[
\sum_x a_xF(x)
=F(b)A(b)-\int A(t)\,dF(t),
\qquad
A(t)=\sum_{x\le t}a_x.
\tag{4.3}
\]

Iterating (4.3) produces finitely many boundary terms and Stieltjes integrals indexed by subsets of the four coordinates. Every partial sum is over a rectangle

\[
n\le n_0,\quad r\le r_0,\quad s\le s_0,\quad m\le m_0.
\tag{4.4}
\]

The total absolute Stieltjes mass is bounded by the Hardy--Krause variation (3.8).

For each fixed rectangle, aggregate `r,s` by their product `ell=rs`. The resulting coefficient

\[
\gamma_{\ell,m}^{(r_0,s_0,m_0;h)}
=
\sum_{rs=\ell\atop r\le r_0,s\le s_0}
D_h(r,s,m)
\tag{4.5}
\]

is independent of `n`. Deterministic one-count prevents representation inflation beyond the already-certified fixed-depth divisor/logarithmic coefficient bounds. Therefore G482's proof-level extension of Irving Lemma 3.2 applies to this joint pair array.

The `n` cutoff in (4.4) causes no source mismatch. Irving's own Lemma 3.2 proof converts its modulus sum to incomplete reciprocal sums over arbitrary endpoints `Q\le q<Q'` after summation by parts; the Fouvry--Shparlinski short-sum input is uniform in interval endpoints. G603 independently hostile-certified precisely this arbitrary-interval uniformity. Thus each Stieltjes atom has the same Irving power bound as the original dyadic cell.

For Type I, G747 has already certified that once hard-`n` dependence is removed, the deterministic residual data sit on the short/grouped side and the complementary long variable has only product support and smooth/log dependence. Abel in that long coordinate leaves a constant coefficient on an interval, exactly the situation allowed by Irving's Type-I lemma and its explicit comment that `ell m\asymp x` can be inserted by modifying the proof.

No approximation, discretization, or off-shell extension is used. Hence there is no error term to restore.

\[
\boxed{\text{Lemma G815.B proved.}}
\]

### Projective interpretation

Lemma G815.B is the bounded-variation analogue of the finite tensor decomposition requested by G747. Each Stieltjes atom is a rank-one `n`-interval factor times an `n`-independent pair array; the nuclear/projective mass is `V_HK(F_h)`. For Irving's linear estimate this is stronger than a literal finite-rank approximation because the theorem can be integrated against the variation measure directly.

---

## 5. Material-frequency restoration remains summable

Irving's fixed-numerator conductor factor on the G721 geometry is

\[
\left(1+\frac{|Nh|}{Q_0P}\right)^{1/2}
\ll (1+|h|/H)^{1/2}.
\tag{5.1}
\]

Combining (1.3), (3.8) and (5.1), the normalized material restoration is bounded by

\[
\frac1H
\sum_h
|c_h|
(1+|h|/H)^{4+1/2}
\ll 1,
\tag{5.2}
\]

because the tail exponent is

\[
-12+4+\frac12=-\frac{15}{2}<-1.
\tag{5.3}
\]

Thus one does not need to truncate the material family and then estimate an approximation error. The full `h` family is compatible with the exact projective separation.

Any additional fixed smooth one-variable factors or the hard-prime `log n` contribute at most a fixed power of `log N`. Such a factor is harmless on the compact fixed-power G721 range.

---

## 6. Irving Type II is now source-legal

For a synthetic Vaughan factor

\[
s=N^\delta,
\qquad \eta\le\delta\le\nu/2,
\]

G721 groups

\[
\ell=rs,
\qquad \theta=\lambda+\delta,
\qquad L=N^\theta,
\qquad M=N^{1/2-\theta}.
\tag{6.1}
\]

After Lemma G815.B every Stieltjes atom has a fixed numerator `a=|Nh|`, a running modulus `n`, and an `n`-independent joint pair array. This is exactly the hypothesis of G482-A applied to Irving's primary Lemma 3.2.

The two restored power exponents remain

\[
E_1=\beta+\frac14+\frac\theta2,
\qquad
E_2=\frac\beta2+\frac34-\frac\theta4,
\tag{6.2}
\]

with

\[
1-E_1=\frac{\nu-\theta}{2},
\qquad
1-E_2=\frac{\theta-\lambda}{4}=\frac\delta4.
\tag{6.3}
\]

The Stieltjes/projective cost is only `(log N)^{O(1)}`. On a fixed compact strip with fixed `eta>0`, (6.3) supplies a fixed power margin, so this cost is absorbed.

The physical prime restriction on `n` may now be enlarged **after** separation:

\[
\sum_{n\asymp P\atop n\ \mathrm{prime}}
|u(n)W_{Nh,n}|
\le
\|u\|_\infty
\sum_{n\asymp P}|W_{Nh,n}|,
\tag{6.4}
\]

or handled by the same partial-summation/Stieltjes argument. This is precisely the operation G747 correctly refused to permit before modulus separation.

---

## 7. Irving Type I is also repaired

For the Type-I synthetic factor `d\le U=N^\eta`, group

\[
\ell=rd.
\tag{7.1}
\]

Once Lemma G815.A has removed all arithmetic hard-`n` dependence and Lemma G815.B transfers the joint smooth amplitude, the long complementary variable has only an interval/product-support restriction and the logarithmic/smooth coefficient coming from Vaughan. One-dimensional Abel summation removes that factor and leaves the literal Type-I coefficient `beta_m=1` required by Irving.

The dangerous source term remains exactly the G747 ledger

\[
P^{3/2}L
\le
N^{3\beta/2+\lambda+\eta}
=N^{7\beta/2-1+\eta}.
\tag{7.2}
\]

For every compact

\[
K\Subset(9/16,4/7)
\]

choose `eta>0` with

\[
\eta<\min_{\beta\in K}
\left(2-\frac{7\beta}{2}\right).
\tag{7.3}
\]

Then (7.2) is below `N` by a fixed power. Again every fixed polylogarithmic separation cost is absorbed.

At `beta=4/7`, however,

\[
7\beta/2-1+\eta=1+\eta,
\tag{7.4}
\]

so G815 gives no endpoint theorem.

---

## 8. Exceptional and centered pieces remain harmless

G815 changes none of G747's already-passed cleanup.

- **Principal centering:** the `1/(n-1)` term in (2.3) loses a hard-modulus factor and is fixed-power below the physical target after restoration.
- **Hard primes dividing `N`:** at most one hard prime occurs; the nonprincipal reciprocal component is in fact zero there under the exact character identity.
- **Proper powers in the giant-prime `Lambda` extension:** G747's exponent is
  \[
  2\beta-\frac14<1
  \]
  throughout the full strict strip.
- **Material zero mode:** remains outside the nonzero reciprocal argument and is not reopened.
- **Möbius/kappa/root-number chronology:** no sign is reused after a positive norm. The residual sign is kept in the one-copy coefficient until Irving's absolute modulus average; root numbers have already been exactly reassembled into the reciprocal kernel.

No target averaging is introduced.

---

## 9. Repaired interior theorem

### Theorem G815.C — repaired G721 modulus interface

Fix a compact

\[
K\Subset(9/16,4/7).
\]

On every deterministic prescribed-seven-window J=7 equality component in the G721 ancestry, fix the legal central/share cell and apply Vaughan to the unique giant-prime coordinate as in G721. Then, after the exact equality-specific Abel/Stieltjes separation of Lemma G815.B, every Type-II theorem-facing coefficient array is independent of Irving's running hard modulus, every Type-I long coefficient has source-compatible constant/smooth interval form, and the total separation/restoration mass is at most a fixed power of `log N` after the normalized material sum.

Consequently the Irving Type-I/II bounds used by G721 are source-legal on these cells. Combining with G747's independently checked exponent ledger gives a fixed power `delta_K>0` such that the repaired component is

\[
\ll_K N^{1-\delta_K}(\log N)^{C_K},
\tag{9.1}
\]

hence

\[
\boxed{o(N/\log N).}
\tag{9.2}
\]

The theorem does not include `beta=4/7` and does not extend above `4/7`.

**Classification:** `proved_lemma / repaired component theorem`, conditional only on the frozen G721/G747 geometry and already-certified upstream equality normalization cited here. Because G815 itself supplies the previously missing lemma, Route370 should undergo one fresh hostile integration replay before being labeled hostile-certified.

---

## 10. Why this does not contradict G747 or G722

G747's block was correct because no equality-specific decomposition had been written. G815 supplies that missing proof; it does not reinterpret an arbitrary `gamma_{n,ell,m}` as legal.

G722's warning that the full physical weight is a genuine joint mask also remains correct. G815 does **not** factor the arithmetic `(ell,m)` array into separate one-variable sequences. G482-A allows an arbitrary bounded/fixed-divisor-growth **joint pair array**. The only separation required here is between the running theorem modulus `n` and that pair array, and that is exactly what the Stieltjes decomposition achieves.

Likewise G776's Stage-B shell replacement is not imported into the linear argument. In G815 the modular reciprocal phase does not cancel and is not replaced off shell. It is retained as Irving's oscillatory kernel. Only the smooth/local amplitude is Abel-separated.

---

## 11. Diagnostic checker

`outputs/G815/CHECKER.py` verifies with exact rational arithmetic:

- the G747 Type-II identities (6.3) on representative interior points;
- the limiting Type-I frontier is exactly `beta=4/7` at `eta=0`;
- Type I is supercritical above `4/7`;
- `nu/2-lambda` vanishes only at the hostile top `7/12` and is positive at `4/7`;
- the material exponent after four Abel derivatives plus Irving's square-root conductor factor is `-15/2<-1`.

Output:

```text
G815_DIAGNOSTICS_PASS
typeI_frontier_beta= 4/7
material_weight_exponent= -15/2
```

The finite computation is diagnostic only; the Abel/Stieltjes lemma and arithmetic inventory are the proof.

---

## 12. Primary-source gate and provenance

Primary source read directly:

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372, cached primary TeX SHA-256  
  `23B836B587BC53733BAA04A97F37615CF9C96AD5095E58E7E00642F9CA2F4C8E`.

The source proof of Lemma 3.2 was inspected at the exact Cauchy/reordering/summation-by-parts step. It confirms that modulus-independence of the pair coefficient is essential and that the resulting reciprocal modulus sum is already treated on arbitrary interval endpoints. The Type-I lemma and its `beta_m=1` hypothesis were also read directly. A current arXiv check on 2026-09-01 found arXiv:1301.6372 live with no withdrawal notice surfaced.

Frozen/project inputs used directly include:

- `00_RESEARCH_PROTOCOL.md`:  
  `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- `tasks/G815.md`:  
  `83768776099F341FF63E588779B1D130233B77123F332C8F6A3D1F943BD0C09A`;
- G721 RESULT:  
  `921B216B9B0B68BCA7A15799C535DB3A338041B9F7CDAC729DEB9D73D75D80F4`;
- G747 RESULT:  
  `AEB72105248476EDF0E7797958B521A4145756A0C97FCA6692184EF8B71FA371`;
- G776 RESULT:  
  `13124926D45D12829DEAA27641EB6CCCC7D74237BF2D97366FF72D5576D827D9`;
- G583 RESULT:  
  `6C99D57D7EEB1EB3A689A5EB508E13EA616ACD435F92117D6C034875C983DE1B`;
- G482, G528, G550, G562, G603, G635, G645, G673, G706 and G720 were read for the exact packet chronology, smooth/Abel normalization, one-count, hard-prime reassembly and gcd/root-number guardrails.

No withdrawn/corrected theorem is used positively. No Lean/lake command was used. No push was performed. All G815 writes are under `outputs/G815/`.

---

## 13. Claim table

| Item | G815 status |
|---|---|
| G747 diagnosis that arbitrary `n`-dependent arrays break Irving | **CONFIRMED / primary source** |
| Reciprocal phase retained as Irving kernel | **EXACT** |
| deterministic J=7 one-count independent of hard `n` | **PROVED from physical selector chronology** |
| `(n,rsm)=1` on physical scales | **PROVED** |
| `n|Nh` exceptional layer | **at most one hard prime / harmless** |
| root-number dependence outside reciprocal kernel | **none after exact reassembly** |
| remaining hard-`n` dependence | **smooth/local only** |
| smooth hard-`n` projective separation | **PROVED exactly by multidimensional Abel/Stieltjes** |
| projective variation mass | **fixed polylog; material-weight summable** |
| Type-II pair array independent of `n` | **PROVED** |
| Type-I long coefficient source-compatible after Abel | **PROVED / inherited G747 structure check** |
| Irving interval truncations | **PASS / primary proof + G603** |
| G721 interior exponent ledger | **PASS / G747 hostile audit** |
| repaired J=7 range `K subset (9/16,4/7)` | **PROVED at this interface; fresh hostile integration replay recommended** |
| `beta=4/7` | **OPEN** |
| `beta>4/7` | **not improved by G815** |
| whole U1 equality | **OPEN** |
| Goldbach conjecture | **OPEN** |

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
