# G1005 RESULT — small-composite-q Walsh remainder after the G948 cutoff

Date: 2026-09-01
Task: `G1005`
Durable logical session: `s_0ed77ca2fba772be29f733af`

## Executive verdict

\[
\boxed{\textbf{REQUESTED UNCONDITIONAL FIXED-LOG SMALL-COMPOSITE-}q\textbf{ THEOREM NOT PROVED.}}
\]

G1005 does obtain a sharper exact reduction of the remaining G948 Gate B2, and it identifies a concrete reason why the G947 center zero cannot by itself supply the requested logarithm.

For every squarefree physical target-gcd product

\[
1<q<H_A,
\qquad \omega(q)\ge2,
\qquad H_A=\exp(D_A(\log\log N)^2),
\]

G885/G947 give the exact top-Walsh block

\[
\mathcal H_q=\sum_{S\subseteq\mathcal P(q)}(-1)^{|S|}A_q(S),
\]

where an illegal assignment is represented by `A_q(S)=0` and hence boundary states are retained exactly rather than silently dropped.

G1005 proves three new structural statements.

### 1. Exact integrated ratio-Walsh finite-difference identity

Hold one reduced core `(k_2,E_1,n_2,c_2)` fixed and write

\[
z_0:=\log(k_2/E_1),
\qquad d=q/e.
\]

For one physical ratio profile `F`, the assignment-dependent primitive-projector piece after exact Fourier inversion is

\[
\boxed{
\mathcal W_q[F]
:=\sum_{e\mid q}\mu(e)\log(e k_2)
F\!\left(z_0+2\log e-\log q\right).
}
\tag{1005.1}
\]

Equivalently, with

\[
Z_q(\tau)=\prod_{p\mid q}(1-p^{2i\tau}),
\]

G947's factor is integrated as

\[
\boxed{
\mathcal W_q[F]
=\int_{\mathbb R}\widehat F(\tau)e^{i\tau z_0}q^{-i\tau}
\left(\log k_2\,Z_q(\tau)+\frac{Z_q'(\tau)}{2i}\right)d\tau.
}
\tag{1005.2}
\]

Put `x_0=z_0-log q` and

\[
G(x):=\left(\log k_2+\frac{x-x_0}{2}\right)F(x).
\]

If `q=p_1\cdots p_r`, then

\[
\boxed{
\mathcal W_q[F]
=(-1)^r\Delta_{2\log p_1}\cdots\Delta_{2\log p_r}G(x_0),
}
\tag{1005.3}
\]

where `Delta_h G(x)=G(x+h)-G(x)`.

Thus the ratio-frequency picture and the prime-transfer picture are literally the same finite-difference operator after Fourier inversion.

A useful exact corollary is the **ratio-flat orbit cancellation**: if `F` is constant on the whole assignment orbit and every remaining physical coefficient is transfer-covariant, then `G` is affine in `x`; therefore

\[
\boxed{\mathcal W_q[F]=0\qquad(\omega(q)\ge2).}
\tag{1005.4}
\]

This is the precise content behind G947's center vanishing.

### 2. The center zero is not a material-frequency smallness theorem

For `q=pr` with two distinct primes, G947's Fourier multiplier

\[
C_q(\tau;k_2)
:=q^{-i\tau}
\left(\log k_2 Z_q(\tau)+\frac{Z_q'(\tau)}{2i}\right)
\]

satisfies

\[
\boxed{
C_{pr}(\tau;k_2)
=4i(\log p)(\log r)\tau
+O\!\left((1+\log k_2)\tau^2\right)
\quad(\tau\to0).
}
\tag{1005.5}
\]

So the exact center is zero, but the multiplier is not identically zero. For the smallest fixed composite squarefree example `q=6`, a fixed material frequency such as `tau=1` gives a nonzero constant-size multiplier after normalizing by the natural logarithmic coefficient. Since for every fixed `J,D>0`,

\[
L^{-J}<1<L^D
\]

for sufficiently large `N`, this frequency remains inside G609's material band.

G609 supplies only fixed-polylog seminorm control and rapid decay in the far tail. It does **not** concentrate the ratio Fourier mass into the already-deleted central interval `|tau|<=L^{-J}`. Therefore the order-`omega(q)-1` zero at `tau=0` cannot be integrated into an `L^{-delta}` gain on the complete material band by smoothness alone.

The physical-space form (1005.3) says the same thing more sharply: for `q=6`, the surviving object is an ordinary second finite difference across the fixed shifts `2log2` and `2log3`. Those shifts do not shrink with `N`. A fixed smooth profile with nonzero second difference has no asymptotic logarithmic smallness.

The subpower cutoff `q<H_A` does not cure this obstruction, because the fixed layer `q=6` lies below `H_A` for all sufficiently large `N` and carries reciprocal state scale `1/6`, not `L^{-delta}`.

This is an architecture obstruction, not a lower bound for the true H4 arithmetic. The actual Liouville/Mobius/root-number coefficients may still cancel; the point is that **ratio-frequency vanishing plus small composite q does not prove that cancellation**.

### 3. Every composite Walsh block reduces exactly to a two-prime mixed commutator

Let `q` be squarefree with `omega(q)>=2`, choose any two distinct primes `p,r|q`, and let

\[
\mathcal R=\mathcal P(q)\setminus\{p,r\}.
\]

Using G885's convention `A_q(S)=0` for missing physical assignments, group the Walsh sum by `U\subseteq\mathcal R`. Then

\[
\boxed{
\mathcal H_q
=\sum_{U\subseteq\mathcal R}(-1)^{|U|}
\Delta_p\Delta_r A_q(U).
}
\tag{1005.6}
\]

This is exact and includes all hard-cell / support boundary states automatically. Consequently

\[
\boxed{
|\mathcal H_q|
\le
\sum_{U\subseteq\mathcal R}
|\Delta_p\Delta_r A_q(U)|.
}
\tag{1005.7}
\]

Thus **no genuinely higher-order theorem is needed for the remaining composite family**. A uniform two-prime mixed transfer theorem is sufficient; all additional Walsh directions may be paid positively.

Indeed, if the complete physical two-prime commutator, with the residual `mu(E_1)mu(n_2)`, one-count, kappa/root-number, reflection and support data still inside, obeyed a statewise natural-scale estimate

\[
\boxed{
|\Delta_p\Delta_r A_q(U)|
\ll
\frac{Y}{q}L^{-A_*}
}
\tag{1005.8}
\]

uniformly for the legal background assignment `U`, then

\[
|\mathcal H_q|
\ll
2^{\omega(q)-2}\frac{Y}{q}L^{-A_*}.
\tag{1005.9}
\]

Summing over every squarefree target divisor, hence certainly over `1<q<H_A`, gives

\[
\sum_{q\mid c}\frac{2^{\omega(q)}}q
=
\prod_{p\mid c}\left(1+\frac2p\right)
\le(1+\log|c|)^2
\ll L^2.
\tag{1005.10}
\]

After the already-frozen fixed material-frequency/tensor/localizer/outer-one-count budget, choosing `A_*` with the corresponding spare fixed logarithms would therefore give

\[
\boxed{
\sum_{\substack{1<q<H_A\\\omega(q)\ge2}}\mathcal H_q
=O_A(XY L^{-A}).
}
\tag{1005.11}
\]

So Gate B2 has been reduced to one precise missing theorem: a **background-stable two-prime transfer commutator estimate**. Equivalently, a G1004-type first-order prime-transfer theorem strong enough to remain uniform after freezing an arbitrary additional small target-divisor background would imply (1005.8) by one further difference and triangle inequality.

The currently isolated G1004 `q=p` theorem target does not automatically have that hereditary/background-stable quantifier. At G1005's dependency check, `outputs/G1004` contained only an unfrozen `TRACE.md`; no G1004 result was read or used.

The true H4 scalar is not presently transfer-covariant. Frozen G729/G834/G947 explicitly retain state-dependent root residue/interval, `P_omega`, sparse master-lattice modulus, localizer, one-count and kappa/root-number data. Prime transfer preserves the reduced affine core but moves this physical coefficient system. Therefore (1005.8) is a genuine new arithmetic theorem, not a consequence of (1005.3).

Hence the requested unconditional fixed-log deletion of the complete small-composite-q remainder is **not established**.

\[
\boxed{\textbf{H4 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Frozen dependency gate and provenance

The following positive project inputs were read directly, were read-only, and were SHA-256 checked before use:

```text
G609  40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364
G612  6049aa6a830d87530ac4720eca6be03f324771c9c8b4d54915c196f9fca0aafe
G672  60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966
G729  61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370
G834  48ab1c7801a7caa15163e9402d5e3c1a96621b7551fb22ac5c8e11459eff251b
G885  6dc6e32c27c72abc02fa7e762165662afc12f8b802ef39ddef6a3dfcc161b449
G947  d8fd2d669c142441a0fe7781342d75150599a6f487b8a641598976d902235f27
G948  e6b7ae90a1d4cfaac19f3b7b34b9adb65fb3486e6ad69fb8fd8aaababc1db450
```

Protocol SHA-256:

`67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task SHA-256:

`53fdf05dabd068db21f2ad066e5827ce1c5c75489e409317534178c49ecdacfc`.

No external theorem is used positively in the new G1005 lemmas. The new content is exact finite-difference/Fourier algebra plus the elementary harmonic divisor restoration (1005.10). Therefore no new primary-source correction/withdrawal dependency is introduced.

The Goldbach target remains one fixed sufficiently large adversarial even target throughout. No target average is used.

---

## 2. Exact ratio-Walsh inversion

G609 uses

\[
\widehat F(\tau)=\frac1{2\pi}\int F(z)e^{-i\tau z}dz,
\qquad
F(z)=\int\widehat F(\tau)e^{i\tau z}d\tau.
\]

G672 gives, for fixed squarefree `q=de` and reduced core,

\[
\log(e k_2)(e/d)^{i\tau}(k_2/E_1)^{i\tau}.
\]

Since `d=q/e`, the phase is

\[
e^{i\tau z_0}q^{-i\tau}e^{2i\tau\log e}.
\]

Summing against `mu(e)` and applying G947's exact factorization gives (1005.2). Applying Fourier inversion term by term gives (1005.1).

Now write `x_0=z_0-log q`. At the assignment `e`, the ratio argument is `x_0+2log e`, while

\[
\log(e k_2)=\log k_2+\frac{(x_0+2\log e)-x_0}{2}.
\]

Hence the summand is exactly `G(x_0+2log e)`. The Boolean finite-difference identity from G885 then proves (1005.3).

**Classification:** `new proved_lemma / exact integration identity`.

---

## 3. What the center zero really proves

If `F` is constant on the assignment orbit, then `G` in (1005.3) is affine. Every second or higher finite difference of an affine function is zero, which proves (1005.4).

This is stronger and cleaner than saying merely that the Fourier multiplier vanishes at `tau=0`: it identifies the exact transfer-covariant component annihilated by the composite Walsh sign.

However the legal G609 class only provides smoothness bounds such as

\[
|\widehat F(\tau)|\ll_R L^{C_R}(1+|\tau|)^{-R}.
\]

It does not give `F=constant` on a full prime-transfer orbit, nor does it force the material Fourier mass toward zero frequency.

For `q=pr`, expanding

\[
1-p^{2i\tau}=-2i(\log p)\tau+O(\tau^2)
\]

and the analogous factor for `r` gives

\[
Z_{pr}(\tau)=-4(\log p)(\log r)\tau^2+O(\tau^3),
\]

and therefore

\[
Z_{pr}'(\tau)/(2i)
=4i(\log p)(\log r)\tau+O(\tau^2),
\]

which proves (1005.5).

The multiplier is analytic and has a nonzero first derivative at zero, so it is not identically zero. Thus there are fixed material frequencies at which no asymptotic `N`-saving is present. The diagnostic `CHECKER.py` verifies this concretely for `q=6`.

**Classification:** `new proved obstruction to ratio-frequency-only closure`.

---

## 4. Exact two-prime reduction

For fixed `q`, G885 defines the complete physical assignment scalar `A_q(S)` before the outer `mu(e)` sign is discarded, with missing assignments represented by zero.

Choose distinct `p,r|q`. Every subset `S` is uniquely `U`, `U union {p}`, `U union {r}`, or `U union {p,r}` for one `U\subseteq\mathcal R`. Therefore the four corresponding Walsh signs combine as

\[
A_q(U)-A_q(U\cup\{p\})-A_q(U\cup\{r\})+A_q(U\cup\{p,r\})
=\Delta_p\Delta_r A_q(U).
\]

Multiplying by the remaining sign `(-1)^{|U|}` and summing proves (1005.6).

This identity is especially useful because it does not require the assignment cube to be physically full. If one transferred state is absent because a hard cell/support condition fails, its scalar is exactly zero and the resulting unmatched boundary contribution remains inside the mixed commutator.

After (1005.6), paying the remaining `omega(q)-2` Walsh directions by triangle inequality spends those Walsh signs. G1005 does not reuse them later.

**Classification:** `new proved_lemma / exact reduction`.

---

## 5. Fixed-log restoration if the pair theorem existed

G612/G948 give the natural reciprocal state scale `Y/q` before using the Walsh sign. Under the hypothetical pair estimate (1005.8), (1005.7) gives (1005.9).

The complete target-divisor restoration is harmless at logarithmic precision because

\[
\sum_{q\mid\operatorname{rad}(c)}\frac{2^{\omega(q)}}q
=\prod_{p\mid c}(1+2/p)
\le\left(\sum_{d\mid c}\frac1d\right)^2
\le(1+\log|c|)^2.
\]

Since every maintained physical row target is polynomial in `N`, this is `O(L^2)`. Thus the two-prime theorem may be requested with any fixed number of spare logarithms needed for the material band, tensor/localizer variation and physical outer one-count. No `tau(c)` or unspecified `N^{o(1)}` is needed.

The cutoff `q<H_A` only reduces this sum further. Therefore the difficulty in Gate B2 is not state restoration; it is the mixed transfer commutator itself.

**Classification:** `proved conditional integration theorem`.

---

## 6. Why the true physical coefficient prevents promotion to an unconditional theorem

The exact transfer

\[
T_p:(k,E,n)\mapsto(pk,E/p,n)
\]

preserves `kE`, `n`, `q`, `k_2,E_1,n_2,c_2` and the reduced affine equation. This is the positive covariance.

But frozen G729/G834/G947 also show that the actual H4 scalar contains state-dependent data not determined only by that reduced core:

- the physical ratio/factor support and its boundaries;
- the fixed-master root residue and legal interval;
- `P_omega` and hence the sparse root modulus `2qP_omega`;
- Fourier/localizer coefficients;
- one-count and kappa/orientation/root-number factors;
- the reflection-autocorrelation arithmetic sampled on the moved lattice.

There is no frozen theorem proving that their mixed difference under two prime transfers is logarithmically small. The comparison model of an arbitrary bounded reflection sequence can make such lattice changes fully coherent, so positive geometry alone cannot supply the missing gain.

The ratio-flat cancellation (1005.4) therefore removes only the transfer-covariant affine component. It does not control the physical covariance defect.

**Classification:** `sharp architecture obstruction from frozen exact inputs`.

---

## 7. Minimal successor theorem

The higher-Walsh task can now be stated without an arbitrary-order cube theorem.

> **Background-stable two-prime H4 transfer theorem.** Fix the G948 small-target-gcd range `q<H_A`. For every squarefree `q|c` with at least two prime factors, every choice of two distinct `p,r|q`, and every legal background assignment of the other target primes, retain the complete physical scalar before positivity, including all residual Mobius/kappa/root-number signs, the exact one-count, ratio integration, boundary states and fixed-master reflection data. Prove uniformly, at the natural `Y/q` state scale, a fixed negative logarithm for the mixed commutator
> \[
> \Delta_p\Delta_r A_q(U).
> \]

Because of (1005.6)--(1005.10), this theorem alone deletes the entire `1<q<H_A`, `omega(q)>=2` family after fixed-log restoration.

A stronger but natural bridge to G1004 is a **background-stable first-order prime-transfer theorem**: prove the G1004 commutator uniformly with an arbitrary additional frozen squarefree target-divisor background. Taking one further difference then supplies the two-prime theorem.

A theorem only for the isolated `q=p` family does not logically imply this background-stable statement.

**Status:** OPEN.

---

## 8. Sign chronology

G1005 uses the surviving physical `mu(e)` exactly once to form the top-Walsh block.

- In (1005.1)--(1005.6), no positivity is taken before the Walsh identity.
- In passing from (1005.6) to (1005.7), the remaining background Walsh signs are paid by triangle inequality and are thereafter spent.
- G1005 does **not** claim cancellation from the residual `mu(E_1)mu(n_2)`, outer `mu(u)`, primitive-collapse sign, kappa/orientation/root-number signs or Liouville reflection signs. They remain inside the successor commutator theorem.
- The harmonic divisor restoration is positive and does not revive any spent sign.

No target averaging is introduced at any stage.

---

## 9. Claim ledger

| Claim | G1005 status |
|---|---|
| G948 deletes `q>=H_A` | frozen proved input |
| G885 top-Walsh assignment identity | frozen proved input |
| G947 Fourier factorization / prime transfer | frozen proved input |
| exact integrated identity (1005.1)--(1005.3) | **NEW PROVED LEMMA** |
| transfer-covariant ratio-flat composite block vanishes | **NEW PROVED LEMMA** |
| center zero implies material-band `L^-delta` by itself | **NO / REFUTED AS A MECHANISM** |
| fixed `q=6` receives high-dimensional Walsh gain as `N->infinity` | **NO** |
| every composite block equals signed sum of two-prime mixed commutators | **NEW PROVED LEMMA** |
| higher than second-order commutator theorem is necessary | **NO** |
| reciprocal restoration of the pair theorem costs only fixed logs | **PROVED CONDITIONAL INTEGRATION** |
| physical two-prime mixed commutator has fixed-log saving | **OPEN** |
| complete small-composite-q remainder deleted unconditionally | **OPEN** |
| H4 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing promotion statement

> **G1005 small-composite-q reduction.** After G948 it is enough to consider `1<q<H_A`. For `omega(q)>=2`, exact Fourier inversion turns G947's factor `q^{-itau}(log k_2 Z_q+Z_q'/(2i))` into the repeated physical prime-transfer finite difference of the ratio-log profile. This annihilates the transfer-covariant affine component exactly, but it does not give a material-frequency logarithm: already `q=6` is a fixed two-dimensional cube, its multiplier is nonzero at fixed material frequencies, and G609 smoothness does not concentrate Fourier mass near the already-deleted center. The actual H4 kernel also changes root lattice, residue, localizer, one-count and kappa/root-number data under transfer. The useful new exact reduction is that for any two primes `p,r|q`, the whole top-Walsh block is the signed sum over background assignments of `Delta_p Delta_r A_q`; all remaining Walsh directions may be paid positively. If this background-stable two-prime commutator is `Y/q log^{-A_*}N`, then `sum 2^{omega(q)}/q=prod_{p|c}(1+2/p)<<log^2 N` makes the complete small-composite-q family arbitrary-log negligible after the fixed restoration budget. Thus Gate B2 is reduced to a second-order physical prime-transfer theorem; no higher-Walsh theorem is required. That second-order theorem is not currently proved. H4 and Goldbach remain open.

\[
\boxed{\textbf{G1005: exact two-prime reduction; requested fixed-log deletion remains OPEN.}}
\]
