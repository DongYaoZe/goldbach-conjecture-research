# G616 TRACE

Date: 2026-08-31  
Task: `G616 — Direct I30 shifted-level double-Kloosterman / two-Kuznetsov attack`  
Durable child: `goldbach-g616-260831`  
Logical Local Shell session: `s_6f15146c22b70b92e1bfe075`  
Goal plan: `b5ecf896c9e54163ac792d2d3f4120b0`

## 1. Scope and protocol

Read before substantive work:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G616.md`, SHA-256 `ffb9ea5eea6f9ae239c0046cada28d0557a07adb9e10eb629363f5cb30f11464`.

The task permits Python/LWS CLI. Constraints retained throughout:

- fixed adversarial even `N`;
- no target averaging;
- no reuse of physical Möbius/`kappa` signs after a positive norm has erased them;
- original balanced factorizations and one-count structure retained at the theorem-facing interface;
- only writes under `outputs/G616`;
- no Lean/lake;
- no push;
- primary sources read directly for every theorem tested as a positive candidate;
- finite checks diagnostic only.

The protocol's general shared `audit/ACTIVITY.jsonl` convention is overridden by the task's stricter child write scope. No shared audit file was edited.

## 2. Durable setup

Started a fresh Local Shell logical session in Goal mode:

- session `s_6f15146c22b70b92e1bfe075`;
- plan `b5ecf896c9e54163ac792d2d3f4120b0`.

After confirming the G616 task contains no Python/LWS prohibition, bound it with:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g616-260831 --session-id s_6f15146c22b70b92e1bfe075
```

Binding succeeded:

`goldbach-g616-260831 session=s_6f15146c22b70b92e1bfe075`.

## 3. Project inputs read

### Hostile-certified / parent-checked inputs

1. `synthesis/PARENT_ROUTE_252_hostile_certified_I30_close_product_double_Kloosterman.md`  
   SHA `23d96f0be0da030c8d405161c8dcd06b6cb3d691158612594ddeccaa208fa6ca`.

   Used facts:
   - close product differences `|n1-n2|<=P^(3/4-eta)` deleted;
   - primitive cross-gcd face gives double Kloosterman;
   - natural normalized far-core scale `P^3`;
   - target `P^(11/4-delta)`;
   - Route252 packet is already a positive second moment, so no physical sign cancellation survives for credit.

2. `synthesis/PARENT_ROUTE_269_parent_checked_I30_common_reciprocal_shifted_levels.md`  
   SHA `96f8945c3ec4584ee0c01737b0a66cd43b2cee8932c69f2e70f87801ed510687`.

   Used exact identity:
   \[
   S(-A,k\bar b;b+d)S(A,k\bar a;b)
   =S(A\bar d,k;b+d)S(A\bar d,k;b),
   \]
   and CRT compression to `S(Ad,k;b(b+d))`.

### Supporting project results

- `outputs/G569/RESULT.md`, SHA `14c5077898b937a5e4cbc6d6aeae97803836c35382ff5975b5a32f8c72886ad4`;
- `outputs/G582/RESULT.md`, SHA `4ffc021ef9e3dc7ee88a426ffa07aa1e1febad1a0859afaae03d494e6e9620b7`;
- `outputs/G601/RESULT.md`, SHA `37f25a11900b7c76b90c7a6b22131fe00900a03494dc773128972ef2f7c14dac`.

No current-wave sibling RESULT/TRACE was needed for the argument.

## 4. Primary sources directly inspected

Copies were placed under `outputs/G616/sources` for reproducibility.

### Assing–Blomer–Li

`assing_blomer_li_2005.13915.tex`  
SHA `d2cb54b4c7013a52e715e34109a476b578a5fa22143bf10fd2dad2e2805636be`.

Directly inspected Theorem `thm-dr` and proof discussion. The theorem is a one-family Kloosterman-fraction/Kuznetsov estimate with smooth derivative hypotheses and a progression modulus `q`; the bound carries an explicit outside `q^(3/2)` factor. The proof translates the family by Kuznetsov to a spectral large sieve. It accepts one G616 factor after fixing `(d,k)`, but there is no theorem parameter for a second shifted Kloosterman factor as an oscillatory coefficient in the modulus.

### Blomer–Risager–Shparlinski

`blomer_risager_shparlinski_2411.17823.tex`  
SHA `5685a5fcd90f180e36f7270f23b3e79213e73a6b3812ab9c92d488b0193e59f1`.

Directly inspected Theorem `Triple Sum` and `thm:second`. The modulus sum is literally `sum_{c<=X} S(m,n;c)` (or an ordinary smooth `c/X` weight). No arbitrary sparse quadratic selector `1_{c=b(b+d)}` is present.

### Pascadi

`pascadi_2511.08445_main.tex`  
SHA `89bbb2e677d13d8f1f8a0b6e5f3c95bbaaf9152bb67bb6f628a3d5927330425b`.

Directly inspected Theorem `thm:MN-bilinear-forms-composite`:
\[
\|\alpha\|\|\beta\|c^{1+o(1)}
\left(dM^3N/c^3+fM^2/c^2+f/d^2\right)^{1/6},
\]
and Corollary `cor:MN-bilinear-forms-avg-c`, which averages `c~C` only when every modulus shares one fixed divisor `q`.

The G582 exact fixed-lcm substitution `(M,N,c,d,f)=(P,1,P^2,P,P)` was rechecked: current fixed-`c` theorem size `P^(7/3)`, versus direct Weil `P^2`.

### Blomer–Pascadi

`blomer_pascadi_2607.24311_main.tex`  
SHA `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

Directly inspected `thm:bilinear-forms-general` and exact function `H(M,N,c)`. The G582 `(P,1,P^2)` specialization gives `P^(39/16)`, also worse than direct fixed-`c` Weil.

### Kerr–Shparlinski–Wu–Xi

`kerr_shparlinski_wu_xi2023.txt`  
SHA `6c44443429a14916b24bc535d9c46120ac08f86abd78f4311e00e26c9120d446`.

Directly inspected Section 4.2. Their product Fourier transform is
\[
T(x,y,z;q)=q^{-1}\sum_{t\bmod q}K_q(x,t)K_q(y,t)e_q(-zt),
\]
with both Kloosterman sums at one fixed common modulus `q`. G616 has primitive coprime levels `b,b+d`, so this is not a direct theorem interface.

### Milićević–Robinson–Shupe, August 2026

`milicevic_robinson_shupe_2608.21346.tex`  
SHA `a9e512b5b7964085bb3ee31008779c0963cd5d6f295a2b5cc357d20854dbdc63`.

Directly inspected the main theorem. It estimates complete sums of products of additively shifted normalized Kloosterman sums at one odd prime-power modulus `q=p^n`, with saving controlled by an alignment invariant `Delta*`. In G616, `(b,b+d)=1` and both levels are >1, so the two levels cannot both be powers of the same prime. CRT changes the object to a single Kloosterman sum modulo the product, not to the source's same-modulus product.

### Yang, 2026 spectral reciprocity

`yang_2607.04476_ScP_for_GL_2.tex`  
SHA `c56ea5cf50555d5eeb4a67dd7a2c1532fa92fc571bfdb6f4c5c513bf4a0be0c2`.

Directly inspected the main symmetric spectral reciprocity. It starts from weighted fourth moments of GL2 `L`-functions attached to an automorphic datum and maps them to dual moments plus explicit correction terms. Amplification creates multiplicative square-level conductors. It is not stated for the raw shifted Kloosterman-level product `b,b+d`. Constructing an automorphic moment with exactly the G616 geometric side remains an unproved new step.

## 5. Exact algebra diagnostics

Created `checker.py`. It independently verifies:

1. common-reciprocal identity on 4,711 tuples; max error `2.844e-14`;
2. `k=0` Ramanujan identity on 6,622 cases; max error `3.275e-15`;
3. complete-`k` Fourier identity on 1,837 cases; max error `1.337e-13`;
4. complete-`k` Parseval; max error `3.411e-13`;
5. divisor majorant for `sum sqrt((k,H))` on a finite range;
6. exact rational exponent thresholds.

Output saved in `CHECKER.txt`; final line:

`ALL G616 CHECKS PASSED`.

Finite computations are diagnostics only.

## 6. New proof: sparse frequency deletion

For fixed `k`, set `D=(A,k)`. Weil gives
\[
|S(A\bar d,k;a)|\ll a^{1/2+o(1)}(D,a)^{1/2}.
\]
Use
\[
(D,a)^{1/2}\le\sum_{e|(D,a)}e^{1/2}
\]
to obtain
\[
\sum_{a\sim P}(D,a)^{1/2}
\ll P\sigma_{-1/2}(D)+\sum_{e|D,e\le2P}e^{1/2}
\ll P^{1+o(1)}.
\]
The same holds in `b`, and balanced factorization multiplicity is divisor-subpower. Hence total product-Weil mass for one `k` is `P^(3+o)` before the completion factor and `P^(2+o)` after `P/(ab)`.

Conclusion:
\[
\mathcal M_{\mathcal K}\ll P^{2+o(1)}|\mathcal K|.
\]
Thus any frequency set of size `<=P^(3/4-eta)` is target-small. In particular the hard core may impose `|k|>P^(3/4-eta)`.

## 7. New proof: numerator-gcd layer deletion

Set `h_a=(A,a)`, `h_b=(A,b)`, `H=h_ah_b`. Primitive `(a,b)=1` implies `(h_a,h_b)=1`. Weil gives
\[
|S_1S_2|\ll P^{1+o(1)}\sqrt{(k,H)}.
\]
The elementary divisor bound
\[
\sum_{k\ll P}\sqrt{(k,H)}
\le P\sigma_{-1/2}(H)+\sigma_{1/2}(H)
\ll P^{1+o(1)}
\]
is uniform because `H<=P^(2+o)`.

A fixed exact `(h_a,h_b)` layer has at most `P^(2+o)/H` product-value pairs. After completion:
\[
\mathcal M(H)\ll P^{3+o}/H.
\]
Therefore all `H>=P^(1/4+eta)` layers are target-small. Since possible `h_a,h_b` divide fixed polynomial-size `A`, the number of layers is subpower.

## 8. New proof: large `(A,k)` frequencies are sparse

For `T=P^(1/4+eta)`,
\[
\#\{k\ll P:(A,k)\ge T\}
\le\sum_{t|A,t\ge T}P/t+P^{o(1)}
\ll P^{3/4-eta+o(1)}.
\]
Apply the sparse-frequency lemma. Future theorem may assume `(A,k)<=P^(1/4+o)`.

## 9. Sparse shift robustness

For fixed `d`, relation `a=b+d` leaves only `P^(1+o)` balanced product pairs. The same gcd-averaged Weil argument and full `k` family give normalized cost `P^(2+o)` per `d`. Hence any exceptional `d` set of cardinality `<=P^(3/4-eta)` is harmless. This is a robustness extension of Route252's small-magnitude close-product deletion, not an improved magnitude threshold.

## 10. `k`-Parseval / completion no-free-lunch

Exact identities:
\[
\sum_{k\bmod c}|S(u,k;c)|^2=c\phi(c),
\]
and for `(z,c)=1`,
\[
\sum_{k\bmod c}S(u,k;c)e_c(-kz)=c e_c(u\bar z).
\]
Thus coefficient-blind `k` energy is at natural size, while full Fourier completion simply returns a reciprocal phase. No new family is manufactured by Poisson in `k`.

## 11. Two-Kuznetsov / delta-symbol audit

Attempted separation:
\[
c_1=b,\quad c_2=b+d,\quad c_2-c_1=d.
\]
An exact additive detector modulo `Q>4P` inserts twists `e_Q(\pm r c_i)`. These are not standard smooth Kuznetsov modulus weights. Splitting into residue classes converts them into arithmetic-level/progression conditions. A circle/delta symbol reduces the auxiliary modulus range but does not remove the auxiliary level. ABL has one such progression level with an explicit `q^(3/2)` factor, but no printed theorem couples two ABL spectra across the same delta family.

Conclusion: no source-legal chain from a standard delta symbol plus two existing Kuznetsov large sieves to the required quarter-power gain. This is not an impossibility theorem for a new relative trace formula.

## 12. Poisson in `b` / `d`

- fixed `d`, varying `b`: both Kloosterman moduli move; no fixed periodic residue group;
- fixed `b`, varying `d`: `A\bar d mod b` is periodic, but the other modulus `b+d` moves and becomes an arithmetic coefficient;
- common completion recreates modulus `b(b+d)`.

No legal decoupling obtained.

## 13. Modern product / spectral interfaces

- BRS: full/smooth modulus interval, not sparse quadratic selector;
- Pascadi/BP: fixed-modulus actual `(P,1)` geometry already worse than direct Weil;
- KSWX: product at one fixed common modulus;
- MRS 2026: product at one fixed odd prime-power modulus;
- Yang 2026: automorphic fourth-moment reciprocity, not a raw shifted-level Kloosterman identity.

No direct current theorem proves the needed family gain.

## 14. Final theorem target

After new G616 trims, retain
\[
|d|,|k|>P^{3/4-\eta},
\quad (A,a)(A,b)\le P^{1/4+o(1)},
\quad (A,k)\le P^{1/4+o(1)},
\]
plus original balanced factorization/internal-gcd conditions.

For
\[
\mathcal C_{d,k}=\sum_b\Gamma_{b+d,b}W S(A\bar d,k;b+d)S(A\bar d,k;b),
\]
sufficient targets remain
\[
\sum_{d,k}|\mathcal C_{d,k}|\ll P^{15/4-\delta+o(1)}
\]
or
\[
\sum_{d,k}|\mathcal C_{d,k}|^2\ll P^{11/2-2\delta+o(1)}.
\]
The inherited raw same-`b` energy diagonal is `P^(5+o)`, below the energy target, so a future two-level trace formula is not blocked by the literal diagonal.

## 15. Files written

All G616-owned writes are under `outputs/G616`:

- `RESULT.md`;
- `TRACE.md`;
- `checker.py`;
- `CHECKER.txt`;
- `SOURCE_MANIFEST.txt`;
- direct primary-source copies under `sources/`.

No Lean/lake command was run. No push was performed.

## 16. Completion record

To be appended after freeze/hash/scope validation and durable completion. `RESULT.md` will not be edited after freeze.

## Terminal validation and durable completion (continued turn)

Final frozen RESULT validation was rerun after session takeover:

- `RESULT.md` SHA-256 rehash: `ce2e96c314aeb988fa6e7c3e33dd68741bff8b1bf165fa6bfc8940db3714f78a`.
- `RESULT.sha256` records the same hash.
- `RESULT.md` is still read-only.
- `checker.py` rerun: `ALL G616 CHECKS PASSED`.
- scoped `git status --short --untracked-files=all -- outputs/G616` contains only G616-owned artifacts; `git diff --check -- outputs/G616` is clean.
- Local Shell `secret_scan` over `outputs/G616/**`: no findings.
- No edit to `RESULT.md` was made after freeze.

Durable completion command and returned registry state are recorded below after execution.

Durable completion executed from the LWS repo:

$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g616-260831 --completion-ref 'sha256:ce2e96c314aeb988fa6e7c3e33dd68741bff8b1bf165fa6bfc8940db3714f78a:outputs/G616/RESULT.md' --json

Returned:
- child_task_id: goldbach-g616-260831
- durable_task_status: completed
- completion_ref: sha256:ce2e96c314aeb988fa6e7c3e33dd68741bff8b1bf165fa6bfc8940db3714f78a:outputs/G616/RESULT.md
- generation:  
- protocol_revision: 1
- legacy_task_state: COMPLETED

Post-completion RESULT rehash: $h. RESULT remained frozen and unchanged.
