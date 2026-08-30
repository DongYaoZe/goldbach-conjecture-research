# G509 RESULT — Route205 transition collars are near-giant × near-endpoint, and a prime-sensitive Irving reproof reaches a genuine polylog collar

Date: 2026-08-31  
Durable child: `goldbach-g509-260830`  
Logical session: `s_52d203473cf685e010c33b2e`

**Classification:** `proved_lemmas / positive collar component / sharpened open theorem target`. Binary Goldbach remains **OPEN**.

## Verdict

Work on the hostile-certified Route205 / Route216 residual-free U1 off-zero packet

\[
Q=N^{1/2},\qquad P=N^\beta,\qquad \frac9{16}<\beta<\frac7{12},
\]

and put

\[
\lambda=2\beta-1,\qquad
\nu=\frac32-2\beta=\frac12-\lambda.
\]

For every fixed compact substrip of `9/16<beta<7/12`, the factorization transition collars admit a much sharper exact anatomy than the coarse Route216 warning suggests.

### Main structural lemma

Let `w=w(N)=o(1)` satisfy, for all sufficiently large `N`,

\[
3w<\min\{\nu-\lambda,\nu-2\lambda\}.
\tag{1}
\]

Absorb the harmless dyadic `O(1/log N)` scale uncertainty into `w`. Suppose a squarefree physical modulus `q~N^(1/2)` has at least one divisor with exponent strictly between `lambda` and `nu`, but **every** such divisor lies in the two endpoint collars

\[
(\lambda,\lambda+w]\cup[\nu-w,\nu).
\tag{2}
\]

Then necessarily and, conversely, sufficiently,

\[
\boxed{
q=p r,
\qquad p\text{ prime},
\qquad \lambda\le \rho:=\log_N r\le\lambda+w,
\qquad \log_Np=\frac12-\rho\in[\nu-w,\nu].
}
\tag{3}
\]

The prime `p` is unique. Thus a Route205 transition modulus is not arbitrary factorization chaos: it is exactly a **near-giant prime times an arbitrary near-`lambda` cofactor**. It may fail the strict Route216 structural giant condition `p>=N^nu`, because its prime can sit just below `N^nu`, but it is within the same transition collar.

The cofactor `r` is genuinely arbitrary at this level. In particular `r` may itself be prime. Therefore no universal second-divisor selector or smooth-number theorem can delete the complete transition family.

### New analytic gain

The anatomy (3) forces the **large Irving reciprocal variable to be prime**. Reopening the proof of Irving Lemma 3.2 instead of using its printed `N^epsilon` shorthand yields a prime-sensitive, divisor-average version with only a fixed polylogarithmic loss:

\[
\boxed{
\sum_{n\sim P} |\eta_n|
\left|
\sum_{r\sim R}\sum_{p\sim G}^{p\ {m prime}}
\gamma_{r,p}
 e_n(A\overline{rp})
\right|
\ll
(\log N)^{C_0}
\left(
\frac{P R G^{1/2}}{(\log G)^{1/2}}
+
\frac{P^{1/2}R^{5/4}G^{3/2}}{\log G}
\right)
}
\tag{4}
\]

up to the same bounded conductor factor as Route205 and fixed-power-smaller terms. Here

- `R=N^rho`, `G=N^(1/2-rho)`;
- `gamma_{r,p}` is any bounded joint one-count pair coefficient independent of the Irving modulus `n`;
- the physical primitive numerator condition is retained;
- `|eta_n|<=tau_k(n)(log N)^B` for fixed `k,B`, which includes the complete grouped asymmetric-Vaughan `B` coefficient of Route216;
- `C_0` is one fixed effective constant depending only on the finite Vaughan/smooth/tensor bookkeeping, not on `N`.

The second term is the Route205 critical branch. The prime restriction contributes a full `1/log G` there. The proof no longer pays a pointwise `tau(x)<=N^epsilon`: all fixed-order divisor factors occur inside sums over the reciprocal or modulus variables and are paid with standard divisor moments, hence by `(log N)^O(1)`.

Put

\[
\delta=\rho-\lambda>0,
\qquad
Z=N^\delta=R/N^\lambda.
\tag{5}
\]

Then the critical exponent is exactly

\[
E_2=1-\frac\delta4.
\tag{6}
\]

After restoring the Route125 logarithmic lift, the forced prime density cancels that one positive lift logarithm, and (4) gives the complete selected collar packet

\[
\boxed{
\mathcal T_{\rm collar}(\delta)
\ll
N Z^{-1/4}(\log N)^{C_0}
+N^{1-c_\beta}
}
\tag{7}
\]

for some fixed `c_beta>0` on a fixed compact beta substrip.

Therefore every transition cell satisfying

\[
\boxed{
\frac{Z^{1/4}}{(\log N)^{C_0+1}}\longrightarrow\infty
}
\tag{8}
\]

is `o(N/log N)`. In particular, with

\[
C_1=4(C_0+2),
\]

the whole subfamily

\[
\boxed{
R\ge N^\lambda(\log N)^{C_1}
}
\tag{9}
\]

inside the transition collar is deleted.

This is a **genuine polylogarithmic multiplicative collar**, much thinner than G488's proof-level `delta >> 1/loglog N` shoulder. In exponent coordinates (9) is only

\[
\delta\gg \frac{\log\log N}{\log N}.
\]

G509 does **not** reach the equality line or the innermost bounded-polylog collar. The surviving transition packet may be reduced to

\[
\boxed{
q=pr,\qquad
p=N^{\nu+O((\log\log N)/\log N)}\text{ prime},
\qquad
1\le \frac{r}{N^\lambda}\le(\log N)^{C_1},
}
\tag{10}
\]

plus the exact equality `rho=lambda`.

At equality, even the semiprime extremizer `q=p\ell` with both factors prime only supplies the two raw prime-density logarithms. They balance the Route125 lift and the `N/log N` target only at the critical `O(N/log N)` scale; they do not by themselves give the required little-oh.

No complete transition-collar theorem or Goldbach proof is claimed.

---

## 1. Exact transition-collar anatomy

Fix `beta` in a compact subset of `(9/16,7/12)`. Then

\[
0<\lambda<\frac16,
\qquad
\nu>2\lambda,
\qquad
\lambda+\nu=\frac12.
\tag{11}
\]

Assume (2). By complementing a divisor if necessary, choose

\[
d\mid q,\qquad
\log_N d=\lambda+e,\qquad 0\le e\le w.
\tag{12}
\]

Let `b=q/d`, so

\[
\log_N b=\nu-e.
\]

Take a prime `t|b` with exponent `sigma=log_N t`. Then `dt` is a divisor of `q` with exponent

\[
\lambda+e+\sigma.
\]

If

\[
w-e<\sigma<\nu-\lambda-w-e,
\]

then `dt` lies in the forbidden interior `(lambda+w,nu-w)`. Hence every prime divisor of `b` is either

\[
\sigma\le w-e
\tag{13}
\]

or

\[
\sigma\ge \nu-\lambda-w-e.
\tag{14}
\]

Let `s` be the product of all prime factors satisfying (13). If

\[
\log_N s>w-e,
\]

then first-crossing among those small factors produces a divisor `c|s` with exponent in

\[
(w-e,2(w-e)].
\]

Under (1), `dc` lies in `(lambda+w,nu-w)`, contradiction. Therefore

\[
\boxed{\log_Ns\le w-e.}
\tag{15}
\]

The remaining part of `b` has exponent at least `nu-w`, so at least one prime satisfying (14) exists. There cannot be two: two such primes would have total exponent at least

\[
2(\nu-\lambda-w-e)
>\nu-e
\]

by (1) and `nu>2lambda`. Thus there is exactly one such prime, call it `p`.

Set

\[
r=ds.
\]

Then

\[
\lambda\le\log_Nr=\lambda+e+\log_Ns\le\lambda+w,
\]

and

\[
q=pr,\qquad
\log_Np=\frac12-\log_Nr\in[\nu-w,\nu].
\]

This proves the forward direction of (3).

Conversely suppose (3). Any divisor of `q` is either `c|r` or `pc` with `c|r`.

- If `c|r` lies above `lambda`, then `c<=r<=N^(lambda+w)`, hence it is in the lower collar.
- If `pc< N^nu`, write `x=log_N c`; since `log_Np=nu-delta` with `0<=delta<=w`, one has `x<delta`, so `pc` lies in `[nu-w,nu)`.
- All remaining divisors lie outside `(lambda,nu)`.

Thus (3) is also sufficient. This exact converse is useful: the inner structure of `r` is unrestricted.

### Relation to Route216

Route216 correctly warned that transition moduli need not possess a strict structural giant `p>=N^nu`. G509 refines rather than contradicts that statement:

\[
p=N^{\nu-\delta+o(1)},\qquad 0\le\delta\le w.
\]

So the giant prime is forced, but it may sit immediately below the strict structural threshold.

---

## 2. Prime-sensitive logarithmic reproof of Irving Lemma 3.2

Irving's primary proof was read directly from the cached source `outputs/G483/sources/irving1301.6372.txt`, Lemma 3.2, pp. 6--9.

The printed theorem inserts `x^epsilon` at three places relevant here:

1. the incomplete Kloosterman estimate (Lemma 2.1), through standard divisor/phi bounds;
2. the estimate of `sum_h (h,n)` through `tau(n)`;
3. the final removal of coefficient support coprime to the fixed numerator.

For the primitive Route205 transition packet the third source disappears: both physical reciprocal factors divide the primitive physical modulus, so they are already coprime to the material numerator before Irving is invoked.

The remaining two sources can be treated without a pointwise divisor bound.

### 2.1 The large reciprocal variable is prime

By (3), Irving's large `m` variable is an actual prime `p~G`. Thus

\[
\#\{p\sim G\}\ll \frac G{\log G}.
\tag{16}
\]

After fixing the small reciprocal variable `r` and applying Cauchy as in Irving, the diagonal `p_1=p_2` is reduced by one prime density. More importantly, the square-root Kloosterman term is summed over a pair of primes, so its pair count is reduced by `(log G)^(-2)`; after the final square root this becomes the full factor

\[
(\log G)^{-1}
\]

in the critical second branch of (4).

For distinct primes `p_1,p_2`, primitivity also gives

\[
(A(p_1-p_2),r p_1p_2)=(p_1-p_2,r),
\tag{17}
\]

because neither prime divides their difference. The gcd contribution is therefore no worse in power than Irving's original term and in fact is fixed-power below the critical branch in the Route205 collar.

### 2.2 Average divisor factors are polylogarithmic

Instead of replacing every divisor factor by `N^epsilon`, retain the actual fixed-order divisor expressions produced by the proof.

For each fixed `j`,

\[
\sum_{n\le x}\tau(n)^j\ll_j x(\log x)^{C_j},
\tag{18}
\]

and similarly for `tau_k(n)^j`. Also `n/phi(n)<<loglog(3n)` uniformly. The incomplete Kloosterman completion introduces only finitely many such divisor/phi factors in the product modulus `r p_1p_2`; because the prime factors contribute bounded divisor multiplicity, the only nonconstant divisor moments are on the freely summed `r` variable and are controlled by (18).

The grouped asymmetric-Vaughan modulus coefficient satisfies, from Route216/G484,

\[
|\eta_n|\ll \tau_3(n)(\log N)^B.
\tag{19}
\]

When the Irving modulus sum is weighted by `|eta_n|`, the first Cauchy step uses

\[
\sum_{n\sim P}|\eta_n|^2
\ll P(\log N)^{C_B},
\tag{20}
\]

again only a fixed logarithmic power. The arbitrary nonseparable one-count pair mask remains bounded by one and is legal by the already hostile-certified proof-level extension of Route205.

Thus rerunning Irving's proof with (16)--(20), rather than invoking the printed epsilon statement, yields (4) for some fixed `C_0`. No `epsilon=epsilon(N)` is chosen and no nonuniform implied constant is hidden.

This is the exact point at which G509 improves G488: G488 used a **pointwise** explicit divisor bound `exp(C log N/loglog N)`, whereas the transition anatomy supplies a prime variable and the remaining fixed-order divisor losses occur inside summation variables where divisor moments cost only powers of `log N`.

---

## 3. Application to the Route205 collar

Use

\[
R=N^{\lambda+\delta},
\qquad
G=N^{\nu-\delta},
\qquad
P=N^\beta.
\]

The two Irving exponents remain

\[
E_1=\beta+\frac14+\frac{\lambda+\delta}{2},
\]

\[
E_2=\frac\beta2+\frac34-\frac{\lambda+\delta}{4}
=1-\frac\delta4.
\tag{21}
\]

At `delta=0`, the first exponent is

\[
E_1=2\beta-\frac14<1
\]

with a fixed margin on every compact strict beta substrip. Hence all extra lower-order pieces of the prime-sensitive reproof can be absorbed into a fixed-power error. Only (21)'s second term matters near the lower line.

Since `log G~log N`, the prime factor in (4) contributes one full negative logarithm. Route125's lifted coefficient contributes one positive logarithm. These cancel at the power/log ledger, giving (7).

To beat `N/log N`, (8) is necessary for this proof architecture. This proves the positive polylog collar (9).

### What remains

For this method the unresolved collar is

\[
0\le\delta\lesssim C_1\frac{\log\log N}{\log N},
\]

or equivalently

\[
1\le Z\lesssim(\log N)^{C_1}.
\]

The exact equality `delta=0` is still critical.

---

## 4. Why the other requested mechanisms do not close the inner collar

### 4.1 Route214-style joint Fourier

Try to regard `r` as the Route214 cofactor, the grouped Type-III product `n~N^beta` as the varying modulus, and the forced near-giant `p~N^(nu-delta)` as the prime variable. The joint-product character identity itself is legal.

But the most direct Irving prime theorem would see transformed modulus scale

\[
N^{\beta+\rho}
\]

and prime length

\[
N^{1/2-\rho}.
\]

Irving Theorem 1.1 requires the prime length to be at least the `2/3` power of the modulus. At the transition line `rho=lambda`, the exponent margin is

\[
\nu-\frac23(\beta+\lambda)
=\frac{13}{6}-4\beta<0
\tag{22}
\]

throughout `beta>9/16`. Thus the direct Route214/Irving-prime attachment is not even source-legal on the collar.

Re-Vaughaning the short prime and applying Lemma 3.2 does not produce a new joint saving; it returns the same reciprocal Type-II criticality while adding the cofactor-character bookkeeping. No collar improvement was found from this orientation.

### 4.2 Tensor CRT

G489's full tensor-CRT source entropy requires

\[
\rho<\rho_{\rm ent}(\beta)=\frac{4\beta-1}{10}
\]

with strict margin. But

\[
\boxed{
\lambda-\rho_{\rm ent}
=\frac{16\beta-9}{10}>0
}
\tag{23}
\]

for every fixed `beta>9/16`. Transition collars have `rho=lambda+o(1)`, so they sit a fixed positive power **above** the entropy boundary. Full tensor CRT cannot reach them.

A partial tensor split requires a suitable divisor of `r`; the exact anatomy allows `r` to be prime, so this is only a component theorem, not a uniform collar mechanism.

### 4.3 Second divisor selectors

The converse part of (3) is decisive. Once

\[
q=pr,\qquad \lambda\le\log_Nr\le\lambda+w,
\]

**every internal divisor structure of `r` is compatible with the transition condition**. Taking `r` prime gives an explicit hostile family with no second nontrivial divisor to select. Therefore a second-selector theorem cannot be a whole-collar argument.

### 4.4 Smooth-number anatomy

Likewise no smoothness is forced: `r` may be prime. Standard smooth-number bounds can delete very smooth subfamilies, but that does not change the complete transition packet. Smoothness is useful only after an additional partition, not as a structural consequence of Route205 failure.

---

## 5. Equality-line hostile extremizer and exact next theorem target

At exact equality

\[
\rho=\lambda,
\qquad
q=pr,
\qquad
p\asymp N^\nu\text{ prime},
\qquad
r\asymp N^\lambda\text{ arbitrary squarefree}.
\tag{24}
\]

The prime-sensitive Irving reproof gives one density logarithm in the critical branch. Route125 spends that logarithm in its lift, leaving an `N`-scale estimate before the final `N/log N` target.

Even restrict further to the semiprime extremizer

\[
r=\ell\text{ prime}.
\]

Then the two prime families can contribute two density logarithms. After the Route125 lift this naturally lands at the borderline

\[
O(N/\log N),
\]

not a little-oh. Thus equality cannot be closed by merely counting forced primes.

A clean sufficient new theorem for the innermost collar is any **post-restoration** estimate of the form

\[
\boxed{
\mathcal T_{\rm inner}(Z)
\ll
\frac{N Z^{-1/4}}{(\log N)^{1+\eta}}
}
\tag{25}
\]

for some fixed `eta>0`, uniformly for

\[
1\le Z\le(\log N)^{C_1}.
\]

At equality `Z=1`, (25) is already `o(N/log N)`.

Before the Route125 lift, this is equivalently a prime-sensitive critical Irving branch with **one additional negative logarithm beyond the forced giant-prime density**, after paying all fixed divisor/Vaughan/tensor logarithms. A signed reciprocal Möbius theorem in the arbitrary cofactor `r`, a centered prime×cofactor dispersion theorem, or a genuinely epsilon-free/log-saving Irving refinement would suffice.

This is substantially weaker than a new fixed-power theorem: after G509, only a logarithmic gain is missing on the true transition core.

---

## 6. Exact comparison with G488

G488 proved that the printed Irving statement cannot be used with `epsilon=epsilon(N)` and, after replacing every divisor loss by a pointwise explicit bound, obtained only the coarse shoulder

\[
\delta\gg \frac1{\log\log N}.
\]

G509 does not contradict that result. It uses two pieces of new information absent from the G488 black-box collar audit:

1. exact collar anatomy forces the complementary large factor to be prime;
2. the remaining divisor factors are retained **inside their actual averaging variables**, permitting fixed-order divisor moments instead of a worst-case pointwise divisor bound.

This converts the analytic overhead from

\[
\exp(C\log N/\log\log N)
\]

to

\[
(\log N)^{C_0},
\]

and therefore moves the certified shoulder from exponent-distance `1/loglog N` down to a genuine polylogarithmic multiplicative distance `log^{C_1}N` from equality.

Equality itself is unchanged and remains live.

---

## 7. Reproducibility checks

Exact rational checks were run for representative strict beta values and verified

\[
\nu>2\lambda,
\qquad
\lambda-\rho_{\rm ent}=\frac{16\beta-9}{10}>0,
\qquad
\nu-\frac23(\beta+\lambda)=\frac{13}{6}-4\beta<0.
\]

A random finite exponent-composition search at `beta=23/40`, collar width `w=1/100`, found 390 transition configurations among 20,000 random compositions and no counterexample to the near-giant-prime anatomy (3). This finite search is only a sanity check; the proof is the first-crossing argument in Section 1.

An attempted exhaustive composition enumeration was abandoned after the local 67-second tool timeout; it produced no project files and is not used as evidence.

---

## Final classification

| Statement | G509 verdict |
|---|---|
| exact transition-collar anatomy (3) | **PROVED LEMMA** |
| transition moduli may lack strict `p>=N^nu` giant | **YES; but a unique near-giant prime is forced** |
| arbitrary internal cofactor `r` allowed | **PROVED by converse** |
| second divisor selector uniformly closes collar | **NO; prime `r` extremizer** |
| smooth-number anatomy uniformly closes collar | **NO; prime `r` extremizer** |
| full G489 tensor CRT reaches `rho=lambda+o(1)` | **NO; fixed entropy gap (23)** |
| direct Route214/Irving-prime orientation is source-legal | **NO; fails (22)** |
| prime-sensitive proof-level Irving with polylog overhead | **PROVED REFINEMENT from primary proof + divisor moments** |
| genuine polylog multiplicative collar deletion | **YES, criterion (8)/(9)** |
| exact equality `rho=lambda` | **OPEN / CRITICAL** |
| innermost bounded-polylog collar | **OPEN** |
| weakest next input | **one further post-restoration logarithmic saving, e.g. (25)** |
| Goldbach conjecture | **OPEN** |

## Provenance

Project sources read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G509.md`;
- `synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`;
- `synthesis/PARENT_ROUTE_216_integrated_residual_free_U1_after_Route205.md`;
- `synthesis/PARENT_ROUTE_213_main_giant_prime_tiny_residual_deficit_map.md`;
- `synthesis/PARENT_ROUTE_214_candidate_I30_joint_fourier_extension.md`;
- `outputs/G488/RESULT.md`;
- `outputs/G489/RESULT.md`;
- `outputs/G501/RESULT.md`;
- `outputs/G484/RESULT.md`.

Primary source independently inspected:

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, especially Lemmas 2.1 and 3.2 and the proof on pp. 6--9; cached primary text `outputs/G483/sources/irving1301.6372.txt`, SHA-256 `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.

No Lean/lake command was used. No push was performed.
