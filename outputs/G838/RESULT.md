# G838 RESULT — nonseparable skew pair-trace power endpoint

Date: 2026-09-01  
Durable child: `goldbach-g838-260901`  
Logical session: `s_d625a815f73843bebc778405`

## Verdict

\[
\boxed{\textbf{EXACT COMMON-}k\textbf{ DISCRIMINANT TRANSFORM + PARTIAL POWER ON LOWER-CONDUCTOR ORBITS; FULL I30 POWER ENDPOINT STILL OPEN}}
\]

Starting from the frozen G792 norm-one skew projector and nonseparable positive pair pre-trace, G838 obtains a new exact description of the genuinely common-`k` geometric oscillation on the classical coprime `O x O` orbital sector.

The key point is that after the transverse Parseval step of G792 the physical energy is **diagonal in the common base `k`**. Therefore the relevant classical orbital model is not a dense bilinear Kloosterman form in two independent arguments; it is

\[
T_C(A,B;W,K)
:=\sum_{k\in\mathbf Z}
W(k/K)\,1_{(k,C)=1}\,S(Ak,Bk;C),
\qquad (AB,C)=1.
\tag{0.1}
\]

For every odd squarefree modulus `C`, define

\[
\chi_s(n):=\prod_{p\mid s}\Big(\frac np\Big),
\qquad \chi_1\equiv1.
\]

Then the complete Fourier transform in the common variable is **exactly**

\[
\boxed{
\widehat F_C(h)
:=\sum_{k\bmod C\atop(k,C)=1}
S(Ak,Bk;C)e_C(hk)
=
\prod_{p\mid C}
\left(1+p\Big(\frac{h^2-4AB}{p}\Big)\right)
=
\sum_{s\mid C}s\,\chi_s(h^2-4AB).
}
\tag{0.2
}
\]

Thus smooth Poisson gives

\[
\boxed{
T_C(A,B;W,K)
=\frac KC\sum_{s\mid C}s
\sum_{h\in\mathbf Z}
\widehat W(hK/C)\chi_s(h^2-4AB),
}
\tag{0.3}
\]

up to the harmless sign convention in the Fourier transform; the polynomial is even in `h`.

This is a strict sharpening of the previous phrase “common-`k` pair trace”: on this sector its Fourier dual is a **quadratic-discriminant character trace**.

For the balanced squarefree two-orbit model

\[
C=p_1p_2\asymp P^2,
\qquad p_1,p_2\asymp P,
\qquad K\asymp P=\sqrt C,
\tag{0.4}
\]

the terms `s=1,p_1,p_2` in (0.3) are already power-smaller by elementary counting. With `H=C/K\asymp P`, their total sizes are respectively

\[
O(P^{o(1)}),\qquad O(P^{1+o(1)}),\qquad O(P^{1+o(1)}),
\tag{0.5}
\]

whereas direct Weil on (0.1) is `P^{2+o(1)}`. Hence **all proper-conductor Fourier constituents have a genuine factor `P^{-1+o(1)}` or better** relative to the critical direct scale.

The only critical constituent is the full conductor:

\[
\boxed{
K\sum_h\widehat W(hK/C)
\chi_C(h^2-4AB),
\qquad |h|\lesssim C/K\asymp\sqrt C.
}
\tag{0.6}
\]

Consequently a uniform estimate

\[
\boxed{
\sum_h\widehat W(hK/C)
\chi_C(h^2-\Delta)
\ll (C/K)\,C^{-\eta+o(1)}
}
\tag{0.7}
\]

for the exact moving discriminants and orbital conductors occurring in the pair trace would give a `C^{-eta}=P^{-2eta}` saving on this common-`k` orbital trace. At the top DFI scale, where an ideal coherent common-`q/r` channel accounts for the already-known `P^{-1/2}` part of the I30 deficit, (0.7) with any fixed

\[
\eta>\delta
\tag{0.8}
\]

would supply the remaining `P^{-2\delta}` factor on this sector.

No audited theorem located in G838 proves (0.7) uniformly for the actual moving composite conductors and repaired character/cusp orbital packet.

The newest directly inspected primary result, Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1 (27 July 2026), proves a `C^{-1/32+o(1)}` saving at square-root length for a **dense bilinear matrix** `S(am,n;C)`. It does not give the needed diagonal trace. Indeed, at `N=sqrt(C)`, their Theorem 1.1 gives

\[
\|K_C\|_{2\to2}\ll C^{31/32+o(1)},
\tag{0.9}
\]

but the common-`k` selector `n=\lambda m` is a rank-`N` partial permutation matrix with nuclear norm `N`. Therefore operator duality only gives

\[
|\operatorname{Tr}(D^*K_C)|
\le \|D\|_*\|K_C\|
\ll N C^{31/32+o(1)}
=C^{47/32+o(1)},
\tag{0.10}
\]

which is much worse than the direct diagonal Weil scale `C^{1+o(1)}`. Thus the published `C^{-1/32}` bilinear saving cannot be credited to the physical common-`k` trace by a black-box application.

Finally, G792 keeps the DFI factor

\[
q^{-2}\sum_{r,r'}^*e_q((r-r')d)
\tag{0.11}
\]

outside the two orbital kernels. For a fixed orbital cell, the transform (0.2)--(0.3) converts the common-`k` dependence to a discriminant `\Delta_{r,r',d,\ldots}` once the exact arithmetic dependence of the orbital arguments on `r,r'` is written down. But G792 deliberately leaves the one-side test operators `f_r^\pm` abstract; it does not provide a source-level formula for that discriminant. Therefore G838 does **not** reuse the phase `e_q((r-r')d)` after positivity or claim an `r`-saving without first deriving this attachment.

The shortest surviving theorem is now more concrete than the old generic “two-spectrum large sieve”:

> a **weighted-`q`, DFI-phase-coherent quadratic-discriminant pair estimate** for the post-`k`-Poisson `O x O` trace, uniform in the repaired moving cusp/character packet, which gives the full `Q^{-1}` common-channel gain and an additional `C^{-\delta}` at the top orbital conductor.

Equivalently, on the balanced classical sector it must beat the one-dimensional full-conductor character trace (0.6), or exploit the `r,r'` dependence of its discriminant before any phase-blind positive separation.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]

---

## 1. Frozen starting interface

G838 uses only hash-validated frozen ancestry for positive project claims.

### G792

Frozen hash:

```text
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
```

G792 proves the exact skew transfer and norm-one projector. If

\[
g=(w_+,w_-),\qquad w_+=ga,\quad w_-=gb,\quad (a,b)=1,
\]

then for a Bezout pair `au+bv=1`,

\[
\mathscr U(y)
=\int_0^1F_+(w_-x+uy)\overline{F_-(w_+x-vy)}\,dx
=\sum_tA_{at}\overline{B_{bt}}e(ty),
\]

and

\[
\Pi_g\mathscr U(y)
=\sum_kA_{w_+k}\overline{B_{w_-k}}e(gky).
\tag{1.1}
\]

The projector is orthogonal with norm `1` and is sharp; it fixes the one-count but gives no cancellation by itself.

G792 also defines the nonseparable DFI pair test

\[
F_{q,d,\xi}
=\frac1q\sum_{r\bmod q}^{*}
 e_q(-rd)f_r^+\boxtimes f_r^-
\tag{1.2}
\]

and its positive square

\[
F^**F
=\frac1{q^2}\sum_{r,r'}^*
 e_q((r-r')d)
 ((f_r^+)^**f_{r'}^+)\boxtimes((f_r^-)^**f_{r'}^-).
\tag{1.3}
\]

After the skew projector, the pair geometric side is a correlated sum of one-side diagonal/Kloosterman orbital kernels. The hard component is `O x O`.

### G649 / G743 / G749

Frozen hashes:

```text
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
1a150aabd4804fffdc9ffd9afce9293651c549837efb04d79c263c23da75ba1c  outputs/G749/RESULT.md
```

The hostile physical ledger is

\[
\mathcal E_{\rm raw}=P^{6+o(1)},
\qquad
\mathcal E_{\rm target}=P^{11/2-2\delta+o(1)},
\tag{1.4}
\]

so the full missing covariance gain is

\[
P^{1/2+2\delta}.
\tag{1.5}
\]

G743 proves the local repaired character/cusp normalization compensation when the common DFI residue and physical `d` are kept coherent. G749 adds the essential global qualification that the common `q` family must also remain inside the same estimate; otherwise positive splitting can cost `Q` and erase the `q`-density credit.

At `Q=P^{1/2+o(1)}`, even an ideal full common-channel gain `Q^{-1}` leaves exactly

\[
P^{-2\delta+o(1)}
\tag{1.6}
\]

to be produced by the common-`k` / pair geometry.

### G793

Frozen hash:

```text
94ab87472c3fcfbfda5d30eb7b2bdb867d8b0f973a5462681a796bd73136f6ee  outputs/G793/RESULT.md
```

G793 proves that matrix amplification and PSD Schur covers are not hidden sources of the missing power: the completely bounded norm of a PSD Schur multiplier is its largest diagonal entry, and a phase-blind PSD cover deletes the DFI phase if that phase occurs only as a coefficient.

G838 therefore keeps the common-`k` geometry explicit and does not factor it into two positive one-side norms.

---

## 2. Why the actual trace is diagonal in `k`

G792's transverse coordinate gives

\[
\Pi_g\mathscr U_d(y)
=\sum_k\mathscr B_d(k)e(gky).
\]

Hence

\[
\boxed{
\|\Pi_g\mathscr U_d\|_2^2
=\sum_k|\mathscr B_d(k)|^2.
}
\tag{2.1}
\]

Thus after the physical transverse integration, the two copies of the material frequency are identified. In a classical `O x O` orbital cell, the `k`-dependence is consequently modeled by a single common index entering both Kloosterman arguments.

This matters for theorem matching. A theorem for

\[
\sum_{m,n}\alpha_m\beta_nS(am,n;C)
\]

has two free argument variables. Equation (2.1) supplies only the diagonal relation `n=lambda m`, not arbitrary independent coefficients in `m,n`.

No Cauchy separation is used in passing from (2.1) to the model below.

---

## 3. Exact prime common-`k` Fourier transform

Let `p` be an odd prime and assume `(AB,p)=1`. Put

\[
F_p(k)=1_{p\nmid k}S(Ak,Bk;p),
\]

where

\[
S(m,n;p)=\sum_{x\bmod p}^{*}e_p(mx+n\bar x).
\]

Define

\[
\widehat F_p(h)=\sum_{k\bmod p}F_p(k)e_p(hk).
\tag{3.1}
\]

Opening the Kloosterman sum gives

\[
\widehat F_p(h)
=\sum_{x\bmod p}^{*}
\sum_{k\bmod p\atop k\ne0}
 e_p\!\left(k(Ax+B\bar x+h)\right).
\tag{3.2}
\]

For a fixed `x`, the inner nonzero-`k` sum equals `p-1` if

\[
Ax+B\bar x+h\equiv0\pmod p,
\]

and `-1` otherwise.

Multiplying by `x`, the zero condition is

\[
Ax^2+hx+B\equiv0\pmod p.
\tag{3.3}
\]

Because `B` is a unit, every root is nonzero. The number of roots is

\[
N_p(h)=1+\Big(\frac{h^2-4AB}{p}\Big),
\tag{3.4}
\]

where the Legendre symbol is `0` on discriminant zero. Therefore

\[
\begin{aligned}
\widehat F_p(h)
&=N_p(h)(p-1)+(p-1-N_p(h))(-1)\\
&=pN_p(h)-(p-1)\\
&=\boxed{1+p\Big(\frac{h^2-4AB}{p}\Big)}.
\end{aligned}
\tag{3.5}
\]

This proof is elementary finite Fourier orthogonality plus the quadratic formula over `F_p`. It uses no positivity and no external theorem.

**Classification:** `proved_lemma`.

---

## 4. Squarefree CRT factorization

Let `C` be odd and squarefree, `(AB,C)=1`, and

\[
F_C(k)=1_{(k,C)=1}S(Ak,Bk;C).
\tag{4.1}
\]

Both the Kloosterman sum and the additive Fourier character factor by CRT. For a prime `p|C`, the local CRT idempotent scales `A`, `B`, and `h` by the same unit `\overline{C/p}`. Hence the local discriminant becomes

\[
\overline{C/p}^{\,2}(h^2-4AB),
\]

and its Legendre symbol is unchanged because the multiplier is a square.

Applying (3.5) prime by prime gives

\[
\boxed{
\widehat F_C(h)
=\prod_{p\mid C}\left(1+p\Big(\frac{h^2-4AB}{p}\Big)\right).
}
\tag{4.2}
\]

Expanding the product,

\[
\boxed{
\widehat F_C(h)
=\sum_{s\mid C}s\chi_s(h^2-4AB).
}
\tag{4.3}
\]

There is also a useful unrestricted identity for arbitrary `C`: if the condition `(k,C)=1` is omitted, then complete `k`-orthogonality gives

\[
\sum_{k\bmod C}S(Ak,Bk;C)e_C(hk)
=C\,R_C(h),
\tag{4.4}
\]

where `R_C(h)` is the number of unit roots of

\[
Ax^2+hx+B\equiv0\pmod C.
\]

Thus the quadratic-discriminant geometry is not an artifact of squarefreeness; squarefreeness merely turns the root count into the transparent product (4.2).

**Classification:** `proved_lemma`.

---

## 5. Smooth Poisson and the exact critical constituent

Let `W` be a fixed smooth compactly supported function and use the Fourier convention

\[
\widehat W(\xi)=\int_{\mathbf R}W(x)e(-x\xi)\,dx.
\]

Periodizing `F_C` and applying Poisson yields

\[
\boxed{
\sum_kW(k/K)F_C(k)
=\frac KC\sum_{h\in\mathbf Z}
\widehat W(hK/C)\widehat F_C(h),
}
\tag{5.1}
\]

with an immaterial `h -> -h` depending on convention. By (4.3),

\[
\boxed{
T_C
=\frac KC\sum_{s\mid C}s
\sum_h\widehat W(hK/C)\chi_s(h^2-4AB).
}
\tag{5.2}
\]

The rapid decay of `hat W` gives effective dual length

\[
H\asymp C/K.
\tag{5.3}
\]

### Balanced semiprime orbital sector

Take

\[
C=p_1p_2,\qquad p_1,p_2\asymp P,
\qquad C\asymp P^2,\qquad K\asymp P.
\]

Then `H\asymp P`.

For the `s=1` term, trivial summation gives

\[
\frac KC H\ll P^{o(1)}.
\tag{5.4}
\]

For `s=p_i`, again using only `|chi|<=1`,

\[
\frac KC p_i H
\ll P^{1+o(1)}.
\tag{5.5}
\]

The direct Weil scale of the original trace is

\[
K\sqrt C=P^{2+o(1)}.
\tag{5.6}
\]

Therefore every proper-conductor constituent in (5.2) is already smaller by a fixed power, at least `P^{-1+o(1)}` relative to (5.6).

The full-conductor term is

\[
\boxed{
T_C^{\rm full}
=K\sum_h\widehat W(hK/C)
\chi_C(h^2-4AB).
}
\tag{5.7}
\]

The trivial character bound on the dual sum is `H`, so (5.7) reproduces exactly the direct scale `KH=C`. There is no automatic gain.

This proves that in the balanced squarefree two-orbit model the complete common-`k` difficulty is concentrated in one one-dimensional, full-conductor quadratic-character trace.

**Classification:** exact reduction + genuine partial power estimate for all proper-conductor constituents.

---

## 6. Quantitative endpoint exposed by the transform

Suppose the actual orbital packet admits, uniformly in all repaired labels and the DFI variables before positive separation,

\[
\sum_h\widehat W(hK/C)
\chi_C(h^2-\Delta)
\ll H C^{-\eta+o(1)},
\qquad H=C/K\asymp C^{1/2}.
\tag{6.1}
\]

Then (5.7) gives

\[
T_C^{\rm full}
\ll C^{1-\eta+o(1)}.
\tag{6.2}
\]

Since `C\asymp P^2`, this is a relative saving

\[
C^{-\eta}=P^{-2\eta}.
\tag{6.3}
\]

The G749 top-scale ledger says that after a full coherent `Q=P^{1/2+o(1)}` common-channel gain, I30 still needs

\[
P^{-2\delta+o(1)}.
\]

Thus a uniform (6.1) with

\[
\boxed{\eta>\delta}
\tag{6.4}
\]

would be quantitatively sufficient for the remaining common-`k` part on this sector.

This does **not** prove I30 because:

1. the full pair trace includes non-squarefree and generalized-cusp orbital descendants;
2. the exact discriminant depends on the repaired orbital arguments, which in the G792 abstract pair test still depend implicitly on `r,r',d,xi`;
3. the common `q` family must remain coherent by G749;
4. no current audited theorem provides (6.1) uniformly for this moving composite packet.

**Classification:** `open theorem endpoint`, quantitatively sufficient on the stated sector if proved.

---

## 7. Direct audit of Blomer--Pascadi 2026: genuine new power, wrong matrix geometry

G838 directly inspected the current primary arXiv source:

> Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, submitted 27 July 2026.

As of 1 September 2026, arXiv lists only `v1`; Valentin Blomer's current publication page and Alexandru Pascadi's current research page both list it as a preprint. No correction, replacement, or withdrawal was found in the status check.

Theorem 1.1 states, for `C>0`, intervals of lengths at most `N<=C`, arbitrary sequences `alpha,beta`, and unit `a mod C`, a bound of the form

\[
\sum_{m,n}\alpha_m\beta_nS(am,n;C)
\ll
\|\alpha\|\|\beta\|C^{1+o(1)}
\left(
\frac{N^{1/8}}{C^{3/32}}
+\frac{N^{5/16}}{C^{3/16}}
+\frac{N^{2/3}}{C^{7/18}}
\right),
\tag{7.1}
\]

with the printed coprimality condition, removable for the initial intervals specified in their theorem.

At `N=sqrt(C)`, the dominant terms give

\[
\boxed{\|K_C\|\ll C^{31/32+o(1)}}.
\tag{7.2}
\]

This is a genuine fixed power over the critical dense bilinear scale.

### Why it does not attach to (0.1)

The common-`k` trace uses entries along a partial permutation graph

\[
(m,n)=(k,\lambda k).
\]

Let `D` be the corresponding coefficient matrix with bounded nonzero weights. It has `N` nonzero singular values of size `O(1)`, so

\[
\|D\|_*\asymp N.
\tag{7.3}
\]

Any black-box use of the operator bound (7.2) gives

\[
|\langle D,K_C\rangle|
\le\|D\|_*\|K_C\|
\ll N C^{31/32+o(1)}.
\tag{7.4}
\]

At `N=sqrt(C)`,

\[
N C^{31/32}=C^{47/32},
\]

while direct Weil on only the `N` selected entries gives

\[
N\sqrt C=C.
\tag{7.5}
\]

Hence (7.4) loses `C^{15/32}` against the already-available direct bound. The theorem's `C^{-1/32}` power saving is real but belongs to a dense rank-one bilinear testing geometry; it cannot be transferred for free to the rank-`N` common-`k` diagonal.

This matches the paper's own proof architecture: its prime-modulus sketch obtains the saving from a fourth-moment / four-variable quadratic-character sum after two Cauchy--Schwarz steps. The one-dimensional trace (5.7) is far thinner and is not the theorem's stated input.

**Classification:** primary-source theorem used positively only for its exact dense-bilinear scope; black-box attachment to I30 is **NO**.

---

## 8. DFI `r,r'` phase after the `k` transform

The positive G792 pair square retains

\[
\frac1{q^2}\sum_{r,r'\bmod q}^{*}
 e_q((r-r')d)
\mathcal K^+_{r,r'}\mathcal K^-_{r,r'}.
\tag{8.1}
\]

On a classical coprime `O x O` cell, once the two one-side orbital arguments are written as

\[
S(A_{r,r',d}k,B_{r,r',d}k;C_{r,r',d}),
\]

Sections 3--5 transform the common-`k` variable to a discriminant trace

\[
\chi_{C_{r,r',d}}
\left(h^2-\Delta_{r,r',d}\right),
\qquad
\Delta_{r,r',d}=4A_{r,r',d}B_{r,r',d}.
\tag{8.2}
\]

The resulting theorem-facing object is schematically

\[
\boxed{
\frac1{q^2}\sum_{r,r'}^*
 e_q((r-r')d)
\sum_h \mathcal W_{q,r,r',d}(h)
\chi_{C_{r,r',d}}(h^2-\Delta_{r,r',d}).
}
\tag{8.3}
\]

This is precisely where the DFI phase might create the missing extra dimension needed to beat the one-dimensional character barrier.

However, G792 intentionally constructs `f_r^\pm` abstractly at the operator level. It does not print a uniform arithmetic formula for `A_{r,r',d},B_{r,r',d},C_{r,r',d}` across the repaired character/cusp packet. Without that formula one cannot test nondegeneracy of `Delta_{r,r',d}`, perform stationary phase in `r-r'`, or apply a quadratic-character theorem to (8.3).

Accordingly G838 records (8.3) as the **next explicit source-level derivation required**, not as a proved saving. In particular it does not replace the moving kernels by constants and then use bare `r`-orthogonality; that would violate the one-count/phase chronology.

---

## 9. Why standard alternatives do not close the new endpoint

### 9.1 Separate Kuznetsov

Applying one-side Kuznetsov bounds separately returns the G649 coefficient-blind scale and destroys the common-`k` discriminant before it can be used. This is forbidden by the task architecture and quantitatively insufficient.

### 9.2 Matrix-valued Schur amplification

G793 proves the complete bounded-norm obstruction. Matrix amplification alone cannot improve the common-`k` Schur step.

### 9.3 Dense bilinear Kloosterman power bounds

Section 7 proves the rank/nuclear-norm mismatch for the current strongest general-modulus square-root-length result. The diagonal physical selector is not a rank-one test.

### 9.4 Bare Pólya--Vinogradov completion

For the full-conductor character in (5.7), the dual interval has length

\[
H\asymp\sqrt C,
\]

which is exactly the classical Pólya--Vinogradov threshold. A square-root-conductor completion bound is therefore only of the same order as the trivial length and gives no fixed `C`-power. G838 does not credit logarithmic or constant improvements as the required `C^{-delta}`.

### 9.5 Target averaging

No averaging over the even target `N` is introduced. Any theorem that only gains after averaging targets would be a comparison/no-go, not a positive substitute for the fixed adversarial target.

---

## 10. Finite diagnostic checker

`outputs/G838/CHECKER.py` verifies numerically, for small primes and squarefree composite moduli:

1. the prime identity
   \[
   \widehat F_p(h)=1+p(h^2-4AB|p);
   \]
2. the squarefree product identity (4.2);
3. the divisor expansion (4.3);
4. the unrestricted root-count transform (4.4);
5. the balanced-semiprime exponent bookkeeping showing that `s=1,p_1,p_2` are below the full-conductor term;
6. the diagonal-matrix exponent comparison `C^(47/32)` versus direct `C`.

These computations are diagnostics only; Sections 3--5 prove the identities exactly.

---

## 11. Provenance and source status

Hash-validated project inputs used positively:

```text
593a71c44605642fe31399899ba3e9630897ea6135984e2b29ed721e07adb0f0  tasks/G838.md
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
de52267e271b607bfa494ee5a1db74f0af953bb571e27ecc9236f8a1ad5cc3f1  outputs/G792/RESULT.md
01ac68604d66a586a18c5d0d99f553868e6923794412924848a25b0625b22493  outputs/G649/RESULT.md
95f387eb57ff53649b373fd32afa3d68874a08b8063a6dff0c2bae28d9d7a64a  outputs/G743/RESULT.md
1a150aabd4804fffdc9ffd9afce9293651c549837efb04d79c263c23da75ba1c  outputs/G749/RESULT.md
94ab87472c3fcfbfda5d30eb7b2bdb867d8b0f973a5462681a796bd73136f6ee  outputs/G793/RESULT.md
```

External primary source directly inspected:

- Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311v1, submitted 27 July 2026. Theorem 1.1 and the prime-modulus proof sketch were read directly from the arXiv primary HTML. Current status check on 1 September 2026: arXiv shows only v1; both authors' current publication/research listings still call it a preprint; no correction or withdrawal found.

No external theorem is used to assert the new transform (0.2); it is proved directly above.

No Lean/lake. No push. No target averaging. No erased physical sign is reused.

---

## 12. Classification table

| Claim | G838 status |
|---|---|
| G792 skew projector gives exact common base `k` | frozen proved input |
| physical Parseval energy is diagonal in common `k` | frozen exact input |
| prime unit-`k` Fourier transform equals `1+p Legendre(discriminant)` | **proved exact** |
| squarefree transform factors as product of local discriminant factors | **proved exact** |
| divisor expansion `sum_{s|C} s chi_s(discriminant)` | **proved exact** |
| arbitrary-modulus unrestricted transform is a quadratic-congruence root count | **proved exact** |
| balanced semiprime proper-conductor terms save `P^{-1}` or better | **proved power estimate on that sector** |
| full-conductor term is a length-`sqrt(C)` quadratic-character trace | **proved exact reduction** |
| a `C^{-eta}` character-trace bound with `eta>delta` would supply residual I30 top-scale power | **exact exponent implication** |
| Blomer--Pascadi 2026 gives `C^{-1/32}` for dense bilinear square-root-length Kloosterman forms | **primary-source literature** |
| that `C^{-1/32}` attaches black-box to the common-`k` diagonal | **NO; nuclear-norm obstruction** |
| G792 currently supplies explicit enough `r,r' -> discriminant` arithmetic to use the DFI phase | **NO** |
| full weighted-`q`, phase-coherent discriminant pair estimate | **OPEN** |
| I30 | **OPEN** |
| Goldbach | **OPEN** |

---

## Bottom line

G838 does not manufacture the missing power by separating the two spectra. Instead it uses the exact common-`k` structure that G792 preserved.

On a clean classical `O x O` sector, the common-`k` Fourier transform is unexpectedly rigid: it is exactly a quadratic congruence root count, and on odd squarefree moduli it becomes a divisor sum of quadratic characters. In the balanced two-orbit case, every lower-conductor constituent is already power-small. The entire critical common-`k` obstruction collapses to one full-conductor sum

\[
\sum_{|h|\asymp\sqrt C}
\chi_C(h^2-\Delta),
\]

with the DFI `r,r'` phase still waiting outside it.

This is a materially sharper endpoint than a generic two-spectrum large sieve. It also explains why the newest `C^{-1/32}` dense bilinear Kloosterman theorem does not automatically solve I30: the physical selector is a rank-`sqrt(C)` diagonal, and the operator saving is lost under its nuclear norm.

The next viable attack is therefore to derive the exact repaired `r,r' -> Delta` map on the pair orbital side and prove cancellation in the joint phase-character object (8.3), while retaining the common `q` family. If that joint estimate supplies `Q^{-1}C^{-delta}` at the top scales, it has exactly the missing power.

\[
\boxed{\textbf{I30 remains OPEN. Goldbach remains OPEN.}}
\]
