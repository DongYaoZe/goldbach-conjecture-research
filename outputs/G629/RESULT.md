# G629 RESULT — integrated H4 punctured-tau attack after target-gcd descent

Date: 2026-08-31  
Durable child: `goldbach-g629-260831`  
Logical session: `s_d578ee1fdba63c6168620d56`

## Verdict

**NEW PROVED COMPONENT DELETION + SHARPENED OPEN MEAN-SQUARE TARGET. NO WHOLE-H4 CLOSURE.**

G629 independently rechecked the two-stage target-gcd descent used by candidate Route284 and then attacked the surviving hard H4 packet while retaining the **actual** ratio-Fourier integral, as required by the task.

The main new result is that the pointwise obstruction `h_tau(1)=1` is **not** an obstruction for the actual integrated balanced Type-II cell.

For the primitive projector

\[
\mathcal P_1^{(\tau)}=\Lambda_\tau*h_\tau,
\qquad
h_\tau(b)=b^{i\tau}\sum_{r|b}\mu(r)r^{-2i\tau},
\]

and the actual physical ratio-cell kernel

\[
\widehat F_m(\tau)=\frac1{2\pi}\int F_m(z)e^{-i\tau z}dz,
\]

G629 proves the exact integrated projection identity

\[
\boxed{
\int_{\mathbb R}\widehat F_m(\tau)\mathcal P_1^{(\tau)}(m)d\tau
=
\sum_{r|m}\mu(r)\log\frac mr\,
F_m\!\left(\log\frac{m}{r^2}\right).
}
\tag{1}
\]

Thus the Fourier integral projects the convolution back onto the original physical divisor `E=r`.

The `h_tau(1)=1` face alone integrates to

\[
\Lambda(m)F_m(\log m).
\]

But `z=log m` corresponds exactly to

\[
E=1,\qquad k=m.
\]

The hard balanced Type-II cell has compact `E`-support at

\[
E\asymp E_0,\qquad E_0>Y^{1/2}(\log N)^{-B}\to\infty,
\]

so

\[
\boxed{F_m(\log m)=0.}
\tag{2}
\]

Therefore the full integrated reflected prime--Möbius face is **exactly zero** on the hard cell. Since the omitted central and far Fourier ranges can be bounded absolutely using their width/decay, the actual punctured middle-band contribution of this face satisfies

\[
\boxed{
S_{h_\tau(1),\,L^{-J}\le|\tau|\le L^D}
=O_A(XY L^{-A})
}
\tag{3}
\]

for every requested `A`, after choosing the fixed `J,D` with the certified Route278/G609 log ledger.

This is a genuine improvement of the G612 theorem interface: a future theorem for the **integrated balanced H4 packet does not need to prove a standalone fixed-target reflected prime--Möbius estimate**. The warning remains valid for pointwise-in-`tau` formulations or cells that allow `E=1`.

The remaining two-Möbius Type-II problem is still open.

---

## 1. Independent target-gcd recheck

From

\[
kE+an=c,\qquad(a,c)=1,\qquad\mu(E)\mu(n)\ne0,
\]

define

\[
d=(E,c),\qquad e=(k,c/d).
\]

G629 independently proves

\[
E=dE_1,\quad k=ek_2,\quad n=den_2,\quad c=dec_2,
\]

\[
\boxed{k_2E_1+an_2=c_2,}
\tag{4}
\]

with

\[
(E_1,c_2)=(k_2,c_2)=(a,c_2)=(a,k_2)=1,
\qquad(de,E_1n_2)=1,
\]

and

\[
\boxed{
\mu(E)\mu(n)(k/E)^{i\tau}
=\mu(e)\mu(E_1)\mu(n_2)(e/d)^{i\tau}(k_2/E_1)^{i\tau}.
}
\tag{5}
\]

The root-minus-log Type-I re-entry gate is again

\[
\boxed{
\frac d e\ge \frac{E_0^2}{Y}L^{2B}.
}
\tag{6}
\]

Murty--Vatwani Proposition 3 was re-read directly from the cached primary PDF; it gives maximal Möbius Bombieri--Vinogradov cancellation through `x^(1/2)/log^B x`, with maxima over all residue classes and endpoints. Thus G629 accepts the hard anatomy

\[
oxed{de=Y^{o(1)},\qquad d/e<(E_0^2/Y)L^{2B}}
\tag{7}
\]

after this independent algebra/source check.

`CHECKER.py` verifies the descent on 283,550 finite populated tuples; the proof is exact and does not rely on the checker.

---

## 2. Why tau-Plancherel does not itself close Type II

Fix a hard `(d,e)` state and `k_2`. Every solution of (4) is

\[
E_1(t)=E_*+at,\qquad n_2(t)=n_*-k_2t,
\]

on an interval of length

\[
H\asymp \frac{Y}{dK}.
\]

The ratio frequency is

\[
z_t=\log\frac{k_2}{E_1(t)},
\]

and on one dyadic cell

\[
\boxed{|z_{t+r}-z_t|\asymp |r|/H.}
\tag{8}
\]

For the actual ratio kernel define schematically

\[
A_{k_2}(\tau)
=
\sum_t
\mu(E_1(t))\mu(n_2(t))
\,\widehat F_{m_t}(\tau)e^{i\tau z_t}
\times(\text{legal smooth/log weights}).
\]

Full-line Parseval is exactly an overlap of translated physical ratio localizers:

\[
\boxed{
\int_{\mathbb R}|A_{k_2}(\tau)|^2d\tau
=\frac1{2\pi}
\int_{\mathbb R}\left|
\sum_t\alpha_tF_{m_t}(x+z_t)
\right|^2dx.
}
\tag{9}
\]

Moreover, at the trivial `H^2` scale the already-deleted central/tail bands contribute arbitrary-log little, so the punctured `tau`-mean square is essentially the full-line energy. The puncture itself therefore does not manufacture a new orthogonality gain.

A direct continuous-large-sieve calculation gives, for frequencies spaced as in (8),

\[
\int_{-T}^{T}\left|\sum_tb_te^{i\tau z_t}\right|^2d\tau
\ll (T+H\log(2H))\sum_t|b_t|^2.
\tag{10}
\]

A sharp large sieve removes the harmless `log H`, but not the `H`. Since the hard fiber has `H\gg L^D`, this is the critical unsaved scale. Thus a generic mixed/continuous large sieve supplies no arbitrary-log saving.

Likewise

\[
\frac{d}{dt}\left(\tau\log\frac{k_2}{E_*+at}\right)
\asymp -\frac{\tau}{H}.
\]

On the fixed `|tau|=O(1)` portion of the punctured band the total phase variation is only `O(1)`, and the coefficients are unsmoothed Möbius products. Stationary phase / first-derivative summation cannot help without first controlling the same Möbius partial sums one is trying to estimate.

**Conclusion:** tau geometry alone does not close the hard Type-II fiber.

---

## 3. Exact signed mean-square successor

Expanding the tau mean square before spending either Möbius sign produces the off-diagonal factor

\[
\boxed{
\mu(E_*+at)\mu(E_*+a(t+r))
\mu(n_*-k_2t)\mu(n_*-k_2(t+r)).
}
\tag{11}
\]

So tau-Plancherel converts the surviving problem into a linked four-Möbius affine correlation with the exact physical Fourier-overlap kernel.

The diagonal `r=0` has scale only

\[
\ll \frac{Y}{de}L^{O(1)},
\]

which is harmless. A sufficient integrated mean-square theorem is

\[
\boxed{
\sum_{k_2\asymp K/e}
\int_{L^{-J}\le|\tau|\le L^D}|A_{k_2}(\tau)|^2d\tau
\ll_A
\frac{Y^2}{d^2eK}L^{-2A-C},
}
\tag{12}
\]

with fixed spare `C` for the outer Cauchy/localizer ledger.

The natural scale in (12) is larger than the diagonal by the macroscopic fiber factor

\[
H=Y/(dK),
\]
so a random/diagonal-scale estimate would be much stronger than needed. What is missing is cancellation in the off-diagonal family (11).

No source-legal published theorem is invoked here as proving (12). The standard averaged-Chowla mechanisms previously audited in Route096/G169 only give logarithmic relative gains from the full correlation volume and have the wrong linked-shift/growing-coefficient geometry for this fixed-target four-Möbius packet.

Thus (12), or a still more faithful signed physical aggregate retaining the outer `u` family before Cauchy, remains the honest successor theorem.

---

## 4. Classification

| Claim | Status |
|---|---|
| Route278 punctured central/tail reduction | **hostile-certified inherited input** |
| target-gcd algebra (4)--(5) | **proved independently in G629** |
| Möbius BV re-entry gate (6) | **literature**, primary source re-read |
| integrated projector identity (1) | **new proved lemma** |
| pointwise `h_tau(1)=1` | **exact** |
| full integrated `h_tau(1)` hard-cell face | **exactly zero** |
| punctured-middle `h_tau(1)` face | **new arbitrary-log component deletion** |
| tau-Plancherel gives free saving | **no; exact physical-overlap reformulation** |
| continuous/mixed large sieve | **critical scale, no log saving** |
| stationary phase alone | **no closure** |
| signed affine four-Möbius mean square (12) | **OPEN** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 5. Diagnostics and provenance

`outputs/G629/CHECKER.py` reports

```text
PASS integrated Lambda_tau*h_tau reindex cases=219 maxerr=2.665e-15
PASS balanced h_tau(1) localization exclusions=1996
PASS target-gcd descent tuples=283550
PASS affine ratio spacing checks=635 scaled_range=[0.798,1.000]
```

Primary positive source re-read directly:

- M. Ram Murty and Akshaa Vatwani, *A remark on a conjecture of Chowla*, Proposition 3, cached PDF SHA-256 `8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

No Lean/lake was run. No push was performed. All G629-owned files are under `outputs/G629/`.

## Bottom line

G629 does not prove H4 or Goldbach. Its positive advance is structural but real: **once the actual ratio-Fourier integral is retained, the `h_tau(1)=1` reflected prime--Möbius face is projected onto `E=1` and is absent from the balanced hard Type-II cell.** This removes a standalone prime--Möbius theorem from the integrated successor interface.

The remaining obstacle is the genuinely signed off-diagonal four-Möbius affine mean square (11)--(12). Plancherel, stationary phase, and a generic continuous/mixed large sieve do not supply the missing arbitrary-log saving on their own.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
