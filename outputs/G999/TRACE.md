# G999 TRACE — hostile audit of the G940 Burgess H4 deletion

Date: 2026-09-01
Durable child: `goldbach-g999-260901`
Logical session: `s_ef9a24e6880326ba9343f6ce`

## T00 — task/protocol and durable binding

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G999.md`, SHA-256 `1c9d9f49968ecf6b50b3f1478b7e46991d5dd60488291cfe20e1a6fd5b7a255d`.

Task is not STRICT BLIND. Started a new durable Goal session and bound

`goldbach-g999-260901 -> s_ef9a24e6880326ba9343f6ce`.

No target averaging is permitted. No Lean/lake. No push. All writes are confined to `outputs/G999`.

## T01 — frozen dependency gate

Read and hash-validated the actual theorem ancestry.

Frozen/read-only/hash-valid:

- G879 RESULT `b530a15626751b5fa60eaf65ef86f88480d143271d31ff9a3e5e9ae742ebb5bc`;
- G882 RESULT `d853d388c7b24617ea2ae92995e5858fa9037b1ec8ebc72c584e5a8ea9107311`;
- G939 RESULT `832adb8c2e81178ca6baec776d9213c8b5a6f4b1efe41f743723b89e528b6364`;
- G940 RESULT `819a707d74b3e72ec1702235de1f5aa4a811be0d2da2929e07ce1144da3219d6`.

All four sidecars matched exactly and all four RESULT files were read-only.

G939 supplies the repaired full-line physical `k` residue and proves that all subsequent physical restoration surrounding a row estimate is fixed-polylogarithmic. G879 independently hostile-certifies the aggregate restoration ledger. G882 supplies the synchronized exceptional-conductor lower bound after direct attachment to KMT. G940 is the theorem under audit.

## T02 — primary/current Burgess source audit

Read directly:

D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2, local text SHA-256

`fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d`.

The primary theorem states: for primitive `chi mod q`, positive integer `H<=q`, and spaced starts `N_j`,

`sum_j max_{h<=H} |S(N_j;h)|^(3r) << H^(3r-3) q^(3/4+3/(4r)+epsilon)`

under, in particular, the cube-free condition and

`H >= q^(1/(2r)+epsilon)`.

For `J=1`, taking the `3r`-th root gives exactly

`max_{h<=H}|S(N;h)|
 << H^(1-1/r) q^((r+1)/(4r^2)+epsilon/(3r))`.

This is precisely the maximal-prefix form needed by Abel summation; no separate bound for tiny prefixes is being invented.

Current-status check on 2026-09-01: arXiv lists v2, last revised 2012-05-08, as the current version. The arXiv page records the v2 change as minor changes/reference addition; no later revision or withdrawal is shown.

Classification: primary-source literature interface PASS.

## T03 — primitive real conductor structure

Let `chi_*` be the synchronized primitive real exceptional character with conductor `q_*`.

For an odd prime power `p^a`, the kernel of

`(Z/p^a Z)^x -> (Z/p Z)^x`

has odd order `p^(a-1)`. A real character takes values in `{+1,-1}` on units, so it is trivial on every odd-order subgroup. Therefore any real character modulo `p^a` factors through modulo `p`; primitiveness forces `a=1`.

For `2^a`, `a>=4`, the kernel of reduction from units modulo `2^a` to units modulo `8` is the subgroup `1 mod 8`, which is exactly the subgroup of odd squares. A real character is trivial on squares, so it factors through modulus `8`. There is no nonprincipal primitive character modulo `2`.

Hence exactly

`q_*=q_2 q_o`,

with

`q_2 in {1,4,8}` and `q_o` odd squarefree.

CRT primitiveness implies `chi_*=chi_2 chi_o` with `chi_o` primitive modulo `q_o`.

Since G882 gives `q_* >>_C (log N)^C` for every fixed `C`, eventually `q_*>8`, so `q_o>1` on the asymptotic theorem range.

Classification: proved_lemma.

## T04 — bounded 2-adic split

Fix one literal G939 physical dyadic cell `k~K` and all external variables. Its live character-weighted row is

`sum_k chi_*(k) A(k)`

with

`A(k)=(log k) k^(-beta_*) F(log(k^2/m))`

and frozen variation bound

`||A||_infty + int |A'(t)|dt
 << K^(-beta_*)(1+log K)L^(C_F)`.

Split `k` into residue classes `a mod q_2`. Nonunits have `chi_2(k)=0`. On a unit class write `k=a+q_2 j`. Since `(q_2,q_o)=1`,

`chi_o(a+q_2 j)
 = chi_o(q_2) chi_o(j+a q_2^{-1})`.

Thus each of at most eight classes becomes an ordinary consecutive-interval sum of the primitive character `chi_o mod q_o`, multiplied by a constant local sign.

Under the change `k=a+q_2j`,

`d/dj A(a+q_2j)=q_2 A'(a+q_2j)`

and `dj=dk/q_2`, so the total variation is unchanged. A bounded union of physical support intervals costs only a fixed `O(1)` subdivision.

Classification: proved exact reduction.

## T05 — hostile Burgess exponent ledger

Fix once and for all `eta in (0,1/4)`. Choose

`r >= max(3,ceil(1/eta))`

and source parameter

`epsilon_B=eta/4`.

One residue-class interval has length `H~K/q_2`, hence `H~K` up to an absolute factor.

If

`K >= q_*^(1/4+eta)`,

then for sufficiently large `q_*`

`H >= q_o^(1/(2r)+epsilon_B)`

because

`1/(2r)+eta/4 <= 3eta/4 < 1/4+eta`.

The source upper condition `H<=q_o` also holds on the G939 short-`k` complement. The correct statement is only

`K <= q_*^(1/2+o(1))`,

not the equality `K=q_*^(1/2+o(1))` written once in G940 Section 5. Since `q_o>=q_*/8`, this upper bound gives `H<q_o` eventually. This is a wording repair only.

Divide the Burgess estimate by the trivial length. Using `q_o<=q_*` and the physical lower bound for `H`, the relative `q_*` exponent is

`-(1/4+eta)/r + (r+1)/(4r^2) + epsilon_B/(3r)`

`= -eta/r + 1/(4r^2) + eta/(12r)`.

Since `r>=1/eta`,

`1/(4r^2) <= eta/(4r)`,

so the exponent is at most

`-2eta/(3r)`.

Therefore

`delta_eta:=2eta/(3r)>0`

and the row receives a genuine fixed conductor-power factor

`q_*^(-delta_eta)`.

G999 independently checked this ledger for six `eta` values.

Classification: proved_lemma from primary Burgess.

## T06 — weighted smooth interval conversion

The Heath-Brown theorem controls `max_{h<=H}` uniformly in the start. Abel summation therefore gives for one transformed residue class

`|sum chi_o(j) B(j)|
 <= max_{h<=H}|S(j_0;h)|
    (||B||_infty + int|B'|)`.

The exact variation identity in T04 and the frozen G939 physical seminorm bound imply

`sum_{k~K} chi_*(k)A(k)
 <<_eta q_*^(-delta_eta)
 K^(1-beta_*)(1+log K)L^(C_F)`.

The same-seminorm absolute envelope is

`<< K^(1-beta_*)(1+log K)L^(C_F)`.

Thus `q_*^(-delta_eta)` is an actual relative cancellation factor exposed before positivity. The character sign is not reused afterward.

Classification: proved component row estimate.

## T07 — exceptional-conductor lower bound and current KMT source

Read directly the KMT primary TeX preserved by G940, SHA-256

`48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

In the proof of the Möbius corollary, Klurman--Mangerel--Teräväinen state that for moduli

`m <= X^(epsilon^200)`

carrying a real zero deeper than

`1-c0/log(X^(epsilon^200))`,

Landau--Page plus Siegel implies all such `m` are multiples of one

`q0 >> (log X)^B`

for any fixed `B` in the application.

Frozen synchronized H4 data give

`1-beta_* <<_A L^(-73/100)`,

`log q_* <<_A L^(1/2)`,

where `L=log N`.

Choose

`log X_dagger=K_A L^(1/2)`

with fixed `K_A` large enough to place `q_*<=X_dagger^(epsilon^200)`. Then

`(1-beta_*) log(X_dagger^(epsilon^200))
 << L^(-23/100) -> 0`,

so `q_*` itself belongs to the KMT exceptional-modulus set for sufficiently large fixed target `N`. Therefore `q0|q_*` and

`q_* >= q0 >>_B (log X_dagger)^B ~ L^(B/2)`.

Renaming `B` yields

`q_* >>_C L^C`

for every fixed `C`.

Current-status check on 2026-09-01: arXiv:1909.12280 lists v5 (2023-06-19) as current and gives the 2023 Proc. London Math. Soc. reference, DOI `10.1112/plms.12546`; the current journal page remains a research article and no correction/withdrawal affecting this statement was found.

Classification: literature + proved scale attachment; PASS.

## T08 — fixed-log restoration audit

The last possible hidden failure is whether the post-row physical restoration is truly only a fixed power of `L`.

Frozen G879 hostile-certifies exactly that for the legal matched-long family:

- target-sharing `h` is not restored by `tau(C)`; the row length gives
  `sum_h V_h^(beta_*) << X sum_{h|rad C}1/h << XL`;
- there is one synchronized conductor `q_*`, not a conductor ensemble;
- the material `tau` band has fixed-polylog length;
- the legal `lambda`/tensor/localizer decomposition has fixed-polylog total coefficient mass;
- one-count, parity and mask data are deterministic selectors or fixed-log restorations;
- hard nonsmooth breakpoints must be subdivided before a row theorem is used.

G939 separately repairs the extracted-residue Fourier chronology and states that the full physical residue row plus its central/far band repair has the same fixed-log restoration architecture. In particular the physical weight variation exponent `C_F` is fixed once the requested accuracy and smooth decomposition are fixed.

Hence for fixed requested `A` and fixed `eta`, there is one finite exponent

`C_rest(A,eta)`

such that after the Burgess row estimate the complete legal physical restoration costs at most

`L^(C_rest(A,eta))`.

Now `delta_eta>0` is fixed. Request the KMT/Siegel conductor lower bound with fixed exponent `C` satisfying

`C delta_eta > A+C_rest(A,eta)+3`.

Then

`q_*^(-delta_eta)L^(C_rest(A,eta)) << L^(-A-3)`.

The remaining logarithmic number of dyadic physical cells is absorbed by the spare powers. This proves the aggregate arbitrary-log deletion claimed by G940.

No uniformity in moving `eta(N)` is asserted; `eta` is fixed before taking `N` large.

Classification: PASS.

## T09 — exact scope and minor repair

Hostile audit found no mathematical failure in the G940 component theorem.

One sentence in G940 Section 5 says, inside the G939 short-`k` complement,

`K=q_*^(1/2+o(1))<q_o`.

The equality is not valid for all newly treated cells, which may be as short as `q_*^(1/4+eta)`. The proof only needs the upper bound

`K <= q_*^(1/2+o(1)) < q_o`.

Replacing the equality by this inequality repairs the wording and preserves every source condition and exponent estimate.

Therefore the hostile verdict is

`PASS WITH MINOR WORDING REPAIR / PROMOTE COMPONENT THEOREM`.

The valid theorem is:

for every fixed `eta in (0,1/4)` and every fixed `A>0`, on the frozen G939 matched actual-conductor residue corridor,

`K >= q_*^(1/4+eta)`

implies

`T_matched,K^* = O_{A,eta}(XY L^(-A))`.

Survivors remain:

- `K<q_*^(1/4+eta)` for each fixed `eta>0`;
- exact quarter-power endpoint `eta=0`;
- separate middle/upper short-`v` branch;
- high-actual-conductor branch;
- H4 and binary Goldbach.

## T10 — independent finite diagnostics

Wrote `outputs/G999/checker.py`. Passing output:

```text
G999 HOSTILE DIAGNOSTICS PASS
bounded_2adic_split_checks 704
burgess_exponent_ledger_checks 6
two_primary_square_subgroup_checks 10
finite checks are diagnostic only
```

The finite checks cover both primitive real modulo-8 local characters in the split identity, the exponent ledger, and the `1 mod 8` square-subgroup identity. They are diagnostic only; the infinite statements are proved in T03--T08 or imported from the stated primary sources.

## T11 — claim classification

- G939 repaired physical `k` residue chronology: frozen proved project input;
- primitive real conductor `q_*=q_2q_o`, `q_2 in {1,4,8}`, `q_o` odd squarefree: proved_lemma;
- bounded 2-adic reduction to primitive `chi_o mod q_o`: proved_lemma;
- Heath-Brown maximal Burgess theorem: current primary-source literature;
- `K>=q_*^(1/4+eta)` implies relative `q_*^(-delta_eta)`: proved_lemma;
- weighted smooth conversion: proved_lemma;
- KMT/Siegel `q_*>>_C(log N)^C`: primary-source literature + proved scale attachment;
- all physical restoration after the row estimate fixed-log: frozen G879/G939 + hostile re-audit PASS;
- aggregate arbitrary-log deletion: proved component theorem;
- G940 equality `K=q_*^(1/2+o(1))` on whole short complement: wording error; replace by upper bound;
- exact `eta=0` endpoint: OPEN;
- sub-quarter matched residue: OPEN;
- whole H4: OPEN;
- binary Goldbach: OPEN.

No Lean/lake. No push.

## T12 — freeze/hash and durable completion

Final pre-freeze checker passed. Strict UTF-8 validation found zero replacement characters, tabs, or trailing-whitespace lines in RESULT.md, TRACE.md, and checker.py. Scoped git status was only `?? outputs/G999/`; `git diff --check -- outputs/G999` was clean. Secret scan over `outputs/G999/**` returned zero findings.

`RESULT.md` was frozen read-only and `RESULT.sha256` written. Frozen RESULT SHA-256:

`FA7678D06C9AD455EF606EEB1D1A805EA0D0B69641B37017A19C7BA7A537D034`

LWS durable completion succeeded for `goldbach-g999-260901` with `durable_task_status=completed`, legacy state `COMPLETED`, generation 0, protocol revision 1, and completion ref `sha256:FA7678D06C9AD455EF606EEB1D1A805EA0D0B69641B37017A19C7BA7A537D034`.

No Lean/lake. No push.
