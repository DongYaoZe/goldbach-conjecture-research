# G198 TRACE — nonreduced layers in the Maynard corridor

## Session and protocol

- Durable child task: `goldbach-g198-260830`
- New logical session: `s_50b486588a36fc04a0631959`
- Active run: `r_fdc0725bec91ced91a48bbd5`
- Bound from the LWS repo with:
  `$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g198-260830 --session-id s_50b486588a36fc04a0631959`
- Goal-mode plan created and maintained.
- Project writes confined to `outputs/G198/`.
- No Lean/lake command was run.
- No git push/reset/rebase/clean was run.

The workspace already contained extensive unrelated modified/untracked research state before G198 writes. I did not edit, delete, reset, or clean any of it.

## Task read

`tasks/G198.md` asks only about `(a,N)>1` inside the proposed Route097 factorable corridor, with exact gcd extraction, reduced residue/modulus, factor scales, fixed-target divisor aggregation, and a decision between reduction and genuine obstruction. It explicitly forbids mixing this question with the inconvenient-factorization complement.

## Project sources read independently

Required/direct context:

1. `00_RESEARCH_PROTOCOL.md`
2. `tasks/G198.md`
3. `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`
4. `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`
5. `synthesis/PARENT_ROUTE_094_certified_symmetric_coordinate_phase_diagram.md`
6. `synthesis/PARENT_ROUTE_097_Maynard_factorable_modulus_corridor_candidate.md`
7. `outputs/G183/RESULT.md`
8. `outputs/G183/TRACE.md`

Additional exact-identity / audit context:

9. `synthesis/PARENT_ROUTE_086_symmetric_two_Mobius_coupled_minor_coordinate.md`
10. `synthesis/PARENT_ROUTE_011_high_k_BV_wedge.md`
11. `outputs/G196/RESULT.md`
12. `outputs/G108/RESULT.md`, only the section certifying that Route011 cannot be cited on factor-restricted centered subblocks.

Primary theorem source:

13. `outputs/G127/sources/maynard_III/Uniform.tex`
   - Maynard's definition of the Siegel–Walfisz condition;
   - the explicit note that `mu(n)` satisfies it;
   - Proposition `prpstn:Zhang`;
   - the note after `prpstn:MainProp` that sufficiently below-square-root modulus ranges follow from Bombieri–Vinogradov.

## Source hashes

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- G198 task: `33d475b3efebe559ef3ab1efc5f46fcad7583cf1c75501050848609da57e02dc`
- Route086: `0d94e1659f8dac15ff571454916a800c0b46fccc340c921f2c9d831caa29d864`
- Route088: `1aad200d0eb6cd86139c06f3ca44b0bb3731e89cdb2b69de58c492b7bd4ee9f6`
- Route093: `128caf4a9645969dd7a3d75da0d3c511c21621f76d4bdf28b82a23435d2419e1`
- Route094: `c32aa431ffd82800b717d2da38cdb952567312c65ae9a05930904ecf9c703327`
- Route097: `a5ee7904585a68e0ed23e218ef095a754c11f65c991b3f99cab04c56d359347d`
- G183 RESULT: `0114ac8996edde23da74c91014ccfd6bb4e21cbdb8da1b393028bbb40373dd36`
- Maynard primary `Uniform.tex`: `e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`
- Route011: `56c910cee7b10da3cf75c4914817d32ed3beb73878b788d5b01aa1aef37e260c`

## Exact gcd derivation

Start from Route086 on nonzero Möbius support:

\[
ab+cd=N,
\qquad \mu(a)\mu(c)\log b\log d,
\]

inside a fixed-share `d>1` box. Let

\[
g=(a,N).
\]

Since `a` is squarefree, `g` is squarefree. The equation gives `g|cd`. Define

\[
r=(c,g),\qquad s=g/r.
\]

Because `c` is squarefree, no prime of `s` divides `c`, so `s|d`. Set

\[
a=gq,\quad N=gN_0,\quad c=rn,\quad d=sm.
\]

Then exactly

\[
qb+nm=N_0.
\]

This immediately gives the reduced progression

\[
nm\equiv N_0\pmod q,
\qquad q=a/g,
\qquad (q,N_0)=1.
\]

The scales are

\[
q\asymp A/g,\quad n\asymp C/r,\quad m\asymp Dr/g,
\]

and

\[
(qB)\asymp AB/g,\qquad (nm)\asymp CD/g.
\]

Thus the reduced target scale is `N/g` and the additive shares are unchanged.

The Möbius sign is

\[
\mu(a)\mu(c)=\mu(s)\mu(q)\mu(n),
\]

and `(n,g)=1`. The dense coefficient becomes `log(sm)=log s+log m`.

I separately checked the one-prime recursion:

- `p|c`: divide `a,N,c` by `p`;
- `p\nmid c`: the congruence forces `p|d`, and divide `a,N,d` by `p`.

These prime steps commute because `g` is squarefree and recover the `r,s` decomposition.

## Correct centering

The exact reduced principal term is

\[
1_{(nm,q)=1}/\phi(q),\qquad q=a/g.
\]

It is **not** the primitive formula at modulus `a`. The divisibility `g|cd` must be extracted first. This is also why G198 cannot delete arithmetic zero modes: Maynard controls the reduced centered discrepancy only.

## Maynard primary hypotheses and transformed ledger

Write the selected original factorization

\[
a=q_1q_2,
\quad Q_1Q_2=X^{1/2+\delta},
\]

and use `c` as Maynard's SW factor. The primary theorem requires

\[
Q_1^7Q_2^{12}<X^{4-10\epsilon},
\]

\[
X^{2\delta+\epsilon}Q_1<C<X^{1-\epsilon}/Q_1.
\]

Partition the gcd with

\[
g_1=(g,q_1),\quad g_2=(g,q_2),\quad g=g_1g_2.
\]

Reduced factors:

\[
q_1'=q_1/g_1,\qquad q_2'=q_2/g_2,
\]

reduced scale `X'=X/g`, and reduced SW length `C'=C/r`.

I derived the exact identity

\[
(X')^{2\delta'}=X^{2\delta}/g.
\]

Then the three normalized Maynard ratios are:

1. determinant:
   \[
   \frac{(Q_1')^7(Q_2')^{12}}{(X')^{4-10\epsilon}}
   =
   \frac{Q_1^7Q_2^{12}/X^{4-10\epsilon}}
   {g_1^{3+10\epsilon}g_2^{8+10\epsilon}};
   \]
   always improves;

2. lower SW length:
   \[
   \frac{C'}{(X')^{2\delta'+\epsilon}Q_1'}
   =
   \frac{C}{X^{2\delta+\epsilon}Q_1}
   \frac{g^{1+\epsilon}g_1}{r};
   \]
   always improves because `r|g`;

3. upper SW length:
   \[
   \frac{(X')^{1-\epsilon}}{Q_1'C'}
   =
   \frac{X^{1-\epsilon}}{Q_1C}
   \frac{r g_1}{g^{1-\epsilon}}
   =
   R_{up}\frac{r g_1^\epsilon}{g_2^{1-\epsilon}}.
   \]

Only the third can worsen.

Interpretation: only gcd mass taken from Maynard's small factor `q_2` can hurt, and gcd primes that also divide `c` enter `r` and repair the inequality. The worst case is `q_2`-gcd mass landing in `d`.

## SW coefficient after extraction

The reduced Möbius coefficient is

\[
\alpha_g(n)=\mu(n)1_{(n,g)=1}.
\]

Maynard's SW definition already includes a general coprimality parameter `d`. Replacing `d` by `dg` in the known SW estimate for `mu` proves the needed condition for `alpha_g` with an extra `tau(g)^{O(1)}` factor. This is important: I did not assume the modified sequence has a uniform constant independent of `g`.

That divisor loss is harmless after fixed-target summation because the theorem scale is `X/g`.

## Fixed-target divisor aggregation

For fixed `g`, both `r|g` and the split `g_1|g` may vary, giving at most `tau(g)^2` combinatorial sublayers. Including the SW loss yields a fixed power `tau(g)^J`.

The exact aggregate has the crucial weight

\[
\sum_{g|N}\tau(g)^J/g.
\]

Because `g` is squarefree,

\[
\sum_{g|N}\frac{\tau(g)^J}{g}
=\prod_{p|N}(1+2^J/p)
\ll_J (\log\log(3N))^{O_J(1)}.
\]

This is the correct summability mechanism. A naked `tau(N)` bound would not be enough for arbitrary logarithmic saving.

## What if the upper Maynard inequality fails?

Suppose the original Route097 box is a compact/fixed-margin theorem box, so

\[
R_{up}=X^{1-\epsilon}/(Q_1C)\ge X^\kappa
\]

for some fixed `kappa>0`. Failure after reduction forces

\[
g_2^{1-\epsilon}>R_{up}r g_1^\epsilon\ge X^\kappa,
\]

hence

\[
g\ge X^{\kappa/(1-\epsilon)}.
\]

I then bounded the **whole** reduced layer without any distribution theorem.

For fixed `n,m`, the equation `qb=N_0-nm` has at most `tau(N_0-nm)=X^{o(1)}` factor pairs. The number of `(n,m)` states is `CD/g\asymp X/g`. Thus the physical part is `X^{1+o(1)}/g`. The principal part has the same scale using `sum_{q~Q}1/phi(q)<<loglog X`.

Since every failing `g` is a fixed power of `X`, even after all divisor patterns the total is `X^{1-\kappa'+o(1)}`, hence `O_A(X/log^A X)` for all fixed `A`.

So transformed-Mayard failure is harmless.

## Low-modulus check

The reduced modulus/square-root ratio is exactly

\[
\frac{A/g}{\sqrt{X/g}}=X^\delta/\sqrt g.
\]

Thus if

\[
g\ge X^{2\delta}(\log X)^{2B},
\]

then the reduced modulus is below `sqrt(X/g)/(log X)^B`. This is the ordinary BV region. Maynard's source itself notes that sufficiently below-square-root cases of the analogous Type-II proposition follow from Bombieri–Vinogradov.

I did **not** cite the whole Route011 theorem on the factorable gcd subpacket. G108 explicitly shows that Route011's centered whole-block statement is not monotone under arithmetic restriction. Only the underlying low-modulus/BV discrepancy input is transferable here; principal terms stay retained.

## Exact awkward witness

To test whether “Maynard or BV covers every layer” is literally true, I used the G183 witness

\[
t=21/40,\quad \rho=37/80,\quad Q_2=X^{1/16}
\]

and `epsilon=1/1600`.

The original upper slack exponent is `19/1600`. Take a prime

\[
p|N,\quad p|q_2,\quad p|d,\quad p\nmid c,
\quad p\asymp X^{1/50}.
\]

A local exact-rational Python sanity check gave:

- reduced Maynard upper condition: **fails**;
- reduced modulus exponent relative to `X'=X/p`:
  \[
  101/196=0.515306\ldots>1/2,
  \]
  so not yet BV;
- determinant slack increases from `1/160` to `1331/8000`;
- lower SW slack increases from `19/1600` to `2551/80000`;
- layer scale is `X/p=X^{49/50}`.

Therefore the two-black-box dichotomy is false, but the intermediate layer is fixed-power negligible. This was the decisive hostile test.

## Scope discipline

I deliberately did **not** analyze:

- prime/rough/inconvenient factorization complements of Route097;
- G197's complement-density issue;
- complete-shell zero-mode deletion beyond stating Route093's restriction.

Those are outside G198.

## Final conclusion reached before writing RESULT

Within every fixed-margin factorable Route097 box:

- exact nonreduced gcd extraction produces a reduced residue modulo `a/g` at target `N/g`;
- determinant and lower Maynard inequalities improve;
- the upper Maynard inequality is the only possible loss;
- if it survives, Maynard gives arbitrary-log discrepancy saving and the fixed-target divisor sum is harmless because of the `1/g` weight;
- if it fails, the gcd is power-sized and the entire layer is power-negligible;
- sufficiently large gcd also lies in the ordinary low-modulus/BV overlap;
- no new nonreduced obstruction remains;
- reduced principal terms are retained for Route093 recombination.

Goldbach remains open.

## Final validation

- `git diff --check -- outputs/G198` passed with no diagnostics.
- `secret_scan` on `outputs/G198/*.md` returned no findings.
- Owned output directory contains exactly `RESULT.md` and `TRACE.md`.
- Final `RESULT.md` SHA-256:
  `707bb5b71e9937dae390d02f9100b6e04cbe455b2ef0996f379039171bbe5d3a`
- Durable completion reference prepared as:
  `sha256:707bb5b71e9937dae390d02f9100b6e04cbe455b2ef0996f379039171bbe5d3a`

## Durable completion

The first `child-complete` attempt was blocked by stale LWS spawn `spawn_5cca2b669ea044a9` in `ARMED`. The record had no HWND, browser PID, conversation URL, or worker ID, so it had no recorded external side effect. The public read-only reconciler exposed an LWS transition bug by attempting the disallowed `ARMED -> RECONCILE_REQUIRED` transition. I did not open a browser or resend the prompt.

LWS's own registry transition table explicitly permits `ARMED -> FAILED`. After asserting all four external-side-effect fields were null, I terminalized only that stale spawn through the LWS `Registry.update_child_spawn_attempt` API with a diagnostic reason. The subsequent documented `child-complete` command succeeded.

Final durable state:

- `durable_task_status=completed`
- `legacy_task_state=COMPLETED`
- `generation=0`
- `protocol_revision=1`
- `completion_ref=sha256:707bb5b71e9937dae390d02f9100b6e04cbe455b2ef0996f379039171bbe5d3a`
