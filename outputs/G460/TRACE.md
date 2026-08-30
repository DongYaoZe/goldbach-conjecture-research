# G460 TRACE

## Protocol / durable session

- Fresh logical session: `s_eac3d1fe5977a6fe6549142a`.
- Active run: `r_3121c191ae4f54f68907541b`.
- Bound durable child `goldbach-g460-260830` before substantive work.
- Goal plan: `8547444174fb4d1ab3c36d0c931a4d56`.
- Writes restricted to `outputs/G460`.
- No Lean/lake. No push.
- Fixed adversarial Goldbach target `N` throughout.
- Goldbach remains OPEN.

## Task packet encoding

`tasks/G460.md` is UTF-8-sig but contains a stray NUL before `00_RESEARCH_PROTOCOL.md`; decoded text clearly requests a blind hostile duplicate of G454's M1 resonance reduction. The intended protocol filename is unambiguous.

Blindness rule obeyed: **before freezing `PROVISIONAL.md`, no content from `outputs/G454` and no content from Route197 was read.**

## Pre-provisional sources

Read independently:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- Route153, SHA-256 `02dd9b8b361cc7a6b11b870a7dd49bed8679894ae67d02e0a7f67393cfb2a025`.
- Route162, SHA-256 `f59e827ce58928b8c8f1cd55132967beeeed5d185db73386baaccd4cc1757a5d`.
- Route191, SHA-256 `7c58354b48f158fc4ba1b6242438bd1cce553cd3195f63c6136473dc876a91b5`.
- Route193, SHA-256 `9e7598b251b0affb5497b562f0d6cc023c7017f789198acdf904959f8434447f`.
- frozen G419 hostile M1 certificate, SHA-256 `848855c35743316b7d798ed89da72813144e9eb0230131e71a98c4c9d85bbff7`.
- primary Fouvry--Shparlinski 2011 cached PDF, SHA-256 `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`; independently rechecked Lemmas 2.3--2.4 and the averaged Lemma-2.4 branches.

## Blind derivation checkpoint

`PROVISIONAL.md` was written and then frozen read-only **before** sibling/Route197 access.

Frozen provisional SHA-256:

`36c7f0cad56031188e7c3cbeb537cd1cf58e34646459bd195362857f7ffaf3db`

Sidecar: `PROVISIONAL.sha256`.

The blind provisional result derives:

1. hostile coordinates `sigma1=a-epsilon`, `sigma2=b-tau+epsilon`;
2. `K=H/T2=N^(tau-m_- - epsilon)` and `X=PT1=QK`;
3. `0<log_N K<7 beta-4<1/12`, hence `sqrt(K)<N^(1/24)` on strict cells;
4. collision rigidity of `(h,t2)` because `H T2<q`;
5. exact classification: nonresonant `t2∤h` is injective, while resonance is exactly `t2|h`;
6. on resonance `h=k t2`, `t2` cancels from the phase and the full `(t2,k)` family costs exactly `T2 K=H`, cancelled by the Poisson factor `H^-1`;
7. the remaining `(p,t1)` resonant sum is power-saving by the certified Fouvry--Shparlinski branch
   `Q^(5/4)P^(3/4)T1^(1/2)+Q P^(3/4)T1`;
8. nonresonant injectivity plus complete additive-frequency orthogonality gives
   `E_nr << Q^2 X K N^o(1)`;
9. global Cauchy therefore leaves
   `T_nr << N sqrt(K) N^o(1)`;
10. generic completed fourth-moment/Cayley use is worse when `X=QK>Q`, because the `X^4` term in Lemma 2.3 dominates.

## Exact checker

`checker.py` was run before the provisional freeze and passed on 9401 exact rational strict M1 cells, plus a finite prime-denominator collision model and the constant hostile coefficient identity `kappa(p1 p2 p3)=-8`.

Pre-comparison checker SHA-256:

`2dc43bf33f50c2133689da3de3301e3b5cfb404bade1d89330f6ec1d0b157ef2`.

## Post-blind sibling / Route197 comparison

After the provisional file was frozen, I read:

- `outputs/G454/RESULT.md`, SHA-256 `dfc47acdca3daae5bbbe9760bb78bb7e5afa709bf8a53dc8b013450c573b594c`;
- `outputs/G454/TRACE.md`, SHA-256 `016d3378c712e9582dba645bc0a9ab3dfc3f4b4019838b351ebc6ad621b5a4d2`;
- Route197, SHA-256 `67f8233bf0c0ea50c63ae5534d83f5f082e2b4664d3e9475a222ea4b7ea50ba2`.

The blind G460 derivation agrees with G454/Route197 on every requested structural point:

1. `HT2<q` gives exact integer collision rigidity;
2. nonresonant `(h,t2)` pairs are injective;
3. all cross-`t2` collisions lie in `t2|h`;
4. `h=k t2` cancels `t2` from the reciprocal phase;
5. the full resonant `(t2,k)` family costs `T2 K=H`, exactly matching the original Poisson normalization;
6. the effective product `X=P T1=QK` lies in the certified Route153 second direct-FS window on every strict hostile cell;
7. the nonresonant benchmark is `N sqrt(1+K) N^o(1)` after normalization;
8. on the hostile face `log_N K=tau-m_- -epsilon`, hence `sqrt(K)<N^(1/24)` cellwise, with fixed margin on every fixed-margin compact hostile cell;
9. no whole M1 region is thereby deleted.

### Independent primary check of the bilinear formulation

G454 formulates the nonresonant L2 step via Igor E. Shparlinski, *On short products of primes in arithmetic progressions* (arXiv:1705.06087), Lemma 5.2. I independently inspected the cached primary PDF:

- SHA-256 `ead3a77cc6080c811b1845f10b0520b06df559788b463161f695db95ff421336`.
- Lemma 5.2 states the classical Vinogradov bilinear inequality for arbitrary residue sets `U,V subset Z_m`, with coefficient squared masses `Phi,Psi` and primitive multiplier `a`:
  `|sum_{u in U,v in V} phi_u psi_v e_m(a u v)| <= sqrt(Phi Psi m)`.

For the G460 split, define

- `A_q(u)` from nonresonant pairs `(h,t2)` with `h inverse(t2)=u mod q`;
- `B_q(v)` from `(p,t1)` with `inverse(p t1)=v mod q`.

Collision rigidity gives

`sum_u |A_q(u)|^2 << H T2 N^o(1)`.

With `X=P T1=QK`, each residue class modulo `q~Q` contains `O(1+X/q)=O(1+K)` possible integer products, each with divisor-bounded representation multiplicity, so

`sum_v |B_q(v)|^2 << X(1+K) N^o(1)`.

Lemma 5.2 therefore gives, per modulus,

`|S_q^nr| << M sqrt(1+K) N^o(1)`.

Summing `q~Q` and restoring the exact `H^-1` prefactor yields

`|T_nr| << N sqrt(1+K) N^o(1)`.

This is algebraically the same bound as the blind complete-frequency L2 residue-energy argument, but the primary Lemma-5.2 formulation is cleaner and source-standard.

### Positive-energy occupancy obstruction

The post-blind comparison highlighted one useful hostile strengthening that was not explicit in the frozen provisional note. Let `n_v` count `(p,t1)` pairs in one residue class. Cauchy gives

`sum_v n_v^2 >= (#pairs)^2 / phi(q)`.

Since `#pairs = X / log^O(1) N` on the prime box and `X=QK`, a coefficient-uniform positive second moment necessarily contains scale

`X^2/[q log^O N] = X K / log^O N`.

Thus the `K` occupancy term is not removable by merely sharpening a positive residue-energy upper bound uniformly over the allowed bounded coefficient class. The missing `sqrt(K)` gain must use cancellation before the `(p,t1)` multiplicities are squared (for example a centered/signed q-average or a genuinely short-frequency multilinear theorem).

This is an architecture no-go, not a lower bound for the actual oscillatory M1 sum.

### Uniformity nuance

The statement `sqrt(K)<N^(1/24)` is exact throughout the open strict hostile geometry because

`log_N K < 7 beta - 4 < 1/12`.

However the supremum approaches `1/24` as `beta -> 7/12`, `tau -> m_+`, `epsilon -> 0`. Therefore there is **no single universal fixed positive gap below `1/24` over the entire open strip**. Every fixed strict cell, and every compact family with fixed endpoint margins, does have a fixed positive gap.

### Expanded checker

After the comparison, `checker.py` was extended to verify the Shparlinski bilinear exponent simplification and the unavoidable occupancy identity `X^2/Q = X K`. It still passes on 9401 exact rational strict cells.

Post-comparison checker SHA-256:

`8340bbf17bc6f296d71349a05f709d84f1258d485cb4d02bcb7193c0b71b67e9`.

## Final freeze / scope completion record

- Final RESULT.md frozen read-only.
- Frozen SHA-256: $h.
- RESULT.sha256 sidecar written.
- Blind PROVISIONAL.md remains read-only with SHA-256 36c7f0cad56031188e7c3cbeb537cd1cf58e34646459bd195362857f7ffaf3db.
- Final checker rerun and passed.
- Secret scan clean.
- Scoped git diff --check -- outputs/G460 clean.
- No Lean/lake and no push were run.
