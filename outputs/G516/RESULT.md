# G516 RESULT — the G493 prime-divisor incidence has an exact Möbius-graph / factor-pair coordinate, but generic character or geometric dispersion does not supply the missing H gain

Date: 2026-08-31
Durable child: `goldbach-g516-260830`

## Verdict

**Structural progress and two exact no-free-lunch lemmas; no H-scale cancellation theorem and no M2 deletion.**

On the hostile-certified primitive balanced M2 face inherited from G475/G493,

\[
\frac47<\beta<\frac7{12},\qquad
Q=N^{1/2},\qquad
P=N^{\beta/2},\qquad
H=N^{\beta-1/2},\qquad
L=\frac QP=\frac PH,
\]
G493 reduced the post-`h`-Poisson nonresonant energy to the signed incidence

\[
\boxed{p\mid Nr-kd(d+qr)},
\qquad p,q\asymp P,\quad d\asymp Q,\quad 0<|r|,|k|\ll L,
\tag{516.1}
\]
with coefficient `mu(d) mu(d+qr)` and smooth dual weight
\[
H\widehat W(Hk/p).
\]
Its absolute divisor-switching bound is
\[
\mathfrak E_{\rm off}\ll P Q H L^2 N^{o(1)},
\tag{516.2}
\]
and closure needs an additional factor
\[
\boxed{H N^\eta}
\tag{516.3}
\]
at the energy level for some fixed `eta>0` on every compact M2 substrip.

G516 finds three useful facts.

1. The two Möbius factors admit an exact **factor-pair/Liouville compression**. Put
   \[
   e=d+qr,\qquad m=de.
   \]
   Then
   \[
   \boxed{\mu(d)\mu(e)=\lambda(m)\mu^2(d)\mu^2(e)}
   \tag{516.4}
   \]
   identically, and the incidence becomes
   \[
   \boxed{km\equiv Nr\pmod p.}
   \tag{516.5}
   \]
   For fixed `(q,r,m)` there is at most one positive factor pair `(d,e)` with `e-d=qr` and `de=m`. Thus the binary Möbius structure can be represented by one Liouville sign together with a very rigid near-square factor-pair selector. This is a genuine new coordinate, but not a cancellation theorem: the selector remembers the whole shifted binary problem.

2. For fixed `(p,q,d)`, (516.1) is the graph of a fractional-linear map
   \[
   \boxed{
   k\equiv \frac{Nr}{d(d+qr)}\pmod p.
   }
   \tag{516.6}
   \]
   Since the nonzero sector forces `p\nmid Ndr(d+qr)`, this is a nondegenerate Möbius transformation of `r mod p`. Generic interval completion therefore gives only the standard graph-incidence scale
   \[
   \#\{r,k\in I_L:k=f(r)\}
   =\frac{L^2}{p}+O(p^{1/2}\log^2p)
   \tag{516.7}
   \]
   for interval boxes (up to harmless endpoint conventions). In the present geometry
   \[
   L=P^\ell,\qquad H=P^\theta,\qquad
   \ell=\frac1\beta-1,\quad \theta=2-\frac1\beta,\quad \ell+\theta=1,
   \]
   with
   \[
   \frac57<\ell<\frac34,\qquad \frac14<\theta<\frac27.
   \]
   Hence the expected term has size
   \[
   \frac{L^2}{P}=P^{2\ell-1},\qquad \frac37<2\ell-1<\frac12,
   \]
   while the generic Weil-completion error is `P^(1/2+o(1))`. It is exactly critical only as `beta downarrow 4/7` and is larger everywhere inside the strict M2 strip. More importantly, the main density `L^2/P=L/H` is exactly the unsigned density already encoded by G493. Geometry alone cannot provide the extra factor `H`; any successful theorem must exploit the retained sign.

3. Detecting (516.5) by a full additive or multiplicative character expansion cannot simply be stacked on top of G493's divisor-switching gain.

   * **Additive detection exactly reverses the useful `h`-Poisson coordinate.** For any dual weight `v(k)`,
     \[
     \sum_kv(k)1_{kD\equiv Nr(p)}
     =\frac1p\sum_{a\bmod p}e_p(-aNr)\sum_kv(k)e_p(aDk).
     \tag{516.8}
     \]
     Taking
     \[
     v(k)=H\widehat W(Hk/p)
     \]
     and applying Poisson in `k` reconstructs the original short physical `h` packet and reciprocal phase
     \[
     \sum_hW(h/H)e_p(-Nhr\overline D).
     \tag{516.9}
     \]
     Thus an additive-character expansion of the prime-divisor incidence is not a new independent source of cancellation; it is Fourier inversion back to the G475 coordinate.

   * **Full multiplicative-character orthogonality re-expands the prime family that divisor switching compressed.** On the nonzero unit sector one has
     \[
     1_{kD\equiv Nr(p)}
     =\frac1{p-1}\sum_{\chi\bmod p}
     \chi(kD\overline{Nr}).
     \tag{516.10}
     \]
     This restores all `p~P` moduli instead of using the fact that a fixed nonzero
     \[
     F=Nr-kD
     \]
     has only `N^{o(1)}` prime divisors `p~P`. Consequently one may not multiply a character-sum saving by G493's divisor-switching `p`-family saving as if they were independent.

There is also a sharp optimistic Burgess guardrail. Define
\[
K_p(\chi)
:=H\sum_k\widehat W(Hk/p)\chi(k).
\tag{516.11}
\]
For nonprincipal primitive `chi mod p`, finite Fourier inversion and the Gauss sum convert this into `sqrt(p)` times a length-`H` character sum. Burgess with integer parameter `s>=1` gives the optimistic exponent
\[
|K_p(\chi)|
\ll
P^{1/2+\theta(1-1/s)+(s+1)/(4s^2)+o(1)}.
\tag{516.12}
\]
Even if one ignores the separate loss from re-expanding the `p` family and asks only that this beat the absolute `k` mass `HL=P` by a full factor `H`, one would need
\[
|K_p(\chi)|\ll P/H=L.
\tag{516.13}
\]
The exponent excess in (516.12) over `P^(1-theta)` is
\[
\Delta_s(\theta)
=-\frac12+2\theta-\frac\theta s+\frac{s+1}{4s^2}.
\tag{516.14}
\]
Since `theta>1/4`,
\[
\boxed{
\Delta_s(\theta)
=\frac1{4s^2}+\left(\theta-\frac14\right)\left(2-\frac1s\right)>0
}
\tag{516.15}
\]
for every finite Burgess parameter `s`. Thus even this deliberately optimistic per-character benchmark never reaches the required full `H` saving on the strict M2 strip. The actual full character expansion is weaker still because it forfeits the divisor-switching compression in `p`.

The principal multiplicative character is not the obstruction: for a separated `h~H` packet, Poisson gives `K_p(chi_0)=O(H N^{o(1)})`, which is below the absolute `P=HL` mass. The obstruction is the joint nonprincipal signed moment coupled to the sparse-divisor condition.

Current literature checked here does not bridge that joint interface. The 2023 Klurman--Mangerel--Teravainen prime-modulus progression results and the 2026 Matomaki--Teravainen Linnik-type multiplicative-function theorem operate at single-multiplicative-function progression interfaces (not the weighted binary factor-pair incidence), and the natural `x >= q^(2+epsilon)` scale is longer than the present `Q=P^(1/beta)` with `1/beta<7/4<2`. Teravainen's 2026 quantitative polynomial-pattern Möbius estimates give logarithmic-type quantitative decay for fixed polynomial systems, not the fixed-power `H` gain for this growing-coefficient, prime-divisor-weighted binary family. Banks--Shparlinski 2026 proves nontrivial multiple-Möbius sums but explicitly leaves corresponding binary analogues out of reach. Modern Kloosterman bilinear theorems attach only after a completion which, by G475 and (516.8)--(516.9), reconstructs the previously certified nonseparable completion interface.

Therefore G516 does **not** prove (516.3), diagonal-sized M2 energy, primitive M2 deletion, H5 deletion, or Goldbach.

**Goldbach remains OPEN.**

---

## 1. Exact factor-pair / Liouville compression

Let
\[
e=d+qr.
\]
The Möbius product has the pointwise identity
\[
\mu(d)\mu(e)=\lambda(de)\mu^2(d)\mu^2(e).
\]
Indeed if either factor is not squarefree, both sides vanish; if both are squarefree, `lambda(de)=(-1)^(Omega(d)+Omega(e))=mu(d)mu(e)`, including primes common to both factors because they are counted twice in `Omega(de)`.

Define a smooth factor-pair selector
\[
\mathcal A_{q,r}(m)
:=\sum_{de=m\atop e-d=qr}
\mu^2(d)\mu^2(e)W(d,e;q,r).
\tag{516.16}
\]
Then the signed `(d,r)` part may be regrouped as
\[
\sum_m\lambda(m)\mathcal A_{q,r}(m).
\tag{516.17}
\]
For fixed `(q,r,m)`, substituting `e=d+qr` gives
\[
d^2+qrd-m=0,
\]
which has at most one positive root. Hence no uncontrolled representation multiplicity is introduced.

The incidence becomes
\[
km\equiv Nr\pmod p.
\]
This resembles a bilinear product congruence in `(k,m)` versus `r`, but `A_{q,r}(m)` is a thin, `r`-dependent near-square divisor selector. Treating it as an arbitrary coefficient discards precisely the binary arithmetic structure that must create the missing power.

**Status:** `proved_lemma`.

---

## 2. Fractional-linear graph geometry

With `D=d(d+qr)`, the nonzero incidence determines `k` uniquely modulo `p`:
\[
k\equiv Nr\overline D\pmod p.
\]
For fixed `(p,q,d)`,
\[
f(r)=N\bar d\,r\,(d+qr)^{-1}\pmod p.
\]
This has matrix representative
\[
\begin{pmatrix}N\bar d&0\\q&d\end{pmatrix}
\]
and nonzero determinant `N` modulo `p` in every admissible nonzero incidence cell. Thus it is a permutation of the projective line, with only the pole `d+qr=0` excluded; that pole is absent from the inherited unit support.

For intervals `I,J` of length `L<p`, completion of
\[
\sum_{r\in I}1_J(f(r))
\]
against additive Fourier coefficients reduces the nonzero frequencies to complete rational exponential sums of Weil size `O(sqrt(p))`. The `l1` norms of interval Fourier coefficients cost logarithms, yielding (516.7).

This establishes a useful benchmark but no signed gain. The expected density `L^2/p` is already exactly the `1/H` probability that G493's short dual residue lands in its length-`L` window. To improve (516.2) by another `H`, one needs cancellation of the signed factor-pair coefficient around that density.

**Status:** `proved benchmark / no closure`.

---

## 3. Exact additive Fourier reversal

Let `D` be a unit modulo `p` and put `c=Nr D^{-1} mod p`. For any function `v` on residue classes,
\[
\sum_{k\bmod p}v(k)1_{kD\equiv Nr(p)}=v(c).
\]
Using additive orthogonality gives (516.8). If `v` is the finite Fourier transform of the physical `h` packet, Fourier inversion returns the original reciprocal phase exactly.

For the actual smooth G493 weight, Poisson gives the continuous version:
\[
\sum_{k\in\mathbb Z}\widehat W(Hk/p)e_p(aDk)
=\frac pH\sum_{n\in\mathbb Z}W\!\left(\frac{np-aD}{H}\right),
\tag{516.18}
\]
up to the chosen Fourier-sign convention. Inserting (516.18) into (516.8), then reindexing `h=np-aD`, reconstructs (516.9). The rapidly decaying tails are exactly the same tails already controlled in G493.

So an approach that expands `1_{p|F}` additively and then hopes to invoke a new Kloosterman/spectral theorem must account for the fact that the first formal step simply reverses the transform that created the sparse incidence.

**Status:** `proved_lemma`.

---

## 4. Multiplicative-character coordinate and Burgess wall

On the unit sector, multiplicative orthogonality gives (516.10). The dual `k` transform is (516.11). For nonprincipal primitive `chi`, the Gauss identity gives schematically
\[
K_p(\chi)
=\varepsilon(\chi)\sqrt p
\sum_{h\asymp H}W(h/H)\overline\chi(h),
\qquad |\varepsilon(\chi)|=1,
\tag{516.19}
\]
with harmless sign/conjugation depending on Fourier convention.

Burgess yields (516.12), and the exact algebra (516.15) proves that no finite Burgess parameter reaches the optimistic full-`H` target (516.13) anywhere in the strict strip. At the lower endpoint `theta=1/4`, the miss is already `P^(1/(4s^2))`; moving into the strip adds
\[
P^{(\theta-1/4)(2-1/s)}.
\]

This is not a theorem that Burgess is globally optimal. It is a precise statement that **the ordinary one-dimensional Burgess input, even before paying the restored `p`-family cost, does not close G516**.

After character expansion the remaining arithmetic sum is a joint object of the shape
\[
\sum_{r,d}
\mu(d)\mu(d+qr)
\chi\!\left(\frac{d(d+qr)}r\right)
W_{q,r}(d),
\tag{516.20}
\]
followed by averaging over `p,q,chi`. A power saving in this exact signed moment could still succeed; no theorem checked here supplies the required strength. Applying positive second moments to (516.20) introduces a new product-ratio collision and loses the direct sparse-prime-divisor advantage.

**Status:** `exact reformulation + proved Burgess no-go for the standalone attachment`; joint moment open.

---

## 5. Literature/range audit

### Klurman--Mangerel--Teravainen (Proc. LMS 127, 2023)

Their short-arithmetic-progression theorems give strong average/exceptional-modulus information for bounded multiplicative functions. A particularly close consequence gives correct-order counts of either Möbius sign in every reduced class for almost all prime moduli once `x >= q^(2+epsilon)`.

In G516, the long physical variable has size
\[
Q=P^{1/\beta},\qquad \frac{12}7<\frac1\beta<\frac74<2.
\]
Thus this scale is below `P^(2+epsilon)`, and the actual coefficient is moreover the binary shifted product with the extra incidence/reciprocal selector. No direct attachment gives (516.3).

### Matomaki--Teravainen, *Linnik's problem for multiplicative functions* (arXiv:2605.27833, 2026)

The theorem finds opposite signs of suitable multiplicative functions in every reduced class by `q^(2+o(1))`, subject to the stated pretentious exception. This is again a single-function existence/sign-distribution result at a scale longer than the present `Q=P^(1/beta)` and does not estimate the weighted binary incidence.

### Teravainen, quantitative polynomial Möbius patterns (Mathematika, 2026)

The 2026 quantitative polynomial-pattern theorem gives strong logarithmic quantitative orthogonality of Möbius/Liouville to broad **fixed** polynomial systems. G516 has growing coefficients `q,k`, a prime-divisor selector whose modulus is itself averaged, and requires a fixed power `H=N^(beta-1/2)`. The theorem does not supply that power.

### Banks--Shparlinski, *Multiple sums with the Möbius function* (QJM 77 (2026), 109--127)

This work gives nontrivial multi-variable Möbius estimates but explicitly distinguishes the inaccessible binary analogues. After all exact regroupings, G516 retains a binary Möbius/factor-pair core; the extra prime-divisor incidence does not put it inside a stated positive theorem.

### Kloosterman / spectral technology

The 2026 Blomer--Pascadi bilinear Kloosterman theorem is a genuine fixed-modulus advance, but the G516 sparse-divisor coordinate contains no complete Kloosterman sum. Manufacturing one by additive completion triggers the exact reversal (516.8)--(516.9), returning to the G475/G463 nonseparable completion interface.

**Literature verdict:** no audited theorem gives the required `H N^eta` energy saving.

---

## 6. What a genuinely new theorem must retain

A sufficient successor theorem should operate **before** either of the two no-free-lunch transformations destroys the useful structure. One clean form is: on every compact
\[
4/7<\beta<7/12,
\]
for the exact legal G493 smooth weights,
\[
\boxed{
\sum_{p,q\sim P}^{\rm prime}
\sum_{0<|r|,|k|\ll L}
\sum_{d\asymp Q}
\mu(d)\mu(d+qr)
H\widehat W(Hk/p)
1_{\substack{p\mid Nr-kd(d+qr)\\F\ne0}}
\ll P Q L^2 N^{-\eta}.
}
\tag{516.21}
\]
This is exactly G493's sufficient target (up to inherited `N^(o(1))` packet factors).

Equivalent factor-pair language replaces `mu(d)mu(d+qr)` by `lambda(m) A_{q,r}(m)` and the incidence by `km=Nr mod p`, but the theorem must retain the `r`-dependent factor-pair selector rather than replacing it by arbitrary coefficients.

The crucial lesson from G516 is that a future proof must obtain cancellation **jointly** from at least two of:

- the sparse prime-divisor nature of `F`;
- the signed binary Möbius / Liouville factor-pair coefficient;
- the Fourier-shaped short-`k` weight inherited from the smooth material frequency;
- averaging in `q,r,k,d`.

Using only generic fractional-linear incidence, ordinary one-dimensional Burgess, full additive Fourier expansion, or full character orthogonality does not reach the target.

---

## 7. Claim-status ledger

| Statement | Status |
|---|---|
| `mu(d)mu(e)=lambda(de)mu^2(d)mu^2(e)` | **proved_lemma** |
| factor-pair representation with at most one positive `(d,e)` for fixed `(q,r,m)` | **proved_lemma** |
| incidence becomes `km=Nr (mod p)` | **proved_lemma** |
| fixed `(p,q,d)` incidence is a nondegenerate fractional-linear graph | **proved_lemma** |
| generic interval graph bound `L^2/p + O(sqrt(p) log^2 p)` | **standard Weil-completion benchmark** |
| generic graph geometry alone supplies extra `H` | **NO** |
| additive detection of incidence reverses G493 `h`-Poisson | **proved_lemma / finite-DFT checked** |
| full character orthogonality may be stacked for free with divisor-switching `p` sparsity | **refuted as a bookkeeping step** |
| ordinary Burgess reaches even the optimistic full-`H` per-character target | **NO; exponent identity (516.15)** |
| joint signed character/factor-pair moment has a fixed-power theorem | **OPEN** |
| G493 target (516.21) proved | **NO / OPEN** |
| primitive M2 or H5 deleted | **NO** |
| Goldbach | **OPEN** |

## Parent-facing reusable statement

> **G516 prime-divisor-incidence audit.** The G493 nonresonant condition can be compressed exactly by `m=d(d+qr)` to `km=Nr (mod p)` with signed coefficient `lambda(m)` times a unique near-square factor-pair selector. For fixed `(p,q,d)` it is a fractional-linear `r -> k` graph, but generic Weil/interval completion has error `sqrt(P)`, critical at `beta=4/7` and too large inside the M2 strip, while its main density is exactly the unsigned `L/H` excess already found by G493. Additive detection of the incidence exactly Fourier-inverts the useful `h`-Poisson and returns the G475 reciprocal packet. Full multiplicative-character orthogonality re-expands the `p` family compressed by divisor switching, so its savings cannot be multiplied freely by the G493 gain; even the optimistic one-dimensional Burgess transform misses a full `H` by the exact positive exponent `1/(4s^2)+(theta-1/4)(2-1/s)`. No audited current theorem supplies the required joint signed `H N^eta` cancellation. A successor theorem must retain sparse prime divisors, the binary Möbius/factor-pair sign, and the Fourier-shaped `k` weight jointly.

**Goldbach remains OPEN.**
