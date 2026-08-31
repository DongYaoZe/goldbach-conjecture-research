# G574 RESULT — hostile replay of the G561 fixed-r reciprocal-Gram component deletions

Date: 2026-08-31
Status: **PARTIAL CERTIFICATION + MATERIAL REPAIR. G561's general polylog high-gcd deletion is not certified; the promoted Route242 macroscopic-prime component admits a stronger fixed-power repair. Whole U1 equality nucleus remains OPEN. Goldbach OPEN.**

## Verdict

G574 independently rebuilt the fixed-residual Cauchy/Gram geometry from Route242, G550, Irving and Fouvry--Shparlinski **before** reading G561's result. The hostile replay gives the following outcome.

1. **The reciprocal Gram encoding is correct.** For fixed residual `r`, the G550 prime-pair sum is exactly the off-diagonal of the Cauchy Gram matrix of prime-indexed reciprocal vectors.
2. **The Gram diagonal is fixed-power harmless.** Its restored power exponent is `2 beta - 1/4`, at most `11/12` on the transition strip.
3. **The very-close-prime-pair count is correct.** Brun--Titchmarsh gives
   \[
   \#\{p_1,p_2\asymp G:0<|p_1-p_2|\le G/L^B\}
   \ll_B G^2L^{-B-2}.
   \]
   On the promoted Route242 fixed-`J` macroscopic-prime residual component, all divisor and source-family restoration costs are fixed logarithmic/constant costs, so choosing fixed `B` sufficiently large gives arbitrary prescribed logarithmic deletion.
4. **G561's claimed arbitrary-log deletion of the large-residual-gcd component for an arbitrary squarefree fixed `r` is not proved.** The step
   \[
   \sum_{\substack{d\mid r\\d\ge L^B}}\frac1{\phi(d)}
   \ll L^{-B}N^{o(1)}
   \quad\Longrightarrow\quad
   L^{-B+o(1)}
   \]
   illegally treats `N^{o(1)}` as `L^{o(1)}`. A primorial-type physical residual shows that the positive divisor tail itself can be only a negative power of `log log N`, not a negative power of `log N`.
5. **There is a clean general repair:** for arbitrary squarefree `r`, a threshold `(p_1-p_2,r)>=N^delta` with any fixed small `delta>0` is fixed-power negligible by the same divisor-union argument. Thus that argument safely leaves `(p_1-p_2,r)<N^delta`, not a polylogarithmic gcd.
6. **On Route242 the repair is much stronger.** There
   \[
   r=t_1\cdots t_J,
   \qquad t_j\asymp N^{\rho_j},
   \qquad \rho_j>0,
   \]
   with fixed `J`. If `(p_1-p_2,r)>1`, one of the macroscopic primes `t_j` divides `p_1-p_2`. Brun--Titchmarsh then gives a fixed-power saving `N^{-rho_*}`, `rho_*:=min_j rho_j>0`. Consequently **every nontrivial residual-gcd pair is fixed-power negligible on Route242**. The corrected hard core there may be restricted to
   \[
   \boxed{(p_1-p_2,r)=1.}
   \]
7. The direct 2026 complete-Kloosterman and varying-modulus theorem interfaces remain mismatched. The newest August-2026 Kloosterman-product theorem of Milićević--Robinson--Shupe is for complete sums to odd prime-power moduli `p^n` and does not attach to the linked squarefree/multi-prime modulus `r p_1p_2` here.

Thus G574 **repairs rather than promotes G561 verbatim**. The parent-facing Route242 hard Gram problem is actually cleaner than G561 stated, but the same polylog-gcd reduction is not currently certified for the unrestricted squarefree residual family.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Exact transition geometry

Work on a compact strict cell

\[
\frac9{16}<\beta<\frac7{12},
\qquad L=\log N,
\]
with fixed adversarial even target `N`. Put

\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta,
\]
\[
R=N^\lambda Z,
\qquad
G=N^\nu/Z,
\qquad 1\le Z\le L^C,
\]
\[
P=N^\beta,
\qquad
H=N^{\beta-1/2}.
\]
Then

\[
RG=N^{1/2},
\qquad R=H^2Z.
\]

A point which matters for every Brun--Titchmarsh application is the **strict fixed-power separation**

\[
\boxed{
\nu-\lambda=\frac52-4\beta\ge\frac16.
}
\tag{1.1}
\]

Hence

\[
\boxed{
\frac RG\le N^{-1/6+o(1)}.
}
\tag{1.2}
\]

In particular every divisor `d|r` is far below the giant-prime interval scale `G`; the feared endpoint `d` approaching `G` does **not** occur in this transition geometry. For fixed `B`, also

\[
G/L^B\gg R
\]
by a fixed power. Thus the short-interval and progression forms of Brun--Titchmarsh used below stay uniformly away from their `y=k` endpoint.

---

## 2. Independent reconstruction of the Gram matrix

Let

\[
A=Nh
\]
for one nonzero material frequency `h`. Before expanding the prime square, define the exact prime-indexed vector schematically by

\[
v_p(n)=b_{r,p,h}(n)e_n(A\overline{rp}),
\tag{2.1}
\]
where `b` contains the inherited one-count selector, smooth factors and exact coprimality restrictions.

The fixed-`r` Cauchy energy is

\[
\boxed{
\sum_{n\asymp P}
\left|\sum_{p\asymp G\atop p\ {
m prime}}v_p(n)\right|^2.
}
\tag{2.2}
\]

Expanding gives a diagonal plus the off-diagonal Gram form. For `p_1\ne p_2`, additive reciprocity gives the exact phase identity

\[
\begin{aligned}
&e_n(A\overline{rp_1})
\overline{e_n(A\overline{rp_2})}\\
&\quad=
 e_{rp_1p_2}\!\left(A(p_1-p_2)\bar n\right)
 e\!\left(\frac{A}{nrp_1}-\frac{A}{nrp_2}\right).
\end{aligned}
\tag{2.3}
\]

Thus the G550/G561 incomplete reciprocal sum with modulus

\[
c=rp_1p_2
\tag{2.4}
\]
and numerator

\[
b=A(p_1-p_2)
\tag{2.5}
\]
is literally the Gram off-diagonal, including the Archimedean reciprocity factor.

The task-local checker verified (2.3) on 10,384 exact coprime integer tuples. This is a `proved_lemma`, not a heuristic compression.

---

## 3. Primary Irving and Fouvry--Shparlinski audit

Irving's Lemma 3.2 first takes the outer triangle over his `l`, then applies Cauchy and obtains an off-diagonal in `m_1,m_2`. Under the transition map

\[
l=r,
\qquad m=p,
\]
this is exactly the fixed-residual prime Gram above.

After reciprocity, Irving invokes the short reciprocal-sum estimate from Fouvry--Shparlinski. The latter's exact Lemma 2.1 contains, besides the Ramanujan/gcd term, the square-root contribution

\[
\boxed{
\tau(c)\tau((b,c))\log(2c)c^{1/2}.
}
\tag{3.1}
\]

For

\[
c=rp_1p_2,
\qquad b=A(p_1-p_2),
\]
this is the factor whose divisor-family and numerator-gcd restoration must be audited. It is not source-legal in a fixed-log task to replace all of (3.1) by an unspecified `N^epsilon` and later claim an arbitrary logarithmic gain.

Irving's later removal of numerator coprimality writes

\[
(l,a)=u,
\qquad (m,a/u)=v,
\qquad a=uvc,
\]
and his published theorem absorbs the resulting family count into `a^epsilon`. G574 does **not** use that `a^epsilon` as a logarithmic budget. On Route242 the selected macroscopic numerator-gcd layers are already fixed-power small, while the surviving primitive layer has a bounded fixed family ledger.

---

## 4. The Gram diagonal is harmless

The restored diagonal power exponent is

\[
E_{\rm diag}
=\lambda+\beta+\frac\nu2
=2\beta-\frac14.
\tag{4.1}
\]

At the hostile endpoints,

\[
E_{\rm diag}(9/16)=\frac78,
\qquad
E_{\rm diag}(7/12)=\frac{11}{12}.
\]

Hence

\[
\boxed{E_{\rm diag}<1}
\]
uniformly on every compact strict cell. The `p_1=p_2` term is a separate fixed-power-negligible component and must not be hidden inside either of the off-diagonal deletions below.

---

## 5. Very close prime pairs: certified

Fix `B>0` and put

\[
\Delta=G/L^B.
\]

For each prime `p_1\asymp G`, Montgomery--Vaughan's Brun--Titchmarsh theorem in a short interval gives

\[
\#\{p_2\ {
m prime}:0<|p_2-p_1|\le\Delta\}
\ll_B \frac{\Delta}{\log\Delta}.
\]

Because `G` is a fixed positive power of `N` and `B` is fixed,

\[
\log\Delta\asymp\log G\asymp L.
\]

Also `#\{p_1\asymp G\}\ll G/L`. Therefore

\[
\boxed{
\#\{(p_1,p_2):0<|p_1-p_2|\le G/L^B\}
\ll_B G^2L^{-B-2}.
}
\tag{5.1}
\]

On the Route242 promoted residual family,

\[
r=t_1\cdots t_J
\]
with fixed `J`, so

\[
\tau(r)=2^J,
\qquad
\tau(rp_1p_2)=O_J(1).
\]
The gcd divisor in (3.1) is also at most `O_J(1)` after the already-separated numerator layers. Thus the same legal termwise Fouvry--Shparlinski root estimate gives

\[
\boxed{
\mathfrak K_r^{\rm close}(B)
\ll
R^{1/2}G^3L^{-B-2+C_{\rm src}},
}
\tag{5.2}
\]
for one fixed source/restoration exponent `C_src`.

No numerical value of `C_src` is invented. For every requested fixed logarithmic saving, choose `B` symbolically larger than that fixed ledger. Hence the close-pair component is hostile-certified on Route242.

### Guardrail for unrestricted r

For a completely arbitrary squarefree fixed residual, the pointwise factor `tau(r)` in (3.1) is only `N^{o(1)}` in general. Thus a **uniform fixed-r** statement with arbitrary-log saving cannot simply spend that factor. To promote (5.1) outside Route242 one must use the existing physical residual first-moment/divisor-family restoration rather than a pointwise `N^{o(1)}` substitution. The combinatorial pair count (5.1) itself is correct.

---

## 6. G561 large-gcd deletion: exact hostile failure

G561 sets

\[
D=L^B
\]
and observes correctly that if

\[
(p_1-p_2,r)\ge D,
\]
then some divisor `d|r`, `d>=D`, satisfies

\[
p_1\equiv p_2\pmod d.
\]

For every such `d`, Brun--Titchmarsh is legal in the present geometry and yields

\[
\#\{p_1,p_2\asymp G:\ p_1\equiv p_2\pmod d\}
\ll
\frac{G^2}{\phi(d)L^2}.
\tag{6.1}
\]

The failure occurs in the next step. G561 uses

\[
\tau(r)=N^{o(1)},
\qquad
\phi(d)^{-1}\ll d^{-1}N^{o(1)}
\]
to obtain

\[
\sum_{\substack{d\mid r\\d\ge D}}rac1{\phi(d)}
\ll D^{-1}N^{o(1)},
\tag{6.2}
\]
and then treats (6.2), with `D=L^B`, as an arbitrary negative power of `L`.

That implication is invalid:

\[
\boxed{N^{o(1)}\ne L^{o(1)}.}
\]

More strongly, the **positive divisor tail itself** need not have logarithmic-power decay.

### Primorial-type physical residual test

Choose a fixed `c` with `0<c<lambda`, let

\[
r_0=\prod_{q\le cL}q,
\]
and multiply by one further prime of the appropriate size if necessary to place

\[
r\asymp N^\lambda Z.
\]
This gives an admissible squarefree residual retaining all primes in `[cL/2,cL]`.

Fix `B` and an integer `k>B`. Consider divisors `d|r` formed from `k` distinct primes in `[cL/2,cL]`. For large `N`,

\[
d\ge (cL/2)^k\ge L^B.
\]
The number of such divisors is

\[
\gg_k \left(\frac{L}{\log L}\right)^k,
\]
and each satisfies `d\ll_k L^k`. Hence

\[
\sum_{\substack{d\mid r\\d\ge L^B}}rac1{\phi(d)}
\ge
\sum_{d\ {
m as\ above}}\frac1d
\gg_k
\frac1{(\log L)^k}.
\tag{6.3}
\]

The right side of (6.3) is much larger than `L^{-A}` for every fixed `A>0` as `N` tends to infinity.

This does **not** prove that the actual union of prime-pair congruence events has the same lower bound, because the events for different divisors overlap. It does prove that G561's positive divisor-union estimate cannot establish its advertised polylog high-gcd deletion for arbitrary squarefree `r`.

Classification:

\[
\boxed{
\text{G561 Section 5 proof: refuted at fixed-log level;}
\quad
\text{the desired arbitrary-r }L^B\text{ component theorem: OPEN.}
}
\tag{6.4}
\]

---

## 7. Safe repair for arbitrary squarefree residuals

The same positive divisor-union method becomes valid if one asks only to delete a genuinely large gcd.

Fix

\[
0<\delta<\frac18
\]
(or any sufficiently small fixed `delta` below the residual exponent on the chosen compact cell), and put

\[
D=N^\delta.
\]

Then (6.2) gives

\[
\sum_{\substack{d\mid r\\d\ge N^\delta}}rac1{\phi(d)}
\ll
N^{-\delta+o(1)}.
\]
Even after every fixed number of divisor/source `N^{o(1)}` factors, this is a fixed-power saving. Therefore

\[
\boxed{
(p_1-p_2,r)\ge N^\delta
}
\tag{7.1}

is a genuinely negligible component for arbitrary squarefree `r` by this architecture.

The corresponding universally safe hard-core reduction is only

\[
\boxed{
(p_1-p_2,r)<N^\delta,
}
\tag{7.2}

not `(p_1-p_2,r)<L^B`.

This is a repair of the proof architecture, not a claim that `N^delta` is the optimal threshold.

---

## 8. Route242 repair: all nontrivial residual gcds are fixed-power small

The actual promoted Route242 component is far more structured than an arbitrary squarefree residual. It has

\[
\boxed{
r=t_1\cdots t_J,}
\tag{8.1}
\]
where `J` is fixed and

\[
t_j\asymp N^{\rho_j}\times L^{O(1)},
\qquad
\rho_j>0,
\qquad
\sum_j\rho_j=\lambda.
\]
On a fixed cell put

\[
\rho_*:=\min_j\rho_j>0.
\]

If

\[
(p_1-p_2,r)>1,
\]
then some selected macroscopic prime satisfies

\[
t_j\mid p_1-p_2.
\]

For fixed `p_1`, Brun--Titchmarsh in the progression `p_2 congruent p_1 (mod t_j)` gives

\[
\#\{p_2\asymp G:p_2\equiv p_1\pmod{t_j}\}
\ll
\frac{G}{\phi(t_j)\log(G/t_j)}.
\]

Since

\[
t_j\le r\asymp R,
\qquad R/G\le N^{-1/6+o(1)},
\]
we have uniformly

\[
\log(G/t_j)\asymp L.
\]
Summing over `p_1` and the fixed `J` choices gives

\[
\boxed{
\#\{p_1,p_2:(p_1-p_2,r)>1\}
\ll_J
\frac{G^2}{L^2}
\sum_{j=1}^J\frac1{\phi(t_j)}
\ll_J
\frac{G^2}{L^2}N^{-\rho_*+o(1)}.
}
\tag{8.2}
\]

Because `J` is fixed,

\[
\tau(r)=2^J
\]
and all residual divisor factors in the Fouvry--Shparlinski square-root term are bounded independently of `N`. Therefore (8.2) yields

\[
\boxed{
\mathfrak K_r^{(\mathrm{gap},r)>1}
\ll
R^{1/2}G^3N^{-\rho_*+o(1)}L^{-2+C_{\rm src}}.
}
\tag{8.3}
\]

This is fixed-power negligible, so no logarithmic ledger can revive it.

Hence the promoted Route242 hard Gram off-diagonal may be sharpened all the way to

\[
\boxed{(p_1-p_2,r)=1.}
\tag{8.4}
\]

This is stronger than G561's claimed `<L^B` condition and, unlike that claim, is fully compatible with the actual Route242 residual structure.

---

## 9. Numerator gcds and primitive core

Let again

\[
A=Nh.
\]

There are two separate numerator issues.

### 9.1 Selected macroscopic residual primes dividing A

If some `t_j|A`, the inherited Route242 numerator-gcd audit already places this in a fixed-power-small macroscopic-prime numerator layer. It must stay separate; G574 does not silently call it primitive.

### 9.2 Giant prime p dividing A

A fixed integer `A` has only

\[
O\!\left(\frac{\log|A|}{\log G}\right)=O(1)
\]
prime divisors in a fixed positive-power window `p\asymp G`. Thus pairs containing a giant prime divisor of `A` are fixed-power sparse relative to the full `G^2/L^2` pair family.

After deleting these already-safe layers, the Route242 hard core can impose

\[
(A,rp_1p_2)=1.
\tag{9.1}
\]

Together with (8.4) and distinctness of `p_1,p_2`, this gives

\[
\boxed{
(A(p_1-p_2),rp_1p_2)=1.
}
\tag{9.2}
\]

Thus the exact Fouvry--Shparlinski gcd factor `tau((b,c))` becomes **1** on the corrected primitive hard core. This is a useful theorem-interface simplification.

---

## 10. Corrected hard Gram core

For Route242, after choosing fixed `B` large enough to delete the close-pair strip, and after the fixed-power diagonal/numerator/residual-gcd deletions above, the genuinely unknown Gram core can be taken to satisfy

\[
\boxed{
\begin{gathered}
p_1\ne p_2,\\
|p_1-p_2|>G/L^B,\\
(p_1-p_2,r)=1,\\
(A,rp_1p_2)=1.
\end{gathered}
}
\tag{10.1}
\]

Let `O_r^core` denote the exact off-diagonal with all inherited one-count and smooth weights retained on (10.1). Termwise Fouvry--Shparlinski plus prime cardinality remains of the form

\[
|\mathcal O_r^{\rm core}|
\ll
R^{1/2}G^3L^{-2+C_{\rm src}}.
\tag{10.2}
\]

The G550 logarithmic successor remains:

\[
\boxed{
|\mathcal O_r^{\rm core}|
\ll
R^{1/2}G^3L^{-4-2\eta+C_{\rm src}}
}
\tag{10.3}
\]

for some fixed `eta>0`, equivalently an extra `L^{-2-2eta}` before Irving's final square root after charging the fixed source ledger.

Compared with G561, (10.3) is now asked only on a **primitive, non-close, residual-gcd-one** prime Gram matrix. This is the sharpest certified Route242 theorem target produced by the hostile replay.

For arbitrary squarefree residuals, replace `(p_1-p_2,r)=1` in (10.1) by the safe condition `(p_1-p_2,r)<N^delta` unless a genuinely new averaged-gcd theorem is supplied.

---

## 11. Modern complete-Kloosterman interfaces: no new attachment

G574 independently retested the primary theorem statements used in G561.

### Pascadi

The current non-abelian/composite-modulus bilinear theorems accept literal bilinear forms

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\]
for one modulus `c` with explicit length/factorization conditions. The G574 completed geometry remains strongly unbalanced.

### Blomer--Pascadi

Their 2026 all-modulus theorem gives an explicit function `H(M,N,c)` for the same fixed-modulus bilinear complete-Kloosterman form. In the G550/G561 completion,

\[
c\asymp rp_1p_2\asymp N^{2-2\beta}/Z,
\]
\[
D\asymp c/P\asymp N^{2-3\beta}/Z,
\qquad
H=N^{\beta-1/2},
\]
and exactly

\[
\boxed{DH/c=N^{-1/2}.}
\tag{11.1}
\]

The available direct bilinear gain is fixed-power too weak relative to the Weil scale in this unbalanced pair.

### Blomer--Risager--Shparlinski

Their triple theorem controls

\[
\sum_{m\sim M}\sum_{n\sim N}
\left|\sum_{c\le X}S(m,n;c)\right|
\]
and hence averages a **full modulus interval with the Kloosterman arguments fixed independently**. The physical G574 support instead has the linked sparse family

\[
\boxed{
(c,b)=(rp_1p_2,\ A(p_1-p_2)).
}
\tag{11.2}
\]
The same prime pair generates both modulus and argument. The cited theorem does not accept this quantifier.

### Milićević--Robinson--Shupe, August 2026

The new paper *Sums of products of Kloosterman sums to prime power moduli* proves bounds for complete sums of products of additively shifted normalized Kloosterman sums to

\[
\boxed{q=p^n}
\]
with `p` an odd prime. Its main theorem is a prime-power stationary-phase/alignment theorem. The Route242/G574 completion modulus `rp_1p_2` is squarefree or a product of several distinct macroscopic primes, and the target is an incomplete/linked prime-pair family rather than the complete shifted-product sum of that theorem.

Thus this newest 2026 result also supplies no literal attachment.

No audited modern theorem closes (10.3).

---

## 12. Source-legal Brun--Titchmarsh range

The form used above is Montgomery--Vaughan's Theorem 2 from *The large sieve* (Mathematika 20 (1973), 119--134): for `y>k` and `(ell,k)=1`,

\[
\pi(x+y;k,\ell)-\pi(x;k,\ell)
<
\frac{2y}{\phi(k)\log(y/k)}.
\tag{12.1}
\]

Two uses occur.

1. **Close pairs:** `k=1`, `y\asymp G/L^B`, so `log(y/k)\asymp L`.
2. **Route242 residual congruence:** `k=t_j<=R`, `y\asymp G`; by (1.2), `G/t_j>=G/R>=N^{1/6-o(1)}`, so again `log(y/k)\asymp L`.

Therefore there is no hidden Brun--Titchmarsh endpoint failure in the actual transition component. The failure in G561 Section 5 is solely the subsequent fixed-log divisor-tail summation.

---

## 13. Classification

| Claim | G574 verdict |
|---|---|
| fixed-r prime-pair energy is an exact reciprocal Gram matrix | **proved_lemma** |
| CRT/reciprocity identity producing modulus `rp1p2` and numerator `A(p1-p2)` | **proved_lemma** |
| Gram diagonal is fixed-power negligible | **proved_lemma** |
| BT is legal when `d|r` in the transition strip | **literature + proved scale check** |
| close-pair count `G^2 L^{-B-2}` | **literature-dependent proved component count** |
| Route242 close-pair component has arbitrary fixed log saving for large fixed B | **proved component theorem** |
| G561 deduction `D=L^B`, `D^-1 N^o(1)` => arbitrary log saving | **refuted** |
| positive divisor tail for arbitrary squarefree r is itself `L^{-A}` for large B | **refuted as a general positive-divisor estimate by primorial-type residual** |
| actual arbitrary-r prime-pair high-gcd `L^B` component is negligible | **OPEN; G561 proof does not establish it** |
| arbitrary-r high-gcd threshold `N^delta` is fixed-power negligible | **proved component repair** |
| Route242 any nontrivial residual gcd `(p1-p2,r)>1` is negligible | **proved fixed-power component theorem** |
| corrected Route242 hard core may impose `(p1-p2,r)=1` | **proved reduction** |
| selected macroscopic numerator-gcd states | **inherited Route242 fixed-power safe** |
| primitive corrected core has F--S numerator gcd factor 1 | **proved_lemma** |
| Pascadi / Blomer--Pascadi current fixed-modulus bilinear theorem closes core | **theorem-hypothesis/scale mismatch** |
| BRS varying-modulus theorem closes linked `(c,b)` family | **theorem-quantifier mismatch** |
| Aug-2026 prime-power Kloosterman-product theorem closes linked multi-prime modulus | **theorem-hypothesis mismatch** |
| extra `L^{-2-2eta}` hard-core Gram quasi-orthogonality | **OPEN / candidate theorem** |
| whole U1 equality nucleus | **OPEN** |
| Goldbach | **OPEN** |

---

## 14. Validation and source ledger

Task-local checker:

`outputs/G574/checker.py`

SHA-256:

`6f59ecf19c8055bd7390cf08b593c7431b8630a9995862fd1ca0b72bf6a2b3a7`

It passed:

- 10,384 exact rational CRT/reciprocity identities for the Gram phase;
- `nu-lambda>=1/6` across exact hostile endpoint/rational tests;
- diagonal exponent `2 beta-1/4<1`;
- exact completion identity `DH/c=N^-1/2`.

Primary/source ledger used directly:

1. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2. G550 primary cache SHA-256:
   `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.
2. É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Lemma 2.1. G550 primary cache SHA-256:
   `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.
3. H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119--134, Theorem 2; original public author copy/web text directly inspected.
4. A. Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, current source SHA-256:
   `89bbb2e677d13d8f1f8a0b6e5f3c95bbaaf9152bb67bb6f628a3d5927330425b`.
5. V. Blomer and A. Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, source SHA-256:
   `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.
6. V. Blomer, M. S. Risager and I. E. Shparlinski, *Triple sums of Kloosterman sums and the discrepancy of modular inverses*, source SHA-256:
   `5685a5fcd90f180e36f7270f23b3e79213e73a6b3812ab9c92d488b0193e59f1`.
7. D. Milićević, C. Robinson and C. Shupe, *Sums of products of Kloosterman sums to prime power moduli*, arXiv:2608.21346. Task-local source archive SHA-256:
   `691ee911d8c15848804fb74b94bab9c1b636ca8cf0a4b4afab2688d7d1073876`.

The G561 RESULT/TRACE was read only **after** the independent G574 Gram/count reconstruction had been persisted in `TRACE.md`, as required by the blindness protocol.

No target averaging is used anywhere. No Lean/lake command was run. No push was performed.

## Final conclusion

G561 identified the right Gram obstruction, but its two component reductions do not survive hostile replay in exactly the same form. The close-pair reduction is sound. The arbitrary-squarefree residual `L^B` high-gcd reduction spends an uncontrolled `N^{o(1)}` and is therefore not a fixed-log theorem.

For the **actual promoted Route242 macroscopic-`J` residual component**, however, the structural prime windows repair the issue more strongly: every nontrivial residual gcd forces a congruence modulo one fixed-positive-power selected prime and is fixed-power negligible. The surviving theorem-facing core is therefore

\[
\boxed{
|p_1-p_2|>G/L^B,
\qquad
(p_1-p_2,r)=1,
\qquad
(A,rp_1p_2)=1,
}
\]

and the only remaining analytic request is genuine prime-indexed reciprocal-vector quasi-orthogonality giving the extra `L^{-2-2eta}` before Irving's square root.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
