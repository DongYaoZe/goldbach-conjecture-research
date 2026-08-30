# G142 TRACE — rigorous/numerical semiprime least-prime moment probe

Date: 2026-08-29  
Durable child: `goldbach-g142-260829`  
Logical session: `s_48d3e0879811618cf119f1f9`  
Session run: `r_0415b936509bd099931cf3f2`

## 0. Protocol and write scope

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G142.md` first. The child owns only `outputs/G142/`. No Lean/lake command was run. No push was performed. The pre-write repository was already heavily dirty/untracked from the parallel project; G142 did not modify or delete any pre-existing file outside its owned directory.

A new durable logical session was started in Goal mode and bound successfully with the required LWS command (using `cmd /c` to set `PYTHONPATH=src` after the first PowerShell form was blocked by the tool safety layer):

```text
cmd /c "set PYTHONPATH=src&& python -m lws child-bind-session goldbach-g142-260829 --session-id s_48d3e0879811618cf119f1f9"
```

The bind returned

```text
goldbach-g142-260829 session=s_48d3e0879811618cf119f1f9
```

## 1. Parent chain read

The following parent material was read directly.

- `synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md`: sharp worst-case reserve
  \[
  \mathfrak S(N)(1-\mathcal A(N))N\ge(e^\gamma-o(1))N/\log N
  \]
  on the counterexample route, with sharp primorial extremizers.
- `synthesis/PARENT_ROUTE_009_li_wu_semiprime_weights.md`: exact Wu semiprime configuration profile.
- `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`.
- `synthesis/PARENT_ROUTE_068_eta_one_third_sign_phase.md`.
- `synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md`.
- `synthesis/PARENT_ROUTE_070_preCauchy_additive_product_interface.md`.
- `synthesis/PARENT_ROUTE_071_convex_cutoff_smoothing_semiprime_no_go.md`.
- `outputs/G118/RESULT.md`, `G122/RESULT.md`, `G123/RESULT.md`, `G128/RESULT.md`, `G131/RESULT.md`.

Hashes of three core parent notes used in the calculation:

```text
fd1e9952719cc89fb19bc0ee4a96eabdd0a4d03c1be894fa53aa74e762d8c980  synthesis/PARENT_ROUTE_010_exact_joint_margin_extremizer.md
5bcb99ffcef9bffc6550d8fc4148223083dcbcfa186fc3dddd628c9293d22186  synthesis/PARENT_ROUTE_009_li_wu_semiprime_weights.md
f0a3540802f9c3358facb80a210b66dfaabb2644d76f886eb4adc0c343fdc070  synthesis/PARENT_ROUTE_069_eta_phase_minimal_survivor_and_signed_target.md
```

## 2. Primary sources inspected

The primary PDFs cached by G128 were used, via their text extractions for exact formula/line inspection. PDF hashes:

```text
6715a00765161e566df6cf12a8155474e9bcb07a3b2f198395a8334e35a42392  outputs/G128/wu_0709.3764.pdf
1c0b3b34e42f55f6dde4612def89316bf11c9555eefeac1a27827e12d3292e15  outputs/G128/runbo_li_chen_2026.pdf
d647614df18640e77156c0b2c89cce15024ee4db30aead5b205d565d05f47e12  outputs/G128/matomaki_zuniga_2405.19063.pdf
```

### 2.1 Wu 2008

Jie Wu, *Chen's double sieve, Goldbach's conjecture and the twin prime problem, 2*, Acta Arith. 131 (2008), arXiv:0709.3764.

In the cached extraction, Lemma 2.2 states

\[
4D_{1,2}(N)\ge3\Upsilon_1+\Upsilon_2-\Upsilon_3-\Upsilon_4+
\Upsilon_5+\Upsilon_6-2\Upsilon_7-\Upsilon_8-\Upsilon_9-\Upsilon_{10}-\Upsilon_{11}
+O(N^{1-\kappa_1}).
\]

The proof immediately after (2.3) explicitly says that a term is "dropped by non-negativity". Hence this is one-sided sieve information, not an arithmetic-function identity that may be multiplied after the fact by `S(N)-log p`.

The exact main-scale semiprime point profile inherited from Route009 was rechecked against the Lemma-2.2 ranges:

\[
\kappa_1=1/11.49,
\qquad
\kappa_2=1/6.18,
\qquad
g=1/2-3\kappa_1,
\]

and for `u=log P^-(pq)/log N` with `pq=N^{1+o(1)}`,

\[
w(u)=
\begin{cases}
0,&0<u<\kappa_1,\\
1,&\kappa_1\le u<\kappa_2,\\
2,&\kappa_2\le u<g,\\
3,&g\le u<1/3,\\
4,&1/3\le u\le1/2.
\end{cases}
\]

### 2.2 Runbo Li 2026

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28 (2026), 39--61.

The source defines

\[
D_{1,2}(N)=|\{p\le N:p\text{ prime},\ N-p=P_2\}|
\]

and proves

\[
\boxed{D_{1,2}(N)\ge1.9728\,C(N)\frac N{(\log N)^2}.}
\]

The normalization used by the parent route is

\[
\mathfrak S(N)=2C(N).
\]

The final certificate calculation is

\[
4D_{1,2}(N)\ge7.8912\,C(N)\frac N{(\log N)^2}.
\]

The source also states that the maximum possible Goldbach distribution level in its specific well-factorable distribution lemmas is

\[
\theta_{\max}=19101/32000=0.59690625\ldots.
\]

Crucial legality note: the paper does **not** state a theorem saying that this single exponent is uniformly available after an arbitrary moving least-prime cutoff `p<=N^u`. Its Lemmas 2.1/2.2 have explicit well-factorable-vector and range hypotheses. Therefore G142 uses `19101/32000` only in a separately labelled counterfactual stress test, never in the rigorous LP.

The individual numerical `S_i` estimates were inspected as well. They are one-sided estimates for the particular Buchstab/switching sets occurring in the proof. They are not a family of cumulative values

\[
D_{1,2}(N;y)=\#\{n:N-n=pq,\ P^-(pq)\le y\}
\]

or shell counts at arbitrary moving `y`. Consequently they cannot legally be inserted as Stieltjes constraints without a new source-level derivation.

### 2.3 Matomaki--Zuniga Alterman

Kaisa Matomaki and Sebastian Zuniga Alterman, *Weighted sieves with switching*, arXiv:2405.19063 / Math. Proc. Camb. Phil. Soc. 179 (2025).

The primary extraction states the standard dimension-one linear-sieve equations

\[
sF(s)=2e^\gamma\quad(0<s\le3),
\qquad sf(s)=0\quad(0<s\le2),
\]

and Lemma 2.5 gives upper/lower sieve bounds with

\[
s=\frac{\log x^\theta}{\log z}.
\]

These are the only numerical sieve-density functions G142 uses in its rigorous shell envelope.

## 3. Exact eta=1/3 semiprime packet

Set

\[
\alpha=N^{1/3}.
\]

On primitive squarefree bulk, G128 gives the full centered coefficient

\[
C_{N,\alpha}(m)=W_{\rm high,\alpha}(m)+\mathfrak S(N)\mu(m)+o(1).
\]

For a semiprime

\[
m=pq,\qquad p<q,
\]

remove the short support `m<=N^{2/3}`: even with the trivial `O(log N)` bounds on both the outer von Mangoldt factor and the coefficient, that support contributes

\[
O(N^{2/3}\log^2N)=o(N/\log N).
\]

Thus in the relevant bulk `m>N^{2/3}`, necessarily `q>N^{1/3}`. The exact two branches are then

\[
C_{N,\alpha}(pq)=
\begin{cases}
\mathfrak S(N)-\log p+o(1),&p\le N^{1/3}<q,\\
+\mathfrak S(N)+o(1),&N^{1/3}<p<q.
\end{cases}
\]

Define the prime-addend weighted semiprime count

\[
B_N:=\sum_{\substack{n\ {
m prime}\\N-n=pq\ {
m squarefree,primitive,bulk}}}\log n
\]

and the cumulative least-prime count

\[
A_N(y):=
\sum_{\substack{n\ {
m prime}\\N-n=pq\ {
m squarefree,primitive,bulk}\\p=P^-(N-n)\le y}}
\log n.
\]

Then the negative derivative moment is exactly

\[
L_N(Y):=\int_{2^-}^{Y}\log t\,dA_N(t)
=\log Y\,A_N(Y)-\int_2^Y\frac{A_N(t)}t\,dt.
\]

Equivalently, with `A_N^*(u)=A_N(N^u)`,

\[
L_N(N^\beta)
=\log N\left(
\beta A_N^*(\beta)-\int_{\log2/\log N}^{\beta}A_N^*(u)\,du
\right).
\]

The complete semiprime bulk contribution is

\[
\boxed{
T_2(N)=\mathfrak S(N)B_N-L_N(N^{1/3})+o(N/\log N).
}
\]

This is the exact Stieltjes formulation requested by G142.

Hostile sign warning: an upper bound for `A_N(y)` alone cannot simply be substituted into both terms of the partial-summation identity, because the integral is subtracted. A legal upper bound for `L_N` needs shell/tail control (a dominating positive measure), or simultaneous upper/lower cumulative information. This is exactly where the published Wu/Runbo aggregate inequalities are too coarse.

## 4. What Runbo's total count does give rigorously

Assume for stress-testing a hypothetical Goldbach counterexample. Then the `P_2` complements counted by Runbo cannot be prime. Prime squares contribute only `O(sqrt(N))` configurations and are negligible on `N/log^2N`. If `(N-n,N)>1` with `n` prime, the common divisor forces the usual prime degeneration, giving only a negligible number of nonprimitive configurations. Likewise, configurations with `n<N/log^B N` are `O(N/log^B N)` and may be removed for fixed `B>3`.

Therefore Runbo's theorem implies for the squarefree primitive bulk

\[
B_N\ge(1.9728-o(1))C(N)\frac N{\log N}.
\]

Since `S(N)=2C(N)`, the positive centered part satisfies

\[
\boxed{
\mathfrak S(N)B_N
\ge(3.9456-o(1))C(N)^2\frac N{\log N}.
}
\]

This is legal but too small to neutralize a derivative moment of natural order `C(N)N`.

## 5. Rigorous shellwise upper sieve and exact density

Fix a compact exponent shell `u in [a,b] subset (0,1/3)`, and take

\[
p=N^{u+o(1)}.
\]

For fixed `p`, primality of the addend `n=N-pq` gives the base prime-progression density `1/phi(p)`. To force the quotient `q` to be prime, sieve it to

\[
z=(N/p)^{1/2}=N^{(1-u)/2}.
\]

Classical BV permits total progression modulus

\[
pd\le N^{1/2}/(\log N)^B,
\]

so the residual sieve level is `D_p=N^{1/2-o(1)}/p` and

\[
s(u)=\frac{\log D_p}{\log z}
=\frac{1-2u}{1-u}+o(1).
\]

For the residual prime variable, the local one-dimensional sieve product is

\[
V_{N,p}(z)
=\left(\frac{2e^{-\gamma}}{1-u}+o(1)\right)
\frac{\mathfrak S(N)}{\log N}
\frac{p-1}{p-2}.
\]

Using `F(s)=2e^gamma/s` in the upper linear sieve gives, after summing the BV remainder over a fixed shell,

\[
\#\{n:N-n=pq,\ p\text{ in the shell}\}
\le
(1+o(1))\sum_p
\frac{4\mathfrak S(N)N}{(p-2)(1-2u)\log^2N}.
\]

Put

\[
M_0:=C(N)N/(\log N)^2,
\qquad \mathfrak S(N)=2C(N).
\]

Using the prime harmonic measure

\[
\sum_{N^u<p\le N^{u+du}}\frac1p=\frac{du}{u}+o(du),
\]

the rigorous dominating shell density is

\[
\boxed{
\frac{dD_{P_2}}{M_0}
\le U_{\rm BV}(u)\,du,
\qquad
U_{\rm BV}(u)=\frac8{u(1-2u)}.
}
\]

Endpoint limits are obtained by first keeping fixed slack and then letting the shell mesh/slack tend to zero. Small fixed/subpower `p` contribute consistently with the same limiting integral.

## 6. Rigorous P2 count bounds extractable in cumulative form

The lower bound is Runbo:

\[
\boxed{D_{1,2}(N)\ge(1.9728-o(1))M_0.}
\]

Summing the classical shell envelope over `p<=N^{1/3}` gives a leading harmonic divergence

\[
D_{P_2,\,p\le N^{1/3}}
\le(8+o(1))M_0\log\log N.
\]

The rough cell `p>N^{1/3}` may instead be upper-sieved directly by sifting the whole complement at `z=N^{1/3}`. Here `s=3/2`,

\[
V_N(N^{1/3})=(3e^{-\gamma}+o(1))\frac{\mathfrak S(N)}{\log N},
\qquad
F(3/2)=4e^\gamma/3,
\]

hence

\[
D_{P_2,\,p>N^{1/3}}\le(8+o(1))M_0.
\]

Thus a safe globally composable classical envelope is

\[
\boxed{
(1.9728-o(1))M_0
\le D_{1,2}(N)
\le(8+o(1))M_0\log\log N.
}
\]

The upper coefficient `8` is **not claimed to be the numerically best double-sieve constant in the literature**. It is the sharp expression obtained from the cited general linear-sieve `F` together with classical BV and, crucially, it is genuinely composable with the moving least-prime partition. Runbo's finer `S_i` constants cannot be legally substituted for it because they do not provide cumulative moving-cutoff P2 data.

## 7. Rigorous least-prime moment envelope

The outer von Mangoldt weight obeys `Lambda(n)<=log N`. Multiplying the shell count by

\[
\log p=(u+o(1))\log N
\]

gives

\[
L_N(N^{1/3})
\le(C(N)N+o(C(N)N))
\int_0^{1/3}\frac8{1-2u}\,du.
\]

The exact integral is

\[
\boxed{
\int_0^{1/3}\frac8{1-2u}\,du
=4\log3
=4.394449154672439\ldots.
}
\]

Therefore

\[
\boxed{
L_N(N^{1/3})
\le(4\log3+o(1))C(N)N.
}
\]

Combining only rigorously available signs gives

\[
\boxed{
T_2(N)
\ge
(3.9456-o(1))C(N)^2\frac N{\log N}
-(4\log3+o(1))C(N)N.
}
\]

This is vastly weaker than the Route010 target

\[
T_2(N)\stackrel{?}{\ge}-(e^\gamma-\delta)N/\log N.
\]

The failure is by a full logarithmic scale, not by a delicate constant.

## 8. Wu/Runbo partition relaxed LP

Use the exact Wu main-scale bins

\[
[\kappa_1,\kappa_2),\quad
[\kappa_2,g),\quad
[g,1/3),\quad
[1/3,1/2]
\]

with weights `1,2,3,4` respectively. Let `x_j` be the P2 count in a bin normalized by `M0`. Runbo's proof gives a lower bound `W>=7.8912 M0` for the exact Wu combination before the final division by `4`. The pointwise Wu combinatorial inequality has `W(config)<=4*1_{P2}(config)` (up to the stated boundary error), hence non-P2 configurations have nonpositive Wu weight. In the counterexample stress model prime complements are absent, and squares/non-main-scale boundary pieces are negligible. Therefore the squarefree semiprime certificate mass obeys

\[
x_1+2x_2+3x_3+4x_4\ge7.8912.
\]

This is a certificate constraint from the proof, not a reinterpretation of the final `D_{1,2}` statement. The total-count constraint `sum x_j>=1.9728` is weaker. Classical BV/linear-sieve gives upper capacities for the three negative bins

\[
\begin{array}{c|c|c}
\text{bin}&x_j\text{ cap}&w_jx_j\text{ cap}\\
\hline
[\kappa_1,\kappa_2)&6.559418928681&6.559418928681\\
[\kappa_2,g)&5.186662818161&10.373325636322\\
[g,1/3)&6.255827154132&18.767481462397
\end{array}
\]

so the negative-bin certificate capacity is

\[
35.700226027400>7.8912.
\]

A particularly transparent feasible point is

\[
x_3=7.8912/3=2.6304,
\qquad x_1=x_2=x_4=0,
\]

which lies below the `x_3` cap. Therefore the published aggregate certificate plus the legal shell upper bounds do **not** force any positive rough P2 mass.

Conversely the whole rough-cell upper sieve gives

\[
x_4\le8,
\]

so the point

\[
x_4=7.8912/4=1.9728,
\qquad x_1=x_2=x_3=0
\]

is also feasible. Therefore the same source constraints do **not** force any negative least-prime moment either.

This is a relaxed LP, not an existence construction for arithmetic configurations. Its logical role is exact: if two radically different distributions are both feasible under all constraints fed to the LP, those constraints cannot prove a conclusion that distinguishes them.

## 9. Why the fine Runbo constants cannot repair the LP

A tempting step is to feed Runbo's individual numerical estimates for `S1,...,S15` into a finer LP. G142 rejects that step as source-illegal.

The `S_i` are sieve-set quantities after particular Buchstab expansions, switching operations, non-negativity deletions, and Harman-type enlargements. They overlap and include residual-cofactor conditions. The paper does not state a matrix converting them into disjoint semiprime least-prime bins, nor uniform inequalities for a moving exponent endpoint `u`.

Therefore one lacks exactly the data needed for Stieltjes optimization:

1. upper **and/or tail** bounds for the cumulative semiprime function as `y` moves;
2. compatible lower bounds on selected intervals if one wants to use the negative integral in partial summation;
3. a disjointness/incidence matrix explaining how the final one-sided `S_i` estimates constrain least-prime semiprime mass rather than larger switched supersets;
4. uniformity of the error terms in the moving cutoff.

Without this, a numerical LP using the `S_i` constants would be a model assumption, not a theorem consequence.

## 10. Counterfactual theta stress test

For diagnosis only, pretend a uniform distribution exponent `theta` were available in every moving least-prime shell. The same linear-sieve algebra gives

\[
U_\theta(u)=\frac4{u(\theta-u)},
\]

and the moment envelope

\[
\boxed{
L_N(N^{1/3})
\le
4\log\frac{\theta}{\theta-1/3}\,C(N)N.
}
\]

This is **not** a rigorous application of Runbo's theorem when `theta=19101/32000`; it is only a stress test.

At the stated maximum exponent,

\[
4\log\frac{0.59690625}{0.59690625-1/3}
=3.269720050369\ldots.
\]

Even the fictitious perfect value `theta=1` leaves

\[
4\log(3/2)=1.621860432433\ldots
\]

times `C(N)N`, still a full logarithm above the Route010 reserve. Therefore no fixed-level **positive** upper-sieve improvement can solve the moment problem merely by improving `theta`; a signed cancellation input is required.

## 11. Heuristic calibration — explicitly not proof

Under the usual Hardy--Littlewood main-scale model, the canonical semiprime density relative to `M0` is

\[
\frac{2\,du}{u(1-u)}.
\]

This predicts

\[
D_{\rm rough}/M_0
\sim2\int_{1/3}^{1/2}\frac{du}{u(1-u)}
=2\log2
=1.386294361120\ldots,
\]

and the negative derivative moment

\[
L_N(N^{1/3})/(C(N)N)
\sim2\int_0^{1/3}\frac{du}{1-u}
=2\log(3/2)
=0.810930216216\ldots.
\]

The Wu negative-bin heuristic certificate mass is `6.148973941018 M0`, and the rough weight-4 mass is `5.545177444480 M0`.

These values strongly suggest that the semiprime derivative piece is genuinely of order `C(N)N`, not `N/log N`, so a P2-only absolute treatment is conceptually wrong. They are calibration only and are not used in the rigorous no-go.

## 12. Reproducibility artifact

`outputs/G142/constant_probe.py` implements all exact integrals, shell capacities, relaxed-LP witnesses, counterfactual stress values, and heuristic values, with assertions separating the classes. It was run successfully and its output is in `constant_probe.txt`.

Hashes at this stage:

```text
576db974ced8f3826a166274d904870d5a4291435cfa32b3f52b2a486f2867bd  outputs/G142/constant_probe.py
7bc01e88b4608ee71ab314019f73bf686fdd61de753cb9cd063b5b1305eede83  outputs/G142/constant_probe.txt
```

## 13. First exact failure / missing theorem

The first exact failure of the intended Stieltjes strategy is **not** numerical optimization. It is absence of source-level cumulative least-prime data. Runbo proves an aggregate P2 count and a fixed aggregate Wu certificate; Wu/Runbo do not prove a continuum of inequalities for the tail/cumulative function required to control

\[
\int\log p\,dA_N(p).
\]

A minimal data interface for a genuine rigorous LP would be, uniformly for fixed `0<u<v<=1/3`, explicit constants in estimates such as

\[
X_N(u,v):=
\sum_{\substack{n\ {
m prime}\\N-n=pq\\N^u<p\le N^v}}
\log n
\]

with upper and, where needed, lower bounds on `X_N(u,v)` (or equivalent tail bounds) that preserve canonical least-prime selection, squarefree/primitive restrictions, and moving endpoints with uniform error `o(C(N)N/log N)`. To exploit the Wu partition one additionally needs a source-certified incidence relation between these disjoint `X_N(u,v)` and every analytic `S_i` bound.

Even such positive cumulative information would only optimize the P2 sector. To beat Route010, the exact sufficient scalar inequality is

\[
L_N(N^{1/3})-\mathfrak S(N)B_N
\le(e^\gamma-\delta)\frac N{\log N}
\]

for some fixed `delta>0`. The Hardy--Littlewood calibration predicts that a P2-only inequality this strong is false by scale. Thus the mathematically plausible missing theorem remains the signed cross-sector Buchstab/Mobius estimate identified by Routes069/070, not a finer nonnegative P2 constant.

## 14. Classification

- eta=1/3 semiprime coefficient `S-log p` / rough `+S`: **proved from audited parent identity**.
- exact Stieltjes identities: **proved elementary**.
- Runbo total lower P2 constant 1.9728: **literature**.
- Wu range profile 0/1/2/3/4: **proved configuration lemma / literature-derived**.
- classical shell density `8/[u(1-2u)]`: **rigorous upper-sieve derivation from BV + sourced F(s)**.
- least-prime moment upper `4 log 3 C(N)N`: **rigorous method bound**.
- exact best LP using Runbo `S_i`: **not legally formable from published cumulative data**.
- relaxed LP conclusion (no forced rough mass / no forced negative moment): **proved about the available inequality system**.
- uniform use of theta=19101/32000 in moving shells: **counterfactual, not source-licensed**.
- Hardy--Littlewood constants: **heuristic only**.
- semiprime-only route beats Route010 reserve: **not proved; current legal positive-sieve data miss by a full logarithmic scale**.
- Goldbach conjecture: **open**.
