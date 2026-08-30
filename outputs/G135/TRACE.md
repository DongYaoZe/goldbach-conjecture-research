# G135 TRACE — constructive least-prime log-moment / Stieltjes Chen audit

Date: 2026-08-29  
Durable child: `goldbach-g135-260829`  
Logical session: `s_d1e1952ff4a4e91691f1aab9`  
Active run: `r_66ae72cb1afa545db4d31db6`

## T00 — session, binding, and isolation

Started a **new** Local Shell MCP logical session in Goal mode with objective to execute G135 independently and adversarially.

Bound the requested durable child with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g135-260829 --session-id s_d1e1952ff4a4e91691f1aab9
```

Binding returned successfully:

```text
goldbach-g135-260829 session=s_d1e1952ff4a4e91691f1aab9
```

A Goal plan was opened with five stages: bind/read, source audit, independent verification, artifact writing, and hash/completion.

Constraints obeyed throughout:

- project writes only under `outputs/G135`;
- no Lean command;
- no lake command;
- no push;
- no shared synthesis file modified.

## T01 — governing packet and protocol

Read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256
  `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- `tasks/G135.md`, SHA-256
  `22ED70FE015B8C0593FC0C1B6748F8EA9A9D744324ADF286240964FCA68B3046`.

The task asks for a constructive way to estimate the endpoint semiprime coefficient `S(N)-log p` without multiplying one-sided Chen/Wu inequalities by that sign-changing coefficient. It specifically requires cumulative counting functions, exact Stieltjes endpoint accounting, source-level cumulative control, constants, Route010 comparison, and a weakest sufficient new inequality.

## T02 — mandatory parent routes

Read directly:

- `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`, SHA-256
  `95F3A9DA15C4BC252ED20DD00C7364AFDC3F61E48A181E17D3EE47A192DE6106`;
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`, SHA-256
  `58AFDD84F0C20F246AD77D4863B75F860218813983EC88345C2CCABCBAB08278`;
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`, SHA-256
  `F0A3540802F9C3358FACB80A210B66DFAABB2644D76F886EB4ADC0C343FDC070`;
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`, SHA-256
  `1C7A1D147A85C9F3CBFC0D4B7C3ABF48E25D9C3E771C06F9679F82EF380DCF86`;
- `synthesis/PARENT_ROUTE_071_convex_cutoff_smoothing_semiprime_no_go.md`, SHA-256
  `50F823D02250A57CD30E284004748EAFCEF719DF670F8A77A7E857F2731EAEE9`;
- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`, SHA-256
  `FD1E9952719CC89FB19BC0EE4A96EABDD0A4D03C1BE894FA53AA74E762D8C980`.

Key facts independently reused:

1. Route064/G128 complete centering must use the full mean; factor-restricted recentering is illegal.
2. At `alpha=N^(1/3)`, the unique-small-prime semiprime branch has bulk coefficient `S(N)-log p`.
3. The rough semiprime branch `p,q>alpha` has positive coefficient `+S(N)`.
4. Route071 shows smoothing does not erase the semiprime obstruction.
5. Route010 gives the sharp reserve `e^gamma N/log N`, with the extremal singular-series cancellation already accounted for.

## T03 — mandatory hostile audits

Read the required results:

- `outputs/G118/RESULT.md`, SHA-256
  `36953D7F0067C50E082950869158998F1CF9798300314F1ED35827ABCF899EA7`;
- `outputs/G122/RESULT.md`, SHA-256
  `EB61C638FCC6268E75FA50A304C7A45AF0CBF4989DA6B20638F3CE94DE8C65D4`;
- `outputs/G123/RESULT.md`, SHA-256
  `7463A4CCE295C1D5B3325A1BE328CC64C02C7A8690B5DB28278C82565E59521B`;
- `outputs/G128/RESULT.md`, SHA-256
  `E4DA7FC21A044E7BFA8B3DA74275332A21AE378081A4041B7052F6366A2F721D`;
- `outputs/G131/RESULT.md`, SHA-256
  `81181DEF0E1930CEE55EBB5F1668B25B1EB733F0D9F33C97AC1C5E8BE477FA42`.

Also read the G128, G122, and G131 traces to recover exact source locations and to avoid silently inheriting theorem-hypothesis claims.

Important inherited warnings rechecked:

- G118: small AP modulus does not make a physical packet small; only a whole completed mean can be recentered.
- G122: ordinary lower linear sieve is below parity threshold; local upper-sieve envelopes retain the full Goldbach singular factor.
- G123: the endpoint still has a genuine negative semiprime survivor.
- G128: exact endpoint geometry is better than strict `eta>1/3` because rough `P2` is positive, but Wu/Runbo final certificates are one-sided and the first small-factor semiprime band is certificate-blind.
- G131: special Mobius coefficient structure does not solve the simultaneous-prime/additive-product problem and is not a substitute for a signed theorem.

## T04 — primary-source audit

### Wu 2008

Directly inspected:

`outputs/G128/wu_0709.3764.pdf`

SHA-256:

`6715A00765161E566DF6CF12A8155474E9BCB07A3B2F198395A8334E35A42392`

Extracted text source was read around lines 155--320.

Exact source facts used:

- lines 173--215: Lemma 2.2 and definitions of `Upsilon_1,...,Upsilon_11`;
- line 175: the global one-sided inequality for `4D_{1,2}`;
- lines 220--222: equation (2.3), followed by the explicit sentence that `S_4(kappa_2,1/2-3kappa_1)` is **dropped by non-negativity**;
- lines 223--274: Buchstab equalities and the next one-sided combination;
- lines 282--305: the remaining triple-sum difference is bounded below before the final certificate.

Conclusion: Wu provides a global lower certificate made from nonnegative sieve sums, not an arithmetic-function identity and not a freely varying cumulative least-prime theorem.

### Matomaki--Zuniga Alterman, weighted sieves with switching

Directly inspected:

`outputs/G128/matomaki_zuniga_2405.19063.pdf`

SHA-256:

`D647614DF18640E77156C0B2C89CCE15024EE4DB30AEAD5B205D565D05F47E12`

Relevant extracted-text locations:

- lines 263--298: definition of linear sieve functions and Lemma 2.5;
- lines 266--268:
  `sF(s)=2e^gamma` for `0<s<=3` and `sf(s)=0` for `0<s<=2`;
- lines 274--294: upper/lower linear-sieve theorem;
- lines 641--710: upper-bounding the bad weighted term;
- lines 664--665 and 700--708: explicit `|mu(m)| W^+(...)` structure;
- lines 686--687: `W^+` is retained after replacing dyadic weights;
- source Theorem 3.2 uses `theta_1=theta_2=0.267` for a nonnegative `(p,P3)` result.

Conclusion: this source is suitable for legal nonnegative cumulative upper bounds, but its switching device intentionally discards Mobius sign information.

### Runbo Li 2026

Directly inspected:

`outputs/G128/runbo_li_chen_2026.pdf`

SHA-256:

`1C0B3B34E42F55F6DDE4612DEF89316BF11C9555EEFEAC1A27827E12D3292E15`

Relevant extracted-text locations:

- lines 35--46: definition of `D_{1,2}(N)` and `C(N)`;
- lines 63--66: Theorem 1.1,
  `D_{1,2}(N)>=1.9728 C(N)N/log^2N`;
- lines 129--132: maximum stated distribution level `19101/32000 approx 0.5969` and distinction between unswitched/switched uses;
- lines 133--193: structured/well-factorable distribution statements, not an ordinary black-box level for arbitrary sieve weights;
- lines 408--500: Lemma 3.1 with `kappa_1=1/11.49`, `kappa_2=1/6.18`, obtained from Wu Lemma 2.2;
- lines 1182--1195: exact Chen switch for `S_11`, equation (26);
- lines 1219--1227 onward: after Buchstab expansion, the switched sum is estimated by one-sided distribution/linear-sieve machinery;
- lines 1266--1268: upper bound `1.30656 C(N)N/log^2N` for the switched term;
- lines 1331--1347: Harman-style monotone enlargement, equation (32), using `p_3>p_4`;
- lines 1397--1406: final `7.8912/4=1.9728` global constant.

Conclusion: Runbo gives a very strong global nonnegative `P2` lower bound, but no published uniformly varying least-prime cumulative theorem `A_N(y)`.

## T05 — exact endpoint support reduction

For squarefree semiprime `m=pq`, `p<q`, at `alpha=N^(1/3)`:

- if `q<=alpha`, then `m<=N^(2/3)`, so the whole cell is power-small compared with `N/log^A N` after logarithmic weights;
- if `p<=alpha<q`, Route064 gives `S(N)-log p+o(1)` in the fixed-power bulk;
- if `alpha<p<q`, the semiprime is fully rough and has `+S(N)+o(1)`.

Removed globally before using the bulk mean:

- `m<=N^(1/2)`;
- `q<=alpha`;
- `p=q` squares;
- prime-power reflected `n`;
- nonprimitive `(pq,N)>1`.

The nonprimitive argument was checked directly: if a prime divisor of `pq` also divides `N`, then it divides prime `n=N-pq`, so `n` equals that prime divisor of `N`; only `O(omega(N))` cases remain.

This yields the main support `G_N` recorded in RESULT (9).

## T06 — positive cumulative measure and exact Stieltjes formula

Defined

```text
Q_N      = sum_{G_N} Lambda(n)
A_N(y)   = sum_{G_N, p<=min(y,alpha)} Lambda(n)
R_N(t)   = A_N(alpha)-A_N(t)
B_N(t)   = Q_N-A_N(t)
```

with `0<=R_N<=B_N`.

The full main semiprime packet is

```text
T_2 = S(N) Q_N - M_N(alpha) + negligible,
M_N(alpha)=sum_{p<=alpha} Lambda(n) log p.
```

Stieltjes integration by parts gives exactly

```text
M_N(b) = log(b) A_N(b) - integral_1^b A_N(t) dt/t.
```

At `b=alpha`, substituting the tail removes the endpoint term:

```text
M_N(alpha) = integral_1^alpha R_N(t) dt/t.
```

Hence

```text
T_2 = S(N) Q_N - integral_1^alpha R_N(t) dt/t + negligible.
```

This is the desired sign-safe reformulation: all theorem-facing objects are nonnegative.

Negative-part check: with `y0=exp(S(N))`,

```text
sum_{y0<p<=alpha} Lambda(n)(S(N)-log p)
  = - integral_y0^alpha R_N(t) dt/t.
```

An atom at `p=y0` has zero coefficient, so no endpoint ambiguity remains.

## T07 — finite exact verification

Created only under the permitted task directory:

`outputs/G135/stieltjes_check.py`

It enumerates finite triples with:

- `p,q,n` prime;
- `p<q`;
- `q>alpha`;
- `pq+n=N`;
- `pq>N^(1/2)`;
- `(pq,N)=1`.

It verifies to floating precision:

1. direct semiprime coefficient sum equals `S Q-M`;
2. atomic least-prime moment equals the tail Stieltjes integral;
3. the negative-part tail identity at `exp(S)`.

Representative output:

```text
N=5000 atoms=251 alpha=17.099759 Q=1840.933902581 Aalpha=1461.446391412 M=2378.096934121 T=751.490700267 Tneg=-404.841992251
N=10000 atoms=498 alpha=21.544347 Q=4001.025803908 Aalpha=3081.078229856 M=5209.717276780 T=1592.026589862 Tneg=-983.053778158
N=20000 atoms=821 alpha=27.144176 Q=7204.285690784 Aalpha=5540.732210821 M=9719.492766317 T=2527.792908016 Tneg=-2045.389309781
G135_STIELTJES_CHECK_PASS
```

This verifies algebra only, not asymptotic estimates.

## T08 — transfer of Runbo's global count to the Lambda-weighted main semiprime count

Runbo's normalization satisfies exactly

```text
S(N)=2 C(N).
```

On a hypothetical Goldbach counterexample, a prime complement in `D_{1,2}` is impossible. Prime-square, all-small, short, and nonprimitive complements are negligible. Thus

```text
Q_N^# >= (1.9728+o(1)) C(N) N/log^2N.
```

Discarding reflected primes `n<N/log^K N` costs only `O(N/log^(K+1)N)` representations; on the rest `log n=(1+o(1))log N`. Therefore

```text
Q_N >= (1.9728+o(1)) C(N) N/logN
    = (0.9864+o(1)) S(N) N/logN.
```

The positive centered term is therefore

```text
S(N)Q_N >= (0.9864+o(1)) S(N)^2 N/logN.
```

Only positive scalars were used.

## T09 — constructive legal cumulative combination

For `t<=alpha`, every semiprime counted by `B_N(t)` has least prime factor `>t`, hence it is a subset of the `t`-rough reflected-prime sifted set. Therefore a nonnegative linear-sieve upper bound gives a valid `U_B(t)` with

```text
B_N(t) <= U_B(t).
```

Together with Runbo `Q_N>=L_N`, one obtains the legal cumulative lower

```text
A_N(t)=Q_N-B_N(t) >= L_N-U_B(t),
```

and, more importantly,

```text
T_2 >= S(N)L_N - integral_1^alpha U_B(t) dt/t + negligible.
```

This is the constructive replacement for sign-illegal postmultiplication.

## T10 — classical BV/linear-sieve constant propagation

For the reflected-prime sequence with `Lambda` weight, the exact one-dimensional survival product is

```text
V_N(z)=prod_{3<=ell<z, ell∤N} (ell-2)/(ell-1).
```

For `z=N^u`,

```text
V_N(N^u)=(e^(-gamma)/u+o(1)) S(N)/logN.
```

Classical Bombieri--Vinogradov gives `theta=1/2`. On

```text
1/6 <= u <= 1/3,
s=theta/u in [3/2,3].
```

MZA Lemma 2.5 gives

```text
F(s)=2e^gamma/s=4e^gamma u.
```

Thus

```text
B_N(N^u), R_N(N^u)
 <= (4+o(1)) S(N) N/logN.
```

The derived cumulative lower `A>=L-U` is trivial because `0.9864-4<0` in the common `S(N)N/logN` normalization.

Propagating the upper envelope over just this high slice gives

```text
4 S(N)N/logN * (1/3-1/6)logN
 = (2/3) S(N)N.
```

This is already much larger than both the Runbo positive centered term and the Route010 reserve.

## T11 — optimistic Runbo-level stress test

Runbo's written distribution theorem is structured and was **not** promoted to an ordinary level. As an explicitly favorable counterfactual only, grant

```text
theta=19101/32000.
```

Whenever `u>=theta/3`, the same `F(s)=2e^gamma/s` computation would give tail upper coefficient

```text
2/theta = 3.350609915711...
```

in units `S(N)N/logN`.

Integrating from `u=theta/3` to `1/3` gives exactly

```text
(2/theta)(1/3-theta/3)
 = 25798/57303
 = 0.450203305237...
```

times `S(N)N`.

Thus even the favorable illegal strengthening of the distribution hypothesis does not fix the scale.

Created `outputs/G135/constant_probe.py`; output:

```text
Runbo weighted P2 lower in S-normalization: 0.986400000000 * S*N/logN
Positive centered term after multiplying by S: 0.986400000000 * S^2*N/logN
BV ... integrated debit = 0.6666666666666666 * S*N ; exact 2/3
Runbo-level optimistic grant ... integrated debit = 0.4502033052370731 * S*N ; exact 25798/57303
e^gamma = 1.781072417990
```

## T12 — Route010 comparison

Route010's sharp counterexample reserve is

```text
(e^gamma-o(1)) N/logN.
```

The theorem-produced tail envelope already costs a fixed positive multiple of `S(N)N` on a high exponent slice. Since `S(N)=O(loglog N)=o(logN)`, the Runbo positive term

```text
0.9864 S(N)^2 N/logN
```

is `o(S(N)N)`.

On primorial extremizers `S(N)~e^gamma loglog N`, the BV high-slice debit divided by the reserve grows like

```text
(2/3) logN loglogN.
```

This is a proof-method scale failure, not a lower bound for the true negative semiprime mass.

## T13 — exact weakest cumulative targets

From the exact signed identity, a fixed-gap semiprime-sector Route010 target is equivalent to

```text
I_N := integral_1^alpha R_N(t) dt/t
 <= S(N) Q_N + (e^gamma-delta) N/logN.
```

This was recorded as `(CLP-exact)`.

If only the published Runbo lower is inserted, the explicit sufficient target becomes

```text
I_N
 <= [0.9864 S(N)^2 + 1.781072417990... - delta] N/logN.
```

This was recorded as `(CLP-1.9728)`.

To neutralize the semiprime packet itself one would require the stronger

```text
I_N <= (0.9864+o(1)) S(N)^2 N/logN.
```

Over a fixed exponent interval this requires average tail size about

```text
S(N)^2 N/log^2N + N/log^2N,
```

versus the standard upper-sieve scale `S(N)N/logN`.

## T14 — hostile heuristic falsity check

Marked explicitly **heuristic, not proof**.

The standard two-prime local model gives the least-prime derivative integral

```text
integral_0^(1/3) du/(1-u) = log(3/2),
```

hence expected negative derivative mass of order

```text
S(N) N log(3/2)
 = 2 C(N) N log(3/2).
```

This matches G128's independently recorded heuristic coefficient

```text
2 log(3/2)=0.810930216216...
```

on the `C(N)N` scale.

Therefore the semiprime-only cumulative target is likely false rather than merely difficult. The parent route still needs signed cancellation with other smooth-core/Buchstab cells.

## T15 — final disposition before freeze

Classification:

- Stieltjes/cumulative reformulation: **proved lemma**;
- legal nonnegative theorem-combination architecture: **proved valid**;
- Runbo global weighted transfer under counterexample: **proved from literature theorem plus negligible exclusions**;
- current published cumulative least-prime control sufficient for Route010: **refuted as a proof method by scale/constant propagation**;
- ordinary use of Runbo `19101/32000`: **not claimed; only optimistic stress test**;
- semiprime-only sufficient cumulative inequality: **open and heuristically doubtful**;
- full Goldbach closure: **not obtained**.

No Lean/lake was used. No push was performed.

## T16 — files written before final hash

Only under `outputs/G135`:

- `RESULT.md`
- `TRACE.md`
- `stieltjes_check.py`
- `constant_probe.py`

Final hash, diff/scope checks, secret scan, durable completion, and session finish are performed after this trace is written.

## T17 — frozen RESULT digest

Frozen RESULT.md SHA-256:

``text
20875ceea238d864b30335f84b35adbea9dd9a4c33a81c35a057e433d820faa4
`` 

Digest persisted in `outputs/G135/RESULT.sha256`. RESULT.md is frozen from this point.

## T18 — durable child completion

Executed from the LWS repository:

```text
python -m lws child-complete goldbach-g135-260829 --completion-ref sha256:20875ceea238d864b30335f84b35adbea9dd9a4c33a81c35a057e433d820faa4 --json
```

Returned:

```text
durable_task_status = completed
legacy_task_state = COMPLETED
generation = 1
protocol_revision = 4
completion_ref = sha256:20875ceea238d864b30335f84b35adbea9dd9a4c33a81c35a057e433d820faa4
```

The completion reference exactly matches the frozen `RESULT.md` digest.
