# G834 TRACE

Date: 2026-09-01  
Task: sparse divisor-target Corradi--Katai theorem for the H4 reflection family.

## 0. Protocol and assignment

Read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G834.md`, SHA-256 `f37a8a1cabfbc354eebadf0747de00e418392cb0e46aafb8298f6029cc3dc06c`.

Constraints followed:

- fixed adversarial target throughout;
- no target average used positively;
- no Lean/lake;
- no push;
- writes only under `outputs/G834`;
- physical sign chronology and deterministic one-count retained;
- Goldbach not claimed solved.

Durable logical session created: `s_369679f23704dc5d3c0f5484`.

## 1. Frozen inputs read

### G729

Read `outputs/G729/RESULT.md` and checked that its content SHA matches `RESULT.sha256`:

`61e1009321ffe551cd949ca92fcf39cf7012969d9e9170e25489d61a4ce55370`.

Imported facts:

- reflection compression
  `lambda(M)lambda(M+c2 s)=R_{2c2}(x)R_{2c2}(x+2Ps)`;
- root-lattice form `B(t)=R_{2c2}(x0-2Pt)` and arithmetic sign `B(t)B(t+s)`;
- physical coefficient remains attached;
- no existing fixed-log theorem.

### G782

Read `outputs/G782/RESULT.md` and checked hash:

`1e11801ed536d30fc238d6d42412fb0a624e0888b930b6cc573c8cf0ed571124`.

Imported facts:

- target-gcd descendants have `c=de c2`, so target `2c2=2c/(de)`;
- descendant targets form a sparse divisor family and may be a singleton in the hard range;
- Krishnamoorthy 2026 gives dense target mean-square cancellation for binary Liouville Goldbach but no pointwise binary theorem;
- complete determinant-shift average has zero-mode `(sum B)^2-H`;
- small-prime entropy transport fails on the physical root lattice.

### G672

Read the target-gcd/sign chronology from `outputs/G672/RESULT.md`, SHA-256

`60c98ef71eb59128aebdc65d49af0637412258085192d607bb4d9bc19c508966`.

Important chronology:

- `d=(E,c)`, `e=(k,c/d)` uniquely;
- `E=dE1`, `k=e k2`, `n=de n2`, `c=de c2`;
- physical sign becomes `mu(e)mu(E1)mu(n2)` on the certified support;
- `mu(d)^2=1` has already been spent and may not be reused;
- no `tau(c)` multiplicity is part of the physical one-count.

### G727/G730

Read theorem-facing structural context:

- G727 SHA-256 `4bf36a931dcb4b8b6f7579bfc1f749a8f815386bf70ae12c108ffe9cf2bcdf60`;
- G730 SHA-256 `c6ad037cb7b321cbddc8bcbb208f5529c79c45968c5cf3e3912564135be35f33`.

Used only for context that root completion/AP dispersion retains a fixed-target binary obstruction and that physical one-count cannot be replaced by a free ambient progression.

No unfinished sibling output was used.

## 2. First attack: try to use divisor descendants as target average

Starting notation:

- fixed row target `c`;
- unique physical `q=de|c`;
- descendant target `T_q=2c/q`;
- reflection `R_T(x)=lambda(x)lambda(T-x)`.

Initial question: can Krishnamoorthy's target-mean-square be adapted by regarding the values `T_q=2c/q` as an average family?

Immediate problem inherited from G782: the family is only divisor-sized and may contain one legal target.

Rather than stop at the density objection, tried to algebraically compare all descendants to one common target.

## 3. Key discovery: exact master-target lift

Compute directly:

`R_{2c}(qx)`
`= lambda(qx) lambda(2c-qx)`
`= lambda(q)lambda(x) lambda(q(2c/q-x))`
`= lambda(q)^2 R_{2c/q}(x)`
`= R_{2c/q}(x)`.

Therefore

`R_{2c/q}(x)=R_{2c}(qx)`.

This is exact and requires no averaging.

Important sign audit:

- the cancellation `lambda(q)^2=1` is internal to the two Liouville factors;
- it is not the physical `mu(d)` sign and does not recover `mu(d)`;
- the surviving physical `mu(e)` remains in the outer state coefficient.

## 4. Apply the lift to the G729 root lattice

G729:

`x_t=x0-2Pt`, `B(t)=R_{2c/q}(x_t)`.

After multiplying the root coordinate by `q`:

`B(t)=R_{2c}(q x0-2qPt)`.

Define

`r=q x0`, `m=2qP`.

Then

`B(t)=mathscrR_c(r-mt)`

with

`mathscrR_c(n)=lambda(n)lambda(2c-n)`.

Thus every descendant state has the same target `2c`; only its progression residue/modulus and physical coefficient vary.

This preserves the deterministic one-count because the physical state label `q=de` remains attached.  It is a coordinate change inside a state, not a reassignment of tuples among divisors.

## 5. Complete descendant compression

Next attacked the simplified complete convolution

`G2(2c/q)=sum_{a+b=2c/q} lambda(a)lambda(b)`.

Set `n=qa`.  Since `q|c`, `q|(2c-n)`.  The Liouville factors scale by two copies of `lambda(q)`, so

`G2(2c/q)=sum_{1<=n<2c, q|n} lambda(n)lambda(2c-n)`.

This says the smaller target convolution is exactly the `q`-divisible slice of the master target convolution.

For arbitrary divisor weights `a_q`, finite sum interchange gives

`sum_{q|c} a_q G2(2c/q)`
`=sum_{n<2c} lambda(n)lambda(2c-n) sum_{q|(n,c)} a_q`.

This is a stronger structural explanation than the previous density no-go: a complete descendant average can be collapsed to a **single fixed-target coefficient with a divisor weight**.

## 6. Mobius comparison

Artificially choose `a_q=mu(q)`.  Then

`sum_{q|(n,c)} mu(q)=1_{(n,c)=1}`

and hence

`sum_{q|c} mu(q)G2(2c/q)`
`=sum_{n<2c,(n,c)=1} lambda(n)lambda(2c-n)`.

Interpretation: even perfect Mobius alternation over every divisor descendant does not create a third Liouville variable; it inserts a local coprimality sieve into the same binary fixed-target problem.

Protocol classification: comparison/no-go only.

Reason it is not the physical H4 sum:

- physical sign is `mu(e)`, not free `mu(q)`;
- `mu(d)` was spent;
- all scales, root lattices and localizers vary with `(d,e)`;
- deterministic one-count forbids replacing the physical partition by a complete inclusion-exclusion sum.

## 7. Tempting actual `mu(e)` variant

For fixed `d`, write `C=c/d`.  In an artificial fully covariant complete model,

`sum_{e|C} mu(e) G2(2C/e)`

would equal the coprimality-restricted fixed-target convolution at target `2C`.

This is interesting because `mu(e)` is the actual surviving target-gcd sign.

However the physical H4 data are not covariant in `e`: changing `e` changes descended scales, admissible support, root modulus/residue, one-count and the Fourier/localizer/kappa/root-number coefficient.  No theorem presently factors this dependence into a common kernel times `mu(e)`.

Conclusion: possible future theorem-design direction, not a legal current cancellation.

## 8. Krishnamoorthy interface after the master lift

G782 already directly audited the primary PDF cached at

`outputs/G782/sources/krishnamoorthy_2608.13266.pdf`, SHA-256

`44a4e41bfde51dfdf89c0e1976f5b6c4143266e9ed30da201d5813669d51ce69`.

G834 uses the source only as comparison evidence, not positively.

A current web status check on 2026-09-01 found:

- arXiv `2608.13266`, title *On a conjecture of Corradi and Katai*;
- still shown as `v1`, dated 13 Aug 2026;
- no later corrected/withdrawn replacement found in the status search.

Define

`F_q(alpha)=sum_{n<2c,q|n} lambda(n)e(n alpha)`.

Then `G2(2c/q)` is the Fourier coefficient at the same master target `2c` of `F_q(alpha)^2`.

Therefore varying `q` varies the dilated input sequence, not the target Fourier coefficient.  Krishnamoorthy's binary gain is obtained by Parseval/mean square over distinct target coefficients.  The physical divisor variable does not reproduce that resource.

The exact divisor compression proves this no-go without relying only on cardinality estimates.

## 9. Fixed-target AP Fourier calculation

After the root lift, consider the optimistic full progression sum

`C_{2c;m,r}=sum_{n<2c,n=r mod m} lambda(n)lambda(2c-n)`

with `m=2qP`.

Additive character detection gives

`C=(1/m) sum_{h mod m} e(-rh/m) int L(alpha+h/m)L(alpha)e(-2c alpha)dalpha`.

Cauchy + Parseval bounds each integral by the binary scale `~c`.

Davenport `L^infty` plus `L^1<=L^2` pays a square-root power and is not a fixed-log pointwise binary estimate.

Thus the master lift clarifies the target but does not provide a current Fourier closure.  It actually enlarges the progression modulus from `2P` to `2qP`.

## 10. Dispersion across divisor lattices

Tested whether the divisor-dilated lattices themselves provide a large-sieve resource.

For bare divisibility indicators,

`#{n<=X:q1|n,q2|n}=floor(X/lcm(q1,q2))`.

Normalized main-term correlation is

`gcd(q1,q2)/sqrt(q1 q2)`.

Divisors of one fixed integer can therefore be strongly coherent, especially in nested chains.  No coefficient-uniform orthogonality follows from the divisor geometry alone.

More decisive: by G782 the physical hard family may contain only `q=1`.  Therefore any theorem uniform in the adversarial target must survive without a divisor average at all.

## 11. Zero mode

Using G782's exact complete-shift identity and the master lift, the coherent mode becomes

`(sum_t mathscrR_c(r-mt))^2`.

So the missing zero-mode theorem is explicitly a fixed-target Corradi--Katai sum on one macroscopic AP.

Unless the actual physical kernel has a proved exact centering before positivity, nonzero-frequency estimates alone cannot close H4.

No new centering identity was found or assumed.

## 12. Candidate successor theorem

Formulated the fixed-master-target physical divisor-lattice theorem recorded as (10.3) in `RESULT.md`:

- target exactly `2c` for all states;
- state lattice `r_omega - m_omega t`, with `m_omega=2q_omega P_omega`;
- two reflection factors kept;
- exact physical coefficient and one-count kept;
- aggregate fixed-log saving required before any extra positive norm;
- no dense target average.

This is equivalent in arithmetic difficulty to the G729 target but exposes the actual resource more cleanly.

## 13. Finite diagnostics

An initial diagnostic using `sympy` failed because `sympy` is not installed in the workbuddy environment.  This was only a tooling issue; no mathematical conclusion depended on it.

Re-ran with a stdlib-only implementation of Liouville/Mobius and obtained:

- `PASS master reflection lift`;
- `PASS divisor-target compression`;
- `PASS artificial Mobius descendant sum -> gcd(c,u)=1 filter`.

A reproducible stdlib-only checker was then written as `outputs/G834/CHECKER.py` with additional root-lattice and divisor-intersection tests.

Finite checks are diagnostic only.

## 14. Research verdict

New proved structural facts:

1. all divisor-descendant reflection targets lift exactly to one fixed master target;
2. the root lattice is correspondingly dilated by the same target-gcd factor;
3. complete descendant target sums are exactly divisor-weighted fixed-target binary convolutions;
4. Mobius descendant summation, even in the ideal complete model, yields only a coprimality projector;
5. Krishnamoorthy's target Parseval resource therefore has no hidden divisor-target avatar;
6. a uniform H4 theorem cannot rely on having many divisor descendants.

Unresolved:

- fixed-target sparse AP/reflection cancellation with macroscopic modulus;
- legal covariance allowing the surviving physical `mu(e)` to act as a useful projector before positivity;
- exact physical centering of the coherent zero mode;
- the full fixed-log H4 aggregate.

Final status: **H4 OPEN; binary Goldbach OPEN.**
