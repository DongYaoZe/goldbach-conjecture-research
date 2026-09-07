# G976 TRACE — arithmetic local-density covariance theorem for U1 A0

Date: 2026-09-01 (+08:00)  
Logical session: `s_ba90500f5e8d102ad00e62b2`

## 0. Assignment and protocol

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G976.md`.

Task objective: treat frozen G917 A0 as a fixed-target covariance between the exact determinant-shell one-count measure and the constant local-density projection; either obtain a fixed logarithm from local-factor fluctuations/dispersion or isolate the exact arithmetic obstruction after all resonant mains are subtracted.

Hard constraints followed throughout:

- one fixed sufficiently large adversarial even target `N`;
- no target averaging;
- exact one-count retained;
- no reuse of Möbius/kappa/root-number signs after their certified chronology;
- no Lean/lake;
- no push;
- writes confined to `outputs/G976`.

G976 is not STRICT BLIND.

## 1. Frozen dependency gate

Before positive use, the following RESULT files were independently checked as read-only with matching SHA-256 sidecars:

```text
G917  4e52a483670fe19f71d3daf0fd205dff35663a9dae828f9ff742f834ecd2c6d5
G916  d597b9a3e2638f5a46bf08ef5c869e7d6b9977cfe46a353c6dc309fcc0e6f68f
G918  073759980203f95656d3b1057ae08c170b79d8ef4a98c52ab7dd9a62ad7f2ad2
G922  4f165b99394778ef672086fad3f33926b465f6b987e164f52c8193d04467e43f
G924  acb3adfe2179229c8f45fcd5327e8ae8a42aff401cd8d57a6c6a49208561f3e8
G819  4d5c8df2df3c075d5d605baad0d9c049ef6354c077aebaa74fba211da971e3f9
G820  09978d9eea25ba27de7dc1d2341d5ee3bd897ef0753dadae709b69cfb25a57fc
G864  41872d4e61b528732a67d4e585391f08aa72355f0ac96e10e726205477811028
G722  dd974fd7dd98b652ce62769d7a4b104febececcb9ee7ac1ea096161fa2be0ac7
G703  4a875f7ad34a827c2451436e2abb7c22d1a8d25c1ea1e0c0dc94b078bc5e92f8
```

Also read frozen G725 and the conditioned-normalization strengthening in G653 where needed.

At the dependency gate, `outputs/G974`, `outputs/G975`, and `outputs/G977` did not yet contain `RESULT.md`; no conclusion from those sibling tasks was used.

No new external analytic theorem is used positively in G976.

## 2. Exact inherited A0 interface

From G917, on one fixed compact strict U1 cell,

```text
L=log N, Q0=N^(1/2), P=N^beta, H=P/Q0,
R=H^2, G=Q0/R, 9/16<beta<7/12.
```

With `e=(h1,h2)`, `h_i=e a_i`, `k=e c`, the determinant shell is

\[
a_2r_1p_1-a_1r_2p_2=cn.
\]

The literal layer scalar is

\[
\mathcal X_{e,c}(N)
=\sum_j\int
\mathcal C_{j,1}(ea_1;r_1p_1)
\overline{\mathcal C_{j,2}(ea_2;r_2p_2)}
 e\!\left(-\frac{Nec}{r_1r_2p_1p_2}\right)
 d\nu^{\rm phys}_{j,e,c,N}.
\]

Every physical one-count/local/gcd selector remains inside `dnu^phys`; the actual Poisson transforms and the surviving slow target phase remain explicit.

The A0 scalar is

\[
\mathcal A_0(N)
=\sum_{(e,c)\in\mathcal K_N}
(\mathfrak A_E(c)-1)\mathcal X_{e,c}(N).
\]

Only `O(1)` bounded nonzero quotient values `c` occur. The exact swap gives `X_{e,-c}=conj(X_{e,c})`.

## 3. Local-fluctuation audit

G703 gives, at an unconditioned odd prime `p`,

\[
m_p(c)=
\begin{cases}
p^2/(p^2-1),&p\nmid c,\\
p/(p-1),&p\mid c.
\end{cases}
\]

The centered relative variance for `p not| c` is

\[
2/[p^2(p-1)]\asymp p^{-3}.
\]

This already shows that local centered variance is summable rather than logarithmically divergent.

Frozen G916 is stronger: using the literal Poisson coefficient and BV progression equidistribution, it proves the complete centered A1 covariance has relative fixed-power saving `H^{-1/20+o(1)}` plus arbitrary-log Euler tails.

Frozen G864/G918 also prove that genuine nonprincipal bounded/polylogarithmic material additive/Ramanujan modes are power-small. G918 identifies the exact escape condition: after a divisor restriction, a local mode survives only when it becomes principal. Those principal resonances reconstruct `A_E(c)`.

Conclusion: a second local fluctuation/dispersion pass cannot be credited against A0. The nonprincipal and centered parts are already removed; A0 is the reconstructed principal channel.

## 4. New exact local-density factorization

On a fixed conditioned cell let `U_E` denote the unconditioned odd local primes and define

\[
\operatorname{rad}_E(c)
=\prod_{p\mid c,\ p>2,\ p\in\mathcal U_E}p.
\]

Let `alpha_E` be the generic constant projection in the same conditioning convention, i.e. with no unconditioned odd prime divisor of the quotient activated.

Primewise,

\[
\frac{p/(p-1)}{p^2/(p^2-1)}=1+1/p.
\]

Therefore exactly

\[
\mathfrak A_E(c)
=\alpha_E\prod_{p\mid\operatorname{rad}_E(c)}(1+1/p)
=\alpha_E\sum_{d\mid\operatorname{rad}_E(c)}1/d.
\]

This was the decisive G976 simplification. It shows that the constant projection is not an uncontrolled fluctuating Euler object once `c` is fixed; it is a finite divisor polynomial in the bounded quotient.

## 5. New quotient-resonance moment normal form

Define for odd squarefree `d` supported on the unconditioned local primes

\[
\mathcal M_d(N)
:=\sum_{(e,c)\in\mathcal K_N,\ d\mid c}\mathcal X_{e,c}(N).
\]

Interchanging the finite `c,d` sums gives exactly

\[
\boxed{
\mathcal A_0(N)
=(\alpha_E-1)\mathcal M_1(N)
+\alpha_E\sum_{d>1}\mathcal M_d(N)/d,
}
\]

where only divisors of the bounded physical quotients occur. Thus the dimension of the vector `(M_d)` is `O(1)` on each fixed compact cell.

Because divisibility by `d` is invariant under `c -> -c`, the G917 Hermitian involution gives every `M_d` as a real oriented aggregate.

In the flat normalization `alpha_E=pi^2/4`, so the universal coefficient of `M_1` is `pi^2/4-1`, a fixed positive constant.

## 6. Tail audit

Elementary estimates, without PNT:

\[
\prod_{p>z}(1-p^{-2})^{-1}-1=O(z^{-1}),
\]

and

\[
\prod_{p>z}\left(1+2/[p^2(p-1)]\right)-1=O(z^{-2}).
\]

Hence after `z=L^B` with sufficiently large fixed `B`, both the generic constant-product tail and centered variance tail are smaller than any prescribed fixed logarithmic target after the already-certified fixed-polylog restoration budget.

Thus no high-Euler tail remains as a genuine A0 obstruction.

## 7. Why centering/finite dispersion cannot supply the missing log

Push the exact physical shell measure forward to the bounded quotient variable:

\[
\mu_N(c)=\sum_e\mathcal X_{e,c}(N).
\]

Then

\[
A_0=\sum_c\kappa_E(c)\mu_N(c).
\]

For any scalar `lambda`,

\[
A_0=\lambda M_1+\sum_c(\kappa_E(c)-\lambda)\mu_N(c).
\]

Choosing `lambda` to center the coefficient against any auxiliary reference measure merely transfers the constant resonance into `lambda M_1`. The signed physical measure is not the uniform primitive CRT reference measure, so no conditional-expectation/variance identity is available.

Moreover the `c` family is bounded: a finite Fourier transform or finite dispersion matrix has dimension independent of `N` and can only change constants. It cannot produce an `L^{-delta}` factor without a genuinely new estimate for the physical moments themselves.

The clean stopping statement is:

```text
BV/local dispersion proves equidistribution around the main;
A0 is the main.
```

## 8. Minimal successor theorem

The weakest sufficient successor is the single weighted resonance covariance

\[
\left|
(\alpha_E-1)M_1(N)
+\alpha_E\sum_{d>1}M_d(N)/d
\right|
\ll Q_0P L^{-4-\delta}
\]

for some fixed `delta>0`, with every `M_d` retaining the literal G917 Poisson coefficient, determinant shell, one-count, fixed target, local/gcd selectors and slow phase.

A stronger modular theorem could estimate every `M_d` separately, but this is not logically required. The universal `M_1` is especially important: even perfect control of every nontrivial quotient-divisibility bias leaves it.

Alternative architecture: G924 shows that a pre-Cauchy half-material theorem before Stage-A projection could bypass A0; G976 does not prove that theorem.

## 9. Diagnostics

Created `check_g976.py` and `check_g976.txt`.

Successful output:

```text
PASS conditioned local-density divisor expansion
PASS exact finite quotient-resonance moment transform
PASS Hermitian real resonance moments
PASS summable generic/variance Euler tails
G976 EXACT ARITHMETIC COVARIANCE DIAGNOSTICS PASS
```

The checker tests arbitrary signed complex stand-in `X_c` values for the exact finite moment transform, as well as conditioned prime sets. Finite computation is diagnostic only; the displayed identities are proved exactly above and in RESULT.

## 10. Final mathematical classification before freeze

- exact A0 G917 interface: frozen input;
- A1 centered local-density covariance: fixed-power closed by strict-blind G916;
- nonprincipal material/Ramanujan modes: power-small by G864/G918;
- local mean ratio `1+1/p`: exact;
- conditioned divisor formula for `A_E(c)`: new exact lemma;
- finite quotient-resonance moment transform: new exact lemma;
- high Euler/variance tails: summable;
- local-factor fluctuation supplies new fixed log for A0: **NO**;
- exact remaining arithmetic obstruction: finite vector `(M_d)`;
- weighted quotient-resonance theorem: OPEN;
- A0: OPEN;
- U1: OPEN;
- Goldbach: OPEN.

## 11. Closeout

`RESULT.md`, `TRACE.md`, `check_g976.py`, and `check_g976.txt` are the G976-owned artifacts. Final checker/hash/diff/scope/secret-scan and read-only freeze are performed after this trace is written; their results are recorded in the durable session and the final user report. No file outside `outputs/G976` is modified.
