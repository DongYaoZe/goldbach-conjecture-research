# G632 TRACE — direct M2 CRT-stable weighted reciprocal-prime attack

Date: 2026-08-31
Durable child: `goldbach-g632-260831`
Logical session: `s_9c9110d5b7676bcef34f1d70`

## Scope and protocol

Worked only for G632 and wrote only under `outputs/G632`. No Lean/lake and no push. The task was treated as an adversarial theorem-attachment audit: preserve the exact M2 Möbius/CRT structure as long as possible, quantify every saving against the full harmonic length `H`, and do not promote literature statements unless the primary source was inspected directly.

## Project inputs read

The derivation was reconstructed from the task packet and the hostile-certified M2 route chain, especially Routes249/268 and the negative ledger Route285/G614. Supporting packet/localizer bookkeeping was checked against G566, G571 and G600. The exact primitive face is the squarefree reciprocal packet with both prime factors retained and the Möbius sign on the reduced modulus; the full descendant family must preserve the G571 gcd/descent corrections rather than silently reverting to the primitive face.

The scale convention used throughout was

- `Q = N^{1/2}` for the reduced M2 modulus scale,
- `P = Q^β`, `4/7 < β < 7/12`, for each prime factor,
- `H = Q/P^2 = Q^{1-2β}` for the harmonic variable,
- `p_1 p_2 ~ P^2`.

## Main derivation

### 1. Preserve `mu(d)` before absolute values and group the two primes

On a legal separated Route125/249 tensor, the primitive reciprocal core can be placed in Bettin–Chandee form by taking the grouped semiprime variable `x=p_1p_2` as one denominator variable while retaining `d` as the other reciprocal variable and `h` as the additive numerator variable. This is materially stronger than first taking a pointwise or single-modulus absolute value, because the signed `mu(d)` coefficient remains an admissible coefficient sequence.

Substitution into the primary Bettin–Chandee theorem gives the dominant fixed-power bound

`Q^(18β/5 + 3/20 + o(1))`.

Relative to the trivial packet scale this corresponds to a saving

`Q^(2β/5 - 3/20) = H^κ(β)`,

with `κ(β)` decreasing from `11/20` at the lower M2 endpoint to `1/2` at the upper endpoint. Thus this route genuinely improves the G614 `H^(1/2)` baseline on the interior/lower part of M2, but never supplies a full factor `H`.

The missing factor after this attachment is

`Q^(8β/5 - 17/20)`.

At `β=4/7` the deficit is `Q^(9/140)`; at `β=7/12` it is `Q^(1/12)`. Hence there is a uniform fixed-power gap throughout the open M2 strip.

### 2. Exact CRT factor split with Wright I

I next forced a genuine factorization `d=rs`, kept the complementary CRT weight, and matched the resulting reciprocal form to Wright I's fixed-`R` trilinear Kloosterman-fraction theorem. This is a legitimate test because the theorem accepts a fixed multiplicative factor in the denominator instead of discarding it.

Writing `s = Q^σ`, every dominant exponent obtained from the theorem is nondecreasing in `σ`; the explicit slopes checked were positive (`5/8`, `1/2`, `1/2`, `7/20`, `1/8` for the relevant terms). Therefore a polynomial complementary factor does not recover the missing harmonic length. The best fixed-power case is the unsplit/small-factor edge, so the CRT split is not a hidden gain source.

### 3. Average over moduli: Irving

Irving's primary Type-II modulus-average lemma was checked directly. It controls

`sum_{q~Q} max | sum_{l~L,m~M} α_l β_m e_q(a overline{lm}) |`

by a family of `2k`-moment bounds. Optimizing the threshold gives `β >= 2k/(4k-1)` for the relevant substitution; already `k=2` meets the lower M2 endpoint `β=4/7` exactly, while larger `k` thresholds move below it but the restored family/harmonic normalization does not produce the required full-`H` saving. Thus Irving confirms that modulus averaging is nontrivial at the boundary but does not close the M2 packet.

### 4. Reciprocity moves Möbius to a physical variable

Used the exact reciprocity identity

`e_d(Nh overline{x}) = e_x(-Nh overline{d}) e(Nh/(dx))`,

with `x=p_1p_2`. This converts the problem into Möbius twisted by a reciprocal trace-type phase modulo the semiprime modulus `x`. The new modulus is `x~P^2` while the `d`-sum has length `Q`, i.e. exponent `Q = x^(1/(2β))`, between `x^(6/7)` and `x^(7/8)` across M2.

This is long enough for prime-modulus trace-function methods, but the exact modulus is a product of two primes and the required saving is much larger than the currently certified prime-modulus generic trace-weight saving.

### 5. FKM and Korolev–Shparlinski comparison

Fouvry–Kowalski–Michel's primary trace-weight/Möbius theorem was checked directly. For prime modulus it gives a power saving only once the interval is roughly above the `p^(3/4)` threshold, with smoothed saving `p^{-η}`, `η<1/24`. At the two M2 endpoints the available exponent is only about `1/48` to `1/56` in the relevant normalization, whereas the reciprocal route would need about `p^{-1/8}` to `p^{-1/7}`. It is therefore quantitatively insufficient even before the composite-modulus problem.

Korolev–Shparlinski improves the length threshold to `p^(1/2+ε)` for prime-modulus nonexceptional trace functions, but the displayed theorem gives only logarithmic saving `N log log p / log p`. That cannot replace the fixed-power factor still missing from M2.

### 6. New 2026 composite-modulus Kloosterman results

Because the reciprocity route naturally creates the composite modulus `p_1p_2`, I audited Pascadi's non-abelian amplification work and Blomer–Pascadi's 2026 all-moduli bilinear Kloosterman bounds directly from the primary arXiv sources.

These theorems are genuinely strong for bilinear forms in complete Kloosterman sums `S(am,n;c)`, including composite moduli. However our physical reciprocal sum is not already in that interface. Completing the `d` variable produces a full additive dual `k mod c`; Parseval gives `||hat{mu 1_I}||_2 ~ (cQ)^(1/2)`. Substituting the resulting lengths (`M~c`, `N~H`, up to symmetry) into the newest all-moduli bound restores the completion cost and gives no net fixed-power recovery of the missing `H` factor. This is therefore a valuable downstream theorem but not a direct G632 closure.

Wright II was also inspected: its subdyadic gain requires the relevant variables to lie in genuinely shorter intervals/congruence-class segments. The exact M2 semiprime/Möbius packet does not supply that hypothesis for free, so no positive attachment was promoted.

## Primary sources cached and checked

The following source archives/texts were downloaded under `outputs/G632/sources` and inspected directly:

- Bettin–Chandee, arXiv:1502.00769. Archive SHA256 `2755E3FDBF4F5E12E5EC1763FB3FCFFF2BFC5D5874657E8A105FCE8BC49CBB22`.
- Irving, arXiv:1301.6372. Archive SHA256 `4D845EB908844A157488A02B610521381B1CE4B3638F2C26CFA861AA4B2775B5`.
- Wright I, arXiv:2604.25177. Archive SHA256 `DC6D5309D2A5CFC87E6F5FD02D1A39855683FB15E330928E46B39E053917A3E2`.
- Wright II, arXiv:2608.27732. Archive SHA256 `493E1E72FD66DCE080F5E24CEF7F358AE729E270BB65BEC53B568F117477EEE8`.
- Fouvry–Kowalski–Michel, arXiv:1211.6043. Archive SHA256 `49CCB837101096CAF3DD0D435555BF4B0AF731AFE0BCF39529DBFB4DB17C7FDC`.
- Korolev–Shparlinski, arXiv:1804.01337. Archive SHA256 `17989E7B517DDF110FDE93A32C289BA001C57257386CF42E46F08F7740CB1A77`.
- Pascadi, arXiv:2511.08445. Archive SHA256 `22386753C9E4F43DDAA49B2E43CC97E33DBC4F5BF923A63600CA545BC54EC503`.
- Blomer–Pascadi, arXiv:2607.24311. Archive SHA256 `8F4F462836983626796B5C1DAE20C4AFF30C881CADAD4B6795AB54D1F358DE91`.

## Finite/exponent checks

A local exact-rational checker verified:

- endpoint Bettin–Chandee gain and deficit exponents;
- Irving moment thresholds (`k=2` gives `4/7` exactly);
- positivity of the Wright fixed-factor exponent slopes;
- the finite modular reciprocity identity used to move the reciprocal phase from modulus `d` to modulus `p_1p_2`.

No numerical experiment was used as evidence for a theorem-level cancellation claim.

## Claim ledger

1. **Proved algebraically / by direct substitution:** the reciprocity transformation, exponent identities, endpoint deficits, and legal Bettin–Chandee/Wright-I theorem interfaces for separated tensors.
2. **Primary-source theorem attachments:** Bettin–Chandee, Irving, Wright I/II, FKM, Korolev–Shparlinski, Pascadi and Blomer–Pascadi were read from cached primary source text before use.
3. **Negative conclusion:** none of the audited theorem interfaces restores the complete `H` factor on the whole M2 strip.
4. **Positive progress:** preserving `mu(d)` before absolute values and grouping `p_1p_2` improves the previously recorded generic `H^(1/2)` baseline to `H^κ`, with `1/2 <= κ < 11/20` (endpoint limit `11/20`).
5. **Not claimed:** no whole-M2 deletion, no Goldbach proof, and no unproved composite trace-function extrapolation.

## Final verdict

`PARTIAL POSITIVE ATTACHMENT / SHARPENED NO-GO`.

The exact signed packet admits a real but insufficient improvement over the previous `H^(1/2)` barrier. The remaining fixed-power deficit is explicit and survives CRT factor splitting, modulus averaging, reciprocity-to-Möbius trace methods, and completion into the newest composite-modulus complete-Kloosterman machinery.

Goldbach remains OPEN.

## Durable completion

Final frozen `RESULT.md` SHA-256: `9cfeb31179b5546765110d73ddfd3bfbafcc6154ab34df8a980f20469b02039f`.

LWS durable completion succeeded:

`goldbach-g632-260831 -> completed`

Completion reference: `sha256:9cfeb31179b5546765110d73ddfd3bfbafcc6154ab34df8a980f20469b02039f`.
Legacy task state: `COMPLETED`.

Final workspace checks: `git diff --check -- outputs/G632` clean; RESULT hash rechecked exactly; RESULT marked read-only; stray relative TRACE copy removed after path correction; no push and no Lean/lake.
