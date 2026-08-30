# G135 RESULT — constructive least-prime Stieltjes reformulation is legal, but present cumulative P2 bounds miss the Route010 scale

Date: 2026-08-29  
Durable child: `goldbach-g135-260829`  
Logical session: `s_d1e1952ff4a4e91691f1aab9`

## Executive verdict

**Verdict: partial structural gain, no closure.**

At the endpoint

\[
\alpha=N^{1/3},
\]

the semiprime packet admits an exact positive-measure reformulation which completely avoids the sign error identified in G128. After the already-audited power-negligible short, squareful, all-small, prime-power, and nonprimitive pieces are removed, write a semiprime complement uniquely as

\[
m=pq,\qquad p<q,\qquad q>\alpha,
\]

with `n=N-pq` prime. Then the Route064/G128 centered coefficient is

\[
\mathfrak S(N)-\log p+o(1)\quad(p\le\alpha),
\qquad
\mathfrak S(N)+o(1)\quad(p>\alpha).
\]

Consequently the **whole main semiprime packet**, including the favorable rough-semiprime parent, can be written

\[
\boxed{
\mathcal T_2(N)
=
\mathfrak S(N)Q_N-M_N(\alpha)
+o_A\!\left(\frac{N}{\log^A N}\right),
}
\tag{1}
\]

where `Q_N` is a nonnegative `Lambda(n)`-weighted semiprime count and

\[
M_N(\alpha)=\sum_{p\le\alpha}\Lambda(n)\log p
\]

is a least-prime logarithmic moment. If

\[
A_N(y)=\sum_{p\le \min(y,\alpha)}\Lambda(n),
\]

and

\[
R_N(t)=A_N(\alpha)-A_N(t)
=
\sum_{t<p\le\alpha}\Lambda(n),
\]

then exact Stieltjes integration gives

\[
\boxed{
M_N(\alpha)
=
\log\alpha\,A_N(\alpha)
-
\int_1^\alpha \frac{A_N(t)}t\,dt
=
\int_1^\alpha \frac{R_N(t)}t\,dt.
}
\tag{2}
\]

Thus a legal lower bound for the signed packet needs only:

1. a lower bound for the **nonnegative total** `Q_N`; and
2. an upper bound for the **nonnegative tail** `R_N(t)` (or a larger tail `B_N(t)`) before integration.

No Wu/Chen inequality is multiplied by `mathfrak S(N)-log p`.

This is the constructive success of G135.

However, the published inequalities do not control the cumulative least-prime distribution at remotely the required scale.

- Runbo Li's 2026 theorem gives the global lower bound
  \[
  D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{\log^2N},
  \qquad \mathfrak S(N)=2C(N),
  \]
  but no uniform lower/upper theorem for `A_N(y)` as `y` varies.
- On a hypothetical Goldbach counterexample, after negligible exclusions, Runbo's theorem legally implies
  \[
  Q_N\ge(1.9728+o(1))C(N)\frac N{\log N}
  =(0.9864+o(1))\mathfrak S(N)\frac N{\log N}.
  \tag{3}
  \]
  Hence the positive term in (1) is at least
  \[
  (0.9864+o(1))\mathfrak S(N)^2\frac N{\log N}.
  \tag{4}
  \]
- Classical BV plus the upper linear sieve gives a legal tail overcount. For `t=N^u`, `1/6\le u\le1/3`,
  \[
  R_N(t)\le (4+o(1))\mathfrak S(N)\frac N{\log N}.
  \tag{5}
  \]
  If this published upper envelope is inserted into the Stieltjes certificate, **this high-exponent slice alone** contributes the debit
  \[
  \int_{N^{1/6}}^{N^{1/3}}
  4\mathfrak S(N)\frac N{\log N}\frac{dt}{t}
  =
  \left(\frac23+o(1)\right)\mathfrak S(N)N.
  \tag{6}
  \]
  This dominates (4) because `mathfrak S(N)=O(log log N)=o(log N)`.
- Even if one **optimistically grants**, contrary to the written structured-modulus hypotheses, Runbo's maximum stated level
  \[
  \theta=\frac{19101}{32000}
  \]
  as an ordinary linear-sieve level, the interval
  \[
  \theta/3\le u\le1/3
  \]
  already costs
  \[
  \boxed{
  \frac{25798}{57303}\,\mathfrak S(N)N
  =0.4502033052\ldots\,\mathfrak S(N)N.
  }
  \tag{7}
  \]
  The scale failure survives even this favorable counterfactual.

Route010's sharp counterexample reserve is only

\[
(e^\gamma-o(1))\frac N{\log N},
\qquad e^\gamma=1.781072417990\ldots.
\tag{8}
\]

Therefore the legal cumulative certificate obtainable from present nonnegative sieve bounds loses a full logarithmic scale (and, on primorial extremizers, also carries the growing Goldbach singular factor). It cannot close the endpoint.

The weakest exact cumulative statement that would make the semiprime packet alone fit a fixed-gap Route010 budget is

\[
\boxed{
\int_1^\alpha \frac{R_N(t)}t\,dt
\le
\mathfrak S(N)Q_N
+(e^\gamma-\delta)\frac N{\log N}
}
\tag{CLP-exact}
\]

for some fixed `delta>0`. Using only the published Runbo lower bound (3), a theorem stated independently of the unknown `Q_N` would have to prove

\[
\boxed{
\int_1^\alpha \frac{R_N(t)}t\,dt
\le
\left(
0.9864\,\mathfrak S(N)^2+e^\gamma-\delta
\right)\frac N{\log N}.
}
\tag{CLP-1.9728}
\]

A stronger neutralization target replaces `e^gamma-delta` by `o(1)`.

No source inspected proves anything of this strength. In fact the Hardy--Littlewood-scale calibration from G128, independently consistent with the Stieltjes formula, predicts a least-prime derivative contribution of order

\[
\mathfrak S(N)N\log(3/2),
\]

not `N/log N`. This heuristic warning says that `(CLP-1.9728)` is probably not merely beyond current technology: as a **semiprime-only** assertion it is likely false. The viable parent route therefore still needs a signed coupling with neighboring smooth-core/Buchstab cells, as G128's full `(SCB)` target already indicates.

Goldbach remains open.

---

## 1. Exact main semiprime support

The task concerns the endpoint `alpha=N^(1/3)`. Start from the exact G128 centered coefficient

\[
C_{N,\alpha}(a,r)
=B_\alpha(a)-\mu(a)\mu(r)J_N(ar),
\]

and its fixed-power bulk form

\[
C_{N,\alpha}(a,r)
=B_\alpha(a)+\mathfrak S(N)\mu(a)\mu(r)+o(1).
\]

For a squarefree semiprime `m=pq`, `p<q`, there are three geometric cases.

1. `q\le\alpha`. Then `m\le\alpha^2=N^(2/3)`. The whole such range has support size at most `N^(2/3)` and contributes `o_A(N/log^A N)` after harmless logarithmic weights. It may therefore be removed globally rather than given a false pointwise coefficient.
2. `p\le\alpha<q`. Then the smooth core is `a=p`, rough residual `r=q`, and
   \[
   C=\mathfrak S(N)-\log p+o(1).
   \]
3. `\alpha<p<q`. Then `a=1`, `r=pq`, and
   \[
   C=+\mathfrak S(N)+o(1).
   \]
   This is the favorable rough `P2` parent retained by G128.

The fixed-power replacement of `J_N` is used only after removing, for instance, `m\le N^(1/2)`, whose total weighted support is also power-negligible.

We also remove the standard negligible exceptional pieces:

- `p=q` prime squares: at most `O(N^(1/2))` possible complements;
- prime-power `n=N-pq`: at most `N^(1/2+o(1))` prime-power values;
- nonprimitive `(pq,N)>1`: if `n` is prime and a common prime divides both `pq` and `N`, it divides `n`, so `n` itself must be that prime divisor of `N`; there are only `O(omega(N))` such possibilities;
- the all-small `q<=alpha` sector already removed above.

Thus define the main primitive support

\[
\mathcal G_N
:=
\left\{
(p,q,n):
\begin{array}{l}
p,q,n\text{ prime},\ p<q,\ q>\alpha,\\
pq+n=N,\ pq>N^{1/2},\ (pq,N)=1
\end{array}
\right\}.
\tag{9}
\]

Every retained semiprime complement occurs exactly once.

---

## 2. Exact cumulative functions

Define the weighted total

\[
Q_N:=\sum_{(p,q,n)\in\mathcal G_N}\Lambda(n).
\tag{10}
\]

Since `n` is prime on `mathcal G_N`, `Lambda(n)=log n`; retaining `Lambda` is useful because it matches Route064 exactly.

For `y>=1`, define the nonrough cumulative function

\[
\boxed{
A_N(y)
:=
\sum_{\substack{(p,q,n)\in\mathcal G_N\\p\le\min(y,\alpha)}}
\Lambda(n).
}
\tag{11}
\]

It is right-continuous, nondecreasing, and nonnegative. Also define

\[
R_N(t):=A_N(\alpha)-A_N(t)
=\sum_{\substack{(p,q,n)\in\mathcal G_N\\t<p\le\alpha}}\Lambda(n),
\tag{12}
\]

and the larger all-semiprime tail

\[
B_N(t)
:=Q_N-A_N(t)
=
\sum_{\substack{(p,q,n)\in\mathcal G_N\\p>t}}\Lambda(n)
\qquad (t\le\alpha).
\tag{13}
\]

Then

\[
0\le R_N(t)\le B_N(t).
\tag{14}
\]

For connection with the unweighted Chen theorem, also let `Q_N^#` and `A_N^#(y)` be the same quantities with `Lambda(n)` replaced by `1`.

These definitions build all sign information into the final deterministic kernel, while every quantity to which a sieve theorem will be applied is nonnegative.

---

## 3. Exact Stieltjes identities and endpoint terms

Let

\[
M_N(b):=
\sum_{\substack{(p,q,n)\in\mathcal G_N\\p\le b}}
\Lambda(n)\log p,
\qquad b\le\alpha.
\]

Because `A_N` is an atomic positive measure,

\[
M_N(b)=\int_{(1,b]}\log t\,dA_N(t).
\]

Stieltjes integration by parts gives exactly

\[
\boxed{
M_N(b)
=
\log b\,A_N(b)
-
\int_1^b\frac{A_N(t)}t\,dt.
}
\tag{15}
\]

There is no lower endpoint term because `A_N(1)=0`. An atom at `b` is included correctly by the `log b A_N(b)` endpoint.

More generally, for `1\le a<b\le\alpha`,

\[
\sum_{a<p\le b}\Lambda(n)\log p
=
\log b\,A_N(b)-\log a\,A_N(a)
-
\int_a^b\frac{A_N(t)}t\,dt.
\tag{16}
\]

At `b=alpha`, use `R_N(t)=A_N(alpha)-A_N(t)` to eliminate the potentially dangerous endpoint term:

\[
\boxed{
M_N(\alpha)
=
\int_1^\alpha\frac{R_N(t)}t\,dt.
}
\tag{17}
\]

Indeed each atom at prime `p<=alpha` contributes

\[
\Lambda(n)\int_1^p\frac{dt}{t}
=\Lambda(n)\log p.
\]

For the centered **nonrough** semiprime contribution one therefore has

\[
\begin{aligned}
\mathcal T_{2,\mathrm{nr}}
&=
\sum_{p\le\alpha}\Lambda(n)(\mathfrak S(N)-\log p)\\
&=
(\mathfrak S(N)-\log\alpha)A_N(\alpha)
+
\int_1^\alpha\frac{A_N(t)}t\,dt.
\end{aligned}
\tag{18}
\]

This form shows explicitly why an upper bound only for `A_N(alpha)` is insufficient: its endpoint coefficient is negative.

The tail form is cleaner. Put

\[
y_0:=e^{\mathfrak S(N)}.
\]

Since `mathfrak S(N)=O(log log N)`, one has `y_0=N^{o(1)}<alpha` for large `N`. The negative part of (18) satisfies the exact identity

\[
\boxed{
\sum_{y_0<p\le\alpha}
\Lambda(n)(\mathfrak S(N)-\log p)
=
-\int_{y_0}^{\alpha}\frac{R_N(t)}t\,dt.
}
\tag{19}
\]

An atom at `p=y_0` has coefficient zero, so there is no ambiguous endpoint contribution.

Finally, after restoring the positive rough-semiprime sector `p>alpha`, (1) follows:

\[
\boxed{
\mathcal T_2(N)
=
\mathfrak S(N)Q_N
-
\int_1^\alpha\frac{R_N(t)}t\,dt
+o_A(N/log^A N).
}
\tag{20}
\]

Equation (20) is the central proved lemma of G135.

---

## 4. Runbo's global P2 theorem gives a legal positive term

Runbo Li defines

\[
D_{1,2}(N)=\#\{n\le N:n\text{ prime},\ N-n=P_2\},
\]

where `P_2` has at most two prime factors counted with multiplicity, and proves

\[
D_{1,2}(N)
\ge
1.9728\,C(N)\frac N{\log^2N}.
\tag{21}
\]

His singular factor is

\[
C(N)
=
\prod_{\substack{p\mid N\\p>2}}
\frac{p-1}{p-2}
\prod_{p>2}\left(1-\frac1{(p-1)^2}\right),
\]

so in the Route normalization

\[
\boxed{\mathfrak S(N)=2C(N).}
\tag{22}
\]

Now assume `N` is a hypothetical Goldbach counterexample, as in the parent contradiction route.

- A `P_1` complement in (21) would itself give a Goldbach representation, so it is absent.
- Square `P_2` complements contribute only `O(N^(1/2))` possibilities.
- `q<=alpha` semiprimes have `m<=N^(2/3)` and contribute only `N^(2/3+o(1))` possibilities.
- the nonprimitive and short pieces are negligible as in Section 1.

Hence the unweighted main support still satisfies

\[
Q_N^#
\ge
(1.9728+o(1))C(N)\frac N{\log^2N}.
\tag{23}
\]

To restore the exact `Lambda(n)` weight, discard `n<N/log^K N` for any fixed sufficiently large `K`. The number of such primes is `O(N/log^{K+1}N)`, negligible relative to (23), while on the retained set

\[
\log n=\log N+O(\log\log N).
\]

Therefore

\[
Q_N
\ge
(1.9728+o(1))C(N)\frac N{\log N}
=
(0.9864+o(1))\mathfrak S(N)\frac N{\log N}.
\tag{24}
\]

Multiplying by the **positive scalar** `mathfrak S(N)` is legal and gives (4).

This use of Runbo is fundamentally different from the illegal operation rejected in G128: no sign-changing least-prime weight is placed on Runbo's one-sided theorem.

---

## 5. What the published Wu/Runbo/MZA statements do and do not control cumulatively

### 5.1 Wu 2008

Wu Lemma 2.2 states

\[
4D_{1,2}(N)
\ge
3\Upsilon_1+\Upsilon_2-\Upsilon_3-\Upsilon_4+
\Upsilon_5+\Upsilon_6-2\Upsilon_7-\cdots-\Upsilon_{11}
+O(N^{1-\kappa_1}).
\]

The source proof is explicitly one-sided: immediately after equation (2.3), Wu says that `S_4` is dropped by non-negativity. Later, the remaining triple-sum difference is itself replaced by a lower bound before the final certificate is obtained.

The `Upsilon_i` contain fixed prime-factor ranges, but the lemma is a lower bound for the **global** `D_{1,2}`. It is not a statement of the form

\[
A_N(y)\ge L(y)
\quad\text{or}\quad
A_N(y)\le U(y)
\]

uniformly in a freely varying least-prime threshold `y`.

Moreover, at Runbo's/Wu's endpoint parameter

\[
\kappa_1=1/11.49,
\]

G128's direct configuration audit shows that a semiprime with smaller factor exponent

\[
0<u<\kappa_1
\]

has Wu certificate weight zero. Since the sign threshold `e^{mathfrak S(N)}` is only `N^{o(1)}`, this blind interval contains a macroscopic portion of the negative least-prime range.

Thus Wu supplies useful fixed nonnegative sieve pieces but not the required cumulative distribution law.

### 5.2 Runbo Li 2026

Runbo Lemma 3.1 fixes

\[
\kappa_1=1/11.49,\qquad \kappa_2=1/6.18
\]

inside Wu's lemma and then estimates the finitely many `S_i` terms. His final result is the global (21).

For `S_11`, equation (26) is an exact Chen switch, but equation (27) is then estimated from above by the new distribution lemma plus Iwaniec's linear sieve and related one-sided arguments, yielding the numerical upper bound `1.30656 C(N)N/log^2N`. For `S_14,S_15`, equation (32) is a Harman-style monotone enlargement because `p_3>p_4`.

These are legal nonnegative estimates for their stated cells. They do not assemble in the published paper into a parameterized theorem for `A_N(y)` or `R_N(y)` for every `y` between `N^{o(1)}` and `N^{1/3}`.

Runbo's distribution section states a maximum possible level

\[
\theta_{\max}=19101/32000\approx0.59690625,
\]

but the theorem is written for structured/well-factorable smooth moduli. It is not a black-box assertion that the reflected-prime sequence has ordinary level `theta_max` for arbitrary linear-sieve weights.

### 5.3 Matomaki--Zuniga Alterman

Their Lemma 2.5 gives the standard linear-sieve functions

\[
sF(s)=2e^\gamma\quad(0<s\le3),
\qquad
sf(s)=0\quad(0<s\le2),
\]

and hence a genuine nonnegative cumulative upper-sieve tool.

But their switching architecture explicitly introduces

\[
W^+(n)=\max(W(n),0)
\]

and later sums `|mu(m)|W^+(...)`. Their Theorem 3.2 (`theta_1=theta_2=0.267`) is a nonnegative weighted `(p,P_3)` theorem, not a Mobius-parity-preserving Goldbach `P_2` least-prime distribution theorem.

It is therefore useful for legal **upper envelopes**, not for transporting the Route064 signs.

### 5.4 Exact answer to the cumulative-control question

From the inspected sources one has:

- a strong **global lower bound** for `Q_N` from Runbo;
- fixed-range one-sided sieve sums in Wu/Runbo;
- classical nonnegative **upper rough-sieve envelopes** which can dominate `B_N(y)` or `R_N(y)`;
- no published two-sided or lower/upper uniform theorem for the exact least-prime cumulative `A_N(y)` over the whole interval needed by (20).

A legal derived lower bound is possible algebraically:

\[
A_N(y)=Q_N-B_N(y)
\ge L_Q-U_B(y),
\tag{25}
\]

whenever `Q_N>=L_Q` and `B_N(y)<=U_B(y)` are separately proved with nonnegative weights. With present constants this is usually trivial (`L_Q-U_B<0`) in the power-sized range.

---

## 6. Classical cumulative tail envelope and exact constant propagation

Consider the nonnegative reflected-prime sequence in the complement variable

\[
v_m=\Lambda(N-m),\qquad m<N.
\]

For `(d,N)=1`, its expected divisor density is `1/phi(d)`. The one-dimensional local survival product is

\[
V_N(z)
=
\prod_{\substack{3\le\ell<z\\\ell\nmid N}}
\frac{\ell-2}{\ell-1}.
\tag{26}
\]

Routes/G122 give, uniformly for fixed `u>0`,

\[
V_N(N^u)
=
\left(\frac{e^{-\gamma}}u+o(1)\right)
\frac{\mathfrak S(N)}{\log N}.
\tag{27}
\]

Every semiprime counted by `B_N(N^u)` is `N^u`-rough, so

\[
B_N(N^u)\le S(\mathcal A,N^u)
\tag{28}
\]

for the corresponding nonnegative sieve sequence. Bombieri--Vinogradov gives ordinary level `theta=1/2`. Put

\[
s=\frac{\theta}{u}=\frac1{2u}.
\]

For

\[
1/6\le u\le1/3,
\]

one has `3>=s>=3/2`, so MZA Lemma 2.5 gives exactly

\[
F(s)=\frac{2e^\gamma}{s}=4e^\gamma u.
\]

Combining with (27),

\[
\boxed{
B_N(N^u),\ R_N(N^u)
\le
(4+o(1))\mathfrak S(N)\frac N{\log N}.
}
\tag{29}
\]

The Runbo lower (24) is only

\[
(0.9864+o(1))\mathfrak S(N)N/\log N.
\]

Thus the legal derived lower bound (25) is already negative on this entire interval; after truncating by nonnegativity it says only `A_N(y)>=0`.

Now propagate the tail upper through Stieltjes. The contribution of just this exponent interval to the **upper-envelope integral** is

\[
\begin{aligned}
\int_{N^{1/6}}^{N^{1/3}}
(4+o(1))\mathfrak S(N)\frac N{\log N}\frac{dt}{t}
&=
(4+o(1))\mathfrak S(N)\frac N{\log N}
\left(\frac16\log N\right)\\
&=
\boxed{\left(\frac23+o(1)\right)\mathfrak S(N)N.}
\end{aligned}
\tag{30}
\]

The full certificate must also pay for lower `t`, so (30) is only the already-fatal high-slice part of the theorem-produced debit.

In comparison, the Runbo positive term is

\[
0.9864\,\mathfrak S(N)^2\frac N{\log N}
=o(\mathfrak S(N)N).
\tag{31}
\]

No adjustment of the constant `1.9728` to the conjectural optimum `2` changes this scale separation.

---

## 7. Optimistic Runbo-level calibration

This subsection is deliberately stronger than what the source legally grants. Suppose one pretends that

\[
\theta=19101/32000
\]

were an ordinary linear-sieve level for (28).

For `u>=theta/3`, one still has `s=theta/u<=3`, hence

\[
F(s)V_N(N^u)N
=
\left(\frac2\theta+o(1)\right)
\mathfrak S(N)\frac N{\log N}.
\tag{32}
\]

The interval from `u=theta/3` to `u=1/3` therefore contributes

\[
\begin{aligned}
\left(\frac2\theta\right)
\left(\frac13-\frac\theta3\right)
\mathfrak S(N)N
&=
\frac{2(1-\theta)}{3\theta}\mathfrak S(N)N\\
&=
\boxed{\frac{25798}{57303}\mathfrak S(N)N}\\
&=0.450203305237\ldots\mathfrak S(N)N.
\end{aligned}
\tag{33}
\]

Thus even a theorem stronger than the written Runbo distribution statement still leaves an `S(N)N` upper-envelope debit.

This calibration is useful because it separates two issues:

- the actual structured-modulus hypothesis mismatch is real;
- **even granting it away does not repair the Stieltjes constant scale.**

---

## 8. Comparison with the Route010 reserve

Route010 proves that the sharp counterexample margin is

\[
\mathcal E_\triangle(N;\alpha)
\le
-(e^\gamma-o(1))\frac N{\log N}
\tag{34}
\]

on the extremizing geometry, with

\[
e^\gamma=1.781072417990\ldots.
\]

Along primorial-type extremizers,

\[
\mathfrak S(N)\sim e^\gamma\log\log N.
\]

Therefore the BV high-slice envelope (30), relative to the Route010 reserve, grows like

\[
\frac{(2/3)\mathfrak S(N)N}{e^\gamma N/\log N}
\asymp
\frac23\log N\log\log N.
\tag{35}
\]

Even away from primorial extremizers, any fixed positive multiple of `S(N)N` is larger than `N/log N` by a full logarithmic factor.

The singular normalization is essential here. The positive Runbo term carries `S(N)^2/log N`, while the derivative-moment envelope carries `S(N)` with **no** `1/log N`. Treating `S(N)` as a fixed scalar would obscure the actual failure.

---

## 9. The legal linear combination that was searched

The most favorable simple combination of presently published nonnegative statements is:

1. Runbo total lower:
   \[
   Q_N\ge L_N,
   \qquad
   L_N=(0.9864+o(1))\mathfrak S(N)\frac N{\log N};
   \]
2. a nonnegative cumulative tail upper:
   \[
   B_N(t)\le U_N(t);
   \]
3. the exact identity `R_N(t)<=B_N(t)` and (20).

This gives

\[
\boxed{
\mathcal T_2(N)
\ge
\mathfrak S(N)L_N
-
\int_1^\alpha\frac{U_N(t)}t\,dt
+o_A(N/log^A N).
}
\tag{36}
\]

Every inequality in (36) is used with a nonnegative coefficient. This is a valid replacement for the forbidden operation “multiply Wu's lower bound by `S-log p`”.

For the classical linear-sieve `U_N`, the resulting certificate is far below the Route010 scale by Sections 6--8. The same is true under the optimistic Runbo-level calibration.

Could the fixed Wu/Runbo `S_i` inequalities be combined more cleverly as positive step-function majorants for `log p`? In principle one may upper-bound `log p` by a positive step function on their fixed prime-factor ranges and then use separately proved upper bounds for the corresponding nonnegative cells. This is legal. It does not solve the scale problem: any power-width cell with count of natural `C(N)N/log^2N` size acquires an additional `log N` from `Lambda(n)` and another `log N` from `log p`, producing `C(N)N` scale. The positive centered `S Q` term remains only `S(N)^2N/log N`.

The source papers do not state a continuum of constants fine enough to turn this step-function idea into a uniformly sharp `A_N(y)` theorem, and G128's Wu-blind interval shows that the final Chen certificate itself does not constrain the first negative power-sized least-prime band.

Thus the constructive search produces a **legal architecture**, but not a closeable numerical certificate.

---

## 10. Weakest cumulative theorem that would suffice

From the exact identity (20), the logically weakest task-local condition is simply

\[
\boxed{
I_N:=\int_1^\alpha\frac{R_N(t)}t\,dt
\le
\mathfrak S(N)Q_N
+(e^\gamma-\delta)\frac N{\log N}
}
\tag{37}
\]

for some fixed `delta>0`. It would imply

\[
\mathcal T_2(N)
\ge
-(e^\gamma-\delta)\frac N{\log N}+o(N/log N).
\]

If one insists on using only Runbo's published total lower bound and wants a standalone cumulative statement with explicit constants, it is enough to prove

\[
\boxed{
I_N
\le
\left(
0.9864\mathfrak S(N)^2+1.781072417990\ldots-\delta
\right)
\frac N{\log N}.
}
\tag{38}
\]

This is `(CLP-1.9728)` from the verdict.

A stronger theorem that **neutralizes** the semiprime packet rather than merely fitting it inside the Route010 reserve would be

\[
I_N
\le
(0.9864+o(1))\mathfrak S(N)^2\frac N{\log N}.
\tag{39}
\]

Equivalently, over any fixed exponent interval `t=N^u`, the average tail bound needed by (38) is roughly

\[
R_N(N^u)
\lesssim
\frac{\mathfrak S(N)^2N}{\log^2N}
+
\frac N{\log^2N},
\tag{40}
\]

whereas the ordinary upper sieve supplies only

\[
R_N(N^u)\ll
\mathfrak S(N)\frac N{\log N}.
\tag{41}
\]

So a future cumulative theorem would need an extra average factor of approximately

\[
\frac{\mathfrak S(N)}{\log N}
\]

relative to the standard positive upper-sieve envelope (about `loglog N/log N` on the primorial stress sequence).

---

## 11. Hostile heuristic check: the semiprime-only target is probably false

This subsection is **heuristic only** and is not used in any proved conclusion.

For a fixed smaller-prime exponent `p=N^u`, the two-prime correlation `q` and `N-pq` has the usual Goldbach local factor. Integrating the derivative weight `log p` over `0<u<1/3` gives the familiar leading logarithmic integral

\[
\int_0^{1/3}\frac{du}{1-u}
=
\log(3/2).
\]

In the project normalization this predicts a nonrough semiprime derivative mass of order

\[
\mathfrak S(N)N\log(3/2)
=2C(N)N\log(3/2),
\tag{42}
\]

matching G128's independently recorded heuristic constant

\[
2\log(3/2)=0.8109302162\ldots
\]

on the `C(N)N` scale.

Meanwhile `mathfrak S(N)Q_N` is only of order `mathfrak S(N)^2N/log N`. Thus the heuristic model predicts the semiprime packet itself to be negative on `mathfrak S(N)N` scale.

Therefore a theorem as strong as (38) is not an obviously missing technical refinement. It likely contradicts the expected semiprime distribution. The actual cancellation required by the Goldbach project must couple this semiprime derivative with other signed smooth-core/Buchstab layers before absolute values, rather than forcing the semiprime sector to be small in isolation.

---

## 12. Reproducibility checks

Task-local scripts:

- `outputs/G135/stieltjes_check.py` enumerates finite prime triples on the exact support and verifies:
  - `T_2 = S Q - M`;
  - the atomic Stieltjes tail identity;
  - the negative-part identity at `y_0=e^S`.
  It ended with `G135_STIELTJES_CHECK_PASS`.
- `outputs/G135/constant_probe.py` records:
  - Runbo `1.9728/2=0.9864` in `S(N)` normalization;
  - BV high-slice debit `2/3`;
  - optimistic `theta=19101/32000` debit
    `25798/57303=0.450203305237...`;
  - `e^gamma=1.781072417990...`.

The finite checks are evidence for algebra/bookkeeping only, not evidence for Goldbach.

---

## Final classification

- endpoint semiprime support reduction to `q>alpha` plus rough/nonrough branches: **proved modulo already-audited power-negligible bookkeeping**;
- exact cumulative `A_N(y)`, tail `R_N(t)`, total `Q_N`: **defined**;
- exact Stieltjes identities (15)--(20): **proved**;
- legal “positive total lower + positive tail upper” architecture: **proved valid**;
- illegal multiplication of Wu/Chen by `S-log p`: **not used**;
- Runbo global `1.9728` -> weighted main-semiprime lower on a hypothetical counterexample: **proved from the published theorem plus negligible exclusions**;
- published uniform least-prime cumulative theorem `A_N(y)` of required strength: **not found / not present in inspected sources**;
- classical BV upper-tail certificate: **legal but loses `2/3 S(N)N` already on `u in [1/6,1/3]`**;
- optimistic Runbo-level ordinary-sieve calibration: **still loses `25798/57303 S(N)N` on its high slice**;
- Route010 `e^gamma N/log N` closure by current cumulative P2 bounds: **fails by a full logarithmic scale**;
- weakest exact cumulative task-local target: `(CLP-exact)`;
- explicit target using Runbo `1.9728`: `(CLP-1.9728)`;
- likelihood that the semiprime-only target is actually true: **heuristically doubtful**;
- need for signed cross-cell coupling from G128 `(SCB)`: **survives**;
- Goldbach conjecture: **open**.
