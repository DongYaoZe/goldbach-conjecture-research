# G897 TRACE — independent reconstructed `(1+1.768)` proof without G856

Date: 2026-09-01
Durable session: `s_a6a04a5430a22dfc4ab60af5`
Child: `goldbach-g897-260901`

## 1. Task and protocol gate

Read:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G897.md`, SHA-256 `b9baed5e7e9b98700e6f7b73e3460bcbd53f420b2e349f0f3b9bd2fbf5878e0b`.

Task requires an end-to-end reconstruction of the repaired `(1+1.768)` proof, deliberately without G856 support extension, at one fixed adversarial sufficiently large even target `N`.

Started durable logical session and Goal plan with steps: read, analyze, write, verify, finish. Bound LWS child `goldbach-g897-260901` to the durable session.

## 2. Initial dependency discovery

Located Route407:

`synthesis/PARENT_ROUTE_407_hostile_certified_repaired_Bado_1plus1p768.md`

It promotes the repaired chain from:

- G850 repaired Proposition 4.5^R;
- G851 hostile duplicate;
- G852 two-log removal;
- G853 small-nu endpoint repair;
- G854 AP-specific prime-power and survivor cleanup;
- G803 exact numerical certificate;
- G855 conditional endgame whose premises were absent at its own historical gate but are now supplied.

Read all relevant frozen results. Independently checked current freeze/hash status of G850, G851, G852, G853, G854, G803, G855: every RESULT is read-only and its SHA sidecar matches.

Hashes at G897 gate:

- G850 `ba9606f246a6fddb3dcbb7c2294fcf26db0c0c611f80196c2697caac76fae97c`
- G851 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`
- G852 `49fd19b1f440c062e8239f8f30c8db5648803964e20fdd7d9d4c50d386ca388e`
- G853 `c1ffd8fb0f53fc5f4ac61a6d4743e43f290818d8eb5fe663373861804a1e181e`
- G854 `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`
- G803 `1888019c85b1d582687239af7a9aaf6effe1367ab404ffbdcf9739a5d76511f8`
- G855 `57156d42c5f68d70481eac6ead89021f2fedba90b2f261d4d090981b1d57be9a`

A literal search of these positive-chain files plus Route407 for `G856` returned:

`NO_G856_REFERENCE_IN_POSITIVE_CHAIN=PASS`.

## 3. Primary-source audit

### Runbo Li

Read local published source:

`outputs/G806/sources/li_2026_published.pdf`
SHA-256 `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

Also read text extraction and arXiv-v4 source. Verified directly:

- fixed sufficiently large even `N` quantifier;
- `P_r` means at most `r` prime factors counted with multiplicity;
- definition of `D_{1,2}`;
- Theorem 1.1 constant `1.9728=1233/625` in units `C(N)N/log^2N`.

Current web status check on 2026-09-01 found the 2026 journal publication and no correction/retraction surfaced.

### Lichtman

Read primary TeX:

`outputs/G806/sources/lichtman_2309.08522/src/primesAPGold2.tex`
SHA-256 `8567ad5b272d8e2fbad07db6bccacd6629905f3934d3a5ac03c39fb61abf270e`.

Directly checked:

- Proposition 3.2: `sup_{a!=0}`, two rough large variables, divisor-bounded grouped coefficient, one-log extension, `Q <= (x/M)^(2/3-3 epsilon)`;
- Proposition 5.2: literal inequalities and `sup_{0<|a|<x^(1+epsilon)}`;
- Lemma 4.1 divisor progression bound;
- Lemma 4.2 separation of finitely many monomial inequalities, residue-uniform;
- Lemma 4.3 SW preservation after divisor cutoff;
- proof of well-factorable proposition: tail deletion precedes normalization and SW-maintenance;
- modified Iwaniec upper/lower sieve weights retain sieve bounds and gain well-factorability;
- anatomy formula `vartheta_alpha(t)`.

Current web status check found arXiv:2309.08522, same 2023 manuscript; no withdrawal/correction surfaced.

### Maynard

Read primary text extraction:

`outputs/G38/maynard_2006.07088.txt`
SHA-256 `2e0df5ebe4d469cb8261ab9e167f46faa655ebfa81de7d88d48efb03614b2e48`.

Directly checked proof of Proposition 5.2: divisor-tail deletion, then reduction to arbitrary independent intervals `I_M,I_1,I_2`, then smoothing. This supplies the interval endpoint required for G852's exact two-log layer-cake removal.

Current AMS record confirms `Memoirs AMS` 306 (2025), no. 1543.

### Bado status

Current search still surfaces *Restricted almost-prime representations in the binary Goldbach problem* by Idriss Olivier Bado as an August-2026 preprint. It is not imported as literature. The project proves a repaired theorem using primary Lichtman/Maynard inputs.

## 4. Independent algebra/range reconstruction

Set

`a=221/125`, `a-1=96/125`, `tau=(a-1)/a=96/221`.

Exact support margin:

`tau-21/50 = 159/11050 > 0`.

This is the decisive no-G856 fact: the needed bad-semiprime lower endpoint is strictly inside the original repaired `rho>21/50` range.

Substitute spectral exponent `theta=7/32` into Lichtman's three principal facets:

- `(1+s)/2`;
- `[1-(3/2-2 theta)s]/(1+theta) = (32-34s)/39`;
- `1-(theta+3s)/2 = 57/64-3s/2`.

Thus

`vartheta(s)=min((1+s)/2,(32-34s)/39,57/64-3s/2)`.

The balance of first and third branches occurs at `s=25/128`, value `153/256`. The complementary raw reserve is

`2/3-153/256=53/768>0`.

Rechecked G853's explicit delta=1e-4 repair values:

- Q3 lower endpoint exponent `581/10000`;
- no-medium fallback reserve `1420899/20000000`.

## 5. Sign and one-count reconstruction

Reproved the fixed-target counting implication:

- clean `D*_{1,2}` by requiring `N-p>=2`, losing at most one;
- canonical semiprime orientation `r<=q` gives one count including squares;
- prime complement is automatically a good representation with residual `r=1`;
- if a semiprime is not bad, then `r<=q^(a-1)`.

Hence `B_a(N)<D*_{1,2}(N)` implies Proposition `(1+a)` for that fixed N.

Rechecked physical sign chronology:

- Buchstab exact form = initial positive count minus positive layers;
- upper sieve on initial count;
- lower sieve on each subtracted layer;
- moving cutoff has `-S(A_l,l)=-S(A_l,Y)+E`, `E>=0`;
- HB/Mobius signs are retained until an absolute discrepancy norm;
- no sign erased by the norm is reused later;
- improved lower-sieve level gives a larger positive lower bound inside an already negative outer Buchstab term, so the coefficient correction is negative as required.

No target averaging was introduced.

## 6. Cleanup reconstruction

Rechecked G854 application-specific repair:

- for actual AP discrepancy, `uv!=N` congruence contribution forces modulus to divide `uv-N`, controlling the complete modulus sum by divisor support;
- reciprocal-phi expected term is polylogarithmic;
- `uv=N` is separated and paid for using the subcritical modulus level;
- proper prime powers are therefore power-saving;
- a composite terminal survivor after omitting primes dividing N must have least prime factor dividing N, hence it equals r or q, so survivor is in `r|N or q|N` and is power-negligible;
- `N-p=1` and `N-rq=1` are O(1).

All cleanup terms are `o(C(N)N/log^2N)`.

## 7. Exact numerical reconstruction

Created task-owned `check_g897.py` and executed it.

Output:

```text
a= 221/125
tau= 96/221 tau-21/50= 159/11050
vartheta_max= 153/256 raw_2/3_reserve= 53/768
Q3_lower_at_delta= 581/10000
no_medium_reserve= 1420899/20000000
E1= 4/615 E2= 1152/150775
U= 182658044/92726625
Li_constant= 1233/625
exact_gap= 1365209/463633125
G897_EXACT_CHECK=PASS
```

Hashes:

- `check_g897.py`: `58a5366cbf1030482844eee49ca860b527256d5b3e6add82d756187f020e9390`
- `checker.txt`: `3c871878845bc990cc55058cb553940de9ed4dd05d0a93ec13b122b06ea0fbea`

Exact upper coefficient:

`U=182658044/92726625`.

Li exact coefficient:

`1233/625`.

Exact gap:

`1365209/463633125 > 0`.

## 8. Mathematical verdict

The repaired distribution range G850/G851 already covers the entire non-negligible bad corridor at `a=221/125`; G852/G853/G854 close the explicit local defects without changing the principal range or coefficient; G803's rational certificate gives a strict positive gap against Li. Therefore the repaired Route407 chain proves Proposition `(1+1.768)` for every sufficiently large fixed even N without G856.

The original Bado preprint remains REPAIR as written. Proposition `(1+1.768)` is not binary Goldbach. Goldbach remains OPEN.

## 9. Completion actions

RESULT and TRACE are written only under `outputs/G897` together with the task-owned checker. Remaining completion actions after this trace write: run scope validation and secret scan, compute hashes, freeze RESULT read-only, write `RESULT.sha256` and `VALIDATION.txt`, recheck final hash/read-only state, mark LWS child complete, finish Goal plan/session.
