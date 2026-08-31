# G651 TRACE — hostile audit of G645 / Route306 J=8 fallback

Date: 2026-08-31

Durable child: `goldbach-g651-260831`

Logical session: `s_64481561aa2e22167ef1c5fc`

## 0. Protocol / durable setup

Resolved the registered child with

`python -m lws child-prompt goldbach-g651-260831`

and bound it to the fresh logical session with

`python -m lws child-bind-session goldbach-g651-260831 --session-id s_64481561aa2e22167ef1c5fc`.

Constraints followed:

- fixed adversarial even `N`;
- no target averaging;
- physical signs retained until positivity and not reused afterward;
- no Lean/lake;
- no push;
- writes only under `outputs/G651`;
- no sibling blindness fence applied.

A Goal plan was started with steps bind/read/analyze/write/freeze/complete.

## 1. Required project inputs read

Read directly:

- `tasks/G651.md`;
- `00_RESEARCH_PROTOCOL.md`;
- `outputs/G645/RESULT.md` and `TRACE.md`;
- `synthesis/PARENT_ROUTE_306_candidate_U1_proportional_Gram_positive_projector_nogo.md`;
- hostile-certified Route291;
- hostile-certified Route301;
- hostile-certified Route253 exact equality character-incidence ancestry;
- G575 blind hostile duplicate of Route253;
- G617 and strict-blind G626 residual-density / ratio hierarchy;
- G627 equality restoration numerical freeze;
- G635 hostile audit of `B_eq=6`;
- G603 two-dyad/Abel restoration audit;
- G583 earlier explicit normalization as a comparison/ancestry check.

The main hashes are recorded in RESULT.md.

## 2. Primary source audit

Directly inspected the primary PDF

**Robert C. Vaughan, Math 571 Chapter 4: The Selberg Sieve, 13 January 2025**

at

`outputs/G590/sources/vaughan_selberg_sieve_2025.pdf`

with SHA-256

`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

Direct PDF text extraction checked:

- printed p.101: Theorem 1 (Selberg);
- prime/AP application giving the ordinary one-prime `X/log X` upper scale;
- twin-prime/dimension-two discussion in the printed pp.128--151 range, consistent with the inherited `L^-2` nonzero-shift sieve scale.

No new positive external theorem beyond this sieve input is needed in G651. The new hostile claims are elementary algebra/PSD bookkeeping plus hostile-certified project inputs.

## 3. Rational-slope Gram audit

For fixed hard prime `n`, retain the physical joint coefficient

\[
\alpha_n(h,r,p)
\]

without factorization and set

\[
\rho(h,r,p)=h/(rp),
\qquad
A_n(\rho)=\sum_{h/(rp)=\rho}\alpha_n(h,r,p).
\]

Then

\[
T_n(\chi)=\sum_\rho A_n(\rho)\chi(\rho).
\]

Character orthogonality gives the exact incidence. The integer shift is

\[
h_1r_2p_2-h_2r_1p_1=kn.
\]

Therefore

\[
k=0\iff\rho_1=\rho_2\text{ in }\mathbb Q
\]

and the complete zero-shift contribution is exactly

\[
\mathfrak G_n=\sum_\rho|A_n(\rho)|^2.
\]

No ratio dyadic partition or ratio-family triangle is present in this identity.

Verdict: PASS.

## 4. Reduced-ratio uniqueness audit

Hostile-certified equality size separation gives `p1=p2=p` on `k=0`. Then

\[
h_1r_2=h_2r_1.
\]

Let

\[
d=(|h_1|,|h_2|),
\quad
h_1=\sigma a_\rho d,
\quad
h_2=\sigma b_\rho d,
\quad
(a_\rho,b_\rho)=1.
\]

Then coprimality implies uniquely

\[
r_1=a_\rho s,
\qquad
r_2=b_\rho s.
\]

This is a true one-count coordinate for ordered zero-shift pairs. The actual one-count/smooth/gcd physical weights remain attached to the original variables and are not factored.

Important notation guardrail: `(a_rho,b_rho)` are reduced-ratio variables. They are not the Route125 outer arithmetic `a,m` scale variables that Route301 globally dyadizes. Hence there is no hidden third/fourth dyadic family coming from ratios.

On squarefree support,

\[
\mu(a_\rho s)\mu(b_\rho s)=\mu(a_\rho)\mu(b_\rho),
\]

so the common `mu(s)` sign is squared away exactly as G645 claims.

Verdict: PASS.

## 5. PSD no-go audit

If

\[
Q(A)=\langle KA,A\rangle,
\qquad K\succeq0,
\]

and exact removal of every ratio diagonal requires `K_rr=0`, then every `2x2` principal minor gives

\[
-|K_{rr'}|^2\ge0,
\]

hence `K=0`.

Physical formulation: if `C` aggregates by exact ratio and a linear operation `P` makes

\[
\|CP\alpha\|_2^2=0
\]

for every input, then `CP=0`; since the transformed character packet depends only on `CP alpha`, it vanishes identically.

Scope retained: this rules out exact selective deletion inside a positive Hilbert-norm/PSD architecture. It does not rule out indefinite dispersion or a pre-existing compensating linear identity.

Verdict: PASS.

## 6. Independent finite diagnostic

Ran an in-memory Python checker using only the standard library (`fractions.Fraction`, `math.gcd`).

Output:

```text
slope_equivalence_checks 65536 failures 0
unique_reduced_ratio_reconstructions 640
psd_zero_diagonal_implication PASS
6 literal_linear_exp -0.5 one_swap -1.0 nonzero -4.0 strict_o_N_over_L False
7 literal_linear_exp -1.0 one_swap -1.5 nonzero -5.0 strict_o_N_over_L False
8 literal_linear_exp -1.5 one_swap -2.0 nonzero -6.0 strict_o_N_over_L True
9 literal_linear_exp -2.0 one_swap -2.5 nonzero -7.0 strict_o_N_over_L True
```

Finite computation is diagnostic only.

## 7. Raw all-positive zero-shift ledger

For exactly `J` primes in fixed prescribed positive-power windows with deterministic one-count,

\[
W_{\mathcal R_J}\ll R L^{-J+o(1)}.
\]

For a zero-shift changed-window set `D`, `d=|D|`, the direct count is

\[
\mathcal I_{n,0,D}
\ll P L^{-1-J-d+o(1)}.
\]

The terms are:

- one common giant prime: `L^-1`;
- `J-d` common residual primes: `L^{-(J-d)}`;
- `2d` changed residual primes: `L^{-2d}`;
- common proportional frequency length `H/X_D`, which cancels the extra power `X_D`;
- `GHR=P`.

Thus the literal diagonal `d=0` is largest:

\[
P L^{-J-1+o(1)}.
\]

Every nonliteral face has at least `P L^{-J-2+o(1)}`. There are only finitely many window subsets (`<=2^J`) because `J` and the windows are fixed. No ratio/frequency logarithm is restored afterward.

Verdict: PASS.

## 8. B_eq=6 hidden-loss audit

Route301/G635's conservative full-central equality budget is

\[
B_{eq}=6
\]

at energy level, corresponding to at most `L^3` linearly.

Positive fixed-log restorations already charged:

- two global Route125 arithmetic dyad families: `+2` linear;
- one safe Route125 logarithmic coefficient charge: `+1` linear.

Certified zero fixed-log families in the maintained implementation:

- hard-prime `n` reassembly;
- `b,f` shares by two-dimensional Abel/Stieltjes summation;
- material/frequency `h` by weighted Poisson moments;
- actual equality `k=O(1)` family;
- gcd/numerator layers via absolutely summable reciprocal powers;
- exact equality `Z=1`;
- fixed prescribed residual windows, whose density is already explicit;
- exact reduced-ratio family, because rational-slope grouping is not dyadized.

No new restoration family is created by choosing not to compensate the zero shift. In particular no projector overhead is paid because no projector is applied.

Verdict: PASS.

## 9. End-to-end threshold recomputation

At full equality energy level, the literal diagonal has

\[
\mathcal E_{J,0}^{raw}
\ll Q_0P L^{-J-1+o(1)}.
\]

After `L^6` conservative restoration,

\[
\mathcal E_{J,0}^{full}
\ll Q_0P L^{5-J+o(1)}.
\]

The physical Cauchy step is

\[
|\mathcal U_J|
\ll
\frac{Q_0}{\sqrt H}
(\mathcal E_J^{full})^{1/2},
\]

and exact equality gives

\[
\frac{Q_0}{\sqrt H}(Q_0P)^{1/2}=N.
\]

Therefore

\[
|\mathcal U_{J,0}^{all+}|
\ll N L^{(5-J)/2+o(1)}.
\]

Consequences:

- `J=7`: `N L^{-1+o(1)}` — boundary, not enough;
- `J=8`: `N L^{-3/2+o(1)}` — strict `o(N/L)`;
- one-window proportional face at `J=8`: `N L^{-2+o(1)}`;
- nonzero shifts at `J=8`: `N L^{-6+o(1)}`.

Thus literal diagonal is genuinely binding. `L^{o(1)}` singular factors cannot erase the extra `L^-1/2` margin at `J=8`.

Verdict: PASS.

## 10. Scope guardrails

The promoted statement is only for:

- fixed prescribed positive-power prime windows;
- deterministic one-count or bounded representation;
- the maintained full-central exact-equality packet;
- actual compact `k=O(1)` support or the already-certified weighted-frequency restoration;
- fixed adversarial target `N`.

It is not a theorem for:

- unrestricted `Omega(r)=8`;
- roaming prime-factor scales requiring a positive dyadic union;
- arbitrary positive unions over `L^C` equality shifts;
- arbitrary residual families with unknown ratio energy;
- the whole U1 equality nucleus.

These are scope distinctions, not repairs to the audited J=8 component.

## 11. Final verdict

\[
\boxed{\textbf{PASS}}
\]

G645's rational-slope Gram extraction and PSD positive-projector no-go survive hostile audit. Route306's all-positive fallback also survives: after hostile-certified `B_eq=6`, no-compensation prescribed-window `J=8` is a genuine end-to-end component threshold, with `J=7` exactly on the `N/L` boundary.

Goldbach remains OPEN.

## 12. Finalization

- `RESULT.md` was frozen read-only after draft validation.
- Frozen RESULT SHA-256: `9aa973414919d341a48699f92ff1ac49f3bd0125a8a9a2d32fc828a1ff42a13e`.
- `RESULT.sha256` records that exact hash.
- Final task-owned scope is exactly `RESULT.md`, `RESULT.sha256`, `TRACE.md`.
- Pre-freeze `git diff --check`, whitespace validation, and secret scan passed; a final post-freeze validation is performed before durable completion.
