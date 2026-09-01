# G760 RESULT — Li–Liu `(1+1.9)` sieve certificate with branch labels preserved

Date: 2026-09-01
Durable child: `goldbach-g760-260901`
Logical session: `s_6f02a57ef83dfabaf486d188`

## Verdict

**EXACT BRANCH DECOMPOSITION FOUND BEFORE THE SIEVE; EXACT POINTWISE SIGNED CERTIFICATE FOUND; THE PRIME/SEMIPRIME LABELS ARE MERGED BEFORE THE ANALYTIC `G_i` ESTIMATES. NO GOLDBACH CLOSURE.**

Working directly from Jiamin Li and Jianya Liu, *Theorem `(1+1.9)` on the Goldbach Conjecture*, arXiv:2606.05224v2, the correct project-level picture is:

1. The source count itself decomposes exactly and disjointly as
   \[
   D_{1,a}(N)=D_{\rm prime}(N)+D_{\rm semi}^{(a)}(N),\qquad 1<a<2.
   \]
2. Proposition 4.1 constructs an exact **pointwise signed weight** on the truncated Goldbach sequence. Its positive support is exactly a prime branch plus a restricted semiprime branch. This is the last place where those two branch labels can be recovered without undoing later Buchstab manipulations.
3. The source first merges `r=1` and `r` prime semantically already in the definition of `D_{1,a}`. More importantly for the proof, Proposition 4.1 merges them algebraically by assigning **the same scalar weight `+1`** to both. From Proposition 4.2 onward, the `S_i` and then `G_i` are sieve pieces of this pooled certificate; they are not separately labelled prime and semiprime masses.
4. For `a=1.9`, the final nested inequality is
   \[
   4D_{1,1.9}(N)\ge 3G_1+G_2-4G_3-G_4-G_5+G_6+G_7-2G_8-G_9-G_{10}-G_{11}-G_{12}+O(N^{49/53}).
   \]
   The positive `G_1,G_2,G_6,G_7` are estimated with **lower** linear-sieve weights; every `G_i` entering with a minus sign is bounded from above, using upper linear-sieve weights and, for the large-factor terms, Chen switching.
5. The complete numerical ledger is
   \[
   59.17103-59.16931=0.00172,
   \]
   hence
   \[
   4D_{1,1.9}(N)\ge0.00172\,C(N)\frac{N}{\log^2N},
   \]
   so after division by four the raw margin is `0.00043`; the theorem records the safe lower bound `>0.0004`.
6. This positivity does **not** isolate `D_prime`. The final `0.00172` cannot be assigned branchwise from the published proof. In particular the switched upper-bound terms are correction terms for pooled Buchstab regions, not an upper bound for `D_semiprime` that can simply be subtracted from the theorem.
7. A literal source-level caveat was found: the displayed `G8` switching step invokes the paper's `Sieve-WF` lemma with `z=N^{1/2}` and `Q=\sqrt N/\log^B N`, although that lemma is stated only for `z\le Q^{1/2}`. A standard upper-sieve replacement looks plausible from the same paper's setup, but G760 does not certify that repair. Thus this task reconstructs the certificate faithfully but does **not** upgrade Li–Liu v2 to a hostile-verified theorem.

Therefore Li–Liu gives a powerful fixed-`N` `(1+1.9)` gate but does not itself supply a positive lower bound for the binary-Goldbach branch. Goldbach remains **OPEN**.

---

## 1. Primary-source status and provenance

Primary source used positively:

- Jiamin Li and Jianya Liu, *Theorem `(1+1.9)` on the Goldbach Conjecture*, arXiv:2606.05224v2.
- arXiv currently lists v1 submitted 2026-06-01 and v2 last revised 2026-08-08; v2 is the current version as checked on 2026-09-01.
- Direct source bundle preserved previously under `outputs/G745/sources`, used here read-only as a primary-source copy.

Recomputed SHA-256 in this run:

- `1+1.9v2.tex`: `819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`;
- `li_liu_2606.05224v2.tar.gz`: `f183fd810dddb5fd1ac94040b769f1d906ab16b78d7f16a68e28b7e3acd03353`.

The live arXiv abstract says unconditionally that Proposition `(1+1.9)` is true. The primary TeX gives Theorem 1.1 as
\[
D_{1,1.9}(N)>0.0004\,C(N)\frac{N}{\log^2N}
\]
for every sufficiently large fixed even `N`.

No withdrawn/corrected theorem is used. No target averaging is introduced in this reconstruction.

---

## 2. Project notation and one-count convention

Fix one adversarial even integer `N` throughout.

To avoid collisions with the many prime letters in the source, write

- `p_0` for the designated Goldbach prime;
- `m=N-p_0` for the complementary integer;
- `r` for the smaller semiprime factor;
- `q` for the larger semiprime factor.

The source defines
\[
D_{1,a}(N)=\left|\{p_0\le N:\;N-p_0=rq,\ r\le q^{a-1}\}\right|,
\]
where `p_0,q` are prime and `r` is either `1` or prime.

This is a **one-count in `p_0`**. For `1<a<2`, the prime and genuine-semiprime cases are disjoint, and the allowed semiprime factorization is unique in the designated order: since `a-1<1`, `r\le q^{a-1}<q` for primes `q>1`.

Define exactly
\[
D_{\rm prime}(N)
:=\sum_{\substack{p_0\le N\\p_0\ {\mathrm{prime}}}}
\mathbf 1_{\mathbb P}(N-p_0),
\]
and
\[
D_{\rm semi}^{(a)}(N)
:=\sum_{\substack{p_0\le N\\p_0\ {\mathrm{prime}}}}
\mathbf 1_{\{N-p_0=rq:\ r,q\in\mathbb P,\ r\le q^{a-1}\}}.
\]
Then, exactly,
\[
\boxed{D_{1,a}(N)=D_{\rm prime}(N)+D_{\rm semi}^{(a)}(N).}
\tag{2.1}
\]

For `a=1.9`, if `m=rq` is genuinely semiprime, the source condition is
\[
r\le q^{9/10}.
\]
Equivalently,
\[
\boxed{r\le m^{9/19},\qquad q\ge m^{10/19}.}
\tag{2.2}
\]
This is an algebraic consequence only; it is not an identification with any unrelated project variable carrying the same rational exponent.

---

## 3. Exact Proposition 4.1 signed certificate before analytic sieving

Li–Liu define the truncated Goldbach sequence
\[
\mathscr A=\{N-p_0:\ p_0<(1-\varepsilon)N,\ p_0\ {\mathrm{prime}}\}.
\tag{3.1}
\]
Thus every `m\in\mathscr A` satisfies `m>\varepsilon N`.

Let `P^-(m)` be the least prime factor and `\Omega(m)` the number of prime factors with multiplicity. With
\[
\tau=\frac{a-1}{a}-\varepsilon,
\qquad 0<\alpha<\tau<\frac12,
\]
Proposition 4.1 uses the pointwise weight
\[
\boxed{
\begin{aligned}
w_{\alpha,\tau}(m)=
&\ \mathbf 1_{P^-(m)\ge N^\alpha}
-\mathbf 1_{\Omega(m)=2}\mathbf 1_{P^-(m)\ge N^\tau}\\
&+\mathbf 1_{\Omega(m)\ge3}\mathbf 1_{P^-(m)\ge N^\tau}
-\mathbf 1_{\Omega(m)\ge3}\mathbf 1_{P^-(m)\ge N^\alpha}.
\end{aligned}}
\tag{3.2}
\]

The source checks it case by case:

| least-factor range | arithmetic type | `w_{alpha,tau}` |
|---|---|---:|
| `P^-<N^alpha` | any | 0 |
| `N^alpha<=P^-<N^tau` | `Omega=2` | +1 |
| `N^alpha<=P^-<N^tau` | `Omega>=3` | 0 |
| `P^- >= N^tau` | prime | +1 |
| `P^- >= N^tau` | `Omega=2` | 0 |
| `P^- >= N^tau` | `Omega>=3` | 0 |

Hence, under the stated size hypothesis on `N`,
\[
\boxed{
w_{\alpha,\tau}(m)=1
\iff
\begin{cases}
m\text{ is prime},\quad\text{or}\\
m=rq,\ r,q\text{ prime},\ N^\alpha\le r<N^\tau,
\end{cases}}
\tag{3.3}
\]
and the semiprime case automatically obeys `r\le q^{a-1}`.

Consequently there is an **exact branch-labelled identity for the truncated certificate**:
\[
\boxed{
\sum_{m\in\mathscr A}w_{\alpha,\tau}(m)
=D_{\rm prime}^{\mathscr A}(N)
+D_{\rm semi}^{\mathscr A,[\alpha,\tau)}(N),}
\tag{3.4}
\]
where the second term counts only semiprimes whose smaller factor lies in `[N^alpha,N^tau)`.

And Proposition 4.1 gives only the one-sided inclusion
\[
\boxed{D_{1,a}(N)\ge \sum_{m\in\mathscr A}w_{\alpha,\tau}(m).}
\tag{3.5}
\]
The right side is a certified subset of the full `D_{1,a}` count, not another exact formula for all of `D_{1,a}`.

For `a>1.5+3\varepsilon`, the third positive term in (3.2), equivalently the raw sum with `P^-\ge N^\tau,\Omega\ge3`, vanishes. This applies to the `a=1.9` proof.

### Earliest merge point

There are two useful meanings of “merge”.

1. **Semantic merge:** already at the definition of `D_{1,a}` (source equation `(4.4)` / `\label{D1a}`), `r=1` and `r` prime are placed into the same scalar count.
2. **Algebraic proof merge:** Proposition 4.1, after the case analysis of `w(m)`, is the earliest point in the certificate where the prime branch and the admitted semiprime branch are literally given the same coefficient `+1` in one scalar weight.

After (3.3), the proof no longer transports a branch label. This is the decisive interface fact for any attempted Goldbach refinement.

---

## 4. Linear-sieve signs and why no project sign may be invented

Li–Liu's basic sifting function is
\[
S(\mathscr B,\mathscr P,z)
=|\{b\in\mathscr B:(b,P(z))=1\}|,
\qquad
P(z)=\prod_{\substack{p<z\\p\in\mathscr P}}p.
\tag{4.1}
\]
For Goldbach they use `\mathscr P={p:p>2}` and `\mathscr P(q)={p\in\mathscr P:(p,q)=1}`.

Their well-factorable linear sieve has two genuinely different coefficient families:

- upper weights `\lambda_l^+(d)`, giving
  \[
  S\le XV(z)\{F(\log Q/\log z)+E\}
  +\sum_{l\le L}\sum_{d\mid P(z)}\lambda_l^+(d)r(\mathscr B,d);
  \]
- lower weights `\lambda_l^-(d)`, giving
  \[
  S\ge XV(z)\{f(\log Q/\log z)+E\}
  +\sum_{l\le L}\sum_{d\mid P(z)}\lambda_l^-(d)r(\mathscr B,d).
  \]

Here
\[
0<\eta<1/8,\quad L=e^{8\eta^{-3}},\quad 2\le z\le Q^{1/2},
\quad E\ll \eta+\eta^{-8}e^K(\log Q)^{-1/3}.
\tag{4.2}
\]
The `\lambda^+`/`\lambda^-` direction must be preserved. A negative `G_i` in the final lower bound requires an **upper** estimate; a positive `G_i` requires a **lower** estimate.

No physical Möbius sign, root number, or project-character sign appears in this Li–Liu certificate. None is introduced here. Also, Li–Liu's temporary parameter `\kappa` in Proposition 4.2 is merely a sieve exponent; it must not be confused with any project `kappa` sign/weight from other routes.

---

## 5. Exact nested `G_1,...,G_12` certificate

Proposition 4.3 assumes
\[
1.5+3\varepsilon<a<2,
\quad \tau=\frac{a-1}{a}-\varepsilon,
\quad \frac1{18}<\alpha<\beta<\frac{1-3\beta}{3}<\gamma<\frac13<\tau,
\]
and proves
\[
\boxed{
\begin{aligned}
4D_{1,a}(N)\ge{}&3G_1+G_2-4G_3-G_4-G_5+G_6+G_7\\
&-2G_8-G_9-G_{10}-G_{11}-G_{12}+O(N^{1-\alpha}).
\end{aligned}}
\tag{5.1}
\]

The terms are exactly
\[
G_1=S(\mathscr A;\mathscr P(N),N^\alpha),
\qquad
G_2=S(\mathscr A;\mathscr P(N),N^\beta),
\]
\[
G_3=\sum_{\substack{N^\tau\le p\le N^{1/2}\\(p,N)=1}}
S(\mathscr A_p;\mathscr P(N),p),
\]
\[
G_4=\sum_{\substack{N^\alpha\le p\le N^{1/3}\\(p,N)=1}}
S(\mathscr A_p;\mathscr P(N),N^\alpha),
\]
\[
G_5=\sum_{\substack{N^\alpha\le p\le N^\gamma\\(p,N)=1}}
S(\mathscr A_p;\mathscr P(N),N^\alpha),
\]
\[
G_6=\sum_{\substack{N^\alpha\le p_1\le p_2\le N^\beta\\(p_1p_2,N)=1}}
S(\mathscr A_{p_1p_2};\mathscr P(N),N^\alpha),
\]
\[
G_7=\sum_{\substack{N^\alpha\le p_1\le N^\beta\le p_2\le N^\gamma\\(p_1p_2,N)=1}}
S(\mathscr A_{p_1p_2};\mathscr P(N),N^\alpha),
\]
\[
G_8=\sum_{\substack{N^\gamma\le p_1\le p_2\le(N/p_1)^{1/2}\\(p_1p_2,N)=1}}
S(\mathscr A_{p_1p_2};\mathscr P(Np_1),p_2),
\]
\[
G_9=\sum_{\substack{N^\alpha\le p_1\le N^{1/3}\le p_2\le(N/p_1)^{1/2}\\(p_1p_2,N)=1}}
S(\mathscr A_{p_1p_2};\mathscr P(Np_1),p_2),
\]
\[
G_{10}=\sum_{\substack{N^\beta\le p_1\le N^\gamma\le p_2\le(N/p_1)^{1/2}\\(p_1p_2,N)=1}}
S(\mathscr A_{p_1p_2};\mathscr P(Np_1),(N/p_1p_2)^{1/2}),
\]
\[
G_{11}=\sum_{\substack{N^\alpha\le p_1\le p_2\le p_3\le p_4\le N^\beta\\(p_1p_2p_3p_4,N)=1}}
S(\mathscr A_{p_1p_2p_3p_4};\mathscr P(Np_1),p_2),
\]
\[
G_{12}=\sum_{\substack{N^\alpha\le p_1\le p_2\le p_3\le N^\beta\le p_4\le N^\gamma\\(p_1p_2p_3p_4,N)=1}}
S(\mathscr A_{p_1p_2p_3p_4};\mathscr P(Np_1),p_2).
\tag{5.2}
\]

For Theorem 1.1 the parameters are fixed to
\[
\boxed{
a=1.9,\quad
\alpha=\frac4{53},\quad
\beta=\frac4{33},\quad
\gamma=\frac3{11},\quad
\tau=\frac9{19}-\varepsilon,
\quad N>\exp(\exp(10\varepsilon^{-3})).}
\tag{5.3}
\]
Then the error is `O(N^{49/53})`.

Equation (5.1) is a **one-sided weighted inequality**, not an equality and not a branch decomposition. Its derivation contains Buchstab identities plus deliberate dropping of nonnegative terms. Therefore it is mathematically invalid to assign the final `G_i` terms post hoc to `D_prime` and `D_semiprime` as though (5.1) were an exact signed partition of those two branches.

---

## 6. Direction of every final sieve term

At the final theorem parameters, the analytic directions are:

| term | coefficient in `4D` | required estimate | sieve direction / mechanism |
|---|---:|---|---|
| `G1` | `+3` | lower | well-factorable **lower** sieve, `lambda^-`, `z=N^(4/53)`, `Q=sqrt(N)/log^B N` |
| `G2` | `+1` | lower | well-factorable **lower** sieve, `lambda^-`, `z=N^(4/33)`, same global `Q` scale |
| `G3` | `-4` | upper | switched/large-factor **upper** treatment, hence upper-sieve direction |
| `G4` | `-1` | upper | well-factorable **upper** sieve, `lambda^+`, `z=N^(4/53)`, `Q=sqrt(N)/(p log^B N)` |
| `G5` | `-1` | upper | same upper direction as `G4`, shorter `p` range ending `N^(3/11)` |
| `G6` | `+1` | lower | lower well-factorable sieve after fixing `p1 p2` |
| `G7` | `+1` | lower | lower well-factorable sieve after fixing `p1 p2` |
| `G8` | `-2` | upper | Chen switching; switched set `B`; upper sieve to `N^(1/2)` |
| `G9` | `-1` | upper | Chen switching; for `p1<N^(1/10)` uses the sharper Fouvry–Grupp/Fouvry-type input cited by the source, otherwise Pan–Ding/BV-weighted input |
| `G10` | `-1` | upper | switched upper sieve with residual sieve cutoff `(N/p1p2)^(1/2)` |
| `G11` | `-1` | upper | switched upper treatment; Buchstab function used to estimate switched main mass |
| `G12` | `-1` | upper | switched upper treatment; Buchstab function used to estimate switched main mass |

This sign/direction table is essential: using a lower-sieve result for a negative term, or an upper-sieve result for a positive term, would reverse the final lower-bound logic.

---

## 7. The switching variable in project coordinates

The physical switching is particularly transparent for `G8`.

Before switching, `G8` counts quadruples
\[
(p_1,p_2,p_3,p_0)
\]
with
\[
N-p_0=p_1p_2p_3,
\]
subject to
\[
N^{3/11}\le p_1\le p_2\le(N/p_1)^{1/2},
\quad p_3\ge p_2,
\quad p_1p_2p_3\ge\varepsilon N,
\quad (p_1p_2p_3,N)=1.
\tag{7.1}
\]

Li–Liu then define
\[
m_{\rm sw}=p_1p_2
\]
and regard the formerly residual large prime `p_3` as the new prime-summation variable `p_{\rm sw}`. The new sifted variable is
\[
\boxed{b=N-m_{\rm sw}p_{\rm sw}=N-(p_1p_2)p_3=p_0.}
\tag{7.2}
\]
They form
\[
\mathscr M=\{p_1p_2:\text{the `G8` range holds}\}
\]
and
\[
\mathscr B=\{b\le(1-\varepsilon)N:\ b=N-mp,\ m\in\mathscr M,\ p\text{ prime},\ p\le N/m\}.
\tag{7.3}
\]
Then
\[
G_8\le S(\mathscr B;\mathscr P(N),N^{1/2})+O(N^{1/2}).
\tag{7.4}
\]

Thus “switching” literally interchanges which primality condition is treated as the prime summation and which is enforced by a sieve:

- before: `p_0` is the Goldbach prime, `p_3` is the unsieved residual factor;
- after: `p_3` is summed as a prime, while `b=p_0` is the variable subjected to an upper sieve.

The same architecture handles `G3,G9,G10`, with different exponent regions and sieve cutoffs. For `G10`, the cutoff `(N/p_1p_2)^{1/2}` forces the surviving residual to be one large prime, so the same single-prime switch is legal.

This is **not** a branch switch from semiprime to prime in `D_{1,a}`. It is an upper-bound device inside a subtractive Buchstab region after the target branches have already been merged.

The source itself stresses the structural asymmetry: Chen's switching principle supplies upper bounds, not lower bounds. Therefore it cannot by itself produce a positive lower bound for `D_prime`.

### Source-internal upper-sieve hypothesis caveat

The direct weight audit exposes one literal mismatch in the current v2 TeX that should not be silently normalized away. The paper's stated well-factorable sieve lemma (`Sieve-WF`) assumes
\[
2\le z\le Q^{1/2}.
\]
But in the displayed `G8` switching argument the authors write that they apply this lemma to
\[
S(\mathscr B;\mathscr P(N),N^{1/2})
\]
with
\[
Q=\frac{\sqrt N}{\log^B N}.
\]
Thus, literally,
\[
z=N^{1/2}\not\le Q^{1/2}=N^{1/4}/\log^{B/2}N.
\tag{7.5}
\]
So **that specific citation/application is outside the displayed hypotheses of `Sieve-WF` as written**.

This does not by itself refute the theorem. The same paper states a standard upper linear-sieve lemma with `F(s)` valid already for `1\le s\le3`, and the switched `G8` calculation has `s=\log Q/\log z=1+o(1)` together with an explicit absolute error ledger `R_1+R_2`; this strongly suggests an upper-sieve repair may be available by invoking the standard upper sieve rather than the restricted combined well-factorable lemma. However, G760 has **not** re-proved that replacement with every hypothesis, so it is recorded as a source-level caveat, not promoted to a certified repair or a refutation.

Any parent use that treats Li–Liu Theorem 1.1 as a fully audited imported theorem should wait for the independent source-audit line (e.g. G751 or a dedicated hostile check) to resolve this point.

---

## 8. Complete numerical ledger

Li–Liu derive the following final constants, all on the common scale
\[
C(N)N/\log^2N
\]
with relative error `1+O(e^K\varepsilon)` where applicable.

### Lower-bound constants

\[
G_1\ge g_1\frac{C(N)N}{\log^2N}(1+O(e^K\varepsilon)),
\qquad
\boxed{g_1=\frac{53}{2}e^{-\gamma}f(53/8)\ge14.87710.}
\]
Here the source uses `f(53/8)>=f(6)>=0.999895` and `e^{-gamma}>=0.561459`.

\[
G_2\ge g_2\frac{C(N)N}{\log^2N}(1+O(e^K\varepsilon)),
\qquad
\boxed{g_2=\frac{33}{2}e^{-\gamma}f(33/8)\ge9.11587.}
\]

\[
\boxed{G_6\ge g_6\frac{C(N)N}{\log^2N}(1+O(e^K\varepsilon)),\qquad g_6\ge1.63357,}
\]
\[
\boxed{G_7\ge g_7\frac{C(N)N}{\log^2N}(1+O(e^K\varepsilon)),\qquad g_7\ge3.79029.}
\]

### Upper-bound constants

\[
\boxed{G_3\le g_3\frac{C(N)N}{\log^2N}(1+O(e^K\varepsilon)),\quad g_3=8\log(10/9)\le0.84289,}
\]
\[
\boxed{G_4\le g_4\frac{C(N)N}{\log^2N}(1+O(e^K\varepsilon)),\quad g_4\le23.60636,}
\]
\[
\boxed{G_5\le g_5\frac{C(N)N}{\log^2N}(1+O(e^K\varepsilon)),\quad g_5\le19.51976,}
\]
\[
\boxed{G_8\le g_8\frac{C(N)N}{\log^2N}(1+O(e^K\varepsilon)),\quad g_8=8\int_2^{8/3}\frac{\log(t-1)}t\,dt\le0.60962,}
\]
\[
\boxed{G_9\le g_9\frac{C(N)N}{\log^2N}(1+O(e^K\varepsilon)),\quad g_9\le5.27231,}
\]
\[
\boxed{G_{10}\le g_{10}\frac{C(N)N}{\log^2N}(1+O(e^K\varepsilon)),\quad g_{10}\le5.40996,}
\]
\[
\boxed{G_{11}\le g_{11}\frac{C(N)N}{\log^2N}(1+O(e^K\varepsilon)),\quad g_{11}\le0.10191,}
\]
\[
\boxed{G_{12}\le g_{12}\frac{C(N)N}{\log^2N}(1+O(e^K\varepsilon)),\quad g_{12}\le0.66821.}
\]
For the last two, the source uses Buchstab-function numerical bounds `w(u)<=0.561522` for `u>=3.5`, and additionally `w(u)<=0.561990` for `u>=3.16`, `w(u)<=0.564383` for `u>=3` in the `G12` calculation.

### Final arithmetic

The positive ledger is
\[
3(14.87710)+9.11587+1.63357+3.79029=59.17103.
\]
The subtractive ledger is
\[
4(0.84289)+23.60636+19.51976+2(0.60962)+5.27231+5.40996+0.10191+0.66821
=59.16931.
\]
Therefore
\[
\boxed{59.17103-59.16931=0.00172.}
\tag{8.1}
\]
The source concludes
\[
\boxed{4D_{1,1.9}(N)\ge0.00172\,C(N)\frac{N}{\log^2N}.}
\tag{8.2}
\]
Dividing by four gives `0.00043`; after retaining room for the asymptotic errors, Theorem 1.1 states
\[
\boxed{D_{1,1.9}(N)>0.0004\,C(N)\frac{N}{\log^2N}.}
\tag{8.3}
\]

---

## 9. What exact decomposition exists, and what does not

The task asked for an exact form of
\[
D=D_{\rm prime}+D_{\rm semiprime}
\]
plus signed auxiliaries before final positivity.

The rigorous answer has three levels.

### Level A — exact full branch decomposition

Equation (2.1) is exact:
\[
D_{1,a}=D_{\rm prime}+D_{\rm semi}^{(a)}.
\]
No auxiliary term is needed there.

### Level B — exact signed certificate decomposition

Equations (3.2)–(3.4) are also exact:
\[
\sum_{m\in\mathscr A}w_{\alpha,\tau}(m)
=
\underbrace{\sum_{\substack{m\in\mathscr A\\P^-(m)\ge N^\alpha}}1}_{+}
--\underbrace{\sum_{\substack{m\in\mathscr A\\P^-(m)\ge N^\tau\\\Omega(m)\ge2}}1}_{-}
++\underbrace{\sum_{\substack{m\in\mathscr A\\P^-(m)\ge N^\tau\\\Omega(m)\ge3}}1}_{+}
--\underbrace{\sum_{\substack{m\in\mathscr A\\P^-(m)\ge N^\alpha\\\Omega(m)\ge3}}1}_{-},
\]
and this equals exactly the **truncated prime branch plus the `[alpha,tau)` semiprime branch**. For `a=1.9`, the third raw term is empty.

This is the cleanest exact “branches + signed auxiliaries” normal form available in the published proof.

### Level C — later `S_i/G_i` certificate

From Proposition 4.2 onward there are only inequalities. The `G_i` are obtained by nested Buchstab expansions, averaging two weighted inequalities, replacing raw divisibility conditions by sifting functions, tolerating `O(N^{1-alpha})` exceptional pieces, and dropping nonnegative terms. Consequently there is **no published exact identity**
\[
D_{\rm prime}=\text{some subset of the }G_i,
\qquad
D_{\rm semi}=\text{the remaining }G_i.
\]
Any such assignment would be a new theorem/reconstruction and must be proved before use.

---

## 10. Earliest information-loss interface for future work

A future attempt to promote `(1+1.9)` to binary Goldbach must intervene **no later than Proposition 4.1's pointwise weight**.

The safe interface is the branch-labelled pair
\[
\left(D_{\rm prime}^{\mathscr A},\;D_{\rm semi}^{\mathscr A,[\alpha,\tau)}\right)
\]
**before** replacing them by their shared scalar indicator `w=1`.

After that merge, proving estimates for the pooled `G_i` ledger does not tell how much of the positive mass came from `r=1`. In particular:

- `G8,G9,G10,G11,G12` are not “the semiprime branch”; they are subtractive Buchstab/switching regions containing higher-factor configurations used to control the pooled sieve;
- their upper bounds cannot be subtracted from Theorem 1.1 as an independently certified `D_semiprime` upper bound;
- the numerical `10/19` in the semiprime corridor does not identify Li–Liu's `q` with any transformed Route125/BC variable without a support-and-weight theorem.

The precise new theorem target suggested by this audit is therefore:

> Construct a branch-sensitive refinement of the Proposition 4.1 weight, or an equivalent two-component vector weight, and propagate separate lower/upper inequalities through the nested Buchstab and switching steps while retaining a positive final coefficient on the `r=1` component.

No such branch-sensitive propagation is proved in Li–Liu or in G760.

---

## 11. Status table

| statement | status |
|---|---|
| Current source is arXiv:2606.05224v2, revised 2026-08-08 | **primary-source checked** |
| `D_{1,a}=D_prime+D_semi^(a)` for `1<a<2` | **proved_lemma / exact one-count decomposition** |
| `r<=q^(9/10)` iff `r<=m^(9/19), q>=m^(10/19)` | **proved_lemma** |
| Proposition 4.1 pointwise weight (3.2) | **primary-source exact** |
| Branch-labelled identity (3.4) for the truncated certificate | **proved_lemma from the source case analysis** |
| Earliest algebraic branch merge occurs at `w=1` in Proposition 4.1 | **proved by source reconstruction** |
| Proposition 4.3 `G1..G12` inequality | **primary-source exact statement** |
| Direction `lambda^-` for positive final terms / `lambda^+` or upper switching for negative final terms | **primary-source reconstructed; see upper-sieve caveat** |
| Literal `G8` invocation of `Sieve-WF` satisfies its displayed `z<=Q^(1/2)` hypothesis | **NO — source-internal mismatch; likely upper-sieve repair not certified here** |
| Switching variable `p3 -> prime-sum`, `b=p0 -> sifted variable` | **primary-source audited** |
| Final constant ledger `0.00172`, theorem constant `0.0004` | **arithmetically verified from source constants** |
| A branchwise decomposition of the final `G_i` positivity margin | **not available / open** |
| Positive lower bound for `D_prime(N)` from Li–Liu alone | **not proved** |
| Goldbach conjecture | **OPEN** |

## 12. Parent-facing reusable conclusion

The strongest rigorous bridge statement is not “Li–Liu already nearly separates Goldbach.” It is:

\[
\boxed{
\text{Li–Liu supplies an exact branch-labelled pointwise certificate at Proposition 4.1,}
\text{ but merges the two target branches before all later analytic estimates.}}
\]

Thus the correct place to attach any project sign-preserving or semiprime-deletion mechanism is **at or before the Proposition 4.1 weight**, not to the final scalar `0.0004` lower bound and not to an arbitrary negative `G_i` term.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
