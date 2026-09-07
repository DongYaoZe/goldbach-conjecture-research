# G980 RESULT — exact coherent completion exists, but current Blomer–Pascadi loses on the full prime Fourier vector

Date: 2026-09-01

Durable child: `goldbach-g980-260901`

Logical session: `s_7214e8384cd784392c04abb6`

## Executive verdict

G980 closes the **algebraic** completion gap left open by G923, but it does **not** certify any nonempty interval with

\[
\beta>\frac47.
\]

The exact post-reciprocity hard-prime packet can indeed be completed to complete Kloosterman sums without changing the fixed target or the physical one-count.  On each equality-specific Abel/Stieltjes atom, after the already-certified hard-variable coefficient separation, one has the finite Fourier identity

\[
\boxed{
\sum_{n} a_n e_q(Nh\bar n)
=
\frac1q\sum_{k\bmod q}\widehat A_q(k)S(Nh,k;q),
}
\tag{980.1}
\]

where

\[
A_q(x)=\sum_{n\equiv x\pmod q}a_n,
\qquad
\widehat A_q(k)=\sum_x A_q(x)e_q(-kx)
=\sum_n a_n e_q(-kn).
\tag{980.2}
\]

Thus a `q`-dependent prime Fourier vector is not, by itself, an illegal input to a fixed-`q` Blomer–Pascadi theorem.  This repairs the qualitative wording of the G923 successor target.

The obstruction is sharper.  Because the physical hard-prime interval has length

\[
P=N^\beta>q\asymp N^{1/2},
\qquad
H=\frac Pq=N^{\beta-1/2},
\tag{980.3}
\]

a residue class modulo `q` contains `O(H)` hard-variable integers.  The safe exact coefficient norm after completion is therefore

\[
\|\widehat A_q\|_2\ll P N^{o(1)},
\tag{980.4}
\]

not the fictitiously short `\sqrt{qP}` norm that one would obtain if the physical interval had length below the modulus.

Using only a neutral fixed-modulus complete-Kloosterman operator bound, the physical `h`, completion, and `q` restorations therefore have global power scale

\[
\boxed{
N H^{1/2+o(1)}
=N^{\frac34+\frac\beta2+o(1)}.
}
\tag{980.5}
\]

Hence a coherent fixed-`q` theorem must save at least

\[
\boxed{
H^{-1/2}=q^{-(2\beta-1)/2}
}
\tag{980.6}
\]

at power scale merely to return to `N`; a strict deletion theorem needs a little more power, or a separately proved logarithmic gain after all physical restoration.  In the post-`4/7` strip this asks for a `q`-saving exponent strictly beyond

\[
\frac1{14}
\quad\text{near }\beta=\frac47,
\qquad
\frac1{12}
\quad\text{near }\beta=\frac7{12}.
\tag{980.7}
\]

The current Blomer–Pascadi paper does not supply this full-vector gain:

1. Theorem 5.5, applied directly with Kloosterman variables of lengths `H` and the complete Fourier length `q`, has an explicit component of size `H^(1/16)`, so the full cell is **worse than neutral**.
2. Splitting the Fourier variable into intervals and applying Theorem 5.5 blockwise does not create a coefficient-uniform gain: its final `(K/q)^(1/15)` component has positive `L2` restoration cost at least one over a complete partition.
3. On the squarefree physical face, Theorem 5.2 is even more hostile.  Its first displayed term forces at least an `H^(1/4)` coefficient in the standard positive block restoration.
4. Theorem 5.7 contains the term `sqrt(K/q)`.  Under complete positive `L2` restoration over all frequency blocks this term is **exactly neutral**.
5. Every printed Blomer–Pascadi estimate used here is fixed-modulus.  Applying it separately in `q` spends the physical residual Möbius sign and supplies no cross-`q` cancellation.

Even the deliberately impossible favorable fiction that the headline balanced saving `q^(-1/32)` applied losslessly to the **entire** completed vector would still miss (980.7), since

\[
\frac1{32}<\frac1{14}.
\tag{980.8}
\]

Therefore the certified G980 post-`4/7` deletion interval is

\[
\boxed{\textbf{EMPTY}.}
\tag{980.9}
\]

This is a theorem-interface obstruction for the current Blomer–Pascadi/coefficient-uniform positive-restoration architecture.  It is not an impossibility theorem for a new prime-specific full-vector or cross-modulus theorem.

The sharp successor is no longer “construct a coherent completion”: G980 constructs it exactly.  The missing input is instead a theorem that treats the **actual full prime Fourier/Kloosterman vector coherently**, or couples the physical `q` family before positivity, and recovers at least the material half-square-root (980.6) plus the final deletion margin.

Binary Goldbach remains **OPEN**.

---

## 1. Fixed-target physical packet

Fix one sufficiently large adversarial even integer `N`.  No target averaging is used.

Use the maintained post-`4/7` U1 equality scales

\[
Q=N^{1/2},
\qquad
P=N^\beta,
\qquad
H=\frac PQ=N^{\beta-1/2},
\tag{980.10}
\]

\[
R=H^2=N^\lambda,
\qquad
\lambda=2\beta-1,
\tag{980.11}
\]

\[
G=Q/R=N^\nu,
\qquad
\nu=\frac32-2\beta,
\qquad
\lambda+\nu=\frac12,
\tag{980.12}
\]

with

\[
\frac47<\beta<\frac7{12}.
\tag{980.13}
\]

The physical modulus is

\[
q=rp\asymp Q,
\tag{980.14}
\]

where the maintained residual is squarefree with `Omega(r)=7` and `p` is the unique giant prime.  In the whole strip,

\[
\nu-\lambda=\frac52-4\beta>0,
\tag{980.15}
\]

so `p>r` at power scale and the product `q=rp` preserves the physical one-count exactly.  G980 never re-factors `q` after a positive norm.

G923 proved the exact additive-reciprocity cancellation

\[
e_n(-Nh\overline q)e\!\left(\frac{Nh}{nq}\right)
=e_q(Nh\overline n),
\tag{980.16}
\]

so, after the equality-specific coefficient separation already certified by G857/G912, the terminal atom is a finite/Stieltjes superposition of packets of the form

\[
\mathcal T
=
\frac1H
\sum_{h\asymp H}c_h
\sum_{q\in\mathcal Q_{\rm phys}}b_q
\sum_{n\asymp P}a_n e_q(Nh\bar n),
\tag{980.17}
\]

where:

- `N` remains fixed;
- `b_q` carries the physical residual/giant-prime one-count and all still-live physical signs;
- on each separated atom the hard coefficient `a_n` is a one-variable hard-prime/von-Mangoldt interval/prefix coefficient, independent of the running `q`;
- bounded-variation/Stieltjes restoration is performed before a theorem call and does not manufacture another physical copy.

For the Blomer–Pascadi interface it is enough to inspect the clean primitive face `(N,q)=1`; the obstruction already occurs there.  Nonprimitive fixed-target gcd descendants cannot repair a failure on this face.

---

## 2. Exact coherent completion

Extend the hard coefficient modulo `q` by residue aggregation:

\[
A_q(x)
=
\sum_{\substack{n\asymp P\\ n\equiv x\pmod q}}a_n,
\qquad x\pmod q.
\tag{980.18}
\]

Define the unnormalized additive Fourier transform

\[
\widehat A_q(k)
=
\sum_{x\bmod q}A_q(x)e_q(-kx).
\tag{980.19}
\]

Fourier inversion gives

\[
A_q(x)
=
\frac1q\sum_{k\bmod q}\widehat A_q(k)e_q(kx).
\tag{980.20}
\]

On the hard-prime component `(n,q)=1`, hence

\[
\begin{aligned}
\sum_n a_n e_q(Nh\bar n)
&=\sum_{x\bmod q}^{*}A_q(x)e_q(Nh\bar x)\\
&=\frac1q\sum_{k\bmod q}\widehat A_q(k)
\sum_{x\bmod q}^{*}e_q(kx+Nh\bar x)\\
&=\frac1q\sum_{k\bmod q}\widehat A_q(k)S(k,Nh;q)\\
&=\frac1q\sum_{k\bmod q}\widehat A_q(k)S(Nh,k;q).
\end{aligned}
\tag{980.21}
\]

The last equality uses the symmetry `S(m,n;q)=S(n,m;q)`.

This is an exact finite identity.  No Cauchy inequality, triangle inequality, positivity, or target average is used.  The physical coefficient `b_q` remains outside the identity, so the `q=rp` one-count and its Möbius chronology are untouched.

**Classification:** `proved exact algebraic coherent completion`.

This is the main positive result of G980.

---

## 3. The completion zero mode is harmless

The frequency `k=0` gives the Ramanujan sum

\[
S(Nh,0;q)=c_q(Nh).
\tag{980.22}
\]

On the clean primitive squarefree face `(Nh,q)=1`,

\[
|c_q(Nh)|=1.
\tag{980.23}
\]

Also

\[
|\widehat A_q(0)|\ll P N^{o(1)}.
\tag{980.24}
\]

Using the maintained material normalization

\[
H^{-1}\sum_h|c_h|\ll N^{o(1)},
\tag{980.25}
\]

the zero mode, even after restoring the complete physical `q` family absolutely, has power at most

\[
Q\frac P Q=P=N^\beta=o(N).
\tag{980.26}
\]

Thus the obstruction is entirely in the nonzero Fourier vector.  No principal/zero frequency is being hidden in the negative theorem comparison.

---

## 4. Correct full-Fourier coefficient norm

A crucial point is that `P>q`.  Since

\[
\frac Pq=H,
\tag{980.27}
\]

each residue class modulo `q` meets the hard dyadic interval in `O(H)` integers.

For the physical von-Mangoldt/prime interval coefficients, after the already-certified fixed-depth smooth/Stieltjes separation,

\[
\max_x |A_q(x)|\ll H N^{o(1)},
\qquad
\sum_x|A_q(x)|\ll P N^{o(1)}.
\tag{980.28}
\]

Parseval therefore gives

\[
\begin{aligned}
\|\widehat A_q\|_2^2
&=q\sum_x|A_q(x)|^2\\
&\le q\,\max_x|A_q(x)|\sum_x|A_q(x)|\\
&\ll qHPN^{o(1)}\\
&=P^2N^{o(1)}.
\end{aligned}
\tag{980.29}
\]

Hence

\[
\boxed{\|\widehat A_q\|_2\ll PN^{o(1)}.}
\tag{980.30}
\]

This is the coefficient-uniform safe norm available before proving any new arithmetic cancellation in the prime Fourier vector.

A smooth interval of length below the modulus would have a short Fourier scale.  The present prime interval is longer than the modulus, and the exact residue aggregation has multiplicity `H`; one may not replace (980.30) by `\sqrt{qP}` without a new theorem.

---

## 5. Neutral full-vector normalization and the exact missing gain

For one fixed clean modulus `q`, suppose optimistically that a complete-Kloosterman theorem controls the entire `(h,k)` vector at the neutral operator scale

\[
\sum_h c_h\sum_k\widehat A_q(k)S(Nh,k;q)
\ll q^{1+o(1)}\|c\|_2\|\widehat A_q\|_2.
\tag{980.31}
\]

Use

\[
\|c\|_2\ll H^{1/2}N^{o(1)},
\qquad
\|\widehat A_q\|_2\ll PN^{o(1)}.
\tag{980.32}
\]

After the exact factors `1/H` and `1/q` in (980.17), (980.21), one fixed modulus costs

\[
\frac1{Hq}\,q\,H^{1/2}P
=rac{P}{H^{1/2}}
=\sqrt{PQ}.
\tag{980.33}
\]

The physical one-count family has at most `Q N^{o(1)}` moduli at power scale.  Restoring it positively gives

\[
Q\sqrt{PQ}
=N H^{1/2}.
\tag{980.34}
\]

Equivalently, the global exponent is

\[
E_{\rm full}(\beta)
=rac34+\frac\beta2
=1+\frac{2\beta-1}{4}.
\tag{980.35}
\]

If a fixed-`q` theorem supplied a relative saving `q^{-\delta}`, then a strict fixed-power deletion requires

\[
\frac{\delta}{2}>
\frac{2\beta-1}{4},
\]

that is

\[
\boxed{\delta>\frac{2\beta-1}{2}.}
\tag{980.36}
\]

Since `H=q^(2beta-1)`, this is exactly the material half-square-root requirement

\[
q^{-\delta}<H^{-1/2}.
\tag{980.37}
\]

At the two limiting endpoints,

\[
\delta_{\rm req}\to\frac1{14}
\quad(\beta\downarrow4/7),
\qquad
\delta_{\rm req}\to\frac1{12}
\quad(\beta\uparrow7/12).
\tag{980.38}
\]

This agrees quantitatively with the independent pre-Cauchy “half-material” frontier law isolated in G924, although the two theorem architectures are different.

---

## 6. Literal Blomer–Pascadi source interface

Primary source read directly:

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311.

Local primary TeX:

`literature/blomer_pascadi_2607.24311/main.tex`

SHA-256:

`77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

The current arXiv record was checked again on 2026-09-01.  It records the 2026-07-27 submission and no withdrawal/correction marker invalidating the theorem statements used for this comparison.

Theorem 1.1 gives the headline `c^(-1/32)` saving in the balanced square-root range.  The interfaces relevant here are the unequal-length Theorem 5.5, the squarefree-sensitive Theorem 5.2, and the Pólya-type Theorem 5.7.

For `(N,q)=1`, the exact completed kernel is

\[
S(Nh,k;q)=S(a m,n;q)
\quad\text{with}\quad
a=N,\ m=h,\ n=k,
\tag{980.39}
\]

so the complete Kloosterman kernel itself is a literal source match.  The remaining issue is quantitative restoration of the complete `k` vector and the physical `q` family.

---

## 7. Direct full-vector Theorem 5.5 is non-saving

Put

\[
M=H=q^\eta,
\qquad
K=q,
\qquad
\eta=2\beta-1\in(1/7,1/6).
\tag{980.40}
\]

One displayed component of Blomer–Pascadi Theorem 5.5 is

\[
\left(
\frac{K^2}{q^2}
+
\frac{K^{1/2}M(q+K^2)}{q^{5/2}}
\right)^{1/16}.
\tag{980.41}
\]

At `K=q`, this is

\[
(1+H+o(H))^{1/16}
\asymp H^{1/16}.
\tag{980.42}
\]

Thus the source theorem applied directly to the full Fourier variable is worse than the neutral scale (980.31).  It cannot supply (980.36).

**Classification:** `source-derived quantitative no-go for the literal full cell`.

---

## 8. Positive Fourier-block restoration cannot manufacture the missing gain from current BP formulas

One might partition the complete nonzero Fourier variable into disjoint additive intervals `I_j` of lengths `K_j`, apply Blomer–Pascadi on each block, and restore the blocks by triangle/Cauchy.  G980 checks the exact displayed theorem components under this standard coefficient-uniform strategy.

### 8.1 Theorem 5.5 final component

The general theorem contains

\[
\frac{M^{1/15}+K_j^{1/15}}{q^{1/15}}.
\tag{980.43}
\]

Keep only the `K_j` part.  Its positive block restoration is

\[
\sum_j
\left(\frac{K_j}{q}\right)^{1/15}
\|\widehat A_{q,j}\|_2.
\tag{980.44}
\]

Cauchy gives

\[
\le
\|\widehat A_q\|_2
\left(
\sum_j\left(\frac{K_j}{q}\right)^{2/15}
\right)^{1/2}.
\tag{980.45}
\]

Because `0<=K_j/q<=1`,

\[
\left(\frac{K_j}{q}\right)^{2/15}
\ge\frac{K_j}{q},
\]

and the blocks cover the complete vector, so

\[
\sum_j\left(\frac{K_j}{q}\right)^{2/15}\ge1.
\tag{980.46}
\]

Therefore the standard coefficient-uniform positive restoration supplied by this theorem component is not power-saving relative to the full-vector norm.

This does **not** exclude a new theorem exploiting the actual arithmetic distribution of `\widehat A_q(k)` among the blocks.  It proves that such a gain is not furnished by the present arbitrary-coefficient BP statement alone.

### 8.2 Squarefree Theorem 5.2

On the squarefree physical face `q`, the first term inside the fourth-moment factor is

\[
F_1(M,K_j,q)
=
\frac{(M+K_j)MK_j}{q^2}.
\tag{980.47}
\]

The theorem uses `F_1^(1/4)`.  Since `M+K_j>=K_j`,

\[
F_1(M,K_j,q)^{1/2}
\ge
M^{1/2}\frac{K_j}{q}.
\tag{980.48}
\]

Consequently the `L2` coefficient generated by positive block Cauchy satisfies

\[
\left(\sum_j F_1(M,K_j,q)^{1/2}\right)^{1/2}
\ge M^{1/4}=H^{1/4}.
\tag{980.49}
\]

Thus this squarefree-specific component is not merely neutral: its standard complete-block restoration loses at least `H^(1/4)` against the neutral full-vector scale.

### 8.3 Theorem 5.7

Theorem 5.7 contains

\[
\frac{K_j^{1/2}}{q^{1/2}}.
\tag{980.50}
\]

Under block Cauchy,

\[
\sum_j
\left(\frac{K_j}{q}\right)^{1/2}
\|\widehat A_{q,j}\|_2
\le
\|\widehat A_q\|_2
\left(\sum_j\frac{K_j}{q}\right)^{1/2}
=
\|\widehat A_q\|_2.
\tag{980.51}
\]

So this source term is exactly neutral under complete positive restoration.

Together, (980.46), (980.49), and (980.51) prove that current BP blockwise arbitrary-coefficient estimates do not manufacture the material `H^(-1/2)` required in (980.37).

---

## 9. The headline `q^(-1/32)` is numerically far too small even under an impossible favorable fiction

The famous balanced critical saving is

\[
q^{-1/32}=N^{-1/64}.
\tag{980.52}
\]

Suppose, contrary to the actual source geometry, that one could apply this saving **once to the entire full Fourier vector with no block restoration loss**.  Then (980.35) would become

\[
E_{\rm fake}(\beta)
=rac34+\frac\beta2-\frac1{64}.
\tag{980.53}
\]

At `beta=4/7`,

\[
E_{\rm fake}=\frac{457}{448}>1,
\tag{980.54}
\]

and at `beta=7/12`,

\[
E_{\rm fake}=\frac{197}{192}>1.
\tag{980.55}
\]

Hence the headline saving is an order-of-interface comparison only; it is quantitatively smaller than the required `q^(-1/14)` to `q^(-1/12)` full-vector gain.

---

## 10. A deterministic warning against pure prime-Fourier norm compression

There is an additional clean-face obstruction to the idea that one might simply prove a much smaller `L2` norm for the nonzero prime Fourier vector and then use a neutral operator theorem.

Take the positive scalar hard-prime projector `a_n=Lambda(n)W(n/P)` on a central positive dyadic subinterval, with proper prime powers separated as in G923.  Since every hard prime satisfies `(n,q)=1`, the residue vector is supported on at most `phi(q)` classes.  Cauchy gives

\[
q\sum_x A_q(x)^2
\ge
\frac q{\phi(q)}\left(\sum_xA_q(x)\right)^2.
\tag{980.56}
\]

Subtracting the zero Fourier mode,

\[
\sum_{k\ne0}|\widehat A_q(k)|^2
\ge
\left(\frac q{\phi(q)}-1\right)
\left|\widehat A_q(0)\right|^2.
\tag{980.57}
\]

Because `q=rp` and `r` has seven prime factors with product `R=N^lambda`, one residual prime is at most `R^(1/7)`.  Therefore

\[
\frac q{\phi(q)}-1
\gg N^{-\lambda/7+o(1)}.
\tag{980.58}
\]

On the positive prime slice `\widehat A_q(0)\asymp P`, so

\[
\boxed{
\|\widehat A_{q,\ne0}\|_2
\gg
P N^{-\lambda/14+o(1)}.
}
\tag{980.59}
\]

But the norm compression needed by a **neutral** operator alone would be of size

\[
P H^{-1/2}
=P N^{-\lambda/4},
\tag{980.60}
\]

which is strictly smaller than the deterministic floor (980.59).  Thus on this clean physical prime slice, pure `L2` compression cannot by itself pay the full material half-square-root.  A successful theorem must exploit correlation with the Kloosterman kernel, cross-frequency structure, cross-`q` physical signs, or another genuinely non-norm mechanism.

This lemma is auxiliary: the main no-go in Sections 7–9 does not require it.

---

## 11. Sign and one-count chronology

G980 preserves the physical chronology throughout the exact transform.

1. The residual integer `r` has the maintained squarefree seven-prime one-count.
2. The giant prime is uniquely recoverable from `q=rp` in the whole strip because `p>r` at power scale.
3. The physical `mu(r)`, `kappa`/root-number descendants, and local one-count coefficient remain inside/outside `b_q` exactly as inherited from G923/G912 until a theorem is applied.
4. The completion (980.21) is linear and exact; it does not square or take absolute values and therefore does not erase these signs.
5. A fixed-modulus Blomer–Pascadi theorem is an absolute bound.  Applying it modulus by modulus necessarily discards the surviving cross-`q` sign.  G980 does not later reuse that sign.
6. The zero Fourier mode is separated before the nonzero positive theorem test.
7. The no-go already holds on the primitive `(Nh,q)=1` face, so no unproved favorable gcd descent is used.
8. No target averaging is introduced.

---

## 12. Sharp successor theorem

G923 asked for a coherent completion theorem.  Equation (980.21) supplies that conversion exactly.  The successor should therefore be reformulated.

A sufficient new theorem is:

> **G980 full-vector physical Kloosterman covariance target.**  Fix one sufficiently large adversarial even `N` and a compact `K subset (4/7,7/12)`.  For the exact physical one-count family `q=rp~N^(1/2)`, the actual separated hard-prime coefficient, and the inherited material coefficients, prove
> \[
> \frac1H
> \sum_h c_h
> \sum_{q\in\mathcal Q_{\rm phys}}b_q
> \frac1q
> \sum_{k\ne0}\widehat A_q(k)S(Nh,k;q)
> \ll N^{1-c_K}
> \]
> for some `c_K>0`, with all fixed-target gcd descendants and bounded-variation restoration included.

A fixed-`q` version followed by positive `q` restoration would need a relative gain stronger than

\[
H^{-1/2}=q^{-(2\beta-1)/2},
\tag{980.61}
\]

uniformly on the desired compact.  Because Section 10 rules out obtaining the whole factor from scalar Fourier-norm compression on a clean prime slice, the theorem should instead see at least one of:

- the correlation of the actual prime Fourier vector with `S(Nh,k;q)`;
- the signed physical `q=rp` family before modulus-by-modulus positivity;
- a genuinely joint `(h,k,q)` operator norm;
- a new arithmetic transform that treats the full Fourier tail coherently rather than restoring short blocks positively.

This is strictly sharper than the G923 formulation: the algebraic conversion is no longer missing.

---

## 13. Exact diagnostics

`outputs/G980/CHECKER.py` verifies with exact rational arithmetic:

- the post-`4/7` material exponent `eta=2beta-1` runs from `1/7` to `1/6` in `q`-coordinates;
- the neutral full-vector global powers are `29/28` and `25/24` at the two limiting endpoints;
- the required fixed-`q` saving exponents are `1/14` and `1/12`;
- the deterministic unit-support nonzero-Fourier floor leaves global powers `201/196` and `173/168` on the clean positive prime slice;
- even a fictitious full-vector `q^(-1/32)` after crediting that favorable floor remains supercritical;
- the squarefree BP 5.2 equal-block ledger is always at least `H^(1/4)` loss;
- the BP 5.5 final-component block restoration is never power-saving;
- the BP 5.7 middle-component restoration is exactly neutral.

The checker is a rational-algebra diagnostic only.  It is not substituted for any analytic theorem.

---

## 14. Provenance

Project/protocol inputs:

- `tasks/G980.md`: `91bedae36735a143bc10170538019546a4a0a70b76e9be9f7a23a2d95727e0d4`;
- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- G923 RESULT: `d5b5ff1449fe52bb05923e7fad16c39d256efef2b47e15a462b9afdb758b6d69`;
- G912 RESULT: `e9d589cd84454a9891bffae1348ddd5c8d7639d7e570fd9deaf48836293d3d31`;
- G924 RESULT: `acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8`;
- G844 RESULT: `1cdc60f71bf29d5738e612eb835fc4e650d6fc8597fd3c936c143f633eec4f94`;
- G600 RESULT: `bb6d64815ad6c8e86156b22d5132357baec264bb4abc390a2fdaa721716ac20a`.

Primary literature used for the decisive current theorem comparison:

- Blomer–Pascadi primary TeX: `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

No Lean/lake command was used.  No push was performed.

---

## Final classification

\[
\boxed{
\begin{array}{c}
\text{G923 reciprocity orientation: retained},\\
\text{exact prime-reciprocal }\to\text{ complete-Kloosterman completion: PASS},\\
\text{physical one-count/sign preservation through completion: PASS},\\
\text{completion zero mode: fixed-power negligible},\\
\text{full prime Fourier safe norm: }P N^{o(1)},\\
\text{neutral restored scale: }N H^{1/2+o(1)},\\
\text{required fixed-}q\text{ gain: }H^{-1/2}=q^{-(2\beta-1)/2},\\
\text{BP Theorem 5.5 full-vector attachment: FAIL / NON-SAVING},\\
\text{BP positive block restoration: FAIL / NEUTRAL OR LOSING},\\
\text{BP Theorem 5.7 complete restoration: EXACTLY NEUTRAL},\\
\text{pure Fourier-}L^2\text{ compression pays the whole gap: REFUTED on clean prime slice},\\
\text{certified post-}4/7\text{ interval: EMPTY}.
\end{array}
}
\tag{980.62}
\]

G980 therefore advances the theorem interface but not the deletion frontier: the coherent completion itself is exact; the live obstruction is a full-vector / cross-modulus physical Kloosterman covariance theorem.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
