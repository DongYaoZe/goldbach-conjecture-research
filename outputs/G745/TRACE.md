# G745 TRACE — global fixed-N Goldbach architecture wildcard

Date: 2026-09-01
Durable child: `goldbach-g745-260831`
Logical session: `s_56564c11a4d05f1230fd70c7`

## 0. Protocol and infrastructure

- Read `tasks/G745.md` and `00_RESEARCH_PROTOCOL.md` before any successful durable bind.
- G745 is not STRICT BLIND. It allows maintained certified frontier material and permits unfinished sibling outputs only as provisional planning evidence. No unfinished sibling theorem was promoted in this result.
- Initial guessed bind `goldbach-g745-260901` returned `unknown child dispatch` and created no binding.
- The authoritative LWS registry was then queried and contained `goldbach-g745-260831` in QUEUED state. The logical session was bound successfully to that child.
- Hard constraints respected: fixed adversarial even `N`, no target averaging in positive claims, no Lean/lake, no push, writes only under `outputs/G745`.

## 1. Maintained frontier read

Read the latest maintained map and selected certified interfaces, especially:

- `synthesis/PARENT_ROUTE_367_wave31_full_breakthrough_frontier.md`;
- Route359 U1 Stage-A constant projection obstruction;
- Route360 U1 Stage-B anisotropic geometry;
- Route357 H4 exceptional-scale synchronization;
- Route358 M2 prescribed composite component;
- earlier global circularity maps Route049, Route052 and Route085.

The maintained frontier remains partitioned into U1/H4/M1/M2/I30 theorem walls. The wildcard objective was therefore interpreted literally: search for an exact coordinate on the original fixed-`N` Goldbach convolution that does not begin by choosing one of those packets.

## 2. Global divisor-incidence expansion

Start from the ordinary weighted Goldbach convolution

`R(N)=sum_{1<=n<N} Lambda(n)Lambda(N-n)`.

Use the exact identity

`Lambda(m)=-sum_{d|m} mu(d) log d`.

Expanding both prime detectors before any positive norm gives

`R(N)=sum_{d,e<N} mu(d)mu(e)log(d)log(e) C_N(d,e)`,

where

`C_N(d,e)=#{1<=n<N : d|n and e|(N-n)}`.

This is an exact finite identity. It retains both physical Möbius signs until the next exact algebraic step.

## 3. Common-gcd descent and sign cancellation

Let `g=(d,e)`. If `g` does not divide `N`, then `C_N(d,e)=0` by the simultaneous congruences. If `g|N`, write

`d=ga`, `e=gb`, `N=gM`, `(a,b)=1`.

On nonzero Möbius support, `d,e` are squarefree. Hence `g,a,b` are pairwise coprime and

`mu(d)mu(e)=mu(g)^2 mu(a)mu(b)=mu(a)mu(b)`.

This cancellation is exact and occurs before any absolute value; no sign is reused later.

The incidence count becomes the number of positive solutions

`a x + b y = M`.

Thus the whole fixed-`N` convolution has the exact global gcd-descent form

`R(N)=sum_{g|N, mu^2(g)=1} sum_{a,b<M,(a,b)=1,(ab,g)=1} mu(a)mu(b) log(ga)log(gb) C_M(a,b)`.

This coordinate does not use the U1/H4/M1/M2/I30 partition.

## 4. Exact finite incidence and reciprocal Fourier phase

For `(a,b)=1`, put

`T=floor((M-1)/a)`.

The positive solution count is

`C_M(a,b)=#{1<=x<=T : x == M * a^{-1} (mod b)}`.

For `b>1`, additive character orthogonality gives exactly

`C_M(a,b)=T/b + (1/b) sum_{1<=h<b} e_b(-h M \bar a) sum_{1<=x<=T} e_b(hx)`.

For `b=1` the nonzero-frequency sum is empty and `C_M(a,1)=T`.

Hence the nonzero finite-lattice modes carry the reciprocal phase

`e_b(-h M \bar a)`.

The fixed Goldbach target remains in the numerator through `M=N/g`; there is no target average. The moving endpoint `T=T(a)` is a real theorem-interface obstruction: it couples the geometric-sum coefficient back to the reciprocal variable.

## 5. Completed two-variable zero mode

For a fixed squarefree common gcd `g`, define for `Re s,Re t>1`

`F_g(s,t)=sum_{(a,b)=1,(ab,g)=1} mu(a)mu(b)/(a^s b^t)`

`= product_{p not| g} (1-p^{-s}-p^{-t})`.

Factor it as

`F_g(s,t)=zeta(s)^{-1} zeta(t)^{-1} H_g(s,t)`,

where

`H_g(s,t)=product_{p not|g} (1-p^{-s}-p^{-t})/((1-p^{-s})(1-p^{-t}))`

`           * product_{p|g} ((1-p^{-s})(1-p^{-t}))^{-1}`.

The first product is absolutely convergent in a neighborhood of `(1,1)` after the displayed zeta factors are removed. Define the completed continuous zero-mode coefficient by

`C_g = [ (log g - d/ds)(log g - d/dt) F_g(s,t) ]_{s=t=1}`.

Because each `1/zeta` has a simple zero at `1`, `F_g`, its two first partial derivatives, and every term carrying an explicit `log g` vanish at `(1,1)`. Therefore

`C_g = H_g(1,1)`.

Local evaluation:

- if `2` does not divide `g`, the `p=2` factor in the first product equals zero, so `C_g=0`;
- if `2|g`, then

`C_g = 4 C_2 product_{p|g,p>2} p/(p-2)`,

where

`C_2=product_{p>2}(1-1/(p-1)^2)`.

Thus the completed zero mode lives only on even common-gcd blocks.

## 6. Exact reconstruction of the Hardy–Littlewood singular series

Sum the completed zero modes over squarefree `g|N` with the natural continuous lattice factor `M=N/g`.

Write every contributing `g=2h` with `h` an odd squarefree divisor of `N`. Then

`(N/g) C_g = 2 N C_2 product_{p|h} 1/(p-2)`.

Summing over all such `h` factorizes:

`sum_{g|N,mu^2(g)=1} (N/g) C_g`

`=2 N C_2 product_{p|N,p>2} (1+1/(p-2))`

`=2 N C_2 product_{p|N,p>2} (p-1)/(p-2)`

`=mathfrak S(N) N`.

Therefore the ordinary binary-Goldbach Hardy–Littlewood singular series is exactly the completed continuous zero mode of this gcd-descent divisor-incidence coordinate.

Classification: proved lemma from the displayed Euler product and the simple zero of `1/zeta(s)` at `s=1` (equivalently the prime number theorem input implicit in the standard analytic continuation at 1). This does not estimate the finite remainder.

## 7. Exact finite remainder definition

Define the finite density sum

`Z(N)=sum_{g|N,mu^2(g)=1} (N/g)`

`     * sum_{a,b<N/g,(a,b)=1,(ab,g)=1} mu(a)mu(b)log(ga)log(gb)/(ab)`.

Define the lattice-boundary discrepancy

`D(N)=sum_{g|N,mu^2(g)=1} sum_{a,b<M,...} mu(a)mu(b)log(ga)log(gb)`

`     * ( C_M(a,b) - M/(ab) )`.

Then `R(N)=Z(N)+D(N)` exactly. Define the completion/truncation difference

`T_trunc(N)=Z(N)-mathfrak S(N)N`.

Consequently

`R(N)-mathfrak S(N)N = D(N)+T_trunc(N)`

is an exact identity by definition.

No bound of the required strength for `D+T_trunc` is proved in G745. The strong sufficient global target is

`D(N)+T_trunc(N)=o(N)`

uniformly for every sufficiently large even fixed `N`. A one-sided estimate keeping the total larger than `-mathfrak S(N)N` by a fixed proportion would also suffice. Proper prime powers contribute only `O(N^{1/2} log^2 N)`, so an `N`-scale positive margin yields an actual prime-prime representation.

The earlier provisional phrase `o(N/log N)` is a valid stronger target but is not necessary for raw weighted Goldbach positivity; the self-contained RESULT uses the corrected natural scale `o(N)`.

## 8. Finite diagnostics

Created `finite_gcd_incidence_check.py` and ran it on `N=30,60,100,120`.

The script checks, for every `d,e<N` in those cases:

1. the gcd/congruence incidence formula equals direct brute-force counting;
2. the double divisor expansion equals the original von-Mangoldt convolution numerically.

Output ended with `GCD_INCIDENCE_DIAGNOSTIC=PASS`.

Hashes:

- script: `5bcc96986884f4b060fc133525a45e4685998e67e085c305e4a68e962ea1afdf`;
- captured output: `ab1efdb81319969173594eceb1199ac9984918a05cbf6d53593189e2dfcde0b7`.

These checks are diagnostic only; the exact algebra above is the proof.

## 9. 2026 literature raid: Li–Liu `(1+1.9)`

A modern fixed-target theorem not present in maintained synthesis was located and audited directly from the current arXiv source.

Primary source:

Jiamin Li and Jianya Liu, *Theorem (1+1.9) on the Goldbach Conjecture*, arXiv:2606.05224v2 (2026).

Downloaded source artifacts:

- `sources/li_liu_2606.05224v2.tar.gz`, SHA-256 `f183fd810dddb5fd1ac94040b769f1d906ab16b78d7f16a68e28b7e3acd03353`;
- `sources/li_liu_src/1+1.9v2.tex`, SHA-256 `819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`;
- arXiv source metadata `00README.json`, SHA-256 `342b169fbd976760913c13048de410724e6436f7e4a0e16a11b5de54eb8204b2`.

Theorem 1.1 states unconditionally that every sufficiently large even fixed `N` has representations

`N=p+rq`, `r<=q^(9/10)`,

where `p,q` are prime and `r` is `1` or prime, with quantitative count

`D_{1,1.9}(N)>0.0004 C(N) N/log^2 N`.

The paper defines

`C(N)=C_2 product_{p|N,p>2}(p-1)/(p-2)`,

so the Goldbach singular series in G745 is `mathfrak S(N)=2C(N)`.

The unconditional proof of Theorem 1.1 specializes

`alpha=4/53`, `beta=4/33`, `gamma=3/11`, `tau=9/19-epsilon`

and ends with the stronger displayed numerical calculation

`4D_{1,1.9}(N) >= 0.00172 C(N)N/log^2 N`,

which implies the theorem's advertised `0.0004` lower bound.

The proof section for Theorem 1.1 does not assume WEH/Elliott–Halberstam; those assumptions enter the separate conditional Theorem 1.3. The current arXiv page was checked on 2026-09-01 and still lists the paper/current v2 with no withdrawal marker.

## 10. Exact semiprime geometry of `(1+1.9)`

For the non-prime branch put `m=rq`. The condition

`r<=q^(9/10)`

is exactly equivalent to

`r<=m^(9/19)` and `q>=m^(10/19)`.

Proof: `m=rq<=q^(19/10)` gives `q>=m^(10/19)` and hence `r=m/q<=m^(9/19)`; the converse reverses the same inequality.

The lower-bound proof works on `A={N-p:p<(1-epsilon)N}`, hence its positive certificate uses macroscopic complements `m>epsilon N`. On exponent scale this puts the large prime factor at least `N^(10/19+o(1))` and the small prime factor at most `N^(9/19+o(1))`.

A search of maintained synthesis found no prior integration of the `(1+1.9)` theorem. Many project routes contain the number `10/19`, but there it is the Route125/Bettin–Chandee transformed variable threshold. G745 records the numerical/geometric alignment only; it does not identify the two variables or transfer any theorem between them.

## 11. Li–Liu gate does not close Goldbach

The positive theorem counts together:

- prime complements (`r=1`), and
- allowed unbalanced semiprime complements (`r,q` both prime).

The lower bound is on their union. G745 has no certified raw upper bound showing that the semiprime subcount is less than `0.0004 C(N)N/log^2 N`, and transformed signed-component deletions elsewhere in the project are not raw support-count estimates for this Li–Liu family.

Therefore it is invalid to subtract an unrelated transformed `10/19` deletion from Theorem 1.1 and infer a prime complement.

The useful new architecture is instead conditional/theorem-target form:

> Start from the unconditional fixed-`N` `(1+1.9)` positive certificate and design a sign-preserving refinement that separates the prime branch from the unbalanced semiprime corridor `r<=m^(9/19), q>=m^(10/19)` before positivity. Any such refinement must be attached to Li–Liu's actual weighted-sieve terms, not merely to a numerically similar exponent in another coordinate.

This bypasses the *balanced* `P_2` corridor at the level of the guaranteed almost-prime representation, but does not yet break parity.

## 12. Final classification before freeze

- exact double-divisor Goldbach expansion: `proved_lemma`;
- gcd descent and cancellation of the common Möbius sign: `proved_lemma`;
- exact reciprocal Fourier formula for each finite incidence block: `proved_lemma`;
- completed zero-mode Euler product and exact singular-series reconstruction: `proved_lemma`;
- sufficient bound `D+T_trunc=o(N)`: `open theorem target`;
- Li–Liu Theorem 1.1: `literature`, primary-source audited, not re-proved in G745;
- identification of Li–Liu `10/19` with Route125 `10/19`: `not claimed`;
- Goldbach: `OPEN`.

## 13. Freeze, validation and durable completion

- Final `RESULT.md` SHA-256: `ee1abb0a7215af41124c8576755a98bce83a6623f23d921f6b6d4d0b31019371`.
- `RESULT.md` was set read-only before the sidecar was written.
- `RESULT.sha256` matches the frozen result.
- G745-authored text files passed UTF-8 read and trailing-whitespace checks.
- `git diff --check -- outputs/G745` passed; scoped status is `?? outputs/G745/` only.
- Native secret scan on `outputs/G745` returned no findings.
- No Lean/lake command was run and no push was performed.
- Durable completion command recorded `goldbach-g745-260831` as `completed` / legacy `COMPLETED` with completion ref `outputs/G745/RESULT.md#sha256=ee1abb0a7215af41124c8576755a98bce83a6623f23d921f6b6d4d0b31019371`.
