# G966 TRACE — reverse-sequence double-sieve successor theorem

Date: 2026-09-02

## Task and protocol

Task: `tasks/G966.md`, SHA-256 `d28bc69d473c7678950473f87b8867aaf5af848191dfea3e72b2168e4ae88970`.
Prompt: `tasks/G966_PROMPT.txt`, SHA-256 `c83f2a5a2311d0eed4ba64af33bdc39e2ded5b73c1fd340c6d1481fdc128beb8`.
Protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

No STRICT BLIND fence appears in G966. Only `outputs/G966` was written. No Lean/lake and no push were used.

Durable child id: `goldbach-g966-260901`.
Logical session: `s_0902426a868532c27281cc9b`.

## Step 1 — read G900 and isolate the exact missing theorem

G900 RESULT SHA-256:
`2e14631bd7ebf1df08aab299ff99a62f075f17f7f0af78568d581691f3c08e96`.

G900 established two facts that G966 kept as hard constraints:

1. Direct application of Wu Proposition 4.4 to the original Chen sequence is source-legal but quantitatively much worse than the Bado bad-semiprime bound.
2. The tempting replacement `4/L -> 4(1-H_Wu(2L))/L` in the reverse Bado sequence is illegal because Wu's `H` is defined for his specific Chen sequence and weight class.

The successor target is therefore a theorem for the reverse product sequence itself.

## Step 2 — frozen project inputs

Read and used:

- G851 RESULT SHA `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`.
  Used for source-legal local-scale fixed-residue distribution transfer, compact endpoint margins, modified Iwaniec weights, separation of coupled inequalities, and fixed-target residue uniformity.
- G856 RESULT SHA `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`.
  Used for the maintained repaired support and comparison threshold.
- G801 RESULT SHA `38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289`.
  Used for physical one-count, `r|N or q|N` false-survivor deletion, complement-1 endpoint, and sign firewall.
- G802 RESULT SHA `e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1`.
  Used for singular-series normalization and prime-pair mass.
- G901 RESULT SHA `3226480e5412589ee2bb5623fed8d0f000991e19207ad97185e66d3dc5403264`.
  Read only for comparison; no G901 correction was imported into the G966 bound.

## Step 3 — primary Runbo Li source

Primary published PDF:
`outputs/G806/sources/li_2026_published.pdf`
SHA-256 `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Current arXiv v4 archive:
`outputs/G806/sources/arxiv_2405.05727v4.tar`
SHA-256 `f8d4f90b876fc1691b20bc213dcd1eb86733768fa8a7ed0bafa1408fdff88976`.

Extracted v4 TeX:
`outputs/G806/sources/arxiv_v4/main.tex`
SHA-256 `15ba8738602051e6916d772e92b225755fa8448f2eb7974e11d38fe5d6c328b1`.

Current web status checked 2026-09-02:
- arXiv `2405.05727v4`, last revised 2025-05-31, title *On Chen's theorem, Goldbach's conjecture and almost prime twins II*;
- v4 abstract states the fixed-target `1.9728` theorem;
- Mathematical Reports volume 28(78), nos. 1–2 (2026) lists the published paper;
- targeted search found no correction or withdrawal affecting the used statements.

Important source distinction: the arXiv experimental HTML default page can display an older version. G966 used the explicit `v4` record and the local v4 source archive, not the stale default rendering.

### Switched product theorem

In local v4 TeX, Lemma `l22` states the switched product discrepancy estimate. It permits arbitrary `k` prime factors in short intervals and controls, with modified Iwaniec weights, the difference

`sum_{p1...pk = N mod q} 1 - 1/phi(q) sum_{(p1...pk,N)=1} 1`

at the anatomy-dependent distribution level.

The exact reverse identity is

`d | N-rq` iff `rq = N mod d`.

Setting `k=2` gives the physical reverse product congruence.

### Li three-Buchstab functional

Li's switched Goldbach term `S11` is rewritten as a sieve over a switched sequence `A'`. The source then expands from `N^(1/500)` through `N^(25/128)` with three alternating Buchstab layers and applies the switched distribution lemma plus Iwaniec's linear sieve.

The source defines `G1` and records

`G1 < 6.06932`.

Its sieve bound contains the factor

`2 C(N) |A'| G1 / (e^gamma log N)`.

Therefore the normalized local sieve coefficient is `2 e^(-gamma) G1`.

## Step 4 — primary Lichtman source

Archive:
`outputs/G806/sources/lichtman_2309.08522/src.tar`
SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Main source used:
`outputs/G806/sources/lichtman_2309.08522/src/primesAPGold2.tex`
SHA-256 `8567ad5b272d8e2fbad07db6bccacd6629905f3934d3a5ac03c39fb61abf270e`.

Directly rechecked:

- Well-factorable Type II proposition: residue uniformity up to `|a|<x^alpha`; proof target later explicitly uses `sup_{0<|a|<x^(1+eps)}`.
- Divisor-function in progressions proposition: `sup_{a != 0}`.
- separation lemma: uniform in arbitrary nonzero residue and supports finitely many coupled monomial inequalities.
- modified Iwaniec upper/lower linear-sieve weights: same sieve upper/lower bounds as ordinary weights and well-factorable.
- anatomy function for alpha=1, theta=7/32.

These interfaces justify replacing the global source scale by each physical local product scale `x=N^(1+o(1))` while keeping the fixed growing residue `N`. All applications retain fixed epsilon margins.

## Step 5 — physical one-count audit

For a physical bad representation

`N = p + r q`, `r <= q`,

the factor order is unique. The smaller factor determines one rho block. No factor 2 is introduced.

The sieve sequence in one box is

`B_rho = {N-rq}`.

Delete `r|N` or `q|N`, already proved negligible in G801. If a positive composite `m=N-rq` survives the sieve to `N^(1/2)`, its least prime factor is below `N^(1/2)`. Since all primes not dividing `N` below that threshold are sieved, the least factor must divide `N`; then it divides `rq`, hence equals `r` or `q`, contradicting the deletion. The value `m=1` is an O(1) endpoint.

Thus the terminal sieve equals the desired prime-complement count up to frozen negligible repairs.

## Step 6 — sign chronology

The reverse upper recursion is not combined with Bado's prior one-Buchstab lower correction.

Use

`S(B,sqrt(N)) <= S(B,N^(25/128))`.

Then the exact Buchstab expansion from `z0=N^(1/500)` is

`+ S(B,z0)`
`- sum S(B_p1,z0)`
`+ sum S(B_p1p2,z0)`
`- sum S(B_p1p2p3,p3)`.

The analytic bounds follow the visible signs:

- `+` initial: upper sieve;
- `-` first layer: lower sieve;
- `+` second layer: upper sieve;
- `-` third layer: lower sieve.

Modified linear-sieve weights remain signed algebraically. Once a discrepancy is bounded in absolute norm, internal signs are dead and never reused. The negative saving comes only from the still-visible Buchstab signs.

The inequalities `p3<p2<p1` encode unique Buchstab chronology and do not create new physical representations.

## Step 7 — local coefficient

Using Euler's constant

`gamma = 0.57721566490153286060651209008240243104215933593992`

and Li's source value `G1<6.06932`, direct high-precision Decimal arithmetic gives

`2 exp(-gamma) * 6.06932 = 6.8153545456043349978...`.

G966 seals the intentionally looser coefficient `6.85`.

This means the local terminal reverse bound is

`S(B_rho,sqrt(N)) <= (6.85+o(1)) C(N)|P_rho|/log N`.

No `Delta(L)` or G901 saving is subtracted from this value.

## Step 8 — global integration

Frozen G802 supplies

`dX_rho = (1+o(1)) N/log N * d rho/[rho(1-rho)]`.

Therefore

`B_a(N) <= (6.85 I(a)+o(1)) C(N)N/log^2 N`,

where

`I(a) = int_{tau(a)}^(1/2) d rho/[rho(1-rho)]`.

Exact algebra:

`I(a) = -log(a-1)`.

Thus

`K_rev(a)=6.85[-log(a-1)]`.

## Step 9 — conservative theorem point

Exploratory arithmetic showed that the raw source coefficient `6.81535455...` crosses `1.9728` near `a=1.74866472`; even the rounded `6.82` coefficient crosses near `1.74881235`. This made `a=1.749` numerically plausible.

G966 did **not** freeze that tighter point. To retain large slack against the displayed source numerical constant and the local-scale interface, the sealed point is

`a=1.75 = 7/4`.

At this point:

`tau=3/7 > 21/50`, and `1/a=4/7 <29/50`, so the full bad range has fixed rational support margin.

The standard-library certificate `check_g966.py` proves:

`6.85 log(4/3) = 1.9706221962946993529586501910577...`

and

`1.9728 - 6.85 log(4/3) = 0.00217780370530064704134980894228... > 0`.

The maximal local coefficient compatible with equality at `a=1.75` is

`6.85757017525193779279...`,

corresponding to `G1=6.1069145467867172998...`. Li's `6.06932` is well below this.

## Step 10 — theorem implication and status

Runbo Li's published theorem gives the fixed-target lower count coefficient `1.9728`. G801/G802 repair the complement-1 endpoint, terminal false survivors, one-count, and common `C(N)` normalization.

Since the G966 bad coefficient is strictly below `1.9728`, every sufficiently large fixed even `N` has at least one representation outside the bad branch. Therefore there exist primes `p,q` and `r=1` or prime with

`N=p+rq`, `r<=q^(3/4)`.

This is Proposition `(1+1.750)`.

Claim status is deliberately **candidate_breakthrough / internally proved from stated literature inputs**, not hostile-certified. Required next audit: independent reconstruction of the local-scale switched corollary, transfer of Li's `G1` functional to the exact Bado packet, and independent numerical certificate.

Binary Goldbach remains OPEN.

## Reproducibility commands

Expected checker output begins:

`G966 CHECK PASS`

and includes the source local coefficient, sealed coefficient 6.85, `K_safe`, and the positive margin.

Final operational checks are recorded after running the checker, scope validation, secret scan, SHA-256 generation, and read-only freeze.

## Final pre-freeze validation

Arithmetic certificate: `python outputs/G966/check_g966.py` returned `G966 CHECK PASS`.

Text validation after normalization:

- `RESULT.md`: UTF-8 clean, zero U+FFFD, zero tabs, zero trailing-whitespace lines.
- `TRACE.md`: UTF-8 clean, zero U+FFFD, zero tabs, zero trailing-whitespace lines.
- `check_g966.py`: UTF-8 clean, zero U+FFFD, zero tabs, zero trailing-whitespace lines.

Scope validation:

- `git status --short -- outputs/G966` showed only `?? outputs/G966/`.
- `git diff --check -- outputs/G966` returned clean.
- Local secret scan on `outputs/G966/**/*` returned zero findings.

Pre-freeze artifact hashes:

- `RESULT.md`: `f3595ed490b56936812e843448527b17c973ec33e80fe44734739cba4564bcb2`.
- `check_g966.py`: `00b4bcfd0815e987b90de1918458449aa6004519f140abb0a6acd40c598d02a2`.

The RESULT hash is the completion reference to be written to `RESULT.sha256` and supplied to the durable child completion command. RESULT is frozen read-only only after the final hash sidecar is written.
