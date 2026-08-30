# G301 RESULT — hostile duplicate confirms the Route125 off-zero bridge, with corrected gcd bookkeeping

## Verdict

**Positive partial-region lemma / independent hostile confirmation, with an explicit no-closure certificate.**

G301 independently rederived the logarithmic lift, the fixed-target reciprocal Poisson family, the Bettin–Chandee exponent region, and the `beta=10/19` boundary before reading G273. After that pre-unblinding ledger was durably recorded in `TRACE.md`, G301 unblinded Route125/126 and G273.

The principal Route125 claim survives: the **nonzero Poisson frequencies** of the logarithmically lifted central block are power-saving in the region

\[
E_1(\alpha,\beta)<1,\qquad E_2(\alpha,\beta)<1,
\]

where

\[
\boxed{E_1=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20}},
\]

\[
\boxed{E_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta)}.
\]

At `alpha=1/2<=beta`, the first condition is `beta<10/19`, and it is sharp for the published Bettin–Chandee estimate: at `beta=10/19`, `E1=1` exactly while `E2=293/304`.

G301 also found one algebraic pitfall during its independent derivation: from `g=(a,m)`, one must **not** factor `(mu*mu)(gm_0)` as a product in `g` and `m_0`; `m` need not be squarefree. The correct divisor-bound coefficient norm repairs the argument completely and leaves the exponent region unchanged. Keeping the geometric `g` powers yields the stronger gcd aggregation `O(1)`, rather than merely `N^{o(1)}`.

The Poisson zero mode is explicitly retained and is not controlled here. The large-`M` / short-`f` off-zero region beyond the BC boundary also remains. Hence Goldbach remains open.

## Independence / unblinding audit

The following were read before unblinding G273:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G301.md`;
- parent Routes116–124;
- the local primary Bettin–Chandee source archive `literature/bettin_chandee_1502.00769_source`;
- the local primary Wright source archive `literature/wright_2604.25177_source`.

The complete independent algebra and exponent ledger was then written to `outputs/G301/TRACE.md`. Only after that checkpoint did G301 read, in order,

1. Route125;
2. Route126;
3. `outputs/G273/RESULT.md`;
4. `outputs/G273/TRACE.md`.

Thus the agreement of the final E1/E2 ledger and the `10/19` boundary is genuinely independent. The durable trace also preserves the pre-unblinding gcd mistake and its later correction rather than rewriting history.

## Exact logarithmic lift

Put

\[
\kappa:=\mu*\mu.
\]

Using

\[
\mu*\log=\Lambda,
\qquad
\mu*\Lambda=-\mu\log,
\]

associativity gives

\[
(\kappa*\log)(y)=-\mu(y)\log y.
\]

Therefore for every integer `y>1`, exactly

\[
\boxed{
\mu(y)
=-\frac1{\log y}
\sum_{mf=y}\kappa(m)\log f.
}
\tag{301.1}
\]

A finite checker independently verified

\[
\sum_{mf=y}\kappa(m)\log f=-\mu(y)\log y
\]

for every `2<=y<=150`.

Consequently a smooth dyadic component of the Route111/121 fixed-target core becomes

\[
\boxed{
-\sum_{ab+mf=N}
\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W(a,b,m,f).
}
\tag{301.2}
\]

The fixed even target `N` has not been averaged.

## Exact separation of `1/log(mf)`

On the central blocks used here `mf>1` and `mf` is macroscopic up to fixed powers of `log N`. An exact separation is

\[
\boxed{
\frac1{\log(mf)}
=\int_0^\infty m^{-t}f^{-t}\,dt.
}
\tag{301.3}
\]

For each `t`, the extra amplitude is a product of an `m` weight and an `f` weight. After smooth Poisson summation, derivatives introduce at worst polynomial factors in `t`; since `MF\gg N/L^C`,

\[
\int_0^\infty (1+t)^J(MF)^{-t}\,dt\ll_J L^{-1}
\]

up to fixed powers of `L`. Thus the continuous separation contributes only logarithmic losses. The remaining smooth dependence on normalized dyadic variables can be separated by ordinary rapidly convergent Fourier/Mellin expansion with total coefficient mass `N^{o(1)}`.

This avoids the illegal shortcut of simply replacing `1/log(mf)` by a constant before controlling its variation.

## Gcd reduction — corrected hostile ledger

Let

\[
g=(a,m),\qquad a=ga_0,\qquad m=gm_0.
\]

A solution requires `g|N`; write `N=gN_0`. Exactly

\[
(a_0,m_0)=1,
\qquad
a_0b+m_0f=N_0.
\tag{301.4}
\]

A crucial guardrail is

\[
\boxed{(g,m_0)=1\ \text{need not hold}.}
\]

Indeed `mu(a) !=0` makes `a` squarefree, but `kappa(m)` permits a prime square in `m`; if `p|a` and `p^2|m`, then `p|g` and `p|m_0`. Hence the factorization

\[
\kappa(gm_0)=\kappa(g)\kappa(m_0)
\]

is not generally legal.

The correct coefficient treatment is to keep

\[
\beta_{m_0}:=\kappa(gm_0)
\]

intact. Since `|kappa(n)|<=tau(n)` and `tau(gm_0)<=tau(g)tau(m_0)`, the elementary estimate

\[
\sum_{n\le x}\tau(n)^2\le\sum_{n\le x}\tau_4(n)
\ll x(1+\log x)^3
\]

gives

\[
\boxed{
\|\kappa(g\,\cdot)\|_{2,m_0\asymp M/g}
\ll \tau(g)(M/g)^{1/2}L^{3/2}.
}
\tag{301.5}
\]

Also

\[
\|\mu(g\,\cdot)\|_{2,a_0\asymp A/g}
\le(A/g)^{1/2}.
\tag{301.6}
\]

No sign of either arithmetic sequence is discarded before Bettin–Chandee is invoked.

## Poisson family and genuine averaging source

G301 independently chose the reciprocal orientation obtained by Poisson summation in the smooth `b` variable. From (301.4), for fixed `(g,a_0,m_0)`,

\[
b\equiv N_0\overline{a_0}\pmod{m_0}.
\]

Let the native `b` length be `B`. Smooth Poisson summation gives

\[
\sum_{b\equiv N_0\bar a_0\,(m_0)}\Psi(b)
=
\frac1{m_0}\sum_{h\in\mathbb Z}
 e\!\left(\frac{hN_0\bar a_0}{m_0}\right)
 \widehat\Psi(h/m_0).
\tag{301.7}
\]

On a central dyadic share `AB=N L^{O(1)}`, the material frequency length is

\[
\boxed{
H\asymp\frac{m_0}{B}
\asymp\frac{AM}{gN}L^{O(1)}.
}
\tag{301.8}
\]

The normalized Poisson prefactor is `B/m_0\asymp H^{-1}` up to the same polylogarithmic share factor.

For `h!=0`, the theorem-facing phase is

\[
\boxed{
 e\!\left(\pm\frac Ng\,h\frac{\overline{a_0}}{m_0}\right).
}
\tag{301.9}
\]

The genuine averaging variables are therefore

\[
\boxed{(h,a_0,m_0),}
\]

all at the one fixed target `N`. This is the reciprocal orientation of G273's independent choice to Poisson-sum `f`; Bettin–Chandee is symmetric enough in the two reciprocal lengths that the exponent ledger is the same.

If `alpha+beta<1` by a fixed amount, then `H<N^{-delta}` and repeated integration by parts makes every nonzero frequency rapidly negligible. The BC bridge is needed when `alpha+beta>=1` at exponent level.

## Fixed-N / conductor audit

Map (301.9) to Bettin–Chandee as

- BC amplitude variable: `h`, length `H`;
- BC inverse variable: `a_0`, length `A/g`;
- BC denominator variable: `m_0`, length `M/g`;
- `vartheta=+N/g` or `-N/g` after splitting the two signs of `h`.

The exact inverse condition required by the theorem is `(a_0,m_0)=1`, already supplied by the gcd split.

The conductor is

\[
\frac{(N/g)H}{(A/g)(M/g)}
\asymp \frac{N}{AB}=L^{O(1)}
\tag{301.10}
\]

on the central/macroscopic share. Thus fixing `N` is not fatal to the **off-zero** application: `N/g` is simply the fixed nonzero phase parameter in a theorem uniform in that parameter through its displayed conductor factor. No target average is introduced.

## Primary-source ledger

### Bettin–Chandee — theorem actually used

Sandro Bettin and Vorrapan Chandee, **“Trilinear forms with Kloosterman fractions,”** *Advances in Mathematics* 328 (2018), 1234–1262; arXiv:1502.00769. G301 independently inspected the archived primary TeX and cross-checked the primary arXiv rendering.

The exact input is **Theorem 1, equation (1.2), Introduction (arXiv PDF pp. 2–3; source label `thm:boundTri`)**. For arbitrary complex coefficient sequences supported on dyadic intervals and `vartheta !=0`, it bounds

\[
\mathcal B(M,N,A)
=\sum_{a\sim A,m\sim M,n\sim N\atop(m,n)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{n}\right)
\]

by

\[
\begin{aligned}
|\mathcal B|
\ll&\;\|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}\\
&\times\left(
(AMN)^{7/20+\epsilon}(M+N)^{1/4}
+(AMN)^{3/8+\epsilon}(AN+AM)^{1/8}
\right).
\end{aligned}
\tag{301.11}
\]

Audit:

- **coefficients:** arbitrary complex dyadic sequences; the `mu`, `kappa`, and separated frequency weights are admissible;
- **coprimality:** only `(m,n)=1`, matching `(a_0,m_0)=1`;
- **primitive/nonprimitive residues:** not an AP-residue theorem; there is no primitive-residue hypothesis;
- **averaging:** the three displayed dyadic variables are averaged; `vartheta` is fixed;
- **uniformity in target dependence:** every nonzero `vartheta` is permitted and dependence is explicit in the conductor factor, so `vartheta=±N/g` is legal for each fixed target/gcd layer;
- **length range:** the theorem statement imposes no balancing condition on the three positive dyadic lengths;
- **weights:** no arithmetic structure beyond the displayed `L^2` norms is required.

Remark 1 in the same Introduction permits controlled smooth perturbations, although the separated formulation above already places the main reciprocal phase directly in Theorem 1.

### Wright 2026 — independently inspected but not needed for the positive lemma

Thomas Wright, **“Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions,”** arXiv:2604.25177, Theorem 2.1 / source label `BCimprovement`, was inspected from the local source archive. It treats a fixed factor in the denominator. The G301 phase has no useful nontrivial fixed denominator factor after gcd extraction; `R=1` is the relevant specialization. G301 therefore does not invoke Wright as a premise of the `10/19` result.

No other external theorem is used in the positive estimate; the divisor second-moment bound above follows directly by counting four-factor products.

## Quantitative E1/E2 ledger

Write

\[
A=N^\alpha,\qquad M=N^\beta,
\qquad S=\alpha+\beta,
\qquad u=\max(\alpha,\beta),
\]

ignoring fixed powers of `L`.

For one `g` layer put

\[
R=A/g,\qquad T=M/g,
\qquad H=AM/(gN),
\qquad P=RTH=\frac{A^2M^2}{g^3N}.
\]

After multiplying the Poisson factor `H^{-1}`, the coefficient norms (301.5)–(301.6) and `||nu_h||_2\ll H^{1/2}L^{O(1)}`, the two Bettin–Chandee terms are

\[
\boxed{
\mathcal E_{1,g}
\ll
\tau(g)L^{O(1)}N^{o(1)}
H^{-1}P^{17/20}(R+T)^{1/4},
}
\tag{301.12}
\]

\[
\boxed{
\mathcal E_{2,g}
\ll
\tau(g)L^{O(1)}N^{o(1)}
H^{-1}P^{7/8}\{H(R+T)\}^{1/8}.
}
\tag{301.13}
\]

Their exact geometric gcd powers are respectively

\[
\boxed{g^{-9/5},\qquad g^{-15/8}.}
\tag{301.14}
\]

Every contributing `g` is squarefree because `g|a` and `mu(a)!=0`. Consequently

\[
\sum_{g\mid N}\frac{\tau(g)}{g^{9/5}}
\le\prod_p(1+2p^{-9/5})=O(1),
\]

and likewise for `15/8`. Thus **all gcd layers are restored with an absolute convergent aggregation**, and there is no hidden divisor-family power loss.

The corresponding `N` exponents are

\[
\boxed{
E_1(\alpha,\beta)
=\frac{3+14(\alpha+\beta)+5\max(\alpha,\beta)}{20},
}
\tag{301.15}
\]

\[
\boxed{
E_2(\alpha,\beta)
=\frac{7(\alpha+\beta)+\max(\alpha,\beta)}8.
}
\tag{301.16}
\]

Thus a fixed-margin off-zero power saving holds exactly in

\[
\boxed{
14(\alpha+\beta)+5\max(\alpha,\beta)<17,
}
\tag{301.17}
\]

and

\[
\boxed{
7(\alpha+\beta)+\max(\alpha,\beta)<8.
}
\tag{301.18}
\]

When `beta>=alpha`, these become

\[
14\alpha+19\beta<17,
\qquad
7\alpha+8\beta<8.
\tag{301.19}
\]

At `alpha=1/2`,

\[
E_1=\frac{10+19\beta}{20},
\qquad
E_2=\frac7{16}+\beta.
\]

Hence

\[
\boxed{\beta<10/19}
\]

is the binding published-BC frontier; the second condition only requires `beta<9/16`. At the exact boundary

\[
E_1(1/2,10/19)=1,
\qquad
E_2(1/2,10/19)=293/304.
\]

For `beta=10/19-delta`, E1 supplies the explicit power margin

\[
N^{-19\delta/20}.
\]

At the square-root box `alpha=beta=1/2`,

\[
E_1=39/40,
\qquad
E_2=15/16,
\]

so the complete off-zero contribution is `N^{39/40+o(1)}`.

The symmetric inequalities for `alpha>=beta` are `19alpha+14beta<17` and `8alpha+7beta<8`.

The exact checker run by G301 verified the lift for `y<=150`, verified the squarefree prime-factor values of `kappa`, and checked with rational arithmetic that the `10/19` boundary gives `E1=1`, `E2=293/304` and gcd exponents `-9/5`, `-15/8`.

## Outer family-count / endpoint ledger

- Smooth dyadic localization of `a,b,m,f` costs only `L^{O(1)}` boxes.
- Positive/negative `h` costs a factor `2`; dyadic frequency localization costs `O(L)`.
- Exact Laplace separation (301.3), plus smooth Fourier/Mellin separation, has integrated coefficient mass `L^{O(1)}N^{o(1)}`, not a polynomial number of families.
- The full gcd sum is absolutely convergent after the explicit powers (301.14).
- The identity (301.1) excludes only `y=1`; Route125 is a central/macroscopic lemma, so this endpoint is outside the stated block and is not silently absorbed.
- Smooth Poisson truncation restores the omitted large frequencies by repeated integration by parts with arbitrary power saving.
- The `h=0` frequency is restored separately below.
- No `q`-localization, `b=2` isolation, BDH positive energy, or external Cauchy is used to claim the saving. Route126's atom no-go is therefore not bypassed.

All of these losses are logarithmic/subpower and are absorbed by any fixed strict inequality in (301.17)–(301.18).

## Zero mode — first exact obstruction

The Poisson formula (301.7) contains `h=0`. In the `b`-Poisson orientation its separated form is schematically

\[
\boxed{
Z_g=
\sum_{a_0\asymp A/g}\mu(ga_0)
\sum_{m_0\asymp M/g\atop(a_0,m_0)=1}
\kappa(gm_0)\frac1{m_0}
\int_{\mathbb R}
\mathcal W_{g,a_0,m_0}(x,N_0-a_0x)\,dx.
}
\tag{301.20}
\]

It has **no reciprocal phase**. Termwise absolute values give only

\[
|Z_g|\ll \tau(g)\frac Ng L^{O(1)},
\]

and hence cannot reach the required `o(N/L)` scale.

Route061's zero-free coefficient results do not directly state an estimate for this coupled, coprimality-restricted two-variable weight. No such theorem is imported without a new source/uniformity proof. Thus G301 agrees with G273 that the zero mode remains open.

This is the first exact obstruction to promoting the Route125 off-zero result into a full central-block deletion.

## Large-M off-zero obstruction

Even after the zero mode is removed hypothetically, the published Bettin–Chandee exponent itself reaches its first boundary at

\[
A=N^{1/2},\qquad M=N^{10/19}.
\]

At larger `M`, the complementary smooth factor has exponent at most

\[
F\lesssim N^{9/19+o(1)},
\]

and E1 no longer gives a power saving. At the exact `10/19` boundary it gives only `N^{1+o(1)}`, so a fixed logarithmic saving cannot be claimed from the cited theorem.

Therefore the second frozen obstruction is the large-`M` / short-`f` off-zero region beyond this boundary.

## Reusable statement

### Hostile-certified logarithmic-lift off-zero lemma

Let `N` be a fixed sufficiently large even integer. Consider a smooth central dyadic component of

\[
\sum_{ab+y=N}\mu(a)\mu(y)\log b
\]

with `y>1`. Apply the exact identity (301.1), dyadically localize `m~M`, and retain all gcd layers `g=(a,m)`. Then, after exact/separable treatment of `1/log(mf)` and smooth Poisson summation in either smooth solution variable, the **nonzero frequencies** form a Bettin–Chandee trilinear reciprocal-fraction family at the same fixed target. With `A=N^alpha`, `M=N^beta`:

1. if `alpha+beta<1-delta`, the nonzero modes are rapidly negligible;
2. if `alpha+beta>=1` and both
   \[
   14(\alpha+\beta)+5\max(\alpha,\beta)<17,
   \]
   \[
   7(\alpha+\beta)+\max(\alpha,\beta)<8
   \]
   hold with fixed margin, the total nonzero-frequency contribution, **including every gcd layer and all smooth/frequency family counts**, is `N^{1-eta}` times a polylogarithm for some `eta>0`, hence `o(N/log N)`.

At `A~N^{1/2}`, this gives the strict region `M<N^{10/19-epsilon}` and the square-root estimate `N^{39/40+o(1)}`.

The lemma uses the intact coefficient `kappa(gm_0)`; no multiplicative splitting across the gcd is permitted. It makes no estimate for the Poisson zero mode or the large-`M` remainder.

### Reusable guardrail

For `kappa=mu*mu`, `g=(a,m)` does **not** imply `(g,m/g)=1`; any proof that replaces `kappa(gm_0)` by `kappa(g)kappa(m_0)` after this gcd split is invalid. The safe replacement is the `L^2` norm (301.5), whose `tau(g)` cost is summable against the BC geometric gcd powers.

## Goldbach

**OPEN.** Route125's off-zero central bridge is independently confirmed, but the zero mode and the unbalanced large-`M` off-zero sector remain unproved. No claim of binary Goldbach closure is made.
