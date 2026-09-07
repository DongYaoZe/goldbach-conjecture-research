# G980 TRACE

Date: 2026-09-01

Durable child: `goldbach-g980-260901`

Logical session: `s_7214e8384cd784392c04abb6`

## 1. Task intake

Read `tasks/G980.md` and `00_RESEARCH_PROTOCOL.md` directly.

Hashes:

- task: `91bedae36735a143bc10170538019546a4a0a70b76e9be9f7a23a2d95727e0d4`;
- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.

Task objective: construct the Blomer–Pascadi/coherent-completion successor left open by G923 on the exact post-`4/7` equality atom, preserving fixed target, residual-prime one-count, fixed numerator and physical coefficient dependence, and seek any nonempty `beta>4/7` deletion interval.

No STRICT BLIND fence appears in G980.

Started durable logical session and bound LWS child `goldbach-g980-260901` to `s_7214e8384cd784392c04abb6`.

## 2. Project inputs read

Primary project predecessor:

- G923 RESULT SHA-256 `d5b5ff1449fe52bb05923e7fad16c39d256efef2b47e15a462b9afdb758b6d69`.

G923 supplies:

- physical scales `Q=N^(1/2)`, `P=N^beta`, `H=P/Q`, `R=H^2`, `G=Q/R`;
- exact one-count `q=rp` orientation in `4/7<beta<7/12`;
- exact reciprocity/Archimedean cancellation
  `e_n(-Nh inv(q)) e(Nh/(nq)) = e_q(Nh inv(n))`;
- negative Irving, Bettin–Chandee, Wright/Shen literal attachments;
- Blomer–Pascadi coherent completion as the open successor target.

Additional project inputs:

- G912 RESULT SHA `e9d589cd84454a9891bffae1348ddd5c8d7639d7e570fd9deaf48836293d3d31`: unrestricted squarefree `Omega(r)=7` one-count, G857/G858 hard-variable Abel/Stieltjes separation, physical sign chronology;
- G924 RESULT SHA `acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8`: independent pre-Cauchy half-material successor law;
- G844 RESULT SHA `1cdc60f71bf29d5738e612eb835fc4e650d6fc8597fd3c936c143f633eec4f94`: exact complete-Kloosterman transform in a different U1 packet plus full-Fourier restoration warning;
- G600 RESULT SHA `bb6d64815ad6c8e86156b22d5132357baec264bb4abc390a2fdaa721716ac20a`: prime-preserving short-completion rank/energy obstruction in a different M2 geometry.

G844/G600 are comparison evidence only; their exact formulas are not transplanted into G980.

## 3. Blomer–Pascadi source audit

Read the current local primary TeX directly:

`literature/blomer_pascadi_2607.24311/main.tex`

SHA-256:

`77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

Relevant statements inspected directly:

- Theorem 1.1: balanced arbitrary-coefficient bilinear complete-Kloosterman theorem; critical `c^(-1/32)` saving;
- Theorem 5.2: fourth-moment theorem, especially the squarefree first factor `((M+N)MN/c^2)^(1/4)`;
- Theorem 5.5: general unequal-length theorem with explicit function `H(M,N,c)`, including `(M^(1/15)+N^(1/15))/c^(1/15)` and the second `1/16` component;
- Theorem 5.7: Pólya-type unbalanced theorem with factors `sqrt(MN)/c^(3/4)`, `sqrt(N)/sqrt(c)`, `sqrt(M)/c^(1/4)`.

Current arXiv record `2607.24311` was checked on 2026-09-01. It records Blomer–Pascadi, submitted 2026-07-27, and no withdrawal/correction marker invalidating the inspected theorem statements was found.

No theorem from the paper is used to prove a positive Goldbach/U1 deletion. The theorem statements are used to quantify the current interface.

## 4. Exact completion derivation

Starting from one separated G923/G912 Stieltjes atom

`H^(-1) sum_h c_h sum_q b_q sum_n a_n e_q(Nh inv(n))`,

define residue aggregation

`A_q(x)=sum_{n == x (q)} a_n`

and unnormalized Fourier transform

`Ahat_q(k)=sum_x A_q(x)e_q(-kx)`.

Fourier inversion and opening the unit reciprocal sum give exactly

`sum_n a_n e_q(Nh inv(n)) = q^(-1) sum_k Ahat_q(k) S(k,Nh;q)`.

Kloosterman symmetry gives `S(k,Nh;q)=S(Nh,k;q)`.

No norm or positivity occurs in this derivation. `b_q`, including physical residual one-count and surviving signs, remains untouched.

Conclusion: G923's qualitative statement “coherent conversion missing” is sharpened. The conversion is algebraically exact; the open issue is quantitative control of the resulting full Fourier vector.

## 5. Zero mode

For `k=0`, the complete sum is a Ramanujan sum. On the clean primitive squarefree face `(Nh,q)=1`, its modulus is 1.

With `Ahat_q(0) << P N^o(1)`, the `1/q` completion factor, maintained `H^(-1) sum |c_h| << N^o(1)`, and at most `Q N^o(1)` physical moduli, the zero mode has power `P=N^beta`, hence is fixed-power below `N` throughout the strip.

The no-go is therefore genuinely nonzero-frequency.

## 6. Correct full Fourier norm

Important correction against a tempting but illegal short-interval heuristic:

`P>q`, and `P/q=H`.

Each residue class modulo `q` meets the hard interval in `O(H)` integers. With von-Mangoldt/smooth interval coefficient after fixed-depth Abel/Stieltjes separation,

- `max_x |A_q(x)| << H N^o(1)`;
- `sum_x |A_q(x)| << P N^o(1)`.

Parseval gives

`||Ahat_q||_2^2 = q sum_x |A_q(x)|^2 << q H P N^o(1)=P^2 N^o(1)`.

So the safe coefficient norm is `P N^o(1)`.

This explains why G980's restored neutral scale carries a material `sqrt(H)` excess.

## 7. Neutral normalization calculation

For fixed `q`, grant the favorable neutral complete-Kloosterman operator estimate

`sum_h c_h sum_k Ahat_q(k) S(Nh,k;q) << q^(1+o(1)) ||c||_2 ||Ahat_q||_2`.

Use `||c||_2 << H^(1/2)N^o(1)`, `||Ahat_q||_2 << P N^o(1)` and the exact outside factor `1/(Hq)`.

Fixed `q` cost:

`P/H^(1/2)=sqrt(PQ)`.

Positive restoration of `Q=N^(1/2)` moduli gives

`Q sqrt(PQ)=N H^(1/2)`.

Global N-exponent:

`3/4+beta/2 = 1+(2beta-1)/4`.

A fixed-q relative saving `q^(-delta)` must satisfy

`delta > (2beta-1)/2`

to give fixed-power subcriticality.

Endpoint limiting requirements:

- beta -> 4/7: delta > 1/14;
- beta -> 7/12: delta > 1/12.

This is the full-vector material-half-square-root requirement.

## 8. Direct BP 5.5 full-cell check

Map the exact completed kernel to source notation on the clean `(N,q)=1` face:

- modulus `c=q`;
- fixed unit multiplier `a=N`;
- first Kloosterman variable `m=h`, length `M=H`;
- second variable `n=k`, full length `K=q`.

Theorem 5.5 contains

`(K^2/q^2 + K^(1/2) H(q+K^2)/q^(5/2))^(1/16)`.

At `K=q` this is `(1+H+o(H))^(1/16) ~ H^(1/16)`.

Therefore direct full-vector 5.5 is non-saving/worse-than-neutral.

## 9. Fourier block restoration

Let the complete `k` range be partitioned into intervals `I_j` of lengths `K_j`.

### 9a. BP 5.5 last component

One theorem component is `(K_j/q)^(1/15)`.

After theorem-by-theorem triangle and coefficient-uniform Cauchy:

`sum_j (K_j/q)^(1/15)||beta_j||_2`

is bounded by

`||beta||_2 [sum_j (K_j/q)^(2/15)]^(1/2)`.

Since `x^(2/15)>=x` for `0<=x<=1` and `sum K_j/q=1`, this standard restoration coefficient is >=1. Hence this theorem component does not yield a coefficient-uniform power saving after complete restoration.

### 9b. BP 5.2 squarefree first component

On squarefree q,

`F1=((H+K_j)H K_j/q^2)` and the theorem contributes `F1^(1/4)`.

Since `H+K_j>=K_j`,

`F1^(1/2) >= H^(1/2)K_j/q`.

Thus the Cauchy coefficient over all blocks is at least

`[H^(1/2) sum K_j/q]^(1/2)=H^(1/4)`.

This current squarefree component is positively losing under complete coefficient-uniform restoration.

### 9c. BP 5.7 middle component

Weight `sqrt(K_j/q)` gives exactly

`[sum K_j/q]^(1/2)=1`

after Cauchy. Exact neutral restoration.

Conclusion: the present BP formulas alone do not generate the required `H^(-1/2)` from block decomposition plus positive coefficient-uniform restoration.

No claim is made against a new theorem using the actual arithmetic distribution of prime Fourier energy across blocks.

## 10. Fictitious headline comparison

Even granting the impossible favorable statement that the balanced headline `q^(-1/32)` applies once to the complete vector without block cost gives global exponent

`3/4+beta/2-1/64`.

Exact values:

- beta=4/7: `457/448>1`;
- beta=7/12: `197/192>1`.

Thus the headline critical-range saving is much smaller than the full-vector requirement.

## 11. Clean-prime deterministic Fourier-energy floor

Auxiliary warning, not needed for the main BP no-go:

For the positive scalar hard-prime projector, all hard primes are units mod `q` because `P>q` and every prime divisor of q is <q<P.

Hence `A_q` is supported on at most `phi(q)` classes. Cauchy plus Parseval gives

`sum_{k != 0}|Ahat_q(k)|^2 >= (q/phi(q)-1)|Ahat_q(0)|^2`.

Since the residual `r` has seven prime factors with product `R=N^lambda`, one residual prime is <=`R^(1/7)`, so

`q/phi(q)-1 >= N^(-lambda/7+o(1))`.

For the positive prime projector `Ahat_q(0) ~ P`, giving

`||Ahat_nonzero||_2 >= P N^(-lambda/14+o(1))`.

A neutral operator would need scalar norm compression all the way to

`P H^(-1/2)=P N^(-lambda/4)`,

which is below this deterministic floor. Therefore pure Fourier-L2 compression cannot by itself pay the material half-square-root on this clean slice.

A successful successor must use kernel/vector correlation, cross-q signs, or another non-norm mechanism.

## 12. One-count/sign audit

- fixed adversarial N throughout;
- q=rp one-count preserved exactly;
- giant p is unique because nu>lambda in target strip;
- no residual/internal factor is duplicated by completion;
- physical b_q sign survives exact Fourier conversion;
- zero mode separated before positive theorem use;
- fixed-q BP use would erase cross-q sign once, and G980 never reuses it;
- no target averaging;
- no Lean/lake;
- no push.

## 13. Mathematical verdict

Exact coherent completion: PASS.

Current Blomer–Pascadi fixed-modulus full-vector/block-restoration closure: FAIL.

Certified post-4/7 deletion interval: EMPTY.

Sharp successor: a physical full-vector/cross-modulus Kloosterman covariance theorem controlling the actual prime Fourier vector and exact q=rp one-count before positivity, with effective gain at least material `H^(-1/2)` plus the final deletion margin under positive q restoration, or an equivalent direct aggregate `N^(1-c_K)` theorem.

Goldbach remains OPEN.

## 14. Completion/validation log

Pre-freeze validation completed:

- `python outputs/G980/CHECKER.py`: PASS, ending with `certified_post_4_7_interval=EMPTY`;
- `python -m py_compile outputs/G980/CHECKER.py`: PASS; transient `__pycache__` removed afterwards;
- UTF-8 decode / U+FFFD check on RESULT and TRACE: PASS;
- placeholder / overclaim scan: PASS;
- `git diff --check -- outputs/G980`: PASS;
- scoped Git status: only `?? outputs/G980/` for this child;
- task-scoped secret scan: zero findings.

Final RESULT freeze:

- SHA-256: `e601acafdb44158e260c5610a0f593462c029705011e8893e0625f14c8d6e616`;
- `RESULT.sha256` contains the same hash with `RESULT.md`;
- RESULT attributes after freeze: `ReadOnly, Archive`.

Post-freeze checks then passed again:

- RESULT hash recomputation matches `RESULT.sha256` exactly;
- RESULT remains `ReadOnly, Archive`;
- `git diff --check -- outputs/G980`: PASS;
- final artifact inventory: `CHECKER.py`, `CHECKER.txt`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`;
- post-freeze task-scoped secret scan: zero findings.

LWS durable completion command returned:

- child task id: `goldbach-g980-260901`;
- durable task status: `completed`;
- completion ref: `sha256:e601acafdb44158e260c5610a0f593462c029705011e8893e0625f14c8d6e616`;
- legacy task state: `COMPLETED`.
