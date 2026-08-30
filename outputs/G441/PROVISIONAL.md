# G441 PROVISIONAL — independent pre-G436 source verdict

Date: 2026-08-30
Status: FROZEN BEFORE READING `outputs/G436/*`

## Verdict

**PASS, with one wording guardrail.** Starting only from Irving 2013, the task packet, and parent-certified Route125/later-U1 context, the residual-free specialization

\[
Q=N^{1/2},\qquad P=N^\beta,\qquad r=1,\qquad \tau=\beta
\]

supports the reopened Vaughan/Irving estimate

\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;P)|
\ll N^{o(1)}\Bigl(
Q^{5/4}P^{2/3}+QP^{7/8}+Q^{3/2}P^{1/3}+P+QP^{1/2}
\Bigr).
\]

The first term is binding and gives the strict source-interface range

\[
\boxed{\beta<9/16}.
\]

At `beta=9/16` it is only power-scale `N`, with source `N^{o(1)}` losses, so the equality collar is not closed.

## Vaughan ranges and source lengths

Irving Section 4 uses `U=V<=P^{1/3}`. Taking the maximal legal choice `U=P^{1/3}`, it suffices to treat

- Type I: `L<=P^{1/3}`, `LM~P`;
- Type II: `P^{1/3}<=L<=P^{2/3}`, `LM~P`.

Because the Type-II phase and coefficient hypotheses are symmetric in the two factor variables, one may orient the larger factor as `L`, reducing to

\[
P^{1/2}\le L\le P^{2/3},\qquad M\asymp P/L.
\]

Irving Lemma 3.1 literally requires `L,M<=Q`. The largest length is `P^{2/3}`, so this induces

\[
\boxed{P\le Q^{3/2}}.
\]

With `Q=N^{1/2}`, this is `beta<=3/4`, safely nonbinding throughout the later-U1 range.

## k=2

Irving Lemma 3.1 is

\[
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_{\varepsilon,k}
Q\left(
Q^{1/(2k)}L^{(2k-1)/(2k)}M^{1/2}
+L^{(2k-1)/(2k)}M
\right)Q^\varepsilon.
\]

For `k=2` and `M=P/L`, on the oriented Type-II interval this becomes

\[
Q^{5/4}P^{1/2}L^{1/4}+QP L^{-1/4},
\]

whose maxima are respectively

\[
\boxed{Q^{5/4}P^{2/3}},\qquad
\boxed{QP^{7/8}}.
\]

Lemma 3.4 gives the Type-I contribution

\[
P+Q^{3/2}P^{1/3},
\]

and Irving's prime-power removal contributes `QP^{1/2+o(1)}` after averaging over q.

## General integer k and sharpness

At the mandatory Vaughan endpoint

\[
L=P^{2/3},\qquad M=P^{1/3},
\]

Lemma 3.1 gives

\[
T_{1,k}=Q^{1+1/(2k)}P^{5/6-1/(3k)},
\qquad
T_{2,k}=QP^{1-1/(3k)}.
\]

The first-term threshold is

\[
B_1(k)=\frac{3(2k-1)}{2(5k-2)},
\]

and the second-term endpoint threshold is

\[
B_{2,\mathrm{end}}(k)=\frac{3k}{2(3k-1)}.
\]

Thus

- `k=1`: first term only reaches `beta<1/2`;
- `k=2`: first term gives `beta<9/16`;
- `k=3`: second endpoint term itself gives exactly `beta<9/16`;
- `k>=4`: the second endpoint threshold is already `<9/16`.

Moreover the second term is globally largest at the balanced end `L=P^{1/2}`, where its threshold is

\[
\frac{2k}{4k-1};
\]

for `k=3` this is only `6/11`. Therefore no fixed integer k can beat the `9/16` wall, and `k=2` is globally optimal for the exact Irving-Lemma-3.1 + standard-Vaughan interface.

## Legality ledger

- Vaughan coefficients are explicitly divisor-bounded in Irving and absorbed into `Q^eps`.
- The two Type-II factor variables may be interchanged because both coefficient slots are arbitrary and the reciprocal phase is symmetric in `lm`.
- Irving explicitly handles the `lm~P` restriction by Fourier analysis; the Route125 application must stay within the already-certified separated/Mellin smooth-weight class. **Guardrail:** do not claim arbitrary nonseparable smooth weights.
- Prime powers cost `QP^{1/2+o(1)}` and are harmless.
- Lemmas 3.1 and 3.4 both contain `max_{(a,q)=1}`, so a fixed primitive numerator is certainly legal, and primitive residue variation after exact numerator descent is also absorbed by the max.
- The argument fixes the Goldbach target N throughout; the only theorem average is over q.
- Lemma 3.1 is for fixed integer k; no N-growing k optimization is source-legal.

## Provisional classification

The claimed residual-free extension through

\[
11/20<\beta<9/16
\]

is source-legal on the narrow interface audited here, and `9/16` is a genuine sharp no-go boundary for this precise Irving/Vaughan mechanism. Goldbach remains OPEN.
