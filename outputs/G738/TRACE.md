# G738 TRACE — M1 determinant-local arithmetic main plus centered four-structure covariance

Date: 2026-09-01
Durable child: `goldbach-g738-260831`
Logical session: `s_9a3b09e9d9f3e72dc1e79868`
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`

## 0. Scope, protocol, and evidence discipline

Read `00_RESEARCH_PROTOCOL.md`, `tasks/G738.md`, and `tasks/G738_PROMPT.txt` first. G738 is a non-strict-blind breakthrough child, but an unfinished sibling may be used only as provisional planning evidence. At the time of the source audit, `outputs/G736/RESULT.md` and `outputs/G737/RESULT.md` did not exist, so neither sibling was used as evidence.

The durable child `goldbach-g738-260831` was bound to the new Goal-mode logical session `s_9a3b09e9d9f3e72dc1e79868` before substantive work. The direct shell wrapper blocked the safe binding invocation after a CLI-format probe; the equivalent requested LWS subprocess invocation succeeded without spawning/replaying a browser worker.

Only `outputs/G738` is writable. No Lean/lake. No push. Fixed adversarial even `N` throughout. No target averaging. Physical `mu(q_1)mu(q_2)` and other signs are retained until a positive norm is explicitly formed; no sign is credited twice.

Task: derive the determinant-local arithmetic main on the fully prime-separated low-excess M1 core, then formulate/attack the centered remainder before post-determinant flatness. Required mechanisms to examine include Ramanujan expansion, delta/circle methods, four-variable Kloosterman fractions, and mixed character moments.

## 1. Certified M1 core independently reconstructed

The relevant maintained chain is Route289 -> Route304 -> Route333 -> Route343 -> Route351 -> Route364/367, with frozen children G563, G662, G678, G694, G710 used as evidence. Hashes are recorded in `SOURCE_MANIFEST.txt`.

On the determinant-top survivor,

\[
Q=N^{1/2},\qquad A=Q/K,\qquad R=QK^{-o(1)},\qquad e=K^{o(1)}.
\]

After the determinant-gcd descent one has affine rows

\[
q_j=q_0+a_0j,\qquad B_j=B_0+c_0j,\qquad b_{j,k}=B_j+q_jk,
\]

with

\[
a_0B_0-q_0c_0=N_0=N/e.
\]

For two rows `j_1,j_2`, put

\[
\Delta=j_2-j_1,\qquad q_i=q_{j_i},\qquad b_i=b_{j_i,k}.
\]

The exact determinant is

\[
\boxed{D=q_2b_1-q_1b_2=N_0\Delta.}
\tag{1.1}
\]

The final fixed-power-critical packet has large row separation `|Delta|=K^(1-o(1))`, low common gcd/high lcm, own/cross units, no shared physical semiprime prime, true centered semiprime coefficients, and the exterior physical `mu(q_1)mu(q_2)` sign.

Route304's common-`u` parametrization is exact. If `g=(q_1,q_2)`, all determinant solutions can be written on one affine line and the physical common-`k` line is the congruence `u=u_* (mod g)`. Its normalized additive projector is exact. Nothing below replaces that selector by a larger positive family.

## 2. Prime separation and low-excess repair

Route333 gives, on squarefree physical Möbius support,

\[
(D,b_1b_2)=1,\qquad (D,\operatorname{rad}(q_1q_2))=g.
\tag{2.1}
\]

The naive statement `(D/g,q_1q_2)=1` is false because a common slope prime can occur in `D` to excess valuation.

Route343/G678 define

\[
h_q(n)=\prod_{p\mid q,\ p\mid n}p^{\max(v_p(n)-1,0)},
\]

and the exact separated determinant cofactor

\[
\boxed{D_*:=\frac{D}{g\,h_{q_1}(\Delta)}}
\tag{2.2}
\]

satisfies

\[
\boxed{(D_*,q_1q_2b_1b_2)=1.}
\tag{2.3}
\]

The high-excess sector is already fixed-power negligible; on the survivor

\[
gh_{q_1}(\Delta)\le K^{\eta+o(1)}
\]

for arbitrarily small fixed `eta>0` chosen before the final theorem.

Important exact observation for G738: the quotient `D/D_*` is supported only on primes dividing `q_1q_2`. Every local factor below is identically `1` at such slope primes. Therefore the determinant-local singular kernel satisfies

\[
\boxed{\mathfrak S(D;q_1q_2)=\mathfrak S(D_*;q_1q_2).}
\tag{2.4}
\]

So the local main really lives on the fully prime-separated cofactor; excess valuation is not hiding in the new arithmetic main.

## 3. Exact unit-normalized local kernel

Route333/G662 prove that for each prime `p`,

\[
\sigma_p(D;q_1,q_2)=
\begin{cases}
1,&p\mid q_1q_2,\\
p/(p-1),&p\nmid q_1q_2,\ p\mid D,\\
1-1/(p-1)^2,&p\nmid q_1q_2D.
\end{cases}
\tag{3.1}
\]

For `p\nmid q_1q_2`, the prime Ramanujan sum obeys

\[
c_p(D)=\begin{cases}p-1,&p\mid D,\\-1,&p\nmid D,\end{cases}
\]

so

\[
\boxed{\sigma_p(D;q_1,q_2)=1+\frac{c_p(D)}{(p-1)^2}.}
\tag{3.2}
\]

Consequently the absolutely convergent local-support series is

\[
\boxed{
\mathfrak S(D;q_1q_2)
=
\sum_{\substack{r\ge1\;\mathrm{squarefree}\\(r,q_1q_2)=1}}
\frac{c_r(D)}{\varphi(r)^2}.
}
\tag{3.3}
\]

This is an exact local-support identity, not yet an asymptotic formula for the physical semiprime covariance.

## 4. What scalar semiprime centering actually leaves

The physical prime-window semiprime coefficient has the form

\[
\beta_K(b)=\sum_{pt=b}\omega_P(p)\omega_T(t),\qquad PT\asymp QK,
\]

with all inherited localizers. Frozen G563 introduces the exact algebraic decomposition

\[
\beta_K(n)=\lambda_K+\beta_K^\circ(n),
\tag{4.1}
\]

where `lambda_K` may be any scalar/dyadic-profile mean; no smallness of `beta_K^circ` is assumed.

Suppose a valid two-form prime-product major-arc theorem has one-point profiles `lambda_1,lambda_2` and uses the exact unit-normalized local kernel (3.1). Its uncentered two-form arithmetic main must then have local shape

\[
\lambda_1\overline{\lambda_2}\,\mathfrak S(D;q_1q_2).
\tag{4.2}
\]

Subtracting the two scalar one-point means removes exactly the independent `r=1` term. Thus the determinant-local second-order arithmetic main forced by the local model is

\[
\boxed{
M_{\rm det}(D;q_1,q_2)
=
\lambda_1\overline{\lambda_2}
\big(\mathfrak S(D;q_1q_2)-1\big).
}
\tag{4.3}
\]

For a common scalar profile this is `|lambda_K|^2(S-1)`.

Classification: (4.3) is a **necessary/candidate arithmetic main** for any prime-product asymptotic consistent with the certified local factors. G738 does **not** prove that the true physical `beta_K^circ` covariance has this asymptotic. The exact decomposition used below is instead a theorem-design counterterm:

\[
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}
=M_{\rm det}(D;q_1,q_2)+R_{\rm det}(b_1,b_2),
\tag{4.4}
\]

where `R_det` is defined by equality. A future proof must show separately that the signed sum of (4.3) and the signed sum of `R_det` are both fixed-power subcritical.

This is the precise repair to “scalar centering kills the main”: scalar centering kills `r=1` only.

## 5. New proved lemma: the entire determinant arithmetic main is a Ramanujan Gram/PSD kernel

G678 proved a fixed-prime Gram test. G738 extends it exactly to every squarefree Ramanujan mode simultaneously, including fixed-target prime factors and slope masks.

Fix one primitive affine row family with

\[
(q_j,N_0)=1
\]

and arbitrary complex amplitudes `A_j`. The amplitude may include the physical `mu(q_j)`, a one-point semiprime profile, smooth one-sided localizers, and any already-positive conductor weight square root. Consider the full row-square arithmetic kernel

\[
\mathcal G
:=
\sum_{j_1,j_2}
A_{j_1}\overline{A_{j_2}}
\big(\mathfrak S(N_0(j_2-j_1);q_{j_1}q_{j_2})-1\big).
\tag{5.1}
\]

For squarefree `r>1`, put

\[
r_0=(r,N_0),\qquad r_1=r/r_0.
\tag{5.2}
\]

Because `r` is squarefree, `(r_0,r_1)=1`. Since every prime of `r_0` divides `N_0`,

\[
c_{r_0}(N_0(j_2-j_1))=\varphi(r_0).
\tag{5.3}
\]

Since `(r_1,N_0)=1`, multiplication by `N_0` is a unit modulo `r_1`, hence

\[
c_{r_1}(N_0(j_2-j_1))=c_{r_1}(j_2-j_1).
\tag{5.4}
\]

Also `(r_0,q_j)=1` follows from `(q_j,N_0)=1`, so

\[
1_{(r,q_{j_1}q_{j_2})=1}
=1_{(r_1,q_{j_1})=1}1_{(r_1,q_{j_2})=1}.
\tag{5.5}
\]

Open the Ramanujan sum

\[
c_{r_1}(j_2-j_1)=\sum_{h\bmod r_1}^{*}e_{r_1}(h(j_2-j_1)).
\tag{5.6}
\]

Substituting (5.2)--(5.6) into (3.3) and interchanging the finite row sums with the absolutely convergent Ramanujan series gives

\[
\boxed{
\mathcal G
=
\sum_{\substack{r>1\;\mathrm{squarefree}}}
\frac{1}{\varphi(r_0)\varphi(r_1)^2}
\sum_{h\bmod r_1}^{*}
\left|
\sum_j
A_j\,1_{(r_1,q_j)=1}\,e_{r_1}(-hj)
\right|^2
\ge0.
}
\tag{5.7}
\]

For `r_1=1`, the star sum has its single trivial class and (5.7) gives

\[
\frac1{\varphi(r_0)}\left|\sum_jA_j\right|^2.
\]

Thus small divisors of the fixed target can create an **untwisted positive mode**, while primes away from `N_0` create short additive Fourier modes in the row index.

This is a proved exact lemma. It is stronger than the fixed-prime PSD witness in G678.

Crucial interpretation: placing `A_j=mu(q_j)*(profile)*(weight)` shows that the exterior physical Möbius signs do **not** automatically cancel the determinant-local arithmetic main. In the full row square they are inside absolute squares.

Guardrail: (5.7) is exact for the full factorized row square. The final hard packet has pairwise deletions (short `Delta`, high common gcd/excess, overlap sectors). Those masks need not preserve PSD term by term. However the deleted sectors are already fixed-power subcritical by independent certified counting, and the local kernel is `N^{o(1)}`. Therefore their *candidate-main* contributions remain support-small; G738 does not claim positivity for an arbitrarily pair-masked survivor.

## 6. New proved lemma: power-small large-Ramanujan tail

Let `0<theta<1` be fixed. Define

\[
T_\theta(D;q_1q_2)
:=
\sum_{\substack{r\ge1\;\mathrm{squarefree}\\(r,q_1q_2)=1}}
r^\theta\frac{|c_r(D)|}{\varphi(r)^2}.
\tag{6.1}
\]

By multiplicativity,

\[
T_\theta
\le
\prod_{p\mid D,\ p\nmid q_1q_2}
\left(1+\frac{p^\theta}{p-1}\right)
\prod_{p\nmid Dq_1q_2}
\left(1+\frac{p^\theta}{(p-1)^2}\right).
\tag{6.2}
\]

The second product converges for `theta<1` because its logarithm is `O(sum_p p^{theta-2})`.

For the determinant primes put `alpha=1-theta>0`. The logarithm of the first product is

\[
\ll_\theta 1+\sum_{p\mid D}p^{-\alpha}.
\]

For any `Y>=2`, the elementary split

\[
\sum_{p\mid D}p^{-\alpha}
\le Y+Y^{-\alpha}\omega(D)
\le Y+Y^{-\alpha}\frac{\log(3|D|)}{\log2}
\tag{6.3}
\]

holds. Taking

\[
Y=(\log(3|D|))^{1/(1+\alpha)}
\]

makes (6.3) `o(log(3|D|))`. Since every M1 determinant is polynomial-size in `N`,

\[
\boxed{T_\theta(D;q_1q_2)\le N^{o(1)}}
\tag{6.4}
\]

uniformly on the legal packet.

Therefore for any truncation `L>=2`,

\[
\boxed{
\sum_{\substack{r>L\;\mathrm{squarefree}\\(r,q_1q_2)=1}}
\frac{|c_r(D)|}{\varphi(r)^2}
\ll L^{-\theta}N^{o(1)}.
}
\tag{6.5}
\]

Taking `L=K^rho` gives a fixed `K^{-rho theta+o(1)}` saving. Hence the determinant-local arithmetic main may be reduced, at fixed-power cost, to **small Ramanujan moduli `r<=K^rho`**.

This is a genuine positive component reduction for the arithmetic main. It does not bound the remaining small modes.

## 7. The small-mode arithmetic-main gate

After (6.5), the signed determinant main is a finite/small-modulus sum of the exact energies in (5.7). Schematically, after the existing tensor/dyadic decomposition,

\[
\mathcal M_{\rm arith}^{\le L}
\sim
\sum_{\text{outer}}
\sum_{2\le r\le L}^{\rm sf}
\frac{1}{\varphi(r_0)\varphi(r_1)^2}
\sum_{h\bmod r_1}^{*}
\left|
\sum_{j\asymp K}
\mu(q_0+a_0j)\Lambda_j
1_{(r_1,q_0+a_0j)=1}e_{r_1}(hj)
\right|^2,
\tag{7.1}
\]

where `Lambda_j` denotes only one-point profile/smooth/conductor data, not the centered fluctuation.

If `(a_0,r_1)=1`, the congruence `j mod r_1` is equivalent by CRT to refining

\[
q\equiv q_0\pmod{a_0}
\]

to classes modulo `a_0r_1`. Thus (7.1) is a **twisted/refined fixed-depth Möbius BDH variance**. If `(a_0,r_1)>1`, the exact expression remains a short periodic Fourier twist of the same affine Möbius row and is not easier.

This recovers and sharpens G563's scalar gate. G563 proves the exact scalar reduction

\[
\mathcal M_{\rm scalar}=|\lambda_K|^2K V_\mu(Q,A)
\]

and source-audits the classical/modern unconditional inputs: they give logarithmic-strength control at `A=Q/K`, whereas a fixed `K^{-delta}` is required. Small fixed Ramanujan modes in (7.1) do not have a decaying coefficient capable of supplying that power by themselves.

Therefore the arithmetic main itself remains a genuine fixed-depth Möbius Fourier/BDH wall. The all-mode PSD formula makes this obstruction sharper: no hidden cancellation from the pair of exterior Möbius signs should be booked after the row square is formed.

A sufficient main theorem is

\[
\boxed{
\mathcal M_{\rm arith}^{\le K^\rho}
\ll A R K^{2-\delta_M}N^{o(1)}
}
\tag{7.2}
\]

for some fixed `rho,delta_M>0`.

No such fixed-power theorem is proved in G738.

## 8. Pre-determinant extension of the arithmetic counterterm

Route351/G694 prove that once the determinant is imposed and the separated modulus `D_*` is formed,

\[
b_1\overline{q_1}\equiv b_2\overline{q_2}\pmod{D_*},
\]

so multiplicative and additive detectors modulo `D_*` are termwise flat. Hence the remainder must be attacked **before** determinant collapse.

Route364/G710 supplies the exact two-circle coordinates

\[
E_i=a_0b_i-q_ir_0-N_0,
\qquad E_1=E_2=0,
\tag{8.1}
\]

with exact detector

\[
1_{E_1=0}1_{E_2=0}
=
\int_0^1\int_0^1e(\alpha E_1-\beta E_2)\,d\alpha\,d\beta.
\tag{8.2}
\]

G738 observes that the determinant arithmetic counterterm itself has an exact pre-determinant four-variable lift. For every squarefree `r`,

\[
\boxed{
c_r(q_2b_1-q_1b_2)
=
\sum_{h\bmod r}^{*}
e_r(hq_2b_1)e_r(-hq_1b_2).
}
\tag{8.3}
\]

No determinant equation is needed for (8.3). On the two-circle support it reduces to `c_r(N_0 Delta)`.

Thus for `L=K^rho` define the small-mode counterterm

\[
C_L(q_1,q_2;b_1,b_2)
:=
\lambda_1\overline{\lambda_2}
\sum_{\substack{2\le r\le L\;\mathrm{sf}\\(r,q_1q_2)=1}}
\frac{c_r(q_2b_1-q_1b_2)}{\varphi(r)^2}.
\tag{8.4}
\]

Then the exact pre-determinant centered remainder is

\[
\boxed{
\mathcal R_L
:=
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}-C_L(q_1,q_2;b_1,b_2).
}
\tag{8.5}
\]

Together with (6.5), controlling the full physical covariance reduces to:

1. control the signed small-mode arithmetic main (7.2);
2. control `mathcal R_L` under the simultaneous two-circle constraints with a fixed `K` power;
3. pay the already-proved `K^{-rho theta}` Ramanujan tail and upstream deleted sectors.

This is a cleaner theorem architecture than scalar centering alone.

## 9. What the pre-determinant remainder looks like

Substituting (8.3) into (8.4) shows that the counterterm is a sum of cross phases

\[
e_r(hq_2b_1)\overline{e_r(hq_1b_2)}.
\tag{9.1}
\]

The genuine semiprime part simultaneously contains

- `mu(q_1)`,
- `mu(q_2)`,
- `beta_K^circ(b_1)`,
- `conj(beta_K^circ(b_2))`,

plus the common-`u`/common-`k` selector and the two physical equations (8.1).

So after the determinant-local bias is removed, the live object is literally a **centered four-arithmetic-structure covariance before two-delta collapse**.

A sufficient remainder theorem is

\[
\boxed{
\mathcal M_{\rm rem}(L)
\ll A R K^{2-\delta_R}N^{o(1)}
}
\tag{9.2}
\]

for some fixed `delta_R>0`, with `L=K^rho`, retaining the physical signs and one-count structure.

## 10. Attack/no-match audit for the centered remainder

### 10.1 Bettin--Chandee determinant corollary

Primary source read directly: `outputs/G55/bettin_chandee_primary.tex`, Corollary `c1`.

It treats

\[
m_1n_2-m_2n_1=\Delta
\]

with arbitrary arithmetic coefficients in `n_1,n_2` but **smooth derivative-controlled** weights `f(m_1),g(m_2)` in the other determinant slots. Opening exact M1 produces two Möbius slope coefficients and two centered semiprime coefficients. Assigning semiprimes to the arbitrary slots forces Möbius weights into smooth slots; swapping roles forces semiprimes into smooth slots. The Ramanujan counterterm (9.1) adds a cross phase but does not remove this four-slot mismatch.

Therefore no source-legal direct specialization controls (9.2).

### 10.2 Ganguly--Guria determinant/Kuznetsov theorem

Primary source read directly: `outputs/G533/sources/ganguly_guria_2508.14793.tex`.

Their main theorem gives an asymptotic for a **smoothly weighted unweighted** determinant surface `ad-bc=r`, with explicit main and spectral error. It has no slots for the two physical Möbius coefficients plus two centered semiprime arrays. The excellent smooth determinant error therefore cannot simply be inserted after the four arithmetic weights are attached.

### 10.3 Delta/two-circle method

The two-circle representation (8.2) is exact and remains the right location for a new theorem. Collapsing either physical delta too early makes the corresponding detector flat (G710); collapsing both creates the post-determinant flatness of G694. Thus a useful delta/Kuznetsov method must estimate a genuinely simultaneous two-frequency object before either support equation becomes an identity.

The subtraction (8.5) improves the object conceptually: its small local Ramanujan bias is removed before the spectral step. G738 does not produce a four-slot Kuznetsov theorem for what remains.

### 10.4 Mixed characters/root numbers

Frozen G585/G599 and G710 show the relevant near-full primitive characters are constant along the physical `k` progression and exact primitive-family reassembly returns the original reciprocal phase. After determinant formation characters modulo `D_*` are flat. Thus ordinary same-character orthogonality or post-determinant root-number averaging cannot control (9.2).

A mixed-character method would have to couple different moduli/conductors **and** the two centered semiprime coefficients before exact reassembly. No current audited theorem supplies this four-structure covariance.

### 10.5 Four-variable Kloosterman fractions

The exact phase (9.1) is a natural small-modulus four-variable cross phase, while the two-circle equations create near-`Q` reciprocal/Kloosterman conductors after completion. Current two-array Kloosterman-fraction theorems do not accept all four physical arithmetic arrays. G738 therefore records this as a theorem-design direction, not a positive attachment.

## 11. Ramanujan-mode interpretation of the signed main

The PSD identity (5.7) is the key new obstruction/normal form.

For every small `r`, the determinant-local signed main is a short affine Möbius Fourier energy. In particular:

- if all primes of `r` divide `N_0`, then `r_1=1` and the mode is an untwisted square `|sum_j A_j|^2/phi(r)`;
- if `(r,N_0)=1`, it is a primitive additive Fourier energy modulo `r`;
- mixed `r` combines the two with the exact slope-coprimality mask.

Thus the requested “signed main” is not a conventional signed sum after Ramanujan reorganization. It is nonnegative on each full row square. Any fixed-power main bound must come from quantitative Möbius pseudorandomness in these short affine rows, not from treating `mu(q_1)mu(q_2)` as random pair signs after the positive norm has already been formed.

This also explains why determinant-local centering is essential: without subtracting (4.3)/(8.4), the remainder theorem would be asked to cancel a coherent PSD arithmetic spectrum that scalar centering does not remove.

## 12. Exact target after G738

Choose fixed `0<theta<1` and a small fixed `rho>0`. The G738 architecture is:

### Main gate

\[
\mathcal M_{\rm arith}^{\le K^\rho}
\ll A R K^{2-\delta_M}N^{o(1)}.
\tag{12.1}
\]

This is a twisted/refined fixed-depth Möbius BDH/Fourier-energy theorem for the modes in (5.7).

### Centered four-structure gate

\[
\mathcal M_{\rm rem}(K^\rho)
\ll A R K^{2-\delta_R}N^{o(1)}.
\tag{12.2}
\]

This must be proved before determinant/character flatness, using the two-circle geometry and retaining both Möbius and both centered semiprime structures.

### Controlled tail

\[
\mathcal M_{\rm Ram.tail}
\ll A R K^{2-\rho\theta+o(1)}.
\tag{12.3}
\]

This is proved by (6.5), modulo the inherited divisor/log one-point bounds.

If (12.1) and (12.2) held for fixed positive exponents, the relevant low-excess M1 core would gain a fixed `K` power after choosing `rho theta` positive and combining with upstream fixed-power deletions. G738 proves (12.3) and the exact normal forms, but **not** (12.1) or (12.2).

## 13. Finite diagnostics

`outputs/G738/checker.py` is diagnostic only. Current run:

- truncated all-squarefree Ramanujan Gram/PSD identity: 40 randomized coefficient cases, max error `1.14e-13`;
- pre-determinant factorization (8.3): 65,856 exact small-variable cases, max numerical error `2.69e-13`;
- local factor identity (3.2): 600 cases, PASS;
- sample weighted Ramanujan-tail values decrease as expected, but no infinite estimate is inferred from computation.

The proofs are Sections 5, 6, and 8; finite computation is only a consistency check.

## 14. Claim ledger

| Claim | G738 classification |
|---|---|
| final determinant-top/cross-unit/no-shared-prime packet | hostile-certified project input |
| low-excess separated `D_*` | hostile-certified / frozen proved input |
| `S(D;q1q2)=S(D_*;q1q2)` | **proved_lemma** |
| scalar centering removes only `r=1` local mode | **proved algebra within the local model** |
| candidate centered arithmetic main `lambda_1 conjugate(lambda_2)(S-1)` | **necessary/candidate major term; true beta asymptotic not proved** |
| all-squarefree Ramanujan Gram/PSD identity (5.7) | **proved_lemma / new G738 sharpening** |
| exterior Möbius signs automatically cancel determinant arithmetic main | **refuted as a general mechanism on full row square** |
| weighted absolute Ramanujan moment (6.4) | **proved_lemma** |
| `r>K^rho` arithmetic-main tail fixed-power negligible | **proved component reduction** |
| small Ramanujan modes reduce to affine Möbius Fourier/BDH energies | **proved exact reduction / interpretation** |
| current audited Möbius BDH gives required fixed `K` power | **NO; logarithmic-strength near miss** |
| pre-determinant Ramanujan factorization (8.3) | **proved_lemma / new exact interface** |
| Bettin--Chandee four-structure attachment | **primary-source no-match** |
| Ganguly--Guria smooth determinant theorem handles four arithmetic weights | **primary-source no-match** |
| post-determinant characters can control remainder | **NO; certified flatness** |
| main gate (12.1) | **OPEN** |
| centered remainder gate (12.2) | **OPEN** |
| whole M1 | **OPEN** |
| binary Goldbach | **OPEN** |

## 15. Source provenance

Project/frozen and primary source hashes are in `SOURCE_MANIFEST.txt`.

Primary sources used for theorem-interface claims were read directly:

- Bettin--Chandee, determinant Corollary `c1`, SHA-256 `6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`;
- Ganguly--Guria determinant-surface/Kuznetsov source, SHA-256 `F02F3F23A0C21C37866B2243673596EE816210522A7DAD3AC816E1F34AF08441`.

No external theorem is used positively to prove the new G738 lemmas: (5.7), (6.4)--(6.5), and (8.3) are elementary consequences of the certified local factors/Ramanujan expansion and finite algebra. No withdrawn/corrected result is used positively.

## 16. Bottom line

G738 does not close M1. It does identify the determinant-local arithmetic main more precisely than scalar centering and proves two useful structural reductions:

1. the full determinant-local `r>1` kernel is an exact positive Ramanujan/Fourier Gram spectrum for the affine Möbius rows;
2. its large Ramanujan moduli have a uniform fixed-power tail, so only small arithmetic modes survive;
3. the correct centered remainder can be defined and subtracted before the determinant using the exact four-variable phase (8.3).

The remaining obstruction has therefore split cleanly into **two** fixed-power theorems: a small-modulus affine Möbius Fourier/BDH main estimate and a pre-determinant centered four-structure covariance estimate.

M1 remains OPEN. Binary Goldbach remains OPEN.
