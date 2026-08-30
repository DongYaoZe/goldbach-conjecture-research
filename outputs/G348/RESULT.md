# G348 RESULT — hostile duplicate of Route138 pre-Poisson Maynard factorable-H5 polygon

Date: 2026-08-30
Status: **HOSTILE AUDIT PASSES THE REDUCED FACTORABLE DISCREPANCY LEMMA, WITH STRICT SCOPE GUARDRAILS.** Goldbach remains **OPEN**.

## Verdict

I did **not** find a falsification of the proposed Route138 Maynard attachment on the reduced factorable modulus anatomy. Recomputing the theorem directly from Maynard's primary source gives the same factorable discrepancy polygon, with one important precision: the literal theorem always retains Maynard's fixed positive `epsilon` margin.

For a central/macroscopic Route125 log-lift box
\[
\mathcal S=-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\,\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu,
\tag{G348.1}
\]
restrict to a **reduced** modulus anatomy
\[
(a,N)=1
\tag{G348.2}
\]
and to moduli for which one deterministic admissible factorization
\[
a=q_1q_2,
\qquad q_1\asymp N^\rho,
\qquad q_2\asymp N^{\alpha-\rho}
\tag{G348.3}
\]
has been selected. Here
\[
A=N^\alpha,\qquad M=N^\beta,
\qquad F=N^{1-\beta}
\tag{G348.4}
\]
up to polylogarithmic perturbations from the macroscopic additive-share localization.

Then Maynard's Zhang-type Type-II theorem applies to the **centered product-progression discrepancy** after a legal tensor separation of the smooth quotient/logarithmic weight. For the same fixed small `epsilon>0` appearing in Maynard's source, the exact projected region is
\[
\boxed{22\alpha+5\beta<14-15\epsilon,}
\tag{G348.5}
\]
\[
\boxed{12\alpha-5\beta<4-15\epsilon.}
\tag{G348.6}
\]
At `alpha=1/2`, this is literally
\[
\boxed{
\frac25+3\epsilon<\beta<\frac35-3\epsilon.
}
\tag{G348.7}
\]
Thus the Maynard factorable discrepancy really does cross the hostile-certified Route125 Bettin--Chandee wall `beta=10/19`; in epsilon-free open-limit shorthand the new factorable discrepancy corridor is
\[
\boxed{
\frac{10}{19}<\beta<\frac35
\qquad (\alpha=1/2),
}
\tag{G348.8}
\]
but (G348.8) must never replace the literal fixed-epsilon statement (G348.7) in a source-facing proof.

A clean exact witness is
\[
\boxed{
\alpha=\frac12,\qquad
\beta=\frac{11}{20},\qquad
\rho=\frac{13}{30}.
}
\tag{G348.9}
\]
It lies beyond `10/19` and satisfies all three source inequalities whenever `epsilon<1/60`.

This is **not** a complete Route125 exterior-box deletion. The theorem controls only the reduced, selected-factorable anatomy's centered discrepancy. The principal term is retained, the reduced nonfactorable complement is not controlled, and nonreduced `(a,N)>1` layers are not included in this G348 lemma.

---

## 1. Primary theorem ledger

External theorem actually used:

**James Maynard, _Primes in arithmetic progressions to large moduli III: Uniform residue classes_.**

Primary source independently read from
`literature/maynard_2006.08250_source.tar`, member `Uniform.tex`.
The current published record is _Memoirs of the American Mathematical Society_ 306 (2025), no. 1544, DOI `10.1090/memo/1544`.

Exact result:

- **Proposition 5.3**, “Type II estimate near `x^{1/2}`”; source label `prpstn:Zhang`;
- Section 5, “Main Propositions”;
- accepted-manuscript pagination: **p. 9**;
- Siegel--Walfisz definition: equation `(4.1)` in Section 4.

The proposition states, with one fixed small source parameter `epsilon`, that if
\[
Q_1Q_2=x^{1/2+\delta},
\qquad N_1M_1\asymp x,
\tag{G348.10}
\]
(the symbols `N_1,M_1` here avoid collision with the fixed Goldbach target `N`) and
\[
Q_1^7Q_2^{12}<x^{4-10\epsilon},
\tag{G348.11}
\]
\[
x^{2\delta+\epsilon}Q_1<N_1<\frac{x^{1-\epsilon}}{Q_1},
\tag{G348.12}
\]
then for arbitrary complex divisor-bounded coefficient sequences `alpha_n,beta_m`, with `alpha_n` satisfying Maynard's Siegel--Walfisz condition,
\[
\begin{aligned}
&\sum_{q_1\sim Q_1}\sup_{(b,q_1)=1}
\sum_{q_2\sim Q_2}
\sup_{\substack{(r,q_1q_2)=1\\r\equiv b\pmod{q_1}}}
\left|
\sum_{n\sim N_1}\alpha_n
\sum_{m\sim M_1}\beta_m
\left(
1_{nm\equiv r\,(q_1q_2)}
-\frac{1_{(nm,q_1q_2)=1}}{\phi(q_1q_2)}
\right)
\right|\\
&\hspace{8em}\ll_A \frac{x}{(\log x)^A}.
\end{aligned}
\tag{G348.13}
\]

Hypothesis audit:

1. **Coefficient hypotheses.** Only one coefficient needs Siegel--Walfisz; the other may be an arbitrary divisor-bounded complex sequence.
2. **Primitive/nonprimitive residue.** The displayed supremum is over primitive residues. G348 therefore applies it only on `(a,N)=1`.
3. **Averaging variable.** The theorem averages the complete ordered `q_1,q_2` family. It does **not** average the Goldbach target.
4. **Fixed-target uniformity.** The nested residue suprema are strong enough to take the residue to be the one fixed integer `N` separately for every modulus.
5. **No assumption `delta>0`.** Immediately after Proposition 5.1, Maynard explicitly notes that these propositions do not require `delta>0`. Thus `alpha=1/2`, corresponding to `delta=0` up to logarithmic perturbation, is legal.
6. **No well-factorable modulus weight is being imported.** G348 uses Proposition 5.3 exactly as an `L^1` sum over an ordered factor family.

No theorem from Dong--Robles--Zeindler arXiv:2601.00292 is used; the task explicitly forbids that withdrawn input.

---

## 2. The `kappa=mu*mu` coefficient does not break Maynard

The log lift places
\[
\kappa(m)=(\mu*\mu)(m)
\tag{G348.14}
\]
in one product variable. Factorwise,
\[
\kappa(p)=-2,\qquad
\kappa(p^2)=1,\qquad
\kappa(p^j)=0\quad(j\ge3),
\tag{G348.15}
\]
so
\[
\boxed{|\kappa(m)|\le \tau(m).}
\tag{G348.16}
\]
This is precisely legal in Maynard's arbitrary divisor-bounded slot. No multiplicative splitting such as `kappa(gm_0)=kappa(g)kappa(m_0)` is used or needed.

The sign of `kappa` remains inside Maynard's signed Type-II sum until the cited theorem itself takes the absolute value of the full discrepancy. Thus there is no G348 Cauchy-first or coefficient-blind positive replacement.

---

## 3. Fixed residue and nonprimitive-residue audit

On the reduced anatomy `(a,N)=1`, put `a=q_1q_2`. The product equation gives
\[
mf\equiv N\pmod{q_1q_2}.
\tag{G348.17}
\]
For Maynard's outer supremum choose
\[
b_1\equiv N\pmod{q_1}.
\tag{G348.18}
\]
Then `(b_1,q_1)=1`. For each `q_2`, choose the inner residue
\[
r\equiv N\pmod{q_1q_2}.
\tag{G348.19}
\]
It is primitive and automatically satisfies `r=b_1 (mod q_1)`. Hence the exact fixed Goldbach residue is contained in Maynard's theorem-facing family with no average over `N`.

If `(a,N)>1`, this mapping is no longer legal because the residue in (G348.17) is nonprimitive. G348 therefore does **not** silently extend Proposition 5.3 to those layers.

---

## 4. The coupled quotient weight is legally separable

A genuine hostile point is that, before Poisson, the `b` variable is not free:
\[
b=\frac{N-mf}{a}.
\tag{G348.20}
\]
Thus a smooth dyadic block contains a coefficient of the schematic form
\[
H(a,m,f)=
W_A(a/A)W_M(m/M)W_F(f/F)
W_B\!\left(\frac{N-mf}{aB}\right)
\frac{\log((N-mf)/a)\log f}{\log(mf)}.
\tag{G348.21}
\]
This cannot simply be declared to be an `m`-coefficient times an `f`-coefficient.

Nevertheless it is separable at only polylogarithmic cost in the central/macroscopic Route125 geometry. Both additive shares satisfy
\[
ab,mf\gg N(\log N)^{-C_0},
\tag{G348.22}
\]
so on the support of the fixed smooth cutoffs the normalized function
\[
(x,u,v)\mapsto H(Ax,Mu,Fv)
\tag{G348.23}
\]
is smooth on a fixed compact box, and every fixed-order derivative is at most a fixed power of `log N`. In particular the possible factors `(N-MFuv)^{-1}` produced by differentiation cost only the polylogarithm allowed by (G348.22).

Extend (G348.23) smoothly to a fixed three-torus and expand it in a three-dimensional Fourier series. Repeated integration by parts gives rapid decay of the Fourier coefficients. For every required final log power, truncating each frequency at `(log N)^D` gives
\[
H(a,m,f)
=
\sum_{j\le (\log N)^{C_1}}
c_j(a)u_j(m)v_j(f)
+O((\log N)^{-J})
\tag{G348.24}
\]
uniformly on the box, where:

- `|c_j(a)|,|u_j(m)|,|v_j(f)|` are at most polylogarithmic before harmless normalization;
- each `v_j(f)` has polylogarithmic total variation on `f\asymp F`;
- the number and total coefficient mass of the separated terms are fixed powers of `log N`.

The remainder is harmless under absolute values. Indeed, writing `y=mf`,
\[
\sum_{m\mid y}|\kappa(m)|\le \sum_{m\mid y}\tau(m)=\tau_3(y),
\tag{G348.25}
\]
and the number of possible `a` on `ab=N-y` is at most `tau(N-y)`. Hence fixed divisor-moment bounds and Cauchy give
\[
\sum_{ab+mf=N}|\kappa(m)|(\log N)^{O(1)}
\ll N(\log N)^{O(1)}.
\tag{G348.26}
\]
Choosing `J` large makes the total separation remainder arbitrary-log negligible.

This proves that the quotient cutoff, `log b`, `log f`, and `1/log(mf)` do not create a modulus-dependent theorem-facing `f` sequence.

---

## 5. Smooth separated `f` coefficients satisfy Maynard's SW condition

After normalizing harmless powers of `log N`, a separated `f` factor has the form of a smooth coefficient `v(f)` supported on `f\asymp F`, with
\[
\|v\|_\infty+\operatorname{Var}(v)\ll (\log N)^{C_2}.
\tag{G348.27}
\]
For Maynard's condition, fix `d,q>=1` and `(r,q)=1`. Open only `(f,d)=1`:
\[
1_{(f,d)=1}=\sum_{e\mid d,\ e\mid f}\mu(e).
\tag{G348.28}
\]
For a given `e|d`, the congruences `f=r (mod q)` and `e|f` are incompatible when `(e,q)>1`; otherwise CRT puts `f` in one class modulo `eq`. Smooth AP counting gives one common main term plus
\[
O((\log N)^{C_2})
\tag{G348.29}
\]
for each `e`. Therefore every primitive residue class modulo `q` has the same main term and error
\[
O(\tau(d)(\log N)^{C_2}).
\tag{G348.30}
\]
Averaging the same statement over the `phi(q)` primitive residue classes gives exactly Maynard's comparison term
\[
\frac1{\phi(q)}\sum_{(f,dq)=1}v(f).
\tag{G348.31}
\]
Thus the discrepancy in Maynard's SW definition is
\[
O(\tau(d)(\log N)^{C_2}).
\tag{G348.32}
\]
In the Route138 region `F=N^{1-\beta+o(1)}` has a fixed positive power length (at `alpha=1/2`, in fact `F>N^{2/5+o(1)}`), so for every fixed `A_0`,
\[
O(\tau(d)(\log N)^{C_2})
\ll_{A_0}
\frac{F\tau(d)^{O(1)}}{(\log F)^{A_0}}.
\tag{G348.33}
\]
Hence the separated smooth `f` sequence is a valid Siegel--Walfisz factor. The other coefficient `kappa(m)u_j(m)` remains arbitrary divisor-bounded, as allowed by Proposition 5.3.

---

## 6. Exact exponent recomputation

Take the Maynard product scale
\[
x\asymp MF\asymp N
\tag{G348.34}
\]
up to fixed powers of `log N`. Fixed margins absorb this logarithmic change of scale. Write
\[
Q_1=x^{\rho+o(1)},
\qquad Q_2=x^{\alpha-\rho+o(1)},
\qquad \delta=\alpha-\frac12+o(1),
\tag{G348.35}
\]
and place the smooth SW factor in Maynard's `N_1` variable:
\[
N_1=F=x^{\gamma+o(1)},
\qquad \gamma=1-\beta.
\tag{G348.36}
\]

The determinant/factor condition (G348.11) is
\[
7\rho+12(\alpha-\rho)<4-10\epsilon,
\]
i.e.
\[
\boxed{12\alpha-5\rho<4-10\epsilon.}
\tag{G348.37}
\]
The lower and upper length conditions (G348.12) are
\[
\boxed{\rho+2\alpha-1+\epsilon<\gamma,}
\tag{G348.38}
\]
\[
\boxed{\gamma<1-\rho-\epsilon.}
\tag{G348.39}
\]
Thus an admissible factor exponent must satisfy
\[
\frac{12\alpha-4+10\epsilon}{5}
<\rho<
\min\!\left(
\gamma-2\alpha+1-\epsilon,
1-\gamma-\epsilon
\right).
\tag{G348.40}
\]
Eliminating `rho` gives exactly
\[
22\alpha-5\gamma<9-15\epsilon,
\tag{G348.41}
\]
\[
12\alpha+5\gamma<9-15\epsilon.
\tag{G348.42}
\]
Substituting `gamma=1-beta` yields (G348.5)--(G348.6).

For the post-Route111 regime `alpha>=1/2`, the two inequalities already force `alpha<(9-15epsilon)/17`, so the additional geometric requirement `rho<alpha` is automatic once (G348.40) is nonempty. At `alpha=1/2`, (G348.40) becomes
\[
\frac25+2\epsilon<\rho<
\min(1-\beta-\epsilon,\beta-\epsilon),
\tag{G348.43}
\]
and its projection is precisely (G348.7).

### Exact exterior witness

For
\[
\alpha=\frac12,\quad
\beta=\frac{11}{20},\quad
\gamma=\frac9{20},\quad
\rho=\frac{13}{30},
\tag{G348.44}
\]
we have
\[
\frac{11}{20}>\frac{10}{19}.
\tag{G348.45}
\]
Moreover the source inequalities have positive rational margin for every `epsilon<1/60`. This is checked exactly by `route138_hostile_check.py`.

---

## 7. `q_1/q_2` ordering and factor-family count

Maynard Proposition 5.3 is asymmetric in the two modulus factors. In G348, `rho` is the exponent of **Maynard's outer `q_1`**, exactly as used in (G348.37)--(G348.39). At `alpha=1/2` and in the large-`M` exterior, `q_1` is the larger factor and `q_2` the small complement. There is no source hypothesis requiring `Q_1<=Q_2`, so this ordering is legal.

Swapping the labels may produce additional coverage but is not required to justify (G348.5)--(G348.8).

The factor-family ledger is also legal, with one mandatory guardrail:

1. because `mu(a)\ne0` implies `a` is squarefree, an admissible factorization `a=q_1q_2` has coprime factors;
2. choose **one deterministic admissible factorization per modulus** in the anatomy, for example the least admissible divisor in the chosen dyadic window;
3. after this selection, the anatomy is a subset of Maynard's existing double `L^1` sum over `q_1,q_2`, so there is no polynomial family restoration; the outside factor `mu(a)c_j(a)` is handled only **after** the signed `m,f` discrepancy is formed, by `|mu(a)c_j(a)|<= (log N)^{O(1)}` and Maynard's `L^1` modulus sum;
4. the finitely/polylogarithmically many dyadic and tensor-separation cells are absorbed by requesting a larger arbitrary log power from (G348.13).

It would **not** be legitimate to sum all admissible factorizations and then dismiss the multiplicity merely as `tau(a)=N^{o(1)}`: a generic subpower loss is not automatically absorbable by an arbitrary fixed log saving. The deterministic one-factorization convention is therefore part of the theorem statement, not cosmetic bookkeeping. Route138 already uses this convention and survives this attack.

---

## 8. Exact principal-term guardrail

For a separated tensor cell and reduced modulus `a`, write
\[
D_a=
\sum_{m,f}\beta_m\alpha_f
\left(
1_{mf\equiv N\,(a)}-
\frac{1_{(mf,a)=1}}{\phi(a)}
\right),
\tag{G348.46}
\]
\[
P_a=
\frac1{\phi(a)}
\sum_{(mf,a)=1}\beta_m\alpha_f.
\tag{G348.47}
\]
Then identically
\[
\sum_{mf\equiv N\,(a)}\beta_m\alpha_f=D_a+P_a.
\tag{G348.48}
\]
Maynard estimates the complete factor-family `L^1` sum of `D_a`; it says nothing that makes `P_a` disappear. The task-local checker verifies (G348.48) on an exact finite sample.

This is the decisive scope point. Route135's zero-mode theorem is hostile-certified for the **complete Route125 smooth box after full anatomy/gcd recombination**. It is not a license to delete `P_a` on the factorable anatomy alone. G348 therefore retains every factorable principal term.

---

## 9. What remains before a complete Route125 exterior box can be deleted

Assume a fixed-margin exterior box at `alpha=1/2` with
\[
10/19<\beta<3/5-3\epsilon.
\tag{G348.49}
\]
G348 certifies only one ingredient: the centered discrepancy for the reduced selected-factorable `a` anatomy is arbitrary-log small.

A **complete** exterior-box deletion still requires all of the following.

### (R1) Reduced nonfactorable discrepancy

For squarefree `a` with `(a,N)=1` but with no divisor in the Maynard window (G348.40), prove an aggregate bound for the corresponding centered product-progression discrepancy. Prime and prime-like moduli are explicit structural examples outside the selected factorable anatomy. No sparsity assertion is available merely from Route138.

### (R2) Nonreduced gcd layers

For `(a,N)>1`, first perform an exact gcd/solvability decomposition and obtain a primitive reduced congruence before invoking any distribution theorem. The resulting `kappa` coefficient must remain intact. One may not pay an uncontrolled `tau((a,N))=N^{o(1)}` family multiplicity and call it logarithmic. G348 does not certify these layers.

### (R3) Factorization transition collars and a disjoint anatomy partition

Create a disjoint partition of the squarefree moduli so that every factorable modulus is represented once, every nonfactorable modulus is assigned to the complement, and dyadic boundary/collar cells are accounted for with fixed positive theorem margins. The deterministic selection in Section 7 handles multiplicity inside the factorable class but does not by itself control the complement.

### (R4) Global principal-term recombination

After **all** modulus anatomies have their discrepancies controlled, sum the retained principal terms (G348.47) over the complete `a` family and prove the exact/acceptable comparison to the complete Route125 Poisson zero/principal object. Only at that point may the hostile-certified Route135 zero-mode deletion be invoked. No partial-anatomy principal term may be deleted sectorwise.

### (R5) Boundaries

The equalities in Maynard's source constraints and the upper line `beta=3/5` have no arbitrary-log margin from Proposition 5.3. They require a separate theorem or a collar argument. Likewise the Bettin--Chandee boundary `beta=10/19` itself is not supplied by either strict theorem.

Thus the first unsolved issue after G348 is **anatomy completion plus global principal recombination**, not further optimization of the factorable Maynard polygon.

---

## 10. Reusable statement

### G348 reduced factorable log-lift discrepancy lemma

Let `N` be a fixed sufficiently large even integer. Consider a central/macroscopic smooth Route125 log-lift box (G348.1), with `A=N^alpha`, `M=N^beta`, `F=N^(1-beta)` up to powers of `log N`, and `alpha>=1/2`. Restrict to the squarefree reduced anatomy `(a,N)=1` for which one deterministic factorization `a=q_1q_2` is selected in a dyadic scale satisfying (G348.40). Then, after a polylog-size smooth tensor separation of the quotient/logarithmic amplitude, Maynard Proposition 5.3 applies with the smooth `f` factor in the Siegel--Walfisz slot and `kappa(m)` in the arbitrary divisor-bounded slot. For every fixed `A_0`, the aggregate centered discrepancy is
\[
\boxed{O_{A_0}(N(\log N)^{-A_0})}
\tag{G348.50}
\]
provided the literal fixed-epsilon inequalities (G348.5)--(G348.6) hold with positive margin.

At `alpha=1/2`, this includes every fixed cell in
\[
\frac25+3\epsilon<\beta<\frac35-3\epsilon,
\tag{G348.51}
\]
and in particular contains a nonempty range beyond the Route125 BC wall `beta=10/19`.

The lemma makes **no estimate of the retained principal term**, no claim about the nonfactorable reduced complement, and no claim about nonreduced `(a,N)>1` layers.

---

## Classification

| Hostile target | G348 verdict |
|---|---|
| `kappa=mu*mu` violates Maynard coefficient hypotheses | **refuted**; `|kappa|<=tau` and it occupies the arbitrary slot |
| smooth `f` cannot be the SW factor | **refuted** after tensor separation; elementary AP counting proves SW |
| `b=(N-mf)/a` makes the theorem-facing coefficient modulus-dependent | **refuted** for central/macroscopic smooth boxes by direct 3-variable Fourier tensor separation |
| `1/log(mf)` coupling is fatal | **refuted**; it is part of the same smooth separated amplitude and its remainder is arbitrary-log small |
| fixed adversarial `N` has the wrong averaging quantifier | **refuted** on `(a,N)=1`; Maynard's nested residue suprema contain the fixed residue pointwise |
| q1/q2 ordering in Route138 is reversed | **refuted**; `rho` is correctly Maynard's outer `q_1` exponent |
| epsilon-free polygon is literally the theorem | **false**; the exact theorem has `-15 epsilon` margins |
| multiple admissible factorizations are automatically harmless | **false unless one deterministic factorization is selected** |
| Maynard deletes the factorable principal term | **false**; only the centered discrepancy is bounded |
| reduced nonfactorable anatomy is covered | **no** |
| nonreduced `(a,N)>1` anatomy is covered by this lemma | **no** |
| factorable discrepancy genuinely crosses `beta=10/19` at `alpha=1/2` | **yes, with fixed source margins** |
| complete Route125 exterior box is deleted | **no** |
| Goldbach conjecture | **OPEN** |

## Goldbach

**OPEN.** G348 hostile-checks a partial factorable discrepancy theorem. It does not prove a complete Route125 exterior-box bound and does not prove Goldbach.
