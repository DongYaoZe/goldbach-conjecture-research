# G360 RESULT — Route142 does delete the Route138 selected reduced factorable principal term

Date: 2026-08-30  
Durable child: `goldbach-g360-260830`  
Logical session: `s_49dcebe7c4132f17cebd29e7`

## Verdict

**HOSTILE INTEGRATION PASSES, with two precision guardrails.**

For every fixed-margin central/macroscopic Route125 log-lift box in the literal Route138 Maynard polygon, and for any **deterministically selected reduced factorable squarefree modulus anatomy**, the Route138 centered discrepancy and the Route142 arithmetic principal term are both arbitrary-logarithmically small. Consequently the **entire selected anatomy is deletable**:

\[
\boxed{
\mathcal S^{\rm red}_{\rm sel}
\ll_J N(\log N)^{-J}
\qquad\text{for every fixed }J.
}
\tag{G360.1}
\]

This conclusion is obtained **without** applying the complete Route135/G323 Poisson zero mode sectorwise. The selected principal term is estimated directly, before Poisson, by factorizing it after a legal smooth tensor separation and using the long Möbius cancellation already proved in G323.A on the `\kappa=\mu*\mu` factor.

The two precision guardrails are:

1. **Route138 remains a fixed-`epsilon` theorem.** With
   \[
   A=N^\alpha,\qquad M=N^\beta,\qquad F=N^{1-\beta},
   \]
   the literal Maynard region is
   \[
   \boxed{22\alpha+5\beta<14-15\epsilon,}
   \qquad
   \boxed{12\alpha-5\beta<4-15\epsilon.}
   \tag{G360.2}
   \]
   At `alpha=1/2`,
   \[
   \boxed{\frac25+3\epsilon<\beta<\frac35-3\epsilon.}
   \tag{G360.3}
   \]
   The epsilon-free interval is only open-limit shorthand.
2. **Route142 should use polylogarithmically truncated tensor modes.** A power-sized Mellin frequency range is not needed. Truncation at `|t|\le(\log N)^C` already gives an arbitrary logarithmic tail and keeps the normalized derivatives inside the hypotheses of G323.A.

The principal cancellation itself does **not** use factorability. It applies, with the same proof, to any subset of squarefree reduced moduli in a central/macroscopic log-lift box. Thus a future centered-discrepancy theorem for a reduced nonfactorable anatomy may immediately discard that anatomy's principal term too.

What remains open is the **centered discrepancy** for the reduced nonfactorable complement, the nonreduced `(a,N)>1` gcd layers, and theorem-boundary/transition collars. In particular G350's giant-prime/cofactor H5 family is not removed by G360.

**Goldbach remains OPEN.**

---

## 1. Exact selected-anatomy decomposition

Start from one smooth Route125 log-lift box

\[
\mathcal S
=-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\,\log f}{\log(mf)}W(a,b,m,f),
\qquad \kappa=\mu*\mu.
\tag{G360.4}
\]

Fix a squarefree reduced modulus

\[
(a,N)=1.
\tag{G360.5}
\]

The product equation is equivalent to

\[
mf\equiv N\pmod a,
\qquad
b=\frac{N-mf}{a}.
\tag{G360.6}
\]

Put

\[
G_N(a,m,f)
:=
\frac{\log((N-mf)/a)\log f}{\log(mf)}
W\!\left(a,\frac{N-mf}{a},m,f\right).
\tag{G360.7}
\]

Define the centered discrepancy

\[
\Delta_a
=
\sum_{m,f}\kappa(m)G_N(a,m,f)
\left(
1_{mf\equiv N\,(a)}
-
\frac{1_{(mf,a)=1}}{\phi(a)}
\right)
\tag{G360.8}
\]

and the actual arithmetic principal term

\[
P_a^{\rm raw}
=
\frac1{\phi(a)}
\sum_{(mf,a)=1}\kappa(m)G_N(a,m,f).
\tag{G360.9}
\]

Then for any selected reduced modulus set `A_sel`, identically

\[
\boxed{
\mathcal S^{\rm red}_{\rm sel}
=-\sum_{a\in\mathcal A_{\rm sel}}\mu(a)\Delta_a
-\sum_{a\in\mathcal A_{\rm sel}}\mu(a)P_a^{\rm raw}.
}
\tag{G360.10}
\]

This identity is pre-Poisson and contains no use of Route135's complete-box zero frequency.

---

## 2. Route138 centered discrepancy survives the hostile integration

### 2.1 Primary theorem

The primary source was independently read from a G360-owned copy:

**James Maynard, _Primes in arithmetic progressions to large moduli III: Uniform residue classes_, arXiv:2006.08250**, primary TeX
`outputs/G360/sources/maynard_2006.08250/Uniform.tex`, SHA-256

`e7c53eaf47783ec05f6a589a677038831cfd131e17de91e9b8ab81ad87133de1`.

Maynard Proposition 5.3, source label `prpstn:Zhang`, states the Type-II estimate near `x^(1/2)` for divisor-bounded sequences, one satisfying the stated Siegel--Walfisz condition, under

\[
Q_1Q_2=x^{1/2+\delta},
\qquad NM\asymp x,
\tag{G360.11}
\]

\[
Q_1^7Q_2^{12}<x^{4-10\epsilon},
\tag{G360.12}
\]

\[
x^{2\delta+\epsilon}Q_1<N_{\rm seq}<\frac{x^{1-\epsilon}}{Q_1}.
\tag{G360.13}
\]

Its conclusion is an arbitrary-log `L^1` estimate over the complete ordered `(q_1,q_2)` family, with nested suprema over primitive residues. The source also explicitly notes that these propositions do not require `delta>0`.

### 2.2 Fixed Goldbach target

For a selected reduced factorization

\[
a=q_1q_2,
\]

choose the outer residue

\[
b_1\equiv N\pmod{q_1}
\]

and the inner residue

\[
r\equiv N\pmod{q_1q_2}.
\]

Because `(a,N)=1`, both are primitive and `r\equiv b_1 (mod q_1)`. Thus Maynard's residue suprema include the one prescribed Goldbach target **pointwise**. There is no average over `N`.

### 2.3 Deterministic factorization is mandatory

For each selected squarefree `a`, choose exactly one canonical admissible ordered factorization `a=q_1q_2`. Then the selected anatomy injects into the theorem's existing `L^1` factor family. No multiplicity such as `tau(a)=N^{o(1)}` is restored after the log-saving theorem.

This convention is essential for the discrepancy estimate. It will not be needed for the principal estimate in Section 4.

### 2.4 Exact polygon

Write

\[
Q_1=N^{\rho+o(1)},
\qquad
Q_2=N^{\alpha-\rho+o(1)},
\qquad
\delta=\alpha-\frac12+o(1),
\]

and use the smooth `f` factor, of exponent `1-beta`, in Maynard's Siegel--Walfisz slot. The three source inequalities become

\[
12\alpha-5\rho<4-10\epsilon,
\tag{G360.14}
\]

\[
\rho+2\alpha-1+\epsilon<1-\beta,
\tag{G360.15}
\]

\[
1-\beta<1-\rho-\epsilon.
\tag{G360.16}
\]

Eliminating `rho` yields exactly (G360.2). At `alpha=1/2`, this gives (G360.3).

For a concrete fixed-margin H5 witness,

\[
\alpha=\frac12,
\qquad
\beta=\frac{11}{20},
\qquad
\epsilon=\frac1{1000}.
\tag{G360.17}
\]

Then

\[
22\alpha+5\beta=\frac{55}{4}<\frac{2797}{200}=14-15\epsilon,
\]

\[
12\alpha-5\beta=\frac{13}{4}<\frac{797}{200}=4-15\epsilon,
\]

and

\[
\frac{11}{20}-\frac{10}{19}=\frac9{380}>0.
\]

The H5 overlap remains nonempty whenever

\[
\epsilon<\frac7{285}.
\tag{G360.18}
\]

### 2.5 Centered conclusion

The coefficient interface independently audited in G349 and the hostile duplicate G348 shows that the coupled smooth/logarithmic weight can be separated at polylogarithmic cost, the smooth `f` coefficient satisfies Maynard's full Siegel--Walfisz condition, and

\[
|\kappa(m)|\le\tau(m).
\]

Therefore throughout any fixed compact subregion of (G360.2),

\[
\boxed{
\sum_{a\in\mathcal A_{\rm sel}}\mu(a)\Delta_a
\ll_J N(\log N)^{-J}
}
\tag{G360.19}
\]

for every fixed `J`, after requesting spare powers for the finite/polylogarithmic bookkeeping.

Route138 alone stopped here because it correctly retained (G360.9).

---

## 3. Tensor separation needed by the principal estimate

Let

\[
L:=\log N.
\]

On a central/macroscopic box,

\[
\frac{\log b\log f}{\log(mf)}
=
L
\left(\frac{\log b}{L}\right)
\left(\frac{\log f}{L}\right)
\left(\frac{L}{\log(mf)}\right).
\tag{G360.20}
\]

After `b=(N-mf)/a`, the normalized bracketed factor together with the smooth cutoffs is a smooth compactly supported function of the logarithmic variables

\[
(a/A,m/M,f/F).
\]

The macroscopic lower bounds on both additive shares imply all required fixed-order normalized derivatives are `L^{O(1)}`.

For any desired final logarithmic saving, repeated integration by parts in a three-variable Mellin/Fourier representation allows truncation at

\[
\boxed{|t_a|,|t_m|,|t_f|\le L^C}
\tag{G360.21}
\]

for a sufficiently large fixed `C`, with an arbitrary-log tail. Concretely, after `R` integrations by parts the tail is bounded schematically by

\[
L^{C_R}(L^C)^{3-R};
\]

choosing fixed `R,C` with `C(R-3)>C_R+B` gives an `O(L^{-B})` remainder.

Thus, after removing the one external factor `L`, one may write the normalized amplitude as a finite/polylog-mass sum or integral of modes

\[
c(a)u(m)v(f),
\tag{G360.22}
\]

where

\[
u(m)=(m/M)^{it_m}w_m(m/M),
\]

\[
v(f)=(f/F)^{it_f}w_f(f/F),
\tag{G360.23}
\]

with all normalized derivatives `L^{O(1)}` and total transform mass `L^{O(1)}`.

This polylog-frequency choice is the clean bridge to G323.A. G349 proves that even a broader frequency range can be handled for the Maynard coefficient interface, but G360 does not need that broader range in the principal argument.

The tensor remainder can be summed trivially because the absolute arithmetic mass of a central box is `N L^{O(1)}` by standard divisor-moment bounds. Hence choosing a sufficiently large tail exponent makes the reconstructed remainder `O_J(NL^{-J})`.

---

## 4. Route142 principal factorizes exactly mode by mode

For one normalized tensor mode set

\[
\beta_m
=
\kappa(m)(m/M)^{it_m}w_m(m/M),
\]

\[
\alpha_f
=
(f/F)^{it_f}w_f(f/F).
\tag{G360.24}
\]

The principal mode is

\[
P_a
=
\frac1{\phi(a)}
\sum_{(mf,a)=1}\beta_m\alpha_f.
\tag{G360.25}
\]

The coprimality condition factorizes exactly:

\[
(mf,a)=1
\iff
(m,a)=1\ \text{and}\ (f,a)=1.
\tag{G360.26}
\]

Therefore the summation set is Cartesian and

\[
\boxed{
P_a
=
\frac1{\phi(a)}K_a(M,t_m)F_a(F,t_f),
}
\tag{G360.27}
\]

where

\[
K_a(M,t)
=
\sum_{(m,a)=1}\kappa(m)(m/M)^{it}w_m(m/M),
\tag{G360.28}
\]

\[
F_a(F,t)
=
\sum_{(f,a)=1}(f/F)^{it}w_f(f/F).
\tag{G360.29}
\]

This is the decisive structural point: **the fixed-target additive coupling has disappeared from the principal mode.** The fixed integer `N` remains only in the smooth tensor coefficient, box scales, and mode parameters. It does not occur as an arithmetic shift in either `K_a` or `F_a`.

---

## 5. Long coprime kappa cancellation from G323.A

### 5.1 The imported project lemma

G323.A proves, pointwise in the fixed target scale, that for every squarefree `q<=N`, every normalized smooth dyadic weight `V` with polylogarithmic derivative complexity, and

\[
X\ge E_J:=\exp(C_J(\log\log N)^2),
\tag{G360.30}
\]

one has

\[
\sum_r\frac{\mu(qr)}rV(r/X)
\ll_J L^{-J}.
\tag{G360.31}
\]

G360 independently inspected its primary Mertens input:

**Ethan Simpson Lee and Nicol Leong**, *New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function*, primary TeX
`outputs/G360/sources/lee_leong_2208.06141/main.tex`, SHA-256

`bf18cb21624b66aa2bf55d1fa9950f1645fff7a05abe414b3b6f6b0e3beb5ca4`.

The source gives, for sufficiently large `x`, an explicit bound of the form

\[
|M(x)|
<
c_1(x_0)x\exp(-c_2(x_0)\sqrt{\log x}),
\tag{G360.32}
\]

which is more than sufficient for the arbitrary-log partial-summation step in G323.A.

### 5.2 Unweighted corollary

Because `q` is squarefree,

\[
\mu(qr)=\mu(q)\mu(r)1_{(r,q)=1}.
\tag{G360.33}
\]

Replace `V(y)` in (G360.31) by `yV(y)`. Since

\[
\frac1r\left(\frac rX V(r/X)\right)
=
\frac1X V(r/X),
\]

G323.A immediately gives

\[
\boxed{
\sum_{(r,q)=1}\mu(r)V(r/X)
\ll_J X L^{-J}.
}
\tag{G360.34}
\]

The polylogarithmic twist `(r/X)^{it}` is part of the smooth weight and preserves the required derivative complexity when `|t|<=L^C`.

### 5.3 Exact hyperbola partition of kappa

Open

\[
\kappa(m)=\sum_{uv=m}\mu(u)\mu(v).
\tag{G360.35}
\]

Choose a smooth `chi:(0,infinity)->[0,1]` such that

\[
\chi(t)+\chi(1/t)=1,
\tag{G360.36}
\]

with `chi(t)=0` for `t>=2` and `chi(t)=1` for `t<=1/2`. This gives an **exact** two-piece smooth partition; there is no leftover transition term.

In the `chi(u/v)` piece one has

\[
u\le2v.
\]

Because the dyadic `m` weight forces `uv\asymp M`,

\[
u\ll\sqrt M.
\tag{G360.37}
\]

Fix such a live `u`. The condition `(uv,a)=1` forces `(u,a)=1`; otherwise the row vanishes. For `(u,a)=1`, the remaining `v` variable has scale

\[
X\asymp \frac{M}{u}\gg\sqrt M.
\tag{G360.38}
\]

Its normalized weight includes the dyadic cutoff, the exact hyperbola partition, and the Mellin twist; all derivatives are `L^{O(1)}`. Apply (G360.34) with

\[
q=a.
\]

This is legal because `mu(a)` support makes every contributing `a` squarefree. Hence, after requesting spare powers,

\[
\sum_{(v,a)=1}\mu(v)W_u(v)
\ll_J
\frac{M}{u}L^{-J-10}.
\tag{G360.39}
\]

In the entire Route138 polygon `beta` is bounded below by a fixed positive constant; at `alpha=1/2`, `beta>2/5+3epsilon`. Therefore

\[
\sqrt M=N^{\beta/2+o(1)}
\gg
\exp(C_J(\log\log N)^2),
\tag{G360.40}
\]

so the G323.A threshold holds uniformly.

Sum (G360.39) over `u`:

\[
\sum_{u\ll\sqrt M}\frac{|\mu(u)|}{u}\ll L.
\tag{G360.41}
\]

The `chi(v/u)` half is symmetric. Thus

\[
\boxed{
K_a(M,t)\ll_J M L^{-J}
}
\tag{G360.42}
\]

uniformly for every squarefree `a<=N` and every retained mode.

This proof retains the prime-square values of `kappa`; it never makes the false factorization `kappa(am)=kappa(a)kappa(m)`.

For the other factor, no cancellation is required:

\[
|F_a(F,t)|\ll F
\tag{G360.43}
\]

after normalized smooth weights. Combining (G360.27), (G360.42), and (G360.43),

\[
\boxed{
|P_a|
\ll_J
\frac{MF}{\phi(a)}L^{-J}.
}
\tag{G360.44}
\]

---

## 6. The outer reduced anatomy causes no loss

Route142 only needs an absolute sum over the chosen moduli. In fact the relevant dyadic harmonic family is bounded uniformly:

\[
\boxed{
\sum_{a\sim A}\frac1{\phi(a)}\ll1.
}
\tag{G360.45}
\]

Indeed,

\[
\frac n{\phi(n)}
=
\sum_{d\mid n}\frac{\mu^2(d)}{\phi(d)}.
\tag{G360.46}
\]

Therefore

\[
\sum_{n\le X}\frac n{\phi(n)}
\le
X\sum_{d\ge1}\frac{\mu^2(d)}{d\phi(d)}
\ll X,
\tag{G360.47}
\]

because the final series converges. Since `1/n<=1/A` on `a~A`, (G360.45) follows.

Thus (G360.44) remains valid after summing over **any** subset of a dyadic reduced squarefree modulus family, even if the subset is selected by an `N`-dependent deterministic factorability rule.

Now restore all harmless bookkeeping:

- the external factor `L` from (G360.20);
- the total `L^{O(1)}` Mellin/Fourier mass;
- the modulus tensor coefficient;
- the `L^{O(1)}` dyadic/partition family;
- `MF=N L^{O(1)}` on a macroscopic product-share box.

By requesting sufficiently many spare powers in (G360.42), the full arithmetic principal satisfies

\[
\boxed{
\sum_{a\in\mathcal A}
|\mu(a)P_a^{\rm raw}|
\ll_J
N L^{-J}
}
\tag{G360.48}
\]

for **every** reduced squarefree subfamily `A` in the box.

This proves the strong part of Route142: factorability is irrelevant to the principal cancellation.

---

## 7. Exact integration of Route138 and Route142

Take the deterministic selected factorable reduced anatomy used by Route138. Equations (G360.19) and (G360.48) give

\[
\sum_{a\in\mathcal A_{\rm sel}}\mu(a)\Delta_a
=O_J(NL^{-J}),
\]

\[
\sum_{a\in\mathcal A_{\rm sel}}\mu(a)P_a^{\rm raw}
=O_J(NL^{-J}).
\]

Insert these into the exact identity (G360.10). Hence

\[
\boxed{
\mathcal S^{\rm red}_{\rm sel}
=O_J(NL^{-J}).
}
\tag{G360.49}
\]

This is a complete deletion of that selected anatomy, not merely a centered-discrepancy statement.

### Why this is not sectorwise Route135 zero-mode deletion

The mechanism in (G360.48) is an independent arithmetic estimate of the selected principal term itself. It uses:

1. tensor separation of the pre-Poisson principal;
2. exact coprimality factorization;
3. the convolution `kappa=mu*mu`;
4. pointwise long Möbius cancellation.

No complete-box Poisson zero frequency is imported. Therefore the guardrail from Route138/G348 — “do not apply Route135's complete-box zero cancellation to one anatomy sector” — is fully respected.

---

## 8. What “arbitrary reduced anatomy” means, and what it does not mean

The Route142 argument proves more than is needed for the factorable class:

> **Reduced principal lemma.** In a central/macroscopic Route125 log-lift box with `M` a fixed positive power of `N`, the arithmetic principal term attached to any subset of squarefree reduced moduli `(a,N)=1` is `O_J(N(log N)^(-J))` after the standard smooth tensor reconstruction.

The subset may be:

- factorable or nonfactorable;
- selected by a deterministic divisor rule;
- dependent on the fixed target `N`;
- a disjoint anatomy cell or a union of such cells.

What the statement does **not** say is that Maynard's centered comparison is valid for nonprimitive residues. For `(a,N)>1`, the congruence `mf≡N (mod a)` is nonprimitive and requires a separate gcd/solvability reduction. G360 therefore does not use (G360.48) as a substitute for the missing nonreduced analysis.

---

## 9. Remaining H5 obstruction after G360

G360 removes exactly the obstruction that Route138 left inside its selected reduced factorable class: the retained principal term.

It does **not** remove the whole Route125 exterior. In particular, G350 proves that for

\[
\frac{10}{19}<\beta<\frac35
\]

there is a robust reduced nonfactorable giant-prime/cofactor family at `A~N^(1/2)` with theorem-scale mass. The new Route142 principal lemma says that the principal term of such a future reduced anatomy is no longer a concern. What remains is its **centered discrepancy**.

The post-G360 ledger is therefore:

| anatomy/problem | status after G360 |
|---|---|
| selected reduced factorable Route138 discrepancy | arbitrary-log small |
| selected reduced factorable principal | arbitrary-log small by Route142/G360 |
| selected reduced factorable total | **deleted** |
| reduced nonfactorable principal | already arbitrary-log small by the same Route142 argument |
| reduced nonfactorable discrepancy | **OPEN** |
| nonreduced `(a,N)>1` gcd layers | **OPEN** |
| fixed-epsilon / dyadic transition collars | require explicit margin bookkeeping / separate treatment |
| complete Route125 exterior | **OPEN** |
| Goldbach conjecture | **OPEN** |

The strategic simplification is real: on the reduced side, future work only needs a discrepancy theorem. No global principal recombination is required for each reduced anatomy.

---

## 10. Hostile checklist

### Deterministic factorization

**PASS, mandatory for Route138 discrepancy.** One ordered admissible factorization per selected modulus prevents an uncontrolled post-theorem divisor-family multiplicity.

### Epsilon margins

**PASS with correction.** Every theorem-facing statement must retain the fixed positive source `epsilon`; equality and the shorthand endpoints are not included.

### Mellin modes

**PASS with precision.** For Route142 choose `|t|<=L^C`; arbitrary-log tail decay is already available. This keeps G323.A's smoothness hypothesis transparent.

### Exact tensor principal

**PASS mode-by-mode.** The full coupled amplitude is not itself a product, but after the certified tensor separation each principal mode factors identically as `K_a F_a/phi(a)`. The transform coefficients are restored only at polylogarithmic cost.

### Hyperbola split

**PASS.** Use an exact smooth partition `chi(t)+chi(1/t)=1`; one variable is always `O(sqrt M)`, leaving the other at scale `Omega(sqrt M)`.

### Coprimality

**PASS.** `(uv,a)=1` forces both factors coprime to `a`; G323.A applies to the long Möbius variable with squarefree multiplier `q=a`.

### Outer harmonic family

**PASS, stronger than parent ledger.** `sum_{a~A}1/phi(a)=O(1)`, so there is not even a logarithmic anatomy loss at this stage.

### Fixed target

**PASS.** Maynard is residue-uniform and G323.A is pointwise; no target average is introduced. After tensor separation the principal's arithmetic factors contain no additive fixed-target coupling.

### Sectorwise zero mode

**NOT USED.** G360 independently estimates the selected pre-Poisson principal. The Route135/G323 complete-box zero-mode theorem remains a separate global statement.

### Arbitrary reduced anatomy

**PASS for the principal term.** Factorability is unnecessary. This does not supply the missing centered discrepancy or the nonreduced gcd interface.

---

## 11. Reusable statement

### Proposition G360.A — reduced principal cancellation

Let `N` be a sufficiently large fixed even integer. Let one central/macroscopic Route125 log-lift box be given by (G360.4), with

\[
M=N^{\beta+o(1)}
\]

for some fixed `beta>0`, and with the standard smoothness/derivative complexity bounded by fixed powers of `log N`. Let `A` be any subset of the squarefree reduced moduli `(a,N)=1` in one dyadic `a` block. Then, after a polylog-frequency smooth tensor separation of (G360.7),

\[
\boxed{
\sum_{a\in\mathcal A}
\left|
\frac{\mu(a)}{\phi(a)}
\sum_{(mf,a)=1}\kappa(m)G_N(a,m,f)
\right|
\ll_J
N(\log N)^{-J}
}
\tag{G360.50}
\]

for every fixed `J`, provided the product-share scale is macroscopic `MF=N(log N)^{O(1)}`.

The proof is pointwise in `N` and uses no factorability of `a`: it is the tensor identity (G360.27), G323.A applied after the exact smooth hyperbola split of `kappa`, the fixed-power lower bound on `sqrt M`, and the dyadic bound (G360.45).

### Corollary G360.B — selected Route138 anatomy deletion

Under the literal fixed-epsilon Route138 inequalities (G360.2), let `A_sel` be a reduced squarefree anatomy in which each modulus is assigned exactly one admissible ordered Maynard factorization. Then Maynard Proposition 5.3 controls the centered discrepancy and Proposition G360.A controls the principal term. Hence the full selected anatomy obeys (G360.1).

No Route135 zero mode is used in the corollary.

---

## 12. Classification

- Route138 exact centered decomposition: **proved identity**.
- Maynard Proposition 5.3 theorem interface: **primary-source verified**.
- fixed-target residue mapping on `(a,N)=1`: **verified**.
- literal polygon with `-15 epsilon`: **verified**.
- epsilon-free `2/5<beta<3/5` as literal theorem: **false; open-limit shorthand only**.
- deterministic one-factorization requirement: **necessary and satisfied**.
- polylog Mellin truncation for arbitrary-log reconstruction: **valid**.
- mode-wise principal factorization `P_a=K_aF_a/phi(a)`: **exact**.
- G323.A unweighted coprime Möbius corollary: **proved by weight replacement**.
- exact smooth hyperbola treatment of `kappa`: **proved**.
- uniform `K_a<<M log^{-J}N`: **proved from G323.A**.
- `sum_{a~A}1/phi(a)<<1`: **proved elementarily**.
- arbitrary reduced-anatomy principal cancellation: **proved lemma**.
- selected reduced factorable total deletion: **proved conditional only on the already-certified Route138 discrepancy theorem and G323.A project lemma**.
- sectorwise use of complete Route135/G323 zero mode: **not used / remains illegal as a shortcut**.
- reduced nonfactorable centered discrepancy: **open**.
- nonreduced gcd layers: **open**.
- complete Route125 exterior: **open**.
- Goldbach conjecture: **OPEN**.

## Final statement

**Route142 is valid in the form needed by Route138.** It converts Route138 from “centered discrepancy only” to a complete arbitrary-log deletion of the deterministically selected **reduced factorable** anatomy, while respecting the prohibition on sectorwise use of the global Route135 zero mode. The next reduced-side problem is no longer principal-term recombination; it is the centered discrepancy of the nonfactorable modulus complement.

**Goldbach remains OPEN.**
