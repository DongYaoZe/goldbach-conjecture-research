# G577 TRACE — fixed `m=3`, `N=2^j` 2-adic hostile audit and Wright-II source check

Date: 2026-08-31  
Durable child: `goldbach-g577-260831`  
Logical session: `s_0e9404ee7f2b9124543d97b3`

## Protocol and durable setup

Read `tasks/G577.md` and `00_RESEARCH_PROTOCOL.md`. The originally attempted inherited date-suffix `goldbach-g577-260830` was not present in the LWS registry; the actual current dispatch is `goldbach-g577-260831`, which was bound to the new logical session.

Hard constraints obeyed:

- fixed adversarial even target throughout;
- no target averaging used;
- no Lean/lake;
- no push;
- Goldbach workspace writes only under `outputs/G577`;
- physical Möbius signs and positive-norm limitations preserved;
- current 2026 theorem checked from primary full text before any comparison;
- final RESULT to be frozen read-only, hashed, recorded in `RESULT.sha256`, scope-validated and secret-scanned before durable completion.

## Project inputs read

- `tasks/G577.md`, SHA-256 `4534a7741d29d5b9c910094039f377bc8beb186f897540642f9409a4f238822f`;
- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `synthesis/PARENT_ROUTE_243_hostile_certified_repaired_fixed_small_m_M2_near_top_frequency.md`, SHA-256 `810e612796e112c59d042662e88a7f4e759b0786876514d43923fc55213a659b`;
- `outputs/G565/RESULT.md`, SHA-256 `a19b9b50681bdebf3e7aa93eee6217ada020c3c58787e1c17e89733186132dfc`;
- `outputs/G559/RESULT.md`, SHA-256 `df0f251948f6505a2e79127b1f90a808716574b9da612005de7e8b47e6fcc06b`;
- `outputs/G551/RESULT.md`, SHA-256 `c90cceecc084ad4452212da6e273d0e92993efdebff8d84606eeff9de6352b22` for the exact localizer/Poisson anatomy.

## Starting coordinate rederived

For `m0=3`, target `N0=2^j`,

\[
Q=N_0^{1/2},\quad H=N_0^{\beta-1/2},\quad P=N_0^{\beta/2},
\quad U=P^2=QH,
\]

\[
D=Q/3,\qquad K=D/H,
\qquad 4/7<\beta<7/12.
\]

After `1_(h,d)=sum_{c|(h,d)} mu(c)`, `d=cd'`, `h=ct`, squarefreeness gives `mu(d)mu(c)=mu(d')`. The t-Poisson amplitude is `H/c`, dual length `K=D/H`, and incidence

\[
d'\mid2^j\mp3kp_1p_2.
\]

G559's live frequency set is a polylog/subpower collar around K, not one fixed-ratio dyadic block.

## Independent arithmetic audit

Because `q=3d` is squarefree, `(d,6)=1`; hence every c,d' is odd and prime to 3. Giant primes `p1,p2~P` are odd for large targets.

### Unit support

If prime r|d' divided k or either prime, the incidence would imply `2^j=0 mod r`, impossible for odd r. Therefore `(kp1p2,d')=1` exactly.

### Resonance

`2^j=±3kp1p2` would force 3|2^j, impossible. This agrees with G559's general `(N,m0)=1` argument.

### v2 identity

For nonzero live k, write `k=2^t k0` with k0 odd. The live upper collar has `|k|=N0^(1-beta+o(1))`, with `1-beta<1/2`, so `t<j`. Since p1,p2 are odd,

\[
2^j\mp3kp_1p_2
=2^t(2^{j-t}\mp3k_0p_1p_2),
\]

and the bracket is odd. Therefore `v2(2^j∓3kp1p2)=v2(k)` exactly for both signs.

An exact finite diagnostic checked 409,600 odd-prime tuples and found no discrepancy.

## High-v2 tail: endpoint repair

Let L=log N0 and truncate the smooth Fourier collar at `|k|<=K L^C0`. Then

`#{k: 2^T|k} <= O(K L^C0 / 2^T + 1)`.

G559's literal fixed-c absolute ledger is

`(H/c)(D/c) * #k * (cH+1)`.

Using K=D/H produces four contributions:

- `D^2 H L^C0/(c 2^T)`;
- `D^2 L^C0/(c^2 2^T)`;
- `D H^2/c`;
- `D H/c^2`.

After summing all c and inherited logarithmic losses:

\[
C_{tail}\ll
D^2H2^{-T}L^{C_1}+D^22^{-T}L^{C_2}
+DH^2L^{C_3}+DHL^{C_4}.
\]

This reveals a repair to G565 equation (25): its `+1` endpoint remainder `QH N^o(1)` omitted the multiplication of the k-count endpoint by the main `cH` progression count. The natural dominant endpoint is `DH^2 polylog`. It is still harmless:

`DH^2/(D^2H)=H/D=N0^(beta-1+o(1))`, a fixed negative power (`beta-1<-5/12`).

Thus choosing `2^T=L^B` with B larger than A plus the inherited log exponent yields arbitrary-log deletion of every `v2(k)>=T` layer. No sign cancellation was invoked.

Odd k remains constant-density, and any `t=O(log log N0)` changes K by only a polylog factor; the c=1 product length is `3D^2/2^t`, so the surviving low-t core remains fixed-power conductor-square.

## Wright II current primary-source audit

Used current arXiv primary endpoints and also cached the complete v1 source under `outputs/G577/sources`.

Current arXiv metadata records Thomas Wright, *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, arXiv:2608.27732v1, submitted 27 Aug 2026. Only v1 is currently listed.

Cached files:

- `sources/wright_2608.27732v1.html`: SHA-256 `c4a7a7cdf816e7a1b788a7c053c18d114fb6bcd5c910c0395e930ab9dfdb5450`;
- `sources/wright_2608.27732v1_source.tar`: SHA-256 `493e1e72fd66dce080f5e24cef7f358ae729e270bb65bec53b568f117477eee8`;
- `sources/b-c_subdyadic_6_8-19.tex`: SHA-256 `9ff5963ea621d44d980bd8d07a2994e93e9e0f66ef2a3e69c5a33efc28b24769`.

The full TeX theorem says: alpha_m,beta_n,M,N,X are as in the Fouvry-Radziwill Theorem 1.1; hence alpha,beta are real dyadic sequences, each bounded by one fixed tau_k, and beta is Siegel-Walfisz. Wright Theorem 2.2 gives arbitrary-log discrepancy uniformly in

`N_long^34 X^(-17+epsilon) <= Qmod <= N_long X^(-epsilon)`, `1<=|a|<=X`.

The exact inherited Siegel-Walfisz condition was checked in Fouvry-Radziwill arXiv:1812.00562v2: uniformly in x,q,a,r it includes an auxiliary `(n,r)=1` condition and error `O_A(tau_k(r) x log^-A x)`.

## Exponent comparison

For G577 define

`M1=3K`, `N1=U`, `X=M1*N1=(3K)U=Q^2=N0`.

Then

`M1=X^(1/2-delta)`, `N1=X^(1/2+delta)`,

`delta=beta-1/2 in (1/14,1/12)`.

On c=1, physical modulus `d'~D~X^1/2`. Wright's lower theorem condition becomes

`X^(34 delta + epsilon) <= X^1/2`,

so a fixed-margin application requires `delta<1/68`. Since `1/14>1/68`, there is no overlap.

For a pointwise descendant c=X^gamma, q~d'~X^(1/2-gamma), the necessary lower-range inequality is

`34 delta + gamma + epsilon < 1/2`.

At formal c~H=X^delta this would require delta<1/70 before any summation/restoration over c. This is only a diagnostic because c=1 already fails.

## Coefficient-interface check

A formal Wright packaging would combine p1p2 into the longer sequence and 3|k| into the shorter sequence, splitting the two k signs into residues ±2^j. But a positive application would still need to verify:

- coefficients independent of d';
- real coefficient reduction;
- fixed tau_k bounds;
- exact Siegel-Walfisz for the semiprime/localized long coefficient;
- legal dyadic/tensor separation of the full coupled Route243 localizer.

The full physical coefficient is coupled in c,d',k,p1,p2. Since the exponent range already fails by a fixed gap, G577 does not assert these attachment steps.

## Exact algebra check output

Independent rational arithmetic gave:

- project delta interval: `(1/14,1/12)`;
- Wright main threshold: `1/68`;
- formal deepest-c pointwise threshold: `1/70`;
- endpoint ratio exponent `H/D`: `beta-1` in `(-3/7,-5/12)`;
- K exponent `1-beta` in `(5/12,3/7)`;
- exact v2 diagnostic: PASS on 409,600 instances.

## Final classification

- arithmetic unit support: proved lemma;
- resonance absence: proved lemma;
- exact v2 identity: proved lemma;
- high-v2 arbitrary-log tail deletion: proved lemma after endpoint repair;
- G565 endpoint formula: repaired, conclusion unchanged;
- odd/low-v2 core: open analytically / structurally critical;
- Wright II theorem statement: literature, full primary source checked;
- Wright II covers G577 delta range: no;
- complete coefficient attachment: not proved and unnecessary for no-overlap;
- fixed m=3 M2: open;
- Goldbach: open.

No Lean/lake. No push.
