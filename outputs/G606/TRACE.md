# G606 TRACE — blind hostile duplicate of G599 M1 high-shared-conductor graph deletion

Date: 2026-08-31  
Durable child: `goldbach-g606-260831`  
Logical session: `s_3ba6e74720386bc1fb590a70`

## 0. Protocol / durable setup

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G606.md` first. Started a fresh Local Shell durable logical session in Goal mode and bound

`goldbach-g606-260831`

to

`s_3ba6e74720386bc1fb590a70`.

Task constraints retained:

- fixed adversarial even `N`;
- strict blind fence before provisional;
- no whole-route closure unless actually proved;
- preserve physical Möbius/kappa signs until a positive operation legally erases them;
- only `outputs/G606` writes;
- no Lean/lake;
- no push.

## 1. Blindness ledger

Before freezing `PROVISIONAL.md`, did **not** read:

- `outputs/G599`;
- Route267;
- Route274.

Blind-phase project inputs:

- hostile-certified `PARENT_ROUTE_248_hostile_certified_M1_joint_conductor_determinant_top_face.md`;
- hostile-certified `PARENT_ROUTE_254_hostile_certified_M1_factor_size_nonunit_overlap.md`;
- exact conductor-weight algebra in G564/G570;
- joint `R/S/e` and affine mean-square bookkeeping in G579/G585;
- true semiprime coefficient and repaired factor/nonunit cleanup in G563/G576/G593.

No external theorem was used positively in the new graph proof.

## 2. Blind reconstruction of the physical affine packet

On a principal determinant-top gcd layer:

\[
a=ea_0,\qquad r=er_0,\qquad N=eN_0,
\]

\[
q_j=q_0+a_0j,
\qquad J_e\asymp Ke,
\]

and the inherited top-face unit relation is

\[
(a_0,q_j)=1.
\]

The outer-state count entering the affine mean square is

\[
\#\mathcal O_e\ll AR/e^2\,N^{o(1)}.
\]

The true semiprime coefficient is retained as

\[
\beta_K(b)=\sum_{pt=b}\omega_P(p)\omega_{T_1}(t),
\]
with divisor-bounded pointwise size.

## 3. Exact pair-conductor partition

Top-face primitive conductor weights are

\[
w_q(d)=d\phi^*(d)/\phi(q)^2,
\qquad w_q(d)\ge0,
\qquad \sum_{d|q}w_q(d)=1.
\]

For a dyadic cofactor cell `S=q/d`, define

\[
W_S(q)=\sum_{d|q,\ q/d\asymp S}w_q(d)
\ll S^{-2}N^{o(1)}.
\]

For a pair threshold `G`, define the selected pair weight

\[
\Theta_G(q_1,q_2;S)
=\sum_{d_1,d_2}w_{q_1}(d_1)w_{q_2}(d_2)
1_{(d_1,d_2)\ge G}
\]
with the cofactor restrictions understood.

Then

\[
0\le\Theta_G\le W_S(q_1)W_S(q_2)
\ll S^{-4}N^{o(1)}.
\]

Also

\[
(d_1,d_2)|(q_1,q_2),
\]
so nonzero selected pair weight implies `(q_1,q_2)>=G`.

This was the crucial no-double-counting check: conductor states are a positive spectral partition of one physical tuple, and pair products partition one physical pair.

## 4. Blind affine gcd identity

For distinct indices,

\[
q_{j_2}-q_{j_1}=a_0(j_2-j_1).
\]

Since `(a_0,q_{j_1})=1`,

\[
\boxed{
(q_{j_1},q_{j_2})=(q_{j_1},j_2-j_1).
}
\]

Thus a common divisor `>=G` must divide the short nonzero index difference.

## 5. Divisor graph

For fixed `j_1`, every high-gcd neighbor contributes some divisor `t|q_{j_1}`, `t>=G`, with `t|(j_2-j_1)`. Hence

\[
\deg_G(j_1)
\ll
\sum_{t|q_{j_1},\ t\ge G}J_e/t
\ll
J_eG^{-1}\tau(q_{j_1})
\ll
KeG^{-1}N^{o(1)}.
\]

No additive `tau(q)` loss is needed off diagonal because `t>J_e` cannot divide a nonzero physical difference.

## 6. Mean-square restoration

Trivial fixed-`S,e` scale:

\[
\mathcal M^{triv}\ll ARK^2S^{-4}N^{o(1)}.
\]

High-gcd off diagonal:

\[
\frac{AR}{e^2}\cdot(Ke)\cdot\frac{Ke}{G}
\cdot S^{-4}N^{o(1)}
=
ARK^2S^{-4}G^{-1}N^{o(1)}.
\]

High-gcd diagonal:

\[
\frac{AR}{e^2}\cdot(Ke)S^{-4}N^{o(1)}
=
\frac{ARK}{e}S^{-4}N^{o(1)}.
\]

Therefore blind provisional bound:

\[
\boxed{
\mathcal M_{\ge G}
\ll
ARK^2S^{-4}
\left(G^{-1}+(Ke)^{-1}\right)N^{o(1)}.
}
\]

For `G=K^gamma`, `e=K^eta`, the gain exponent is `min(gamma,1+eta)`. On the critical `e=K^o(1)` collar and fixed `0<gamma<1`, this gives `K^{-gamma+o(1)}`.

## 7. True semiprime coefficient / sign audit

The graph is located before any scalar replacement of `beta_K`. Only after the high-gcd pair component is isolated inside the expanded positive square is the divisor-bound envelope

\[
|\beta_K(b)|\le N^{o(1)}
\]
used.

The physical `mu(q_1)mu(q_2)` sign remains present through component selection; after the absolute estimate is taken, no further cancellation from that sign is claimed.

Thus no sign is reused after a positive norm erases it, and no prime-family multiplicity is restored outside the exact semiprime coefficient.

## 8. Blind finite diagnostic

Created `outputs/G606/check_g606.py` and ran it before unblinding.

Final output:

```text
G606 CHECK PASS
partition moduli 203
affine graph cases 184408
pair conductor cases 25600
mean-square ratio = 1/(K e) + 1/G
for G=K^gamma: delta=min(gamma,1+eta_e) if e=K^eta_e
on critical e=K^o and 0<gamma<=1: K^{-gamma+o(1)}
```

This verifies finite algebra only.

## 9. Provisional freeze

Wrote `outputs/G606/PROVISIONAL.md`, then set it read-only before any blinded artifact was opened.

Frozen provisional SHA-256:

`E4F89BDA3B5864CCC74F3E5D1A58AB9F3B7EE70C418F30FDA21F30C2A6660F8B`.

## 10. Unblind comparison

Only after the freeze opened:

- `outputs/G599/RESULT.md`;
- `outputs/G599/TRACE.md`;
- `PARENT_ROUTE_267_candidate_M1_high_shared_conductor_graph_deletion.md`;
- `PARENT_ROUTE_274_wave24_full_maintained_frontier.md`.

The independent provisional and G599 agree on:

1. exact affine gcd identity;
2. pair-conductor positive partition legality;
3. implication shared conductor factor -> shared physical modulus factor;
4. graph degree `J_e/G*N^o`;
5. fixed-`e` outer-state count `AR/e^2`;
6. off-diagonal `ARK^2/G`;
7. diagonal `ARK/e`;
8. `K^{-gamma}` mean-square gain for `0<gamma<1`;
9. low-gcd lcm lower bound.

No core repair was required.

## 11. G606 sharpening relative to G599

G599 specializes immediately to the critical near-full collar `S=e=K^o(1)`. G606 keeps the exact bookkeeping visible:

\[
\mathcal M_{\ge G;R,S,e}
\ll
ARK^2S^{-4}
\left(G^{-1}+(Ke)^{-1}\right)N^{o(1)}.
\]

This is a bookkeeping sharpening, not a stronger analytic theorem.

It also explicitly records that the estimate works for the true uncentered `beta_K`, not only a centered semiprime fluctuation.

## 12. Low-gcd complement

For near-full conductors `d_i=q_i/S_i` with `S_i=K^o(1)`, if `(d_1,d_2)<K^gamma`, then

\[
[d_1,d_2]\gg Q^2K^{-\gamma-o(1)}.
\]

This agrees with G599. The CRT scale statement is structural only; it does not produce a cancellation theorem. The low-gcd/high-lcm cross-modulus centered semiprime covariance remains open.

## 13. Final classification

- high-shared-conductor graph degree: **proved_lemma / hostile PASS**;
- exact pair-conductor partition: **proved_lemma / hostile PASS**;
- no physical double counting: **proved_lemma**;
- true semiprime coefficient restoration: **proved_lemma**;
- full `(G,e,S)` mean-square envelope: **proved_lemma**;
- G599 `K^-gamma` component deletion: **hostile PASS**;
- low-gcd/high-lcm family: **OPEN**;
- M1: **OPEN**;
- Goldbach: **OPEN**.

No external analytic theorem was used positively in G606. No Lean/lake. No push.

## 14. Finalization record

- `RESULT.md` frozen read-only.
- Frozen RESULT SHA-256: `D66956EA22778D58B971632079B422A0A55A388134DA486FC6AC49E5372481A8`.
- `RESULT.sha256` contains that exact digest for `RESULT.md`.
- `git diff --check -- outputs/G606`: clean before freeze; rechecked after final TRACE edit.
- secret scan: no findings; rechecked after final TRACE edit.
- durable completion uses completion ref `sha256:D66956EA22778D58B971632079B422A0A55A388134DA486FC6AC49E5372481A8`.
- No Lean/lake. No push.
