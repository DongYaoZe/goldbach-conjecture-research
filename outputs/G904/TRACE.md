# G904 TRACE — hostile endpoint and exceptional-set audit of the repaired sieve chain

Date: 2026-09-01
Durable child: `goldbach-g904-260901`
Logical session: `s_a4bb371dbc38e0694dd77bc5`

## 1. Task/protocol gate

Read directly:

- `tasks/G904.md`, SHA-256 `9c7e10a828313ad500d053a4ece2cf8d1786282f1329ef098f0f55b3775a819e`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Wave36 manifest and G904 dispatch prompt.

Constraints enforced:

- one fixed adversarial sufficiently large even target `N`;
- no target averaging used positively;
- exact physical one-count and sign chronology preserved;
- only `outputs/G904` written;
- no Lean/lake;
- no push;
- Goldbach remains OPEN unless a complete proof is established, which does not occur here.

Started a new durable Local Shell logical session and Goal plan, then bound it to the official child with

`python -m lws child-bind-session goldbach-g904-260901 --session-id s_a4bb371dbc38e0694dd77bc5`.

Binding succeeded.

## 2. Initial Wave36 chronology

At the initial G904 gate, G893--G903 had no usable frozen sibling outputs. Therefore G904 reconstructed the relevant repaired chain from already frozen Wave35 material rather than assuming same-wave conclusions.

Load-bearing frozen results inspected included G847, G851, G854 and G856, plus the repair modules G852/G853/G855 as context.

A later gate found:

- G894: `RESULT.md` present, read-only, sidecar present, hash matched;
- G902: `RESULT.md` read-only but no sidecar, so not used positively;
- G893/G897/G903: no final result at the check;
- other G895--G901 directories were not usable as frozen positive inputs at that gate.

G894 therefore became permitted explicit sibling evidence during the continuation.

## 3. Frozen dependency revalidation

Recomputed SHA-256 and read-only/sidecar status:

- G847 `102c4a8576438b8c22cb8392cab66d80d3d07ff91fa6b2ff19939b0acb7a0099` — PASS;
- G851 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988` — PASS;
- G852 `49fd19b1f440c062e8239f8f30c8db5648803964e20fdd7d9d4c50d386ca388e` — PASS;
- G853 `c1ffd8fb0f53fc5f4ac61a6d4743e43f290818d8eb5fe663373861804a1e181e` — PASS;
- G854 `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345` — PASS;
- G855 `57156d42c5f68d70481eac6ead89021f2fedba90b2f261d4d090981b1d57be9a` — PASS;
- G856 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5` — PASS;
- G894 `17015757237ebbbe30e90f1a5a2690aead25858371710b98f7805f33aac7ee0f` — PASS.

Every item above was read-only and matched its sidecar at this gate.

## 4. Primary-source reread

### 4.1 Lichtman

Directly searched/read

`outputs/G806/sources/lichtman_2309.08522/src/primesAPGold2.tex`

from the preserved source archive SHA-256

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Relevant direct source observations:

- well-factorable sequences are represented by 1-bounded factors;
- the source contains growing-residue suprema through `0<|a|<x^{1+epsilon}` in the Goldbach-facing convolution estimates;
- the exact AP discrepancy includes the congruence indicator minus the expected `1/phi(q)` term;
- modified Iwaniec linear-sieve weights retain the same upper/lower sieve bounds and are well-factorable;
- source factorization/anatomy does not contain the later Bado-specialized `125/221` cap.

### 4.2 Maynard

Directly searched/read

`outputs/G38/maynard_2006.07088.txt`, SHA-256

`2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

Relevant direct source observations:

- Proposition 5.2 is the divisor-function AP estimate;
- it explicitly says the same result holds with a `log n1` factor;
- its proof partitions into arbitrary subintervals/smooth functions and says the logarithm merely adjusts the smooth factors.

This supports the repaired two-variable Abel/smooth-factor handling used by the frozen chain.

### 4.3 Runbo Li

Directly searched/read the extracted text corresponding to

`outputs/G806/sources/li_2026_published.pdf`, SHA-256

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Theorem 1.1 states the fixed-even-target lower bound with coefficient `1.9728` in the common `C(N)N/(log N)^2` normalization. The proof text ends with the same `1.9728` value.

### 4.4 Current source-status check

A targeted web status check on 2026-09-01 found:

- Lichtman's arXiv:2309.08522 record still live;
- Maynard's work listed by AMS as *Memoirs of the AMS* volume 306 (2025), no. 1543;
- Runbo Li's 2026 `Mathematical Reports` article metadata still live under DOI `10.59277/mrar.2026.28.78.1.2.39`;
- Bado's August-2026 item still returned as a preprint/full-text author upload.

No targeted correction/withdrawal/retraction replacing the theorem interfaces used here surfaced. Bado is treated only as an audit target, not established literature.

## 5. Reconstructed physical/sign ledger

Canonical physical semiprime orientation:

`N=p+rq`, `r<=q`, all three prime.

Checked chronology:

1. physical upper-sieve/Buchstab identity exact before positivity;
2. first exposed Buchstab prime gives one-counted nonnegative layer;
3. exposed positive layers enter with global minus sign;
4. moving-cutoff freezing creates a positive error, retained as such;
5. lower-sieve improvement of the positive layer yields a negative correction only because the physical layer is still globally subtracted;
6. Heath--Brown/Mobius signs are algebraic until an absolute discrepancy estimate;
7. no sign is resurrected after absolute value;
8. coefficient decompositions/dyadic factors do not create physical multiplicity.

No spectral root-number or kappa sign is imported into the physical main coefficient.

## 6. Exceptional branch derivations

### 6.1 Genuine target divisors

If `r|N` in a genuine representation, then `p=N-rq` is divisible by `r`; primality forces `p=r`. Hence one possible `q` per prime divisor `r|N`.

If `q|N`, primality similarly forces `p=q`; one possible `r` per prime divisor `q|N`.

Total genuine target-divisor branch: `O(omega(N))`.

### 6.2 Terminal false composite survivors

For composite `m=N-rq>1` surviving the terminal sieve product omitting primes dividing `N`, let `t=P^-(m)`. Then `t<sqrt N`; survival forces `t|N`; because `t|N-rq`, one gets `t|rq`, hence `t=r` or `t=q`.

Inherited G854 count:

`E_surv << log(N) N^(29/50+o(1)) + log(N) N^(1/2)`.

This is pointwise and power-small.

### 6.3 Proper analytic prime powers

After Abel deweighting, proper prime-power support on `u~R,v~Q` has size

`O(R^(1/2)Q + RQ^(1/2))`.

On compact transferred boxes `R,Q>=N^c0` with fixed `c0>0` and `RQ<<N`, this is `N^(1-c0/2)`.

For `uv!=N`, exact AP modulus support yields per-pair modulus weight `N^eta + log^O(1)`. Taking `eta<c0/4` gives `N^(1-c0/4)log^O(1)`, beating all fixed log powers.

Explicitly avoided the false generic bounded-kernel version.

### 6.4 Analytic diagonal `uv=N`

Off-diagonal divisor support fails because every modulus divides zero. Isolated separately.

Only `tau(N)=N^o(1)` factor pairs. Repaired modulus envelope is `m<=N^gamma`, fixed `gamma<1` (safe common envelope `3/5` after fixed margins). Therefore diagonal error `N^(gamma+o(1))log^O(1)` is power-small.

### 6.5 Complement 1

`N-p=1`: at most one.

`N-rq=1`: at most one canonically oriented prime-prime factorization of `N-1`.

Total `O(1)`.

### 6.6 Physical square semiprime

`r=q` is a genuine prime-prime product, not an analytic proper prime power. Canonical orientation counts it once. For every `a<2`, `q>q^(a-1)`, so it belongs in the bad population.

If isolated crudely, at most `O(sqrt N)` possible `r`, hence power-small. Therefore the `rho=1/2` physical diagonal has no coefficient atom.

### 6.7 Noncoprime residues/moduli

Direct discrepancy is

`1_{uv=N mod m} - 1_{(uv,m)=1}/phi(m)`.

Deleting `(m,N)>1` after discrepancy by saying the congruence has no solution is invalid because the expected term can survive.

Repaired route instead enforces `d|P_N(Y)` and `ell not|N` physically before discrepancy; hence `(ell d,N)=1` source-legally. No omitted noncoprime main family remains.

Related unit factors `d_i=1` are coefficient atoms and are split before dyadic notation; they are not physical exceptional representations.

## 7. New endpoint hostile check from frozen G894

G894, which froze during G904, identified an inherited condition omitted from G856's written list:

`sigma(L)<L/3`, with `sigma=max(1/9,2L-1)`.

Independent algebra:

- `1/9<L/3` for `L>=1/2`;
- `2L-1<L/3` iff `L<3/5`;
- repaired transfer wall `29/50<3/5`;
- wall reserve `29/150-4/25=1/30`.

Also independently rechecked:

- favorable `s` corridor wall reserve: `19/96-4/25=91/2400`;
- `vartheta-L` wall reserve: `19/32-29/50=11/800`;
- moving lower-sieve `u0` formal wall value: `21/8<4`.

Conclusion: REPAIR to proof completeness, no coefficient change.

## 8. Open endpoint logic

The repaired transfer is only uniform on compact subsets of strict support. Correct theorem order:

1. fix `a` with strict desired coefficient gap;
2. note full global `L` range lies strictly inside `L<29/50`;
3. select fixed compact margins;
4. trim strict `s` endpoints by fixed `eta>0`;
5. choose source epsilon/Heath--Brown/separation parameters below those margins;
6. use boundedness/integrability of the correction density to make lost coefficient arbitrarily small by choosing `eta` small;
7. then let `N` be sufficiently large.

Do not set theorem endpoint margins to zero first.

At the root bracket:

`L*=1/a*` lies in

`(0.5710840278846049..., 0.5710840279172186...)`,

so distance from `29/50` is rigorously larger than

`0.008915972082781388...`.

Thus the coefficient root is comfortably interior.

At `a=1.752`,

- `Lmax=0.5707762557077625...`;
- support reserve `0.00922374429223744...`;
- inherited certified coefficient gap `>0.0086151358569807952`.

Hence compact trims and exceptional errors can be absorbed at the safe theorem point.

At exact `a=a*`, main coefficient gap is zero. An `o(1)` remainder with uncontrolled sign cannot prove the endpoint. Exceptional-set negligibility means the limiting root is unchanged, not that equality is included.

## 9. Diagnostics

Created and ran:

- `endpoint_check.py` — first decimal support/root check;
- `exceptional_audit_check.py` — exact rational wall margins, root/support reserve and power-saving exponent diagnostics;
- `exceptional_audit_check.txt` — captured output.

Key independent diagnostic output:

- root distance from `L=29/50` `>0.008915972082781388...`;
- `91/2400` favorable-corridor wall margin;
- `11/800` anatomy-vs-`L` wall margin;
- `1/30` inherited `sigma<L/3` wall margin;
- `u0=21/8` at formal wall;
- safe `a=1.752` support reserve `0.00922374429223744...`.

The scripts are finite arithmetic diagnostics, not proofs of Goldbach.

## 10. Mathematical verdict before freeze

No audited exceptional population contributes at order `C(N)N/log^2 N`.

The aggregate actual exceptional cardinality/error pieces are bounded by a sum of fixed-power-smaller terms plus `O(1)`/`N^o(1)`. The noncoprime branch is excluded structurally before discrepancy. Open endpoints have no coefficient atom after compact trimming, with physical `r=q` separately power-small.

Therefore:

- threshold coefficient `K(a)` unchanged;
- root bracket `1.7510558011<a*<1.7510558012` unchanged;
- every fixed `a>a*` survives in current repaired project chain;
- exact endpoint `a=a*` not certified;
- support endpoint `a=50/29` not imported;
- binary Goldbach remains OPEN.

## 11. Files before final validation

Intended G904-owned files:

- `RESULT.md`;
- `TRACE.md`;
- `endpoint_check.py`;
- `exceptional_audit_check.py`;
- `exceptional_audit_check.txt`.

Final freeze/hash/scope/secret/durable-completion receipt is appended after those steps are executed. RESULT is not to be modified after freeze.

## 12. Final freeze / validation / durable completion

- RESULT frozen read-only: PASS.
- RESULT SHA-256: 475a08f09384b39436dbb48980cc9305704710394cd4738714e439a71dcb920d.
- RESULT.sha256 matches actual RESULT: PASS.
- scoped Git status: only ?? outputs/G904/; no writes outside the owned directory by this child.
- git diff --check -- outputs/G904: PASS.
- trailing-whitespace scan: 0 findings.
- Local Shell secret scan before completion: 0 findings.
- official durable completion: goldbach-g904-260901, status completed, legacy state COMPLETED, generation 0, protocol revision 1, completion ref sha256:475a08f09384b39436dbb48980cc9305704710394cd4738714e439a71dcb920d.
- RESULT was not modified after freeze.

Goldbach remains OPEN.
