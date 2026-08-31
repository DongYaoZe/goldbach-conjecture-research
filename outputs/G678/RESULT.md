# G678 RESULT — excess determinant/modulus valuation is power-sparse; the separated M1 covariance remains open

Date: 2026-08-31  
Durable child: `goldbach-g678-260831`  
Logical session: `s_1fce0f33c6cab5ddd5a48a11`

## Verdict

**PROVED COMPONENT DELETION + REPAIRED PRIME-SEPARATION ANATOMY + SHARPENED OPEN THEOREM INTERFACE.**

G678 does **not** prove a fixed `K^{-delta}` gain for the complete final M1 signed covariance. Whole M1 remains **OPEN**, and Goldbach remains **OPEN**.

It does obtain one genuine new fixed-power reduction and one important repair.

Let the hostile-certified Routes289/304 final M1 fibre be written

\[
q_j=q_0+a_0j,\qquad B_j=B_0+c_0j,\qquad
b_{j,k}=B_j+q_jk,
\]
with
\[
a_0B_0-q_0c_0=N_0.
\]
For two distinct live rows put
\[
\Delta=j_2-j_1,\qquad q_i=q_{j_i},\qquad b_i=b_{j_i,k},
\qquad g=(q_1,q_2),
\]
and
\[
\boxed{D:=q_2b_1-q_1b_2=N_0\Delta.}
\tag{G678.1}
\]
The hard core retains large separation `|Delta|=K^{1-o(1)}`, low shared gcd/high lcm, own and cross unit conditions, no shared physical semiprime prime, the exterior signs `mu(q1)mu(q2)`, both true centered one-count semiprime coefficients, and the exact Route304 common-`u` selector.

### Main conclusions

1. **[proved_lemma] Independent Route323 gcd anatomy, with a valuation repair.**
   On squarefree physical Möbius support,
   \[
   \boxed{(D,b_1b_2)=1,\qquad
   (D,\operatorname{rad}(q_1q_2))=g.}
   \tag{G678.2}
   \]
   However, one must **not** infer
   \[
   (D/g,q_1q_2)=1.
   \]
   A common prime `p|g` can satisfy `p^2|D`, so one copy survives division by the squarefree `g`. G678 found this independently; the later comparison with blind hostile G670 confirms the same wording repair.

2. **[proved_lemma] Exact fully separated determinant cofactor.**
   Since the primitive affine state has `(a0,q1)=1`,
   \[
   g=(q_1,q_2)=(q_1,\Delta).
   \tag{G678.3}
   \]
   Also `(N0,q1q2)=1`. Define
   \[
   \boxed{
   h_{q_1}(\Delta)
   :=\prod_{\substack{p\mid q_1\\p\mid\Delta}}
   p^{\max(v_p(\Delta)-1,0)}.
   }
   \tag{G678.4}
   \]
   Thus `g h_{q1}(Delta)` is the complete part of `Delta` supported on primes of `q1`. Then
   \[
   \boxed{
   D_*:=\frac{D}{g\,h_{q_1}(\Delta)}
   }
   \tag{G678.5}
   \]
   is an integer satisfying
   \[
   \boxed{(D_*,q_1q_2b_1b_2)=1.}
   \tag{G678.6}
   \]
   This, not `D/g`, is the correct strict determinant-prime separation object.

3. **[proved_lemma / new fixed-power component deletion] Large excess common-prime valuation is uniformly sparse.**
   For every fixed
   \[
   0<\vartheta<1,
   \]
   uniformly in every squarefree integer `q`,
   \[
   \boxed{
   \sum_{1\le n\le X}h_q(n)^\vartheta\ll_\vartheta X.
   }
   \tag{G678.7}
   \]
   Consequently
   \[
   \boxed{
   \#\{1\le n\le X:h_q(n)>H\}
   \ll_\vartheta XH^{-\vartheta}.
   }
   \tag{G678.8}
   \]
   For each fixed live row `j1`, this applies with `q=q1` to the physical differences `Delta`. Therefore the number of row pairs with
   \[
   h_{q_1}(\Delta)>H
   \]
   is
   \[
   \ll K^2H^{-\vartheta}.
   \]
   Returning to the exact M1 mean-square ledger, and using only the one-count `N^{o(1)}` pointwise bound on the true centered semiprime coefficient, this whole component is
   \[
   \boxed{
   \mathcal M_{h>H}
   \ll A R K^2H^{-\vartheta}N^{o(1)}.
   }
   \tag{G678.9}
   \]
   No arithmetic sign is reused after this absolute-value deletion. Taking
   \[
   H=K^\eta
   \]
   for any fixed `eta>0` gives the genuine fixed-power gain
   \[
   \boxed{
   \mathcal M_{h>K^\eta}
   \ll A R K^{2-\eta\vartheta}N^{o(1)}.
   }
   \tag{G678.10}
   \]
   This is a **component deletion**, not a bound for the full covariance.

4. **[proved reduction] On the remaining core, all determinant/modulus overlap is arbitrarily small in fixed-power scale.**
   Route289 gives `g=K^{o(1)}` on the live core. After deleting (G678.10),
   \[
   h_{q_1}(\Delta)\le K^\eta,
   \]
   so
   \[
   \boxed{g\,h_{q_1}(\Delta)\le K^{\eta+o(1)}.}
   \tag{G678.11}
   \]
   Stripping this factor leaves the determinant cofactor `D_*` completely coprime to both moduli and both physical semiprimes. Since `eta>0` may be chosen arbitrarily small before a future fixed-power argument, this is a useful epsilon-collar sharpening of Route323.

5. **[exact structural diagnostic] Determinant local factors possess a Ramanujan expansion, but scalar centering does not automatically remove the arithmetic modes.**
   For a prime `p\nmid q_1q_2`, the hostile-certified local factor is exactly
   \[
   \sigma_p(D;q_1,q_2)
   =1+\frac{c_p(D)}{(p-1)^2},
   \tag{G678.12}
   \]
   where `c_p` is the prime Ramanujan sum. For `p|q1q2` the unit-normalized factor is `1`. Hence the convergent local-support product has the exact expansion
   \[
   \boxed{
   \mathfrak S(D;q_1q_2)
   =\sum_{\substack{r\ {
m squarefree}\\(r,q_1q_2)=1}}
   \frac{c_r(D)}{\varphi(r)^2}.
   }
   \tag{G678.13}
   \]
   This is a local-support/sieve identity only; G678 does **not** assert that the true centered semiprime covariance has main term `mathfrak S`.

   Nevertheless it gives a precise no-free-lunch test for singular-series centering. For a fixed prime `p` with `(p,N0)=1`,
   \[
   p\mid D=N_0(j_2-j_1)
   \iff j_2\equiv j_1\pmod p.
   \]
   Thus for arbitrary row coefficients `a_j`,
   \[
   \boxed{
   \sum_{j_1\equiv j_2\ (p)}
   a_{j_1}\overline{a_{j_2}}
   =\sum_{r\bmod p}
   \left|\sum_{j\equiv r\ (p)}a_j\right|^2\ge0.
   }
   \tag{G678.14}
   \]
   In particular the exterior Möbius signs can be reorganized into a positive residue-class Gram energy on a determinant-prime collision mode. They are **not** an automatic cancellation mechanism for a determinant-dependent arithmetic main.

6. **[primary-source no-match] Repaired prime separation does not make current determinant/Kloosterman theorems attach.**

   - Bettin--Chandee Corollary 1 has two arbitrary arithmetic coefficient slots and two determinant variables carrying smooth derivative-controlled weights. Exact M1 has four indispensable arithmetic structures—`mu(q1)`, `mu(q2)`, and the two centered semiprime coefficients—plus the common-`u` selector. Coprimality of `D_*` removes gcd complications but not this slot deficit.
   - Dong--Robles--Zeindler 2026 improves two-sequence bilinear Kloosterman-fraction bounds and accepts arbitrary coefficient arrays, but remains a two-array Kloosterman-fraction theorem. No exact reduction preserving all M1 signs and the selector was found.
   - Blomer--Pascadi 2026 gives a fixed-modulus two-array Kloosterman-sum saving (in particular `c^{-1/32+o(1)}` at square-root length). The M1 determinant equality with varying `D_*`, linked affine moduli, two semiprime structures and the common-`u` selector is not their fixed-modulus bilinear form.
   - Route304's projector guardrail remains unchanged: a nonzero common-`u` projector mode transferred to either semiprime coordinate has conductor at least `q_i/g=QK^{-o(1)}`. The determinant cofactor separation does not turn it into a low-conductor twist.

7. **[open] The full low-excess signed covariance remains the live theorem.**
   After deleting (G678.10), a sufficient successor theorem still has the form
   \[
   \boxed{
   \left|
   \sum_{X\in\mathscr X_{\rm low-excess}}
   \mu(q_1)\mu(q_2)W_{\rm out}(X)
   \sum_{u\in I_X}
   1_{u\equiv u_*\ (g)}W_X(u)
   \beta_K^\circ(L_1(u))
   \overline{\beta_K^\circ(L_2(u))}
   \right|
   \ll A R K^{2-\delta}N^{o(1)}
   }
   \tag{G678.15}
   \]
   for some fixed `delta>0`, with additionally
   \[
   g h_{q_1}(\Delta)\le K^{\eta+o(1)},
   \qquad
   (D_*,q_1q_2b_1b_2)=1.
   \tag{G678.16}
   \]
   Any theorem that first takes a positive norm in the exterior `q` family or in either true semiprime structure is stronger/different and may erase the only remaining signed covariance.

So the strongest G678 conclusion is:

\[
\boxed{
\begin{array}{c}
\text{large repeated common determinant valuations are fixed-power deletable;}\\
\text{the residual determinant can be made genuinely prime-separated after a }K^{\eta+o(1)}\text{ collar;}\\
\text{but no audited current theorem gives a fixed }K^{-\delta}\text{ bound on the entire remaining signed covariance.}
\end{array}}
\]

Goldbach remains **OPEN**.

---

## 1. Exact live M1 packet and common-u selector

Use the hostile-certified Route289/304 normalization
\[
Q=N^{1/2},\qquad A=Q/K,\qquad
R=QK^{-o(1)},\qquad K_R=RK/Q=K^{1-o(1)}.
\tag{1.1}
\]
On the only fixed-power-critical determinant-gcd fibres the inherited gcd parameter is `K^{o(1)}`. The exact pre-gcd M1 mean square is of the form
\[
\sum_{a\asymp A}\sum_{c\bmod a}^{*}\sum_{k\asymp K}
\left|
\sum_{j\asymp K}
\mu(q_j)\beta_K^\circ(b_{j,k})W
\right|^2,
\tag{1.2}
\]
up to the already-certified scalar/component decompositions and positive partitions. There are `AR` outer states at the maintained scale and `K^2` row pairs after opening the square. Thus the trivial centered scale is
\[
A R K^2N^{o(1)}.
\tag{1.3}
\]

After determinant-gcd descent,
\[
q_j=q_0+a_0j,\qquad B_j=B_0+c_0j,\qquad
b_{j,k}=B_j+q_jk,
\tag{1.4}
\]
with
\[
a_0B_0-q_0c_0=N_0.
\tag{1.5}
\]
For `j1!=j2`, equation (G678.1) follows exactly.

Route304 writes all integer determinant solutions as
\[
\boxed{
 b_1=B_1+(q_1/g)u,\qquad
 b_2=B_2+(q_2/g)u,
}
\tag{1.6}
\]
where the physical common-`k` line is exactly one residue
\[
\boxed{u\equiv u_*\pmod g.}
\tag{1.7}
\]
The normalized additive projector
\[
1_{u\equiv u_*\ (g)}
=\frac1g\sum_{s\bmod g}e_g(s(u-u_*))
\tag{1.8}
\]
preserves the one-count selector exactly. G678 never replaces (1.7) by the complete determinant fibre.

All physical Möbius/kappa/root-number signs, conductor partitions and one-count masks not written explicitly are retained inside the inherited coefficient `W_out` and the true `beta_K^circ`; no positive-norm output is later treated as if those signs survived.

---

## 2. Independent determinant gcd proof

The primitive affine state has
\[
(a_0,q_i)=1.
\tag{2.1}
\]
Also own unit gives
\[
(B_i,q_i)=1,
\tag{2.2}
\]
because `b_i=B_i+q_i k`.

Modulo `q1`,
\[
D\equiv q_2b_1\pmod{q_1}.
\]
Using `(b1,q1)=1`,
\[
(D,q_1)=(q_2,q_1)=g.
\tag{2.3}
\]
Similarly `(D,q2)=g`. Since both `q_i` are squarefree on `mu(q_i)\ne0`,
\[
(D,\operatorname{rad}(q_1q_2))=g.
\tag{2.4}
\]

For the semiprime side, if a prime `p` divides both `D` and `b1`, then
\[
p\mid q_1b_2.
\]
Own unit excludes `p|q1`, so `p|b2`, contradicting the hostile-certified no-shared-physical-prime condition. Thus `(D,b1)=1`; symmetry gives
\[
(D,b_1b_2)=1.
\tag{2.5}
\]

The valuation warning is real. For example take
\[
q_1=3,\qquad q_2=21,\qquad g=3,\qquad \Delta=18,\qquad N_0=2.
\]
Both moduli are squarefree, `(N0,q1q2)=1`, and
\[
(D,\operatorname{rad}(q_1q_2))=3,
\]
but
\[
3\mid D/g.
\]
So division by `g` alone does not give full modulus coprimality.

---

## 3. Complete common-prime-primary factor

From
\[
q_2-q_1=a_0\Delta
\]
and `(a0,q1)=1`,
\[
g=(q_1,q_2)=(q_1,\Delta).
\tag{3.1}
\]
Furthermore (1.5), `(a0,q_i)=1` and `(B_i,q_i)=1` imply
\[
(N_0,q_i)=1:
\]
if `p|N0,q_i`, then `N0=a0B_i-q_i c0` forces `p|B_i`, contradiction. Hence
\[
(N_0,q_1q_2)=1.
\tag{3.2}
\]

For a common prime `p|g`, therefore
\[
v_p(D)=v_p(\Delta).
\tag{3.3}
\]
Since `q1` is squarefree, `g` contains one copy of each common prime. Equation (G678.4) contains exactly the remaining copies. Thus
\[
gh_{q_1}(\Delta)
\]
is the largest divisor of `D` supported on common modulus primes.

Exclusive primes of `q1` or `q2` do not divide `D` by (2.3), while (2.5) removes every physical semiprime prime. Dividing by the complete common-prime-primary factor proves (G678.6).

---

## 4. Proof of the uniform excess-factor moment

Fix `0<\vartheta<1` and a squarefree `q`. Set
\[
f_q(n):=h_q(n)^\vartheta.
\]
This is multiplicative in the valuations at primes dividing `q`. For `p|q`,
\[
f_q(p^v)=
\begin{cases}
1,&v=0,1,\\
p^{\vartheta(v-1)},&v\ge2.
\end{cases}
\tag{4.1}
\]
Write
\[
f_q(n)=\sum_{d|n}a_q(d).
\tag{4.2}
\]
The local divisor-increment coefficients are nonnegative:
\[
a_q(p)=0,
\qquad
a_q(p^v)
=p^{\vartheta(v-1)}-p^{\vartheta(v-2)}
\quad(v\ge2),
\tag{4.3}
\]
and primes outside `q` contribute only the identity factor.

Hence
\[
\sum_{n\le X}f_q(n)
\le X\sum_{d\ge1}\frac{a_q(d)}d.
\tag{4.4}
\]
For `p|q`,
\[
\sum_{v\ge2}\frac{a_q(p^v)}{p^v}
=
\frac{p^\vartheta-1}{p^2}
\sum_{w\ge0}p^{-(1-\vartheta)w}
\ll_\vartheta p^{-2+\vartheta}.
\tag{4.5}
\]
Since
\[
\sum_p p^{-2+\vartheta}<\infty,
\]
the Euler product of (4.4) is bounded by a constant depending only on `\vartheta`, uniformly in the set of prime divisors of `q`. This proves (G678.7); Markov proves (G678.8).

Now fix the complete outer M1 state except `j1,j2`. For each `j1`, `q1` is fixed and `Delta` ranges over an interval of length `O(K)`. Thus (G678.8) gives `O(KH^{-vartheta})` bad `j2` for that row, and `O(K^2H^{-vartheta})` bad ordered row pairs total.

The true one-count semiprime coefficient is a bounded smooth weighted divisor count in prescribed prime windows, hence `N^{o(1)}` pointwise; the same is true of its scalar-centered version. All inherited localizers have `N^{o(1)}` size. Taking absolute values only on this already-sparse component therefore proves (G678.9). The exterior Möbius and any kappa/root-number signs are discarded only for this upper bound and are never reused afterward.

---

## 5. What repaired prime separation does and does not buy

After choosing `H=K^eta`, the live low-excess survivor has a determinant factorization
\[
D=(gh)D_*,
\qquad gh\le K^{\eta+o(1)},
\qquad (D_*,q_1q_2b_1b_2)=1.
\tag{5.1}
\]
This is substantially cleaner than the literal `D/g` coordinate. It removes all large valuation overlap between the determinant and the physical moduli by a fixed-power sparse deletion.

What it does **not** do is separate the four arithmetic coefficient structures. After opening the true semiprimes,
\[
b_i=p_it_i,
\]
the equation is still
\[
q_2p_1t_1-q_1p_2t_2=D,
\tag{5.2}
\]
with exterior `mu(q1)mu(q2)`, two one-count prime-product weights, and the common physical line. The fact that `D_*` is a unit relative to every displayed physical variable is an excellent gcd hypothesis for a future dispersion theorem, but it is not itself oscillation.

Indeed, detecting the congruence implied by (5.2) modulo `D_*` with multiplicative characters only rewrites an identity already satisfied on the exact determinant fibre. It does not create a new cancellation variable. Detecting with additive characters produces product phases rather than one of the current fixed-modulus bilinear Kloosterman forms, while exact equality and the common-u selector still have to be restored.

---

## 6. Direct primary-source interface audit

### 6.1 Bettin--Chandee

The determinant Corollary 1 in the cached primary source concerns
\[
m_1n_2-m_2n_1=\Delta
\]
with arbitrary sequences on the two `n` variables but derivative-controlled smooth functions on the two `m` variables. M1 cannot assign its four arithmetic structures to those slots without making either `mu(q_i)` or `beta_K^circ(b_i)` smooth/positive. The strengthened gcd condition (5.1) does not alter this mismatch.

The trilinear Kloosterman-fraction theorem similarly has three arbitrary coefficient arrays after the analytic transformation, not an automatic slot for the exact linked four-weight determinant packet and its common-u one-count.

### 6.2 Dong--Robles--Zeindler 2026

The directly checked primary theorem bounds
\[
\sum_{m\sim M}\sum_{n\sim N}
\alpha_m\beta_n
 e\!\left(\frac{a\bar m}{bn}\right),
\]
with arbitrary `alpha,beta` and a stronger balanced saving than older DFI/BC bilinear bounds. This is valuable technology once an exact two-array Kloosterman-fraction form has been reached. G678 does not find such a legal reduction before losing two indispensable M1 arithmetic structures.

### 6.3 Blomer--Pascadi 2026

Their primary theorem controls, for one fixed modulus `c`,
\[
\sum_{m\in I}\sum_{n\in J}
\alpha_m\beta_n S(am,n;c),
\]
with arbitrary two arrays and a `c^{-1/32+o(1)}` saving in the square-root-length regime. The live M1 family instead has a varying determinant cofactor and linked affine semiprime forms. Setting `c=D_*` is not an identity transforming (5.2) into their Kloosterman-sum object. No positive use is claimed.

### 6.4 Common-u spectral modes

The exact Route304 projector has no polynomial cost because of its `1/g` normalization. But for nonzero projector mode `s`, transferred to either semiprime coordinate, the reduced additive conductor remains at least
\[
q_i/(q_i,s)\ge q_i/g=QK^{-o(1)}.
\tag{6.1}
\]
The new separation concerns determinant primes, not this semiprime additive conductor. Hence it does not repair the spectral slot/conductor obstruction found independently in G641.

---

## 7. Determinant-local arithmetic centering guardrail

For every prime away from the slope moduli, the exact local root-count formula is
\[
\sigma_p=
\begin{cases}
p/(p-1),&p|D,\\
1-1/(p-1)^2,&p\nmid D.
\end{cases}
\]
Since the prime Ramanujan sum satisfies
\[
c_p(D)=
\begin{cases}p-1,&p|D,\\-1,&p\nmid D,
\end{cases}
\]
we get (G678.12). Multiplicativity yields (G678.13). For fixed `D` this Euler expansion converges absolutely: only finitely many determinant primes have the `O(1/p)` perturbation and the generic factors are `1+O(1/p^2)`.

This identity explains why a uniform scalar mean is not obviously the correct second-order centering. The first determinant-local arithmetic mode at a prime `p` asks whether
\[
p|N_0(j_2-j_1).
\]
When `(p,N0)=1`, that is exactly a same-residue relation in the row variable. In a row-factorized model the corresponding outer signed sum is the positive Gram quantity (G678.14), even if
\[
a_j=\mu(q_j)\times(\text{retained signed physical coefficient}).
\]
So the exterior Möbius sign is not automatically a negative/random correction to the singular-series mode; it may be squared by the congruence geometry.

This does **not** prove that the true centered semiprime covariance contains the local-support product as a main term. It proves a theorem-design restriction: if a future prime-product asymptotic produces such a determinant-dependent arithmetic main, that main must be explicitly compensated or itself estimated in the signed outer family. One cannot simply invoke scalar `beta_K=lambda_K+beta_K^circ` centering and assume the local arithmetic spectrum has vanished.

For a fixed small Ramanujan modulus `r`, attempting to control this arithmetic main through the exterior signs leads back to short/progression sums of
\[
\mu(q_0+a_0j)e(j\xi/r),
\]
with `a0\asymp Q/K`. This is the same fixed-depth Möbius progression/BDH gate already isolated upstream: audited unconditional inputs give logarithmic-strength control, not a fixed `K` power on the strict M1 cells.

---

## 8. Finite diagnostics

`outputs/G678/determinant_separation_check.py` is diagnostic only. The current run reports:

- explicit squarefree counterexample showing `D/g` need not be coprime to the moduli: **PASS**;
- repaired determinant cofactor `D_*` on **395,237** small affine cases: **PASS**;
- `theta=1/2` excess-factor moment/tail sample over **159** squarefree `q`: maximum empirical mean `1.693792`, maximum scaled tail `(count/X)H^{1/2}=0.380659`;
- truncated local-product/Ramanujan expansion: **12/12 PASS**.

The proofs are Sections 2--4 and 7; finite computation is not evidence for the infinite estimates beyond diagnostic checking.

---

## 9. Claim classification

| Claim | G678 status |
|---|---|
| Route289 final large-separation/cross-unit/no-shared-prime packet | **hostile-certified input** |
| Route304 exact common-u/common-k selector | **hostile-certified input / independently respected** |
| `(D,b1b2)=1` | **proved_lemma, independently rederived** |
| `(D,rad(q1q2))=g` | **proved_lemma, independently rederived** |
| `(D/g,q1q2)=1` | **refuted in general** |
| exact excess factor `h_q(Delta)` and separated `D_*` | **proved_lemma** |
| `(D_*,q1q2b1b2)=1` | **proved_lemma** |
| uniform `h^\vartheta` first moment | **proved_lemma** |
| high-`h>K^eta` M1 component has fixed `K^{-\eta\vartheta}` gain | **proved component deletion** |
| low-excess survivor has determinant/modulus overlap `<=K^{eta+o(1)}` | **proved reduction** |
| local-support Ramanujan expansion | **proved exact identity** |
| exterior Möbius signs automatically cancel determinant singular-series modes | **refuted as a general inference; fixed-prime model gives PSD Gram energy** |
| Bettin--Chandee closes low-excess M1 | **no source-legal attachment found** |
| Dong--Robles--Zeindler 2026 closes low-excess M1 | **no source-legal attachment found** |
| Blomer--Pascadi 2026 closes low-excess M1 | **no source-legal attachment found** |
| full signed low-excess covariance (G678.15) has fixed `K^{-delta}` gain | **OPEN** |
| whole M1 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 10. Provenance

Project sources directly read:

- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G678.md` — `c8effe66e281f89d5ae0659fea5a3ce2433613e8410992a8e3a9755ee36f157d`.
- Route289 — `683f001cf79be543ff2f04912c63247ab7587741451c252f67404718f71ea7e0`.
- Route304 — `259ae83e07899314348ece0758307275c51669242186b0e4c7f0b03a61bf80c8`.
- Route323 candidate anatomy — `777772372cf1796b8bc797be6a48e41ee9c1207d11b44b046656f15c6288b175`.
- Route254 — `44161d08db262093e39bdc27fbdd59910abf0903a92fa84e224977eb3447e6c4`.
- G563 RESULT — `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`.
- G641 RESULT — `7acf10d1549dcf4644e5a775cd2c72dd40841138831fca9128907ecbeb352506`.
- G662 RESULT — `87c6640101bd66a72f2cf08bedb1e993a8ba0e3e1b5d351f9c05d6d050dfffc9`.
- G670 blind hostile RESULT, read only after the independent valuation repair — `41b196e257db21be32c00fab559075dfb9f136b4d581722dd38b0272c0a95be8`.

Primary sources directly read:

- Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, cached primary TeX SHA-256 `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`; Theorem 1 and Corollary 1.
- Anji Dong, Nicolas Robles, Dirk Zeindler, *Bilinear forms with Kloosterman fractions and applications*, cached source `outputs/G678/sources/drz2601/arxiv_v1.tex`, SHA-256 `834aad0a3ebcb220ed506ac4b3d34fd8227e7b24836770e547df22afb7e0e82e`; main bilinear theorems.
- Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, cached primary `literature/blomer_pascadi_2607.24311/main.tex`, SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`; balanced-length main theorem.

No theorem from these sources is promoted as a positive M1 estimate because no exact hypothesis match was established.

No Lean/lake. No push.

\[
\boxed{\textbf{M1 remains OPEN. Goldbach remains OPEN.}}
\]
