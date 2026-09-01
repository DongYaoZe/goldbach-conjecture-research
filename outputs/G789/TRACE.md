# G789 TRACE

Date: 2026-09-01 (+08:00)  
Task: `tasks/G789.md`  
Logical session: `s_d2e163d35fdc99d095ab5f46`

## 0. Scope / protocol

G789 was executed as an isolated child. All task-owned writes were confined to `outputs/G789`.

Hard rules followed:

- fixed adversarial even `N` throughout;
- no target averaging;
- no Lean/lake;
- no push;
- no mutation of shared synthesis or sibling outputs;
- physical Mobius/Ramanujan/kappa/root-number signs are not reused after positivity;
- finite computation is diagnostic only;
- Goldbach remains open.

No installed Local Shell agent skill was relevant to this mathematical task.

## 1. Live inputs actually inspected

The workspace root was verified live before work began.

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G789.md`;
- `CURRENT_FRONTIER.md`;
- frozen `outputs/G718/RESULT.md`;
- frozen `outputs/G739/RESULT.md`;
- frozen `outputs/G571/RESULT.md`;
- frozen `outputs/G742/RESULT.md`;
- frozen `outputs/G547/RESULT.md`;
- frozen `outputs/G559/RESULT.md`.

Evidence status checks were performed for G490/G491/G571/G742; their read-only status and hashes were consistent with the project convention. G718/G739 were already frozen/hash-validated in the live workspace.

No unfinished sibling result was promoted to evidence.

No external theorem was needed positively, so no web/source import was used.

## 2. First conflict found

G739 starts from the frozen G712 gcd-one composite core. G718 later hostile-refuted G712's full state collapse because the exact inducing-lift mask `(h,s)=1` produces a Ramanujan state and changes the common-frequency bookkeeping.

Therefore G789 did not attempt to patch G739 by simply replacing a symbol. The active-subset decomposition had to be rebuilt on G718's true incidence modulus.

## 3. Clean G718 reparameterization

From G718, for a clean mask-aware state:

- `q=s r`;
- `r=v d`;
- `j=v k`;
- `g=(s,k)`;
- `w=s/g`;
- `k=g ell`.

Then

- `G=(q,j)=v g`;
- `q=G w d`;
- `(ell,w d)=1`;
- true incidence modulus is `d`;
- `c_s(k)/phi(s)=mu(w)/phi(w)`.

This already shows why the passive lift factor `w` cannot be inserted into the active incidence modulus.

## 4. Descendant reassembly

G571 supplies the exact no-lift descendant variables. To avoid collision with G739's active-subset letter, the target/numerator gcd is called `A`.

After restoring the inducing lift, the exact schematic state is

`q = A t c v g w D`,

`j = A v g ell`,

with

`Gamma = A v g`,

`(q/(tc),j)=Gamma`,

`(ell,wD)=1`,

and

`D | N/A - v g ell u`, `u=p1 p2`.

This is the coordinate used in the final RESULT.

## 5. Sign / weight reconstruction

G571's no-lift descendant sign ledger contributes

`mu(A) mu(t) mu(v) mu(D) / (tc phi(v))`

once the common Poisson/Route125 normalization is factored out.

G718 contributes the exact mask-aware lift factor

`c_s(k)/(s phi(s))`.

For `s=g w`, `g=(s,k)`, squarefreeness gives

`c_s(k)=mu(w) phi(g)`

and hence

`c_s(k)/(s phi(s)) = mu(w)/(s phi(w))`.

Therefore the centered state coefficient is

`mu(A)mu(t)mu(v)mu(w)/(tc s phi(v)phi(w))`

times

`mu(D)(1_{D|M}-1/phi(D))`.

The `mu(w)` sign is explicitly classified as the Ramanujan-mask sign, not a restored inducing-lift Mobius sign.

## 6. Correct active-subset identity

For squarefree `D`, define

`Delta_p(M)=1_{p|M}-1/(p-1)`

and multiply locally.

Exact CRT expansion gives

`mu(D)(1_{D|M}-1/phi(D))`

`= sum_{xy=D, x>1} mu(x) Delta_x(M) mu(y)/phi(y)`.

This is the same algebraic identity exploited by G739, but it is now applied to the true incidence modulus `D`, not the obsolete full physical modulus.

## 7. Mean-zero calculation with passive mask

Fix `D=xy` and the exact state. On unit support, multiplication by `v g u` permutes reduced residues modulo every prime dividing `x`. Thus

`sum_{r mod x,(r,x)=1} Delta_x(N_A-vg u r)=0`.

The exact reduced-frequency support includes `(ell,wxy)=1`. Opening only the complementary coprimality `(ell,wy)=1` gives one incomplete reduced block for each divisor of `wy`, yielding

`max_X |sum_{ell<=X,(ell,wxy)=1} Delta_x(...)| <= 2^{omega(x)} tau(wy)`.

This is the exact mask-aware replacement for G739's endpoint bound.

## 8. Critical cutoff question

Two candidate cutoffs were compared.

### Candidate A: bare G739 cutoff

`x <= J L^{-B}`.

On one fixed state the endpoint bound still makes sense, even when the reduced `ell` interval is shorter than `x`. However, once the exact target-gcd descendants are restored by the same positive global argument, the active-length count no longer supplies a reciprocal `1/A`. A direct restoration would leave a possible `sum_{A|N}1=tau(N)` cost, which is not bounded by any fixed power of `log N` uniformly in adversarial `N`.

Conclusion: the literal bare cutoff is not promotable through all descendants by the G739 endpoint-plus-positive-restoration architecture.

### Candidate B: effective-active cutoff

Since `j=Gamma ell`, the reduced-frequency length is `J/Gamma`. Use

`x <= (J/Gamma)L^{-B}`,

i.e.

`Gamma x <= J L^{-B}`.

Then the `x`-sum supplies `1/Gamma=1/(A v g)`. This is exactly the missing restoration weight.

The resulting positive state factor contains

`1/A`, `1/(v phi(v))`, `1/g^2`, `1/t`, `1/c`, and `tau(w)/(w phi(w))`.

These sum with fixed logarithmic or absolutely convergent cost:

- `sum_{A|N}1/A <= 1+log N`;
- `sum 1/t`, `sum 1/c` are harmonic;
- `sum 1/(v phi(v))` converges on squarefree support;
- `sum 1/g^2` converges;
- `sum tau(w)/(w phi(w))` converges.

Together with the G739 elementary averages

`sum_{x<=X}2^{omega(x)} << X log X`

and

`sum_{y~Y}tau(y)/phi(y) << log^3 N`,

this proves arbitrary fixed logarithmic deletion of the full effective-small-active range.

## 9. Corrected hard collar

For every survivor,

`Gamma x > J L^{-B}`.

Writing `D=xy` and using

`q=Gamma t c w x y ~ Q`,

one gets

`tc w y = q/(Gamma x) << H L^B`.

Thus the descendant-uniform collar is

`Gamma x > J L^{-B}`,

`tc w y << H L^B`.

Checks:

- clean G718: `A=t=c=1`, `Gamma=G`, giving `Gx>J L^{-B}`, `wy<<HL^B`;
- G739 gcd-one slice: `Gamma=t=c=w=1`, recovering `x>J L^{-B}`, `y<<HL^B`.

## 10. Character form

For odd squarefree `x`, exact primitive-character orthogonality gives

`Delta_x(N_A-vg ell u) = 1/phi(x) sum_{chi mod x}^* chi(vg ell u overline{N_A})`.

The remaining theorem-facing packet therefore keeps the exact coefficient

`mu(A)mu(t)mu(v)mu(w)mu(x)mu(y)`

`/[tc s phi(v)phi(w)phi(x)phi(y)]`

and the corrected collar above.

No estimate giving the missing extra negative logarithm on this hard collar was found or claimed.

## 11. Finite diagnostics

Created `CHECKER.py` to test:

- active-subset identity;
- G718 `(v,w,d)` state weight equivalence;
- Ramanujan collapse;
- reduced-frequency mean zero;
- endpoint bound with passive mask;
- descendant gcd/bookkeeping identities.

The first version used an unnecessarily large repeated-factorization grid and hit the 60-second shell timeout without an assertion failure or output. It was optimized by caching factorizations/divisors and reducing the finite grid.

Successful preserved run:

```text
G789 EXACT DIAGNOSTICS PASS
active_subset_cases 15453
mask_state_cases 17952
reduced_mean_zero_cases 1066
endpoint_passive_mask_cases 212730
descendant_bookkeeping_cases 251
finite checks are diagnostic only
```

The finite checker is not used as proof of asymptotic statements.

## 12. Final classification

New proved content:

1. exact mask-aware descendant active-subset formula on the true incidence modulus;
2. exact reduced-frequency zero mean retaining the Ramanujan passive mask;
3. endpoint discrepancy `2^{omega(x)} tau(wy)`;
4. descendant-uniform arbitrary-log deletion for `Gamma x<=J L^{-B}`;
5. proof-ledger reason the bare G739 cutoff is not automatically promotable;
6. corrected hard collar `Gamma x>J L^{-B}`, `tcwy<<HL^B`;
7. exact primitive-character representation of the survivor.

Still open:

- any extra-log theorem for the hard collar;
- full M2 deletion;
- binary Goldbach.

## 13. Completion operations to perform after writing

- scope check restricted to `outputs/G789`;
- secret scan on `outputs/G789`;
- verify checker output;
- freeze `RESULT.md` read-only;
- write `RESULT.sha256` from the frozen content;
- re-hash and compare;
- finish durable logical session.

## 14. Completion verification

Completed after the mathematical note was written:

- checker output re-read: PASS;
- `python -m py_compile CHECKER.py`: PASS; task-local `__pycache__` removed afterward;
- scope check from repository root: `git status --short -- outputs/G789` reports only `?? outputs/G789/`;
- secret scan over `outputs/G789`: no findings;
- `RESULT.md` set read-only;
- frozen RESULT SHA-256: `989979bd465d70243257d2192cb3ddeff76c00affc8aaf83bb5ec9eef071154c`;
- `RESULT.sha256` written with that exact digest.

No task-owned file was written outside `outputs/G789`.
