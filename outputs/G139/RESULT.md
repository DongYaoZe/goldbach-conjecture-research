# G139 RESULT — constructive signed Buchstab LP at `eta=1/3`

Date: 2026-08-29  
Durable child: `goldbach-g139-260829`  
Logical session: `s_f6c63fdb27cd0c5bdfdfd07c`

## Verdict

A **legal finite-state signed Buchstab linear-program architecture can be formulated** for the exact Route006 endpoint packet at

\[
\alpha=N^{1/3}.
\]

The crucial legality rule is that published Chen/Wu/Runbo/weighted-sieve inequalities are used only as inequalities between **nonnegative Buchstab state masses**. They are never multiplied pointwise by the sign-changing Route006 coefficient.

However, after inserting all source-level inequalities audited here, the resulting relaxation **does not certify**

\[
\mathcal P_{1/3}(N)>-(e^\gamma-\delta)\frac N{\log N}
\]

for any fixed `delta>0`. The first obstruction is already the Wu/Runbo-blind semiprime band

\[
m=pq\asymp N,\qquad p=N^{u+o(1)},\qquad 0<u<\kappa_1=1/11.49,
\]

whose exact bulk coefficient is

\[
\mathfrak S(N)-\log p<0.
\]

This state has coefficient zero in the Wu Lemma-2.2 certificate. Runbo Li's later numerical optimization inherits the same lower extraction threshold `kappa_1=1/11.49`; its improved distribution lemmas can estimate many nonnegative switched leaves but do not impose a lower coupling between this negative state and a derivative-sized positive state. An ordinary lower linear sieve at `z=N^(1/3)` is also powerless: even Runbo's stated maximum level

\[
\theta=19101/32000=0.59690625
\]

gives

\[
s=3\theta=1.79071875<2,\qquad f(s)=0.
\]

A second structural obstruction appears in the `a>alpha` smooth core. Its truncated Boolean coefficient `B_alpha(a)` has derivative-sized alternating signs at arbitrarily high small-prime depth. For example, in exponent notation `p_i=N^{u_i+o(1)}`:

- `(u_1,u_2)=(0.20,0.20)` gives `B_alpha/log N=-0.40`;
- `(0.12,0.12,0.12)` gives `+0.36`;
- four `0.09` factors give `-0.36`;
- five `0.08` factors give `+0.40`.

Thus the positive mass capable of paying the derivative-sized negative semiprime children is not merely the rough `P2` parent, whose coefficient is only `+mathfrak S(N)`. It must include derivative-sized positive crossing states, and current published nonnegative sieve inequalities do not couple those alternating crossing states with the negative children strongly enough before parity is discarded.

Accordingly, G139 produces a **rigorous LP formulation and a source-level infeasibility diagnosis for the current input set**, not a Goldbach proof and not a proof that every conceivable signed Buchstab LP must fail.

Goldbach remains open.

---

## 1. Exact endpoint packet

For primitive squarefree composite complement `m=N-n`, write uniquely

\[
m=ar,
\]

where every prime factor of `a` is at most `alpha` and every prime factor of `r` is strictly larger than `alpha`.

Define

\[
B_\alpha(a)=\sum_{d\mid a,\ d\le\alpha}\mu(d)\log d
\]

and keep the complete Route006 mean

\[
J_N(m)=\sum_{k\le \lceil m/\alpha\rceil-1\atop (k,N)=1}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m}.
\]

Then the exact primitive centered coefficient is

\[
C_{N,\alpha}(a,r)=B_\alpha(a)-\mu(a)\mu(r)J_N(ar).
\tag{1}
\]

In every fixed-power bulk cell used below,

\[
J_N(ar)=-\mathfrak S(N)+o(1),
\]

so

\[
\boxed{C_{N,\alpha}(a,r)=B_\alpha(a)+\mathfrak S(N)\mu(a)\mu(r)+o(1).}
\tag{2}
\]

At `alpha=N^(1/3)`, strict roughness gives

\[
\Omega(r)\le2.
\tag{3}
\]

If `Omega(r)=2`, then `r>alpha^2` and `ar<N=alpha^3`, hence

\[
a<\alpha.
\tag{4}
\]

If `a<=alpha`, all divisors of `a` lie below the cutoff and

\[
B_\alpha(a)=-\Lambda(a).
\tag{5}
\]

These statements were independently reconstructed from the Route006 formula and agree with G128.

---

## 2. Minimal signed state family that must be kept together

For an LP it is useful to distinguish the rough residual order `j=Omega(r)` and the smooth-core prime pattern.

### `j=2`: rough `P2` residual

Here automatically `a<alpha`.

\[
C=-\Lambda(a)+\mathfrak S(N)\mu(a)+o(1).
\]

The first states are

\[
\begin{array}{c|c}
a & C\\ \hline
1 & +\mathfrak S(N)+o(1)\\
p & -\log p-\mathfrak S(N)+o(1)\\
p_1p_2\le\alpha & +\mathfrak S(N)+o(1)\\
p_1p_2p_3\le\alpha & -\mathfrak S(N)+o(1).
\end{array}
\tag{6}
\]

The first row is the favorable alpha-rough semiprime parent demanded by the task. It is retained throughout.

### `j=1`: rough prime residual

For `a<=alpha`,

\[
C=-\Lambda(a)-\mathfrak S(N)\mu(a)+o(1).
\]

Thus

\[
\begin{array}{c|c}
a & C\\ \hline
p & \mathfrak S(N)-\log p+o(1)\\
p_1p_2\le\alpha & -\mathfrak S(N)+o(1)\\
p_1p_2p_3\le\alpha & +\mathfrak S(N)+o(1).
\end{array}
\tag{7}
\]

The first row contains the minimal negative semiprime survivor.

### `j=0`: no rough residual

The bulk has `a>alpha` and

\[
C=B_\alpha(a)+\mathfrak S(N)\mu(a)+o(1).
\tag{8}
\]

Both this branch and the `j=1,a>alpha` branch require the full truncated Boolean information in `B_alpha(a)`.

---

## 3. A finite, legal Buchstab LP

Fix:

1. a finite exponent mesh partitioning `(0,1/3]` into closed boxes away from endpoints;
2. a finite extraction depth `K`;
3. a finite partition of the reflected prime `n=N-m` into macroscopic intervals, so that `log n=log N+O(1)` in each bulk interval;
4. a terminal state collecting small-prime cores deeper than `K`.

A nonterminal state is indexed by

\[
s=(j,k,I_1,\ldots,I_k,\mathcal B,I_n),
\tag{9}
\]

where

- `j in {0,1,2}` is `Omega(r)`;
- `k<=K` is the number of exposed smooth-core primes;
- `u_i=log p_i/log N` lies in exponent box `I_i`;
- `mathcal B` records which subsets `J subseteq {1,...,k}` satisfy
  \[
  \sum_{i\in J}u_i\le1/3;
  \]
- `I_n` is the reflected-prime interval.

For a fixed Boolean pattern,

\[
\frac{B_\alpha(a)}{\log N}
=
\sum_{J\in\mathcal B}(-1)^{|J|}\sum_{i\in J}u_i+o(1).
\tag{10}
\]

Hence an interval-arithmetic lower coefficient `c_s^-` can be computed exactly from the endpoints of the exponent boxes and the parity `(-1)^{k+j}`. Let `X_s>=0` denote the prime-count mass in the state. After partial summation on the reflected-prime interval, the signed packet objective has the form

\[
\min_X\quad \sum_s c_s^-\,(\log N+O(1))X_s+\text{terminal contribution}.
\tag{11}
\]

### Legal constraints

Only the following operations are admitted.

**(A) Exact Buchstab identities.** For two sieve cutoffs `z_1<z_2`,

\[
S(\mathcal A,z_1)
=
S(\mathcal A,z_2)
+
\sum_{z_1\le p<z_2}S(\mathcal A_p,p).
\tag{12}
\]

After exponent meshing this becomes an exact linear equality among nonnegative state masses, up to explicitly isolated endpoint boxes.

**(B) Nonnegative upper/lower sieve inequalities.** A published theorem may be inserted as `A X<=b` or `A X>=b` only when every state entering that theorem has nonnegative arithmetic weight and all theorem hypotheses match.

**(C) Distribution estimates.** Maynard/Runbo-style distribution estimates may be used to replace a particular nonnegative state's progression sum by its explicit main plus error when its coefficient and modulus factorization satisfy the source theorem. The error is then a scalar LP slack. The estimate is not allowed to be multiplied afterward by a state-varying sign.

**(D) Positive global moments.** ABL's uniform Titchmarsh theorem can, after adding all necessary complementary sectors, give a legal positive `tau_2`-moment constraint. It does not directly give the least-prime logarithmic moment (10).

This is a genuine finite-dimensional linear optimization problem. A successful proof would exhibit a feasible dual combination of these source inequalities whose coefficient vector lies below the Route006 signed objective and whose scalar value is larger than `-(e^gamma-delta)N/log N`.

---

## 4. Why multiplying Wu's certificate is illegal, but using it as an LP constraint is legal

Wu 2008 Lemma 2.2 states

\[
4D_{1,2}(N)
\ge
3\Upsilon_1+\Upsilon_2-\Upsilon_3-\Upsilon_4+
\Upsilon_5+\Upsilon_6-2\Upsilon_7-\Upsilon_8-\Upsilon_9-\Upsilon_{10}-\Upsilon_{11}
+O(N^{1-\kappa_1}).
\tag{13}
\]

Its proof contains exact Buchstab equalities, which are safe. But in equation (2.3) Wu explicitly drops `S_4` by non-negativity, and later obtains additional one-sided comparisons before reaching (13).

Therefore:

- **illegal:** multiply (13) configurationwise by `B_alpha(a)+S(N)mu(a)mu(r)`;
- **legal:** introduce separate nonnegative variables for every `Upsilon_i` state and add (13) as one scalar linear inequality among those variables.

This distinction is the central constructive point of G139.

---

## 5. Runbo Li: strongest numerical constraints that can legally enter

Runbo Li's 2026 paper imports the Wu architecture with

\[
\kappa_1=1/11.49=0.0870322019147\ldots,
\qquad
\kappa_2=1/6.18=0.161812297735\ldots.
\tag{14}
\]

The final lower bound is

\[
D_{1,2}(N)\ge1.9728\,C(N)\frac N{(\log N)^2},
\tag{15}
\]

or, in the fourfold certificate normalization,

\[
4D_{1,2}(N)\ge7.8912\,C(N)\frac N{(\log N)^2}.
\tag{16}
\]

The source also supplies explicit nonnegative switched upper bounds, including

\[
S_{11}\le1.30656\,C(N)\frac N{(\log N)^2},
\tag{17}
\]

and the numerical bounds `3.912436`, `2.835087`, `0.193502`, `0.183611` for the neighboring displayed switched terms in equations (30), (31), (33), (34), respectively, in the same `C(N)N/log^2 N` normalization.

These are valid LP constants only for the exact nonnegative source states to which Li applies them.

They do **not** solve the signed optimization. In particular, (15) is a lower bound for the total `P2` observable. For a signed lower bound one must know whether this mass lies in the positive alpha-rough `a=1,r=P2` state or in negative nonrough semiprime states. The theorem contains no such allocation information.

Runbo's distribution section states a maximum possible Goldbach distribution level

\[
\theta_{\max}=19101/32000=0.59690625.
\tag{18}
\]

At `z=N^(1/3)`, the lower linear-sieve parameter is

\[
s=3\theta_{\max}=1.79071875<2,
\]

and therefore, exactly,

\[
\boxed{f(s)=0.}
\tag{19}
\]

So there is no ordinary positive lower-sieve constraint at the endpoint that could force mass into a favorable alpha-rough leaf.

---

## 6. The first free negative LP direction

Take a compact interval

\[
0<u_0<u<u_1<\kappa_1
\tag{20}
\]

and the macroscopic primitive semiprime state

\[
m=pq\asymp N,
\qquad
p=N^{u+o(1)},
\qquad
q=N^{1-u+o(1)}.
\tag{21}
\]

It has `a=p`, `r=q`, so

\[
C_{N,\alpha}(p,q)
=
\mathfrak S(N)-\log p+o(1)
\le-(u_0+o(1))\log N.
\tag{22}
\]

Direct inspection of every `Upsilon_i` range in Wu Lemma 2.2 shows that its configuration coefficient is zero when `u<kappa_1`:

- the base sifted terms are killed by the factor `p<N^kappa_1`;
- all extracted-prime correction ranges start at `N^kappa_1`;
- the four-prime terms do not apply to a semiprime.

Runbo keeps the same first extraction threshold. His later distribution theorems improve the estimates for states that have been exposed in the Chen decomposition, but they do not supply a signed lower coupling for (21).

Let `X_B` be the count of one such compact blind state. A standard positive sieve estimate has natural scale

\[
X_B\ll C(N)\frac N{(\log N)^2}
\tag{23}
\]

with a state-dependent constant; a trivial upper bound is much weaker. Restoring the reflected `Lambda` and (22) means that an `O(1)` normalized allowance for `X_B` produces an `O(C(N)N)` negative allowance in the signed LP.

On the normalized `C(N)N` scale, if the only information is

\[
0\le x_B\le U_B
\]

and no lower coupling to a derivative-sized positive state, then the LP contribution has infimum

\[
-u_0U_B+o(1).
\tag{24}
\]

The Route010 target divided by `C(N)N` is only

\[
O\!\left(\frac1{C(N)\log N}\right).
\tag{25}
\]

Thus an isolated upper bound would have to force

\[
U_B=O\!\left(\frac1{C(N)\log N}\right),
\tag{26}
\]

or else a new positive cross-state coupling must pay for the negative direction. No audited published inequality gives either (26) or that coupling.

This is a statement about the **strength of the legal LP relaxation**, not a theorem that the actual blind-band arithmetic mass attains its positive-sieve upper bound.

---

## 7. Why the rough positive `P2` parent is not enough

The favorable rough parent `a=1,r=P2` has centered coefficient only

\[
+\mathfrak S(N)+o(1).
\tag{27}
\]

A Chen-sized count of order `C(N)N/log^2 N`, after restoring the reflected `Lambda`, contributes only on the scale

\[
C(N)\mathfrak S(N)\frac N{\log N}.
\tag{28}
\]

By contrast, a fixed-power negative child `a=p,r=P1` or `a=p,r=P2` has coefficient `-log p+O(S(N))`, hence a count on the same `C(N)N/log^2 N` scale contributes on the scale

\[
C(N)N.
\tag{29}
\]

Therefore the rough parent is smaller by a full logarithmic factor (up to the slowly growing singular factor). The task's instruction to retain it is mathematically correct, but retaining it does not by itself produce enough budget.

The only plausible `N`-scale positive compensation inside this state coordinate comes from derivative-sized **positive crossing states** in `B_alpha(a)`.

---

## 8. Boolean crossing states alternate at derivative scale

Suppose `a=p_1\cdots p_k` with

\[
p_i=N^{u_i+o(1)},\qquad 0<u_i\le1/3.
\]

Then

\[
\frac{B_\alpha(a)}{\log N}
=
\sum_{\emptyset\ne J\subseteq[k]\atop \sum_{i\in J}u_i\le1/3}
(-1)^{|J|}\sum_{i\in J}u_i+o(1).
\tag{30}
\]

If the full product just crosses `alpha` while every proper subset remains below it, the complete Möbius-log divisor identity gives

\[
B_\alpha(a)=-\mu(a)\log a.
\tag{31}
\]

Hence the first crossing layers alternate:

- two-factor crossing: derivative-negative;
- three-factor crossing: derivative-positive;
- four-factor crossing: derivative-negative;
- five-factor crossing: derivative-positive;
- and so on.

The task-local exact combinatorial probe gives:

```text
u=(0.20,0.20)                    B/logN=-0.400000
u=(0.12,0.12,0.12)               B/logN=+0.360000
u=(0.09,0.09,0.09,0.09)          B/logN=-0.360000
u=(0.08,0.08,0.08,0.08,0.08)     B/logN=+0.400000
```

Thus truncating the Buchstab tree after one or two small primes and treating the rest by an unsigned terminal majorant is not merely quantitatively weak; it deletes the exact derivative-sized sign source that could in principle cancel the semiprime deficit.

A complete finite LP must either keep enough Boolean patterns explicitly or attach a new signed theorem to its terminal remainder.

---

## 9. Matomaki--Zuniga Alterman: useful switching, wrong parity observable

Matomaki--Zuniga Alterman's weighted-sieve framework begins with nonnegative sieve data and weights

\[
W(n)=1-\sum_{p\mid n}w_p,
\qquad 0\le w_p\le1.
\]

In the bad term they explicitly replace `W` by

\[
W^+(n)=\max(W(n),0)
\]

and then by

\[
|\mu(n)|W^+(n)
\]

before switching on the smallest prime factor.

Their Theorem 3.2 shows that level `0.267` in both original and switched problems suffices for a `(p,P3)` conclusion under their assumptions. This is an important nonnegative constraint, but its very construction has erased the Möbius parity needed by (2).

Consequently it can be inserted into G139 only as an upper/lower bound on the corresponding **unsigned terminal state**. It does not constrain the difference between even- and odd-smooth-core states.

---

## 10. Maynard distribution inputs: discrepancy improvements, not a signed state coupling

Maynard's *Primes in arithmetic progressions to large moduli III: Uniform residue classes* supplies highly uniform residue-class estimates for suitably factorized moduli around the square-root level.

Relevant source facts include:

- Theorem 1.1: complete residue-class uniformity for `q=q_1q_2` with a factor near the `x^(1/10)` scale, but only a weak `O(delta)`-type gain;
- Theorem 1.2: good arbitrary-log saving for three-factor moduli with a restricted compatibility condition on part of the residue;
- Proposition 5.1: a Type-II estimate with arbitrary divisor-bounded coefficients and one Siegel--Walfisz coefficient in its stated `Q,R,N,M` range;
- Proposition 5.4: one arbitrary small factor and three smooth displayed factors.

These results are genuinely useful for evaluating some refined nonnegative Buchstab leaves before sign loss. They do not provide an inequality that relates a negative complement factorization state to a positive crossing state.

Maynard's earlier fixed-residue / well-factorable results cannot simply be substituted with residue `N`: the source explicitly fixes the residue `a` as a fixed positive integer. The uniform-residue paper is the legally relevant version when the Goldbach target residue varies.

Thus Maynard improves entries of the LP constraint matrix but does not remove the blind direction or the Boolean parity terminal.

---

## 11. Assing--Blomer--Li: a legal positive moment, but not the needed moment

Assing--Blomer--Li's *Uniform Titchmarsh divisor problems* proves, uniformly in long shifts, an asymptotic with arbitrary logarithmic error for sums of the form

\[
\sum\Lambda(n)\tau(\sigma n+f).
\]

In particular it covers the dual Titchmarsh geometry with `N-n` and a growing shift.

This can be viewed as a legal global linear constraint on a positive divisor moment. For squarefree complements, `tau(m)=2^{Omega(m)}`.

But the Route006 objective depends on

\[
B_\alpha(a)+\mathfrak S(N)\mu(a)\mu(r),
\]

and, in the minimal negative state, on the least-prime logarithm `log p`. The `tau_2` moment neither detects the alpha-boundary Boolean complex nor the least-prime logarithmic moment. Moreover the theorem includes prime, nonsquarefree and all other complement sectors, so it is not a closed constraint on the G139 packet without enlarging the LP.

Therefore ABL is a valid auxiliary positive-moment constraint, not a signed closure theorem.

---

## 12. Numerical source constants and heuristic calibration

Task-local `signed_lp_probe.py` records the exact/source-level values

```text
kappa1 = 1/11.49                 = 0.087032201914708
kappa2 = 1/6.18                  = 0.161812297734628
Runbo theta max = 19101/32000    = 0.596906250000000
s at z=N^(1/3)                   = 1.790718750000000
lower linear sieve f(s)          = 0
Runbo D_1,2 constant             = 1.9728
Runbo fourfold certificate       = 7.8912
Route010 reserve constant e^gamma= 1.781072417991...
MZA equal-level threshold        = 0.267
```

The same script prints two **heuristic-only** semiprime derivative-density calibrations inherited and independently recomputed from the configuration integral:

\[
2\log\frac1{1-\kappa_1}=0.182109338905\ldots,
\]

for the entire Wu-blind exponent interval, and

\[
2\log\frac32=0.810930216216\ldots
\]

for `0<u<1/3`.

These two numbers are not used as rigorous constraints or conclusions.

---

## 13. Dual interpretation: what a successful certificate would have to contain

The finite LP has schematic form

\[
\min\ c^T X
\quad\text{subject to}\quad
A_{\rm Buchstab}X=b,
\quad
A_{\rm sieve}X\le u,
\quad
A_{\rm lower}X\ge \ell,
\quad X\ge0.
\tag{32}
\]

A proof from current technology would amount to a dual vector combining exact Buchstab identities and published one-sided inequalities so that the resulting coefficient on every state is no larger than the Route006 signed coefficient, while the dual scalar exceeds the Route010 threshold.

The audit identifies two missing dual coefficients.

1. **Blind semiprime coefficient.** No published Chen/Wu/Runbo state inequality assigns a compensating positive coefficient to `0<u<1/11.49` with the true weight `log p-S(N)`.
2. **Boolean terminal parity coefficient.** Current switching replaces the deep smooth-core terminal by nonnegative/absolute-squarefree data, while the exact `B_alpha` coefficient alternates with derivative size across crossing depth.

Because these directions remain free at the natural sieve scale, no dual certificate with `N/log N` scalar value can be assembled from the audited inequalities.

This is the precise sense in which the current signed Buchstab LP is **constructible but not closable**.

---

## 14. Weakest genuinely new LP input exposed by G139

A useful new theorem should not be another scalar improvement of `D_{1,2}`. It must add a cross-state constraint before signs are discarded.

One sufficient form is a family of signed Buchstab inequalities which, for each finite exponent partition, bounds the negative derivative leaves by the derivative-positive crossing leaves plus an `O(N/log N)` remainder, schematically

\[
\sum_{s\in\mathcal N} |c_s|X_s
\le
\sum_{s\in\mathcal P} c_sX_s
+
(e^\gamma-\delta)\frac N{\log N},
\tag{33}
\]

where `mathcal N` includes in particular

- `a=p,r=P1`;
- `a=p,r=P2`;
- even-depth derivative-negative `a>alpha` crossings,

and `mathcal P` includes

- the rough `a=1,r=P2` state;
- odd-depth derivative-positive `a>alpha` crossings;
- any other positive Route006 states retained by exact Buchstab identities.

The coefficient vector in (33) must be the actual Route006 coefficient, or a rigorous statewise lower/upper envelope for it. A theorem with `|mu|`, a theorem only for total `P2`, or a theorem that upper-bounds each negative state separately at natural sieve scale does not suffice.

Equivalently, the Route070 pre-Cauchy additive-product theorem would supply precisely the kind of signed coupling absent from the LP matrix; the two formulations are compatible rather than competing.

---

## 15. Classification

- exact endpoint decomposition `m=ar`, `Omega(r)<=2`: **proved / rechecked**;
- exact centered coefficient with full `J_N`: **proved / rechecked**;
- finite exponent-box/Boolean-state LP formulation: **proved construction**;
- use of exact Buchstab identities as signed-safe equalities: **legal**;
- use of Wu/Runbo final inequalities as nonnegative state constraints: **legal**;
- multiplication of those inequalities by the Route006 sign-changing coefficient: **illegal**;
- Runbo endpoint lower linear-sieve function: **exactly zero** (`s=1.79071875<2`);
- rough positive `P2` state: **retained**;
- Wu/Runbo blind negative semiprime state below `1/11.49`: **proved configuration-level gap**;
- derivative-scale alternation of `a>alpha` Boolean crossings: **proved algebraically**;
- MZA switching as a parity-preserving constraint: **refuted by `W^+` and `|mu|` in the source**;
- Maynard/ABL as direct signed closure theorems: **not supported by their hypotheses/observables**;
- current-source LP certificate beating the Route010 `e^gamma` reserve: **not obtained; legal relaxation is too weak by an N-vs-N/logN scale**;
- impossibility of every future signed Buchstab LP: **not claimed**;
- Goldbach conjecture: **open**.
