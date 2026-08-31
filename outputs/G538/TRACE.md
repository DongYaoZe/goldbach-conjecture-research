# G538 TRACE — H4 weighted fixed-target divisor transversality

Date: 2026-08-31  
Durable child: `goldbach-g538-260831`  
Logical session: `s_2d5eeff7d37487f1cdb506a8`  
Active run: `r_f506fea50666589691fe37bd`

## 1. Session / scope initialization

Started a new durable logical session in Goal mode and bound it with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g538-260831 --session-id s_2d5eeff7d37487f1cdb506a8
```

The bind command succeeded. The task packet was read from `tasks/G538.md`; because the file contains a NUL byte in its protocol line, PowerShell `Get-Content -Raw` was used after the normal file reader classified it as binary.

Ownership constraint observed throughout: all new files are under `outputs/G538/`.

No Lean/lake command. No push.

## 2. Mandatory project inputs

Read and audited:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G538.md`
- `synthesis/PARENT_ROUTE_226_H4_I30_wave19_frontier.md`
- `synthesis/PARENT_ROUTE_212_H4_beyond_joint_root_bulk_obstruction.md`
- `synthesis/PARENT_ROUTE_208_exact_H4_Route195_integration.md`
- `synthesis/PARENT_ROUTE_219_H4_critical_outer_convolution_map.md`
- `outputs/G500/RESULT.md`
- `outputs/G520/RESULT.md`

Relevant inherited H4 facts retained rather than rederived:

1. normalized fixed-target equation
   \[
   Ek+Bun=C,
   \qquad BXY\asymp C;
   \]
2. complementary bulk `k~K=C/Q`;
3. after `d=(Bu,k)`, set
   \[
   a=Bu/d,\quad b=k/d,\quad C'=C/d,
   \]
   and obtain
   \[
   bE+an=C',
   \qquad E=E_0-at,\quad n=n_0+bt;
   \]
4. fixed-layer leading absolute mass
   \[
   \mathcal M_d^{abs}\asymp XY(B,d)/d;
   \]
5. `d=1` has positive Euler-density primitive population and can be macroscopic;
6. the missing theorem is a fixed-adversarial-target signed reflected two-Möbius family estimate, not a generic target-average statement.

## 3. Guo one-conductor source audit

Read local primary source from G520:

- `outputs/G520/sources/guo_src/sections/01_introduction.tex`
- `outputs/G520/sources/guo_src/sections/09_exceptional_modulus.tex`
- `outputs/G520/sources/guo_src/sections/10_superpolylog_transfer.tex`
- `outputs/G520/sources/guo_src/sections/11_polynomial_average.tex`

The exact one-conductor facts used are:

- there is at most one primitive real Landau--Page conductor `q0` relevant to all outer calls;
- `q0` is larger than every fixed power of the local `R` parameter, ineffectively, if it exists;
- the exceptional shift set is
  \[
  \mathcal E_R
  =\{h:q_0/(q_0,h)\le\Omega\};
  \]
- its ambient cardinality is arbitrarily power-log sparse;
- if no exceptional character exists, the set is empty.

Important interface limitation retained: Guo controls logarithmically weighted same-direction Liouville correlations / progression Fourier objects. This is not automatically the H4 reflected squarefree Möbius component.

## 4. Exact divisor-target arithmetic attack

For selected H4 targets

\[
 h_d=C/d,\qquad d\mid C,
\]

define

\[
 r_d=q_0/(q_0,C/d).
\]

Prime-adic calculation:

if `v_p(q0)=a`, `v_p(C)=c`, `v_p(d)=j`, then

\[
 v_p(r_d)=\max(0,a-c+j),
\]

while

\[
 v_p(r_1)=\max(0,a-c).
\]

Therefore

\[
 r_1\mid r_d
\]

for every `d|C`. More generally `d1|d2` implies `r_{d1}|r_{d2}`.

Immediate exact consequence:

\[
 \exists d\mid C:\ r_d\le\Omega
 \iff
 r_1=q_0/(q_0,C)\le\Omega.
\]

Thus if any selected divisor target is Guo-exceptional, the target `d=1`, namely `h=C`, is already exceptional.

With the actual positive divisor weights

\[
 w_B(d)=(B,d)/d,
\]

we have `w_B(1)=1`. Hence

\[
 W_{exc}:=\sum_{d|C,r_d\le\Omega}w_B(d)
\]

has the exact dichotomy

\[
 W_{exc}=0
 \quad\text{if }q_0/(q_0,C)>\Omega,
\]

and

\[
 W_{exc}\ge1
 \quad\text{if }q_0/(q_0,C)\le\Omega.
\]

This is the main new G538 lemma. It rules out any uniform arbitrary-log weighted transversality statement derived solely from Guo exceptional-set sparsity.

It also sharpens G520: the hostile branch is not merely `q0|C`; near-divisibility with residual conductor at most `Omega` already forces the heavy target into the exceptional set.

## 5. Exact character-phase stress on the aligned branch

Tested the strongest exact-divisibility subbranch `q0|C'=C/d`.

On the primitive unit component `(abnE,q0)=1`, the H4 relation gives

\[
 bE+an\equiv0\pmod{q_0},
\]
so

\[
 E\equiv-a\bar b n\pmod{q_0}.
\]

For a quadratic character `chi mod q0`,

\[
 \chi(n)\chi(E)=\chi(-ab).
\]

This is independent of the affine parameter `t`.

Interpretation: if an exceptional-character main survives in both Möbius factors, their character phases are coherent on the reflected fiber. This is not a proof of a large H4 contribution, because the outer `mu(u) log k` sum remains signed; it is a proof that the inner exceptional phase is not an automatic source of cancellation.

## 6. Checker

Created only under G538:

`outputs/G538/check_g538.py`

SHA-256 at creation:

`425AF942DC2944B8A0E73A74D7915C7CBF2ED59F58C7EA605D0C4E1562993B5F`

It checks:

1. 5000 random instances of the exceptional-target existence dichotomy;
2. 2000 random instances of residual-conductor monotonicity over divisors;
3. 5000 random prime-conductor instances of the quadratic reflected phase identity.

Run output:

```text
PASS exceptional-target dichotomy: 5000 random cases
PASS divisor residual-conductor monotonicity: 2000 random cases
PASS quadratic reflected phase alignment: 5000 random cases
```

## 7. KMT exceptional-character source audit

Read:

- `outputs/G512/sources/kmt_intro.tex`
- `outputs/G512/sources/kmt_multiplicative.tex`
- comparison audit `outputs/G512/RESULT.md`

Relevant point: KMT variance subtracts a character selected for maximal pretentious correlation, not merely the principal character. Their Möbius specialization explicitly permits a single exceptional modulus and excludes its multiples; the source states this is necessary if Siegel zeros exist because they bias Möbius in arithmetic progressions.

Therefore the `q0` contribution is a genuine potential main component. It cannot be silently removed by principal centering.

## 8. Matomäki--Merikoski exceptional-zero Goldbach check

Downloaded primary arXiv source into G538:

- archive `outputs/G538/sources/matomaki_merikoski_2112.11412.tar`
- extracted source `outputs/G538/sources/mm_src/PrimesInShortsExc.tex`

The source proves a uniform Goldbach/prime-pair asymptotic under a quadratic Siegel zero with an additional target-dependent main factor.

For the Goldbach form, when the exceptional conductor `q` divides the even target `h`, their extra factor simplifies to

\[
 1+\chi(-1).
\]

So an aligned even exceptional character doubles the standard main, whereas an aligned odd character cancels that leading main. This is direct primary-source evidence that exact exceptional-conductor/target alignment is not generically a negligible error phenomenon.

This theorem is not used as an H4 estimate: its coefficient is `Lambda*Lambda`, not the isolated signed Möbius component.

## 9. Reflected Liouville source checks

Read Mangerel 2024 primary source already cached in G520:

`outputs/G520/sources/mangerel_src/LGConjV5.tex`.

It records the De Koninck--Germán--Kátai result under a sequence of Siegel zeros:

\[
 \frac1N\sum_{n<N}\lambda(n)\lambda(N-n)
\]

is small in a specified range, but explicitly only under

\[
 (N,q_0)=1.
\]

Thus the known reflected Siegel-zero cancellation excludes the strongest G538 target-aligned branch.

Also downloaded Mangerel's later conditional source:

- `outputs/G538/sources/mangerel_2412.17199.tar`
- `outputs/G538/sources/mangerel_cond_src/ShustermanV10.tex`

It proves quantitative reflected Liouville sign-pattern results under GRH. It is conditional and whole-convolution, so it does not close H4.

## 10. Current-literature search

A current web search was used to check whether 2025--2026 shifted-convolution literature had produced a fixed-adversarial-target theorem matching the H4 weighted divisor family. No matching theorem was located.

Recent divisor shifted-convolution results found concern divisor/automorphic coefficient classes or almost-all shifts, not the signed reflected Möbius component with fixed determinant and actual H4 divisor weights. Low-authority/unverified preprints were not used to support any claim.

## 11. Hostile conclusion

The intended “weighted divisor-target transversality” attack has a sharp split.

### Arithmetic-good branch

If

\[
 q_0/(q_0,C)>\Omega,
\]

then every target `C/d` avoids Guo's one-conductor exceptional arithmetic.

This is useful bookkeeping, but Guo's theorem still has the wrong reflection/weight/component interface, so no H4 deletion follows.

### Arithmetic-bad branch

If

\[
 q_0/(q_0,C)\le\Omega,
\]

then the heavy `d=1` target is exceptional with divisor weight exactly one. On exact divisibility `q0|C/d`, the quadratic character phases are constant along primitive reflected fibers.

Therefore:

- ambient density-one exceptional sets are insufficient;
- actual `(B,d)/d` weighting does not repair the selected-family problem;
- divisor distribution of the fixed adversarial target cannot force a logarithmic saving;
- exceptional-character arithmetic does not give free inner cancellation;
- a future proof must estimate the signed heavy layer / explicit exceptional main itself, or prove the full direct H4 weighted fixed-target theorem.

No claim is made that the actual H4 bad branch has a large lower bound. The no-go is specifically against deriving its required upper bound from exceptional-set transversality alone.

Goldbach remains open.

## 12. Provenance hashes

- protocol: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- G538 task: `60FD0766FC9BE649A459AEACD59875594D3A84E71A2F26B437325B40B641190E`
- Route226: `573EF58CFED81C40D31183227771CA4D620FA1FF2864FAF527E5EE890E494A72`
- Route212: `B6450CA9559A17387570CF7BE9739ABD39C4FB095A26428CB3C0F1E61888DA00`
- Route219: `F640327C683C9B85A89853ABF052219502D5428ABEFAE20218CFFD189D6EEA47`
- G500 RESULT: `1599697D907A181E6CCDB234C95F93116A1EA68CF1CFDCBE598E4FF706ED8231`
- G520 RESULT: `A10895459C505E1628F9C495FE7AE2811CD5F67E15930E9219DA7063CADC88EB`
- Guo introduction: `CD00415C9738CAA2A92C231E2670442A52648B66F686F65C6891F8F289E9DD2F`
- Guo exceptional-modulus section: `698796585D87045F8316172C642CB84A9A64A307955113E28CFED85300CDEAD2`
- KMT primary intro: `B6372366F0822DF876F3E749F6EE9990763873F2901977187B6B5945A0DDB5CE`
- Mangerel 2024 source: `08663FE3AD83B624608C6DD49485BAA17DB67356114E3024EA5E9D9F242A5EF5`
- Matomäki--Merikoski extracted TeX: `C6A316639C89830B8E88606DE61B0927BBF11434BD751C8E89C25C0CF8A18479`
- Matomäki--Merikoski archive: `1F18317DCDC1F577C0CDD77768974F3908FCEC170BD484E4511CEA6767F8DA85`
- Mangerel conditional extracted TeX: `C4D809BC06F46EAFC8BB1F51D3872BE486BD6905AAF31EF6E6D9A3D8085BCD42`
- Mangerel conditional archive: `FA6FAF0151B29BE4B665AA9E23D6C43643EE0C64F3E73ED7F0D4C6A93744A8F7`

Final verification/hash/completion is recorded below after RESULT stabilization.

## 13. Final verification and frozen RESULT

Final stabilized RESULT SHA-256:

`e45f211084aec9c89436de93130122a0d847e8b8221bfd1ca3e7043f18367bf6`

Checksum sidecar written as:

`outputs/G538/RESULT.sha256`

with content

```text
e45f211084aec9c89436de93130122a0d847e8b8221bfd1ca3e7043f18367bf6  RESULT.md
```

`RESULT.md` was marked read-only after hashing.

Pre-freeze verification completed:

- `python outputs/G538/check_g538.py`: PASS;
- `git diff --check -- outputs/G538`: PASS;
- owned-file inventory: every project write from this child is rooted under `outputs/G538/`;
- `git status --short -- outputs/G538`: only `?? outputs/G538/`;
- Local Shell secret scan over `outputs/G538/**`: no findings;
- no Lean/lake;
- no push.

Final post-freeze checks returned:

```text
RESULT_HASH_OK=e45f211084aec9c89436de93130122a0d847e8b8221bfd1ca3e7043f18367bf6
RESULT_READONLY=True
SCOPE_VALIDATE=PASS
DIFF_CHECK=PASS
```

The final secret scan again returned no findings.

Durable completion command:

```powershell
$env:PYTHONPATH='src'; python -m lws child-complete goldbach-g538-260831 --completion-ref "sha256:e45f211084aec9c89436de93130122a0d847e8b8221bfd1ca3e7043f18367bf6" --json
```

returned `durable_task_status=completed`, `legacy_task_state=COMPLETED`, generation `0`, protocol revision `1`, with the exact frozen RESULT completion reference above.
