# G233 TRACE — hostile audit of Routes108/109

Date: 2026-08-30  
Durable child: `goldbach-g233-260830`  
Logical session: `s_3588fc30574dc7978a3c1a28`  
Active run: `r_952ea52533d566a6b52ae2c7`

## T00 — protocol, Goal session, and isolation

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G233.md` before substantive work.
Started a NEW Local Shell MCP durable logical session in Goal mode:

` s_3588fc30574dc7978a3c1a28 `

and bound it from the LWS repository with

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g233-260830 --session-id s_3588fc30574dc7978a3c1a28
```

which returned

```text
goldbach-g233-260830 session=s_3588fc30574dc7978a3c1a28
```

All persistent Goldbach-workspace writes are confined to `outputs/G233/`.
No Lean/lake/lean command was run. No git push was performed. No destructive workspace operation was used.

## T01 — sources read independently

Task-cited routes read in full:

- `synthesis/PARENT_ROUTE_082_subpower_rough_Mobius_Davenport_candidate.md`
- `synthesis/PARENT_ROUTE_102_truncated_mu_log_boundary_compression.md`
- `synthesis/PARENT_ROUTE_104_QR_sign_no_go.md`
- `synthesis/PARENT_ROUTE_105_small_radical_boundary_decomposition.md`
- `synthesis/PARENT_ROUTE_106_two_toggle_cutoff_boundary.md`
- `synthesis/PARENT_ROUTE_108_negative_support_forced_to_boundary.md`
- `synthesis/PARENT_ROUTE_109_nonboundary_Mobius_selector.md`

Parent finite checker sources read in full:

- `audit/route108_negative_support_check.py`
- `audit/route109_selector_factorization_check.py`

Task-cited prior child material read in full at RESULT+TRACE level:

- G221
- G225
- G226
- G227
- G228

Also read G153 RESULT+TRACE because Route109 imports the Route082 Fourier theorem through that adversarial certification.

For the centered singular-series size input, independently read the cached primary source

`outputs/G112/sources/mrt_hl/correlations-repaired.tex`, lines 165--169,

which gives the standard formula

`S(h)=2 Pi_2 prod_{p|h,p>2}(p-1)/(p-2)` for even `h`.

## T02 — source fingerprints

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
E3BA65563D6993D8C09B57170CA3F88ADCE6E08C18B685F36F6448189E054974  tasks/G233.md
2217BAAD4F125E9146A816C48CDA363E046691EBB2468A26F8A2936F4EE235E6  Route082
912C325A9E33186F21C328A507FD771755E53AF23EDEDA3A20FCBB2112002AAB  Route102
B43BF80DF85C8CB743950025B71BE16FD3D7D4E79F9498CA7F3A747709D00A6C  Route104
22C83C445EFA2594D70246BBB50C50A1B63D1E92D77EF16FFC6F508FDF7DD657  Route105
81C3A9C53F595003F64712D7792D07BFA390F88C3C745A328D43629E51A3C8B0  Route106
22B099742A7C088B954EBD118BE9D9ADCC34EC0B924B17411490EC03531F18F7  Route108
0E4FCADDD895ED0D49B4C2DF9FF66E07E4DE72F95A8354E16D7E677543149FE5  Route109
C3AD97B65042465D22927B4F0E30C2C44924CC1042217B1E916EFB7E277AD2E3  route108 parent checker
79830A08C71B672F2A0C64865379CAE590483B45BCB187B945C3189D92A27FA9  route109 parent checker
3406D9A798AF48C243791806597DF4896F5F37B9DC4621980F4269E60C51EEAD  G153 RESULT
F1ABA6D6E6A22CB25542EE8AD0071A7C074FF25B5748CCD926B9E509AFB42126  G221 RESULT
0B0F09A969CF7436C3BD16F530721FF850C75ED6E02441DA66C666537D052900  G225 RESULT
E4192B750BB013773331DF0E6502F305FDE1BB741DB23F522835FD3ADFA29593  G226 RESULT
0FCA9CC76547140DCFFDF2B13C3FEEA0F2BA623DAC5B511A3521CE7DA7A50A98  G227 RESULT
20FD7B15670D2FB62246E5874516B564AD26130A2CDA8F8C9E785DA2719DCB96  G228 RESULT
7EFBBBD39225B962AD0168682EFC71023C346E12F05445BF17648B39BFA8229B  cached MRT singular-series source
```

## T03 — independent derivation of nonboundary sign

Started from Route102's exact coefficient identity

`Q_R(n)=-sum_{m|n,m>1} M_R(m)Lambda(n/m)`.

Did not assume Route108's conclusion.

From the definition

`M_R(m)=sum_{d|m,d<=R}mu(d)`

and the small radical

`s_R(m)=prod_{p|m,p<=R}p`,

one has `M_R(m)=B_R(s_R(m))`. If `s_R(n)<=R`, then every divisor `m|n` has `s_R(m)|s_R(n)<=R`. The complete Möbius divisor sum gives `M_R(m)=0` for `1<s_R(m)<=R`, while `s_R(m)=1` gives `M_R(m)=1`. Therefore only rough divisors survive and

`Q_R(n)=-sum_{m|n,m>1,P^-(m)>R}Lambda(n/m)<=0`.

This proves the sign implication without finite checking.

## T04 — trichotomy with full prime powers retained

Factored `n=a u`, where `a` contains all prime powers whose base is `<=R`, with full exponents, and `u` is `R`-rough.

Under `s_R(n)<=R`:

1. `a=1`: the complete rough divisor sum gives `Q_R=Lambda(n)-log n`.
2. `a=ell^e`: if `u=1`, no rough divisor `m>1` exists, so `Q_R=0`; if `u>1`, the only rough divisor leaving a prime-power quotient is `m=u`, hence `Q_R=-log ell`.
3. `a` has at least two distinct prime bases: every rough-divisor quotient retains those two bases, so every Lambda weight is zero and `Q_R=0`.

Repeated powers are therefore structural rather than exceptional. Explicit checks later included `2^5*11`, `2^5*3^2*11`, and `11^3`.

The same proof handles nonintegral `R`, because only literal order comparisons with integer primes/divisors occur.

For integer `n<=R`, direct support gives `Q_R(n)=0`. This is separate from the centered `d=1` atom, which requires `y>R`.

## T05 — ordinary negative support

If both sides of an additive pair satisfy complete small radical `<=R`, both Q coefficients are nonpositive. Thus a negative product forces a threshold crossing on at least one side.

This is an exact support implication only. No attempt was made to infer that threshold-crossing pairs are sparse or have one sign; Route104 already forbids such a global sign inference.

## T06 — centered sign audit and singular-series bound

For an even target N, the standard product gives `S(N)>0`.

To independently obtain the size bound used by Route108, compared one N-local factor with the Euler factor of `N/phi(N)`:

`(p-1)/(p-2) = [p/(p-1)] * [1+1/(p(p-2))]`.

The product of the bracketed correction factors converges absolutely because its logarithm is `O(sum_p p^-2)`. Hence

`S(N) << prod_{p|N} p/(p-1) = N/phi(N) << loglog(3N)`.

This supplies the exact asymptotic comparison needed at `log R=(loglog(3N))^3`.

On `y>R`, `s_R(y)<=R`:

- `mu=0`: centered coefficient stays `<=0`;
- `mu=-1`: it is strictly negative for even N because `S(N)>0`;
- `mu=+1`: y is squarefree and the trichotomy applies.

For the fully rough branch, positive mu forces at least two rough primes, so `log y>2 log R`; the singular-series bound makes this branch negative for sufficiently large N. Recorded explicitly that this is asymptotic, not an exact finite identity for an arbitrary synthetic S.

For one small prime ell, positivity is exactly `log ell<S(N)`.

For at least two small primes with product `s_R(y)<=R`, Q is exactly zero and the centered coefficient is `S(N)mu(y)`. Thus `mu=+1` yields a genuine positive class. The explicit witness used in the independent checker is

`R=10`, `y=2*3*11*13`, `s_R(y)=6`, `mu(y)=+1`, `Q_R(y)=0`.

This blocks any attempted narrowing to only the one-small-prime/polylog class.

## T07 — independent selector proof and the nonsquarefree repair

Set

`nu_R=mu * indicator(s_R<=R)` pointwise,
`b_R(s)=mu(s)1_{s<=R}`,
`a_R(u)=mu(u)1_{P^-(u)>R}`.

For squarefree n, any nonzero Dirichlet-convolution term must put every small prime into s because the quotient is rough. It cannot put a large prime into s because that prime is `>R>=s`. Hence the only possible divisor is exactly `s_R(n)`; it appears iff `s_R(n)<=R`.

Found one proof-language issue in Route109: saying merely that a square factor lies on one side is not logically enough because `p^2` can split as `p*p`.

Repaired it explicitly:

- repeated small p: a nonzero mu(s) cannot absorb p^2, while leaving one p in u violates roughness;
- repeated large p: s<=R cannot contain p at all, so u retains p^2 and mu(u)=0.

Thus every convolution term is individually zero for nonsquarefree n. This proves `nu_R=b_R*a_R` exactly, including real R.

## T08 — Fourier inheritance and the moving inner endpoint

This was the principal analytic hostile check in G233.

Assume fixed constants `c0,C0>0` and

`c0 L <= log X <= C0 L`, `L=log N`.

For every `s<=R=e^{ell^3}`,

`log(X/s) >= c0 L-ell^3 >= (c0/2)L`

for sufficiently large N, since `ell^3=o(L)`. The upper bound is trivially `<=C0L`. Thus every inner endpoint `X/s` in

`sum_{s<=R}mu(s) sum_{u<=X/s} a_R(u)e(su theta)`

remains uniformly macroscopic.

G153's Route082 theorem is uniform over the real phase, so phase multiplication by s causes no loss. Applying it with spare exponent B gives

`<< X L^-B sum_{s<=R}|mu(s)|/s`

and the reciprocal mass is bounded by the ordinary harmonic sum `<=1+log R=1+ell^3`. One spare fixed power of L absorbs this.

Conclusion: the Route109 arbitrary-log Fourier inheritance is valid exactly in the macroscopic scope claimed. It cannot silently be extended to subpower X; G153 already warns against that regime.

## T09 — what the one-variable Fourier theorem does not estimate

The exact signed nonboundary correlation is

`E_nb(N)=sum_{x+y=N}Q_R(x)nu_R(y)`.

The Fourier estimate for the nu polynomial is `L^infinity` information. Combining it only with a generic `L^1<=L^2` norm for the Q polynomial loses a power of N, as in G153's analogous warning. More seriously, the one-sided dangerous centered subset uses `mu(y)=+1`, not the signed mu sequence; projecting to positive parity removes the cancellation responsible for the Fourier bound.

Thus the theorem cannot be applied after replacing the signed selector by its positive part.

G228 independently shows that a different attempt—complete a short divisor variable until BV applies—returns target-level reflected correlations (`Lambda oplus mu`) and, in the PP case, essentially the binary Goldbach asymptotic.

## T10 — inherited false narrowing kept excluded

G221's earlier centered stopping discussion stated that a last crossing prime `p_j>R` forces `j=1`. This is false: at `R=10`, `y=22=2*11`, the first prefix crossing is `2*11>10`, its last prime is 11>R, but j=2. Route106 already includes the G232 guardrail repairing this. G233 did not use the false statement anywhere.

## T11 — independent checker design

Created from scratch:

- `outputs/G233/independent_check.py`
- `outputs/G233/independent_check.txt`

The checker does not import the parent Route108/109 scripts.

Exact Q comparisons use a Counter of integer coefficients in the formal basis `{log p}`. Floating logarithms are used only after exact identity comparison, to test sign classifications.

Test grid:

- n up to 650;
- real R values `1,1.5,2,2.5,3.7,5,5.5,7.25,10,10.5,17,29.5,50.25`;
- additive negative-support pairs through N=240;
- several synthetic positive centered constants to test the exact case split independently of the asymptotic singular-series comparison;
- four finite Fourier phases across several real cutoffs and endpoints.

First independent run completed normally and printed:

```text
G233 exact coefficient audit: PASS (8450 Q checks; 8450 selector checks; 142 real-cutoff n<=R endpoints).
Ordinary negative-support implication: PASS (372801 additive pairs; 26222 negative pairs inspected).
Centered nonboundary classification: PASS (34555 cases; 5440 positive synthetic-S cases).
Finite Fourier factorization nu=b*a: PASS (48 phase/range cases).
```

It also verified numerically that `sum_{s<=R}|mu(s)|/s <= 1+log R` on sample cutoffs and displayed the shrinkage ratio `ell^3/L` for large synthetic `L`, corroborating the uniform-endpoint calculation.

Explicit repeated-power assertions passed:

- `Q_10(2^5*11)=-log 2`;
- `Q_10(2^5*3^2*11)=0`;
- `Q_10(11^3)=-2 log 11`.

The two parent checkers were rerun as corroboration and printed:

```text
route108 nonboundary trichotomy/sign checks: PASS (10610 coefficients)
route109 selector factorization checks: PASS (20000 coefficients)
```

A combined wrapper that then reran the longer independent checker hit the outer 60-second tool timeout only after all three scripts had already printed their complete PASS output; the independent checker had separately completed normally on its original run.

Computations are diagnostics, not proofs of the infinite statements.

## T12 — final hostile classification

Survives exactly:

1. nonboundary Q sign;
2. exact three-way Q anatomy;
3. ordinary negative support -> boundary on at least one side;
4. centered case split for even N;
5. selector convolution;
6. macroscopic arbitrary-log Fourier inheritance with harmonic loss.

Repairs/qualifications:

1. nonsquarefree selector proof must use cutoff+roughness, not only a generic square-factor sentence;
2. fully rough centered negativity is sufficiently-large-N;
3. strict centered negativity for mu=-1 uses the positive even-N singular series;
4. Fourier uniformity requires a uniformly macroscopic X range;
5. multi-small complete-radical positive centered exceptions remain and cannot be discarded;
6. positive-parity projection cannot inherit signed Möbius Fourier cancellation by fiat.

Remaining theorem target:

A fixed-N, sign-preserving estimate for the threshold-crossing boundary and the centered complete-radical exception, strong enough at the `N/log N` scale and performed before destructive absolute values/parity projection.

No current cited theorem supplies it. Goldbach remains OPEN.

## T13 — pre-freeze file state

At this point the task-owned files are:

- `outputs/G233/RESULT.md`
- `outputs/G233/TRACE.md`
- `outputs/G233/independent_check.py`
- `outputs/G233/independent_check.txt`

The final RESULT hash, scoped diff/status checks, and durable child-completion record are appended below after `RESULT.md` is frozen.

## T14 — frozen RESULT hash and scoped verification

`RESULT.md` was frozen before hashing. Final SHA-256:

```text
11A8B184E20FDAAFD755B1AC36D26995638420840818D1AD7220F4370E9253AC
```

Final independent checker rerun: PASS.

UTF-8 validation over all four task-owned files: PASS, with zero U+FFFD replacement characters.

Scoped git status:

```text
?? outputs/G233/
```

Task-owned artifacts at freeze time:

- `RESULT.md` — 18431 bytes
- `TRACE.md` — trace file (this section appended after RESULT freeze)
- `independent_check.py` — 9216 bytes
- `independent_check.txt` — 1116 bytes

`RESULT.md` was not modified after the hash above was computed. No Lean/lake command was run. No push was performed.

## T15 — durable spawn reconciliation and child completion

The first official `child-complete` call was blocked by a stale write-ahead child-spawn record:

```text
spawn_84c461d4f4a44d24  state=WINDOW_BOUND
```

No prompt was replayed.

`lws inspect goldbach-g233-260830 --uia --json` read the already-bound Chrome HWND/PID and observed the exact existing project conversation:

```text
https://chatgpt.com/g/g-p-6a91643683808191ae3825afc8f1d7b4-goldbach-conjecture/c/6a933557-86ec-83e8-8281-befc71ca74bb
```

The existing conversation was adopted as worker `worker_e979456a41e5` using `child-adopt`; this action did not send any message.

The current LWS `child-spawn-reconcile` implementation attempted the disallowed direct transition `WINDOW_BOUND -> COMPLETED` and raised `invalid child spawn transition`. Inspection of the public Registry transition table showed that the legal recovery path is

```text
WINDOW_BOUND -> RECONCILE_REQUIRED -> COMPLETED.
```

Using only `Registry.update_child_spawn_attempt`, the stale attempt was advanced along that allowed path, attaching the exact already-observed conversation/worker and provenance metadata

```text
prompt_replayed=false
reconcile_source=lws-inspect-uia-existing-conversation
reconciled_existing_conversation=true
```

The spawn record then reported `COMPLETED`.

The official completion command was retried with the frozen RESULT hash and succeeded:

```text
child_task_id: goldbach-g233-260830
durable_task_status: completed
completion_ref: outputs/G233/RESULT.md#sha256=11A8B184E20FDAAFD755B1AC36D26995638420840818D1AD7220F4370E9253AC
generation: 1
protocol_revision: 4
legacy_task_state: COMPLETED
```

Final RESULT SHA-256 remains:

```text
11A8B184E20FDAAFD755B1AC36D26995638420840818D1AD7220F4370E9253AC
```

No Lean/lake command was run. No push was performed. RESULT.md was not modified after hashing.
