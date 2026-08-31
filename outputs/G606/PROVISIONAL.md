# G606 PROVISIONAL — blind hostile duplicate of high-shared-conductor graph deletion

Date: 2026-08-31

## Blindness status

This provisional was derived **without reading** `outputs/G599`, Route267, or Route274. Allowed starting inputs were the hostile-certified Route248/254 geometry and the exact positive determinant-top conductor weights independently recorded in G564/G570/G579/G585. No statement below uses G599 as authority.

## Provisional verdict

**PASS at the graph/mean-square component level, with an exact diagonal qualification.**

On a principal determinant-top gcd-`e` affine cell,

\[
q_j=q_0+a_0j,\qquad |j|\ll J_e,\qquad J_e\asymp Ke,
\]
with the exact top-face unit property

\[
(a_0,q_j)=1,
\]
resolve the positive conductor selector into true primitive conductors `d|q_j` with weights

\[
w_q(d)=\frac{d\phi^*(d)}{\phi(q)^2}\ge0,
\qquad \sum_{d|q}w_q(d)=1.
\]
For a dyadic inducing cofactor cell `S=q/d`,
\[
W_S(q):=\sum_{d|q,\ q/d\asymp S}w_q(d)
\ll S^{-2}N^{o(1)}.
\]

Define the pair-conductor high-shared-gcd weight
\[
\Omega_G(q_1,q_2)
:=\sum_{\substack{d_1|q_1,\ q_1/d_1\asymp S}}
\sum_{\substack{d_2|q_2,\ q_2/d_2\asymp S}}
 w_{q_1}(d_1)w_{q_2}(d_2)
 1_{(d_1,d_2)\ge G}.
\tag{P1}
\]
Then, pointwise for each physical pair,
\[
0\le\Omega_G(q_1,q_2)\le W_S(q_1)W_S(q_2)
\ll S^{-4}N^{o(1)},
\tag{P2}
\]
and its support satisfies
\[
(d_1,d_2)\ge G
\Longrightarrow
(q_1,q_2)\ge G.
\tag{P3}
\]
Thus conductor states do not create a second physical family: the pair weights are an exact positive refinement of one physical pair and total mass at most one (or `S^{-4}N^{o(1)}` on a fixed S-cell).

For distinct affine indices,
\[
(q_{j_1},q_{j_2})
=(q_{j_1},a_0(j_2-j_1))
=(q_{j_1},j_2-j_1),
\tag{P4}
\]
because `(a_0,q_{j_1})=1`. Hence if `(q_{j_1},q_{j_2})>=G`, the nonzero difference `Delta=j_2-j_1` is divisible by some divisor `t|q_{j_1}` with `t>=G`. Therefore for fixed `j_1`,
\[
\deg_G(j_1)
\le
\sum_{\substack{t|q_{j_1}\\t\ge G}}
O(J_e/t)
\ll \frac{J_e}{G}\tau(q_{j_1})
\ll \frac{Ke}{G}N^{o(1)}.
\tag{P5}
\]
No `+tau(q)` term is required off diagonal: if `t>J_e`, a nonzero difference of size `<=J_e` cannot be divisible by `t`.

Now keep the true semiprime coefficient
\[
\beta_K(b)=\sum_{pt=b}\omega_P(p)\omega_{T_1}(t).
\]
Its exact ordered representation multiplicity is divisor-bounded, so
\[
|\beta_K(b)|\le N^{o(1)}
\tag{P6}
\]
uniformly on the fixed dyadic cell. No prime family is restored outside `beta_K`; both physical prime variables remain inside the coefficient.

The inherited conductor-selected affine mean square has outer-state count
\[
\#\mathcal O_e\ll AR/e^2\,N^{o(1)}
\]
and inner length `J_e~Ke`, with trivial scale
\[
\mathcal M^{triv}_{R,S,e}\ll ARK^2S^{-4}N^{o(1)}.
\tag{P7}
\]
Restrict the expanded square to conductor pairs in (P1). Using (P2), (P5), (P6), and taking absolute values only after the positive square has erased the original linear sign, the off-diagonal contribution is
\[
\begin{aligned}
\mathcal M^{off}_{\ge G}
&\ll \frac{AR}{e^2}
  \cdot J_e\cdot\frac{J_e}{G}
  \cdot S^{-4}N^{o(1)}\\
&\ll ARK^2S^{-4}G^{-1}N^{o(1)}.
\end{aligned}
\tag{P8}
\]
The diagonal is separate and equals at most
\[
\mathcal M^{diag}_{\ge G}
\ll \frac{AR}{e^2}\cdot J_e\cdot S^{-4}N^{o(1)}
\ll \frac{ARK}{e}S^{-4}N^{o(1)}.
\tag{P9}
\]
Therefore the complete high-shared-conductor component satisfies
\[
\boxed{
\mathcal M_{\ge G}
\ll ARK^2S^{-4}
\left(G^{-1}+\frac1{Ke}\right)N^{o(1)}.
}
\tag{P10}
\]

If
\[
G=K^\gamma,\qquad e=K^\eta,
\]
then the exact mean-square gain exponent is
\[
\boxed{\delta=\min(\gamma,1+\eta).}
\tag{P11}
\]
In particular on the fixed-power-critical Route248 collar `e=K^{o(1)}` and for every fixed
\[
0<\gamma\le1,
\]
\[
\boxed{
\mathcal M_{(d_1,d_2)\ge K^\gamma}
\ll ARK^{2-\gamma}S^{-4}N^{o(1)}.
}
\tag{P12}
\]
For `gamma>1`, the off-diagonal still gains `K^{-gamma}`, but the full component is capped by the ordinary diagonal at `K^{-1+o(1)}` on the critical small-e collar. If `e>=K^{gamma-1}`, then (P12) remains true even for that larger gamma.

By the already-certified Route248 outer-Cauchy normalization, a mean-square gain `theta` gives its square root on the physical determinant-top mass. Thus (P10) implies
\[
\boxed{
\mathfrak D^{top}_{\ge G;R,S,e}
\ll
\frac{HQR}{eS^2}
\left(G^{-1}+\frac1{Ke}\right)^{1/2}N^{o(1)}.
}
\tag{P13}
\]
For `G=K^gamma`, critical `e=K^o`, and `0<gamma<=1`, this is
\[
\boxed{
\mathfrak D^{top}_{\ge K^\gamma;R,S,e}
\ll
\frac{HQR}{eS^2}K^{-\gamma/2+o(1)}.
}
\tag{P14}
\]
Hence every fixed-positive shared-conductor gcd exponent is power-deleted as a determinant-top component. This does **not** close the complementary low-gcd conductor-pair family.

## Why the graph bound is legal

1. **Physical one-count:** `w_q(d)` is a positive partition of one top-face physical tuple, not a new physical multiplicity. On the square, products of weights partition one physical pair. Restricting to `(d1,d2)>=G` decreases total pair weight.
2. **Shared conductor factor => shared modulus factor:** `d_i|q_i`; therefore `(d1,d2)|(q1,q2)`.
3. **Affine unit step:** top-face `(a,q)=1` implies `(a0,q_j)=1`, which is essential for (P4). Without this, the graph could have high degree from factors of the affine step.
4. **Möbius sign:** the physical `mu(q_j)` sign is retained in the linear packet. In the positive expanded mean square, (P8) uses absolute values and does not later claim cancellation from that sign.
5. **True semiprime coefficient:** `beta_K` is never replaced by an arbitrary dense sequence. We use only its exact convolution representation and the divisor-bound pointwise envelope after entering a positive component estimate.
6. **`e` restoration:** `J_e=Ke` and the outer count `AR/e^2` are both retained. Their powers cancel in the off-diagonal graph term; the diagonal retains the correct `1/e`.
7. **`S` restoration:** the product conductor weights contribute `S^{-4}` to the mean square and hence `S^{-2}` after outer Cauchy. Summing dyadic S-cells costs only `N^{o(1)}`.
8. **Fixed target:** N is never averaged.

## Diagnostic checker

`outputs/G606/check_g606.py` independently verifies:

- the positive conductor partition on 203 odd squarefree moduli;
- the exact affine identity `(q_j1,q_j2)=(q_j1,j2-j1)` whenever `(a0,q_j1)=1`;
- 184,408 finite divisor-graph degree cases;
- 25,600 pair-conductor support/weight cases, including that a high shared conductor gcd forces a high physical-modulus gcd and that restricted pair weight never exceeds one;
- the mean-square exponent ledger.

Output begins `G606 CHECK PASS`. These checks are diagnostic only; (P1)–(P14) have direct proofs above.

## Provisional classification

| Claim | Blind status |
|---|---|
| positive pair-conductor partition/no physical duplication | **proved_lemma from exact Route248 weights** |
| `(d1,d2)|(q1,q2)` | **proved_lemma** |
| affine gcd identity (P4) | **proved_lemma** |
| graph degree (P5) | **proved_lemma** |
| off-diagonal `G^{-1}` mean-square gain | **proved_lemma** |
| diagonal term `1/(Ke)` | **proved_lemma** |
| complete bound (P10) | **proved_lemma** |
| `K^{-gamma}` mean-square deletion for `0<gamma<=1` on critical collar | **proved_lemma** |
| physical `K^{-gamma/2}` consequence | **proved from inherited Route248 normalization** |
| low-gcd pair family `(d1,d2)<K^gamma` | **OPEN** |
| whole M1 | **OPEN** |
| Goldbach | **OPEN** |

No external analytic theorem is used positively in this provisional; the new step is elementary divisor-graph counting on hostile-certified project geometry.
