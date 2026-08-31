# G668 TRACE — blind hostile duplicate of G659 H4 incidence deletions

Date: 2026-08-31
Durable child: `goldbach-g668-260831`
Logical session: `s_e10d06a1fd44009c7e9d569e`

## 0. Setup and durable binding

The user supplied only `G668`; `tasks/G668.md` was read first. An initial inferred bind to `goldbach-g668-260830` failed because that dispatch did not exist. A read-only registry lookup found the actual dispatch `goldbach-g668-260831`, which was then bound to the new Goal-mode logical session.

Hard constraints retained: fixed adversarial target; no target averaging; preserve physical Möbius/kappa/root-number signs and never reuse a sign after positivity; no Lean/lake; no push; writes only under `outputs/G668`; provisional freeze before comparison; final RESULT freeze/hash/scope/secret/durable completion.

## 1. Strict blind phase source ledger

Before provisional freeze, the following forbidden objects were **not read**:

- `outputs/G659/*`;
- Route321;
- Route325 / Route328;
- derivatives of those forbidden comparison objects.

Blind inputs read independently:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Route287, SHA-256 `dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5`;
- Route302, SHA-256 `de9160f8ab8fc9f9a622afbbfa88154ec71ffa5af5daa20e6b7ff6095f89a17d`;
- Route308, SHA-256 `8ead1d883b3b8ddd7129231cf0c19282ce5e20d2ad7034127d469ce603852530`;
- exact pre-G659 packet G647 RESULT, SHA-256 `0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b`;
- pre-G659 hostile selector/normalization packet G637 RESULT, SHA-256 `7e0f3d2f52725c07ddd2c2a3494ab8e7fa4dbea2929a20965555ffb245e3d223`;
- pre-G659 G629 RESULT, SHA-256 `e7a0124c961d643b118e3a750a19b4ffc16b3ec90331c7e2f80b480ff243dafe`, used only as ancestry/context where superseded statements were not adopted.

No external theorem was needed positively for the new G668 incidence lemmas. They are elementary algebra/CRT/divisor-hyperbola counts on the hostile-certified packet, so no new literature theorem was imported.

## 2. Blind independent reconstruction

For fixed hard `(d,e)` and `k`, rederived the exact fibre

`E_t=E_*+at`, `n_t=n_*-kt`, `kE_t+an_t=c_2`, `T~Y/(dK)`

and the tau-Plancherel off-diagonal sign

`mu(E_t)mu(E_{t+r})mu(n_t)mu(n_{t+r})`

with determinant `-c_2 r` and natural volume `(K/e)T^2`.

All counts were kept on the actual populated selector domain. In particular `(a,E)=1`, `(k,n)=1`, endpoint target-coprimality, squarefree support, target sieve `(n,c)=1`, `(de,En)=1`, and the physical Fourier/localizer kernel were never dropped.

## 3. Exact same-side gcd peeling

Defined

`g=(E,E')`, `h=(n,n')`, `E'=E+ar`, `n'=n-kr`.

Directly proved

- `g=(E,r)` from `(a,E)=1`;
- `h=(n,r)` from `(k,n)=1`;
- `(g,h)=1` because a common prime would divide `E,n,c_2`, contradicting endpoint target coprimality;
- hence `r=ghs`, `s!=0`.

On nonzero squarefree four-Möbius support, wrote

`E=gX`, `E'=gX'`, `n=hY`, `n'=hY'`.

Then exact common signs square out algebraically:

`mu(E)mu(E')=mu(X)mu(X')`, `mu(n)mu(n')=mu(Y)mu(Y')`.

No Cauchy, triangle inequality, or positive norm was used. Derived

`X'-X=a h s`, `Y'-Y=-k g s`,

and the primitive determinant

`XY'-X'Y=-c_2 s`.

## 4. Exact-layer incidence count

For fixed `k,g,h`, membership in the exact layer forces

`g | E_*+at`, `h | n_*-kt`, `gh | r`.

Because `(a,g)=(k,h)=1` and `(g,h)=1`, CRT gives at most one `t` class modulo `gh`. With both endpoints inside `O(T)` support, there are

`O((T/(gh)+1)^2)`

incidences per `k`.

Summing exact layers with `max(g,h)>=G` gives

`O((K/e)(T^2/G + T(log 2T)^2))`.

Thus for `G=L^{B_g(A)}` after the final Fourier/localizer log budget is fixed, large same-side gcd layers are arbitrary-log negligible. The proof also shows the retained exact layers have natural reciprocal-square density `1/(g^2h^2)`, so they should be aggregated with this density rather than charged by raw layer count.

## 5. Stronger primitive-determinant deletion

Instead of only counting raw small `r`, G668 counted the reduced shift `s=r/(gh)`. For fixed `k,g,h,s`, `r=ghs` is fixed and `t` lies in at most one class modulo `gh`, hence

`# {1<=|s|<=S} << (K/e) sum_{|s|<=S} sum_{gh<<T/|s|}(T/(gh)+1)`.

Elementary bounds

`sum_{gh<=X}1/(gh) << (log 2X)^2`, `#{gh<=X} << X log(2X)`

give

`# {1<=|s|<=S} << (K/e)(T S (log 2T)^2 + T(log 2T)^2)`.

Relative to `(K/e)T^2`, this is

`O((S/T)(log 2T)^2 + (log 2T)^2/T)`.

Therefore `1<=|s|<=T L^{-B_s(A)}` is arbitrary-log negligible. In determinant language this is

`0<|XY'-X'Y|<=|c_2| T L^{-B_s(A)}`.

This strictly contains the raw small-r deletion when the same threshold is used, and can remove tuples with macroscopic raw `r` if the same-side common gcd product `gh` is responsible for the large raw shift.

## 6. Two-Möbius reparametrization with exact gcd layers

For fixed surviving `E,E',r`, rederived

`k=kappa+aj`, `n=q_E-Ej`, `n'=q_E'-E'j`, `E'q_E-Eq_E'=c_2r`.

Then imposed the exact `h=(n,n')`. Since `(E,h)=1` and `h|r`, `h|n` fixes one class `j=j_0 (mod h)`. Put `j=j_0+h ell`, define

`Q_E=(q_E-Ej_0)/h`, `Q_E'=(q_E'-E'j_0)/h`.

With `E=gX`, `E'=gX'` and `u=g ell`, obtained

`Y=Q_E-Xu`, `Y'=Q_E'-X'u`, `u=0 (mod g)`,

`(X,X')=(Y,Y')=1`, and

`X'Q_E-XQ_E'=c_2 s`.

Thus the clean reduced theorem target is a growing-coefficient two-Möbius correlation on a small retained progression `u=0 mod g`, coupled to the outer primitive endpoint signs `mu(X)mu(X')` and the exact physical Fourier/localizer coefficient. The progression selector `g`, target sieve, target gcd masks, endpoint supports and physical kernel cannot be discarded.

## 7. Diagnostic checker

Created `outputs/G668/checker.py`.

The first deliberately broad incidence diagnostic failed `(g,h)=1` because it included tuples outside the exact target-coprime selector domain. This was not a counterexample to the proved lemma; it was a useful hostile warning that the selector is essential. The checker was repaired to restrict to legal endpoint target-coprime support.

Final output:

```text
identity/reparam cases: 152811
incidence diagnostic tuples: 358202
G= 5  large_same_side_gcd_fraction=0.143584  small_primitive_s_fraction=0.493889
G=10  large_same_side_gcd_fraction=0.063958  small_primitive_s_fraction=0.324716
G=20  large_same_side_gcd_fraction=0.028442  small_primitive_s_fraction=0.206800
G=40  large_same_side_gcd_fraction=0.013417  small_primitive_s_fraction=0.127515
G668 checker: PASS
```

Finite checks are diagnostic only; every promoted identity/count has a direct proof.

## 8. Blind provisional freeze

Wrote `outputs/G668/PROVISIONAL.md` before any forbidden comparison object was read.

Frozen provisional SHA-256:

`57D5BA283C3455AC15B756E22FAD80341259B19AFB8516BEA0E810AE67D95D38`

Wrote `PROVISIONAL.sha256` and set `PROVISIONAL.md` read-only. Only after this freeze did the comparison phase begin.

## 9. Post-freeze comparison with G659 / later parent routes

Read after freeze:

- G659 RESULT SHA-256 `1d590c75a93787422b729dfaa9ad00300eaaf3a4b6b076cce6d5898d3e9ac966`;
- G659 TRACE SHA-256 `2545ff0e6419341018f427ca8b92d683ad697eafd747c91178f0e4ecf90d18e2`;
- Route321 SHA-256 `4a56d15bdda2f08c20f0d47dc9be529c2a6b3a38c116e38ed0a0a17f781b3c94`;
- Route322 SHA-256 `09d23e6ac82d7099cb6342d481832c9b45e4b7b15bea4c7483876e3471da6ff7`;
- Route325 SHA-256 `d56b40d934de23fda3387e622accab8c3020e0d2fcded89e4d4f8d4949d3463d`;
- Route326 SHA-256 `c7a2af0eec1a258f5303c278f8f6f4dd34a7a4739999321e4502f260906922c9`;
- Route328 SHA-256 `5391dbd1cf5bf5180c34b6327fa654642dfe9c2f4aa3a0c1693f870630d14bd4`.

Comparison findings:

1. **Independent confirmation:** G659's two claimed structural deletions are correct on the exact selector domain. G668 supplies the requested blind hostile replay and therefore supports promotion of the Route321 incidence component.
2. **Strict strengthening:** G659 only deletes raw `0<|r|<=T L^{-B}`. G668's frozen blind proof deletes the larger class `0<|s|<=T L^{-B_s}` after exact same-side gcd peeling, where `s=r/(gh)`. This is a genuinely stronger primitive-determinant deletion.
3. **Cleaner gcd accounting:** G659 treats the E-side and n-side large-gcd tails separately. G668 proves the exact joint `(g,h)` layer bound `O((T/(gh)+1)^2)` and the reciprocal-square restoration principle.
4. **Selector robustness:** the checker failure/repair shows why the target-coprime selectors used in G659/Route321 cannot be omitted from a parent rewrite.
5. **Later Route326 compatibility:** Route326 subsequently makes the large-`d/e` target-sieved Möbius BV deletion unconditional. G668's incidence lemmas are internal to each surviving `(d,e)` state and do not use the old conditional ratio gate, so they remain valid verbatim on the narrower Route328 H4 ordinary survivor.
6. Route322 concerns the exceptional short-v branch and does not alter the ordinary linked incidence argument.

## 10. Final result direction

Final RESULT should classify:

- G659 raw small-r deletion: independent PASS;
- G659 large same-side gcd deletion: independent PASS;
- exact joint gcd peeling and primitive determinant: new G668 proved lemmas;
- small primitive determinant `s` range: new strict strengthening;
- all medium/large primitive determinant layers: still OPEN analytically;
- clean reduced growing-coefficient two-Möbius aggregate with exact selectors: OPEN;
- whole H4 and Goldbach: OPEN.

No external theorem is newly used positively. No Lean/lake. No push.

## 11. Final freeze / scope / secret / durable completion

Final `RESULT.md` was UTF-8 validated, frozen read-only, and hashed as

`B38C3D166C3A15A32529C789DDA56621F4BB6DBCD64EAD4BB66D91DB984E2318`.

`RESULT.sha256` was written with that digest. `git status --short -- outputs/G668` showed only the child-owned untracked directory. The G668 output tree contains only `checker.py`, `PROVISIONAL.md`, `PROVISIONAL.sha256`, `RESULT.md`, `RESULT.sha256`, and `TRACE.md`. Local secret scan returned zero findings. LWS `child-spawn-status` returned no unresolved spawn records. `child-complete goldbach-g668-260831` then succeeded with completion ref `sha256:B38C3D166C3A15A32529C789DDA56621F4BB6DBCD64EAD4BB66D91DB984E2318` and legacy state `COMPLETED`.

No Lean/lake and no push were run.
