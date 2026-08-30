# G338 TRACE — independent hostile duplicate of current-geometry prime lift

## T00 — independence / durable session

- Child: `G338`; durable task: `goldbach-g338-260830`.
- Fresh Local Shell logical session: `s_f2dea48952fdd45a895b16eb`.
- Active run used for the work: `r_126a46ba1869667a32a5447f`.
- Bound with:
  `PYTHONPATH=src python -m lws child-bind-session goldbach-g338-260830 --session-id s_f2dea48952fdd45a895b16eb`.
- `tasks/G338.md` explicitly declares this an independent hostile duplicate of G337. **No `outputs/G337/RESULT.md` or `outputs/G337/TRACE.md` was read.** Source-discovery commands explicitly excluded `\\G337\\` when traversing outputs.
- Pre-write `outputs/G338` was absent and `git status --short -- outputs/G338` was empty.
- No Lean/lake command was run. No push was run.

## T01 — task/protocol and frozen source ledger

Read independently:

- `tasks/G338.md` — SHA-256 `BDE26A92AC212886DA1A26119695DA10BDE751FF03524E91844EB06BF83019AC`.
- `00_RESEARCH_PROTOCOL.md` — `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- Route111 — `FD13A3E30755E0222C2B477323A76A60B358BCEDA04FF275AE018334FA1E85EA`.
- Route113 — `062B2E4901EAE74A486D324704DC0149164C37B62DBB1A181C88EB7DD17A9CD8`.
- Route118 — `39D2753D51674A508FDF45CC87417FDA1809D127184A74589E9663020730401F`.
- Route125 — `353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085`.
- Route128 — `5D3710EB983071CAB6B1311675622E895C71DFC4773FC19405957738D8985918`.
- Route135 — `024CD34B8D0C0BFFA2161C9D5B1D18CC1AE04AE22444FE38C212A4CFDD38C153`.
- Route136 — `0579F15EA07F8C6AF1BA8FA8795E763C97BAA0D95D02F37F04F6FFFAF19A501C`.
- Route137 — frozen `file_read` SHA-256 `03AC4DF8D366EACD6FED438C228EE7C620206E8E9BCFD3933B5592A24AB5D30D`.
- Route097 — `D89A9B65A7F34300E2E72EC0B47D1223D9246E8C5581CE3CB955A2FA14477261`.
- Maynard source tar `literature/maynard_2006.08250_source.tar` — `C7AD67993081A9901AE8C7A6C2D6641AFAB3B3E645BB1DBF2CDFCB73F0550AF0`.
- Motohashi 1976 PDF — `C07DB13F6AE4750E8FFF4FB7122F2A44374669CA484CAFD1151B4B3E370F096C`.

### Concurrent parent-source drift guardrail

The first independent read of `PARENT_ROUTE_138_prePoisson_Maynard_loglift_factorable_H5_candidate.md` had SHA-256
`500F1C78AFE7E50B626CF43364F5996CAC2C0DA1D51BDCA1CAB81542D2D91842`.
Later, while this child was running, the same path hashed as
`0AFD56E22095F2274D68B44D7D546E59D872FB3376BE4A3F341B595A2BEA5B7C`, and a new Route139 file appeared. To preserve the independent-duplicate fence, the analysis uses the **earlier frozen Route138 snapshot** and did not reread the changed Route138 or the later Route139. This prevents a concurrent G337 integration from leaking into G338.

## T02 — baseline geometry

Route135 says that for `A=N^alpha`, `M=N^beta`, the complete lifted box is solved at fixed margin inside

`E1 = 7/10(alpha+beta)+1/4 max(alpha,beta)+3/20 < 1`,

`E2 = 7/8(alpha+beta)+1/8 max(alpha,beta) < 1`.

At `alpha=1/2`, the complete whole-box wall is `beta=10/19`. Route128/135 already close the zero mode; G338 therefore did not treat zero frequency as a new obstacle.

## T03 — exact convolution identities

Used only elementary Dirichlet convolution:

`Lambda = mu * log`, hence

`mu*Lambda = mu*(mu*log) = (mu*mu)*log = -mu log`.

Thus for `y>1`

`mu(y)=-(1/log y) sum_{rt=y} mu(r)Lambda(t)`

and the Route125 formula

`mu(y)=-(1/log y) sum_{mf=y} (mu*mu)(m) log f`

are the same triple convolution with different parentheses.

### Prime-only refinement

Proved exactly:

`mu(y)=-(1/log y) sum_{rp=y, p prime, (r,p)=1} mu(r) log p`.

Squarefree proof: `mu(y/p)=-mu(y)` and `sum_{p|y}log p=log y`. Nonsquarefree proof: primes with `p^2|y` fail `(y/p,p)=1`; all remaining quotients remain nonsquarefree, so their Möbius value vanishes.

Finite checker passed for every `2<=y<=5000`.

A separate checker verified both raw triple-convolution forms through `y=500`; prime-power cancellation was inspected explicitly for `4,8,9,12,18,25,27,45`.

## T04 — sign audit: prime localization is positive anatomy

For squarefree `y`, a prime-factor contribution equals

`-mu(y/p) log p/log y = mu(y) log p/log y`.

Therefore every prime bin inherits the original `mu(y)` sign with a nonnegative weight, and the bin weights sum to one. This refutes any claim that the act of selecting the prime factor itself creates a new sign cancellation.

## T05 — factor-length mismatch / exact recombination

On `r~R`, `t~T`, expand `Lambda(t)` as `sum_{df=t}mu(d)log f` with `d~D,f~F`. The Route125 variable is exactly `m=rd`, so `M~RD` and in exponents `beta=rho+delta`.

A localized `(r,d)` cell has coefficient `mu(r)mu(d)`; only after summing all `rd=m` factorizations does it become `(mu*mu)(m)`.

Therefore `rho=beta` is not a legal general identification. This was one of the task's requested factor-length hostile checks.

## T06 — exact gcd/progression reduction

Prime-only lifted model:

`-sum_{ab+rp=N} mu(a)mu(r) [log b log p/log(rp)] W`, with `p` prime and `(r,p)=1`.

Let `g=(a,r)`. Since `a,r` are squarefree on support:

- `g|N` is necessary;
- `a=ga0`, `r=gr0`, `N=gN0`;
- `g,a0,r0` are pairwise coprime;
- `mu(a)mu(r)=mu(a0)mu(r0)`;
- reduced equation: `a0 b+r0 p=N0`;
- prime modulus: `q=a0=a/g`;
- residue: `p=N0 inverse(r0) (mod a0)`.

The residue is primitive iff `(N0,a0)=1`. If `h=(N0,a0)>1`, a prime solution must divide `h`, hence divides fixed `N0`. A brute checker over small fixed even N/a/r data verified this exceptional-support implication in 10083 nonprimitive cases.

## T07 — direct prime-AP length no-go

Take `A=N^(1/2+o(1))`, `R=N^(rho+o(1))`, `P=N^(1-rho+o(1))`.

For fixed `g`, `a0~A/g`, `r0~R/g`, and the equation leaves at most `P/a0+1` integer p-values. Hence total integer solutions for fixed g are

`<< RP/g + AR/g^2`.

If `q=a0<=P`, then `g>=G=A/P=N^(rho-1/2+o(1))`. Since `g|N` and `tau(N)=N^o(1)`, all such layers total

`<< N^o(1)(N/G+AR/G^2)=N^(3/2-rho+o(1))`.

At `rho=10/19`, `P=N^(9/19)`, `G=N^(1/38)`, and the total is `N^(37/38+o(1))` before using any prime cancellation.

Therefore the dominant layer at the current wall has `q>P`: fixing outer variables yields an interval shorter than one modulus. Ordinary prime-AP asymptotics cannot be the missing theorem there.

For comparison only, the classical level-1/2 condition `q<=sqrt(P)/log^B` would require an even larger gcd, `g>=A/sqrt(P)=N^(rho/2+o(1))`; these layers are smaller still. Motohashi 1976, p.273, property (C), records the standard `q<x^(1/2)(log x)^(-B)` equidistribution scale with primitive residues. This comparison is not needed for the theorem-free `q>P` negative certificate.

## T08 — small-prime / nonprimitive hostile check

The `p=2` slice for even fixed `N` is

`-log2 sum_{ab+2r=N,(r,2)=1} mu(a)mu(r) [log b/log(2r)] W`.

It is a macroscopic fixed-target affine two-Möbius family, not an additive endpoint. When reduced `a0` is even it is precisely a nonprimitive prime-residue exception. Thus “exceptional primes divide N” is insufficient to delete nonprimitive layers: fixed small exceptional primes may support a full outer family.

Long exceptional primes `p~P>=N^eta` are sparse by direct counting (`N^(1-eta+o(1))` scale); the small-prime anatomy is the real guardrail.

## T09 — prime-AP main term ledger

Every primitive prime/product AP estimate used here is centered. Its principal `1/phi(q)` term retains the outer Möbius signs and fixed-N weight and is not zero sectorwise. G338 never deletes the AP error while forgetting this main term.

This does not contradict Route128/135: their zero-mode theorem applies after the **complete Route125 recombination** inside the certified polygon. A partial prime or modulus anatomy outside that complete recombination must retain its main term.

## T10 — Maynard primary-source audit

Primary source read directly from `literature/maynard_2006.08250_source.tar`, `Uniform.tex`:

James Maynard, *Primes in arithmetic progressions to large moduli III: Uniform residue classes*, arXiv:2006.08250.

Section 5 `Main Propositions`, Proposition 5.3 inferred from the section theorem counter; source label `prpstn:Zhang`, title `Type II estimate near x^{1/2}`.

Exact source-facing data used:

- `|alpha_n|,|beta_m| <= tau(.)^A`;
- `alpha_n` satisfies Maynard's Siegel-Walfisz condition;
- `Q1 Q2=x^(1/2+delta)`, `NM~x`;
- `Q1^7 Q2^12 < x^(4-10 epsilon)`;
- `x^(2delta+epsilon)Q1 < N < x^(1-epsilon)/Q1`;
- conclusion averages in L1 over `q1~Q1,q2~Q2`, with suprema over the displayed **primitive** residue classes, for the centered product discrepancy
  `1_{nm=a (mod q1q2)} - 1_{(nm,q1q2)=1}/phi(q1q2)`.

On a reduced factorable modulus anatomy of `rt=N (mod a)`, take `r` as the SW factor and `Lambda(t)/log N` as the other divisor-bounded factor. The theorem treats that second factor as arbitrary divisor-bounded data; its primality gives no better source inequality.

Eliminating the selected modulus-factor exponent gives exactly the Route097/Route138 polygon

`22 alpha-5 rho < 9`, `12 alpha+5 rho < 9`

with fixed epsilon margins in the literal theorem. At `alpha=1/2`, the open-limit corridor is `2/5<rho<3/5`.

At `rho=10/19`, the epsilon-free margins are `12/19` and `7/19`; hence there is ample fixed epsilon room. But this remains only a reduced factorable centered-discrepancy theorem: principal term and nonfactorable modulus anatomy are outside it. This is exponent-redundant with existing Routes097/138, not a new prime-lift whole-box result.

## T11 — research classification

Certified/proved internally:

1. exact prime-only lift with `(r,p)=1`;
2. positive anatomy partition of the Möbius coefficient;
3. exact factor-length relation `M=RD` after expanding Lambda;
4. exact gcd/progression reduction;
5. theorem-free large-gcd counting lemma, giving `N^(37/38+o(1))` for all `q<=P` layers at the `10/19` wall;
6. exact recombination back to the Route125 `(mu*mu)(m)` coefficient.

Negative findings:

- direct prime-AP does not control the generic wall layer;
- nonprimitive small-prime layers cannot be discarded by counting prime divisors of N alone;
- the Maynard factorable attachment is real but partial and exponent-redundant;
- no new complete or full off-zero Route125 beta-box beyond `10/19` is certified.

Goldbach remains OPEN.

## T12 — finalization placeholder

`RESULT.md` is written once from the research state above and will now be frozen. Its SHA-256 and final LWS completion evidence are appended below **without modifying RESULT.md**.


## T13 — frozen RESULT and pre-completion scope verification

`RESULT.md` was frozen read-only immediately after its single final mathematical write.

Final frozen `RESULT.md` SHA-256:

`BD9045952AE374F26C53B8778094FE2E56CBA8BA26A33D22510AACE168B601C1`

Pre-completion verification:

- `RESULT.md`: read-only, 15608 bytes;
- `TRACE.md`: mutable trace only;
- no other file or directory exists under `outputs/G338`;
- `git status --short -- outputs/G338` reports only `?? outputs/G338/`;
- no Lean/lake command was run;
- no push was run.

`RESULT.md` will not be modified again.
