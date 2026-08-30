# G441 TRACE — independent Irving Lemma 3.1 / Vaughan barrier audit

Date: 2026-08-30
Durable child: `goldbach-g441-260830`
Logical session: `s_52e2beefe86a13b4d4ba6ba7`

## Fence

Task requires an independent audit and explicitly forbids reading `outputs/G436/*` until `PROVISIONAL.md` is frozen. That embargo has been respected throughout the derivation recorded below. Parent synthesis notes were allowed; Route187 was read only as the parent statement of the candidate to be tested, not as G436's proof.

No Lean/lake command was run. No push was performed. All G441 writes are under `outputs/G441`.

## Primary source

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 (29 Jan 2013).

Local primary PDF: `outputs/G423/sources/irving2013.pdf`, SHA-256 `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.
Text extraction: `outputs/G423/sources/irving2013.txt`, SHA-256 `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.
Primary-page images already present in `outputs/G439/sources/irving_p6.png` and `irving_p10.png` were visually inspected. Page 6 gives the exact Lemma 3.1 bound/proof; page 10 gives Lemma 3.4 and Irving's Vaughan decomposition/ranges.

## Exact source statements used

Irving Section 3 defines

`W = sum_{l~L,m~M,(lm,q)=1} alpha_l beta_m e(a overline{lm}/q)`

with arbitrary complex `alpha_l,beta_m` bounded by 1; Type I means `beta_m=1`.

Lemma 3.1, literal hypotheses `1 <= L,M <= Q`, fixed integer `k>=1`, gives

`sum_{q~Q} max_{(a,q)=1}|W_{a,q}|`
` <<_{eps,k} Q( Q^{1/(2k)} L^{(2k-1)/(2k)} M^{1/2}`
`                  + L^{(2k-1)/(2k)} M ) Q^eps.`

The proof explicitly extends the `l`-sum to all residues modulo `q`, using `L<Q` on the theorem-facing fixed-margin cells.

Lemma 3.4, for Type I (`beta_m=1`), has no `L,M<=Q` hypothesis and gives

`sum_{q~Q} max_{(a,q)=1}|W_{a,q}| << (LM + Q^{3/2}L)Q^eps`.

Section 4 states explicitly:

- replace the prime indicator by `Lambda`; prime powers cost `O_eps(x^{1/2+eps})` per modulus;
- remove `log p` by partial summation at `x^eps` cost;
- use Vaughan with `U=V<=x^{1/3}`;
- Type I initially has `L<=U^2`, Type II `U<=L<=x/U`;
- since `U^2<=x/U`, Type-I pieces with `U<=L<=U^2` may be treated as Type II;
- hence it suffices to treat Type I `L<=U` and Type II `U<=L<=x/U`;
- the coefficients are divisor-bounded and are absorbed into the `Q^eps` factor;
- the condition `lm~x` can be removed from Type II by Fourier analysis, and inserted in the Lemma-3.4 Type-I proof.

## Residual-free Route125 specialization

Set

`Q=N^{1/2}`, `P=N^beta`, `r=1`, `tau=beta`.

The theorem-facing prime average is the Irving-type family

`sum_{q~Q} max_{(a,q)=1}|S_q(a;P)|`

up to the already-certified Route125 separated smooth/material weights and subpower restoration factors.

Take the maximal Vaughan choice `U=P^{1/3}`. Then it suffices to handle

- Type I: `L<=P^{1/3}`, `LM~P`;
- Type II: `P^{1/3}<=L<=P^{2/3}`, `LM~P`.

For Type II, the phase and coefficient hypotheses are symmetric in the two factor variables: both coefficient arrays are arbitrary divisor-bounded arrays after normalization. Thus we may swap the factor names and orient the larger factor as `L`. Consequently it suffices to take

`P^{1/2} <= L <= P^{2/3}`, `M~P/L`,

so `P^{1/3}<=M<=P^{1/2}`.

Lemma 3.1 requires `L,M<=Q`. The largest theorem-facing length is `P^{2/3}`, hence the exact source-length condition is

`P^{2/3}<=Q`, equivalently `P<=Q^{3/2}`.

With `Q=N^{1/2}` this is `beta<=3/4`, safely satisfied with a fixed power margin throughout the later-U1 range `beta<7/12`.

## k=2 derivation

Lemma 3.1 with `k=2` gives

`Q^{5/4} L^{3/4}M^{1/2} + Q L^{3/4}M`.

Using `M=P/L` on `P^{1/2}<=L<=P^{2/3}`:

first term `=Q^{5/4} P^{1/2}L^{1/4}`, increasing in `L`, hence

`<= Q^{5/4}P^{2/3}`;

second term `=QP L^{-1/4}`, decreasing in `L`, hence

`<= QP^{7/8}`.

Type I from Lemma 3.4 gives, because `LM~P` and `L<=P^{1/3}`,

`P + Q^{3/2}P^{1/3}`.

Prime powers contribute after the q-average

`QP^{1/2+o(1)}`.

Therefore the reopened Irving/Vaughan packet is

`Q^{5/4}P^{2/3} + QP^{7/8} + Q^{3/2}P^{1/3} + P + QP^{1/2}`

times `N^{o(1)}`.

In N-exponents the five terms are

`5/8+2beta/3`, `1/2+7beta/8`, `3/4+beta/3`, `beta`, `1/2+beta/2`.

The first is binding and is `<1` exactly for `beta<9/16`; the second allows `beta<4/7`; the others are harmless throughout `beta<7/12`. At `beta=9/16`, the first term is exactly of power scale `N`, and the source carries `N^{o(1)}` losses rather than a negative log power. Thus the equality collar is not proved.

## General-k sharpness

For arbitrary fixed integer `k>=1`, Lemma 3.1 on the oriented Type-II interval gives

`T1(k)=Q^{1+1/(2k)} P^{1/2} L^{1/2-1/(2k)}`,
`T2(k)=QP L^{-1/(2k)}`.

The first is maximal at the mandatory Vaughan endpoint `L=P^{2/3}`, `M=P^{1/3}`:

`T1_endpoint(k)=Q^{1+1/(2k)}P^{5/6-1/(3k)}`.

At that same endpoint,

`T2_endpoint(k)=QP^{1-1/(3k)}`.

The `T1` endpoint threshold is

`beta < B1(k)=3(2k-1)/(2(5k-2))`.

The `T2` endpoint threshold is

`beta < B2,end(k)=3k/(2(3k-1))`.

Thus:

- `k=1`: `B1=1/2`, already worse;
- `k=2`: `B1=9/16`, while `B2,end=3/5`; gives the candidate wall;
- `k=3`: `B1=15/26>9/16`, but `B2,end=9/16` exactly, so it cannot cross the wall even at the mandatory endpoint;
- every `k>=4`: `B2,end<=6/11<9/16`, strictly worse.

The full Type-II interval is even more restrictive for `k>=3`, because `T2(k)` is maximal at `L=P^{1/2}`. Its global threshold is

`B2,global(k)=2k/(4k-1)`, giving `6/11` at `k=3` and decreasing toward `1/2`.

Hence no fixed integer `k` in Irving Lemma 3.1 beats `beta=9/16` under standard Vaughan with `U<=P^{1/3}`. `k=2` is globally optimal for this precise interface. Allowing `k` to grow with N is not licensed by the source: Lemma 2.3/Lemma 3.1 are stated for fixed k and the implied constant depends on k.

## Weight/coefficient/source-legality ledger

1. **Vaughan coefficients:** source explicitly says they are divisor-bounded and absorbed into `Q^eps`.
2. **Orientation:** Type II has arbitrary coefficient arrays in both slots, phase `overline{lm}` and coprimality `(lm,q)=1`, so factor swapping is legal.
3. **Smooth weights:** Irving explicitly permits Fourier removal/insertion of `lm~P`; Route125 only needs its already-certified separated/Mellin smooth class. Partial summation/Mellin separation converts these to Irving dyadic coefficient arrays at `N^{o(1)}` cost. No claim is made for an arbitrary nonseparable unspecified weight.
4. **Prime powers:** source gives `P^{1/2+eps}` per modulus; q-summing gives `QP^{1/2+o(1)}`, harmless.
5. **Numerator:** Lemmas 3.1 and 3.4 contain `max_{(a,q)=1}`, so a fixed primitive numerator, or a q-dependent primitive residue after exact descent, is legal. On nonprimitive material layers one must first use the separately certified exact numerator-gcd descent; the current narrow audit does not re-prove those outer layers.
6. **Fixed target N:** the theorem is pointwise in the numerator family after the max and averages only over q; it does not average the Goldbach target. Thus fixed N is not lost.
7. **Length condition:** literal Type-II `L,M<=Q` induces `P<=Q^{3/2}` and is satisfied in the claimed beta range.

## Independent provisional verdict

Before reading `outputs/G436/*`, the source audit returns **PASS**, with one wording guardrail: smooth weights must be the controlled Route125 separated/Mellin class, not arbitrary two-variable weights. The strict source-interface range is

`11/20 < beta < 9/16`

for the residual-free later-U1 atom when combined with its inherited lower endpoint, and `9/16` is genuinely the sharp no-go wall of Irving Lemma 3.1 + standard Vaughan `U<=P^{1/3}`. Equality is not included.

`PROVISIONAL.md` will now be frozen before any G436 artifact is opened.

## Post-freeze comparison and final validation

`PROVISIONAL.md` was then made read-only and hashed **before** opening G436:

- provisional SHA-256: `f6121a78bca96637575888ad701e6e829d947764ed53133ce4b95535891ed10c`;
- attributes: `ReadOnly, Archive`.

Only after that freeze were `outputs/G436/RESULT.md` and `TRACE.md` read. G436 RESULT SHA-256 was `f401eaf330db4bdbf32fd2b52b934515ea53a4b425801b35dcde7c3094c63ca1`.

Comparison result: **PASS**. G436 independently has the same Vaughan ranges, larger-factor orientation, literal `L,M<=Q` condition, `P<=Q^{3/2}` gate, k=2 terms, Type-I terms, prime-power term, strict `beta<9/16` boundary and general-k no-go. Its explicit nonprimitive numerator-descent argument was separately checked algebraically and is correct; the theorem-good and trivial-good gcd layers overlap because `beta<7/12<3/5`.

Final wording guardrails retained in G441 RESULT:

1. smooth weights mean the certified Route125 separated/Mellin/partial-summation class, not arbitrary nonseparable weights;
2. sharpness means the precise Irving-Lemma-3.1 + Irving symmetric Vaughan `U=V<=P^{1/3}` architecture, not every conceivable prime decomposition.

Final scope/quality audit:

- exact files under `outputs/G441`: `PROVISIONAL.md`, `RESULT.md`, `TRACE.md` only;
- strict UTF-8 decode: PASS; no U+FFFD;
- `git diff --check -- outputs/G441`: PASS;
- `secret_scan outputs/G441/*.md`: no findings;
- `RESULT.md` frozen read-only;
- final RESULT SHA-256: `f835d4457ce14095c3cca12f633928cb0f749c236caed390f637aa0d4daa0981`.

Goldbach remains OPEN.
