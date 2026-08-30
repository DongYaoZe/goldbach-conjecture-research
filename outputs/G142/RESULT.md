# G142 RESULT — semiprime least-prime log moment: rigorous source LP is underdetermined and misses Route010 by a full logarithm

Date: 2026-08-29  
Durable child: `goldbach-g142-260829`  
Logical session: `s_48d3e0879811618cf119f1f9`

## Executive verdict

**NO SEMIPRIME-ONLY CLOSURE.** At the sign-optimal cutoff

\[
\alpha=N^{1/3},
\]

the primitive squarefree bulk semiprime contribution has the exact form

\[
\boxed{
T_2(N)=\mathfrak S(N)B_N-L_N(N^{1/3})+o(N/\log N),
}
\]

where `B_N` is the `Lambda`-weighted total semiprime count and

\[
L_N(Y)=\sum_{p\le Y}\Lambda(n)\log p
\]

is the least-prime logarithmic moment over representations `N-n=pq`, `p=P^-(pq)`. The exact Stieltjes identity is

\[
\boxed{
L_N(Y)=\log Y\,A_N(Y)-\int_2^Y\frac{A_N(t)}t\,dt,
}
\]

with `A_N(y)` the cumulative `Lambda`-weighted semiprime count with least factor at most `y`.

The best **legally composable** information available from the cited sources has two severe limitations.

1. Runbo Li proves only the aggregate lower bound
   \[
   D_{1,2}(N)\ge1.9728\,C(N)N/\log^2N,
   \qquad \mathfrak S(N)=2C(N),
   \]
   and Wu/Runbo's sharper `S_i` inequalities are fixed one-sided switched sieve quantities, not a continuum of cumulative least-prime bounds. They cannot be inserted into the Stieltjes integral as though they were values of `A_N(y)`.
2. Classical BV plus the sourced upper linear-sieve function gives a rigorous moving-shell envelope
   \[
   \boxed{
   \frac{dD_{P_2}}{C(N)N/\log^2N}
   \le \frac8{u(1-2u)}\,du,
   \qquad u=\frac{\log p}{\log N}<\frac13.
   }
   \]
   Restoring the Route006 factors `Lambda(n) log p` yields only
   \[
   \boxed{
   L_N(N^{1/3})
   \le(4\log3+o(1))C(N)N,
   \qquad4\log3=4.394449154672\ldots.
   }
   \]

Combining this with Runbo's total lower count gives the rigorous method bound

\[
\boxed{
T_2(N)
\ge
(3.9456-o(1))C(N)^2\frac N{\log N}
-(4\log3+o(1))C(N)N.
}
\]

Route010 requires control on the scale

\[
(e^\gamma-o(1))\frac N{\log N},
\qquad e^\gamma=1.781072417990\ldots.
\]

Thus the positive-sieve least-prime-moment treatment misses the required reserve by a **full factor of order `log N`**, not by a close numerical constant. Even a counterfactual perfect uniform distribution exponent `theta=1` would leave the positive upper-sieve moment envelope

\[
4\log(3/2)\,C(N)N
=1.621860432433\ldots C(N)N,
\]

still on the wrong scale.

A relaxed LP using the exact Wu range weights and rigorous classical shell caps is equally decisive about what the published aggregate inequalities do **not** imply. The Runbo certificate

\[
4D_{1,2}\ge7.8912\,C(N)N/\log^2N
\]

can be accommodated entirely inside a negative `u<1/3` Wu bin, and it can also be accommodated entirely inside the favorable rough `u>=1/3` bin. Therefore the current source constraints force neither a useful lower bound for rough positive mass nor a useful lower bound for the negative least-prime moment.

The exact finer LP requested by the task is **not source-legally constructible** because the published Wu/Runbo inequalities do not supply cumulative/tail semiprime data with a moving least-prime cutoff and a certified incidence map from the switched `S_i` sets to disjoint least-prime bins.

The next theorem must therefore be a cumulative least-prime theorem if one insists on this Stieltjes route, and, more plausibly, a **signed cross-sector Buchstab/Mobius theorem** coupling the semiprime derivative with the positive rough and higher-`Omega` cells before positive sieve majorization. Goldbach remains open.

---

## 1. Exact semiprime configuration at `eta=1/3`

Let

\[
m=N-n=pq,\qquad p<q,
\]

with squarefree primitive support and prime addend `n`. The support `m<=N^{2/3}` contributes at most

\[
O(N^{2/3}\log^2N)=o(N/\log N)
\]

by trivial bounds, so it may be removed for this constant audit. In the remaining bulk, `q>N^{1/3}`.

The G128-audited full-centered coefficient is therefore exactly

\[
C_{N,N^{1/3}}(pq)=
\begin{cases}
\mathfrak S(N)-\log p+o(1),&p\le N^{1/3}<q,\\
+\mathfrak S(N)+o(1),&N^{1/3}<p<q.
\end{cases}
\tag{1.1}
\]

The second line is the favorable rough-semiprime parent. The first line contains the minimal negative survivor.

Define

\[
B_N=
\sum_{\substack{n\ {
m prime}\\N-n=pq\ {
m bulk,primitive,squarefree}}}
\log n
\tag{1.2}
\]

and

\[
A_N(y)=
\sum_{\substack{n\ {
m prime}\\N-n=pq\ {
m bulk,primitive,squarefree}\\p=P^-(N-n)\le y}}
\log n.
\tag{1.3}
\]

Then

\[
L_N(Y):=\int_{2^-}^{Y}\log t\,dA_N(t)
\tag{1.4}
\]

is the exact least-prime derivative moment. Integration by parts gives

\[
\boxed{
L_N(Y)=\log Y\,A_N(Y)-\int_2^Y A_N(t)\frac{dt}{t}.
}
\tag{1.5}
\]

With `A_N^*(u)=A_N(N^u)`, this is

\[
\boxed{
L_N(N^\beta)
=\log N\left[
\beta A_N^*(\beta)
-\int_{\log2/\log N}^{\beta}A_N^*(u)\,du
\right].
}
\tag{1.6}
\]

Combining (1.1)--(1.4),

\[
\boxed{
T_2(N)=\mathfrak S(N)B_N-L_N(N^{1/3})+o(N/\log N).
}
\tag{1.7}
\]

### Stieltjes legality warning

A cumulative **upper** bound `A_N(y)<=U(y)` alone cannot be substituted termwise into (1.5): the integral has a minus sign. To upper-bound `L_N`, one needs shell/tail domination or sufficiently strong two-sided cumulative information. This sign fact is the first reason the aggregate Runbo theorem does not automatically control the moment.

---

## 2. What Runbo's `1.9728` theorem gives

Runbo Li proves

\[
D_{1,2}(N)
\ge1.9728\,C(N)\frac N{(\log N)^2},
\tag{2.1}
\]

where `P_2` means at most two prime factors counted with multiplicity and the parent normalization is

\[
\mathfrak S(N)=2C(N).
\tag{2.2}
\]

On a hypothetical Goldbach counterexample, a `P_2` complement counted by (2.1) cannot itself be prime. Prime-square complements are only `O(sqrt N)` in number and are negligible. Nonprimitive prime-addend configurations are the usual prime degeneracies and are negligible. Removing also `n<N/log^B N` for fixed `B>3` costs `o(C(N)N/log^2N)`.

Hence the squarefree primitive bulk satisfies

\[
B_N\ge(1.9728-o(1))C(N)\frac N{\log N}.
\tag{2.3}
\]

Therefore

\[
\boxed{
\mathfrak S(N)B_N
\ge(3.9456-o(1))C(N)^2\frac N{\log N}.
}
\tag{2.4}
\]

This is a legal positive contribution. It is not enough because the derivative moment has a much larger positive-sieve envelope.

---

## 3. Classical BV/linear-sieve shell model

Let

\[
p=N^{u+o(1)},\qquad 0<u<1/3.
\]

For the residual prime `q`, use

\[
z=(N/p)^{1/2}=N^{(1-u)/2}.
\]

Classical Bombieri--Vinogradov allows the combined progression modulus `pd` up to `N^{1/2}` with logarithmic slack, so the residual sieve level is

\[
D_p=N^{1/2-o(1)}/p.
\]

Thus the linear-sieve parameter is

\[
s(u)=\frac{1-2u}{1-u}+o(1).
\tag{3.1}
\]

The dimension-one local product, with the factor `p` removed from the roughness product, is

\[
V_{N,p}(z)
=\left(\frac{2e^{-\gamma}}{1-u}+o(1)\right)
\frac{\mathfrak S(N)}{\log N}
\frac{p-1}{p-2}.
\tag{3.2}
\]

The sourced linear-sieve function satisfies

\[
F(s)=\frac{2e^\gamma}{s}\qquad(0<s\le3).
\tag{3.3}
\]

Hence the aggregate upper bound on a fixed exponent shell is

\[
\#(p\text{-shell})
\le(1+o(1))
\sum_p
\frac{4\mathfrak S(N)N}{(p-2)(1-2u)\log^2N}.
\tag{3.4}
\]

Let

\[
M_0=C(N)N/(\log N)^2.
\]

Since

\[
\sum_{N^u<p\le N^{u+du}}\frac1p
=\frac{du}{u}+o(du),
\]

and `S(N)=2C(N)`, (3.4) becomes

\[
\boxed{
\frac{dD_{P_2}}{M_0}
\le
\frac8{u(1-2u)}\,du.
}
\tag{3.5}
\]

This is the configuration-level rigorous density used in the script.

---

## 4. Total P2 bounds

The lower bound is (2.1):

\[
D_{1,2}(N)\ge(1.9728-o(1))M_0.
\tag{4.1}
\]

Summing (3.5) over `p<=N^{1/3}` gives the leading classical upper envelope

\[
D_{P_2,p\le N^{1/3}}
\le(8+o(1))M_0\log\log N.
\tag{4.2}
\]

For the rough branch `p>N^{1/3}`, sieve the whole complement by primes below `N^{1/3}`. Here

\[
s=3/2,
\quad
V_N(N^{1/3})=(3e^{-\gamma}+o(1))\frac{\mathfrak S(N)}{\log N},
\quad
F(3/2)=4e^\gamma/3,
\]

so

\[
D_{P_2,p>N^{1/3}}\le(8+o(1))M_0.
\tag{4.3}
\]

Therefore the safely composable source-level bracket is

\[
\boxed{
(1.9728-o(1))M_0
\le D_{1,2}(N)
\le(8+o(1))M_0\log\log N.
}
\tag{4.4}
\]

The upper coefficient `8` is the general linear-sieve/BV output, not a claim that no specialized double sieve can numerically improve a selected range. The point of G142 is that the specialized published constants are not supplied in cumulative least-prime form and therefore cannot be used in (1.5) without a new derivation.

---

## 5. Least-prime log moment bound

Use `Lambda(n)<=log N` and `log p=(u+o(1))log N` in (3.5). The factor `u` cancels the `1/u` prime-harmonic singularity:

\[
L_N(N^{1/3})
\le(C(N)N+o(C(N)N))
\int_0^{1/3}\frac8{1-2u}\,du.
\tag{5.1}
\]

The integral is exact:

\[
\boxed{
\int_0^{1/3}\frac8{1-2u}\,du
=4\log3
=4.394449154672439\ldots.
}
\tag{5.2}
\]

Thus

\[
\boxed{
L_N(N^{1/3})
\le(4\log3+o(1))C(N)N.
}
\tag{5.3}
\]

Equations (2.4) and (5.3) give

\[
\boxed{
T_2(N)
\ge
(3.9456-o(1))C(N)^2\frac N{\log N}
-(4\log3+o(1))C(N)N.
}
\tag{5.4}
\]

On the Route010 extremal geometry, the entire counterexample reserve is only

\[
(e^\gamma-o(1))N/\log N.
\tag{5.5}
\]

Hence (5.4) is not remotely sufficient. The negative error allowed by the method is order `C(N)N`; the reserve is order `N/log N`.

---

## 6. Exact Wu/Runbo relaxed LP

Wu's main-scale semiprime certificate has the exact profile

\[
w(u)=0,1,2,3,4
\]

on the successive intervals

\[
(0,\kappa_1),
[\kappa_1,\kappa_2),
[\kappa_2,g),
[g,1/3),
[1/3,1/2],
\]

where

\[
\kappa_1=1/11.49=0.0870322019147\ldots,
\]

\[
\kappa_2=1/6.18=0.1618122977346\ldots,
\]

\[
g=1/2-3\kappa_1=0.2389033942559\ldots.
\]

Runbo's **proof**, before the final division by `4`, gives a lower bound `W>=7.8912 M0` for the exact Wu combination. The underlying combinatorial inequality is pointwise `W(config)<=4*1_{P2}(config)` up to its stated boundary error, so non-`P2` configurations have nonpositive Wu weight. Under the counterexample stress assumption there are no prime complements, while prime squares and non-main-scale boundary pieces are negligible. Hence the squarefree semiprime certificate mass itself must be at least `7.8912 M0`. Therefore the disjoint semiprime-bin variables obey

\[
\boxed{x_1+2x_2+3x_3+4x_4\ge7.8912,}
\tag{6.1}
\]

for bin counts `x_j` normalized by `M0`. This constraint comes from the certificate lower bound inside Runbo's proof, not merely by reinterpreting the numerical statement `D_{1,2}>=1.9728 M0`.

From (3.5), the negative-bin capacities are

| Wu bin | count cap | weighted certificate cap |
|---|---:|---:|
| `kappa1 <= u < kappa2` | 6.559418928681 | 6.559418928681 |
| `kappa2 <= u < g` | 5.186662818161 | 10.373325636322 |
| `g <= u < 1/3` | 6.255827154132 | 18.767481462397 |

Total negative certificate capacity:

\[
\boxed{35.700226027400>7.8912.}
\tag{6.2}
\]

In fact the single point

\[
x_3=7.8912/3=2.6304,\qquad x_4=0
\]

already satisfies (6.1) and the `x_3` upper cap. Thus the available constraints do **not** force any rough positive mass.

Conversely, the whole rough upper sieve (4.3) gives `x_4<=8`, so

\[
x_4=7.8912/4=1.9728,
\qquad x_1=x_2=x_3=0
\]

is also feasible. Thus the same constraints do **not** force any negative least-prime mass.

This establishes a precise information-theoretic no-go for the published aggregate data: the inequality system is compatible with opposite semiprime distributions.

---

## 7. Why a finer rigorous LP cannot be built from the published `S_i` constants

Runbo's proof contains many strong numerical estimates for `S_1,...,S_15`, but these quantities are not disjoint least-prime semiprime bins. They arise after Buchstab expansion, Chen switching, one-sided positivity deletion, and Harman-type enlargement. Some are lower bounds, some upper bounds, and their underlying sets overlap through residual-cofactor conditions.

The source does not provide a theorem of the form

\[
A_N(N^v)-A_N(N^u)
\lesseqgtr c(u,v)C(N)N/\log N
\]

uniformly in a moving pair `(u,v)`, nor a certified incidence matrix expressing every `S_i` as a nonnegative combination of disjoint least-prime bins.

Therefore treating the published numerical `S_i` constants as LP constraints on `A_N` would be an extra modeling assumption. G142 does **not** do this.

The missing source data are precisely:

1. disjoint shell or tail estimates for `P^-(N-n)` with arbitrary moving endpoints;
2. uniform errors at the `C(N)N/log N` weighted scale;
3. a mapping from switched sieve sets to those shells that survives all one-sided deletions;
4. enough upper/lower cumulative information to use the negative integral in (1.5) legally.

---

## 8. Counterfactual distribution-level stress test

Runbo states a maximum possible Goldbach distribution level

\[
\theta_{\max}=19101/32000=0.59690625\ldots
\]

inside specific well-factorable distribution lemmas. It is **not** a uniform theorem for the moving least-prime shells above.

If one nevertheless grants such a uniform level as a counterfactual stress test, the upper-sieve density becomes

\[
U_\theta(u)=\frac4{u(\theta-u)},
\tag{8.1}
\]

and

\[
L_N(N^{1/3})
\le4\log\frac{\theta}{\theta-1/3}\,C(N)N.
\tag{8.2}
\]

At `theta=19101/32000`, the constant is

\[
3.269720050369\ldots.
\]

Even at the fictitious ideal `theta=1`, it is

\[
\boxed{4\log(3/2)=1.621860432433\ldots.}
\]

Thus improving only a positive distribution exponent cannot bridge the logarithmic scale gap. A parity/signed cancellation is required.

---

## 9. Heuristic calibration only

The standard Hardy--Littlewood main-scale semiprime density predicts

\[
\frac{2\,du}{u(1-u)}
\]

relative to `M0`. It therefore predicts

\[
D_{\rm rough}/M_0\sim2\log2=1.386294361120\ldots
\]

and

\[
\boxed{
L_N(N^{1/3})/(C(N)N)
\sim2\log(3/2)=0.810930216216\ldots.
}
\]

This is **heuristic, not proof**. Its relevance is diagnostic: it suggests that the semiprime derivative itself really is order `C(N)N`, so a theorem trying to make the semiprime packet alone `O(N/log N)` by sharper positive counting is likely targeting a false statement. The needed cancellation should occur with other signed smooth-core/`Omega` sectors.

---

## 10. Weakest missing theorem(s)

### For a genuine Stieltjes LP

One needs a uniform cumulative/shell theorem. For fixed

\[
0<u<v\le1/3,
\]

define

\[
X_N(u,v)=
\sum_{\substack{n\ {
m prime}\\N-n=pq\\N^u<p=P^-(N-n)\le N^v}}
\log n.
\]

A usable source must give explicit upper/lower constants for `X_N(u,v)` (or equivalent tail functions), uniformly in moving endpoints, with primitive/squarefree conditions and errors small enough to integrate. It must also relate these quantities rigorously to any Wu/Runbo switched terms used in the optimization.

### For actual Route010 closure

The exact semiprime scalar would need

\[
\boxed{
L_N(N^{1/3})-\mathfrak S(N)B_N
\le(e^\gamma-\delta)\frac N{\log N}
}
\tag{10.1}
\]

for some `delta>0` if the semiprime sector alone were to beat the reserve.

The positive-sieve bounds are a full logarithm away, and the Hardy--Littlewood calibration predicts (10.1) is false at the semiprime-only level. The more plausible complete theorem remains the Route069/070 target: a signed coupled Buchstab/Mobius estimate in which this derivative moment cancels against the positive rough and alternating higher-`Omega` cells **before** taking absolute values.

---

## 11. Reproducibility

Task-local artifacts:

- `constant_probe.py` — exact integrals, classical-BV bin capacities, relaxed LP witnesses, counterfactual `theta` stress test, heuristic calibration, and assertions.
- `constant_probe.txt` — successful script output.
- `TRACE.md` — source/provenance and derivation log.
- `RESULT.md` — this report.

No Lean/lake command was run. No push was performed.

## Final classification

- Exact eta=1/3 semiprime Stieltjes model: **proved**.
- Runbo total P2 lower constant `1.9728`: **published theorem**.
- Wu configuration weights `0,1,2,3,4`: **exact literature-derived configuration lemma**.
- Moving-shell classical upper density `8/[u(1-2u)]`: **rigorous BV + linear-sieve consequence**.
- Least-prime moment upper constant `4 log 3`: **rigorous positive-sieve method bound**.
- Exact Runbo `S_i` cumulative least-prime LP: **not source-legally defined; missing cumulative/incidence data**.
- Relaxed source-LP forces positive rough mass: **false**.
- Relaxed source-LP forces negative least-prime mass: **false**.
- Treating `19101/32000` as uniform moving-cutoff level: **counterfactual only**.
- Hardy--Littlewood moment constants: **heuristic only**.
- Existing legal P2/Stieltjes combination beats Route010 `e^gamma` reserve: **no; misses by a full logarithmic scale**.
- Goldbach conjecture: **open**.
