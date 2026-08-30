# G376 TRACE — adversarial integrator / exact H5 coverage map after positive components

Date: 2026-08-30  
Durable child: `goldbach-g376-260830`  
Logical session: `s_fa1040cbb48bfb89d42d1003`

## 0. Operational trace and scope

G376 was started as a fresh Local Shell logical session in Goal mode. The task had already been pre-registered in LWS as a queued task, but its `worker_protocol_tasks` / `child_dispatches` lineage had not yet been attached. The first normal

```text
python -m lws child-bind-session goldbach-g376-260830 --session-id s_fa1040cbb48bfb89d42d1003
```

therefore failed with `unknown child dispatch`.

The same pre-registration defect was visible on an immediately preceding child and had been repaired there without browser replay. G376 followed that durable-bookkeeping pattern only: the missing protocol lineage was bootstrapped to parent/root `goldbach-main-260828`, a missing dispatch contract was attached with explicit repair provenance, and **no browser window was opened, no prompt was replayed, and no spawn/send state was manufactured**. The normal `child-bind-session` command then succeeded.

All mathematical writes are confined to `outputs/G376`. No Lean/lake command and no push command was used. The task is an integrator, not an independent duplicate; the cited child outputs were therefore legal inputs. One cited input, G340, had no frozen `RESULT.md` at audit time, only `TRACE.md` plus a checker. G376 does not silently promote that trace as a completed child result; instead it independently rechecks the exact G340 identities/interfaces it uses.

## 1. Source provenance

Project/task inputs, SHA-256:

- `00_RESEARCH_PROTOCOL.md` — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G376.md` — `88e789f30a6e6347f128a71402d3697f5873984b25531119c4c56066e0bb6fa7`
- Route135 — `024cd34b8d0c0bffa2161c9d5b1d18cc1ae04ae22444fe38c212a4cfdd38c153`
- Route138 — `0afd56e22095f2274d68b44d7d546e59d872fb3376be4a3f341b595a2bea5b7c`
- Route139 — `096eeb94449089adec2ffc89ea3d6bb668ac3173b875e4a4b8cfd05fef0d9284`
- Route142 — `0b5046d487566198056e9e4f948a5f3be1ba3037f5c94ae55fe8d0f838283fbb`
- Route143 — `4732dd05fd1855bc1ede46a6a1ed5a10a8a992f1318a6e3b10fa56e6c453835b`
- Route146 — `4eb7db6d5bc2797a7943b3e6583c537f444c19fe9b583ce12bc1b755c3242853`
- G323 RESULT — `fa90e7b6ee1da4c926fa105d6b1def615c88118a2802cd7c676542bc54aeaafa`
- G349 RESULT — `5399072a6f6c2133e0e365eb5a26fdc675541b8c9d65c877f703c0eeafb0c3be`
- G350 RESULT — `5677588d992529d53a0b77d8d051156f69efe58bef20663d5fd4e87bb769c307`
- G355 RESULT — `49c9f46a861d126e82e53fc3d77a3f2170d41e656620af46346ee40c26dd19eb`
- G356 RESULT — `2f38c9bbc01fc58f61364855346269407b81ca0ce31e4cbbb8db5b4229e8adcc`
- G340 TRACE — `4550560f08be95e2ba0ef737997f7b791606743480484268e0be751417f6d3c2`

Primary theorem sources independently read:

- Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, cached `Uniform.tex` — `e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`.
  - Definition 1 / `eq:SiegelWalfisz` was checked with its extra arbitrary coprimality parameter.
  - Proposition 5.3 / `prpstn:Zhang` was checked with
    \[
    Q_1^7Q_2^{12}<x^{4-10\varepsilon},\qquad
    x^{2\delta+\varepsilon}Q_1<N_{\rm seq}<x^{1-\varepsilon}/Q_1.
    \]
- Bettin–Chandee cached source — `2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`; theorem `thm:boundTri` checked directly from the compressed source.
- Baker, *Kloosterman sums with prime variable*, local primary text — `a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`. Theorem 2 was checked as
  \[
  \sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
  \ll (Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
  \quad Q^{1/2}\le x\le2Q.
  \]
- Fouvry–Shparlinski, *On a ternary quadratic form over primes*, local primary text — `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`. Theorem 3.3 was checked as
  \[
  \sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
  \ll (Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon,
  \quad 1\le x\le Q^{3/2},
  \]
  with composite moduli allowed.
- Lee–Leong, explicit Mertens bounds, cached PDF — `5c4a5e5286ee01333824808c9829c535042c0ee3e01eb8ea663027ad3285c4e6`. The primary statement gives Korobov–Vinogradov-strength decay, much stronger than the arbitrary-log smooth Möbius cancellation required in G323.A/Route142.

The withdrawn Dong–Robles–Zeindler v1 was not used.

## 2. Common H5 coordinate and the complete BC base cell

Route125/135 works with the lifted box

\[
\mathcal S=-\sum_{ab+mf=N}\mu(a)\kappa(m)
 \frac{\log b\,\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu,
\]

and dyadic exponents

\[
A=N^\alpha,\qquad M=N^\beta,\qquad MF\asymp N.
\]

Route135 is the priority cell: whenever

\[
E_{BC,1}=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20}<1,
\]
\[
E_{BC,2}=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta)<1
\]

with fixed margin, the **whole box**, all gcd layers, zero mode and nonzero modes are solved. In the H5 exterior `beta>=alpha`, these become

\[
\beta<\frac{17-14\alpha}{19},\qquad
\beta<1-\frac78\alpha.
\]

At `alpha=1/2` the first inequality binds at

\[
\boxed{\beta=10/19},
\]

while the second exponent there is `293/304<1`.

No later anatomy is allowed to reopen a Route135 box.

## 3. Hostile audit of Route142: reduced principal really is negligible

G349 hostile-certifies the normalization/tensor step: after extracting one external logarithm, each Mellin mode has

\[
\beta_m=\kappa(m)(m/M)^{it_m}w_m(m/M),
\qquad
\alpha_f=(f/F)^{it_f}w_f(f/F),
\]

with no fixed-target arithmetic coefficient left on `m` or `f`. For a reduced modulus `(a,N)=1`, the principal term factors exactly:

\[
P_a=\frac1{\phi(a)}K_a(M,t_m)F_a(F,t_f).
\]

The only nontrivial factor is

\[
K_a=\sum_{(m,a)=1}(\mu*\mu)(m)W_t(m).
\]

Open `kappa=mu*mu` and smoothly split the hyperbola into `u<=v` and `v<u`. In each half the long Möbius variable has length at least `c sqrt(M)`. On the Route138 region `M` is a fixed positive power of `N`, so the long variable is far above the G323.A threshold. G323.A, ultimately supported by the independently checked Mertens input, yields arbitrary-log cancellation uniformly in squarefree `a`; the short factor costs only a harmonic logarithm. Thus

\[
K_a\ll_J M(\log N)^{-J},
\quad |F_a|\ll F,
\]

and

\[
P_a\ll_J\frac{MF}{\phi(a)}(\log N)^{-J}.
\]

Summing **any** reduced squarefree modulus subfamily on `a~A` costs only a polylogarithm through `sum 1/phi(a)`. Mellin/tensor/dyadic families are likewise polylogarithmic after requesting spare powers.

No complete-box zero-mode cancellation is used sectorwise. Hence the Route142 principal statement survives the requested hostile integration.

**Consequence:** Route138's hostile-certified centered discrepancy plus this direct principal estimate gives a **complete deletion of the selected reduced Maynard-factorable anatomy**, not merely its discrepancy.

At `alpha=1/2`, the exact fixed-source-margin Maynard range is

\[
2/5+3\varepsilon<\beta<3/5-3\varepsilon.
\]

Therefore the H5 portion `10/19<beta<3/5` of that reduced factorable anatomy is solved with fixed margins. Its open-limit width beyond the BC wall is

\[
\boxed{3/5-10/19=7/95}.
\]

## 4. Correct Baker term ledger

On reduced support `(a,N)=1`, the additive equation forces `(a,m)=1`: any common divisor of `a,m` divides `N`. Thus the reduced H5 branch has `g=1` and effective un-descended modulus scale `Q=A`; there is no hidden gcd-power family.

After Route139's exact squarepart/prime peel, in the primitive squarefree layer let

\[
p\asymp N^\tau,\qquad r\asymp N^\rho,
\qquad \rho=\beta-\tau.
\]

Restoring the residual `r` family after Baker gives

\[
E_{B,1}=\frac{11}{10}\alpha+\beta-\frac15\tau,
\qquad
E_{B,2}=\alpha+\beta-\frac1{12}\tau.
\]

So a primitive Baker term is solved when, with fixed margins,

\[
\frac\alpha2<\tau<\alpha,
\]
\[
\tau>5\beta+\frac{11}{2}\alpha-5,
\qquad
\tau>12(\alpha+\beta-1),
\]

and the actual post-descent theorem modulus/numerator satisfies Baker's hypotheses. Positive gcd/squarepart/descent powers improve the exponent once the source range remains legal; if descent destroys the source range, the term must be reassigned rather than declared solved.

At `alpha=1/2`, define

\[
T_B(\beta)=\max\left(5\beta-\frac94,\ 12\beta-6\right).
\]

The corrected Baker component is

\[
\boxed{1/4<\tau<1/2,\qquad \tau>T_B(\beta)}.
\]

Exact checkpoints:

- at `beta=10/19`, `T_B=29/76`;
- the two threshold lines cross at `beta=15/28`, `tau=3/7`;
- at `beta=13/24`, the second threshold reaches `tau=1/2`, so the strict Baker component disappears.

This is a **term component**, not a whole prime-window or whole H5 box.

## 5. Hostile audit of Route143 / G355 giant peel

Fouvry–Shparlinski Theorem 3.3 matches the upper/giant reciprocal-prime term exactly after the Route139 normalization. Restoring `r,v` gives

\[
E_{FS,1}=\frac{13}{10}(\alpha-\delta)+\frac35\tau+\nu+\rho,
\]
\[
E_{FS,2}=\frac{13}{12}(\alpha-\delta)+\frac56\tau+\nu+\rho.
\]

For `P>=Q=A/g`, the physical relation implies

\[
E_{FS,1}\le \beta+\frac9{10}\alpha-\frac{19}{10}\delta-\eta-\nu,
\]
\[
E_{FS,2}\le \beta+\frac{11}{12}\alpha-\frac{23}{12}\delta-\eta-\nu.
\]

Thus the primitive squarefree layer is worst. The sufficient root condition is

\[
\boxed{\beta+\frac{11}{12}\alpha<1}.
\]

The nonprimitive phase audit also survives. If `D=(K_q,q)`, descend to `q'=q/D`; `D` divides a polynomially bounded fixed-target numerator, so the number of possible `D` is `N^{o(1)}`. If `P<=(Q')^{3/2}`, Theorem 3.3 applies and `D` improves the powers. If `P>(Q')^{3/2}`, then `Q'<P^{2/3}` and a direct short-modulus-family sum gives the fallback exponent

\[
E_{bad}\le\frac53\beta,
\]

which is safely `<1` throughout the root region below `13/24`.

Hence G376 independently certifies the exact Route143 **upper/giant peeled-prime component**.

At `alpha=1/2` it is solved for

\[
\boxed{\beta<13/24}
\]

with fixed margin, and the new component interval past the complete BC wall has width

\[
\boxed{13/24-10/19=7/456}.
\]

At the endpoint the two primitive exponents are `119/120` and `1`, so no endpoint logarithmic claim is made.

## 6. G340 iterative lift: usable good terms, unavoidable bad remainder

At audit time `outputs/G340/RESULT.md` did not exist. The trace gives the exact identity, independently rechecked here,

\[
\kappa(m)=-\frac2{\log m}\sum_{rs=m}c_3(r)\log s,
\qquad c_3=\mu*\mu*\mu.
\]

On a dyadic split

\[
r\asymp N^\eta,\quad s\asymp N^\sigma,
\quad \eta+\sigma=\beta,
\]

put `t=sf`, so the new SW length exponent is `gamma=1-eta`. The elementary progression count for the smooth `s` factor proves Maynard's full SW condition whenever `sigma` has a fixed positive lower bound. Maynard Proposition 5.3 then gives the exact good residual band

\[
\boxed{
\frac{12\alpha-4}{5}+3\varepsilon
<\eta<
\frac{14-22\alpha}{5}-3\varepsilon,
}
\]

nonempty for `alpha<9/17`. At `alpha=1/2`,

\[
\boxed{2/5+3\varepsilon<\eta<3/5-3\varepsilon}.
\]

The principal term of one such reduced good split is also directly small: after tensor separation it contains a coprime `c_3` sum. Opening `c_3=mu*mu*mu` and partitioning the three-dimensional hyperbola ensures one Möbius factor has length at least `c R^{1/3}`, a fixed power in the good band; G323.A gives arbitrary-log cancellation and the two shorter factors cost only harmonic logarithms. Thus each **selected G340 good split term** on a legal reduced factorable modulus anatomy is solved in G376.

But this is not a whole G340 route. The exact bad remainder is real. For prime `m=p`, the only nonzero split in the logarithmic identity is `(r,s)=(1,p)`, so `eta=0`, outside every good band. Therefore no good-cell selection makes the remaining coefficient negligible automatically.

Also, G340 and Route139 are two alternative exact expansions of the same `kappa` coefficient. Their positive cells cannot be naively unioned as if they were disjoint subsets of the original sum. The final map below assigns them by **priority**: a modulus branch reserved for the iterative lift is expanded only in G340 coordinates; the remaining reduced branch is expanded only in Route139 coordinates.

## 7. G356 all-small core and the no-strip certificate

If every prime of the squarefree Route139 core satisfies

\[
P^+(u)<Q^{1/2},
\]

then the complete logarithmic prime peel exactly recombines to `kappa(u)`. There is no small-tail saving. In the primitive layer `Q=A`, `u~M>A`, every such core has a canonical balanced factorization

\[
u=de,
\qquad u^{1/3}\le d,e\le u^{2/3},
\qquad (d,e)=1,
\]

but even the fantasy separated orthogonality bound gives only

\[
A^{3/2}M^{1/2}N^{o(1)},
\]

requiring

\[
3\alpha+\beta<2.
\]

At `alpha=1/2` this is `beta<1/2`, hence misses all H5. Exact endpoint sizes are `N^{77/76+o(1)}` at `beta=10/19` and `N^{49/48+o(1)}` at `beta=13/24`.

G350 independently supplies a theorem-scale reduced nonfactorable modulus family arbitrarily close above the BC wall. For example, on squarefree `a~N^{1/2}`, write `a=pc` with `p=P^+(a)`. A compact cofactor band

\[
0<\sigma<\beta-1/2-\eta_0
\]

gives moduli with no divisor in the first-lift Maynard window

\[
N^{\beta-1/2+\eta_0}<r<N^{1/10-\eta_0}.
\]

A semiprime subfamily has fixed sign `mu(a)=+1`, cardinality `asymp N^{1/2}/log N`, and theorem-scale progression/principal mass. This is a non-negligible anatomy statement, not a signed lower bound for the full H5 correlation.

The intersection

\[
\boxed{
\{\text{reduced Maynard-nonfactorable }a\}
\cap
\{\text{primitive all-small }u\}
}
\]

therefore remains open for every fixed `beta` just above `10/19`. It is nonempty at the exponent level: for `beta<3/4` one may take a squarefree `u` with three prime factors of size about `N^{beta/3}`, all below `A^{1/2}=N^{1/4}`.

This proves the requested negative integration statement:

> There is currently **no fixed delta>0** for which every H5 cell with `alpha=1/2` and `10/19<beta<10/19+delta` is solved by the union of the audited positive mechanisms.

The nonreduced `(a,N)>1` exterior and the G340 bad remainder provide additional blockers, but the reduced nonfactorable × all-small intersection alone is enough.

## 8. Strongest narrow next target

The structurally broad all-small target in G356 is deep. The analytically closest open collar to a proved component is instead the lower-prime boundary immediately below Baker.

At `alpha=1/2`, `beta=10/19`, the corrected Baker frontier is

\[
\tau=29/76,
\qquad
\rho=\beta-\tau=11/76.
\]

If one applies Fouvry–Shparlinski only to the prime and restores the residual `kappa(r)` absolutely, Route146 gives

\[
E_1=\beta+\frac{13}{20}-\frac25\tau,
\qquad
E_2=\beta+\frac{13}{24}-\frac16\tau.
\]

At this frontier,

\[
E_1=389/380,
\qquad
E_2=229/228.
\]

A joint prime × signed-`kappa(r)` theorem that saves `R^{-theta}` therefore needs only

\[
\boxed{\theta>9/55}
\]

at the limiting wall/frontier, with a fixed epsilon margin in an actual dyadic collar. This is substantially weaker than square-root cancellation in `r` and is the strongest narrow current theorem interface for immediate H5 progress.

## 9. Exact checker

`coverage_check.py` records the rational exponent boundaries, widths, Baker transition, Route146 required gains, the G340 witness, and a concrete exponent-level nonfactorable/all-small no-strip witness. Its output is stored in `coverage_check.txt`.

Computational checks are guardrails only; all infinite-range classifications above remain literature/proof statements as explicitly labeled.

Goldbach remains **OPEN**.
