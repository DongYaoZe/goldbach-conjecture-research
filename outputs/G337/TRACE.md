# G337 TRACE — current Route125/H1 prime lift

Date: 2026-08-30  
Durable child: `goldbach-g337-260830`  
Logical session: `s_b87ba57ddff1b1362d1876b4`  
Workspace: `D:\Documents\董耀择\dyz电子资料\2.1数学\5数论\Goldbach conjecture`

## 0. Task discipline

Task packet: `tasks/G337.md`.

The task explicitly asks for the exact identity
\[
\mu(y)=-(\log y)^{-1}\sum_{rt=y}\mu(r)\Lambda(t)
\]
on the **current** Route125/H1 large-M exterior, and explicitly forbids falling back to the older rough least-prime packet. It also requires every prime-AP main term to be retained and computed.

G337 is not marked as an independent duplicate, so no sibling-result embargo applies. Sibling/project results were used only as navigation/audit context; external theorem interfaces used in the final argument were independently checked against primary source files.

A fresh Goal-mode logical session was started and bound by

`$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g337-260830 --session-id s_b87ba57ddff1b1362d1876b4`.

No Lean or lake command was run. No push was performed. All G337 workspace writes are under `outputs/G337/`.

## 1. Current project state read independently

Project protocol:

- `00_RESEARCH_PROTOCOL.md`
- SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`

Task packet:

- `tasks/G337.md`
- SHA-256 `3D4C9676B60EEEF6CF9C7076698CA879FDBF291181E287F6810112347FBCA0BB`

Current parent/synthesis files read:

- Route125 — `PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`, SHA `353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085`
- Route133 — `PARENT_ROUTE_133_joint_gd_zero_mode_optimization_candidate.md`, SHA `E86A75FAD9D495EE74453F137BEF8CE6A4180D103946740AF49718312DF7754D`
- Route135 — `PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`, SHA `024CD34B8D0C0BFFA2161C9D5B1D18CC1AE04AE22444FE38C212A4CFDD38C153`
- Route136 — `PARENT_ROUTE_136_wave3_live_obstruction_map.md`, SHA `0579F15EA07F8C6AF1BA8FA8795E763C97BA0D95D02F37F04F6FFFAF19A501C`
- Route138 — `PARENT_ROUTE_138_prePoisson_Maynard_loglift_factorable_H5_candidate.md`, SHA `500F1C78AFE7E50B626CF43364F5996CAC2C0DA1D51BDCA1CAB81542D2D91842`

What matters from these files:

1. Route135 has already hostile-certified the Route125 Poisson zero mode. G337 must not reopen it.
2. At `A~sqrt(N)`, Route125's Bettin--Chandee off-zero region ends at the `M=N^(10/19+o(1))` wall.
3. Route136 explicitly lists the `mu*Lambda` prime lift, with the prime-AP main retained, as a live H5 direction.
4. Route138 found a factorable Maynard discrepancy mechanism for the `kappa=mu*mu` lift but correctly refused complete deletion because its partial AP principal term was not recombined. This is the main bookkeeping guardrail G337 must respect.

Supporting project audits read as context included G303/G304/G305 and the old G126 packet. G126 was used only to make sure the old rough least-prime problem was not silently substituted for the current H1 packet.

Internal proved input used in the final proof:

- `outputs/G323/RESULT.md`, SHA `FA90E7B6EE1DA4C926FA105D6B1DEF615C88118A2802CD7C676542BC54AEAFA`
- Lemma G323.A: for squarefree multiplier `q<=N`, smooth dyadic length `X>=exp(C(loglog N)^2)`,
  \[
  \sum_r\frac{\mu(qr)}rV(r/X)\ll_J(\log N)^{-J}.
  \]
  G323 proves this internally, including the uniform Euler-factor/Rankin bookkeeping. G337 uses it as an already proved project lemma, not as a new zero-mode assumption.

## 2. Primary external sources independently checked

### 2.1 Maynard 2006.08250

Primary source tar:

`literature/maynard_2006.08250_source.tar`

SHA-256:

`C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`

Primary PDF independently opened:

`outputs/G347/sources/maynard_2006.08250.pdf`

SHA-256:

`561508E19CD9B56A8CBB68BE5C238B213F58AA3973DBEC3EB201B7834AD56F4C`

This is James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*.

PDF p.3 contains both theorem statements used/audited.

**Theorem 1.1 (weak error).** For `Q1<=x^(1/10-3delta)/(log x)^C` and `Q2<=x^(4/10+4delta)(log x)^C`,
\[
\sum_{q_1\sim Q_1}\sum_{q_2\sim Q_2}\sup_{(a,q_1q_2)=1}
\left|\pi(x;q_1q_2,a)-\frac{\pi(x)}{\phi(q_1q_2)}\right|
\ll_C \delta\pi(x)+\frac{x(\log\log x)^2}{(\log x)^2}.
\]
The paper itself emphasizes that this only wins an `O(delta)` factor over trivial.

**Theorem 1.2 (Almost uniform equidistribution).** For fixed `0<delta<1/1000`, `A>0`, `Q1Q2Q3=x^(1/2+delta)`,
\[
x^{40\delta}<Q_2<x^{1/20-7\delta},
\]
\[
\frac{x^{1/10+12\delta}}{Q_2}<Q_3<\frac{x^{1/10-4\delta}}{Q_2^{3/5}},
\]
one has
\[
\sum_{q_1\le Q_1}\sum_{q_2\le Q_2}
\sup_{(b,q_1q_2)=1}
\sum_{q_3\le Q_3}
\sup_{\substack{(a,q_1q_2q_3)=1\\a\equiv b\ (q_1q_2)}}
\left|\pi(x;q_1q_2q_3,a)-\frac{\pi(x)}{\phi(q_1q_2q_3)}\right|
\ll_{A,\delta}x(\log x)^{-A}.
\]

The decisive interface point is stated immediately after the theorem in the primary paper: the full residue may vary with `q3`, but its residue modulo `q1q2` must not depend on `q3`.

Maynard's introduction also explains why older BFI large-modulus theorems do not directly solve G337: those earlier spectral results constrain the residue to one fixed small integer across moduli, whereas G337 has a moving fixed-target residue `n inverse(s) mod q`.

### 2.2 Baker 2012

Primary PDF:

`outputs/G206/sources/baker_2012_prime_kloosterman.pdf`

SHA-256:

`2B1B0690E08489B077BB632FEF2D6EA777EBE6684DC02EFE5D6AF9E67127CBDA`

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), Theorem 2, printed p.352 / PDF p.2:
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll(Q^{11/10}x^{4/5}+Qx^{11/12})Q^\epsilon,
\]
for
\[
Q^{1/2}\le x\le2Q.
\]
G337's prime variable has length `T~N/R` while the reduced modulus is `q~sqrt(N)/g`; in the new small-R sector `T>>q`, violating the theorem's upper range. Baker is therefore not a direct continuation.

### 2.3 Yang 2608.13299

Primary PDF:

`outputs/G304/sources/2608.13299.pdf`

SHA-256:

`3CED0559AA31273EF56F105B8C7BAB5359AB6D47B395B0AB64169208AF6D4BF5`

Primary TeX independently inspected:

`outputs/G304/sources/arxiv_2608.13299/recent2.tex`

SHA-256:

`9BB792063F09F3537455C657E1D8BBDF909D3B1DAC479ECD71BE6ACD09B5C86A`

Zhiyuan Yang, *Convolution-type Bombieri-Vinogradov theorem with well-factorable Weights, and its applications*, Theorems 1.1--1.2, PDF pp.3--4.

The theorem-facing modulus coefficient is a well-factorable weight. The AP residue in the displayed convolution theorem is fixed theorem data, not the arbitrary moving family `n inverse(s) mod q` with coefficient `mu(q)`. Thus Yang does not cover the whole G337 complement. It remains relevant only as motivation for future selected-anatomy decompositions.

The task-banned withdrawn DRZ v1 preprint is not used.

## 3. Exact algebra: no old least-prime packet

The current H1 residual before choosing the `kappa=mu*mu` lift has the smooth affine form
\[
\sum_{ab+y=N}\mu(a)\mu(y)\log b\,W.
\]
Applying only
\[
\mu(y)=-(\log y)^{-1}\sum_{rt=y}\mu(r)\Lambda(t)
\]
gives
\[
-\sum_{ab+rt=N}\mu(a)\mu(r)\Lambda(t)\frac{\log b}{\log(rt)}W.
\]
This has no least-prime condition and no extra rough selector.

The checker `prime_lift_maynard_check.py` verifies `mu*Lambda=-mu log` on `2<=n<=500` with maximum numerical error `8.881784197001252e-16`.

## 4. gcd reduction

On nonzero Möbius support let
\[
g=(a,r),\quad a=gq,\quad r=gs.
\]
Squarefreeness implies
\[
(g,q)=(g,s)=(q,s)=1.
\]
A solution forces `g|N`; write `n=N/g`. Then
\[
qb+st=n.
\]
Also
\[
\mu(a)\mu(r)=\mu(gq)\mu(gs)=\mu(q)\mu(s)
\]
because `mu(g)^2=1`. The checker verifies this reduction on finite squarefree examples.

For prime `t`,
\[
t\equiv n\bar s\pmod q.
\]
If `(n,q)>1`, then any common prime divisor of `n,q` divides `t`; hence `t|q`. In the G337 small-R range `t~T>>q`, impossible. The prime theorem is therefore applied only on automatically primitive classes.

## 5. Why Maynard Theorem 1.2 matches exactly

Fix `g,s` and a squarefree reduced modulus with selected factorization
\[
q=q_1q_2q_3.
\]
The G337 prime residue is
\[
c=n\bar s\pmod q.
\]
Modulo `q1q2`,
\[
c\equiv n\bar s\pmod{q_1q_2},
\]
which depends on `n,s,q1,q2` but **not on q3**. Therefore it lies in exactly the residue array permitted by Maynard Theorem 1.2.

No averaging over the target `N` occurs. `N` is fixed before the theorem is applied and appears only through an allowed primitive residue class.

A modulus may admit several factor triples. For the selected anatomy, choose one canonical triple. Because Maynard estimates the positive sum of absolute AP discrepancies over all triples, the selected error sum is bounded by the full theorem sum. No multiplicity or cancellation assumption is introduced.

## 6. Weighted prime AP and exact main

For fixed `(g,q,s)` define a smooth prime weight
\[
F(x)=\frac{\log((n-sx)/q)}{\log(gsx)}W(gq,(n-sx)/q,gs,x).
\]
On a central box, `F` and its normalized derivatives cost only powers of `log N`.

Write
\[
E_q(x,c)=\pi(x;q,c)-\frac{\pi(x)}{\phi(q)}.
\]
Stieltjes partial summation gives
\[
\sum_{p\equiv c(q)}(\log p)F(p)
=\frac1{\phi(q)}\int F(x)dx
+\left[\log x F(x)E_q(x,c)\right]
-\int (\log x F(x))'E_q(x,c)dx.
\]
Maynard's theorem can be used uniformly for `x` in a fixed comparable interval around `T`; taking spare logarithms absorbs the one logarithm from `log x F` and all smooth partition derivatives. Thus, for fixed `g,s`, the complete selected modulus discrepancy is
\[
\ll_K T(\log N)^{-K}.
\]

Restoring `s~R/g` gives
\[
(R/g)T(\log N)^{-K}\asymp (N/g)(\log N)^{-K}.
\]
Summing squarefree `g|N` uses
\[
\sum_{g|N}^{sf}1/g=\prod_{p|N}(1+1/p)\ll\log\log N.
\]
Hence the AP error is arbitrary-logarithmically small.

## 7. Main-term computation — the central G337 step

The prime-AP principal term is retained:
\[
-\sum_s\mu(s)\sum_q\frac{\mu(q)}{\phi(q)}\int F_{g,q,s}(x)dx.
\]
Set
\[
u=sx/n.
\]
Then
\[
x=nu/s,\quad dx=(n/s)du,\quad b=n(1-u)/q,
\]
and crucially
\[
gsx=Nu,
\qquad
\log(rt)=\log(Nu).
\]
The full main becomes
\[
-\frac Ng\int
\sum_q\frac{\mu(q)}{\phi(q)}
\sum_s\frac{\mu(s)}s1_{(s,gq)=1}V_{g,q,u}(s/(R/g))du.
\]
The anatomy indicator depends on `q`, not on `s`; it therefore does not destroy the long `s` Möbius sum.

For `g<sqrt R`, the `s` length satisfies
\[
R/g\ge\sqrt R.
\]
Choose the lower R threshold so that this length exceeds the `E_J=exp(C_J(loglog N)^2)` threshold in G323.A. Since `gq` is squarefree,
\[
\mu(gqs)=\mu(gq)\mu(s)1_{(s,gq)=1},
\]
so the inner harmonic sum is `O_J((log N)^-J)` uniformly in `q,g,u`.

The remaining positive q mass is only polylogarithmic because
\[
1/\phi(q)\ll (\log\log N)/q,
\]
and q is dyadic. Thus the **main itself** is arbitrary-log small. No AP main is deleted by fiat.

## 8. Large gcd restoration without a divisor-count trap

For `g>=sqrt R`, estimate the original packet. For each `(s,t)`, the equation
\[
qb=n-st
\]
has at most `tau(n-st)` factor pairs. One gcd layer is therefore `<<(N/g)(log N)^O(1)`.

A crude `tau(N)/sqrt R` would be unacceptable at the subpower R scale. Instead, with `eta=1/(4loglog N)`,
\[
\sum_{g|N,g\ge\sqrt R}^{sf}\frac1g
\le R^{-\eta/2}\prod_{p|N}(1+p^{-1+\eta})
\ll R^{-1/(8\log\log N)}(\log\log N)^{O(1)}.
\]
For `log R>=C_J(loglog N)^2`, this is `O_J((log N)^-J)`. Thus all large gcd layers are negligible without an `N^{o(1)}` divisor-family leak.

## 9. Lambda prime powers

For `t=p^k`, `k>=2`, no prime theorem is used. There are `O(T^(1/2)log T)` such `t` in a dyadic range. For fixed `g,s,t`, the same factor-pair bound gives `N^{o(1)}` possible `(q,b)`. Therefore
\[
\ll R T^{1/2}N^{o(1)}=N^{1/2}R^{1/2}N^{o(1)}.
\]
In the entire new scale range this is power-negligible relative to `N/log N`.

## 10. Exponent ledger

At `A~N^(1/2)`, write `R=N^rho`, `T=N^(1-rho)`. The Maynard total level is
\[
T^{1/2+\delta_0}.
\]
The worst gcd layer for the scale condition is `g=1`, so require
\[
N^{1/2}\le N^{(1-\rho)(1/2+\delta_0)}.
\]
Equivalently
\[
\rho\le\frac{2\delta_0}{1+2\delta_0}.
\]
With fixed strict margins throughout, the endpoint is strict.

At the formal theorem supremum `delta=1/1000`,
\[
\frac{2\delta}{1+2\delta}=\frac1{501}.
\]
Since Theorem 1.2 requires `delta<1/1000`, G337 claims only
\[
\rho<1/501.
\]

The exact checker also verifies the limiting parameter-window arithmetic:

- `Q2` exponent interval `(1/25,43/1000)`;
- midpoint `83/2000`;
- associated `Q3` exponent interval `(141/2000,711/10000)`.

These are only consistency checks at the formal endpoint; the proof uses fixed interior theorem parameters.

## 11. Why Maynard Theorem 1.1 does not fill the anatomy gap

The weak theorem has error
\[
\delta\pi(T)+T(\log\log T)^2/(\log T)^2.
\]
After `Lambda` partial summation and the outer `s` restoration:

- the first term becomes order `delta N/g`;
- the second becomes order `N(\log\log N)^2/(g\log N)`.

For a fixed polynomial modulus extension, `delta` cannot tend to zero enough; even the second term is larger than the closure target by a `(loglog N)^2` factor. Thus Theorem 1.1 is not a hidden full-complement solution.

## 12. First remaining obstruction

The selected positive sector needs all of:

1. a reduced modulus factorization compatible with Maynard Theorem 1.2;
2. enough `s` length to cancel the principal term;
3. reduced modulus below the theorem's total level relative to `T`.

Failure modes are therefore concrete:

- **nonfactorable q:** no matching uniform-residue theorem identified;
- **R>=N^(1/501+...)**: beyond the available Maynard level at `A~sqrt N`;
- **very short R**: the selected factorable AP main lacks a long signed `mu(s)/s` variable; `r=1` is the sharp witness.

Baker fails the prime/modulus geometry. Yang changes the modulus coefficient/residue interface. Older BFI fixed-residue results miss the moving class. No Kloosterman theorem checked here repairs these interfaces before the sign/main-term issue.

Thus the next target is not “bound the AP error better” in isolation. It is a uniform-residue prime-AP theorem for the complement **with its main term kept**, or a different exact regrouping whose main has a certified signed cancellation.

## 13. Relation to current Route125/Route138

This is a pre-Poisson decomposition of the same H1 residual. It does not alter Route135's hostile-certified Poisson zero-mode result.

It also does not turn the Route125 BC coordinate `M` into `R`. The `mu*Lambda` lift uses a different exact factorization of the second Möbius variable. Therefore the new band is properly described as a **prime-factor anatomy sector** of the current H1 exterior, not as an improved BC `beta` inequality.

The mechanism is nevertheless genuinely new relative to Route138: Route138's factorable discrepancy main was left unresolved, while G337 shows that the alternative prime lift carries a separate long `mu(s)/s` sign that cancels the AP principal term on the certified band.

## 14. Finite/exact checker

Created and executed:

`outputs/G337/prime_lift_maynard_check.py`

Observed output:

```text
mu*Lambda max numerical error: 8.881784197001252e-16
Maynard delta supremum: 1/1000
limiting rho supremum: 1/501 0.001996007984031936
interior delta0, rho0: 1/2000 1/1001 0.000999000999000999
limiting Q2 exponent window: 1/25 43/1000
midpoint Q2 exponent: 83/2000
corresponding Q3 exponent window: 141/2000 711/10000
all exact algebra/scale checks passed
```

Checker SHA-256 at creation: `E33562EF1975080836D1BBE2FF85A0AB2B86C6DBC1C0E4F1A3897CD8E5092C49`.

## 15. Claim status

- Exact prime lift: proved algebraically and finite-checked.
- Exact gcd/sign reduction: proved algebraically and finite-checked.
- Maynard residue-interface match: proved from the primary Theorem 1.2 statement.
- AP discrepancy estimate: literature-dependent proved step on the selected factorable anatomy.
- AP principal cancellation: proved from exact change of variables plus internal proved Lemma G323.A.
- `rho<1/501` sector: candidate positive lemma; should receive independent hostile duplicate before parent promotion.
- Nonfactorable complement / larger R / very short R: open.
- Goldbach conjecture: OPEN.

## 16. Freeze/completion ledger

After the final content check, `RESULT.md` was marked read-only and frozen. It is not edited after this point.

- frozen `RESULT.md` SHA-256: `0C07222B0BBDA305B6EBD9766358DD63DA5C6384F6AA018F2DCEC8289A6F9BCD`
- `RESULT.md` read-only flag after freeze: `True`
- checker SHA-256: `E33562EF1975080836D1BBE2FF85A0AB2B86C6DBC1C0E4F1A3897CD8E5092C49`

Durable LWS completion is performed with completion reference

`sha256:0c07222b0bbda305b6ebd9766358dd63da5c6384f6aa018f2dcec8289a6f9bcd`.

The durable completion command returned:

```text
child_task_id: goldbach-g337-260830
durable_task_status: completed
completion_ref: sha256:0c07222b0bbda305b6ebd9766358dd63da5c6384f6aa018f2dcec8289a6f9bcd
generation: 0
protocol_revision: 1
legacy_task_state: COMPLETED
```

No unresolved child-spawn fence existed (`child-spawn-status` returned an empty list), so no browser reconciliation or replay was required. Only TRACE was updated after RESULT freeze.
