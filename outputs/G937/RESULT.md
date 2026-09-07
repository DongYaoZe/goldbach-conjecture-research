# G937 RESULT — direct mask-aware h-Poisson attack on the M2 top `v=1` shell

Date: 2026-09-01  
Target: one fixed adversarial sufficiently large even integer `N`.  
Verdict:

\[
\boxed{\textbf{PARTIAL STRUCTURAL PASS / NO ONE-LOG CLOSURE}}
\]

The exact mask-aware h-Poisson coordinate is useful, but it does **not** produce the requested negative logarithm by itself. On the literal top projector shell `v=1` the exact common frequency is `j=k`, and the post-Poisson centered incidence is a sparse sampling of the centered semiprime residue function. Two exact facts then become decisive.

1. Centering the short `k`-selector removes only a **power-small fraction** of its `L^2` energy, because its support length is `J/d=s/H=o(1)` relative to the modulus.
2. If one takes Cauchy/any complete positive norm in `k`, the direct h-Poisson packet gives exactly the same `sqrt(d H V_d)` obstruction as the frozen G828 Parseval/Kuznetsov coordinate. Thus a positive norm in `k` is not a new route to the missing logarithm.

The Ramanujan mask is exact and must be kept, but it does not rescue the full top shell. The identity

\[
c_s(k)=\sum_{e\mid(s,k)} e\,\mu(s/e)
\]

opens the masked packet into a finite signed combination of the **same** centered incidence kernel at shortened frequencies `k=e\ell`; and the primitive-lift slice `s=1` has `c_1(k)=1`, so no mask cancellation exists there at all.

Therefore the sharp successor theorem is not another per-level Parseval estimate. It is a genuinely **linear signed cross-level covariance theorem**, retaining the physical `mu(d)` (and any other still-live external signs) through the `d`-sum before positivity, or an equally strong fixed-level semiprime-residue covariance theorem. No such one-log theorem is proved here.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Evidence gate

Load-bearing frozen/hash-valid project inputs used:

- G718: SHA-256 `56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485`;
- G789: SHA-256 `989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c`;
- G869: SHA-256 `408b5db7dee69b4ce8052cda5b201d367076011b3cae30938877b66db47de57b`.

G932 was available only as a writable, unhashed sibling result at the dependency check. It was read as **provisional comparison evidence only** and is not used to prove any G937 lemma.

No external analytic theorem is used positively in G937. The new statements are exact Fourier/CRT/Ramanujan algebra and elementary Hilbert-space identities. Therefore no new literature theorem needs to be imported into the proof.

No target averaging is used.

---

## 2. Exact `v=1` mask-aware Poisson state

Use the frozen G718 clean notation

\[
q=sr,\qquad r=vd,
\]

with inducing lift `s`, projector divisor `v`, true incidence modulus `d`, and physical two-prime product

\[
u=p_1p_2.
\]

The task asks for the top projector shell

\[
\boxed{v=1,\qquad r=d.}
\]

Before h-Poisson, the exact masked h-sum is

\[
\sum_{h\in\mathbb Z\atop(h,s)=1}
W(h/H)
 e_d\!\left(Nh\overline{s u}\right).
\tag{2.1}
\]

For `(d,s)=1`, the finite Fourier transform is exactly

\[
\sum_{x\bmod ds\atop(x,s)=1}
 e_d(Ax)e_{ds}(-kx)
=
 d\,1_{k\equiv As\ (d)}\,c_s(k).
\tag{2.2}
\]

With

\[
A\equiv N\overline{s u}\pmod d,
\]

(2.2) gives

\[
\boxed{k\equiv N\overline u\pmod d}
\quad\Longleftrightarrow\quad
\boxed{d\mid N-ku.}
\tag{2.3}
\]

Hence h-Poisson yields

\[
\boxed{
\frac Hs
\sum_{k\in\mathbb Z}
\widehat W\!\left(\frac{Hk}{ds}\right)
 c_s(k)
 1_{d\mid N-kp_1p_2}.
}
\tag{2.4}
\]

The common frequency is therefore

\[
\boxed{j=vk=k,}
\tag{2.5}
\]

not `sk`.

The localizer gives the frequency scale

\[
J\asymp\frac{ds}{H}=\frac qH\asymp\frac QH.
\tag{2.6}
\]

Since the near-primitive lift satisfies `s<=L^B` while `H=Q^{\eta+o(1)}` with `eta>0`,

\[
\boxed{\frac Jd\asymp\frac sH=Q^{-\eta+o(1)}.}
\tag{2.7}
\]

Thus the physical `k` interval is far shorter than one modulus `d`.

After factoring the common Poisson amplitude `H`, the exact G718 state coefficient on `v=1` is

\[
\boxed{
\frac{\mu(d)c_s(k)}{s\phi(s)}.
}
\tag{2.8}
\]

The `mu(d)` is the physical primitive-conductor sign. The sign hidden inside `c_s(k)` is the later Ramanujan-mask sign; it is **not** a resurrection of the old inducing-lift Möbius sign.

**Classification:** exact proved re-specialization of frozen G718.

---

## 3. Exact centered semiprime-incidence form

Let the separated physical prime weights be `b_1,b_2` and define, on the unit group modulo `d`,

\[
F_d(a)
:=
\sum_{p_1p_2\equiv a\ (d)}b_1(p_1)b_2(p_2),
\tag{3.1}
\]

\[
T_d:=\sum_{p_1,p_2}b_1(p_1)b_2(p_2),
\tag{3.2}
\]

and

\[
\boxed{
F_d^\circ(a):=F_d(a)-\frac{T_d}{\phi(d)}.
}
\tag{3.3}
\]

On exact unit support, (2.3) is equivalent to

\[
p_1p_2\equiv N\overline k\pmod d.
\tag{3.4}
\]

Therefore one separated top state, after the common `H` factor is removed, is exactly

\[
\boxed{
\mathscr T_{s,d}^{\circ}
=
\frac{\mu(d)}{s\phi(s)}
\sum_{k\atop(k,d)=1}
 c_s(k)
 W_{s,d}(k)
 F_d^\circ(N\overline k),
}
\tag{3.5}
\]

where

\[
W_{s,d}(k)=\widehat W(Hk/(ds))
\]

may also absorb the already-separated smooth localizer factors.

This is the literal direct h-Poisson object requested by G937. It preserves:

- the fixed adversarial target `N`;
- the physical conductor sign `mu(d)`;
- the Ramanujan mask `c_s(k)`;
- the true incidence modulus `d`;
- the one-count of the physical prime pair;
- the common frequency `j=k`.

No positive norm has yet been taken.

**Classification:** new exact presentation of the frozen mask-aware state.

---

## 4. Exact character dual: the coordinate change does not erase the old covariance

Multiplicative orthogonality gives

\[
F_d^\circ(a)
=
\frac1{\phi(d)}
\sum_{\chi\bmod d\atop\chi\ne\chi_0}
\overline{\chi(a)}
P_1(\chi)P_2(\chi),
\tag{4.1}
\]

where

\[
P_i(\chi)=\sum_{p}b_i(p)\chi(p).
\tag{4.2}
\]

Insert `a=N\overline k` into (4.1). Since

\[
\overline{\chi(N\overline k)}
=
\overline{\chi(N)}\chi(k),
\]

(3.5) becomes

\[
\boxed{
\mathscr T_{s,d}^{\circ}
=
\frac{\mu(d)}{s\phi(s)\phi(d)}
\sum_{\chi\ne\chi_0}
\overline{\chi(N)}
P_1(\chi)P_2(\chi)
K_{s,d}(\chi),
}
\tag{4.3}
\]

with

\[
K_{s,d}(\chi)
:=
\sum_k c_s(k)W_{s,d}(k)\chi(k).
\tag{4.4}
\]

Thus exact h-Poisson has not made the same-character covariance disappear. It has merely converted the physical short `h`-polynomial into the dual short `k`-polynomial `K_{s,d}` while preserving the level sign `mu(d)`.

This is useful because it identifies the only possible new resource: remain **linear across levels** and use the `mu(d)` covariance before taking a positive `d`-norm.

**Classification:** exact algebra.

---

## 5. New obstruction lemma: centering barely changes the short selector energy

The direct coordinate suggests that the principal subtraction in `F_d^circ` might create a large gain because the `k` interval is short. The opposite is true at the level of ambient energy.

### Lemma 5.1 — sparse-selector centering identity

Let `K` be any set of unit integers whose residues modulo `d` are distinct, and let `a_k` be arbitrary complex coefficients. Define on the reduced residue group

\[
D(r)
:=
\sum_{k\in K}a_k
\left(1_{r=N\overline k\ (d)}-\frac1{\phi(d)}\right).
\tag{5.1}
\]

Multiplication by `N` and inversion permute the unit group, so the sampled residues `N\overline k` are distinct. Then exactly

\[
\boxed{
\sum_{r\bmod d}^{*}|D(r)|^2
=
\sum_{k\in K}|a_k|^2
-
\frac{|\sum_{k\in K}a_k|^2}{\phi(d)}.
}
\tag{5.2}
\]

#### Proof

The vector before centering has one coefficient `a_k` on each of the distinct sampled residues and zero elsewhere. Subtracting its projection onto the constant vector removes exactly

\[
|\sum a_k|^2/\phi(d).
\]

This proves (5.2). `square`

By Cauchy,

\[
|\sum a_k|^2
\le |K|\sum|a_k|^2,
\]

hence

\[
\sum_r^*|D(r)|^2
\ge
\left(1-\frac{|K|}{\phi(d)}\right)
\sum|a_k|^2.
\tag{5.3}
\]

For the physical G937 interval,

\[
|K|\ll J,
\qquad
\frac{J}{\phi(d)}
\ll
\frac sH\frac d{\phi(d)}
=
Q^{-\eta+o(1)}.
\tag{5.4}
\]

Therefore

\[
\boxed{
\sum_r^*|D(r)|^2
=
\left(1-Q^{-\eta+o(1)}\right)
\sum_k|a_k|^2
}
\tag{5.5}
\]

in the hostile uniform sense needed here.

This applies with

\[
a_k=c_s(k)W_{s,d}(k).
\]

So exact principal centering removes only a power-small **fraction** of the short-selector energy. In particular, it cannot manufacture a negative logarithm in any proof that then uses only a complete `L^2` norm.

For `s>1` the Ramanujan sum may make `sum a_k` even smaller, which only makes the centered energy closer to the full energy. Thus Ramanujan mean-zero is not a hidden spectral gap in this coordinate.

**Classification:** **NEW PROVED LEMMA**.

---

## 6. Any Cauchy in `k` reproduces the G828 barrier exactly

Define the centered semiprime variance

\[
\boxed{
V_d:=\sum_{r\bmod d}^{*}|F_d^\circ(r)|^2.
}
\tag{6.1}
\]

From (3.5), before using the cross-level `mu(d)` sign,

\[
\left|
\sum_k a_k F_d^\circ(N\overline k)
\right|^2
\le
\left(\sum_k|a_k|^2\right)V_d.
\tag{6.2}
\]

Now specialize to the primitive-lift top slice

\[
\boxed{s=1.}
\]

Then

\[
c_1(k)=1,
\qquad
J\asymp d/H.
\tag{6.3}
\]

For a fixed nonzero smooth Poisson localizer,

\[
\sum_k|W_{1,d}(k)|^2\asymp d/H
\tag{6.4}
\]

up to the fixed cell constants. Restoring the common Poisson factor `H`, (6.2) gives

\[
\boxed{
H\left|
\sum_k W_{1,d}(k)F_d^\circ(N\overline k)
\right|
\ll
\sqrt{dH\,V_d}.
}
\tag{6.5}
\]

But (6.5) is exactly the scale of the frozen G828 centered spectral estimate.

Therefore:

\[
\boxed{
\textbf{direct h-Poisson + Cauchy in }k
\textbf{ is not stronger than the maintained Parseval/spectral barrier.}
}
\tag{6.6}
\]

The two coordinates are dual descriptions of the same positive norm. Any genuine new one-log argument must avoid this positivity step or prove new arithmetic information about `V_d` / the sampled subset.

**Classification:** new exact comparison theorem from elementary Cauchy plus frozen scale identities.

---

## 7. The Ramanujan mask opens into copies of the same kernel

For every integer `s,k`,

\[
\boxed{
c_s(k)=\sum_{e\mid(s,k)}e\,\mu(s/e).}
\tag{7.1}
\]

Insert this into the linear `k`-sum in (3.5):

\[
\begin{aligned}
\sum_k c_s(k)W(k)F_d^\circ(N\overline k)
={}&
\sum_{e\mid s}e\mu(s/e)
\sum_{\ell\atop(e\ell,d)=1}
W(e\ell)
F_d^\circ(N\overline e\,\overline\ell).
\end{aligned}
\tag{7.2}
\]

Since `(e,d)=1`, multiplication by `e` merely twists the fixed target residue by the unit `\overline e`. Each inner sum is the **same direct centered incidence problem** with frequency length shortened from `J` to `J/e`.

Thus the exact mask creates a finite signed divisor packet. It does not create an independent oscillatory variable or an automatic logarithmic saving.

One could in principle try to exploit cancellation among the `e|s` terms while they remain linear. But this cannot solve the full G937 task because the family contains the exact primitive-lift slice

\[
\boxed{s=1,\qquad c_1(k)=1,}
\tag{7.3}
\]

for which (7.2) has only one term.

Hence any theorem advertised as a **full top-collar one-log theorem** must already control the unmasked `s=1` kernel.

**Classification:** exact Ramanujan algebra + sharp scope obstruction.

---

## 8. What remains genuinely available before positivity

On `s=1`, the exact direct top shell is schematically

\[
\boxed{
\mathcal C_{\rm prim}^{top}(N)
=
\sum_{d\asymp Q}^{sf}
\mu(d)\,\mathcal A_d
\sum_{k\asymp d/H\atop(k,d)=1}
W_d(k)F_d^\circ(N\overline k),
}
\tag{8.1}
\]

where `\mathcal A_d` denotes the already-frozen smooth/tensor/root-number/kappa coefficients that remain legal and linear at this stage.

The new G937 analysis shows:

- principal centering alone does not compress the short selector norm;
- Ramanujan mask cancellation is absent on `s=1`;
- Cauchy in `k` reduces to `V_d` and spends the within-level linear structure;
- triangle/Cauchy in `d` would then spend `mu(d)` and return the known critical ledger.

Therefore the only untouched structural resource specific to this direct coordinate is the **cross-level physical sign** `mu(d)` together with any external signs not already consumed.

A scalar Mertens estimate cannot be inserted naively because the coefficient

\[
\sum_k W_d(k)F_d^\circ(N\overline k)
\]

changes arithmetically with `d`; it is not a fixed smooth function of the level.

The required theorem is a genuine covariance estimate, not ordinary Möbius summatory cancellation.

---

## 9. Sharp successor theorem target

Let `L=log N`. In the maintained project normalization, after restoring the frozen Route125/tensor/localizer factors, the desired full M2 improvement is a fixed negative logarithm beyond the critical `Q^2` scale.

A sufficient direct-h-Poisson theorem is therefore:

> **Signed mask-aware top-level covariance theorem.** For some fixed `delta>0`, uniformly for every sufficiently large fixed adversarial even `N`, prove that the complete legal version of (3.5), summed over the near-primitive lift states and top levels **before any positive level norm**, satisfies
> \[
> \boxed{
> \mathcal C_{top}^{\circ}(N)
> \ll Q^2L^{-\delta}
> }
> \tag{9.1}
> \]
> after the already-declared fixed logarithmic restoration budget.

Because of the primitive-lift firewall, a necessary core of such a theorem is the `s=1` estimate (8.1).

Equivalently, one may prove a per-level theorem strong enough to make Cauchy in (6.2) useful, namely a diagonal/log-improved bound for the actual centered semiprime residue variance `V_d`; but that is exactly the G828/G869 fixed-level bottleneck in another coordinate.

Thus G937 narrows the alternatives to two genuinely non-equivalent theorem targets:

1. **cross-level:** retain `mu(d)` and prove cancellation in (8.1) before positivity;
2. **per-level:** prove new arithmetic compression of `F_d^circ` / `V_d`, not merely formal centering or complete orthogonality.

The first is the genuinely new direction exposed most cleanly by direct mask-aware h-Poisson.

---

## 10. Sign and one-count chronology

The G937 proof preserves the required chronology.

1. The Goldbach target `N` is fixed throughout.
2. The inducing-lift mask `(h,s)=1` is retained until exact h-Poisson.
3. Exact Poisson creates the Ramanujan factor `c_s(k)` and no old lift Möbius sign is reintroduced.
4. On `v=1`, the physical conductor sign is `mu(d)` and remains outside the centered `k/p_1/p_2` sum.
5. The principal baseline `T_d/phi(d)` is subtracted exactly before any positive norm.
6. Lemma 5.1 is an identity, not a positivity replacement.
7. Section 6 deliberately studies what happens **if** Cauchy is taken in `k`; after that step the corresponding internal signs are considered spent and are never reused.
8. The successor theorem (9.1) explicitly forbids spending the cross-level `mu(d)` before the desired cancellation is obtained.
9. Each physical prime pair is counted once; grouping by the residue `p_1p_2 mod d` is only a coordinate change.

No target average, duplicate representation, or sign resurrection is used.

---

## 11. Finite diagnostics

`outputs/G937/CHECKER.py` tests only finite algebra. It reports:

```text
masked_finite_FT_cases 4741 PASS
ramanujan_opening_cases 7437 PASS
centering_energy_cases 30 PASS
centered_incidence_rewrite_cases 6 PASS
G937 EXACT DIAGNOSTICS PASS
finite checks are diagnostic only
```

The checker verifies:

- the finite masked Fourier transform (2.2);
- the divisor formula for `c_s(k)`;
- the exact centering-energy identity (5.2);
- equivalence of centered divisor incidence and the centered semiprime residue sample (3.5).

The infinite conclusions are proved symbolically above; the finite calculations are diagnostics only.

---

## 12. Claim ledger

| Claim | G937 status |
|---|---|
| hostile G718 mask-aware state is controlling | frozen/hash-valid input |
| top projector shell means `v=1`, hence `r=d` | exact specialization |
| common frequency on this shell is `j=k` | **PROVED / G718-consistent** |
| exact masked h-Poisson formula (2.4) | **PROVED** |
| exact centered residue form (3.5) | **NEW PROVED LEMMA** |
| exact character dual (4.3) | **PROVED** |
| sparse-selector centering energy (5.2) | **NEW PROVED LEMMA** |
| centering removes only `Q^{-eta+o(1)}` energy fraction | **PROVED** |
| Cauchy in `k` gives `sqrt(d H V_d)` on `s=1` | **PROVED** |
| direct positive-norm route beats G828 automatically | **NO** |
| Ramanujan mask opens into divisor-restricted copies | **PROVED** |
| Ramanujan mask alone closes full top collar | **NO; `s=1` exact obstruction** |
| ordinary Mertens on `mu(d)` is enough | **NO; coefficient is level-dependent** |
| signed cross-level `mu(d)` covariance is a legal successor target | **YES** |
| one negative logarithm for full top collar | **NOT PROVED / OPEN** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

G937 gives the clean direct-h-Poisson description of the hostile top `v=1` state. The exact packet is

\[
\frac{\mu(d)}{s\phi(s)}
\sum_k c_s(k)W_{s,d}(k)
F_d^\circ(N\overline k),
\qquad
J/d=s/H=o(1),
\]

up to the common Poisson factor and the already-frozen external physical coefficients. This keeps the Ramanujan mask and the correct common frequency `j=k` exactly.

The main new obstruction is also exact: because the sampled `k` residues occupy only a `Q^{-eta+o(1)}` fraction of the unit group, subtracting the principal direction removes only that power-small fraction of the selector `L^2` energy. If one then Cauchies in `k`, the `s=1` shell gives `sqrt(d H V_d)`, exactly the maintained G828 barrier. The Ramanujan mask does not evade this: it is a finite divisor opening of the same kernel, and the full family contains `s=1`, where the mask is identically one.

So the direct coordinate does not prove the missing logarithm. What it does isolate is the most honest unused resource: keep the physical `mu(d)` **linear across top levels** and prove a signed cross-level covariance estimate before any positive level norm is taken. A fixed-level semiprime-variance theorem remains the alternative, but that is the already-known hard object in another basis.

\[
\boxed{\textbf{G937: exact structural reduction and sharp obstruction; M2 and Goldbach remain OPEN.}}
\]
