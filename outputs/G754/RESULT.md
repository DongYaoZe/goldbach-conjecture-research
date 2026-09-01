# G754 RESULT — strict-blind replay of the signed epsilon-squared Kloosterman-shell normal form

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g754-260901`  
Logical session: `s_3a7df188a74305db287ef74a`

## Verdict

\[
\boxed{\textbf{STRICT-BLIND PASS: exact }\varepsilon_\chi^2\textbf{ complete-Kloosterman divisor shell independently reproduced}}
\]

and

\[
\boxed{\textbf{NO current blockwise fixed-modulus closure after exact full prime-Fourier restoration}}
\]

G754 independently replayed the G742 direction under the required strict-blind fence. Before reading `outputs/G742/**` or Route376 derivatives, it started from the hostile-certified near-primitive primitive-Gauss M2 packet with the corrected inducing-lift mask `(h,s)=1`, dualized exactly one physical prime before h-Poisson and before positivity, and derived the primitive root-number projector from scratch.

The exact outcome is affirmative at the structural level. One-prime additive dualization turns the original single Gauss factor into the square of the normalized primitive root number

\[
\varepsilon_\chi:=\tau_r(\chi)/\sqrt r.
\]

For odd squarefree primitive conductor `r`, primitive-character orthogonality then gives a complete classical Kloosterman divisor shell. If `r=dt`, then

\[
\boxed{
\frac1{\phi(r)}
\sum_{\chi\bmod r}^{*}
\varepsilon_\chi^2\chi(A)\overline{\chi(B)}
=
\frac1r
\sum_{dt=r}
\frac{\mu(t)}{\phi(t)}
S\!\left(1,B\bar A\bar t^2;d\right).
}
\tag{0.1}
\]

Multiplying by the **physical** M2 conductor sign `mu(r)` does not erase it. Since `r=dt` is squarefree,

\[
\mu(r)\mu(t)=\mu(d),
\]

so the sign transfers exactly to the Kloosterman-shell modulus:

\[
\boxed{
\mu(r)\cdot\frac1{\phi(r)}
\sum_{\chi}^{*}\varepsilon_\chi^2\chi(A)\overline{\chi(B)}
=
\frac1r\sum_{dt=r}
\frac{\mu(d)}{\phi(t)}
S(1,B\bar A\bar t^2;d).
}
\tag{0.2}
\]

The hostile-certified inducing lift is untouched: its coefficient remains `1/phi(s)` together with the exact mask `(h,s)=1`. The old lift Möbius sign `mu(s)` does **not** reappear.

Thus epsilon-squared really does expose the right complete-Kloosterman kernel. The top shell `d=r` is a literal fixed-modulus bilinear Kloosterman object. But the first physical prime has become an exact additive Fourier vector over **all** unit frequencies `a mod r`. Parseval shows that this conductor-width family carries full energy. A current primary-source general-modulus Kloosterman theorem of Blomer--Pascadi does not pay for restoring this width: on any partition into Fourier blocks, one explicit term in their printed bound gives a maximal local saving much smaller than even the optimistic square-root block-restoration cost. Their Pólya--Vinogradov complement also fails at full width.

Accordingly, the exact transform is a genuine normal-form improvement, but the architecture

\[
\text{dualize one prime}\to\text{estimate Kloosterman blocks positively}\to\text{restore all Fourier blocks}
\]

does not supply the missing logarithm. A successor theorem must retain coherence across the entire prime-Fourier vector and preferably across the signed divisor shells before a positive norm spends the surviving signs.

After the strict-blind provisional was frozen and hashed, G742 was opened. Its frozen result independently gives the same shell formula, the same `mu(r) -> mu(d)` sign transfer, and the same full-Fourier obstruction. The two normalizations are algebraically identical. This is an independent PASS, not circular reuse.

\[
\boxed{\textbf{No M2 deletion is proved. Binary Goldbach remains OPEN.}}
\]

---

## 1. Blind fence and controlling input

The strict-blind provisional was completed before reading either

- `outputs/G742/**`, or
- `synthesis/PARENT_ROUTE_376_wave32_M2_corrected_frontier.md`.

It was then made read-only and hashed:

```text
6a25f0a9d768fc0eb99edbf211ad5aac81beb3eb5fb14b55c8659a9533477635  PROVISIONAL.md
```

The pre-freeze derivation used only earlier hostile-certified ancestry, notably Routes194/201/204/206/371 and frozen G462/G478/G490/G679/G718/G740.

The key corrected input is the near-primitive conductor decomposition

\[
q=rs,
\]

where `r` is the primitive conductor and `s` the inducing lift. The exact induced-Gauss identity has already cancelled the apparent lift Möbius sign. The surviving lift coefficient is

\[
\boxed{\chi(s)/\phi(s),}
\]

and the exact material-frequency mask is

\[
\boxed{(h,s)=1.}
\]

Neither may be altered in the replay.

All work is pointwise in one fixed adversarial even target `N`. No target average is introduced.

**Classification:** hostile-certified project input + strict-blind evidence protocol.

---

## 2. Exact M2 packet before h-Poisson and positivity

Use the standard balanced M2 scales in `Q` notation:

\[
Q=N^{1/2},\qquad
\frac47<\beta<\frac7{12},
\qquad
H=Q^{2\beta-1},
\qquad
P_1\asymp P_2\asymp P=Q^\beta,
\]

so

\[
P_1P_2\asymp P^2=QH.
\tag{2.1}
\]

On one fixed legal localizer/descendant cell, the hostile-certified small-lift primitive tensor has the form

\[
\boxed{
\begin{aligned}
\mathfrak G
={}&
\sum_{r}^{sf}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\overline{\chi(N)}
P_{1,\chi}P_{2,\chi}\\
&\times
\sum_s
\frac{W_r(s)\chi(s)}{\phi(s)}
H_\chi^{(s)},
\end{aligned}}
\tag{2.2}
\]

where

\[
H_\chi^{(s)}
=
\sum_{h\asymp H\atop(h,s)=1}a_h\overline{\chi(h)},
\qquad
P_{i,\chi}
=
\sum_{p_i\asymp P_i}b_i(p_i)\chi(p_i).
\tag{2.3}
\]

The inherited Route125/`kappa`, numerator, squarefree, unit, and smooth-localizer coefficients are external linear data in (2.2); no sign is discarded in the transform below.

For a full primitive character of squarefree conductor, the conductor is automatically odd: an even squarefree modulus has no primitive character whose conductor is divisible by its lone factor `2`. Thus the odd-squarefree projector below covers the genuine full-conductor critical sector; lower conductor cases are already part of the exact conductor decomposition.

---

## 3. Dualize exactly one physical prime

Let `chi` be primitive modulo `r`. For `(p,r)=1`, the Gauss identity gives

\[
\sum_{a\bmod r}
\overline{\chi(a)}e_r(ap)
=
\chi(p)\tau_r(\overline\chi).
\tag{3.1}
\]

Therefore

\[
\boxed{
\chi(p)
=
\frac1{\tau_r(\overline\chi)}
\sum_{a\bmod r}^{*}
\overline{\chi(a)}e_r(ap).
}
\tag{3.2}
\]

Define the exact additive Fourier transform of the first physical prime polynomial

\[
\boxed{
B_r(a):=
\sum_{p_1\asymp P_1}b_1(p_1)e_r(ap_1).
}
\tag{3.3}
\]

Then

\[
P_{1,\chi}
=
\frac1{\tau_r(\overline\chi)}
\sum_{a\bmod r}^{*}\overline{\chi(a)}B_r(a).
\tag{3.4}
\]

For primitive `chi`,

\[
\tau_r(\chi)\tau_r(\overline\chi)=\chi(-1)r.
\tag{3.5}
\]

With

\[
\varepsilon_\chi=\tau_r(\chi)/\sqrt r,
\]

this yields the exact ratio

\[
\boxed{
\frac{\tau_r(\chi)}{\tau_r(\overline\chi)}
=\chi(-1)\varepsilon_\chi^2.
}
\tag{3.6}
\]

For fixed `a,h,p_2,s`, the remaining character factor in (2.2) is therefore

\[
\boxed{
\varepsilon_\chi^2
\chi(-sp_2)
\overline{\chi(aNh)}.
}
\tag{3.7}
\]

This is the requested epsilon-squared mechanism. It occurs **before** h-Poisson and before any Cauchy/direct-sum positivity.

**Classification:** `proved_lemma`, exact finite harmonic algebra.

---

## 4. Primitive epsilon-squared projector

For squarefree odd `r` and units `A,B`, define

\[
\mathcal K_r^{(2)}(A,B)
:=
\frac1{\phi(r)}
\sum_{\chi\bmod r}^{*}
\varepsilon_\chi^2\chi(A)\overline{\chi(B)}.
\tag{4.1}
\]

### Theorem 4.1 — exact complete-Kloosterman divisor shell

If `r=dt`, then

\[
\boxed{
\mathcal K_r^{(2)}(A,B)
=
\frac1r
\sum_{dt=r}
\frac{\mu(t)}{\phi(t)}
S\!\left(1,B\bar A\bar t^2;d\right).
}
\tag{4.2}
\]

Here all inverses in the `d`-term are modulo `d`, and `S(m,n;d)` is the classical complete Kloosterman sum.

### Proof

Open both Gauss sums:

\[
\sum_{\chi}^{*}\tau_r(\chi)^2\chi(A)\overline{\chi(B)}
=
\sum_{x,y\bmod r}^{*}e_r(x+y)
\sum_{\chi\bmod r}^{*}\chi(xyA\bar B).
\tag{4.3}
\]

Primitive-character orthogonality for squarefree `r` is

\[
\boxed{
\sum_{\chi\bmod r}^{*}\chi(z)
=
\sum_{d\mid r}
\mu(r/d)\phi(d)1_{z\equiv1\pmod d}.
}
\tag{4.4}
\]

Fix `d|r`, write `r=dt`, and put `c=B\bar A`. The `d`-congruence is

\[
y\equiv c\bar x\pmod d.
\]

CRT separates the `d` and `t` coordinates. On the `d` coordinate the exponential sum is

\[
S(\bar t,c\bar t;d)
=
S(1,c\bar t^2;d).
\tag{4.5}
\]

The two unrestricted unit sums modulo `t` each equal the Ramanujan sum `c_t(1)=mu(t)`, so together they contribute `mu(t)^2=1`. The projector coefficient from (4.4) is the single surviving `mu(t)phi(d)`. Thus

\[
\sum_{\chi}^{*}\tau_r(\chi)^2\chi(A)\overline{\chi(B)}
=
\sum_{dt=r}
\mu(t)\phi(d)
S(1,B\bar A\bar t^2;d).
\tag{4.6}
\]

Divide by `r phi(r)` and use

\[
\phi(r)=\phi(d)\phi(t)
\]

to obtain (4.2). ∎

**Classification:** `proved_lemma`; no external analytic theorem is used.

---

## 5. Physical Möbius sign transfer and exact M2 shell

In the M2 transform (3.7), take

\[
A=-sp_2,
\qquad
B=aNh.
\]

Then

\[
B\bar A\bar t^2
\equiv
-aNh\,\overline{s p_2t^2}\pmod d.
\tag{5.1}
\]

The exterior physical coefficient in (2.2) contributes `mu(r)`. Since `r=dt` is squarefree,

\[
\boxed{\mu(r)\mu(t)=\mu(d).}
\tag{5.2}
\]

Therefore the exact transformed packet is

\[
\boxed{
\begin{aligned}
\mathfrak G
={}&
\sum_{r,s}^{sf}
\frac{W_r(s)}{r\phi(s)}
\sum_{dt=r}
\frac{\mu(d)}{\phi(t)}
\sum_{a\bmod r}^{*}B_r(a)\\
&\times
\sum_{h\asymp H\atop(h,s)=1}a_h
\sum_{p_2\asymp P_2}b_2(p_2)
S\!\left(
1,
-aNh\overline{s p_2t^2};d
\right).
\end{aligned}}
\tag{5.3}
\]

This answers the sign question exactly.

- The physical conductor sign **survives**.
- It becomes `mu(d)`, the Möbius sign of the Kloosterman-shell modulus.
- The complementary shell quotient has positive weight `1/phi(t)`.
- The inducing lift keeps `1/phi(s)` and `(h,s)=1`.
- The cancelled old lift sign `mu(s)` is **not** regenerated.
- Proper shells remain literal parts of the identity; they are not declared negligible.

The top shell `t=1,d=r` is

\[
\boxed{
\frac{\mu(r)}{r\phi(s)}
\sum_{a\bmod r}^{*}B_r(a)
\sum_{h,(h,s)=1}\sum_{p_2}
 a_hb_2(p_2)
S\!\left(1,-aNh\overline{s p_2};r\right).
}
\tag{5.4}
\]

For fixed `(r,s,p_2)`, put

\[
A_{r,s,p_2}\equiv -N\overline{s p_2}\pmod r.
\]

Using `S(1,uv;r)=S(u,v;r)` for units in the standard change-of-variable sense, the local kernel may be written

\[
\boxed{S(A_{r,s,p_2}a,h;r).}
\tag{5.5}
\]

Thus modern complete fixed-modulus Kloosterman bilinear estimates finally have the **right local kernel**.

**Classification:** `proved_lemma` / exact normal form.

---

## 6. Exact full Fourier width

The gain in kernel shape is paid for by an equally exact feature: the dualized prime variable is not short.

Equation (3.2) uses every unit `a mod r`. There is no exact truncation to `|a|\ll r/P`.

On a prime-conductor benchmark, Parseval gives

\[
\sum_{a\bmod r}|B_r(a)|^2
=r\sum_{p_1}|b_1(p_1)|^2.
\tag{6.1}
\]

Removing the single nonunit frequency yields

\[
\boxed{
\sum_{a\bmod r}^{*}|B_r(a)|^2
=
r\sum_{p_1}|b_1(p_1)|^2
-
\left|\sum_{p_1}b_1(p_1)\right|^2.
}
\tag{6.2}
\]

Since `P_1<r`, the full `r` factor is genuine at the natural prime-polynomial scale. The complete additive vector is therefore physical energy, not a disposable completion artifact.

In the top shell (5.5), for any fixed unit `h`, multiplication by `h` permutes the unit residues, so the first Kloosterman variable remains conductor-width. Any fixed-modulus theorem used on short `a` intervals must restore all intervals afterward.

**Classification:** `proved_lemma`, exact finite Fourier identity.

---

## 7. Current primary-source theorem interface

G754 directly read the cached primary source

Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311,

archive SHA-256

```text
8F4F462836983626796B5C1DAE20C4AFF30C881CADAD4B6795AB54D1F358DE91
```

and audited its literal fixed-modulus bilinear theorem against (5.5).

Their general theorem bounds a fixed-modulus bilinear form by

\[
\|\alpha\|\|\beta\|c^{1+o(1)}H(M,L,c),
\tag{7.1}
\]

where one of the explicit positive summands in `H` is

\[
\boxed{
\frac{M^{1/15}+L^{1/15}}{c^{1/15}}.
}
\tag{7.2}
\]

The literal top-shell variables after fixing `p_2,s,r` are

- a Fourier-frequency block in `a`, and
- the physical material-frequency interval `h`.

Write

\[
c=r,\qquad
H=c^\eta,\qquad
\eta=2\beta-1\in\left(\frac17,\frac16\right),
\]

and partition the full `a mod c` interval into blocks of length

\[
M=c^\theta,\qquad 0\le\theta\le1.
\]

There are `c^(1-theta)` blocks.

From the single printed term (7.2), a local block estimate can certify at most the saving exponent

\[
\boxed{
\delta_{loc}\le
\frac{1-\max(\theta,\eta)}{15}.
}
\tag{7.3}
\]

Now grant the architecture every advantage:

- fix `p_2` for free;
- ignore proper-shell restoration;
- ignore lift/descendant restoration;
- restore Fourier blocks by Cauchy rather than triangle inequality.

Even then the block count costs

\[
\boxed{c^{(1-\theta)/2}.}
\tag{7.4}
\]

### Case 1: `theta>=eta`

Then

\[
\delta_{loc}-\frac{1-\theta}{2}
\le
\frac{1-\theta}{15}-\frac{1-\theta}{2}
=
\boxed{-\frac{13}{30}(1-\theta)<0.}
\tag{7.5}
\]

### Case 2: `theta<eta`

Then

\[
\delta_{loc}-\frac{1-\theta}{2}
\le
\frac{1-\eta}{15}-\frac{1-\eta}{2}
=
\boxed{-\frac{13}{30}(1-\eta)<0.}
\tag{7.6}
\]

### Full block: `theta=1`

The term `M^(1/15)/c^(1/15)` in (7.2) is exactly `1`, so the theorem gives no saving before any restoration.

Hence

\[
\boxed{
\text{Blomer--Pascadi fixed-modulus gain cannot pay positive restoration of the exact full }a\text{-Fourier width.}
}
\tag{7.7}
\]

This conclusion uses only one explicit term of the printed theorem; the other terms cannot improve a sum of positive upper-bound terms.

Their Pólya--Vinogradov-type complement also fails at full width: its bound contains

\[
\frac{M^{1/2}}{c^{1/4}},
\]

which equals `c^(1/4)` when `M=c`.

This is a theorem-interface **no-go for this positive block-restoration architecture**, not a lower bound for the physical M2 sum and not an impossibility result for coherent vector-valued or cross-shell spectral methods.

**Classification:** primary-source literature theorem + proved exponent ledger.

---

## 8. Why the result is still strategically useful

The failed closure should not obscure the structural improvement.

Before this transform, the signed near-primitive Gauss covariance had the right phases but no literal complete-Kloosterman theorem interface. After G754 one has the exact linear object

\[
\sum_{r,s,a,h,p_2}
\mathcal A_{r,s}(a,h,p_2)
\frac1r
\sum_{dt=r}
\frac{\mu(d)}{\phi(t)}
S(A_{d,t,s,p_2}a,h;d),
\tag{8.1}
\]

with the physical signs and masks still present before positivity.

The obstruction is now more precise:

> **the theorem must act coherently on a complete prime-Fourier vector and a signed divisor shell.**

It is not enough to prove a strong estimate on one fixed Fourier block and then reconstruct the physical vector through positive norms.

Potential theorem languages include:

1. a vector- or matrix-valued Kloosterman large sieve that sees the complete Fourier vector at once;
2. a trace/spectral reciprocity identity coupling all `a` blocks before Cauchy;
3. a cross-shell theorem retaining the `mu(d)/phi(t)` interference rather than norming shells separately;
4. a cross-conductor signed theorem which also retains the physical `mu(r)` ancestry;
5. equivalently, a direct mixed same-character theorem back in the original near-primitive Gauss coordinate.

Only an extra fixed negative logarithm beyond the inherited physical restoration budget is strategically needed; a fixed power would be much stronger.

No such theorem is proved here.

---

## 9. Finite diagnostics

`outputs/G754/CHECKER.py` independently tests the exact identities on odd squarefree conductors

\[
5,7,15,21,35.
\]

It checks both

1. one-prime dualization and
   \[
   \tau(\chi)/\tau(\bar\chi)=\chi(-1)\varepsilon_\chi^2,
   \]
2. the full normalized primitive epsilon-squared projector (4.2).

Preserved run:

```text
projector 5 16 maxerr 6.307847674053531e-16 PASS
dualization 5 12 maxerr 5.864912360286959e-16 PASS
projector 7 36 maxerr 1.0665702692431142e-15 PASS
dualization 7 30 maxerr 2.44312138127538e-15 PASS
projector 15 64 maxerr 3.8029640447864217e-16 PASS
dualization 15 24 maxerr 6.01132934772747e-15 PASS
projector 21 144 maxerr 6.694563159739838e-16 PASS
dualization 21 60 maxerr 6.772360450213455e-15 PASS
projector 35 576 maxerr 1.084417861448674e-15 PASS
dualization 35 360 maxerr 1.9415939990002267e-14 PASS
TOTAL_CASES 1322
FINITE_DIAGNOSTICS_PASS
```

These finite computations are diagnostic only. The infinite algebraic statements are proved in Sections 3--5.

---

## 10. Post-freeze comparison with G742 / Route376

Only after `PROVISIONAL.md` was frozen read-only was G742 opened. Its `RESULT.md` was independently hash-validated:

```text
3ff988ffa98bf1aad33df3ae9681fd67f508c527c6bfdc4e32dcaac5d4b3461e
```

The comparison is a clean PASS.

G742 writes

\[
\frac{\mu(r)}{\phi(r)}
\sum_{\chi}^{*}\varepsilon_\chi^2\chi(t)
=
\frac1{r\phi(r)}
\sum_{d\mid r}
\mu(d)\phi(d)
S(1,\overline{(r/d)}^2\bar t;d).
\tag{10.1}
\]

G754 independently obtained

\[
\frac1r
\sum_{dt=r}
\frac{\mu(d)}{\phi(t)}S(1,\cdots;d).
\tag{10.2}
\]

Since `r` is squarefree and

\[
\phi(r)=\phi(d)\phi(t),
\]

the coefficients in (10.1) and (10.2) are exactly identical.

Both derivations also identify

- the top shell `mu(r)/r * S(Aa,h;r)`;
- exact full conductor-width prime Fourier support;
- failure of positive shell/block restoration with current fixed-modulus technology;
- the need for a coherent full-vector/cross-shell theorem.

G754's theorem-facing negative audit was independently based on the directly read Blomer--Pascadi general-modulus source and the simple `(M^(1/15)+N^(1/15))/c^(1/15)` obstruction. G742 used a different current fixed-modulus audit and reached the same architecture-level conclusion. Thus the agreement is genuinely independent.

Route376 records this same normal form as part of the maintained corrected M2 frontier after G718's mask-aware repair.

**Classification:** post-freeze independent comparison PASS.

---

## 11. Sign / one-count ledger

| Item | G754 treatment |
|---|---|
| fixed adversarial `N` | retained pointwise; no target average |
| physical `mu(r)` | retained linearly and transferred exactly to shell `mu(d)` |
| old lift `mu(s)` | not reused; it had already cancelled in conductor decomposition |
| lift coefficient | exact `1/phi(s)` with character twist before projection |
| lift mask | exact `(h,s)=1` retained |
| root number | transformed exactly to `epsilon_chi^2`, never modeled as random |
| Route125 / kappa signs | remain external linear cell coefficients before any positive estimate |
| first physical prime | transformed exactly once into `B_r(a)` |
| Fourier frequencies | all unit `a mod r` retained |
| proper divisor shells | retained, not declared negligible |
| sign after positive block Cauchy | considered spent; never reused |
| finite computation | diagnostic only |
| Lean/lake | not used |
| push | not performed |

---

## 12. Claim ledger

| Claim | G754 status |
|---|---|
| strict blindness through provisional freeze | **PASS** |
| corrected `(h,s)=1` lift packet used | **PASS / hostile-certified input** |
| one-prime additive dualization | **PROVED exact** |
| `tau(chi)/tau(bar chi)=chi(-1)epsilon_chi^2` | **PROVED exact** |
| primitive epsilon-squared projector is a complete Kloosterman divisor shell | **PROVED exact** |
| physical `mu(r)` transforms to shell `mu(d)` | **PROVED exact** |
| old lift `mu(s)` reappears | **NO** |
| top shell is a literal complete fixed-modulus Kloosterman kernel | **PROVED exact** |
| dual prime frequency is short | **NO** |
| complete prime-Fourier vector has full Parseval energy | **PROVED exact** |
| current Blomer--Pascadi general-modulus theorem pays full-width positive restoration | **NO / PROVED architecture no-go** |
| Pólya--Vinogradov complement pays full width | **NO** |
| proper shells are automatically harmless | **NO / not claimed** |
| coherent full-vector/cross-shell theorem exists in audited sources | **NOT FOUND / OPEN** |
| post-freeze comparison with G742 | **PASS, exact agreement** |
| whole M2 deletion | **NO** |
| binary Goldbach | **OPEN** |

---

## 13. Provenance

Key local hashes:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
53e835bf281365d313ccba928f2852faacab8e5fa01583d1672fd32f096a8533  tasks/G754.md
e7565d430c0b32ffcaec57a0212ba554d604c8e875ac080107af9b6567b54a58  Route194
d7ff913e9e1e32b2463be5e775f2eacf7ef09c2a0fd093892d054579a579f404  Route201
72f6814c81327637c814ef99cd08c1e275a396e436037a1259d184a896f31f0f  Route204
3c015cc956e009b8cb7852cc600ff182b1cf0b99812c08384e75121709f40fc1  Route206
13932c1b362d311156036537a44523213006537d391a0319a515038f140a354c  Route371
5cf953e51d31926570b17b32aecc861bd22e8548f89b6667c71885613e301392  G462 RESULT
db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3  G679 RESULT
56c500ef238421da614bbec9b87ca2ec7d64a234fab2dffc4d6e2f09a53df485  G718 RESULT
cec7c6ae13eb112132b0c478a5d8257e8e3d39a4704c77d885cc73cecf1d3a72  G740 RESULT
8f4f462836983626796b5c1dae20c4aff30c881cadad4b6795ab54d1f358de91  Blomer--Pascadi 2607.24311 source archive
6a25f0a9d768fc0eb99edbf211ad5aac81beb3eb5fb14b55c8659a9533477635  G754 PROVISIONAL.md
3ff988ffa98bf1aad33df3ae9681fd67f508c527c6bfdc4e32dcaac5d4b3461e  G742 RESULT (post-freeze comparison only)
```

See `SOURCE_AUDIT.md` for theorem-facing details.

No withdrawn/corrected theorem is used positively. No target averaging is used. No Lean/lake command is run. No push is performed.

---

## Parent-facing bottom line

G754 independently confirms the G742 breakthrough-normal-form claim under a genuine strict-blind replay.

Starting from the corrected near-primitive M2 primitive-Gauss packet, one exact additive dualization of a physical prime replaces the linear Gauss factor by `epsilon_chi^2`. Primitive-character summation then becomes an exact divisor shell of **complete classical Kloosterman sums**. The physical conductor sign does not disappear: for `r=dt`, the projector sign `mu(t)` combines with physical `mu(r)` to give precisely `mu(d)`. The top shell is

\[
\frac{\mu(r)}rS(Aa,h;r),
\]

with the exact lift `s` and `(h,s)=1` mask retained.

This is a real sharpening because complete-Kloosterman technology now has the right local kernel. The remaining obstruction is equally exact: the dualized prime occupies the full additive Fourier space modulo `r`. Current fixed-modulus estimates can save on individual blocks, but positive reconstruction of all blocks costs more than they save. G754 gives a particularly simple primary-source proof of that fact from one explicit term in the 2026 Blomer--Pascadi general-modulus theorem.

So the next M2 target is now very concrete: a **coherent full-prime-Fourier / signed Kloosterman-shell theorem**, ideally also cross-conductor, that gains the missing logarithm before any direct-sum norm destroys the `mu/root-number/kappa` interference.

\[
\boxed{\textbf{M2 remains OPEN. Goldbach remains OPEN.}}
