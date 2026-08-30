# G136 TRACE — hostile duplicate of the least-prime Stieltjes strategy

Date: 2026-08-29  
Durable child: `goldbach-g136-260829`  
Logical session: `s_38af610dfbfb8fabfb93e1a5`  
Session run: `r_9a355273c11a9f23c2dcf981`

## 0. Scope and constraints

Task: independently attack the G135 least-prime/log-moment idea at `alpha=N^(1/3)`. The specific question is whether the negative semiprime coefficient `S(N)-log p` can be handled legally by representing `log p` as a Stieltjes integral of **nonnegative cumulative P2 counts**, thereby using Chen/Wu/Runbo without multiplying a one-sided inequality by a sign-changing weight.

Hard constraints obeyed:

- started a new durable Local Shell logical session and Goal plan;
- bound `goldbach-g136-260829` to that new session;
- only project files created by G136 are under `outputs/G136/`;
- no Lean/lake invocation;
- no push;
- no shared synthesis file edited;
- sibling G135's **task statement** was read only to reconstruct the proposal; no G135 result/conclusion was used.

## 1. Durable session startup

Created logical session:

- session id: `s_38af610dfbfb8fabfb93e1a5`;
- active run: `r_9a355273c11a9f23c2dcf981`.

Started a five-step Goal plan: bind, read, analyze, write, finalize.

Required binding command run from

`D:\Documents\tools\localshell-web-supervisor`:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g136-260829 --session-id s_38af610dfbfb8fabfb93e1a5
```

It returned

```text
goldbach-g136-260829 session=s_38af610dfbfb8fabfb93e1a5
```

## 2. Governing protocol and task packet

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G136.md`;
- `tasks/G135.md` only for the exact statement of the sibling strategy being duplicated.

The G136 packet explicitly asks for hostile checks of:

- least-prime uniqueness;
- double counting;
- sign changes;
- moving-cutoff uniformity;
- local singular-factor mismatch;
- constants versus Route010;
- weakest corrected theorem and any nontrivial working range.

## 3. Parent route chain read

Read in full:

- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`;
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`;
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`;
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`;
- `synthesis/PARENT_ROUTE_071_convex_cutoff_smoothing_semiprime_no_go.md`.

For exact reserve/configuration normalization also read:

- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`;
- `synthesis/PARENT_ROUTE_009_li_wu_semiprime_weights.md`.

The parent identities accepted only after the cited hostile audits are:

\[
C_{N,\alpha}(m)
=W_{\rm high,\alpha}(m)+\mathfrak S(N)\mu(m)+o(1)
\]

on primitive squarefree fixed-power bulk, and at `alpha=N^(1/3)`

\[
C_{N,\alpha}(pq)=\mathfrak S(N)-\log p+o(1)
\]

for `p<q`, `p<=alpha<q`.

Route010 supplies the counterexample reserve

\[
\mathcal E_\triangle(N;\alpha)
\le -(e^\gamma-o(1))\frac N{\log N}.
\]

## 4. Required hostile audits read

Read in full:

- `outputs/G118/RESULT.md`;
- `outputs/G122/RESULT.md`;
- `outputs/G123/RESULT.md`;
- `outputs/G128/RESULT.md`;
- `outputs/G131/RESULT.md`.

Also inspected `outputs/G128/TRACE.md` only to recover exact primary-source provenance/hashes before independently searching the cached primary text.

Important prior warnings that were independently re-used rather than blindly imported:

- G118: small/distributable moduli do not imply a factor-restricted physical packet is small; sign-definite order-`N` subpackets can occur.
- G122/G128: Chen/Wu switching is one-sided and endpoint lower-beta-sieve has `f(s)=0`.
- G123: minimal nonrough semiprime survivor exists at `alpha=N^(1/3)`.
- G131: least-prime outer Möbius coefficient can be SW/Buchstab-structured while still failing the joint additive-product theorem interface.

## 5. Primary sources inspected directly

### 5.1 Wu 2008

Cached files:

- `outputs/G128/wu_0709.3764.pdf`;
- `outputs/G128/wu_0709.3764.txt`.

PDF SHA-256 recorded by G128 and re-used for provenance:

`6715A00765161E566DF6CF12A8155474E9BCB07A3B2F198395A8334E35A42392`.

Source: Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), arXiv:0709.3764.

Direct text inspection:

- Lemma 2.2 around extracted line 170;
- equation (2.3);
- around line 219 the source explicitly states that an `S4` term is **dropped by non-negativity**;
- subsequent Buchstab equalities and one-sided comparisons leading to the final `Upsilon` certificate.

Conclusion: Wu's final coefficient pattern is a one-sided combinatorial inequality, not a least-prime-indexed arithmetic-function identity.

### 5.2 Matomaki--Zuniga Alterman 2025

Cached files:

- `outputs/G128/matomaki_zuniga_2405.19063.pdf`;
- `outputs/G128/matomaki_zuniga_2405.19063.txt`.

PDF SHA-256:

`D647614DF18640E77156C0B2C89CCE15024EE4DB30AEAD5B205D565D05F47E12`.

Source: Kaisa Matomaki and Sebastian Zuniga Alterman, *Weighted sieves with switching*, arXiv:2405.19063 / Math. Proc. Camb. Phil. Soc. 179 (2025).

Direct text inspection around extracted lines 306--389:

- defines `W(n)`;
- says the contribution with `W(n)<0` is estimated trivially;
- defines `W^+(n)=max(W(n),0)`;
- defines the switched quantity with `|mu(n)| W^+(n)`;
- factors the smallest prime and applies the upper linear sieve.

Also inspected their recalled linear-sieve functions, including `f(s)=0` for `s<=2`.

Conclusion: switching deliberately moves to a nonnegative observable. It does not preserve the Route006 Möbius/smooth-core sign.

### 5.3 Runbo Li 2026

Cached files:

- `outputs/G128/runbo_li_chen_2026.pdf`;
- `outputs/G128/runbo_li_chen_2026.txt`.

PDF SHA-256:

`1C0B3B34E42F55F6DDE4612DEF89316BF11C9555EEFEAC1A27827E12D3292E15`.

Source: Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), 39--61.

Direct text inspection:

- Theorem 1.1: `D_{1,2}(N)>=1.9728 C(N)N/log^2N`;
- Theorem 1.2: a more general fixed-`a,b` almost-prime representation theorem; checked that it does **not** directly become the required `N=p_small*q+n_prime` least-prime slice by setting its parameters;
- maximum stated Goldbach distribution level `19101/32000`;
- Lemma 3.1 derived from Wu Lemma 2.2 at `kappa_1=1/11.49`, `kappa_2=1/6.18`;
- equations around `S11`: exact Chen switch followed by one-sided upper estimate (`S11<=1.30656 C(N)N/log^2N`);
- Harman monotone enlargement for later terms;
- final `4D_{1,2}>=7.8912 C(N)N/log^2N`, hence `1.9728`.

Conclusion: the headline record theorem is a strong total nonnegative `P2` lower bound, but not a uniform cumulative least-prime theorem.

## 6. Independent semiprime geometry check

Fix `alpha=N^(1/3)` and a distinct-prime semiprime `m=pq`, `p<q`.

- If `p,q>alpha`, then `W_high=0`, `mu=+1`, coefficient `+S`.
- If `p<=alpha<q`, low divisors are `1,p`, so `W_high=-log p`, coefficient `S-log p`.
- If `p,q<=alpha`, then `m<=alpha^2=N^(2/3)`, a power-small complement range.

Thus on the main-scale nonrough semiprime packet the least prime is automatically unique and lies below `alpha`, while the other prime lies above `alpha`.

No hidden least-prime ambiguity survives on the clean squarefree main-scale packet.

## 7. Double-counting check against Wu extracted factors

The exact Wu semiprime profile from the source-compatible Route009 reconstruction was checked against the residual-cofactor semantics.

For `A_d`, `d` is extracted and only the residual is sifted. Individual `Upsilon_3,Upsilon_4` terms count admissible extracted factors; on a semiprime, more than one factor may satisfy an extracted range. Hence `Upsilon_i` is not literally the cumulative distribution of `P^-(pq)`.

This is the exact double-counting trap the Stieltjes approach must avoid.

Safe definition used in RESULT: every atom is indexed by `p=P^-(pq)` exactly once.

## 8. Exact Stieltjes derivation

Define the nonnegative least-prime measure

\[
d\nu_N(p)=\sum_{n+pq=N}(\log n)\delta_p
\]

with the primitive squarefree main-scale selectors and `p=P^-(pq)<=alpha<q`.

Then

\[
A_N(y)=\nu_N([2,y]),
\qquad
B_N(y)=\nu_N([y,\alpha]).
\]

The moment is

\[
M_2=\int\log t\,dA_N(t).
\]

Two exact formulas were derived:

\[
M_2=(\log\alpha)A_N(\alpha)-\int_2^\alpha A_N(t)\frac{dt}{t},
\]

and

\[
M_2=(\log2)A_N(\alpha)+\int_2^\alpha B_N(t)\frac{dt}{t}.
\]

The second follows directly from `log p=log2+int_2^p dt/t` and Tonelli for a nonnegative discrete measure.

For `z0=e^S`, the negative part satisfies

\[
\sum (\log n)(\log p-S)_+
=\int_{z0}^\alpha B_N(t)\frac{dt}{t}.
\]

No one-sided sieve inequality has been multiplied by a negative scalar in these identities.

A finite endpoint sanity check with atoms at `p=2,5,11,23` and arbitrary positive masses evaluated both formulas directly. Numerical differences from the direct moment were `3.6e-15` and `-3.6e-15`, confirming the lower-end atom and integration-by-parts convention.

## 9. Sign threshold

Used standard uniform bound

\[
S(N)\ll\log\log(3N).
\]

Therefore

\[
e^{S(N)}=N^{o(1)}.
\]

On the even-primorial Route010 extremizers,

\[
S(N)\sim e^\gamma\log\log N
\]

so

\[
e^{S(N)}=(\log N)^{e^\gamma+o(1)}.
\]

Thus `p<=e^S` is an automatically nonnegative, genuinely nontrivial, but only subpower/polylogarithmic range. Any fixed `u>0` eventually satisfies `N^u>e^S`, so `S-log p` is negative there.

## 10. Legal conversion of Runbo total count to Lambda weight

On a hypothetical Goldbach counterexample, `D_{1,2}` contains no prime-complement branch. Removed from Runbo's total count:

1. square complements `r^2`: `O(sqrt N)`;
2. all complements `m<=N^(2/3)`: at most `N^(2/3)`;
3. nonprimitive `gcd(m,N)>1`: if `n=N-m` is prime then any common prime divides `n`, so `n|N`, only `O(omega(N))` cases;
4. small prime `n<=N/log^4N`: at most `N/log^4N` cases;
5. standard fixed proper-prime-power/squarefree bookkeeping.

These are `o(C(N)N/log^2N)` because `C(N)` has a positive absolute lower bound.

On the surviving set,

\[
\log n=\log N+O(\log\log N)=(1+o(1))\log N.
\]

Thus Runbo yields

\[
T_2(N)\ge(1.9728-o(1))C(N)\frac N{\log N}.
\]

Using `S=2C`,

\[
S T_2(N)\ge(0.9864-o(1))S^2\frac N{\log N}.
\]

This use is sign-legal because the multiplier `S` is positive and independent of the least-prime cell.

## 11. Exact first blind interval

Parameters computed/checked:

```text
kappa1 = 0.08703220191470844
kappa2 = 0.16181229773462785
g      = 0.2389033942558747
```

For main-scale semiprimes with smaller-factor exponent `u`, the exact Wu configuration profile is

```text
0      for 0<u<kappa1
1      for kappa1<=u<kappa2
2      for kappa2<=u<g
3      for g<=u<1/3
4      for 1/3<=u<=1/2
```

Take any compact `0<u0<u1<kappa1`. Then `p=N^{u+o(1)}` is nonrough and

\[
S-\log p=-(u+o(1))\log N<0,
\]

while the Chen certificate weight is exactly zero.

This is the first exact failure of the hoped-for published cumulative control.

## 12. Moving-cutoff direction audit

The Stieltjes formulas reveal two different information requirements.

Lower-tail form:

\[
M_2=(\log\alpha)A(\alpha)-\int A(t)dt/t.
\]

To upper-bound `M_2`, one needs an upper endpoint bound plus **lower** cumulative bounds `A(t)` that match it coherently.

Upper-tail form:

\[
M_2=(\log2)A(\alpha)+\int B(t)dt/t.
\]

To upper-bound `M_2`, one needs **upper** least-prime tails `B(t)` uniformly over every moving threshold.

Runbo's final theorem gives a lower bound for the total `P2` count. Wu/Runbo fixed switched pieces do not state a family `B(t)<=U(t)` for arbitrary `t`. Rerunning their proof with a moving threshold and proving uniform constants/errors would itself be new work.

Therefore partial summation is not the missing argument; uniform moving-cutoff distribution is.

## 13. Lower linear sieve endpoint check

At `z=N^(1/3)` and distribution exponent `theta`,

\[
s=3\theta.
\]

Computed:

```text
BV theta=1/2          -> s=1.5
Runbo theta=19101/32000 -> s=1.79071875
```

Matomaki--Zuniga's recalled linear-sieve function has

```text
f(s)=0 for s<=2.
```

So both lower mains vanish exactly. Required ordinary threshold is `theta>2/3`.

## 14. Local singular-factor check

For fixed primitive `p`, residual linear forms are

\[
q,\quad N-pq.
\]

The exact local factor relative to the ordinary Goldbach singular series is

\[
S_p(N)=S(N)\frac{p-1}{p-2}
\]

for odd `p\nmid N`.

If `p|N`, `N-pq` is divisible by `p`, so prime output is confined to a degeneration and must not enter the primitive main.

For a fixed-power blind band `p>=N^{u0}`,

\[
(p-1)/(p-2)=1+O(N^{-u0}),
\]

so this local correction cannot rescue the zero-certificate obstruction. For the small/subpower part of the Stieltjes integral it must be kept explicitly.

## 15. Constant calculations

A short Python calculation (not used as an infinite proof) recorded:

```text
kappa1 = 0.08703220191470844
kappa2 = 0.16181229773462785
g = 0.2389033942558747
blind derivative heuristic constant on C(N)N scale = 0.18210933890491685
blind derivative heuristic constant on S(N)N scale = 0.09105466945245842
full 0<u<1/3 derivative heuristic on C(N)N scale = 0.8109302162163288
full 0<u<1/3 derivative heuristic on S(N)N scale = 0.4054651081081644
Runbo positive centered coefficient = 0.9864 * S(N)^2 N/log N
e^gamma = 1.781072417990198
```

The heuristic constants come from the standard main-scale prime-pair kernel and are labelled heuristic in RESULT. They are used only to diagnose scale, never as a proof.

The rigorous method-envelope comparison from G122/G128 is that one multiplicative dyadic negative `p` shell costs `O(SN/logN)` by a standard two-linear-form upper sieve after restoring both logarithmic weights; a fixed exponent interval contains `Theta(log N)` such shells, giving `O(SN)`. On primorial Route010 targets the gap relative to `N/logN` is unbounded.

## 16. Corrected theorem derived

Semiprime packet identity:

\[
P_2(N)=S T_2(N)-M_2(N)+o(N/logN).
\]

The exact weakest semiprime scalar condition is

\[
M_2(N)-S T_2(N)
\le (e^\gamma-\delta)N/logN.
\]

If one inserts only Runbo's current lower bound for `T_2`, a convenient stronger sufficient theorem is

\[
M_2(N)
\le
\left(0.9864S^2+e^\gamma-\delta\right)N/logN.
\]

Equivalent cumulative form of this stronger sufficient condition:

\[
(\log2)A_N(\alpha)
+\int_2^\alpha B_N(t)dt/t
\le
\left(0.9864S^2+e^\gamma-\delta\right)N/logN.
\]

This is not proved by existing sources and is heuristically likely too strong if the semiprime layer is isolated.

The parent-complete theorem remains a signed coupled endpoint inequality for all `P0/P1/P2` rough-residual/smooth-core branches, as in G128's `(SCB)` target. Stieltjes least-prime tails can be part of such a theorem but cannot replace cross-Omega cancellation.

## 17. Final hostile classification

- Stieltjes representation: **proved exact**.
- Least-prime uniqueness on clean squarefree semiprimes: **proved exact**.
- Hidden double counting if `Upsilon` extracted factors are used as least-prime atoms: **confirmed**.
- Runbo total positive semiprime dividend on a counterexample: **legal literature-dependent consequence**.
- Published uniform moving least-prime cumulative bound: **not found in cited sources**.
- First fixed-power negative band `0<u<1/11.49`: **exactly Wu/Runbo-certificate blind**.
- Ordinary lower beta sieve at endpoint: **zero main**, even at Runbo maximum stated level.
- Local singular-factor mismatch: **real bookkeeping requirement**, but **not** the source of the blind-band failure.
- Existing constants sufficient for Route010: **no**.
- Any fixed-power negative `p` interval closed by cited cumulative machinery: **none established**.
- Nonnegative `p<=e^S` range: **legal and nontrivial but subpower**.
- Full Goldbach closure from a semiprime-only theorem: **false; higher-Omega cells survive**.
- Goldbach conjecture: **open**.

## 18. Finalization record

`RESULT.md`, `TRACE.md`, and `RESULT.sha256` were written under `outputs/G136/`.

Frozen `RESULT.md` SHA-256:

```text
4573196d12e07a1a33f4769054ab55e505940ea8c2500ba1060dccfd6bc242ba
```

The first `child-complete` attempt was blocked because the pre-existing browser spawn record `spawn_327e5697a48c4573` was in `RECONCILE_REQUIRED`. No prompt was replayed. A read-only project-window audit identified an exact later Goldbach-project conversation, which was adopted as worker `worker_e3fb54041b70`. Because the original spawn HWND had disappeared after the ambiguous send, the spawn was made terminal from that exact adopted-conversation evidence through the LWS Registry transition permitted from `RECONCILE_REQUIRED -> COMPLETED`; the browser send/open operation was not repeated.

The completion command was then rerun with the same frozen hash:

```powershell
$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g136-260829 --completion-ref sha256:4573196d12e07a1a33f4769054ab55e505940ea8c2500ba1060dccfd6bc242ba --json
```

It returned:

```text
durable_task_status = completed
legacy_task_state = COMPLETED
generation = 1
protocol_revision = 4
```

No Lean/lake command was used. No push was performed.
