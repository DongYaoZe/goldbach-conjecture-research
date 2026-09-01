# G766 TRACE

Date: 2026-09-01
Durable task: `goldbach-g766-260901`
Logical session: `s_b95bff88ed811ae9e5221f53`

## 0. Scope and protocol

Read first:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G766.md`.

Task objective: exploit the `r<=q^(9/10)` asymmetry in the Li–Liu `(1+1.9)` semiprime branch, with fixed adversarial even `N`, correct one-count structure, endpoint tracking, and the macroscopic condition `N-p>eps N`.

Write scope respected: only `outputs/G766` was mutated by this child.

No Lean/lake. No push.

## 1. Source discovery and evidence classification

Located the frozen/hash-validated G745 primary-source audit and used its preserved Li–Liu source copy read-only:

- `outputs/G745/sources/li_liu_src/1+1.9v2.tex`;
- SHA-256 independently observed: `819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

The source itself was read directly for all Li–Liu statements used positively.

A sibling output `outputs/G760/RESULT.md` existed during the run but was **not frozen/hash-validated** at inspection time. It was read only as explicitly provisional planning evidence, per protocol. No theorem in `RESULT.md` relies on G760; all substantive Li–Liu claims were independently checked in the primary TeX.

Siblings G751/G759 likewise had nonfrozen results; G761--G765 did not yet have results at the time of inspection. None was promoted to established evidence.

## 2. Direct Li–Liu primary-source checks

Primary TeX sections inspected included:

- introduction / Theorem 1.1: definition of Proposition `(1+a)` and the quantitative `0.0004` result;
- Goldbach weighted-sieve setup: definition of `D_{1,a}(N)` and `A={N-p:p<(1-eps)N}`;
- Proposition 4.1: exact pointwise weight and case split;
- Proposition 4.3: nested `G_1,...,G_12` certificate;
- evaluation of `G_3,G_8,G_9,G_10`;
- completion of Theorem 1.1.

Verified directly:

1. `D_{1,a}` counts `p` values satisfying `N-p=rq`, `r<=q^(a-1)`, with `r=1` or prime and `p,q` prime.
2. `A={N-p:p<(1-eps)N}`, hence every `m in A` has `m>eps N`.
3. Proposition 4.1 pointwise positive support is prime `m`, or semiprime `m=rq` with `N^alpha<=r<N^tau`, where `tau=(a-1)/a-eps`.
4. For `a=1.9`: `alpha=4/53`, `beta=4/33`, `gamma=3/11`, `tau=9/19-eps`.
5. The nested theorem certificate has `-4G_3`, and the source defines
   `G_3=sum_{N^(9/19-eps)<=p<=N^(1/2)} S(A_p;P(N),p)`.
6. Source upper bound:
   `g_3=8 integral_{9/19}^{1/2} du/[u(1-u)] = 8 log(10/9) <= 0.84289`.
7. Final source ledger leaves `0.00172` on the `4D` scale.

## 3. Exact fixed-target geometry derived

For `m=rq` in the actual Proposition 4.1 positive semiprime support,

- `r<N^(9/19-eps)`;
- `m>eps N`;
- therefore `q=m/r>eps N^(10/19+eps)`;
- hence `r/q<eps^-1 N^(-1/19-2eps)`.

Also checked algebraically:

`r<=q^(9/10) <=> r<=m^(9/19) <=> q>=m^(10/19)`.

Important interpretation: the asymmetry supplies a genuine fixed-power short/long separation, but the physical semiprime coefficient in Proposition 4.1 remains exactly `+1`.

## 4. Distribution/switching audit

Read Li–Liu's statements of their weighted BV / well-factorable distribution tools and their switching treatment of `G_8`, plus the analogous statement for `G_3`.

Key structural finding:

- the short factor lies below the `1/2` modulus barrier with a fixed margin;
- the long prime has length `>=N^(10/19+eps)`;
- this improves the ability to control AP/bilinear remainder terms;
- the switched upper sieve retains a positive main term and does not create a factor small enough to force the raw semiprime branch below `0.0004`.

No external Pan--Ding/Fouvry/Wu theorem was imported as a new positive theorem for G766; the only claims about their use are claims about what the Li–Liu primary source itself does.

## 5. Numerical geometry diagnostic

Created and ran:

- `geometry_diagnostic.py`;
- `geometry_diagnostic.txt`.

Computed:

- `alpha=4/53=0.0754716981...`;
- `tau0=9/19=0.4736842105...`;
- retained logarithmic integral `2.400165421332910`;
- near-balanced integral `log(10/9)=0.105360515657827`;
- near-balanced fraction of the `[alpha,1/2]` prime-pair exponent model `0.0420512572...`;
- `8 log(10/9)=0.842884125262612`;
- heuristic retained pair coefficient `2*I=4.800330842665820`.

All fixed-target density interpretations of these integrals were labelled heuristic except the exact source `G_3` constant.

## 6. Target-average no-go design

The task protocol forbids using target averaging as a replacement for fixed-target proof but explicitly permits it when classified as comparison/no-go. A separate average argument was therefore designed only to test whether the desired **uniform raw semiprime upper bound** can even be true.

Chosen strict-interior cell for large `X`:

- prime `p in (X/5,3X/10)`;
- prime `r in (X^(1/10),X^(2/5))`;
- prime `q` with `X<rq<11X/10`;
- `N=p+rq`.

Then for all sufficiently large `X` and fixed small `eps`:

- `N in (6X/5,7X/5)` and is even;
- `m=rq>X>(5/7)N`, so `m>eps N`;
- `p<N/4<(1-eps)N`;
- `N^(4/53)<r<N^(9/19-eps)`;
- `q>X^(3/5)` and `r<X^(2/5)`, hence `r<q^(9/10)` with fixed exponent margin;
- `r<q`, so semiprime factorization is unique and the triple-to-`(N,p)` map has no factorization multiplicity.

## 7. Primary source for prime-counting input

Because the no-go lemma uses the prime number theorem positively, preserved and directly inspected a primary explicit prime-counting source:

Pierre Dusart, *Estimates of Some Functions Over Primes without R.H.*, arXiv:1002.0442.

Files preserved:

- raw gzip e-print `sources/dusart_1002.0442_source`, SHA-256 `09b7ff9827eaf7aa132296286ba997a6685ca849f92b25e2e0bbb52dd528e00e`;
- extracted `sources/Dusart_Estimates2.tex`, SHA-256 `684c06ddd78deb4b7a7a6d0b3d275fc9fb3d8c1cca6e3acb8cdd8c9d9763befc`.

Direct TeX inspection found explicit upper/lower bounds for `pi(x)`, including

- `pi(x) >= x/(log x-1)` for `x>=5393`;
- `pi(x) <= x/(log x-1.1)` for `x>=60184`;
- stronger asymptotic expansions with explicit second-order terms.

These imply the fixed-relative-interval PNT estimates used in the no-go count, uniformly for `q` ranges whose lower endpoint tends to infinity like `X^(3/5)`.

## 8. Average no-go calculation

Using PNT and partial summation:

`#p = (1/10+o(1)) X/log X`.

For each admissible prime `r`:

`#q = (1/10+o(1)) X/[r log(X/r)]`.

And

`sum_{X^.1<r<X^.4 prime} 1/[r log(X/r)]`
`= (1+o(1))/log X * integral_.1^.4 du/[u(1-u)]`
`= (log 6+o(1))/log X`.

Therefore test triples:

`T(X)=(log 6/100+o(1)) X^2/log^2 X`.

Next derived the mean of Li--Liu's `C(N)` over even targets. Expanding

`C(N)=C2 prod_{p|N,p>2}(1+1/(p-2))`

and averaging divisibility by odd squarefree divisors yields Euler mean

`C2 prod_{p>2}(1+1/[p(p-2)])=1`,

using the exact local identity

`(1-1/(p-1)^2)(1+1/[p(p-2)])=1`.

Hence

`sum_{6X/5<N<7X/5, N even} C(N)N/log^2N`
`=(13/100+o(1))X^2/log^2X`.

If `D_semi(N)<=c C(N)N/log^2N` held uniformly, comparison of sums forces

`c>=log(6)/13=0.137827651479...`.

Thus any uniform coefficient `c=0.0004` is impossible. The diagnostic ratio is `344.5691286977...`.

This is explicitly a **comparison/no-go target average** and is not used to infer that an arbitrary fixed adversarial `N` has many semiprime representations.

## 9. Important caveats preserved

The no-go lemma does not exclude:

- an estimate conditional on `N` being a hypothetical Goldbach counterexample;
- a signed/branch-sensitive inequality before positivity;
- a theorem that substantial semiprime mass forces a prime-prime representation.

It only excludes the direct branch-blind positive strategy `D_semi(N)<0.0004...` uniformly for all large even `N`.

## 10. Result written

Wrote self-contained `RESULT.md` with verdict:

- fixed-target asymmetry is real and already exploited;
- it controls analytic errors/endpoints, not the positive raw main mass;
- unconditional uniform raw semiprime density deficit below `0.0004` is false;
- viable next routes must be counterexample-sensitive or preserve signs/branch structure before positivity;
- Goldbach remains OPEN.

## 11. Pre-freeze validation

- Authored files `RESULT.md`, `TRACE.md`, `geometry_diagnostic.py`, and `geometry_diagnostic.txt` passed strict UTF-8 decoding and trailing-whitespace checks.
- The preserved third-party `Dusart_Estimates2.tex` contains trailing whitespace from the primary source; it was intentionally kept byte-faithful rather than normalized. Its source hash is recorded above.
- `git diff --check -- outputs/G766` passed.
- Scoped Git status reports `?? outputs/G766/`; other untracked sibling output directories pre-existed / were concurrently produced and were not modified by G766.
- Native Local Shell secret scan over `outputs/G766` returned zero findings.
- No Lean/lake command was run; no push was performed.
