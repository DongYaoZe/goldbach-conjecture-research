# G887 TRACE — top-conductor quadratic-discriminant pair estimate for I30

Date: 2026-09-01  
Durable task label: `goldbach-g887-260901`  
Logical session: `s_85783068076a988955179a93`

## T00 — assignment and fences

Read `tasks/G887.md` and `00_RESEARCH_PROTOCOL.md` before substantive work.

Task: use the exact I30 discriminant map to attempt a weighted-`q`, DFI-phase-coherent estimate at the top orbital conductor, aiming at the exact missing `Q^{-1}C^{-delta}` / `P^{-1/2-2delta}` relative gain, while retaining both repaired spectra and common `k`.

Hard fences retained:

- fixed adversarial even Goldbach target `N` throughout;
- no target averaging;
- no reuse of physical Möbius/`kappa`/root-number signs after inherited positivity;
- common DFI phase is spent only while still live, before the new pair positivity;
- no Lean/lake;
- no push;
- all writes restricted to `outputs/G887`.

A durable Goal session was started and a five-step plan created.

## T01 — initial ancestry and dependency chronology

Read the maintained I30 chain, including:

- `outputs/G649/RESULT.md`: hostile-certified trimmed I30 common-reciprocal packet and raw/target exponents;
- `outputs/G684/RESULT.md`: exact repaired character/cusp identity;
- `outputs/G743/RESULT.md`, `G748`, `G749`: local normalization repair and mandatory common-`q,r,d,k` coherence;
- `outputs/G792/RESULT.md`: norm-one skew/common-`k` projector and nonseparable DFI pair pretrace;
- `outputs/G793/RESULT.md`: phase-blind Schur/PSD no-go;
- `outputs/G837/RESULT.md`: weighted-q twisted-Ramanujan Bessel theorem;
- `outputs/G838/RESULT.md`: exact common-k discriminant transform and top full-conductor trace;
- `outputs/G839/RESULT.md`, `G840`: scalarization/local-rank no-go;
- maintained Route391 and Route404 parent notes.

At this point:

- G824 had become read-only/hash-valid but is an M2 result, not an I30 premise; it was not used positively.
- G830 final RESULT was not frozen/hash-valid at the dependency gate; it was not used positively.
- G886 was unfinished. Its then-existing diagnostic checker was treated only as provisional orientation and was not cited as a theorem.

The initial frozen endpoint from G838 was

`q^-2 sum_{r,r'} e_q((r-r')d) sum_h W_{r,r'}(h) chi_{C_{r,r'}}(h^2-Delta_{r,r'})`,

with G838 explicitly warning that the `r,r' -> Delta` arithmetic had not been derived at source level.

## T02 — exact pre-repair DFI source object

Traced the route back through G649. The coefficient-preserving DFI split starts from

`s_+ c_+ - s_- c_- - d = 0`

and factors the DFI character exactly as

`e_q(-rd) e_q(r s_+ c_+) e_q(-r s_- c_-)`.

The one-side physical blocks are of the form

`sum_{s,c} alpha_s beta_c V(...) e_q(+- r s c) S(A dbar,k;sc)`,

with the two blocks sharing the same `q,r,d,k`.

This confirmed that any later `r`-dependence in the repaired orbital slopes must be derived rather than assumed.

A first broad PowerShell regex query failed because of an invalid `\p` escape. The search was immediately rerun using `-SimpleMatch`; no mathematical conclusion depended on the failed command.

## T03 — repaired character expansion isolates r

Read frozen G748/G684 in detail. On one repaired side,

`v=q/(q,sc)`, `c=h0*c0`, `S=s*h0`, `(c0,v)=1`,

and the residual DFI phase is

`e_v(alpha_r c0)`

with `alpha_r` a fixed unit times `r`.

Multiplicative Fourier inversion gives exactly

`A_v(chi;alpha_r)=bar chi(alpha_r) tau_v(chi)/phi(v)`.

The subsequent repaired generalized-cusp vector depends on

- primitive parent `chi*` and conductor `d_chi`;
- source-legal level `S*d_chi`;
- cusp numerator `u mod (S,d_chi)`;
- width `w_chi=d_chi/(S,d_chi)`;
- common material index `w_chi*k`;
- all Maaß/holomorphic/Eisenstein and physical localizer data;

but **not on r** after the Gauss coefficient is extracted.

For the plus/minus pair at one common `r`, the two `bar chi(alpha_r)` factors combine into a single product character in `r`. Therefore the common-r sum can be taken exactly before the new positive square, giving the G837 transform

`R_q(d;psi)=q^-1 sum_r^* bar psi(r)e_q(-rd)`

while the complete repaired two-spectrum/common-k vector remains intact.

This is the central new G887 factorization lemma.

## T04 — direct primary Drappeau source replay

The local primary TeX

`outputs/G56/drappeau_src/divtm-siegel.tex`

is not reliably exposed by the text file reader because of encoding, so it was read with a short local Python decoder (`latin-1`) without modifying it.

Directly inspected the primary source around:

- scaling matrix definition;
- generalized-cusp Kloosterman definition;
- same-cusp Lemma extending Deshouillers–Iwaniec;
- source equations labelled `eq:expr-Saa`, `eq:Saa-cond-delta`, `eq:Saa-cond-alpha`.

For source level `L=S*d_chi`, cusp `u/S`, `g=(S,d_chi)`, `w=d_chi/g`, the printed source moduli are

`c=gamma*L/g=gamma*S*w`.

On the self-orbit material indices `m=n=w*k`, the exponential phase becomes

`e(k(alpha+delta)/(gamma*S))`.

Thus the material frequency modulus is exactly

`M=gamma*S`,

proving independently that the repaired width cancels from the discriminant conductor.

Put `t=-alpha-delta mod M`, `kappa=(gamma,u)`, `gamma'=gamma/kappa`, `u'=u/kappa`, `z=gamma+u*delta`.

From Drappeau's second alpha congruence,

`alpha == gamma' inv(u') + u' inv(gamma'+u'delta) mod S gamma'`,

multiplication by `u'(gamma'+u'delta)` gives

`z^2+t*u*z+u^2 == 0 mod M`.

For odd `p^e||M` with `p not|u`, this makes `t^2-4` a square modulo `p^e` after division by `u^2`.

If `p|u`, then `(u,S)=1` forces the p-part of `M` to lie in `gamma`; the first source congruence `alpha*delta ==1 mod gamma*d_chi` gives

`delta^2+t*delta+1 ==0 mod p^e`,

again with discriminant `t^2-4`.

This exact proof was completed before G886 froze.

Current publication status was checked on the web: Drappeau's paper is the 2017 Proceedings of the London Mathematical Society version of record, with no correction/withdrawal affecting the used formula observed on 2026-09-01.

## T05 — independent finite stress test

Created only under `outputs/G887`:

- `CHECKER.py`
- `CHECKER.txt`

The checker verifies:

1. the two primary-source alpha congruences imply the same-cusp quadratic relation and local square class;
2. repaired source width cancels from the material modulus;
3. clean equal-slope CRT examples have square `Delta=4U^2` and simple odd roots;
4. `Q^-1 C^-delta` equals the missing `P^(-1/2-2delta)` at `Q=P^1/2`, `C=P^2`;
5. square discriminant gives the shifted quadratic-character autocorrelation identity.

Output:

```text
PASS Drappeau repaired same-cusp discriminant square-class 110069 136148
PASS repaired width cancellation
PASS clean equal-slope Delta=4U^2 and odd local nondegeneracy 7
PASS Q^-1 C^-delta exponent equals missing P^(-1/2-2delta)
PASS square-discriminant trace = shifted quadratic-character autocorrelation
G887 CHECKER PASS
```

Finite computations are diagnostic only.

## T06 — G886 freezes after independent derivation

After T04/T05, G886 acquired a final RESULT, became read-only and hash-valid:

`b871ee884723054d42eee77839d03057051dd39e31b5e76154f3a50246b629c6  outputs/G886/RESULT.md`.

Only then was the final sibling result read.

It independently confirms and strengthens the G887 source replay:

- Route344 repair does not make the discriminant move with `r,r'`;
- on a fixed clean `O x O` cell, `Delta=4AB` depends on the orbital cell, not on the DFI residues;
- DFI variables remain in the scalar phase/Gauss coefficient;
- width does not inflate the material conductor;
- a fixed cusp numerator is a restricted affine root selector, while coherent cusp recombination restores the full quadratic root count.

This post-derivation comparison removed the earlier speculative `r -> Delta` attack completely.

## T07 — weighted-q attachment and exact power ledger

Frozen G837 proves

`|R_q(d;psi)|^2 <= (q,d)/q`

and, for nonzero fixed physical `d`,

`sum_{q~Q}|R_q(d;psi_q)|^2 << tau(d)=P^o(1)`.

Its vector-valued theorem permits arbitrary downstream `q,d,k` dependence. Therefore G887 inserts the **entire common-k/discriminant vector** as the Hilbert-valued payload and applies the q theorem before any q-family positive split.

This legally removes the ordinary `Q` Cauchy tax while preserving both repaired spectra, common k, cusp labels and the eventual discriminant trace.

Top exponent ledger:

- raw I30 energy `P^(6+o(1))`;
- target `P^(11/2-2delta+o(1))`;
- deficit `P^(1/2+2delta)`;
- top DFI `Q=P^(1/2+o(1))` supplies at most the full `Q^-1=P^-1/2` family restoration;
- top orbital conductor `C=P^(2+o(1))`, so `C^-delta=P^-2delta`;
- exactly `Q^-1 C^-delta=P^(-1/2-2delta)`.

Thus the two requested resources fit perfectly at exponent level and can be ordered legally. The missing issue is solely the second resource.

## T08 — top full-conductor obstruction

Frozen G838 proves all proper-conductor terms are power-small on the clean balanced top cell. The only critical constituent is

`K sum_h W_hat(hK/C) chi_C(h^2-Delta)`, `K~C^1/2`.

After G886's correction, `Delta` is fixed on each repaired orbital cell; it does not vary with `r,r'`. Therefore there is no second DFI/stationary-phase saving hidden in a moving discriminant.

Frozen G837 also has a sharp principal-channel example, so q/r arithmetic alone cannot supply any additional fixed negative P-power uniformly. The residual must come from the h/orbital arithmetic itself or a genuinely new average over the actual moving orbital family.

In the equal-slope clean subfamily the trace is exactly

`chi_C(h-2U) chi_C(h+2U)`,

a short shifted quadratic-character autocorrelation at moving composite conductor.

## T09 — literature/interface raid

Current web/source checks were made for the most obvious possible attachments.

1. Classical Burgess ordinary character sums: cube-free composite versions give power for `sum chi(n)` but do not by themselves transform `chi_C(h^2-Delta)` into an ordinary character sum.
2. Burgess polynomial-character papers (1963/1967): highly relevant historical technology, but no black-box theorem matching the moving composite repaired packet was identified.
3. Modern Burgess bounds for characters evaluated at forms: strongest directly visible statements are prime-modulus / multidimensional form theorems, not the one-dimensional moving composite full-conductor trace required here.
4. Blomer–Pascadi 2026: frozen G838 already directly source-audited the current preprint and proved the dense-bilinear-to-diagonal nuclear-norm mismatch.
5. Separate Kuznetsov/spectral large sieves: forbidden/inadequate because they destroy common k and return coefficient-blind scale.

No external theorem is used positively to claim the missing conductor power.

## T10 — RESULT drafting

Wrote self-contained `RESULT.md` with verdict:

- exact repaired r/product-character factorization: PASS;
- vector-valued weighted-q theorem can keep discriminant payload: PASS;
- full available Q-resource retained: PASS;
- primary same-cusp discriminant replay and width cancellation: PASS;
- `r,r' -> Delta` motion: refuted as a Route344-repair effect;
- full-conductor C^-delta: OPEN;
- I30 and Goldbach: OPEN.

Initial RESULT SHA before final freeze/checks (not yet the frozen completion hash at this trace stage):

`09d93ed8515933cb9826eae8d1a12c4f946a781b5318b032c121e8d9f888f181`.

The final completion section will record the frozen hash and scope/secret/LWS evidence.
