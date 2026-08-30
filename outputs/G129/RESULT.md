# G129 RESULT — convex/smooth cutoff gives a valid repackaging but no closure

Date: 2026-08-29  
Durable child: `goldbach-g129-260829`  
Logical session: `s_5d61a62a97799ee94c63b01d`

## Executive verdict

Let

\[
\alpha_j=N^{\eta_j},\qquad
0<\eta_-:=\min_j\eta_j\le \eta_j\le \eta_+:=\max_j\eta_j<\frac12,
\]

and let \(\theta_j\ge0\), \(\sum_j\theta_j=1\). For the G129 experiment one has in mind

\[
\eta_-<\frac14,
\qquad
\eta_+=\frac13.
\]

The convex-averaging idea is **algebraically valid**. Define the survival function

\[
F(t):=\sum_j\theta_j\mathbf 1_{t\le \eta_j}.
\]

Then, on the primitive squarefree composite bulk, the averaged full-centered coefficient is

\[
\boxed{
C_F(m)
=
\sum_{d\mid m}\mu(d)\log d\,
F\!\left(\frac{\log d}{\log N}\right)
+
\mathfrak S(N)\mu(m)
+o(1).
}
\tag{1}
\]

Moreover every finite convex combination of the admissible centered scalars represents the same \(\mathcal E_\triangle\) up to \(O_A(N/\log^A N)\), **including the cutoff-dependent nonprimitive bookkeeping**.

However, the hoped-for gain does not occur. There are two exact hostile families on which the interpolation variables disappear:

1. **Invariant macroscopic semiprime.** For any fixed \(0<\rho<\eta_-\), take
   \[
   p\asymp N^\rho,\qquad q\asymp N^{1-\rho},\qquad pq\asymp cN.
   \]
   Then for every admissible monotone \(F\),
   \[
   \boxed{C_F(pq)=\mathfrak S(N)-\log p+o(1).}
   \tag{2}
   \]
   Thus the semiprime derivative obstruction of G123 is **completely invariant under cutoff averaging**.

2. **Invariant pure-parity \(\Omega_3\) cell.** Choose \(x,y>0\) with \(x+y<\eta_-\), and
   \[
   p_1\asymp N^x,\qquad p_2\asymp N^y,
   \qquad q\asymp N^{1-x-y},
   \qquad p_1p_2q\asymp cN.
   \]
   Then
   \[
   \boxed{C_F(p_1p_2q)=-\mathfrak S(N)+o(1)}
   \tag{3}
   \]
   for every such \(F\). The physical divisor derivative cancels exactly; the negative parity mean remains.

Therefore the smoothing/convexification does **not** simultaneously reduce the semiprime derivative obstruction and the negative \(\Omega_3\)/parity obstruction. In fact, positive mass at the endpoint \(\eta=1/3\) creates an additional negative derivative on near-cubic \(\Omega_3\) cells.

The current Route011/035/057, Chen/Wu, and modern dispersion interfaces still do not close (2) or (3). The new \(F\)-representation is a useful bookkeeping theorem, but **not a stronger distribution theorem or a Goldbach proof**.

Goldbach remains open.

---

## 1. Finite convex combinations really are alpha-invariant

Write \(\mathcal E_\triangle(N;\alpha)\) for the full centered scalar in the G119/G120 normalization, with the nonprimitive sector restored according to the parent decomposition.

For every fixed admissible \(\alpha=N^\eta\), \(0<\eta<1/2\), the audited parent package gives

\[
S_1(\alpha)
=
\mathfrak S(N)N+O_A\!\left(\frac{N}{\log^A N}\right),
\tag{4}
\]

\[
M_\triangle(N;\alpha)
=
-\mathfrak S(N)C_\mu(N)
+O_A\!\left(\frac{N}{\log^A N}\right),
\tag{5}
\]

and the cutoff-dependent nonprimitive packet satisfies

\[
G_{\rm np}(N;\alpha)
=O_A\!\left(\frac{N}{\log^A N}\right).
\tag{6}
\]

The raw squarefree reflected sum is independent of \(\alpha\). In a normalization displaying the gcd correction explicitly,

\[
R_{\rm sq}(N)
=
S_1(\alpha)+M_\triangle(N;\alpha)
+\mathcal E_\triangle(N;\alpha)
+G_{\rm np}(N;\alpha).
\tag{7}
\]

Subtracting (7) at two admissible cutoffs gives the G119/G120 invariance

\[
\boxed{
\mathcal E_\triangle(N;\alpha_1)
-
\mathcal E_\triangle(N;\alpha_2)
=O_A\!\left(\frac{N}{\log^A N}\right).
}
\tag{8}
\]

Now multiply (7) at \(\alpha_j\) by \(\theta_j\) and sum. Since \(\sum_j\theta_j=1\),

\[
R_{\rm sq}(N)
=
\sum_j\theta_jS_1(\alpha_j)
+
\sum_j\theta_jM_\triangle(\alpha_j)
+
\sum_j\theta_j\mathcal E_\triangle(\alpha_j)
+
\sum_j\theta_jG_{\rm np}(\alpha_j).
\tag{9}
\]

For a fixed finite set of exponents, (4)--(6) immediately imply

\[
\boxed{
\sum_j\theta_j\mathcal E_\triangle(N;\alpha_j)
=
\mathcal E_\triangle(N;\alpha_*)
+O_A\!\left(\frac{N}{\log^A N}\right)
}
\tag{10}
\]

for any admissible reference cutoff \(\alpha_*\).

This proves Task 1. The nonprimitive term cannot be silently discarded before averaging; it is harmless only because it is restored in (7) and each instance satisfies (6).

G97/G98 further show that the fixed-power input can be made uniform when \(\eta\) ranges in a fixed compact subinterval of \((0,1/2)\). Hence a probability-measure average over \([\eta_-,\eta_+]\), with \(\eta_->0\), is also legitimate if one wants a genuinely smooth \(F\). No new number-theoretic estimate is introduced by that passage.

---

## 2. The exact cumulative cutoff weight

Define

\[
F(t)
:=
\sum_j\theta_j\mathbf 1_{t\le\eta_j}.
\tag{11}
\]

Then \(F\) is nonincreasing and satisfies

\[
F(t)=1\quad(t\le\eta_-),
\qquad
0\le F(t)\le1,
\qquad
F(t)=0\quad(t>\eta_+).
\tag{12}
\]

For a squarefree composite \(m\), the complete divisor identity gives, at a sharp cutoff,

\[
W_{{\rm high},\alpha_j}(m)
=
\sum_{\substack{d\mid m\\d\le\alpha_j}}
\mu(d)\log d.
\tag{13}
\]

Therefore

\[
\begin{aligned}
\sum_j\theta_jW_{{\rm high},\alpha_j}(m)
&=
\sum_{d\mid m}\mu(d)\log d
\sum_j\theta_j\mathbf 1_{d\le N^{\eta_j}}\\
&=
\boxed{
\sum_{d\mid m}\mu(d)\log d\,
F\!\left(\frac{\log d}{\log N}\right)}.
\end{aligned}
\tag{14}
\]

The full-centered mean kernel of G119/G120 contributes

\[
+\mathfrak S(N)\mu(m)
\tag{15}
\]

on the fixed-power squarefree bulk. Combining (14) and (15) proves (1).

A clean pointwise bulk formulation is obtained by fixing \(\delta>0\) with \(\eta_++\delta<1\) and restricting to

\[
m\ge N^{\eta_++\delta}.
\tag{16}
\]

Then every switched mean cutoff is at least \(N^\delta\), so the G119 kernel estimate is uniform across all members of a fixed finite mixture. The complementary range excluded by (16) has globally power-small total contribution and may be absorbed into the arbitrary-log error.

For a smooth rather than stepwise \(F\), take a probability measure \(\nu\) on \([\eta_-,\eta_+]\) and set

\[
F(t)=\nu([t,\eta_+]).
\tag{17}
\]

If \(F\) is absolutely continuous, this corresponds to \(d\nu=-F'(\eta)d\eta\), together with any endpoint atoms. Thus every admissible smooth monotone profile is literally an average of sharp cutoffs once the compact-uniform version of (4)--(6) is invoked.

This is the strongest valid theorem interface supplied by the averaging idea itself.

---

## 3. Exact semiprime coefficient

Let

\[
m=pq,
\qquad
x=\frac{\log p}{\log N},
\qquad
y=\frac{\log q}{\log N}.
\]

Then (14) gives exactly

\[
\boxed{
\frac{W_F(pq)}{\log N}
=
-xF(x)-yF(y)+(x+y)F(x+y).
}
\tag{18}
\]

Since \(\mu(pq)=+1\),

\[
\boxed{
C_F(pq)
=
-\log p\,F(x)
-\log q\,F(y)
+\log(pq)F(x+y)
+\mathfrak S(N)+o(1).
}
\tag{19}
\]

### The invariant semiprime

Fix any \(0<\rho<\eta_-\). Take a macroscopic box

\[
p\asymp N^\rho,
\qquad
q\asymp N^{1-\rho},
\qquad
pq\asymp cN,
\quad 0<c<1.
\tag{20}
\]

Because \(\eta_+\le1/3\) in the G129 experiment,

\[
\rho<\eta_-,
\qquad
1-\rho>\eta_+,
\qquad
\frac{\log(pq)}{\log N}=1+o(1)>\eta_+.
\tag{21}
\]

Hence

\[
F(\rho)=1,\qquad F(1-\rho+o(1))=0,\qquad F(1+o(1))=0,
\]

and (19) collapses to

\[
\boxed{
C_F(pq)
=
\mathfrak S(N)-\log p+o(1).
}
\tag{22}
\]

No \(\theta_j\) remains.

Letting \(\rho\to\eta_-^-\) gives

\[
\boxed{
\sup_{\text{these semiprime cells}}
\frac{-W_F}{\log N}
\ge \eta_- -o(1).
}
\tag{23}
\]

This is the exact convex-mixture version of G123's smallest surviving composite family.

The box (20) has \(m\asymp N\), so it is not power-negligible by the \(\eta<1/4\) support argument of Route062. It is also not a high-\(k\) whole block in the sense needed by Route011. G123's scale diagnosis remains unchanged: after imposing primality of \(p,q,N-pq\) and restoring \(\Lambda(N-pq)\) and \(\log p\), the natural sieve upper envelope is of the parent \(N/\log N\) scale, not a support error.

Thus smoothing does not even weaken the first surviving semiprime derivative.

---

## 4. Exact \(\Omega_3\) coefficient

Let \(m=pqr\), with

\[
x=\frac{\log p}{\log N},
\qquad
y=\frac{\log q}{\log N},
\qquad z=\frac{\log r}{\log N}.
\]

Then

\[
\boxed{
\begin{aligned}
\frac{W_F(pqr)}{\log N}
={}&-xF(x)-yF(y)-zF(z)\\
&+(x+y)F(x+y)+(x+z)F(x+z)+(y+z)F(y+z)\\
&-(x+y+z)F(x+y+z).
\end{aligned}}
\tag{24}
\]

Since \(\mu(pqr)=-1\),

\[
\boxed{C_F(pqr)=W_F(pqr)-\mathfrak S(N)+o(1).}
\tag{25}
\]

Equation (24) is the exact requested \(\Omega_3\) coefficient as a function of \(F\).

---

## 5. Smooth-core formula

Let

\[
m=a r,
\]

where \(m\) is squarefree and every prime factor of \(r\) exceeds \(N^{\eta_+}\). Any divisor containing a prime factor of \(r\) has logarithmic exponent bigger than \(\eta_+\), hence its \(F\)-weight is zero. Therefore

\[
\boxed{
W_F(ar)
=
\sum_{d\mid a}\mu(d)\log d\,
F\!\left(\frac{\log d}{\log N}\right).
}
\tag{26}
\]

If additionally

\[
a\le N^{\eta_-},
\tag{27}
\]

then \(F=1\) on every divisor of \(a\), so

\[
\boxed{W_F(ar)=-\Lambda(a).}
\tag{28}
\]

For squarefree \(a\):

| smooth core \(a\) | \(W_F(ar)\) | centered parity term |
|---|---:|---:|
| \(1\) | \(0\) | \(\mathfrak S(N)\mu(r)\) |
| prime \(p\) | \(-\log p\) | \(-\mathfrak S(N)\mu(r)\) |
| squarefree composite | \(0\) | \(\mathfrak S(N)\mu(a)\mu(r)\) |

The important fact is that (28) is independent of the shape of \(F\). Every divisor lying below the **minimum** cutoff is frozen at weight one.

---

## 6. An unavoidable pure-parity \(\Omega_3\) family for every F

Choose fixed \(x,y>0\) satisfying

\[
x+y<\eta_-.
\tag{29}
\]

Take

\[
p_1\asymp N^x,
\qquad
p_2\asymp N^y,
\qquad
q\asymp N^{1-x-y},
\qquad
p_1p_2q\asymp cN.
\tag{30}
\]

Because \(\eta_-<1/4\),

\[
1-x-y>1-\eta_->\frac34>\eta_+.
\tag{31}
\]

The smooth core \(a=p_1p_2\) obeys \(a\le N^{\eta_-}\). Since \(a\) is squarefree composite, (28) gives

\[
W_F(p_1p_2q)=0.
\tag{32}
\]

But \(\mu(p_1p_2q)=-1\). Hence

\[
\boxed{
C_F(p_1p_2q)
=-\mathfrak S(N)+o(1)
}
\tag{33}
\]

for **every** finite convex mixture and every compact-uniform smooth probability-measure average.

This is the exact no-go cell requested in Task 6. It is not merely a numerical bad point: the coefficient is algebraically independent of \(F\).

The factors can be restricted away from primes dividing \(N\), so nonprimitive bookkeeping cannot eliminate the family.

This is the same parity mechanism isolated in G122, but G129 upgrades it to an \(F\)-invariance statement.

---

## 7. Why the eta=1/3 endpoint is not convexly sign-safe

For a single sharp cutoff \(\eta=1/3\), every **\(N^{1/3}\)-rough** squarefree composite is a semiprime and therefore has favorable centered parity. That was the correct G121/G123 sign phase.

But this property is not preserved under convex interpolation in the sense needed here.

Let

\[
\lambda:=\sum_{j:\eta_j=1/3}\theta_j
\tag{34}
\]

be the total endpoint mass. Choose three primes in fixed multiplicative boxes just below \(N^{1/3}\), with

\[
p_1p_2p_3\asymp cN.
\tag{35}
\]

For every fixed cutoff \(\eta_j<1/3\), all three primes are above \(N^{\eta_j}\), so the physical coefficient is zero. At the exact \(1/3\) cutoff, the single primes are low but every pair product is high. Thus

\[
W_F(p_1p_2p_3)
=-\lambda\log(p_1p_2p_3)+o(\log N).
\tag{36}
\]

Therefore

\[
\boxed{
C_F(p_1p_2p_3)
=-\lambda\log(p_1p_2p_3)
-\mathfrak S(N)
+o(\log N)<0.
}
\tag{37}
\]

If \(\lambda=0\), the cell remains parity-negative at \(-\mathfrak S(N)\). If \(\lambda>0\), endpoint mass makes it derivative-negative.

So the \(1/3\) sign advantage is a statement about the support notion **rough with respect to that same cutoff**. It is not a convex sign certificate for a mixed full-centered kernel.

---

## 8. Optimization of finite mixtures

### 8.1 Fixed eta_-: hard constraints make the LP degenerate

Suppose one asks for a monotone \(F\) minimizing the worst negative coefficient among the current hostile cells. Equations (22) and (33) are constraints with no \(F\)-variable:

\[
C_F(pq)=\mathfrak S(N)-\log p+o(1),
\]

\[
C_F(p_1p_2q)=-\mathfrak S(N)+o(1).
\]

Consequently no finite-dimensional LP over \(\theta_j\) can improve either row.

In normalized derivative size,

\[
\inf_F\sup_{\rho<\eta_-}
\frac{-W_F(pq)}{\log N}
\ge \eta_-.
\tag{38}
\]

The inequality is sharp as a limit of these cells because \(\rho\) may approach \(\eta_-\) from below.

### 8.2 Varying the lower endpoint inside the clean boundary regime

G123's boundary-friendly range with no rough \(\Omega_5\) layer is

\[
\frac15\le\eta_-<\frac14.
\tag{39}
\]

If the scalar objective is only to minimize the invariant semiprime derivative floor (38), the optimum is

\[
\boxed{\eta_-=\frac15,\qquad\text{floor }=\frac15.}
\tag{40}
\]

Moving \(\eta_-\) upward toward \(1/4\) reduces the population of rough composites but increases the immutable semiprime derivative toward \((1/4)\log N\). Moving below \(1/5\) lowers that derivative but introduces a negative rough \(\Omega_5\) layer, followed by further odd layers at lower reciprocal thresholds.

Thus there is no scalar cutoff-mixture optimum which gets both advertised endpoint advantages. The parent phase diagram remains a genuine Pareto tradeoff.

### 8.3 Reproducible finite-mixture check

`outputs/G129/mixture_check.py` is a dependency-free checker. It verifies

\[
\sum_j\theta_jW_{\eta_j}(m)
=
\sum_{d\mid m}\mu(d)\log d\,F(t_d)
\]

on random squarefree cells and prints the invariant hostile coefficients.

The saved run `mixture_check.txt` found

\[
\max|W_{\rm direct}-W_F|=1.457\times10^{-16},
\]

at floating-point precision. Across pure, two-point, and random mixtures:

- the test semiprime remained exactly \(-0.19\log N\) physically;
- the parity \(\Omega_3\) cell remained exactly \(0\) physically, hence centered \(-\mathfrak S(N)\);
- a near-cubic \(\Omega_3\) cell acquired a negative physical coefficient proportional to the mass at \(\eta=1/3\).

The computation is corroboration only; (18), (24), (22), and (33) are the proofs.

---

## 9. Existing theorem interfaces do not close the invariant cells

### 9.1 Route011

Route011, after the G44/G97 repair, controls **whole** dyadic complementary-modulus blocks above the root/polylog threshold. It explicitly does not authorize re-centering an isolated factor-restricted sector.

The macroscopic semiprime obstruction (20) is a low-complement least-prime/rough-quotient configuration, not a whole high-\(k\) block. Averaging cutoffs leaves its coefficient exactly unchanged. Therefore Route011 supplies no new estimate for (22).

The pure-parity \(\Omega_3\) sector (30) is worse from the bookkeeping viewpoint: its physical coefficient is zero and the negative sign sits entirely in the full mean. Isolating that factor sector and subtracting its own mean would recreate precisely the forbidden restricted shifted-prime/Möbius correlation.

### 9.2 Route035

Route035 is a canonical \(\Omega_4\) two-dimensional upper-sieve excision. Neither (20) nor (30) is an \(\Omega_4\) cell. Convexifying the cutoff does not change the number of prime factors.

### 9.3 Route057

Route057 treats a special canonical \(\Omega_3\) quarter-quarter-half/root-core geometry. The invariant parity family (30) may be chosen with

\[
x,y\ll\eta_-,
\qquad
1-x-y\gg\frac12,
\]

far from Route057's canonical strip. G123 already audited that Route057 does not cover the complete fixed-exponent \(\Omega_3\) centered layer. Equation (33) shows smoothing does not shrink that missing layer to zero.

### 9.4 Chen/Wu / ordinary beta sieve

The semiprime family is inside \(P_2\), but the needed observable is not the positive count of \(P_2\). It carries the signed weight

\[
\mathfrak S(N)-\log p.
\tag{41}
\]

G122's source-level audit found no monotone comparison from Wu's positive double-sieve certificate to this full-centered signed coefficient. Since (41) is invariant under \(F\), smoothing cannot create such a comparison.

The parity family (30) is \(\Omega_3\), hence it is absent from a \(P_2\) certificate entirely. Standard lower beta-sieve behavior also remains unfavorable at the sign-friendly \(1/3\) endpoint; changing the divisor cutoff to a convex weight does not change the sieve level parameter into a favorable one.

### 9.5 Maynard / Wright / Assing–Blomer–Li / Runbo Li interfaces

The relevant modern beyond-root distribution theorems are formulated for specific prime-side convolution variables, factorized moduli, and residue-class hypotheses. G114/G067 already identified the obstacle: the reflected Goldbach packet has a growing residue and a rough Möbius quotient on the wrong variable side.

Replacing

\[
\mathbf 1_{d\le N^\eta}
\]

by

\[
F(\log d/\log N)
\]

only smooths a coefficient on the **complement-divisor side**. It does not alter:

- the growing Goldbach residue;
- the reflected quotient structure;
- the prime progression modulus after squarefree expansion;
- the theorem-facing factor lengths;
- the need to keep the original full mean rather than a factor-restricted recentering.

Thus no currently audited modern dispersion theorem gains a new legal interface from G129's smoothing alone.

---

## 10. What smoothing does and does not buy

There is one real structural gain:

\[
\boxed{
\text{the whole alpha-family can be encoded by a single monotone survival kernel }F.
}
\]

This can be useful for future partial summation, optimization, or comparison arguments. In particular, sharp cutoff boundary jumps can be replaced by a controlled monotone profile without changing the global centered scalar beyond arbitrary logarithmic error.

But this is **not** a cancellation theorem. The reason is visible directly in (12):

- below the minimum cutoff, \(F\equiv1\), so low-factor derivatives are frozen;
- above the maximum cutoff, \(F\equiv0\), so rough quotients are frozen;
- the full centered parity term \(\mathfrak S(N)\mu(m)\) is not diluted because \(\sum_j\theta_j=1\).

The two invariant cells exploit exactly these frozen plateaux.

Therefore the obstacle is not the sharpness of the cutoff. It is the signed arithmetic content of the surviving least-prime and parity correlations.

---

## 11. Classification

| G129 claim | verdict |
|---|---|
| Any fixed finite convex combination of admissible fixed-power cutoffs represents the same \(\mathcal E_\triangle\) up to arbitrary-log error | **proved** |
| Same statement after correctly restoring nonprimitive sectors | **proved** |
| Averaged physical coefficient is governed by the survival function \(F\) | **proved exact** |
| Full-centered squarefree bulk coefficient is (1) | **proved from G119/G120 kernel + exact averaging** |
| Exact semiprime formula (18)/(19) | **proved exact** |
| Exact \(\Omega_3\) formula (24)/(25) | **proved exact** |
| Smooth-core reduction (26), and \(W_F=-\Lambda(a)\) when \(a\le N^{\eta_-}\) | **proved exact** |
| Convex smoothing reduces the G123 macroscopic semiprime derivative | **refuted**; coefficient (22) is invariant |
| Convex smoothing eliminates all negative \(\Omega_3\)/parity cells | **refuted**; cell (33) is invariant |
| Positive mass at \(\eta=1/3\) gives a convex sign-safe interpolation | **refuted**; near-cubic cell (37) becomes more negative |
| Best derivative-only lower endpoint inside G123 clean boundary regime | **\(\eta_-=1/5\)**, but parity/rough \(\Omega_3\) remains |
| Route011/035/057 or Chen/Wu closes the invariant cells after smoothing | **no current legal interface** |
| Maynard/Wright/ABL/Runbo-type dispersion becomes applicable merely because the cutoff is smooth | **refuted as an interface claim** |
| Goldbach conjecture | **open** |

---

## Bottom line

The G119/G120 alpha-invariance has a clean and useful consequence: one may replace the sharp cutoff by a monotone survival kernel \(F\) without changing the global centered scalar, provided the averaging is performed with the full nonprimitive bookkeeping intact.

But this freedom is gauge-like rather than theorem-strengthening. Two unresolved families lie entirely on the frozen parts \(F=1\) and \(F=0\):

\[
\boxed{
C_F(pq)=\mathfrak S(N)-\log p+o(1)
}
\]

for a macroscopic one-small-factor semiprime, and

\[
\boxed{
C_F(p_1p_2q)=-\mathfrak S(N)+o(1)
}
\]

for a two-small-prime smooth core times one large rough prime.

No convex combination of cutoffs between the boundary-friendly phase below \(1/4\) and the sign-friendly endpoint \(1/3\) changes either coefficient. Consequently the current architecture still needs a genuinely new signed correlation theorem (or a new global coupling identity) for at least one of these invariant sectors. Cutoff smoothing alone cannot supply the missing cancellation.

No Lean/lake command was run. No push was performed. All G129-created project files are under `outputs/G129`.
