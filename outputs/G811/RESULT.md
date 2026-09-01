# G811 RESULT — fixed-N parity contrast from Runbo Li / Li–Liu branch-labelled weights

Date: 2026-09-01

**Status: structural theorem / negative source certificate, with a sharper replacement target. Goldbach remains OPEN.**

## 1. Verdict

The exact Li–Liu branch-labelled weights do expose a genuine fixed-target parity contrast, but none of the audited current tools — bilinear decomposition, Chen switching, ordinary prime–Möbius covariance, or a direct vector/linear sieve — supplies a source-legal estimate of that signed contrast for every fixed even target `N`.

The main new conclusions are more precise than a generic “parity barrier” statement.

1. **[proved] Exact residual-atom form.** For every Li–Liu cutoff `c<tau`, on the accepted support of Proposition 4.1,

   \[
   W_c=P+S_c,\qquad M_c=-P+S_c,
   \qquad P=\frac{W_c-M_c}{2},
   \]

   where `P` is the binary Goldbach branch and `S_c` is the accepted semiprime branch. After exposing the smaller residual prime `r`,

   \[
   M_c=-T_1+\sum_{N^c\le r<N^\tau\atop r\ {m prime}}T_r,
   \]

   with `T_1=P` and every `T_r>=0`. Thus the residual coefficient is not an oscillating Möbius sequence: it is **one negative atom at `r=1` and a positive prime bulk for `r>1`**.

2. **[proved] Nested-cutoff triangular theorem.** If

   \[
   c_1<c_2<\cdots<c_k<\tau
   \]

   and `H_i` counts accepted semiprimes whose smaller residual prime lies in

   \[
   N^{c_i}\le r<N^{c_{i+1}},\qquad c_{k+1}:=\tau,
   \]

   then exactly

   \[
   M_{c_j}=-P+\sum_{i=j}^k H_i.
   \tag{1}
   \]

   Hence for arbitrary real coefficients `a_j`, with partial sums

   \[
   A_i:=\sum_{j\le i}a_j,
   \]

   one has

   \[
   \boxed{
   \sum_{j=1}^k a_jM_{c_j}
   =-A_kP+\sum_{i=1}^k A_iH_i.
   }
   \tag{2}
   \]

   In particular the coefficient of the **top semiprime shell** `H_k` is `A_k`, exactly the negative of the prime coefficient `-A_k`.

   Therefore:

   - if `sum a_j=0`, the prime branch vanishes identically;
   - if `sum a_j!=0`, the top semiprime shell is locked to the prime branch with equal absolute coefficient;
   - no finite linear combination of the nested `M_c` can cancel all semiprime shells while retaining a nonzero prime coefficient.

   This is an exact rank-one/staircase obstruction to a naïve vector-sieve combination of the branch contrasts.

3. **[proved] Difference rows contain no Goldbach information.** For `c<d<tau`,

   \[
   \boxed{M_c-M_d=S_c-S_d\ge0.}
   \tag{3}
   \]

   Thus every finite-difference direction of the branch vector deletes `P` and becomes a positive semiprime shell count. Any vector method based only on comparing neighbouring cutoffs is automatically pushed back into the forbidden positive-mass route.

4. **[proved theorem-interface barrier] Opening the residual prime does not create bilinear cancellation.** If one separates `r=1` from `r>1` and then applies triangle inequality, Cauchy, a positive large sieve, or a one-sided switching estimate fibrewise in `r`, the only cross-branch cancellation in `M_c` has already been destroyed. The resulting bound controls `P+S_c`, `S_c`, or a positive second moment, not `-P+S_c`. A useful theorem must keep the exceptional `r=1` atom coupled to the entire `r`-prime bulk until the signed estimate itself is obtained.

5. **[proved theorem-interface barrier] A direct lower linear/vector sieve on the residual `q` variable is dead at the parity endpoint even under level one.** Fix `r=N^{u+o(1)}` and write

   \[
   p=N-rq,\qquad q\asymp X:=N^{1-u}.
   \]

   If the available prime progression theorem reaches moduli at most `N^theta`, then sieving divisibility `d|q` forces the prime `p` into modulus `rd`; hence the induced `q`-sieve level is at most

   \[
   D_q\le N^{\theta-u+o(1)}.
   \]

   To certify that `q` is prime one must sieve to `z\asymp X^{1/2}`, so the linear-sieve parameter satisfies

   \[
   s=\frac{\log D_q}{\log z}
   \le \frac{2(\theta-u)}{1-u}+o(1).
   \tag{4}
   \]

   For every `theta<=1`, `s<=2+o(1)`, with strict inequality whenever `theta<1`. The lower linear-sieve function satisfies `f(s)=0` for `s<=2` (this is stated explicitly in Runbo Li 2026 and in the Li–Liu sieve setup). Thus even Elliott–Halberstam level `theta=1` only reaches the parity endpoint `s=2`; a direct vector/linear sieve cannot produce a positive prime-`q` lower row from AP distribution alone.

6. **[literature/source audit] Chen switching remains one-sided.** In Runbo Li 2026 the switched terms such as `S11` are rewritten as nonnegative sifted counts and then bounded one-sidedly. In the Li–Liu v2 source the authors explicitly remark that an earlier simpler weighted inequality was abandoned because they were unable to obtain the needed lower bound for its positive `S6` term by switching. These source directions cannot be multiplied by the sign of `M_c` or subtracted as if they were asymptotic equalities.

7. **[literature/source audit] No unconditional fixed-target prime–Möbius theorem fills the gap.** The exact `M_c` is a truncated reflected prime–Möbius correlation. The G318/G320 primary-source audits found no theorem, through 2026-09-01, controlling even the simpler fixed-target atom

   \[
   \sum_{m<N}\mu(m)\Lambda(N-m)
   \]

   with the needed every-`N` logarithmic saving. Current mixed `mu`–`Lambda` results average over shifts, moduli, intervals, or coefficient families in the wrong place; opening `Lambda` returns the fixed-target two-Möbius core.

8. **[heuristic warning] `M` should not be expected to be small.** In the standard Hardy–Littlewood fixed-power model, for a single Li–Liu cutoff `c`,

   \[
   \frac{S_c}{P}\approx
   I(c,\tau):=
   \int_c^\tau\frac{du}{u(1-u)}
   =\log\frac{\tau(1-c)}{c(1-\tau)}.
   \tag{5}
   \]

   Therefore `M_c/P≈I(c,tau)-1`. At the source limit `tau=9/19`:

   | cutoff `c` | `I(c,9/19)` | predicted `M_c/P` |
   |---|---:|---:|
   | `alpha=4/53` | `2.4001654213` | `+1.4001654213` |
   | `1/3` | `0.5877866649` | `-0.4122133351` |
   | `beta=4/33` | `1.8756409532` | `+0.8756409532` |
   | `gamma=3/11` | `0.8754687374` | `-0.1245312626` |

   For the four-weight aggregate of G762/G767,

   \[
   \mathcal M=\sum_cM_c,
   \]

   the model predicts

   \[
   \frac{\mathcal M}{P}\approx
   5.7390617768-4
   =1.7390617768.
   \]

   With the usual binary Goldbach heuristic `P~2C(N)N/log^2N`, this gives

   \[
   \boxed{
   \mathcal M\approx3.4781235536\,
   C(N)\frac{N}{\log^2N},
   }
   \tag{6}
   \]

   not `o(N/log^2N)`. This is only a heuristic calibration, not a proof. It shows, however, that the sufficient condition extracted in G762 by comparing `mathcal M` with the tiny published Li–Liu lower-bound margin `0.00172` is almost certainly the wrong quantitative target.

9. **[new recommended target] Use a high cutoff and seek a negative contrast, not a small aggregate contrast.** Since `S_c>=0`, the exact implication

   \[
   \boxed{M_c<0\Longrightarrow P>0}
   \tag{7}
   \]

   holds for every fixed `N`. The model changes sign at

   \[
   c_*(\tau)=\frac{\tau}{\tau+e(1-\tau)}.
   \]

   For `tau=9/19`, `c_*≈0.2487368433`. Hence the source cutoffs `gamma=3/11` and especially `c=1/3` lie on the heuristically favourable side. The strongest natural single-face target is therefore

   \[
   \boxed{
   M_{1/3}(N)<0
   }
   \tag{G811-T}
   \]

   for every sufficiently large even `N`, or quantitatively

   \[
   M_{1/3}(N)\le-\eta C(N)\frac{N}{\log^2N}
   \]

   for some fixed `eta>0`. The model predicts coefficient about `-0.82442667` in units `C(N)N/log^2N`, so this target has a real heuristic margin. Proving it is still a genuine fixed-`N` parity breakthrough; no audited current theorem gives it.

The best outcome of G811 is thus **not** a proof of Goldbach and not a new numerical Chen bound. It is an exact structural reduction that identifies which signed direction is meaningful and rules out several tempting but sign-destroying implementations.

---

## 2. Exact Li–Liu support and the residual atom

Let

\[
\mathscr A=\{N-p:p<(1-\varepsilon)N,\ p\text{ prime}\}.
\]

For the corrected Li–Liu Proposition 4.1 weight at cutoff `c<tau`, G762 verified directly from the v2 source that on `mathscr A`

- `w_c(n)=1` when `n` is prime;
- `w_c(n)=1` when `n=rq` with primes `r,q`,
  `N^c<=r<N^tau`, and `q>epsilon N^(1-tau)`;
- `w_c(n)=0` on all other cases relevant to the proposition.

Since `tau<1/2`, the accepted semiprime has a canonical smaller factor `r` in the displayed interval. Put

\[
P:=\#\{p<N:N-p\text{ prime, in the source range}\},
\]

and

\[
T_r(N):=\#\{q\text{ prime}:N-rq\text{ is prime and the source restrictions hold}\}.
\]

Then

\[
S_c=\sum_{N^c\le r<N^\tau\atop r\ {m prime}}T_r.
\]

On this squarefree support `mu(n)=-1` for primes and `+1` for semiprimes. Therefore

\[
W_c:=\sum_{n\in\mathscr A}w_c(n)=P+S_c,
\]

\[
M_c:=\sum_{n\in\mathscr A}\mu(n)w_c(n)=-P+S_c.
\]

If one defines `T_1:=P`, this becomes the residual-atom formula in item 1. The key point is that **the sign does not oscillate over prime `r`**. All `r>1` fibres enter with the same sign.

This sharply distinguishes G811 from a conventional bilinear Möbius sum. A decomposition which merely creates two long variables inside `T_r` has not generated parity cancellation unless it also keeps the `r=1` atom coupled to those fibres.

---

## 3. Proof of the triangular/top-shell theorem

Let `c_1<...<c_k<tau` and define

\[
H_i:=\sum_{N^{c_i}\le r<N^{c_{i+1}}\atop r\ {m prime}}T_r,
\qquad c_{k+1}=\tau.
\]

Then the semiprime supports are nested:

\[
S_{c_j}=H_j+H_{j+1}+\cdots+H_k.
\]

Substituting into `M_{c_j}=-P+S_{c_j}` gives (1). For coefficients `a_j`,

\[
\begin{aligned}
\sum_ja_jM_{c_j}
&=-\left(\sum_ja_j\right)P
 +\sum_j a_j\sum_{i\ge j}H_i\\
&=-A_kP+\sum_i\left(\sum_{j\le i}a_j\right)H_i,
\end{aligned}
\]

which is (2).

For `i=k`, the shell coefficient is `A_k`, while the prime coefficient is `-A_k`. If all semiprime-shell coefficients vanish, in particular `A_k=0`, so the prime coefficient also vanishes. This proves the no-isolation statement.

Equation (3) follows immediately by subtracting two nested suffix sums.

This argument is exact, finite, and independent of any distribution theorem.

---

## 4. Why the four proposed analytic mechanisms do not yet estimate `M`

### 4.1 Bilinear decomposition

For fixed residual prime `r`, one may open one of the prime indicators, apply Vaughan/Heath–Brown identities, or dyadically split `q`. This can create bilinear or trilinear sums inside `T_r`. But the G811 sign remains

\[
-\,T_1+\sum_{r>1}T_r.
\]

If Cauchy or an absolute-value estimate is applied separately after the `r=1`/`r>1` split, it replaces the required cross-branch comparison by positive energy. The cancellation being sought is not inside a typical `r>1` fibre; it is between the exceptional binary Goldbach fibre and the whole semiprime family.

This is the same design issue seen in the asymptotic sieve: an additional signed bilinear axiom can break parity, but ordinary bilinearization followed by absolute values does not manufacture that axiom.

### 4.2 Chen switching

Runbo Li 2026 uses switching for terms such as `S11`: the switched set is a nonnegative counting sequence, then Buchstab/linear-sieve estimates give a one-sided bound. Li–Liu v2 likewise records that a simpler weighted inequality could not be used because the needed lower bound for a positive switched term `S6` was unavailable.

Therefore current switching is useful for estimating positive `P2` contamination in a Chen certificate, but it does not provide a two-sided or signed relation allowing

\[
-P+S_c
\]

to be carried through the switch. Reversing or sign-twisting a printed one-sided inequality would be invalid.

### 4.3 Prime–Möbius covariance

One can write

\[
M_c=\sum_{p<(1-\varepsilon)N}\mu(N-p)w_c(N-p),
\]

or insert `Lambda(p)/log p` at negligible smooth-weight cost away from endpoints. The closest simpler untruncated object is

\[
\sum_{m<N}\mu(m)\Lambda(N-m).
\]

The G318 audit shows no unconditional theorem with the needed every-fixed-target saving even for this simpler face. Shift-averaged `mu`–`Lambda` results have the wrong quantifier; prime AP results leave `mu((N-p)/q)` as a live coefficient; opening `Lambda` produces the fixed-target two-Möbius equation. Thus the special support of `w_c` is useful structural information, but no current covariance theorem accepts it with the required quantifier and scale.

### 4.4 Vector sieve

The exact branch vector does not help through finite differences because of (3), and a direct lower sieve for the residual `q` has the parity parameter (4). Even a hypothetical level-one distribution input reaches only `s=2`, where the dimension-one lower sieve has zero main function.

A vector sieve can combine several upper/lower sieve weights, but if each coordinate row is produced from the same parity-blind lower linear sieve, the top-shell locking (2) remains: either the prime coefficient is removed together with the top semiprime shell, or both survive and require a genuinely signed theorem.

---

## 5. Runbo Li branch-labelled comparison

Runbo Li's peer-reviewed 2026 paper proves

\[
D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{\log^2N}.
\]

G39 reconstructed the earliest clean squarefree branch coefficients behind the Wu/Runbo weighted Chen certificate. Writing `u=log r/log N` for the smaller factor, the combined basic Chen weight has

\[
c(u)=0,1,2,3,4
\]

on successive source intervals, with prime coefficient `c(u)` and distinct-semiprime coefficient

\[
c(u)\mathbf1_{u+2v\ge1}.
\]

On that clean `P/P2` face define

\[
W_{\rm R}=G_c+H_c,\qquad M_{\rm R}=-G_c+H_c.
\]

Then exactly

\[
G_c=\frac{W_{\rm R}-M_{\rm R}}2.
\]

But the published fifteen-term functional is not an exact clean `P/P2` identity: higher-factor cells are changed by one-sided Buchstab/switching/Harman steps. G39 found both signs on the final `Omega>=3` cells, so they cannot simply be deleted. The source proves a lower bound for the ordinary Chen functional, not for its Möbius twist.

The same heuristic warning appears here. G39's fixed-power model gives

\[
H_c\approx11.69415\,C(N)\frac N{\log^2N},
\]

while the binary-prime branch weighted by `c` would be approximately

\[
G_c\approx8\,C(N)\frac N{\log^2N}.
\]

Thus the clean signed contrast is expected to have a positive main of roughly `3.69415 C(N)N/log^2N`, not to be small. Again, the useful question is not “can we prove Möbius randomness after truncation?” but “can we prove the correct branch-sensitive main comparison before the source takes one-sided absolute/positive estimates?”

---

## 6. Heuristic calibration for choosing the Li–Liu face

For a fixed residual prime `r=N^u`, the two-prime system

\[
q,\qquad N-rq
\]

has the same leading Goldbach singular factor up to a local multiplier tending to `1` as `r` grows. The standard fixed-power count therefore gives, heuristically,

\[
T_r\asymp
2C(N)\frac{N}{r\log N\log(N/r)}.
\]

Summing over prime `r` contributes the prime density `dr/log r`, producing (5). This derivation is only a calibration; no Hardy–Littlewood asymptotic is used in the proved parts of G811.

For `tau=9/19`, the exact ratios inside the logarithms are

- `c=4/53`: `441/40`;
- `c=1/3`: `9/5`;
- `c=4/33`: `261/40`;
- `c=3/11`: `12/5`.

The sign threshold `I(c,tau)=1` is

\[
c_*=\frac{\tau}{\tau+e(1-\tau)}.
\]

Hence `1/3` has the clearest predicted negative contrast among the source cutoffs. In the `epsilon->0` model,

\[
M_{1/3}\approx
-0.8244266702\,C(N)\frac N{\log^2N},
\]

and

\[
M_{3/11}\approx
-0.2490625253\,C(N)\frac N{\log^2N}.
\]

The endpoint restrictions and fixed `epsilon` perturb these constants; they do not affect the exact implication `M_c<0 => P>0`.

This suggests a more disciplined next attack: work **only** on the `c=1/3` signed face, keep the `r=1` atom and `N^{1/3}<=r<N^{9/19}` prime bulk coupled, and reject any transformation that takes an absolute value separately in `r` before a signed main term has been extracted.

---

## 7. Source status and provenance

### Li–Liu

Jiamin Li and Jianya Liu, **Theorem `(1+1.9)` on the Goldbach Conjecture**, arXiv:2606.05224. The version audited locally is v2, source TeX SHA-256

`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

Web status rechecked 2026-09-01: arXiv still lists the manuscript; current mirrors identify v2 / August 2026. No withdrawal/retraction notice was found in the status check. The paper claims unconditional Proposition `(1+1.9)`, not binary Goldbach.

Primary source passages used directly:

- Proposition 4.1 and its pointwise branch weight;
- the weighted Goldbach inequality with `G_1,...,G_12`;
- the source definition `f(s)=0` for `s<=2` through its linear-sieve setup;
- the retrospective discussion stating that a simpler inequality was not used because a needed lower bound for `S6` could not be obtained by switching.

### Runbo Li

Runbo Li, **On Chen's theorem, Goldbach's conjecture and almost prime twins II**, *Mathematical Reports* 28(78), no. 1–2 (2026), 39–61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

Primary PDF SHA-256:

`1c0b3b34e42f55f6dde4612def89316bf11c9555eefeac1a27827e12d3292e15`.

Extracted text SHA-256:

`0fc4123421bae6cad440e731054b9877a9b8617def50c36f820f90efef18f45f`.

Web status rechecked 2026-09-01: the Romanian Academy *Mathematical Reports* issue page lists the article; EBSCO labels it peer reviewed. No withdrawal/retraction notice was found in the status check.

Primary passages used directly:

- Theorem 1.1 (`1.9728`);
- Section 2's stated maximum Goldbach distribution exponent `19101/32000≈0.5969`;
- Lemma 3.1 and its signed fifteen-term Chen inequality;
- Section 4's definition `f(s)=0` for `0<s<=2`;
- the explicit Chen-switching treatment of `S11` and subsequent one-sided sieve bounds.

### Prior project audits used as internal cross-checks

- G39 — exact Runbo/Wu prime and `P2` branch coefficients;
- G760/G762/G764/G767 — exact Li–Liu branch support and Möbius/Liouville contrasts;
- G318/G320 — fixed-target prime–Möbius / two-Möbius theorem-interface audit;
- G140 — source-cone obstruction for sign-blind Chen rows.

No unfinished Wave34 sibling result is used as a proof input.

---

## 8. Reusable theorem statements

### G811-A — nested branch-vector locking

For Li–Liu accepted weights `w_c` at finitely many cutoffs `c_1<...<c_k<tau`, the fixed-target Möbius contrasts satisfy

\[
M_{c_j}=-P+\sum_{i=j}^kH_i,
\]

with `H_i>=0`. Hence every linear combination satisfies (2), and its prime coefficient is the negative of its top-shell coefficient. In particular no finite linear combination of the `M_c` isolates the prime branch.

### G811-B — direct residual lower-sieve endpoint

For a fixed residual prime `r=N^{u+o(1)}`, any direct dimension-one lower linear sieve for `q` whose only distribution input controls the reflected prime progression to moduli `rd<=N^{theta+o(1)}` has

\[
s\le2(\theta-u)/(1-u)+o(1).
\]

Thus for `theta<=1` it cannot produce a positive prime lower-sieve main term at the full primality sifting depth.

### G811-C — natural signed breakthrough target

For any source cutoff `c<tau`,

\[
M_c(N)<0
\]

implies that the fixed even target `N` has a binary Goldbach representation. The source cutoff `c=1/3` is the best of the four audited Li–Liu cutoffs under the standard fixed-power heuristic, which predicts a negative constant-order margin.

---

## 9. What would actually advance this route

A useful next theorem must be **nonlocal in the residual label**. It should estimate the single signed object

\[
-T_1+\sum_{N^{1/3}\le r<N^{9/19-\varepsilon}\atop r\ {m prime}}T_r
\]

for each fixed adversarial even `N`, without promising stability under arbitrary `r`-localizers. Uniform `r`-localization would immediately expose the `r=1` binary Goldbach atom, making the statement stronger than needed and likely inaccessible.

Promising theorem shapes are therefore:

- a one-off signed dispersion identity whose diagonal contains the `r=1` atom and whose off-diagonal main reproduces the entire `r`-prime bulk;
- a spectral/reciprocity formula for the **combined** coefficient vector `-delta_1+1_{r prime, N^(1/3)<=r<N^tau}` rather than separate estimates for each fibre;
- an asymptotic-sieve-style bilinear axiom tailored to this exact residual coefficient vector, with no positive-energy replacement.

By contrast, the following should be rejected early:

- proving `mathcal M=o(N/log^2N)` for the four-weight aggregate;
- differencing the `M_c` cutoffs;
- Cauchy/triangle in `r` before extracting a signed main;
- a direct residual lower linear/vector sieve based only on AP distribution;
- switching bounds that control the semiprime bulk only from above.

**Goldbach remains open.** G811 supplies an exact obstruction map and a better-signed target, not a proof of binary Goldbach.