# G277 TRACE

Date: 2026-08-30  
Durable child: `goldbach-g277-260830`  
Logical session: `s_61fce2cbcd48878278f6efff`  
Session run: `r_6deb54dfdeb6c31c38ad27cc`

## Scope / discipline

- Task packet: `tasks/G277.md`.
- Child write scope: only `outputs/G277/`.
- No Lean/lake commands.
- No push.
- No sibling RESULT/TRACE from the current G259–G290 exploration batch was read.
- Parent route/synthesis files explicitly allowed by the task were read independently.
- The project already had extensive pre-existing modified/untracked state. No attempt was made to clean, reset, stage, or alter it.

## Durable-session setup

1. Started a new Local Shell MCP durable logical session in Goal mode.
2. Session id: `s_61fce2cbcd48878278f6efff`.
3. Active run id: `r_6deb54dfdeb6c31c38ad27cc`.
4. Bound it to `goldbach-g277-260830` with
   `python -m lws child-bind-session goldbach-g277-260830 --session-id s_61fce2cbcd48878278f6efff`
   from the LWS repository with `PYTHONPATH=src`.
5. Initial PowerShell environment-assignment syntax was mangled by the wrapper; retried with `cmd /c set PYTHONPATH=src&&...`, which succeeded. This did not touch the Goldbach workspace.

## Sources read

### Project protocol/task

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G277.md`

### Parent routes / project sources

- `synthesis/PARENT_ROUTE_111_centered_Mobius_BV_square_root_collar.md`
- `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`
- `synthesis/PARENT_ROUTE_117_affine_two_Mobius_TypeII_core.md`
- `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`
- `synthesis/PARENT_ROUTE_120_selector_zero_moment_but_first_log_moment_revives.md`
- `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`
- `synthesis/PARENT_ROUTE_122_quantitative_polynomial_uniformity_near_miss.md`

The older child results `outputs/G116/RESULT.md`, `outputs/G117/RESULT.md`, `outputs/G118/RESULT.md`, `outputs/G120/RESULT.md`, `outputs/G121/RESULT.md`, and `outputs/G122/RESULT.md` were also inspected before the route-number/synthesis distinction was made explicit. These are older project sources, not independent-duplicate siblings of G277. The mathematical argument in G277 relies on the parent synthesis statements listed above, not on those older-numbered child files.

### External theorem source inspected

Local PDF:
`literature/murty_vatwani_chowla.pdf`

Extracted bibliographic page and printed p. 115 containing Proposition 3:

- M. Ram Murty and Akshaa Vatwani, “A remark on a conjecture of Chowla,” J. Ramanujan Math. Soc. 33 (2018), no. 2, 111–123.
- Proposition 3, p. 115, explicitly attributes the result to Corollary 1 of Siebert–Wolke (Math. Z. 122 (1971), 327–341).
- Verified exact features used in the theorem-interface audit:
  - sum over moduli `q <= x^(1/2)/(log x)^B`;
  - maximum over every residue class `a (mod q)`;
  - maximum over endpoints `y <= x`;
  - coefficient is the ordinary Möbius function `mu(n)`;
  - arbitrary fixed logarithmic saving after choosing `B=B(A)`.

No finer claim about the original 1971 proof was needed.

## Attack log

### A. Recombine formal selector factors first

Expanded Route118 formally as `q=sh` using `c_R=b_R*h_R`.

Observation: for fixed `q=sh`, the affine inner sum is exactly

`S_q(N) = sum_{dk+qm=N} mu(d)mu(m)log k`,

so it does not depend separately on `s` or `h`. Grouping all pairs with the same actual coefficient `q` gives exactly `c_R(q)`. Therefore gcd stratification by `(d,s)` or `(d,h)` before grouping cannot create a new progression family; after exact reassembly it is Route118 again.

### B. First gcd `(d,q)`

For one nonzero term, set

- `g=(d,q)`;
- `d=g a`, `q=g b`;
- necessarily `g|N`;
- `M=N/g`.

Then `(a,b)=1` and the equation is

`a k + b m = M`.

This is the Route118 actual-modulus coordinate: `m` lies in one residue class modulo `a=d/(d,q)`.

### C. Second gcd with the target

Set

`t=(a,M)`.

Since `(a,b)=1`, the equation forces `t|m`. Write

- `a=t A`;
- `m=t n`;
- `C=M/t=N/(g t)`.

Then

`A k + b n = C`.

On squarefree support:

- `(A,Nq)=1`;
- `(t,q)=1`;
- `(n,t)=1`;
- `(A,b)=(A,C)=1`;
- `mu(d)mu(m)=mu(g)mu(A)mu(n)`.

Thus the `t` Möbius sign cancels exactly.

This yielded the exact normal form recorded as equation (9) in RESULT.md.

### D. Apparent primitive-modulus opportunity

The new congruence is

`n ≡ C b^{-1} (mod A)`

and is primitive because `(A,Cb)=1`.

The `n` length is about `Y=N/(q t)`. Naively, if the coefficient were only `mu(n)`, one would hope for BV up to `A <= sqrt(Y)/log^B`, an apparent `sqrt(t)` gain compared with writing the Route118 threshold in terms of `A`.

### E. Exact obstruction to that gain

The exact coefficient is not `mu(n)` but

`mu(n) 1_{(n,t)=1}`.

Using

`1_{(n,t)=1} = sum_{e|(n,t)} mu(e)`,

and CRT with `(A,t)=1`, each `e|t` produces an ordinary Möbius progression modulo `A e`.

Therefore the exact actual-modulus family reaches `A t = a = d/(d,q)`. If one applies Murty–Vatwani Proposition 3 only after this exact resolution, the quotient coordinate does not buy a larger legal range. In fact, because the rescaled length is only `Y=X_q/t`, termwise treatment of all `e|t` is potentially stricter than the original Route118 application.

The direct original-`m` progression is better: it has length `X_q=N/q`, modulus `a`, and Proposition 3 already allows nonprimitive residues. Hence Route118 is the strongest direct use of that theorem.

### F. Fixed-target stress test

Take `t=1`. The coprimality selector disappears and the primitive modulus is simply the Route118 modulus.

Take additionally `q=1`. Then `g=1`, and `t=1` is exactly `(d,N)=1`. The sum becomes

`sum_{dk+m=N,(d,N)=1} mu(d)mu(m)log k`.

After the square-root BV collar, the hard range `d>sqrt(N)/log^B` remains. There is no gcd left to extract. This is exactly the fixed-target two-Möbius core identified in Routes111/117/121.

Therefore even perfect treatment of every `t>1` cell would not close the target.

## Finite corroboration

Ran an in-memory Python checker (no project file created) comparing:

1. the original
   `S_q(N)=sum_{dk+qm=N} mu(d)mu(m)log k`, and
2. the fully gcd-stratified formula with `g,t,A,n`.

Test range:

- all even `20 <= N <= 80`;
- all `1 <= q < min(12,N)`.

Result: `all finite gcd-stratification checks passed`.

This is corroboration only; RESULT.md gives the algebraic bijection and sign identity.

## Conclusion reached

Verdict: negative certificate.

Reusable content:

1. exact `q=sh -> q` recombination no-go;
2. exact two-stage gcd normal form;
3. proof that the primitive quotient carries a forced `(n,t)=1` selector;
4. CRT actual-modulus restoration showing no new directly legal Möbius-BV wedge;
5. exact survival of the isolated `q=1,t=1` fixed-target two-Möbius hard atom.

Goldbach remains OPEN.

## Finalization ledger

- `RESULT.md` frozen read-only (`ReadOnly, Archive`).
- Authoritative byte-level SHA-256, independently agreed by PowerShell `Get-FileHash`, Windows `certutil`, and Python `hashlib`:
  `590d8bc3acf001da94fb8b806267d5577f93506a52f7c26c222adeebaba606c0`.
- An earlier provisional freeze assertion used a mismatched expected hash and deliberately failed before durable completion. Re-hashing the unchanged 16,490-byte file by three independent local methods produced the value above; this is the completion hash.
- Final child-owned file set: exactly `outputs/G277/RESULT.md` and `outputs/G277/TRACE.md`.
- `git diff --check -- outputs/G277`: clean.
- `git status --short --untracked-files=all -- outputs/G277`: exactly the two G277 files above.
- Secret scan under `outputs/G277/**`: zero findings.
- Durable child completion is performed only after this ledger, using the frozen RESULT path plus the authoritative SHA-256.
