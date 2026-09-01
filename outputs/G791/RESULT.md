# G791 RESULT — corrected cross-Omega hard-divisor covariance after principal/boundary deletion

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g791-260901`  
Logical session: `s_74306dc13cdb723a8d1b31f7`

## Verdict

\[
\boxed{\textbf{NEW EXACT CHARACTER-CONDUCTOR FACTORIZATION + SHARP SWITCHING/RAMARÉ NO-GO; NO UNRESTRICTED }L^{-\delta}\textbf{ THEOREM}}
\]

G791 starts from hostile-certified Route371 and the frozen/hash-valid G740 correction. It deletes, exactly in G740's permitted scope, the smooth conductor-only `mu/phi` principal mode and keeps the explicit prime-`d` boundary separate. On the remaining composite hard incidence it obtains a useful exact reformulation, but not the requested fixed negative logarithm.

The main new exact observation is that on each clean corrected cross-conductor `(G,w)` slice, the post-boundary hard coefficient is literally a fixed state constant times `mu(d)`. Centering the congruence and expanding in Dirichlet characters therefore gives

\[
\boxed{
\sum_{d}^{sf}\mu(d)W(d/D)
\left(1_{d\mid N-x}-\frac1{\phi(d)}\right)
=
\sum_{\substack{r>1\\r\ sf}}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi^*\ (\mathrm{mod}\ r)}^{*}
\chi^*(x)\overline{\chi^*(N)}
\sum_{\substack{b\ sf\\(b,rNx)=1}}
\frac{\mu(b)}{\phi(b)}W(rb/D),
}
\tag{791.1}
\]

on the unit face, where the inner sum runs over the **character-induction lift** `b=d/r`. This `b` is a new coordinate and must not be confused with the physical G718 inducing lift. Formula (791.1) is simply the exact grouping of every nonprincipal character modulo squarefree `d` by its primitive conductor; no sign has been reused and no positive norm has yet been taken.

This sharpens the obstruction. A long character-induction lift has a genuine smooth `mu/phi` direction, but the exact full packet also carries the `b`-dependent unit/descendant masks. More importantly, the near-primitive character collar `r\asymp d` has `b=N^{o(1)}` and therefore has no long Möbius coordinate to average. That collar is still at the conductor-square geometry

\[
J P^2=Q^2=N,\qquad d\asymp Q,
\]

and ordinary positive character moments are precisely critical there.

Three tempting mechanisms do not close the collar.

1. **Signed divisor switching is self-dual in the hard worst-case scale.** The exact full-tail identity
   \[
   \sum_{\substack{d\mid M\\d>U}}\mu(d)
   =-\sum_{\substack{d\mid M\\d\le U}}\mu(d)
   \]
   is useful only when it moves the relevant divisor family to a substantially shorter range. In the allowed hard subrange `|M|=|N-jp_1p_2|\asymp Q^2` and `d\asymp Q`, the complementary divisor `e=M/d` is again `\asymp Q`. A dyadic `Q` shell is therefore self-dual. No uniform fixed logarithm follows from switching alone.

2. **Ramaré's displayed `1/log d` is exactly paid back by the designated-prime partition.** For squarefree `d`,
   \[
   \mu(d)\log d=-\sum_{p\mid d}\mu(d/p)\log p.
   \]
   Since `\sum_{p\mid d}\log p=\log d`, taking absolute values, a positive norm, or otherwise losing the relative `p`-terms reproduces unit mass. A logarithm can arise only from a genuinely signed bilinear theorem in `(p,d/p)` coupled to `(j,p_1,p_2)` before positivity.

3. **Known Titchmarsh/AP results do not directly match the packet.** Assing--Blomer--Li provide very strong uniformity in a long additive shift, but their prime-in-AP input is a one-prime theorem with modulus only slightly beyond the square root of that prime scale, and their ternary shifted-convolution theorem has a cusp-form coefficient rather than the present prime-prime-hard-divisor/Möbius modulus structure. Maynard's `x^{3/5-\epsilon}` result requires triply well-factorable modulus weights and a fixed residue; the exact localized `mu(d)` shell has not been shown to satisfy that factorability, and the G791 target residue/sequence is not the theorem's fixed one-prime setup.

There is, however, a concrete modern endpoint worth preserving. Blomer--Pascadi (arXiv:2607.24311, Theorem 1.1) prove a bilinear Kloosterman bound for **all moduli**. If a source-legal transform could convert the surviving G791 collar into one coherent bilinear Kloosterman form of modulus `c\asymp Q` and prime lengths `P=c^\beta`, then their theorem is power-saving throughout every compact M2 strip

\[
\frac47<\beta<\frac7{12}.
\]

Indeed the three saving margins in their displayed theorem become

\[
\frac3{32}-\frac\beta8,
\qquad
\frac3{16}-\frac{5\beta}{16},
\qquad
\frac7{18}-\frac{2\beta}{3},
\tag{791.2}
\]

which are all positive for `4/7<beta<7/12`; at `beta=4/7` the minimum is `1/126`, while the third margin vanishes only at the upper endpoint `7/12`. Thus the analytic endpoint has more than enough room **if** the exact coherent transfer is built. G791 does not possess that transfer: completing a prime variable creates a full additive Fourier vector/Kloosterman shell, and splitting that vector or the `d` family into independent positive blocks loses exactly the cross-conductor Möbius interference that this task is required to preserve.

Accordingly the requested unrestricted theorem is not proved.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen corrected starting packet

Route371/G718 gives, at fixed physical `(q,j)`,

\[
G=(q,j),\qquad R_0=q/G,
\]

with exact states

\[
v\mid G,\qquad w\mid R_0,
\]

and

\[
s_{\rm phys}=(G/v)w,\qquad d=R_0/w,\qquad r_{\rm phys}=vd,
\qquad j=vk.
\]

The true incidence modulus is `d`, while the physical reduced modulus is `wd`. The exact state coefficient is

\[
\omega_{v,w}
=\frac{\mu(R_0)}G\frac{\mu(v)v}{w\phi(v)\phi(w)}.
\tag{791.3}
\]

G740 then sums all primitive-conductor `Omega` sectors. Put

\[
F(G)=\frac{\mu(G)}{\phi(G)}.
\]

For `d>1`,

\[
S_G(d)=
\begin{cases}
F(G),&d\text{ composite},\\
F(G)-1,&d\text{ prime}.
\end{cases}
\tag{791.4}
\]

The `d=1` state is killed by the centered projector. Thus the corrected composite packet is an all-`d` shell plus an explicit prime-`d` correction, not an exact cancellation.

G740 also proves that the clean smooth conductor-only principal mode is arbitrary-log small and that the composite restriction leaves an explicit prime-boundary `O(1/log)` remainder. G791 therefore treats these as already separated components and does **not** transfer that smooth Mertens estimate to the hard incidence.

**Classification:** frozen/hash-validated Route371 + G718 + G740 input.

---

## 2. Post-boundary hard coefficient really carries one `mu(d)` sign

Fix a clean cross-conductor slice `(G,w)` and vary the composite true incidence modulus `d`, so

\[
R_0=wd,
\qquad (G,w d)=1
\]

on the squarefree unit support. From (791.3)--(791.4), after the `v`-sum the composite-`d` coefficient is

\[
\frac{\mu(R_0)}G\frac{F(G)}{w\phi(w)}.
\]

Since `R_0=wd` is squarefree,

\[
\mu(R_0)=\mu(w)\mu(d),
\]

hence

\[
\boxed{
\frac{\mu(R_0)}G\frac{F(G)}{w\phi(w)}
= C(G,w)\,\mu(d),
}
\tag{791.5}
\]

where

\[
C(G,w)=
\frac{\mu(G)\mu(w)}{G\phi(G)w\phi(w)}.
\tag{791.6}
\]

There is no contradiction with G740's warning that at **fixed `q`** there is no independent `w`-sign: (791.5) varies physical conductors by varying `d` while `G,w` are held as coordinates. It uses the physical Möbius sign exactly once.

This isolates the genuine surviving cross-conductor sign after the smooth principal and prime-boundary pieces are removed.

**Classification:** `proved_lemma`, exact finite multiplicative algebra.

---

## 3. Exact centered character-covariance identity

Let

\[
x=jp_1p_2,
\qquad M=N-x.
\]

On a clean unit face with

\[
(d,Nx)=1,
\]

orthogonality of Dirichlet characters gives

\[
1_{d\mid M}
=\frac1{\phi(d)}
\sum_{\chi\ (\mathrm{mod}\ d)}
\chi(x)\overline{\chi(N)}.
\]

Therefore the centered hard projector is exactly

\[
\boxed{
\Delta_d(x;N)
:=1_{d\mid N-x}-\frac1{\phi(d)}
=\frac1{\phi(d)}
\sum_{\substack{\chi\ (\mathrm{mod}\ d)\\\chi\ne\chi_0}}
\chi(x)\overline{\chi(N)}.
}
\tag{791.7}
\]

This is the correct character-covariance interface after the principal mode is removed. It is linear and keeps `mu(d)` outside the character sum. No Cauchy--Schwarz or positive norm has yet erased it.

For the full Route249/G571 descendants the same operation must be made only after stripping the exact target gcd and retaining the `a,t,c,m,w` masks. G791 does not replace those descendants by the clean unit face.

**Classification:** `proved_lemma` on the stated clean unit face; descendant restoration remains mandatory.

---

## 4. New exact primitive-character-conductor factorization

Every character modulo squarefree `d` is induced from a unique primitive character of conductor `r\mid d`. Write

\[
d=rb,
\qquad (r,b)=1,
\]

where `b` is the **character-induction lift**. This `b` is not the physical G718 lift `s_phys` and not the passive physical factor `w`.

For `(d,Nx)=1`, an induced character takes the same value on `Nx` as its primitive source. Since

\[
\frac{\mu(rb)}{\phi(rb)}
=\frac{\mu(r)}{\phi(r)}\frac{\mu(b)}{\phi(b)},
\]

substituting (791.7) and grouping by primitive conductor yields the exact identity (791.1):

\[
\begin{aligned}
&\sum_{d}^{sf}\mu(d)W(d/D)\Delta_d(x;N)\\
&=\sum_{\substack{r>1\\r\ sf}}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi^*\ (\mathrm{mod}\ r)}^{*}
\chi^*(x)\overline{\chi^*(N)}
\sum_{\substack{b\ sf\\(b,rNx)=1}}
\frac{\mu(b)}{\phi(b)}W(rb/D).
\end{aligned}
\tag{791.8}
\]

The identity is useful for two reasons.

First, it shows exactly where any second smooth Möbius direction would have to live: in the character-induction lift `b`. If `b` had a long clean smooth range independent of the physical variables, the G740 `mu/phi` Mertens lemma would become relevant again.

Second, it shows why this does not by itself close the task. The literal unit condition introduces `(b,Nx)=1`, inherited descendants add further `b`-dependent masks after reparameterization, and the hard near-primitive character collar has

\[
b=D/r=N^{o(1)}
\]

(or bounded/polylogarithmic `b`). There is then no long `b`-sum from which an arbitrary negative logarithm can be extracted.

Thus (791.8) is a sharper localization of the wall: **after all clean long induction-lift pieces are separated, one still needs covariance for primitive characters with conductor essentially the hard modulus.**

G791 deliberately does not claim a uniform rough/coprimality-restricted Mertens theorem strong enough to delete every long-`b` descendant mask; that would be an additional analytic input not proved here.

**Classification:** exact `proved_lemma` for the reindexing; analytic deletion of all masked long-`b` pieces is `open`.

---

## 5. Why divisor switching does not supply a uniform gain

For every integer `M>1`, Möbius inversion gives

\[
\sum_{d\mid M}\mu(d)=0.
\]

Hence for any threshold `U`,

\[
\boxed{
\sum_{\substack{d\mid M\\d>U}}\mu(d)
=-\sum_{\substack{d\mid M\\d\le U}}\mu(d).
}
\tag{791.9}
\]

This is the signed divisor-switching identity one would like to exploit.

However the G791 family is not an unrestricted tail. It is a smooth/localized shell with

\[
d\asymp Q,
\qquad M=N-jp_1p_2,
\qquad JP^2=Q^2.
\]

On the hard allowed subrange

\[
|M|\asymp Q^2,
\]

putting `e=|M|/d` gives

\[
\boxed{d\asymp Q\quad\Longrightarrow\quad e\asymp Q.}
\tag{791.10}
\]

Thus the central `Q`-shell is self-dual. Switching can help subranges where `|M|` is substantially smaller than `Q^2`, but a theorem uniform in fixed adversarial `N` must still control the self-dual bulk. No fixed power or fixed logarithm is created by (791.9) in that bulk.

Also, a smooth dyadic weight `W(d/Q)` does not turn under (791.9) into the same weight on a shorter range: after `d e=M` it becomes `W(M/(eQ))`, still concentrated at `e\asymp Q` when `M\asymp Q^2`.

**Classification:** exact algebra plus scale obstruction; not a lower bound for the signed physical packet.

---

## 6. Ramaré one-count decomposition: where the apparent logarithm goes

For squarefree `d>1`,

\[
\boxed{
\mu(d)=-\frac1{\omega(d)}\sum_{p\mid d}\mu(d/p)
}
\tag{791.11}
\]

and

\[
\boxed{
\mu(d)\log d
=-\sum_{p\mid d}\mu(d/p)\log p.
}
\tag{791.12}
\]

On `d\asymp Q`, (791.12) can be written schematically as

\[
\mu(d)
=-\frac1{\log Q}
\sum_{p\mid d}\mu(d/p)\log p
+O\!\left(\frac1{\log Q}\right)
\]

with the harmless localizer correction made exactly if desired. But the partition weights satisfy

\[
\sum_{p\mid d}\frac{\log p}{\log d}=1.
\tag{791.13}
\]

Therefore triangle summation, Cauchy--Schwarz, or any positive treatment of the designated-prime pieces gives back unit mass. The visible factor `1/log Q` is **not** a free saving.

The only viable use of (791.12) is to retain the relative signs and prove a new bilinear cancellation theorem for

\[
d=pe,
\qquad
\mu(e)\log p,
\]

jointly with the fixed-target congruence

\[
pe\mid N-jp_1p_2.
\]

That theorem would be a genuine new input; no theorem inspected by G791 supplies it in the required uniform coefficient class.

**Classification:** exact one-count no-free-lunch lemma.

---

## 7. Character covariance remains at the conductor-square wall

On the clean unit face, (791.7) converts the hard core into a trilinear character covariance. With schematic legal coefficient sums

\[
A_j(\chi)=\sum_{j\asymp J}a_j\chi(j),
\qquad
B_i(\chi)=\sum_{p_i\asymp P}b_{i,p_i}\chi(p_i),
\]

one encounters

\[
\boxed{
\frac{\mu(d)}{\phi(d)}
\sum_{\chi\ne\chi_0}
A_j(\chi)B_1(\chi)B_2(\chi)\overline{\chi(N)}.
}
\tag{791.14}
\]

The exact M2 relation is

\[
J=Q/H,
\qquad P^2=QH,
\qquad
\boxed{JP^2=Q^2},
\qquad d\asymp Q.
\tag{791.15}
\]

Thus the total multiplicative length is the conductor square. This is exactly the critical geometry already certified by Route249/G571 and G711. Passing from (791.14) to positive separate character moments erases `mu(d)` across moduli and does not create the missing negative logarithm.

Individual Burgess/Pólya--Vinogradov cancellation is not the right scale cure: the `1/phi(d)` character average contains about `d` characters, and recovering the congruence density needs covariance across the three physical variables and the modulus family, not merely a pointwise saving for each single character sum.

**Classification:** exact reformulation + frozen conductor-square no-go input.

---

## 8. Direct primary-source check: uniform Titchmarsh does not attach as stated

G791 inspected the primary source

- Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915.

Their Theorem 1.1 gives arbitrary-log error uniformly for long additive shifts in the classical one-prime Titchmarsh divisor problem. Their Theorem 2.1 is a strong primes-in-progressions mean-value theorem with modulus slightly beyond the square-root of the **single prime scale**, with structured residue parameters. Their Theorem 2.5 is a uniform shifted-convolution estimate for a cusp-form Hecke coefficient at `rklm+f`.

These results confirm that a long shift `N` is not, by itself, fatal. But none is a theorem for

\[
\sum_{d\asymp Q}\mu(d)
\sum_{j\asymp J}
\sum_{p_1,p_2\asymp P}
1_{d\mid N-jp_1p_2}
\tag{791.16}
\]

with the exact cross-conductor sign, two prime restrictions, and inherited descendants. In particular, taking the single-prime scale as `P` leaves `d\asymp Q=P^{1/\beta}`, far beyond the modulus range of Theorem 2.1. Theorem 2.5 has the wrong arithmetic coefficient and does not supply arbitrary prime-supported tensor coefficients.

Hence ABL is useful evidence for the *type* of centered dispersion desired, but it is not a positive attachment to G791.

**Classification:** primary-source comparison/no-go; no imported estimate used to close the packet.

---

## 9. Direct primary-source check: well-factorable AP estimates do not attach

G791 inspected the primary source

- James Maynard, *Primes in arithmetic progressions to large moduli II: Well-factorable estimates*, arXiv:2006.07088.

Theorem 1.1 reaches moduli `Q<=x^{3/5-epsilon}` for **triply well-factorable** modulus weights. The introduction explicitly formulates the gain for a fixed bounded residue such as `1` or `2`, and the theorem's implied constant depends on the fixed integer `a`. Theorem 1.2 reaches `x^{7/12-epsilon}` for a special well-factorable upper-bound linear-sieve weight.

Ramaré's identity (791.12) does not prove that the exact localized coefficient

\[
\mu(d)W(d/Q)
\]

is triply well-factorable in Maynard's sense, which requires a bounded convolution factorization for **every** prescribed factorization of the level. Nor does G791 reduce the physical sequence `jp_1p_2` to Maynard's one-prime fixed-residue setup.

Therefore the attractive `3/5` and `7/12` exponents cannot be imported merely by naming the Möbius shell “factorable.”

**Classification:** primary-source hypothesis audit/no-go.

---

## 10. A concrete 2026 endpoint if a coherent Kloosterman transfer is found

G791 directly inspected the primary arXiv version

- Valentin Blomer, Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (27 Jul 2026).

Their Theorem 1.1 gives, for every modulus `c`, arbitrary sequences on two intervals of length at most `L<=c`, a bound of the form

\[
\|\alpha\|\|\beta\|c^{1+o(1)}
\left(
\frac{L^{1/8}}{c^{3/32}}
+\frac{L^{5/16}}{c^{3/16}}
+\frac{L^{2/3}}{c^{7/18}}
\right)
\tag{791.17}
\]

for a bilinear form in classical Kloosterman sums `S(am,n;c)` (with the theorem's coprimality condition).

If `c\asymp Q` and `L=P=Q^\beta`, the three exponents of `Q` inside the parenthesis are negative precisely by the margins (791.2). On a compact M2 strip bounded away from `beta=7/12`, the minimum margin is a fixed positive power. Since `beta>4/7>13/28`, the lower nontriviality threshold is also safely passed.

This gives a sharply quantified successor opportunity:

> **Coherent Kloosterman transfer target.** Derive from the exact post-G740 hard shell, before any positive direct-sum decomposition, a bounded number of bilinear forms of the exact Blomer--Pascadi shape with modulus `d\asymp Q`, both effective lengths comparable to `P`, while keeping the external cross-`d` Möbius sign and the full `j`/descendant packet coherent.

If such a transfer had only `N^{o(1)}` losses, (791.17) would provide much more than one logarithm on every compact M2 beta strip.

G791 does **not** prove this transfer. Additive completion of a prime-supported reciprocal sum produces a full Fourier vector; the existing hard packet does not reduce to one isolated Kloosterman block. A positive blockwise norm would spend the exact coherence this task is trying to exploit.

**Classification:** primary-source conditional interface; not a proof of the G791 theorem.

---

## 11. Weakest remaining theorem after G791

After the G740 principal/boundary separation and the exact G791 reparameterizations, one sufficient target is the following.

For some fixed `delta>0`, uniformly for fixed adversarial even `N`, compact M2 beta strips, all legal Route249/G571 descendants and corrected G718 lift states, prove

\[
\boxed{
\sum_{G,w,\ldots} C(G,w,\ldots)
\sum_{\substack{d\asymp Q\\d\ \mathrm{composite}\ sf}}
\mu(d)W_{G,w,\ldots}(d/Q)
\sum_{j\asymp J}
\sum_{p_1,p_2\asymp P}
A_{G,w,\ldots}(j,p_1,p_2)
\Delta_d(jp_1p_2;N)
\ll Q^2(\log N)^{-\delta},
}
\tag{791.18}
\]

where every exact unit, target-gcd, numerator-gcd, physical-lift and one-count selector is retained and the physical cross-conductor Möbius sign is not replaced by an arbitrary coefficient.

Equivalent sharper interfaces are:

- a primitive-character-collar version of (791.8) for `r=d/N^{o(1)}` before positivity;
- a signed Ramaré bilinear theorem in `d=pe` retaining `mu(e)` across the physical variables;
- a centered Titchmarsh dispersion theorem for the multiplicative triple product `jp_1p_2` with a signed square-root-scale modulus family;
- the coherent Kloosterman transfer described in Section 10.

A theorem only for long character-induction lift `b`, only for small `|M|`, or only after a positive direct-sum norm does not cover the remaining collar.

---

## 12. Exact diagnostics

`outputs/G791/checker.py` verifies finite/exponent identities only. Its final output is

```text
PASS post-G740 composite hard coefficient = constant * mu(d)
PASS mu(d)/phi(d) primitive-conductor lift factorization
PASS Ramare one-count Mobius identity
PASS exact full-tail divisor switching identity
PASS model self-dual D-shell complement geometry for M=D^2
PASS BP Theorem 1.1 has power room for P=Q^beta on compact beta<7/12
ALL G791 EXACT/EXPONENT DIAGNOSTICS PASS
```

The finite tests are diagnostic, not evidence for an infinite covariance bound.

---

## 13. Claim ledger

| Claim | G791 status |
|---|---|
| Route371/G718 corrected mask-aware state used | **PASS / frozen input** |
| G740 RESULT hash/read-only validated | **PASS** |
| smooth principal `mu/phi` component re-proved for hard incidence | **NO; only G740's allowed smooth scope used** |
| explicit prime-`d` boundary kept separate | **PASS** |
| composite hard coefficient at fixed `(G,w)` is `C(G,w) mu(d)` across conductors | **PROVED** |
| centered character covariance (791.7) on clean unit face | **PROVED** |
| primitive-character-conductor factorization (791.8) | **PROVED** |
| character-induction lift `b` is the physical G718 lift | **NO; distinct coordinate** |
| all long-`b` masked descendants arbitrary-log negligible | **NOT PROVED** |
| divisor switching shortens every hard shell | **NO; self-dual for `|M|~Q^2,d~Q`** |
| Ramaré's `1/log d` is a free logarithm | **NO; exact one-count mass is 1** |
| Assing--Blomer--Li directly proves the G791 triple-product shell | **NO** |
| Maynard triply well-factorable theorem directly accepts `mu(d)W(d/Q)` | **NO** |
| Blomer--Pascadi has power room at `P=Q^beta`, `4/7<beta<7/12` | **YES, conditional interface only** |
| coherent transfer of G791 shell to their Kloosterman form | **OPEN** |
| unrestricted corrected hard covariance gains `L^-delta` | **OPEN** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 14. Provenance

Frozen/hash-validated project evidence used directly:

```text
13932C1B362D311156036537A44523213006537D391A0319A515038F140A354C  Route371 synthesis
56C500EF238421DA614BBEC9B87CA2EC7D64A234FAB2DFFC4D6E2F09A53DF485  G718 RESULT
CEC7C6AE13EB112132B0C478A5D8257E8E3D39A4704C77D885CC73CECF1D3A72  G740 RESULT
B559886FCB9B9B5B479F0961633E08CA2E9B5AB56BDC440225FB666B1AD69624  G571 RESULT
28299184BF3433BD08EF1CA9F6CAACF7791670A7ADFF25EE997928A14A0B1D76  G711 RESULT
```

Primary literature inspected directly for hypothesis matching/comparison:

```text
Assing--Blomer--Li, arXiv:2005.13915, Theorems 1.1, 2.1, 2.5.
Maynard, arXiv:2006.07088, Definitions 1--2, Theorems 1.1--1.2.
Blomer--Pascadi, arXiv:2607.24311, Theorem 1.1 and introductory nontriviality range.
```

No theorem from these papers is silently promoted beyond its printed hypotheses. G791's new proved statements are exact algebraic reparameterizations and scale/no-free-lunch lemmas; the 2026 Kloosterman estimate is recorded only as a conditional successor endpoint.

No target averaging was used. No Lean/lake command was run. No push was performed.

---

## Parent-facing bottom line

G791 does not find the missing logarithm, but it leaves the corrected M2 wall in a more rigid form.

After G740 removes the smooth principal mode and explicit prime boundary, the remaining cross-conductor composite coefficient is exactly `C(G,w) mu(d)`. Centering the hard congruence and grouping all nonprincipal characters by primitive conductor yields an exact second Möbius factorization `d=r b`. This shows that any long character-induction lift can only help before positivity; the literal near-primitive character collar `r~d` has no long lift and remains at `JP^2=d^2`.

Divisor switching is self-dual on the hard `|N-jp_1p_2|~Q^2, d~Q` subrange, and Ramaré's apparent `1/log` is exactly spent by its one-count prime partition unless a new signed bilinear theorem is supplied. Current uniform Titchmarsh and well-factorable prime-AP theorems do not match the exact triple-product/Möbius-modulus packet.

The strongest concrete successor interface found is the July 2026 Blomer--Pascadi all-modulus bilinear Kloosterman theorem: its exponent range contains the entire open M2 strip below `beta=7/12` with fixed power room on compact substrips. The missing step is now very explicit — a coherent, sign-preserving transfer from the corrected hard divisor/character covariance to that Kloosterman bilinear geometry without splitting the full prime Fourier vector or the conductor family into positive blocks.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
