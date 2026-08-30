# Parent Route 073 — whole-semiprime least-prime Stieltjes coordinate

Date: 2026-08-29

Status: **promoted after G135 and independently hostile-audited by G143. G143 independently found the original moving-`q` cumulative defect; the current file already incorporates the required repair by freezing `q>alpha` / removing the all-small sector. Exact reorganization is legal; present cumulative nonnegative sieve bounds miss the required scale. This coordinate is useful only inside a larger cross-sector signed packet. No Goldbach closure.**

## 1. Endpoint semiprime geometry

Fix
\[
\alpha=N^{1/3}.
\]
After the already-audited squareful, prime-power, nonprimitive and power-small ranges are removed, write a main semiprime complement uniquely as
\[
m=pq,
\qquad p<q,
\qquad q>\alpha,
\qquad n=N-pq\text{ prime}.
\]
There are two relevant branches:

- `p<=alpha<q`, with centered coefficient
  \[
  \mathfrak S(N)-\log p+o(1);
  \]
- `alpha<p<q`, the favorable rough `P2` parent, with coefficient
  \[
  +\mathfrak S(N)+o(1).
  \]

The all-small case `q<=alpha` has `pq<=N^(2/3)` and is globally power-negligible after the standard logarithmic weights.

Define the exact retained primitive triple set
\[
\mathcal G_N=
\left\{(p,q,n):
\begin{array}{l}
p,q,n\text{ prime},\ p<q,\ q>\alpha,\\
pq+n=N,\ pq>N^{1/2},\ (pq,N)=1
\end{array}
\right\}.
\tag{1.1}
\]
Every retained semiprime complement occurs once.

## 2. Nonnegative cumulative coordinates

Define the total weighted semiprime mass
\[
Q_N:=\sum_{(p,q,n)\in\mathcal G_N}\Lambda(n).
\tag{2.1}
\]
For `1<=y<=alpha`, define the cumulative least-prime mass
\[
\boxed{
A_N(y)
:=
\sum_{\substack{(p,q,n)\in\mathcal G_N\\p\le y}}
\Lambda(n).
}
\tag{2.2}
\]
Equivalently, the condition `q>alpha` is **frozen once and for all** in the definition of `G_N`; it must not be replaced by the moving condition `y<q`. This is essential for monotonicity and exact Stieltjes integration.

Define the nonrough tail
\[
R_N(t):=A_N(\alpha)-A_N(t)
=
\sum_{\substack{(p,q,n)\in\mathcal G_N\\t<p\le\alpha}}
\Lambda(n),
\tag{2.3}
\]
and the larger all-semiprime tail
\[
B_N(t):=Q_N-A_N(t)
=
\sum_{\substack{(p,q,n)\in\mathcal G_N\\p>t}}
\Lambda(n),
\tag{2.4}
\]
so
\[
0\le R_N(t)\le B_N(t).
\]
All theorem-facing variables in this coordinate system are nonnegative.

## 3. Exact Stieltjes identities

Let
\[
M_N(b):=
\sum_{\substack{(p,q,n)\in\mathcal G_N\\p\le b}}
\Lambda(n)\log p,
\qquad b\le\alpha.
\]
Then
\[
M_N(b)=\int_{(1,b]}\log t\,dA_N(t),
\]
and exact Stieltjes integration gives
\[
\boxed{
M_N(b)
=\log b\,A_N(b)
-\int_1^b\frac{A_N(t)}t\,dt.
}
\tag{3.1}
\]
At `b=alpha`, the tail coordinate removes the endpoint term:
\[
\boxed{
M_N(\alpha)
=\int_1^\alpha\frac{R_N(t)}t\,dt.
}
\tag{3.2}
\]
Indeed each atom at a prime `p<=alpha` contributes
\[
\Lambda(n)\int_1^p\frac{dt}{t}
=\Lambda(n)\log p.
\]

The nonrough semiprime contribution is therefore
\[
\mathcal T_{2,\mathrm{nr}}
=(\mathfrak S(N)-\log\alpha)A_N(\alpha)
+\int_1^\alpha\frac{A_N(t)}t\,dt.
\tag{3.3}
\]
More usefully, after adding back the favorable rough `P2` parent,
\[
\boxed{
\mathcal T_2(N)
=
\mathfrak S(N)Q_N
-
\int_1^\alpha\frac{R_N(t)}t\,dt
+o_A(N/\log^A N).
}
\tag{3.4}
\]
This is the central exact coarse grouping certified by G135.

It is sign-legal: no Chen/Wu/Runbo inequality is multiplied by `S(N)-log p`. Positive lower bounds may be applied to `Q_N`; positive upper bounds may be applied to the tail `R_N` or `B_N`; only after those inequalities are established is the exact signed combination (3.4) taken.

## 4. What existing positive sieve bounds give

Runbo Li's current Goldbach-with-`P2` lower theorem supplies a legal positive total term. In the workspace normalization, after the standard counterexample simplifications and restoring the `Lambda(n)` weight,
\[
Q_N\ge(0.9864+o(1))\mathfrak S(N)\frac N{\log N}.
\tag{4.1}
\]
Thus the positive part of (3.4) is at least
\[
(0.9864+o(1))\mathfrak S(N)^2\frac N{\log N}.
\tag{4.2}
\]

However, current published inequalities do not give a sharp uniform least-prime cumulative law for `R_N(t)` as `t` varies.

For comparison, ordinary one-dimensional upper sieve and BV give, uniformly for fixed
\[
1/6\le u\le1/3,
\qquad t=N^u,
\]
the safe envelope
\[
R_N(N^u)\le B_N(N^u)
\le(4+o(1))\mathfrak S(N)\frac N{\log N}.
\tag{4.3}
\]
Integrating only this high-exponent slice gives
\[
\boxed{
\int_{N^{1/6}}^{N^{1/3}}
\frac{R_N(t)}t\,dt
\le
\left(\frac23+o(1)\right)
\mathfrak S(N)N.
}
\tag{4.4}
\]
This is an `S(N)N` debit, whereas (4.2) is only `S(N)^2 N/log N`.

Even a deliberately optimistic calibration that pretends Runbo's maximum stated distribution level
\[
\theta=19101/32000
\]
were an ordinary linear-sieve level still leaves a high-slice envelope
\[
0.450203305\ldots\,\mathfrak S(N)N.
\tag{4.5}
\]
G142 independently sharpened this scale diagnosis. Using the rigorous BV moving-shell upper-sieve density, it obtains the complete least-prime moment method bound
\[
\boxed{
M_N(N^{1/3})
\le (4\log3+o(1))C(N)N,
\qquad 4\log3=4.3944491546\ldots,
}
\tag{4.6}
\]
with `S(N)=2C(N)`. Even the counterfactual ideal distribution exponent `theta=1` would leave the positive-sieve envelope
\[
\boxed{
4\log(3/2)\,C(N)N
=1.6218604324\ldots C(N)N,
}
\tag{4.7}
\]
still on the wrong `C(N)N` scale. Thus the scale failure is not repaired by removing the structured-modulus technicality or even by granting perfect positive distribution.

## 5. Comparison with the sharp Route010 reserve

Route010's worst-target counterexample reserve is only
\[
(e^\gamma-o(1))\frac N{\log N}.
\tag{5.1}
\]
On the primorial extremizers,
\[
\mathfrak S(N)\sim e^\gamma\log\log N.
\]
Therefore a positive-sieve tail cost of order `S(N)N` misses the reserve by a full logarithm and an additional growing local factor.

This explains why improving Runbo's scalar `1.9728` toward the conjectural value `2` does not solve the least-prime moment problem: the obstruction is a different normalization, not a tiny constant deficit.

## 6. Weakest cumulative statement for this coordinate

From the exact identity (3.4), a task-local sufficient condition would be
\[
\boxed{
I_N:=\int_1^\alpha\frac{R_N(t)}t\,dt
\le
\mathfrak S(N)Q_N
+(e^\gamma-\delta)\frac N{\log N}
}
\tag{6.1}
\]
for some fixed `delta>0`.

If one insists on using only the Runbo total lower bound (4.1), it would suffice to prove
\[
I_N
\le
\left(
0.9864\mathfrak S(N)^2
+e^\gamma-\delta
\right)
\frac N{\log N}.
\tag{6.2}
\]
No source audited by G135 supplies such a cumulative theorem.

More importantly, Route076/G138 shows that forcing the semiprime packet itself to be uniformly `o(N/log N)` is strategically wrong: isolated fixed-power semiprime boxes can have genuine negative mains at the target scale, and some targets make them even more negative by a growing local factor. Thus (6.1) should not be treated as the final standalone theorem target.

## 7. Correct use inside a larger signed packet

The value of Route073 is as a **legal coordinate** in a coarser signed Buchstab/cross-sector theorem:

- `Q_N` captures the entire retained `P2` mass, including the favorable rough parent;
- `R_N(t)` captures the least-prime derivative debit as a nonnegative cumulative tail;
- neighboring derivative-positive smooth-core crossings can be added as additional nonnegative state measures;
- a new theorem may then prove cancellation among their explicit mains before Cauchy/absolute values.

This is compatible with Route075's signed LP viewpoint and Route076's theorem-design obstruction. It is not a substitute for the missing signed cross-sector input.

## 8. Classification

- unique main semiprime parametrization: **proved after negligible exceptions**;
- cumulative support must keep `q>alpha` fixed: **proved / parent correction**;
- `A_N,R_N,B_N` nonnegative: **proved**;
- Stieltjes identities (3.1)--(3.4): **proved exact**;
- using positive total lower + positive tail upper is sign-legal: **yes**;
- current Runbo/Wu/ordinary-sieve cumulative bounds reach Route010 scale: **no; G142 independently quantifies the method bound by the `4 log 3` moment envelope**;
- stronger AP level alone fixes the scale: **no; even the counterfactual `theta=1` positive-sieve envelope remains `4 log(3/2) C(N)N`**;
- semiprime packet should be proved small in isolation: **no; Route076 shows this is the wrong theorem shape**;
- usefulness as a coordinate inside a cross-sector signed grouping: **yes**;
- Goldbach conjecture: **open**.
