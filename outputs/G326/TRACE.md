# G326 TRACE — blind reconstruction before G301/G302 unblinding

## Protocol / independence fence

Read independently before this ledger was written:
- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G326.md`;
- current parent Routes124–132, especially Route125 and the pending Route128 zero-mode candidate;
- primary Bettin–Chandee source, local arXiv source `1502.00769` plus bibliographic cross-check.

At the time this section was written I had **not read any G301 or G302 RESULT/TRACE file**. This is the required blind ledger. No Lean/lake and no push.

## Blind reconstruction of the lifted box

For `y>1`, the exact Dirichlet-convolution identity is
\[
((\mu*\mu)*\log)(y)=-\mu(y)\log y,
\]
so
\[
\mu(y)=-\frac1{\log y}\sum_{mf=y}(\mu*\mu)(m)\log f.
\]
Thus a smooth dyadic block of the Route111/117 fixed-target core lifts to
\[
\mathcal S=-\sum_{ab+mf=N}\mu(a)(\mu*\mu)(m)
\frac{\log b\log f}{\log(mf)}W(a,b,m,f),
\]
where the smooth partition is chosen with `a~A,b~B,m~M,f~F`; in the central/macroscopic share one has `AB~N` and `MF~N` up to fixed/polylog share factors.

Extract
\[
g=(a,m),\quad a=ga_0,\quad m=gm_0,
\]
so the equation forces `g|N`, `(a_0,m_0)=1`, and with `K=N/g`,
\[
a_0b+m_0f=K.
\]
Important bookkeeping: `(\mu*\mu)(gm_0)` must remain intact. It is not legal to factor it across `g,m_0`, since `g` and `m_0` can share a prime when `m` has square prime factors.

For fixed `(g,a_0,m_0)`, parameterize the solutions by
\[
f\equiv K\overline{m_0}\pmod{a_0},\qquad b=(K-m_0f)/a_0.
\]
Poisson summation in the smooth `f` variable has natural dual length
\[
H_g\asymp \frac{a_0}{F}\asymp\frac{AM}{gN}.
\]
The `h\ne0` phase is
\[
e\!\left(\frac Ng h\frac{\overline{m_0}}{a_0}\right).
\]
After standard smooth multivariable separation, the arithmetic coefficient arrays are supported on lengths
\[
H_g,\quad M_0=M/g,\quad A_0=A/g,
\]
and Bettin–Chandee applies with `theta=N/g`.

## Primary Bettin–Chandee interface

S. Bettin and V. Chandee, *Trilinear forms with Kloosterman fractions*, Advances in Mathematics 328 (2018), 1234–1262, DOI 10.1016/j.aim.2018.01.026; arXiv:1502.00769. The primary source's Theorem 1 (arXiv v1 p.2; equation (1.2), published near the start of the article) states for arbitrary dyadic coefficient arrays and `vartheta !=0`
\[
\mathcal B(M,N,A)\ll \|\alpha\|_2\|\beta\|_2\|\nu\|_2
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+\varepsilon}(M+N)^{1/4}
+(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}\right),
\]
under `(m,n)=1`; coefficients are otherwise arbitrary. In the Route125 map the theorem's trilinear `A` is the `h`-length `H_g`, its `M,N` are `M_0,A_0`, and `vartheta=N/g`. Then
\[
\frac{|\vartheta|H_g}{M_0A_0}\asymp1,
\]
so the conductor factor is harmless.

Poisson contributes the normalization `F/a_0 ~ H_g^{-1}`. With L2 norms of lengths `H_g,M_0,A_0`, the two BC terms become, up to `N^{o(1)}`,
\[
H_g^{-1}(H_gM_0A_0)^{17/20}(M_0+A_0)^{1/4},
\]
\[
H_g^{-1}(H_gM_0A_0)^{7/8}[H_g(M_0+A_0)]^{1/8}.
\]
Writing `A=N^alpha`, `M=N^beta` gives
\[
E_1=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20},
\]
\[
E_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta).
\]
The gcd powers are respectively
\[
g^{-9/5+o(1)},\qquad g^{-15/8+o(1)},
\]
so the full `g|N` sum is absolutely summable even with divisor-log losses. This independently reconstructs the Route125 off-zero polygon.

Exact rational checks:
- `(alpha,beta)=(1/2,1/2)` gives `(E1,E2)=(39/40,15/16)`;
- at `alpha=1/2`, `E1=1` first occurs at `beta=10/19`, while `E2=1` occurs later at `beta=9/16`;
- hence for `A~N^{1/2}`, the BC off-zero region is `M<N^{10/19-epsilon}`.

When `alpha+beta<1-delta`, `H_g<<N^{-delta}` and all nonzero Poisson modes are rapidly negligible from smooth Fourier decay. For `H_g>=1`, dyadic `h`-bands below the top frequency are no worse than the top band; the number of bands is logarithmic.

## Blind zero-frequency formula

The Poisson zero mode before any Möbius estimate is
\[
Z_g^{(0)}=-\sum_{(a_0,m_0)=1}\mu(ga_0)(\mu*\mu)(gm_0)\frac1{a_0}
\int \Phi_g(a_0,m_0,f)\,df,
\]
where `Phi_g` contains the smooth box weights and `log b log f/log(gm_0f)`, with `b=(K-m_0f)/a_0`.

Use the exact continuous change of variables
\[
u=\frac{mf}{N}=\frac{m_0f}{K},\qquad f=\frac{Ku}{m_0},\qquad b=\frac{K(1-u)}{a_0},\qquad df=\frac K{m_0}\,du.
\]
Then
\[
\log(mf)=\log(Nu)
\]
exactly, and
\[
Z_g^{(0)}=-K\sum_{(a_0,m_0)=1}
\frac{\mu(ga_0)(\mu*\mu)(gm_0)}{a_0m_0}
\int \Psi_g(u;a_0,m_0)\,du.
\]
On a central/macroscopic share, `u` is confined to a smooth compact/polylog-thick subinterval of `(0,1)`, so `log(Nu)~log N`; derivatives of the normalized amplitude cost at most controlled polylogarithms. The zero mode is therefore genuinely a harmonic Möbius-type problem, not another reciprocal-fraction term.

## Blind whole-box recombination verdict

**Conditional lemma (blind verdict).** Suppose a zero-mode theorem holds uniformly for every lifted smooth box in the same central/macroscopic geometry, after the complete `g|N` and coprimality families are restored, with
\[
Z^{(0)}_{A,B,M,F}(N)=o(N/\log N)
\]
(or the stronger arbitrary-log plus power bound proposed in parent Route128). Then combining it with the above off-zero bound gives a **complete smooth-box deletion** on every fixed-margin cell satisfying `E1<1,E2<1`. In particular at `A~N^{1/2}`, every lifted box with `M<N^{10/19-epsilon}` is `o(N/log N)`.

I find no third Poisson component: after exact Poisson, the box is zero mode + nonzero modes + rapidly decaying frequency tail. The possible hidden gaps are bookkeeping interfaces, not an additional analytic mode. They must be checked as follows.

### Hidden-gap checklist before unblinding

1. **Dyadic partition.** Lifting and smooth partitioning `m,f` creates only polylogarithmically many boxes/integral separation pieces. A fixed power saving in the strict BC polygon and an arbitrary-log zero-mode bound absorb these counts.
2. **Log-lift identity.** Exact only for `y>1`; no replacement by an asymptotic identity is allowed.
3. **`y=1`.** This atom is excluded from the log-lift but is directly `O(tau(N-1) log N)=N^{o(1)}` for the original `ab=N-1` block, hence negligible relative to `N/log N`.
4. **Macroscopic share.** The claimed whole-box theorem is only for the post-endpoint central region where `y=mf` is at least `N/log^C N` (and similarly the `ab` share is non-tiny), so `log(mf)~log N` and normalized amplitude derivatives stay polylogarithmic. Truly tiny-share endpoints need their separate certified endpoint treatment and are not silently covered by this statement.
5. **Gcd layer.** `g|N`; `(a_0,m_0)=1`; `(mu*mu)(gm_0)` stays intact. Off-zero `g` powers `-9/5,-15/8` are summable. A valid zero-mode theorem must likewise include the full `g` family, not just `g=1`.
6. **Amplitude separation.** After scaling the smooth `f`-integral/Fourier transform, the normalized amplitude is a smooth compactly supported function of `a_0/A_0,m_0/M_0,h/H_g` and share parameters. Standard Fourier/Mellin separation gives a superposition of product coefficient arrays with polylog/`N^{o(1)}` total variation. This must be stated; BC does not accept an arbitrary inseparable tri-variable amplitude for free.
7. **Poisson tail / sign of h.** Truncate by rapid Fourier decay and dyadically separate `|h|`; positive and negative frequencies are treated separately. No leftover frequency mass appears.
8. **Outer target/share counts.** The fixed even `N` never moves. Summing dyadic share boxes costs only polylog factors; a claim that averages `N` would be invalid.

**Blind conclusion before reading G301/G302:** if the zero-mode estimate is genuinely uniform with items 1–8 restored, then yes—off-zero + zero mode is the whole lifted smooth box in the strict BC polygon. The remaining Route125 obstruction is then the nonzero-frequency large-`M`/short-`f` region beyond the BC boundary, not a hidden third term. Goldbach remains OPEN.

## Unblinding status

`G301/G302`: NOT YET READ at the blind checkpoint above.

---

## Post-unblinding comparison and hostile audit

Only after the complete blind ledger above had been durably written did G326 read `outputs/G301/{RESULT,TRACE}.md` and `outputs/G302/{RESULT,TRACE}.md`.

### G301 comparison

G301 independently chose the reciprocal Poisson orientation in `b` rather than `f` and recovered exactly the same exponent functions

\[
E_1=\frac7{10}(\alpha+\beta)+\frac14\max(\alpha,\beta)+\frac3{20},
\qquad
E_2=\frac78(\alpha+\beta)+\frac18\max(\alpha,\beta),
\]
with `(39/40,15/16)` at the square-root box and the binding `beta=10/19` boundary at `alpha=1/2`.

Its final result also makes the same gcd correction already present in the G326 blind derivation: `(mu*mu)(gm_0)` cannot be factored multiplicatively across `g,m_0`. Keeping it intact and using its L2 divisor bound leaves exact geometric gcd powers `g^-9/5` and `g^-15/8`, which are absolutely summable after the `tau(g)` cost. Thus the off-zero ledgers agree independently.

### G302 comparison

G302's exact zero-mode substitution is the same one in the blind G326 ledger:

`u=mf/N`, hence `mf=Nu`, `f=Ku/m_0`, `b=K(1-u)/a_0` and `df=K/m_0 du`.

It expands `(a_0,m_0)=1` exactly and exposes one long coprime Möbius harmonic sum before taking absolute values on the `kappa=mu*mu` side. The proposed estimate is

\[
Z^{(0)}\ll_J NL^{-J}+N^{31/32+o(1)}.
\]

### Primary-source check of the only analytic zero-mode input

G326 independently inspected the project-retained primary scan of H. Siebert and D. Wolke, *Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), Korollar 1, p.328. The printed corollary is the maximal all-residue Möbius Bombieri–Vinogradov estimate

\[
\sum_{k\le x^{1/2}/(\log x)^B}\max_l\max_{y\le x}
\left|\sum_{n\le y,\ n\equiv l\ (k)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]

There is no reduced-residue hypothesis. Taking the single nonnegative `k=1` term is therefore legal and supplies the arbitrary-log maximal Mertens bound used by G302.

The internal coprime lemma was also checked. The semigroup identity

\[
\mu(n)1_{(n,Q)=1}
=\sum_{\ell r=n,\ \ell\in\langle p:p\mid Q\rangle}\mu(r)
\]
is exact. The small-`ell` reciprocal semigroup mass is only polylogarithmic, while the large-`ell` Rankin tail is `X^-1/4 N^o(1)` when `X` is a fixed power of `N`. The `kappa` harmonic side costs only powers of `L` because `|kappa(n)|<=2^omega(n)<=tau(n)`.

With `G=D=N^(1/16)`, small `g,d` leave the long Möbius variable of length at least `N^(3/8)L^-B0` and coprimality parameter at most `N^(1/8)`. The `d>D` tail gives `N^-1/32`; for `g>G`, the exact zero-mode prefactor `1/g` and Rankin give `N^-1/32+o(1)`. I found no omitted gcd or divisor family in this ledger.

### Independent finite checker after unblinding

A self-contained G326 checker independently verified:

- the vector-valued log-lift identity;
- the coprime Möbius expansion;
- the gcd-reduced equation `a_0 b+m_0 f=N/g`;
- the exact rational `u=mf/N` substitution

on 28,511 positive-solution tuples for even `20<=N<=80` over the tested factor ranges. Output:

`PASS log-lift/coprime/u-substitution tuples 28511`.

This is only an algebra/sign guardrail, not proof of the infinite estimate. The exact checker is preserved as `outputs/G326/check_route125_box_algebra.py` and reran successfully before freeze.

## Final whole-box audit

The blind eight-item hidden-gap checklist survives unblinding:

1. dyadic and smooth separation families are only polylog/subpower;
2. the log lift is exact for `y>1`;
3. `y=1` is direct `N^o(1)` and is also outside the central macroscopic box;
4. Route117 supplies the required macroscopic additive-share restriction with arbitrary-log endpoint error;
5. all gcd layers are present, with intact `(mu*mu)(gm_0)`;
6. the off-zero smooth amplitude is legally separable into product coefficient arrays with `L^O(1)N^o(1)` total mass;
7. positive/negative `h` and the rapidly decaying Poisson tail are restored;
8. `N` remains fixed and all outer share counts are only polylogarithmic.

Therefore zero mode + material nonzero modes + rapid Fourier tail really is the complete lifted smooth box. There is **no hidden third term** after G302's zero-mode deletion.

The precise promoted statement is local/dyadic: on every fixed-margin central/macroscopic cell with `E1<1,E2<1`, the complete lifted box is `o(N/log N)`. At `A~N^1/2` this covers `M<N^(10/19-epsilon)`, including `M~N^1/2`.

The statement must not be inflated into global closure. The exact BC boundary, the large-`M`/short-`f` off-zero sector beyond it, tiny-share endpoint boxes before Route117 excision, and any Route111 cells not mapped into the positive polygon remain outside this result. Goldbach remains OPEN.

## Final classification before freeze

- Route125 blind off-zero reconstruction: proved + primary-source Bettin–Chandee attachment;
- G302 zero-mode lemma: survives G326 independent hostile audit;
- “off-zero + zero still not whole box” feared gap: not found / refuted for the stated smooth central boxes;
- complete strict-BC lifted smooth-box theorem: proved from the two components;
- global Route111/H1 closure: open;
- Goldbach: OPEN.

## Freeze ledger

- pre-write `outputs/G326`: absent;
- owned files: `RESULT.md`, `TRACE.md`, `check_route125_box_algebra.py`;
- RESULT SHA-256: `edae259d8540772465ac570a5c2cf348596228af923b13b8c43ca03211f2ae34` (matched PowerShell `Get-FileHash`, `certutil`, and Python `hashlib` on the exact 17,463 bytes);
- RESULT read-only freeze: `ReadOnly, Archive`, hash unchanged immediately after freeze;
- checker SHA-256: `c5cd4ffb22d59c5376b3b498ddaca77b9b4b19306a3ecc679ca070a4880d1f4c`; final pre-freeze rerun: PASS on 28,511 tuples plus exact exponent/gcd checks;
- `git diff --check -- outputs/G326`: clean;
- G326 write scope: exactly `RESULT.md`, `TRACE.md`, `check_route125_box_algebra.py`, all under `outputs/G326`;
- scoped secret scan: zero findings;
- durable child completion: `completed` for `goldbach-g326-260830`, with completion ref `file:outputs/G326/RESULT.md#sha256=edae259d8540772465ac570a5c2cf348596228af923b13b8c43ca03211f2ae34`.
