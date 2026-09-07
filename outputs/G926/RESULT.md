# G926 RESULT — M2 top `v=1` signed cross-level Möbius theorem attack

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g926-260901`  
Logical session: `s_decbf694c9f8e771142883e6`

## Verdict

\[
\boxed{\textbf{NEW FIXED-}\omega\textbf{ SPARSITY LOG + EXACT HIGH-}\omega\textbf{ FACTOR-ENTROPY OBSTRUCTION; NO WHOLE }v=1\textbf{ THEOREM}}
\]

G926 attacks the literal near-primitive top shell before any positive level norm is allowed to erase the physical conductor sign.  The fixed Goldbach target `N`, the conductor Möbius sign `mu(r)`, the two physical primes, the material variable `h`, and the inherited unit/coprimality/localizer/root-number/kappa masks are kept in one object until an estimate is invoked.

The main conclusions are:

1. **The exact top shell is the signed varying-level reciprocal packet.**  On `v=1`, `d=r`, and after fixing a legal pre-Poisson tensor/mask cell,
   \[
   \mathfrak T_{top}
   =H^{-1}\sum_s\frac1{\phi(s)}
   \sum_{r\asymp Q/s}^{sf}\mu(r)\Xi_{r,s}
   \sum_{h\asymp H}\sum_{p_1,p_2\asymp P}
   W_{r,s}(h,p_1,p_2)
   e_r\!\left(C_{r,s,N}h\overline{p_1p_2}\right),
   \tag{0.1}
   \]
   with
   \[
   P=Q^\beta,\qquad H=Q^{2\beta-1},\qquad P^2=QH,
   \qquad \frac47<\beta<\frac7{12}.
   \tag{0.2}
   \]
   No target average is used.

2. **Positive level-by-level spectral/Parseval methods cannot use `mu(r)`.**  Frozen G868 lands at the clean physical boundary `Q^2` after its unique prime-density `1/log P` is consumed by the Route125 macroscopic `asymp log N` weight.  Frozen G872 proves that after placing level packets into a positive orthogonal direct sum, multiplication by `mu(r)` is a unitary sign gauge; the sign yields no gain there.

3. **New G926 theorem: every fixed factor-count sector carries one genuine conductor-sparsity logarithm.**  For each fixed integer `K>=1`, the top-shell subfamily with `omega(r)<=K` satisfies, on the same clean cellwise normalization,
   \[
   \boxed{
   \mathfrak T_{top,\,\omega(r)\le K}^{\rm clean+physical}
   \ll_K
   Q^2\frac{(\log\log Q)^{K-1}}{\log Q}.
   }
   \tag{0.3}
   \]
   Thus for every fixed `delta<1`,
   \[
   \mathfrak T_{top,\,\omega(r)\le K}^{\rm clean+physical}
   \ll_{K,\delta} Q^2(\log N)^{-\delta}.
   \tag{0.4}
   \]
   This is **not Möbius cancellation**: on squarefree `omega(r)=k`,
   \[
   \mu(r)=(-1)^k
   \tag{0.5}
   \]
   is constant.  The saving is exactly the one-count sparsity of fixed-`omega` conductors.  It must not be misreported as `omega=k => log^{-k}`; unrestricted factor scales restore all but one logarithm.

4. **Consequently the genuine signed arithmetic wall is confined to unbounded factor count.**  For every fixed chosen `K`, the part on which cross-level Möbius interference could still be essential is
   \[
   \boxed{\omega(r)>K.}
   \tag{0.6}
   \]
   This does not by itself prove the fully restored G926 estimate because the inherited tensor/Fourier/Mellin cell restoration has only a fixed positive polylogarithmic budget in the frozen interface.  Equation (0.3) is a real extra logarithm in the arithmetic core, not an assertion that an unspecified `L^C` restoration has already been paid.

5. **Additive reciprocity gives the sharpest exact signed coordinate.**  For
   \[
   u=s p_1p_2,\qquad (r,u)=1,
   \]
   one has
   \[
   \boxed{
   e_r(A\bar u)=e\!\left(\frac{A}{ru}\right)e_u(-A\bar r).
   }
   \tag{0.7}
   \]
   Hence the cross-level Möbius variable becomes a Möbius reciprocal sum of length `r~Q/s` modulo the physical composite modulus `u~sP^2`.

6. **The length is not the problem.**  Ignoring polylogarithmic `s`,
   \[
   u\asymp P^2=Q^{2\beta},
   \qquad
   Q=u^{1/(2\beta)},
   \tag{0.8}
   \]
   so throughout M2
   \[
   \boxed{
   Q=u^{7/8}\quad(\beta=4/7),
   \qquad
   Q=u^{6/7}\quad(\beta=7/12).
   }
   \tag{0.9}
   \]
   The conductor interval is therefore much longer than the familiar prime-modulus `u^{3/4+eps}` trace-function threshold.  The obstruction is the **semiprime/composite modulus and physical coefficient interface**, not source length.

7. **Fouvry--Kowalski--Michel does not literally attach.**  Their Möbius/trace theorem is a finite-field theorem for a fixed prime modulus.  After (0.7), the modulus is `u=s p_1p_2`, normally composite and carrying both physical prime variables.  Replacing this by a prime modulus is not a legal specialization.

8. **Bourgain--Garaev general-modulus multilinear cancellation is structurally close but not a black-box solution.**  The primary theorem states that for each `gamma>0` there exist `epsilon(gamma), tau(gamma)>0` and an integer
   \[
   k=k(\gamma)
   \]
   such that `k` independent sets of size `>u^gamma`, each satisfying the required anti-concentration in every sufficiently large divisor quotient, give a power saving for a product phase modulo arbitrary `u`.

   Any attempt to manufacture those `k` sets solely by partitioning the physical conductor `r~Q` has the necessary volume condition
   \[
   u^{\gamma k}<Q.
   \tag{0.10}
   \]
   Since `u=Q^{2\beta+o(1)}`, this requires
   \[
   \boxed{2\beta\gamma k<1.}
   \tag{0.11}
   \]
   At the hostile upper edge `beta=7/12`,
   \[
   \boxed{\gamma k<6/7.}
   \tag{0.12}
   \]
   The printed Bourgain--Garaev lemma supplies no quantitative relation between `k(gamma)` and `gamma` from which (0.12) follows.  More importantly, `omega(r)` large does not itself provide `k(gamma)` one-count positive-power blocks satisfying the theorem's divisor anti-concentration hypothesis: many tiny factors together with one large factor are an allowed high-`omega` shape.

9. **Therefore the exact obstruction is factor entropy, not merely “not enough factors.”**  A current theorem must control the high-`omega` near-primitive family in a way that simultaneously provides:
   - enough positive-power independent factor blocks;
   - theorem-legal anti-concentration modulo every large divisor of the composite modulus;
   - one-count restoration over roaming factor scales;
   - the literal physical `h,p_1,p_2` masks/weights;
   - and preservation of `mu(r)` until the saving is produced.

No theorem audited here proves that package.  G926 therefore does **not** close the top shell, M2, or Goldbach.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Controlling frozen inputs and evidence discipline

The task has no STRICT BLIND fence.  Positive project inputs used in the final argument were checked frozen/read-only when read:

```text
352a1a01714fc57095709f2e1a99622fb0fd12bddc85979795307adb23582ba0  G867 RESULT
215b6272bea1857b3233c20187736eb464eeadd418e233a1a1324e202c16ac3a  G868 RESULT
408b5db7dee69b4ce8052cda5b201d367076011b3cae30938877b66db47de57b  G869 RESULT
578f5c1f9eb2880c01ae3d06c134f4f5b951531396b9b9351856afedfe7ef4cf  G870 RESULT
ae8f22996dfd319eecba0112e9af8375a708650240287583456b1856e283025b  G871 RESULT
b72d161ab844a16c0d30c5838055d181b6ffc6b73acbba1b974926d2b5a24876  G872 RESULT
db61c69482a754fbf5b57434be75a56b50973a11f6d571d60d8ab848e7ef20d3  G679 RESULT
48570c25d10b5333496562a3b46b055abf9dc403449ee24ce8403d1361e576cd  G648 RESULT
cec7c6ae13eb112132b0c478a5d8257e8e3d39a4704c77d885cc73cecf1d3a72  G740 RESULT
c7aca191228a46b89a22679532afc7750b96410a6326fdfdaf7423fc4422d5c3  G936 RESULT
```

`G925` changed state during G926 and was found writable at the final dependency check, so **no positive final inference depends on G925**.  Its earlier localization was treated only as provisional navigation.

Project/task hashes:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
4ae864f3a5f4c9034662967f216a62a752731917576aec68ec4578d0f4c04e50  tasks/G926.md
```

The target `N` stays fixed and adversarial throughout.

---

## 2. Exact `v=1` packet and positivity wall

Frozen G872 identifies the top face
\[
v=1,\qquad d=r,
\qquad \mu(r)/\phi(v)=\mu(r).
\tag{2.1}
\]
The exact physical cell has the form (0.1).  The symbol `Xi_{r,s}` denotes only already-present unit-modulus signs/phases and legal smooth/cell coefficients; it is not a newly introduced random sequence.

Frozen G868 proves for each top level
\[
|T_r|
\ll \frac{P\sqrt{Hr}}{\log P}
\tag{2.2}
\]
on the clean normalized prime-indicator cell.  Restoring all squarefree `r~Q/s` by positivity, then the physical `H^{-1}` and Route125 macroscopic factor `asymp L=log N`, gives exactly the clean boundary
\[
Q^2.
\tag{2.3}
\]
The two prime `L^2` norms together provide only `1/log P`; the physical Route125 factor consumes it because
\[
\log P=(\beta/2)L.
\tag{2.4}
\]

Frozen G872 separately proves that applying a levelwise Kuznetsov/PBK/large-sieve estimate and then Cauchy over the level direct sum cannot use `mu(r)`: multiplication of each level vector by `mu(r)` is unitary.  Hence any claimed cross-level gain must occur before this positive direct-sum stage.

---

## 3. New fixed-`omega` conductor sparsity theorem

### Lemma 3.1 — fixed factor count

For each fixed integer `k>=1` and `X>=3`,
\[
\boxed{
\#\{n\asymp X:n\text{ squarefree},\ \omega(n)=k\}
\ll_k \frac{X}{\log X}(\log\log X)^{k-1}.
}
\tag{3.1}
\]

#### Proof

Write the prime factors in increasing order
\[
p_1<\cdots<p_k.
\]
Then `p_k>=X^{1/k}`.  Fix
\[
a=p_1\cdots p_{k-1}.
\]
The last prime lies in an interval of scale `X/a` and, because `p_k>=X^{1/k}`, one has
\[
\log(X/a)\gg_k\log X.
\]
The standard Chebyshev upper bound `pi(y)\ll y/log y` therefore gives
\[
\#\{p_k:ap_k\asymp X\}
\ll_k \frac{X}{a\log X}.
\]
Summing over the first `k-1` distinct primes and dropping product restrictions,
\[
\sum_{p_1<\cdots<p_{k-1}\le 2X}\frac1{p_1\cdots p_{k-1}}
\ll_k
\left(\sum_{p\le2X}\frac1p\right)^{k-1}
\ll_k(\log\log X)^{k-1}.
\]
This proves (3.1).  No analytic cancellation theorem is used.

### Corollary 3.2 — one extra top-shell logarithm

Fix `s` and put
\[
X=Q/s.
\]
For `omega(r)=k`, use (2.2), `r\asymp X`, and (3.1):
\[
\sum_{r\asymp X\atop \omega(r)=k}|T_r|
\ll_k
\frac{X}{\log X}(\log\log X)^{k-1}
\frac{P\sqrt{HX}}{\log P}.
\tag{3.2}
\]
After `H^{-1}/phi(s)` and the physical macroscopic `L` factor,
\[
\ll_k
Q^2
\frac{(\log\log Q)^{k-1}}{\log Q}
\frac1{s^{3/2}\phi(s)},
\tag{3.3}
\]
up to the same fixed clean-cell constants as G868.  Since
\[
\sum_s\frac1{s^{3/2}\phi(s)}<\infty,
\tag{3.4}
\]
summing `k<=K` proves (0.3).

### Sign chronology

On squarefree `omega(r)=k`,
\[
\mu(r)=(-1)^k.
\tag{3.5}
\]
Thus there is **no within-sector Möbius oscillation at all**.  G926 takes absolute values in (3.2); the new logarithm is purely one-count sparsity.  The sign is not reused later.

This also explains why unrestricted fixed factor count gives only one `1/log X`, not `1/log^k X`: summing over the roaming `k-1` internal prime-factor scales costs `(loglog X)^{k-1}` and removes any fiction of `k` independent prime-density logarithms.

**Classification:** new proved elementary component theorem.

---

## 4. What fixed-`omega` sparsity does and does not delete

For every fixed `K`, (0.3) puts the clean arithmetic sector `omega(r)<=K` below the G868 top boundary by one full logarithm, modulo fixed powers of `loglog`.

However the complete inherited physical interface is only certified with a fixed positive polylogarithmic tensor/Mellin/endpoint restoration budget.  G926 does not know that budget to be `<1`.  Therefore it would be incorrect to say that (0.3) alone closes the entire fully restored low-`omega` packet.

The valid conclusion is narrower and useful:

\[
\boxed{
\text{bounded factor count is not the source of the clean arithmetic wall.}
}
\tag{4.1}
\]

Any genuinely new cross-level Möbius theorem can be focused on `omega(r)>K`, while the low-`omega` component can be handled with its real extra log together with whatever sharper restoration is available in the parent route.

---

## 5. Exact additive reciprocity coordinate

For coprime positive integers `r,u`,
\[
\frac{\bar u}{r}+\frac{\bar r}{u}\equiv\frac1{ru}\pmod1.
\tag{5.1}
\]
Therefore for every integer `A`,
\[
\boxed{
 e_r(A\bar u)
 =e\!\left(\frac{A}{ru}\right)e_u(-A\bar r).
}
\tag{5.2}
\]

In the top shell take
\[
u=s p_1p_2,
\tag{5.3}
\]
with the exact unit masks ensuring `(r,u)=1`.  The first factor in (5.2) is a smooth Archimedean phase on every fixed dyadic cell; the difficult arithmetic becomes
\[
\sum_{r\asymp Q/s}^{sf}
\mu(r)\,V(r)\,e_{s p_1p_2}(-Ah\bar r)
\tag{5.4}
\]
with `h,p_1,p_2` still physical.

This is the sharp semiprime/composite-modulus Möbius-reciprocal formulation requested by G926.

`checker.py` verifies (5.1) on hundreds of finite coprime pairs.

---

## 6. Reciprocity scale: ample length, wrong modulus class

Suppressing polylogarithmic `s`,
\[
u\asymp P^2=Q^{2\beta}.
\]
Hence
\[
Q=u^{1/(2\beta)}.
\tag{6.1}
\]
At the two M2 endpoints,
\[
\frac1{2(4/7)}=\frac78,
\qquad
\frac1{2(7/12)}=\frac67.
\tag{6.2}
\]
Thus the Möbius variable length lies in
\[
\boxed{u^{6/7+o(1)}\le Q\le u^{7/8+o(1)}}.
\tag{6.3}
\]
This is comfortably longer than a `u^{3/4}` scale.  Any failure of a prime-modulus Möbius/trace theorem to attach is therefore not caused by a short source interval.

The actual modulus `u=s p_1p_2` is normally composite.  CRT factorization produces linked reciprocal phases on the same `r`; it does not turn the problem into two independent prime-modulus FKM sums with separable coefficients.

---

## 7. Primary-source interface audit

### 7.1 Fouvry--Kowalski--Michel

Primary cached source:

```text
71a2fe608e44a5313d07d4b3b7066a82b68cc237913df74af7caad9b7ea6ab1e  outputs/G632/sources/fkm_1211.6043/source.tex
```

The theorem `moebiussumthm` is a Möbius-correlation theorem for a nonexceptional algebraic trace function over a finite field of **prime modulus**.  The reciprocal function `x -> e_p(A/x)` is a legal example at prime modulus, and the source-length range would be numerically generous here.

But after (5.2) G926 has modulus `s p_1p_2`, not a fixed prime.  G926 therefore uses FKM only as a **negative interface comparison**, not as a positive theorem input.

### 7.2 Bourgain--Garaev residue rings

Primary cached source:

```text
f357df07ff019761adbbe971a72851c8c6059eccf3f8b2967fb0bfa0273e0eac  outputs/G451/sources/bourgain_garaev_residue_rings.tex
```

Their general-modulus Lemma `lem:B2` states: for every `gamma>0` there exist `epsilon(gamma)>0`, `tau(gamma)>0` and an integer `k=k(gamma)` so that `k` sets `A_i subset Z_q`, each of cardinality `>q^gamma` and each anti-concentrated in every quotient by a divisor `q_1>q^epsilon`, enjoy a power-saving bound for the product phase modulo arbitrary `q`.

This is the right *kind* of composite-modulus theorem, but the printed statement does not certify that the physical G926 variables supply the required number/entropy of independent sets.

Suppose optimistically that the entire `r~Q` one-count mass can be split into `k` independent blocks each of size `>u^gamma`.  Necessarily
\[
u^{\gamma k}<Q.
\]
Using `u=Q^{2\beta+o(1)}` gives (0.11), and at `beta=7/12` gives (0.12).

The source does not expose a quantitative `gamma -> k(gamma)` relation sufficient to verify this condition.  Even if it did, high `omega(r)` alone does not force `k(gamma)` positive-power factor blocks: the physical factors may be highly unbalanced, and the theorem also requires quotient anti-concentration for every large divisor of `u`.

Thus Bourgain--Garaev is **architecturally relevant but not a literal black-box attachment**.

No external theorem is used positively in the new fixed-`omega` result; its proof is elementary.  Therefore no current/corrected external statement is silently promoted to establish G926's new positive component.

---

## 8. Exact high-`omega` obstruction

The residual family after fixing `K` is
\[
\omega(r)>K,
\qquad r\asymp Q/s,
\qquad r\text{ squarefree and near-primitive}.
\tag{8.1}
\]

It is tempting to say “many prime factors imply a multilinear theorem applies.”  This is false without an entropy theorem.

A legal factorization route needs to prove, with one-count control, that almost every relevant physical `r` can be assigned to blocks
\[
r=r_1\cdots r_k
\tag{8.2}
\]
where each `r_i` has a genuinely positive-power range and the resulting residue sets satisfy the exact anti-concentration hypotheses of the chosen composite-modulus theorem.  The exceptional factor shapes must be shown smaller by an amount sufficient to pay the inherited logarithmic budget.

High `omega(r)` by itself supplies none of these facts.  For example, an integer can have arbitrarily many small prime factors while one remaining prime carries nearly the whole macroscopic scale.  Such a state has large factor count but low usable multiplicative entropy.

This is the sharp arithmetic obstruction obtained by G926:

\[
\boxed{
\textbf{unbounded factor count + unproved factor entropy/anti-concentration interface.}
}
\tag{8.3}
\]

It is sharper than the earlier slogan “need cross-level Möbius cancellation over all `r`.”

---

## 9. Successor theorem targets

Two equivalent successor routes are now clean.

### Target A — direct signed semiprime-modulus Möbius reciprocal theorem

For some fixed `delta>0` and sufficiently large fixed `K`, uniformly for the exact legal top-shell cells, prove before level positivity
\[
\boxed{
\begin{aligned}
&H^{-1}\sum_s\frac1{\phi(s)}
\Bigg|
\sum_{r\asymp Q/s\atop r\,sf,\,\omega(r)>K}
\mu(r)\Xi_{r,s}
\sum_{h,p_1,p_2}W_{r,s}(h,p_1,p_2)
 e_r(C_{r,s,N}h\overline{p_1p_2})
\Bigg|\\
&\hspace{35mm}\ll Q^2L^{-\delta-C_{rest}},
\end{aligned}}
\tag{9.1}
\]
where `C_rest` explicitly pays the inherited fixed restoration budget.  Equivalently, after (5.2), prove the corresponding composite-modulus Möbius reciprocal estimate while retaining `h,p_1,p_2` and masks.

### Target B — factor-entropy decomposition + general-modulus theorem

Prove a one-count partition of the high-`omega` family into:

1. an exceptional low-entropy family already `L^{-A}` small for the required fixed `A`; and
2. a good family admitting enough independent positive-power factor blocks, with exact quotient anti-concentration and coefficient separation, to satisfy a current arbitrary-modulus product-phase theorem.

For a Bourgain--Garaev implementation the partition must in particular verify, for the actual theorem-chosen `k(gamma)`, the necessary volume inequality
\[
2\beta\gamma k(\gamma)<1
\tag{9.2}
\]
and all divisor anti-concentration hypotheses.  Merely knowing `omega(r)` is large is insufficient.

Either target would genuinely exploit the surviving cross-level structure before positivity.  Neither is proved here.

---

## 10. Sign, mask, and one-count chronology

1. `N` is fixed and adversarial throughout.
2. `mu(r)` stays linear in (0.1) and (5.4); it is not reused after a positive bound.
3. In the fixed-`omega` theorem, absolute values are taken and `mu(r)` is deliberately **not** credited with cancellation.
4. The two physical primes remain once; no symmetry duplicate is restored.
5. `h` remains physical; no target or material average is substituted.
6. `(h,s)=1`, prime/unit masks, kappa/root-number phases, localizer weights and descendant labels stay attached as restrictions/coefficients.  Dropping a restriction occurs only inside a positive majorant where doing so enlarges the bound.
7. Additive reciprocity is an exact coordinate change, not an estimate.
8. CRT decomposition of the composite modulus does not authorize treating linked factors as independent coefficients.
9. A factorization `r=r_1...r_k` in any successor proof must be one-count or have a proved bounded representation/restoration factor; G926 does not multiply unordered factorizations freely.
10. No post-Poisson descendant family is multiplied on top of the pre-Poisson top packet.

---

## 11. Finite diagnostics

`outputs/G926/checker.py` verifies:

- exact additive reciprocity on 500 finite coprime samples;
- the endpoint reciprocity exponents `7/8` and `6/7` and their margins over `3/4`;
- the Bourgain--Garaev necessary hostile-edge condition `gamma*k<6/7`;
- the constant parity sign `mu(r)=(-1)^omega(r)` on squarefree integers.

The checker ends

```text
G926 CHECK PASS
```

These computations diagnose algebra/exponent bookkeeping only.  They are not an analytic cancellation proof.

---

## 12. Claim ledger

| Claim | G926 status |
|---|---|
| exact top shell keeps `mu(r),h,p1,p2` before positivity | frozen G872 + exact packet |
| G868 clean top arithmetic lands at `Q^2` | frozen PASS |
| positive level direct sum can exploit `mu(r)` | **NO; frozen G872 sign-gauge theorem** |
| fixed `omega(r)=k` has Möbius oscillation | **NO; sign is constant `(-1)^k`** |
| fixed `omega(r)=k` conductor count has one `1/log Q` | **NEW PROVED LEMMA** |
| bounded `omega(r)<=K` top cell gains `L^{-1+o(1)}` | **NEW PROVED COMPONENT** |
| bounded factor count alone closes full restored G926 | **NO; restoration budget not paid automatically** |
| additive reciprocity produces prime modulus | **NO; modulus is `s p1 p2`** |
| reciprocity source length is too short | **NO; it is `u^(6/7..7/8)`** |
| FKM prime-modulus theorem literally applies | **NO** |
| Bourgain--Garaev arbitrary-modulus lemma is relevant | **YES, primary-source interface** |
| high `omega(r)` automatically meets BG hypotheses | **NO** |
| necessary BG volume condition at hostile edge | **`gamma*k<6/7`, PROVED** |
| printed BG theorem guarantees this condition | **NO / no quantitative `k(gamma)` relation exposed** |
| exact remaining obstruction | **high-`omega` factor entropy + anti-concentration + one-count** |
| whole `v=1` shell closed | **NO** |
| M2 closed | **NO** |
| binary Goldbach proved | **NO — OPEN** |

---

## Parent-facing bottom line

G926 materially narrows the M2 signed top-shell problem.  The `v=1` packet is not uniformly hard across conductor arithmetic.  Every fixed squarefree factor-count sector already has a genuine extra conductor-density logarithm: for fixed `K`, the clean top contribution with `omega(r)<=K` is at most
\[
Q^2(\log Q)^{-1}(\log\log Q)^{K-1}.
\]
This gain is pure sparsity, since `mu(r)` is constant on each fixed-`omega` sector.  Therefore a future cross-level Möbius theorem need not be conceptualized as acting on prime or bounded-almost-prime conductors; its genuine domain is the unbounded-factor-count near-primitive family.

Additive reciprocity then gives the sharp signed coordinate: a length `Q=u^(6/7..7/8)` Möbius reciprocal sum modulo the physical composite modulus `u=s p1 p2`.  The length is generous, but FKM is prime-modulus and does not attach.  Bourgain--Garaev does allow arbitrary moduli, yet its theorem requires a theorem-prescribed number `k(gamma)` of genuinely large anti-concentrated independent sets.  Even before anti-concentration, a physical factor-block implementation needs `2 beta gamma k<1`, hence `gamma k<6/7` at the hostile endpoint; the printed theorem gives no relation ensuring this, and high `omega(r)` does not itself supply usable positive-power factor entropy.

The sharp survivor is therefore the **high-factor-count but potentially low-factor-entropy signed near-primitive top shell**.  A successor must either prove a direct semiprime-modulus Möbius-reciprocal theorem for that exact physical packet, or prove a one-count factor-entropy decomposition that legally enters a general-modulus multilinear theorem while disposing of low-entropy exceptions with enough logarithmic margin.

G926 proves neither successor theorem.  M2 and Goldbach remain OPEN.
