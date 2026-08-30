# G440 TRACE

Date: 2026-08-30
Durable child: `goldbach-g440-260830`
Logical session: `s_7945d31433c784eb0211b2fb`

## Blindness fence

Before freezing `PROVISIONAL.md`, G440 did **not** read `outputs/G436/*` or any synthesis derived from G436. Blind-permitted inputs read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G440.md`;
- hostile-certified `PARENT_ROUTE_175_hostile_certified_later_U1_FS27.md`;
- hostile-certified `PARENT_ROUTE_186_hostile_certified_reopened_Baker_later_U1_upper_collar.md`;
- Route125 theorem-facing normalization `PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`;
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, primary PDF copied under `outputs/G440/sources/irving2013.pdf`, SHA-256 `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

Primary Irving physical PDF p.5 (Lemma 3.1) and p.10 (Lemma 3.4 + Vaughan setup) were rendered under G440 and visually checked.

## Independent source audit

Irving Lemma 3.1 literally states, for `1<=L,M<=Q`, arbitrary bounded Type-II coefficients and integer `k>=1`,

\[
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_{\epsilon,k}
Q\left(Q^{1/(2k)}L^{1-1/(2k)}M^{1/2}+L^{1-1/(2k)}M\right)Q^\epsilon.
\]

Irving Lemma 3.4 gives Type I
\[
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_\epsilon (LM+Q^{3/2}L)Q^\epsilon.
\]

Irving p.10 explicitly permits Vaughan `U=V<=x^{1/3}`, reduces to Type I `L<=U` and Type II `U<=L<=x/U`, absorbs divisor-bounded Vaughan coefficients into `Q^epsilon`, removes the Type-II product cutoff by Fourier analysis, treats prime powers separately as `x^{1/2+epsilon}` per modulus, and removes `log p` by partial summation.

## Residual-free root and legal Vaughan choice

Use the task/certified Route175 normalization
\[
r=1,\quad \tau=\beta,\quad Q=N^{1/2},\quad x=P=N^\beta,
\quad 11/20<\beta<7/12.
\]
Choose
\[
U=x^{1/3}.
\]
Then Type II has `LM~x`; by interchanging the two arbitrary-coefficient factors, orient
\[
x^{1/2}\le L\le x^{2/3},\qquad M\asymp x/L.
\]
Since `x^{2/3}<=Q` throughout the whole task range (`beta<7/12<3/4`), Lemma 3.1 is source-legal on every Type-II block.

For `k=2`, Lemma 3.1 becomes
\[
Q^{5/4}x^{1/2}L^{1/4}+QxL^{-1/4}.
\]
Taking the hostile endpoints in `L` gives
\[
T_{II}\ll N^{o(1)}\left(Q^{5/4}x^{2/3}+Qx^{7/8}\right).
\]
Type I gives
\[
T_I\ll N^{o(1)}\left(x+Q^{3/2}x^{1/3}\right).
\]
Prime powers cost `Qx^{1/2+o(1)}` after the modulus sum.

Thus the five N-exponents are
\[
5/8+2\beta/3,\quad 1/2+7\beta/8,\quad \beta,\quad 3/4+\beta/3,\quad 1/2+\beta/2.
\]
The first is binding and is `<1` exactly for
\[
\boxed{\beta<9/16}.
\]
All other exponents are strictly below 1 at `beta=9/16`.

## Exact sharpness of the Irving-Lemma-3.1 + standard Vaughan interface

Standard Vaughan requires `U<=x^{1/3}`. Therefore, regardless of taking a smaller `U`, the Type-II region necessarily contains a dyadic cell with lengths arbitrarily close (at power scale) to
\[
(L_{big},M_{small})=(x^{2/3},x^{1/3}).
\]
Write `x=Q^sigma`. At `beta=9/16`, `sigma=9/8`.

For Lemma 3.1 with the larger factor in the `L` slot, the two Q-exponents on this mandatory cell are
\[
A_k=1+\frac1{2k}+\sigma\left(\frac56-\frac1{3k}\right),
\qquad
B_k=1+\sigma\left(1-\frac1{3k}\right).
\]
At `sigma=9/8`,
\[
A_k=\frac{31}{16}+\frac1{8k},\qquad
B_k=\frac{17}{8}-\frac3{8k}.
\]
Hence `k=1` has `A_k>2`, `k=2` has `A_k=2`, and every `k>=3` has `B_k>=2` (equality at `k=3`). No integer moment gives a fixed saving.

If the factors are swapped, the exponents are
\[
A'_k=1+\frac1{2k}+\sigma\left(\frac23-\frac1{6k}\right),
\qquad
B'_k=1+\sigma\left(1-\frac1{6k}\right).
\]
At `sigma=9/8`, `k=1` has `A'_1>2`, while every `k>=2` has `B'_k>2`. Thus swapping factors does not evade the wall.

Therefore `beta=9/16` is the sharp no-fixed-power boundary of **this exact interface** (Irving Lemma 3.1 + standard Vaughan), not merely a poor `k` or `U` choice.

## Hostile top deficit

At `beta=7/12`, `sigma=7/6`. On the same mandatory cell, the larger-factor orientation gives
\[
A_k=\frac{71}{36}+\frac1{9k},\qquad
B_k=\frac{13}{6}-\frac7{18k}.
\]
The minimum of `max(A_k,B_k)` over integer `k>=1` is attained at `k=2` and equals
\[
\frac{73}{36}\quad\text{in Q-units} = \frac{73}{72}\quad\text{in N-units}.
\]
The swapped orientation is worse. Hence the best top deficit within the exact interface is
\[
\boxed{N^{1/72}},
\]
so an additional saving
\[
\boxed{N^{-1/72-\epsilon}=P^{-1/42-\epsilon}}
\]
would be sufficient at `beta=7/12`.

`checker.py` / `checker.txt` exact-rationally verify the strict exponents, the edge moment obstruction for `k<=100` (the formulas above prove all `k`), and the exact `73/72`, `1/72`, `1/42` values.

## Route125 / theorem-facing restoration audit

- Route125 gives Poisson frequency scale `H~AM/(gN)`; on the reduced residual-free root `A=Q=N^{1/2}`, `M=P`, hence `H~P/Q` at power scale.
- For each fixed nonzero material frequency, the theorem-facing prime sum has a fixed adversarial numerator modulo the current modulus. Irving's `max_{(a,q)=1}` is pointwise in that numerator; no target or frequency averaging is introduced.
- The certified Route175 interface already permits Abel/smooth dyadic transfer and restores the full frequency family. The number of material frequencies `H` cancels the Route125 Poisson prefactor `H^{-1}` at fixed-power scale.
- Divisor-bounded Vaughan coefficients are explicitly permitted by Irving p.10 at `Q^epsilon` cost.
- Smooth prime weights are handled by the same partial-summation/Abel mechanism; no modulus-dependent coefficient array is introduced.
- Proper prime powers contribute at most `Q P^{1/2+o(1)}`, exponent `1/2+beta/2<1`.

## Exact numerator descent

For a fixed material frequency, let
\[
d=(K,q),\quad q=dq',\quad K=dK'.
\]
Then
\[
e_q(K\bar p)=e_{q'}(K'\bar p),\qquad (K',q')=1.
\]
For fixed exact `d`, `q->q'` is injective and the restricted family enlarges to `q'~Q/d`; the number of possible `d|K` is `N^{o(1)}`.

The specialized proof is source-legal whenever
\[
P^{2/3}\le Q'=Q/d.
\]
If instead `Q'<P^{2/3}`, trivial summation gives
\[
\ll Q'P=(Q/d)P.
\]
Source failure implies `d>Q/P^{2/3}`. Since throughout this task `beta<7/12<3/5`,
\[
Q/P^{2/3}\ge P/Q,
\]
so every source-bad descended layer has `d>P/Q` and hence `(Q/d)P<N` with fixed margin away from `beta=3/5`. Thus descent introduces no new collar in the claimed `beta<9/16` range (indeed not anywhere in the task strip).

## Blind provisional conclusion before any G436 read

Independent result:
\[
\boxed{11/20<\beta<9/16,\quad r=1,\quad \tau=\beta}
\]
is power-saving under the certified Route125/175 theorem-facing normalization using Irving Lemma 3.1 + standard Vaughan. The endpoint `beta=9/16` is not promoted and is sharp for this exact interface. The hostile-top missing gain at `beta->7/12` is `N^{-1/72}=P^{-1/42}`.

Goldbach remains OPEN.

## Post-provisional unblinding

After `PROVISIONAL.md` was frozen read-only with SHA-256
`f79a4512f551846db5a62b922a721cfd685d08c5fe58aed5cdf4eb601cb4d3db`, G440 read `outputs/G436/RESULT.md` (SHA-256 `f401eaf330db4bdbf32fd2b52b934515ea53a4b425801b35dcde7c3094c63ca1`).

The comparison found exact agreement on:

- the specialized bound
  \[
  Q^{5/4}P^{2/3}+QP^{7/8}+Q^{3/2}P^{1/3}+P+QP^{1/2};
  \]
- the strict deletion range `11/20<beta<9/16`;
- nonpromotion of `beta=9/16`;
- the fact that `9/16` is a sharp barrier for the exact Irving-Lemma-3.1 + standard Vaughan interface;
- prime powers, smooth weights, full material-frequency restoration, fixed-target/max-numerator handling and numerator descent;
- the hostile-top exponent `73/72` and missing gain `N^{-1/72}=P^{-1/42}`.

No repair to G436's mathematical claim is required. G440's independent audit adds an explicit swapped-factor check at the mandatory `P^(2/3) x P^(1/3)` cell, confirming that reversing the two Lemma-3.1 slots cannot evade the `9/16` wall.

Final G440 classification: **PASS** for the stated residual-free component. Goldbach remains OPEN.
