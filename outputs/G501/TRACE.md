# G501 TRACE — I30 exterior and mesoscopic nu-to-zero bridge

Date: 2026-08-30  
Durable child: `goldbach-g501-260830`  
Logical session: `s_51837f3016cc766c403f03e7`  
Run: `r_482d272df73dd19bd30aaa99`

## Protocol / scope

Read `00_RESEARCH_PROTOCOL.md` and decoded the UTF-8-SIG task packet `tasks/G501.md` after `file_read` misclassified it as binary because of embedded NUL/encoding artifacts.

Hard constraints obeyed:

- fixed adversarial `N` throughout;
- no Lean/lake;
- no push;
- Goldbach-workspace writes only under `outputs/G501`;
- G481 blindness fence preserved exactly;
- TRACE/RESULT preserved;
- final RESULT to be frozen read-only, hashed, scope-validated, and used as LWS completion ref.

Started new Goal-mode Local Shell session and bound:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g501-260830 --session-id s_51837f3016cc766c403f03e7
```

Binding returned:

`goldbach-g501-260830 session=s_51837f3016cc766c403f03e7`.

## Blind phase: inputs read before G481

Read independently:

- Route166 certified post-root reflected-prime endpoint theorem;
- Route179 hostile-certified size-biased first-high collapse;
- Route185 hostile-certified fixed-cofactor Irving interface;
- Route196 hostile-certified fixed-positive-power first-high extension;
- Irving primary source, especially Theorem 1.1 and Lemmas 3.1/3.2/3.4;
- primary Baker/Fouvry--Shparlinski averaged reciprocal-prime bounds via Irving's exact citations/theorem formulas and source lookup.

Did **not** read `outputs/G481/*` before provisional freeze.

## Independent provisional derivation

Route196's actual theorem-facing estimate is

\[
T_{off}\ll N^{o(1)} S B_I(SP,P),
\qquad T_0\asymp NS,
\]
with
\[
B_I(SP,P)=S^{5/4}P^{15/8}+SP^{19/10}+S^{7/6}P^{17/9}.
\]

For `S=N^{o(1)}`, the binding P power is `19/10`. Hence every fixed `alpha<10/19` has a fixed reserve. This independently suggested a direct mesoscopic bridge through the exterior `17/33<alpha<10/19` if the endpoint-only easy sectors could be restored.

Checked endpoint sectors:

- diagonal `NS^{-1/2+o(1)}` is arbitrary-log small for `S>=R`;
- fixed target short-prime divisor count `<=log N/log S` is `N^{o(1)}` for `S>R`;
- floor/mean ratio becomes `N^{alpha-1+o(1)}`;
- Route179 principal weighted-Mobius BV is not tied to fixed `nu`;
- zero-frequency centered prime densities cancel pointwise;
- fixed-positive-power squarefree shortcut is insufficient at `S~R`; restored hostile-certified I29D repair: `s^2` secondary plus `O(NR/S^2)`.

Baker and Fouvry--Shparlinski were mapped to `Q=SP,x=P` and found weaker than Irving:

\[
B_{Baker}=S^{11/10}P^{19/10}+SP^{23/12},
\]
\[
B_{FS}=S^{13/10}P^{19/10}+S^{13/12}P^{23/12}.
\]

A fixed-alpha exterior beyond `10/19` cannot arise from any `S^{-c}`-only gain when `S=N^{o(1)}`, since that is only `N^{o(1)}` against a fixed P-power deficit.

## Blindness freeze

Created `outputs/G501/PROVISIONAL.md` before opening G481. It was marked read-only and hashed:

`SHA-256 e36b8304437074f55563bf2819e63651efe57c6fe879f2533a34b51ceba971bb`.

Only after this freeze was `outputs/G481/RESULT.md` opened.

## Post-freeze comparison

G481 (RESULT SHA-256 `60952f0dbd07e5140735446eb8f36e0ce705b2ecfd11a9878f957bd63dbdc581`) contains a stronger joint-product-Fourier construction, summarized by Route214, whose parent status was candidate pending independent hostile duplicate.

G481's exact new algebra:

\[
e_q(A\overline{cp})=e_{cq}(A\bar p)e_c(-A\bar q\bar p),
\]

\[
e_c(-A\overline{qp})=
\sum_{\chi\bmod c}\gamma_\chi\chi(q)\chi(p),
\qquad
\sum_\chi|\gamma_\chi|\le c^{1/2}.
\]

Unlike Route185's older implementation, it does not split `q mod c` before Fourier expansion; `|chi(q)|=1` is discarded after the physical modulus-level absolute value.

## Independent primary-source audit of joint-Fourier candidate

### Irving Lemma 3.2

Read primary proof lines 210--283. Statement is for arbitrary fixed `a>0`, arbitrary `L,M,Q>=1`:

\[
\sum_{q\sim Q}|W_{a,q}|
\ll
(1+a/(LMQ))^{1/2}
(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2})(aQ)^\epsilon.
\]

Coefficient arrays are arbitrary bounded arrays; proof removes a temporary coprimality-to-a condition by factorizing a. No primitive numerator condition is required.

### Irving Lemma 3.4

Primary statement requires literal Type-I `beta_m=1` and supplies

\[
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll (LM+Q^{3/2}L)Q^\epsilon.
\]

This validates keeping Type I on the original modulus.

### Type-I clarification found by G501

If one starts with `Lambda(n)1_{(n,c)=1}`, then after Vaughan a Type-I sum contains `1_{(m,c)=1}`, so Lemma 3.4 cannot be cited literally without one more step.

Repair:

\[
1_{(m,c)=1}=\sum_{d\mid(c,m)}\mu(d),
\]
then `m=dm'`. For each fixed d, `beta_{m'}=1` again and the fixed d inverse is absorbed by Lemma 3.4's numerator maximum. Cost `tau(c)`: constant when `c=s_2` is prime, `N^{o(1)}` in I29D `c=delta_1s_2`. No exponent loss.

### Transformed Type-II arrays

For fixed `(c,chi,A)`, `chi(lm)=chi(l)chi(m)`, so character/coprimality twists are fixed arrays independent of transformed modulus `C=cq`. Divisor-bounded Vaughan coefficients are allowed at epsilon cost exactly as stated in Irving's proof of Theorem 1.1.

### Physical subset enlargement

After dropping the modulus scalar/`chi(q)` under absolute value, the physical set `C=cq` can be enlarged to all `C~cQ`, because the theorem-facing sum is well-defined with the same fixed arrays for every added modulus. No need to define `q=C/c` on added moduli.

### Smooth coupled weight

At top material frequency

\[
|h|\ll m_1P^2S/N,
\]
so

\[
hN'/(m_1qp)=O(1)
\]
for `q~SP,p~P`. All derivatives in normalized dyadic coordinates are uniformly bounded. Standard smooth Fourier/tensor separation therefore has subpower (indeed fixed-order bounded) mass and produces modulus scalars plus prime-side fixed weights. Positive-power c does not worsen the normalized derivative size.

### Conductor factor

With `c~S`, original `q~SP`, transformed `C~S^2P`, `LM~P`, and

\[
|A|\ll P^2S^2N^{o(1)},
\]
Irving's literal factor is O(N^o(1)):

\[
(1+|A|/(LM C))^{1/2}=N^{o(1)}.
\]

### Prime powers

The legal sequence is `Lambda(n)1_{(n,c)=1}` plus the physical prime-power error. Do not first enlarge prime powers to all transformed moduli. The crude restored prime-power second-moment scale `S^2P^{3/2+o(1)}` is below `NS` throughout the claimed wedge.

## Independent algebra and finite checks

Exact reciprocity was finite-checked on 1,405 random coprime tuples; all passed.

For prime moduli 5,7,11,13,17,19, explicitly enumerated multiplicative characters and checked:

- normalized Parseval `sum |gamma|^2=1`;
- `sum |gamma|<=sqrt(phi(c))`;
- Fourier reconstruction of `e_c(-A/u)` to numerical precision.

These checks are diagnostic only; the algebraic proof is finite-group orthogonality.

## Independent joint-Fourier exponent restoration

No-residue-split costs relative to a formal c=1 Lemma-3.2 term:

- first term: c from Q->cQ and c^(1/2) Fourier L1 = `c^(3/2)`;
- second: c^(1/2) from Q^(1/2) plus c^(1/2) Fourier L1 = `c`.

For `Q=SP`, `c=S`, Vaughan `U<=P^(1/3)`:

fixed `(s1,s2,h)` Type II:

\[
S^{5/2}P^2U^{-1/2}+S^{3/2}P^{15/8}.
\]

Desired balancing asks for `U=S^(2/3)P^(1/3)>P^(1/3)`, so cap is active:

\[
U=P^{1/3}.
\]

Hence

\[
B_{JF}\ll S^{5/2}P^{11/6}+S^{3/2}P^{15/8}.
\]

Restore both short families `S^2`; frequency count cancels Poisson prefactor as in Route196:

\[
T_{JF}\ll
S^{9/2}P^{11/6}+S^{7/2}P^{15/8}.
\]

Against `NS`:

\[
11\alpha+21\nu<6,
\qquad
15\alpha+20\nu<8.
\]

Exact rational checks reproduced:

- intersection with Route196 right face: `(12/23,1/115)`;
- zero-height: `8/15`;
- height at alpha=10/19: `1/190`;
- exterior witness `(21/40,1/250)`;
- descended inequalities implied by main wedge.

## Higher-moment / second-high / short-family attempts

Read Irving Lemma 3.1 primary statement. Normalized exponents

\[
A_k=r+1/2+z/2+(r-z)/(2k),
\quad
B_k=r+1-z/(2k).
\]

At z=2/5, k=2 is optimal and forces `Qx^(9/10)`; at z=2/3, k=3 is optimal and forces `Q^(7/6)x^(13/18)`. Larger moments do not move Route196's two active lines.

Second-high anatomy: the residual can have a next high prime arbitrarily close to R, so no uniform fixed exponent comes from finite-depth second-high decomposition. Fibers with no second high are R-smooth/Rankin-small, but the remaining family still contains mesoscopic second highs.

Signed `s1/s2` cancellation: after the certified long-variable Cauchy architecture the current theorem-facing form is positive. No current theorem was found that legally extracts a fixed P-power from the short pair before/through that step. Such a vector-valued/pre-Cauchy result would be genuinely new input.

## I29D mesoscopic insertion

In the endpoint paired-low-divisor architecture:

\[
q_0=s_1\delta_2p_2,
\quad c=\delta_1s_2,
\quad A=hN(s_1-s_2)/g.
\]

For `S=N^{o(1)}`, `d_i<=R=N^{o(1)}`, every c/low/short restoration factor is subpower, giving

\[
T_{off}\ll N^{o(1)}(P^{15/8}+P^{11/6}).
\]

Thus fixed compact alpha<8/15 is power-saving.

Endpoint repairs rechecked:

- harmonic-lcm diagonal;
- Route179 principal before Cauchy;
- pointwise zero cancellation;
- I29D `s^2 + O(NR/S^2)` squarefree repair;
- low-factor numerator descent N^o(1);
- singleton giant target divisor;
- floor/endpoint ratio `N^{alpha-1+o(1)}`.

Actual-scale conditions:

\[
S^{7/2}P^{11/6}\le N^{1-eta},
\qquad
S^{5/2}P^{15/8}\le N^{1-eta}.
\]

For the exterior alpha>17/33, the second is active:

\[
\log_N S < (8-15\alpha)/20
\]
with fixed margin.

At S~R the formal moving collar is

\[
8/15-\alpha \gtrsim (4/3)(\log R/\log N),
\]
but published epsilon losses do not certify a margin shrinking with N. Fixed alpha<8/15 is the rigorous statement.

## Final hostile verdict

- Blind independent pre-G481 bridge alpha<10/19: positive actual-scale derivation.
- G481/Route214 stronger no-residue-split joint-Fourier extension: **PASS WITH CLARIFICATION** after independent primary-source/theorem-interface audit.
- Clarification: Type-I fixed coprimality selector must be expanded over d|c to restore literal beta=1 before Irving Lemma 3.4.
- Positive-power extension: exact new inequalities `11alpha+21nu<6`, `15alpha+20nu<8`.
- Mesoscopic/subpower bridge: fixed compact `1/2<alpha<8/15`, all blocks pointwise `s>R`.
- Moving boundary collar: not certified under fixed epsilon losses.
- Beyond alpha=8/15: requires a genuine fixed-P improvement, e.g. reducing the binding P^(15/8) exponent.
- Goldbach remains OPEN.

No Lean/lake. No push.
