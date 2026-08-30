# G127 TRACE

## Session / task binding

- New Local Shell logical session: `s_f963619c5a86ddfd5c59177a`.
- Goal run: `r_cf89b91163055435e6b66782`.
- Durable child task: `goldbach-g127-260829`.
- Binding succeeded from the LWS repository with repository-local `PYTHONPATH=src`:
  `python -m lws child-bind-session goldbach-g127-260829 --session-id s_f963619c5a86ddfd5c59177a`.
- All writes were restricted to `outputs/G127`.

## Protocol / packet / parent audit reads

Read:
- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G127.md`.
- `outputs/G114/RESULT.md`.
- `outputs/G117/RESULT.md`.
- `synthesis/PARENT_ROUTE_067_wright_large_residue_correction.md`.

Scope held fixed: residue dependence only; no reflected-quotient/coefficient concession.

## Runbo source trace

Primary cached source: `outputs/G38/runbo_li_2602.20917.txt`.

Key locations inspected:
- line ~86: global convention that nonzero integer `a` is fixed;
- Theorem 1.1, lines ~214–227: two bilinear inequalities and “fixed a” theorem statement;
- lines ~7270 onward: Theorem 4.12 plus explicit statement that it combines with Maynard [28], Theorem 1.1, to imply Runbo Theorem 1.1;
- Theorem 4.12 proof, lines ~7332–7359: direct uses of Lemmas 2.12, 2.11, 2.16, 3.5, 3.8, 3.9;
- Lemma 3.5, lines ~3111–3132: import of Maynard [28], Proposition 8.2, followed by Runbo's note that Maynard [30], Propositions 5.1 and 5.3, can also be used, with his stated `Q1 Q2 < x^0.501` reason for not using them globally;
- Lemma 3.9, lines ~3215–3223: import of Maynard [28], Proposition 7.3;
- bibliography lines ~8885–8887: [28]/[29]/[30] mapped to Maynard I/II/III.

Finding: the Runbo-new Theorem-4.12 branch is not required at the root `pu=x^(1/2)`: Maynard I's third inequality is automatically nonbinding there.

## Maynard I primary-source acquisition and audit

No local Maynard-I primary source was found by repository search.  Fetched arXiv:2006.06572 source **only into** `outputs/G127/sources/` and extracted `Fixed.tex` there.

Inspected in `outputs/G127/sources/maynard_I/Fixed.tex`:
- Theorem 1.1 source statement: lines 118–129.
- global fixed-`a` convention: line 736.
- introduction's explicit warning that DI/Kuznetsov requires `a` fixed (or a small power): line 106.
- theorem reduction to TypeII/sieve/4-prime/3-prime propositions: lines 801–1015.
- Proposition 7.3 (`4Primes`): lines 866–872 and proof lines 1623–1701.
- Proposition 8.2 (`Zhang`): lines 1110–1124.
- Proposition 8.3 (`TripleRough`): lines 1144–1160 and proof lines 4531–4573.
- away/near balanced Type-II reduction: lines 1413–1596.
- Lemma `BFI0`: lines 3980 onward, especially line 3991 with `R <= 10 a N/(QE)`.
- Lemma `NewBFI`: lines 4447 onward, especially line 4457 with uniform range `R << KL/(EQ)`.

Root algebra checked after factor-name swap:
- source `Q1 Q2^2` -> `p u^2`, exponent `1-pi`;
- source `Q1^12 Q2^7` -> `p^12 u^7`, exponent `7/2+5pi`, giving `pi<1/10`;
- source `Q1^20 Q2^19` -> `p^20 u^19`, exponent `19/2+pi`, hence nonbinding near `pi=1/10`.

First genuine fixed-residue use identified:
- `TripleRough` -> `BFI0` creates residue-dependent auxiliary range proportional to `a`;
- `NewBFI` only controls the corresponding range without a growing `a` factor;
- fixed `a` is therefore used to absorb that factor into an implied constant.

## Maynard III primary-source audit

Extracted repository-local `literature/maynard_2006.08250_source.tar` only into `outputs/G127/sources/maynard_III/`; inspected `Uniform.tex`.

Key source statements:
- Proposition 5.1 (`MainProp`), lines 337–347: full `sup_(a,qr)=1` uniform Type II with strong `log^-A` error.
- Proposition 5.3 (`Zhang`), lines 397–408: compatible residue suprema, same `Q1^7 Q2^12 < x^(4-...)` geometry, strong `log^-A` error.
- Proposition 5.4 (`Triple`), lines 420–433: full residue supremum but arbitrary small factor must satisfy `M < R/(...)` and `M < Q^(1/2)/(...)`.
- comment line 439: proposition is only just sufficient when `M~R~x^(1/10)`.
- proof of uniform two-factor prime theorem, lines 833–909: residual `m<x^(1/10)`; moduli lacking an extra convenient divisor are paid only with a weak error, explaining why the theorem is not a full arbitrary-log BV extension.
- proof of almost-uniform strong theorem, lines 918–951: obtains strong error by imposing a three-factor modulus structure plus compatible residue family.

Upgrade check for a common Goldbach integer `A0`:
- In Proposition 5.3 choose `b=A0 (mod q1)` and then `a=A0 (mod q1 q2)`.  This lies inside the displayed suprema for every coprime modulus pair, with no bound on the integer representative.
- Thus the balanced step producing the 1/10 boundary is genuinely growing-residue compatible.

Global failure check:
- Proposition 5.4 requires the residual arbitrary factor to be smaller than the convenient modulus factor `R` up to losses.
- For generic `p=x^pi` with `pi<1/10`, the prime decomposition can leave a residual factor up to `x^(1/10)`, which is larger than `p` if `pi` is appreciably below `1/10`.
- Hence the cited uniform inputs do not reproduce the full old two-factor strong-error theorem throughout the whole root region.

## Maynard II check

Primary cached text `outputs/G38/maynard_2006.07088.txt` checked.
- Theorem 1.1 uses a fixed integer `a` and triply well-factorable weights.
- Runbo [29] is not cited by the direct Theorem-4.12 lemma chain; it appears only in a general literature sentence there.
- Therefore no Maynard-II uniform-residue escape was omitted.

## Final classification

`PARTIAL`.

- `REMOVABLE` at the critical balanced Type-II / 1/10 exponent step via Maynard III Proposition 5.3.
- `ESSENTIAL` in the currently cited full old two-factor prime-theorem closure because Maynard I's BFI/TripleRough branch genuinely absorbs a fixed residue and Maynard III does not replace every required regime with the same two-factor strong-error interface.

No Lean/lake. No push.

## Final result hash

- SHA-256 `RESULT.md`: `feec7eb0efc735fa52b2fc0165256d373808779fb67c195cf652c5d9e39a03f9`
