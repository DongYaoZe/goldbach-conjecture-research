# G764 RESULT — exact support-level bridge from Li–Liu semiprimes to Route135/BC components

Date: 2026-09-01
Durable child label: `goldbach-g764-260901`
Logical session: `s_984b0643bd02e1e3fbbcff74`

## Verdict

**A literal bridge exists only at the pre-Route135 algebraic level. There is no current theorem-level bridge that lets Route135/Bettin–Chandee delete the positive Li–Liu semiprime branch.**

For a fixed sufficiently large adversarial even target `N`, write a Li–Liu representation as

\[
N=p+rq,
\]

where `p,q` are prime and `r=1` or prime. For a genuine semiprime branch, `r<q` and at `a=1.9`

\[
r\le q^{9/10}
\iff
r\le (rq)^{9/19},\qquad q\ge (rq)^{10/19}.
\]

Because Li–Liu work on the truncated Goldbach sequence `rq=N-p>\varepsilon N`, this becomes the familiar macroscopic corridor

\[
r\le N^{9/19+o(1)},\qquad q\ge N^{10/19+o(1)}.
\]

The exact project-side embedding is the following. The Route116 hard face is

\[
(\Lambda\oplus\nu_R)(N)
 =\sum_{x+y=N}\Lambda(x)\nu_R(y),
\qquad
\nu_R(y)=\mu(y)1_{s_R(y)\le R}.
\]

On the Li–Liu Proposition-4.1 certified semiprime support one has

\[
N^{4/53}\le r<N^{9/19-\varepsilon},
\]

so both `r,q` exceed the subpower cutoff `R` for large `N`; hence `s_R(rq)=1` and

\[
\nu_R(rq)=\mu(rq)=+1.
\]

Thus the `\Lambda(p)`-weighted Li–Liu certified semiprimes are indeed a **positive sub-support of the pre-Route135 Route116 face**.

That exact overlap does **not** survive as a Route135 smooth-box deletion. Two independent tuplewise obstructions intervene.

1. **First additive share.** Route125/135 expands
   \[
   \Lambda(p)=\sum_{ab=p}\mu(a)\log b.
   \]
   For prime `p`, the only nonzero placement is
   \[
   (a,b)=(1,p),
   \]
   because `(p,1)` carries `\log1=0`. Therefore the literal Li–Liu prime support sits at project `A=1`, whereas Route135 is a theorem for central/macroscopic boxes with
   \[
   A\ge N^{1/2}(\log N)^{-B_0}.
   \]
   A Route135 central `A\asymp N^{1/2}` box is not a subset of the Li–Liu prime representations.

2. **Second additive share.** Route125 logarithmically lifts
   \[
   \mu(y)=-\frac1{\log y}\sum_{mf=y}(\mu*\mu)(m)\log f.
   \]
   For `y=rq`, putting `\kappa=\mu*\mu`, the physical semiprime is represented by the simultaneous signed placements
   \[
   (m,f)=(1,rq),\quad(r,q),\quad(q,r),
   \]
   with normalized coefficients
   \[
   -1,\qquad
   \frac{2\log q}{\log(rq)},\qquad
   \frac{2\log r}{\log(rq)}.
   \]
   They sum exactly to `+1`. The attractive placement `m=r,f=q` is not the physical semiprime by itself. The companion placement `m=q,f=r` lies in the **large-`M`/short-`f` exterior** precisely where Route135 does not apply, and its coefficient can be a fixed positive proportion of the full weight (near the `9/19`–`10/19` edge it tends to `18/19`).

Consequently the shared rational `10/19` does not identify theorem variables. On the Li–Liu side it is the exponent of a **physical large prime factor** forced by `r\le q^{9/10}`. On Route135 it is the Bettin–Chandee frontier for the **log-lift divisor length `M` when an independent first-share Möbius divisor has length `A\asymp N^{1/2}`**. Specializing the first share to the actual Li–Liu prime forces `A=1`, so even the mechanism producing the Route135 `10/19` wall is absent on the literal tuple.

Therefore a statement of the form

> “Li–Liu supplies positive mass with `q\ge N^{10/19}` and Route135 deletes the `10/19` region, hence the remaining mass is prime-prime”

is **refuted**.

The reusable result of G764 is a precise obstruction certificate and an exact interface for any future bridge. Goldbach remains **OPEN**.

---

## 1. Primary sources and project inputs

No target averaging is used anywhere in this audit.

### Li–Liu primary source

Jiamin Li and Jianya Liu, *Theorem `(1+1.9)` on the Goldbach Conjecture*, arXiv:2606.05224v2. The primary TeX read directly in this task is

`outputs/G751/primary/v2/1+1.9v2.tex`

with SHA-256

`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

Their Theorem 1.1 states, for every sufficiently large even `N`,

\[
D_{1,1.9}(N)>0.0004\,C(N)\frac{N}{\log^2N},
\]

where `D_{1,a}(N)` counts

\[
N=p+rq,\qquad r\le q^{a-1},
\]

with `p,q` prime and `r=1` or prime.

### Bettin–Chandee primary source

Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, Theorem 1 (`thm:boundTri`). The primary TeX read directly is

`outputs/G55/bettin_chandee_primary.tex`

with SHA-256

`6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.

It bounds trilinear sums

\[
\mathcal B(M,N,A)
=\sum_{a,m,n\atop(m,n)=1}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\overline m}{n}\right),
\qquad \vartheta\ne0,
\]

with arbitrary dyadic coefficient sequences. It is an exponential-sum theorem. It is not a positive semiprime-count theorem.

### Hostile-certified project interfaces used

- Route116: `synthesis/PARENT_ROUTE_116_centered_nonboundary_prime_selector_candidate.md`, SHA-256 `b0715d4554c9390c11117c47ca9dffd92c1b09c20881475ea467eb0667e0a952`.
- Route118: `synthesis/PARENT_ROUTE_118_selector_compression_and_two_sign_TypeII_target.md`, SHA-256 `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`.
- Route121: `synthesis/PARENT_ROUTE_121_q1_selector_projection_and_centered_core_unification.md`, SHA-256 `821b316fb705ba603c24aab7bad33fd54ee7635d54fbe5ac47df1e783866e871`.
- Route125: `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`, SHA-256 `353b9bb5db297026a632df367fc4c7d6c4829ac9a7f8602ca799938e681ba085`.
- Route135: `synthesis/PARENT_ROUTE_135_complete_log_lift_BC_smooth_box_theorem.md`, SHA-256 `024cd34b8d0c0bffa2161c9d5b1d18cc1ae04ae22444fe38c212a4cfdd38c153`.

Unfinished sibling G759/G760 outputs were read **only after the independent derivation below was complete**, and only as provisional corroboration. Neither had a frozen `RESULT.sha256` at the time of this audit, so neither is used as proof evidence.

---

## 2. Exact Li–Liu branch and one-count structure

Fix one even target `N`. Write `p` for the designated Goldbach prime and

\[
y=N-p.
\]

For `1<a<2`, a genuine semiprime representation has a unique ordered factorization

\[
y=rq,\qquad r<q,
\]

because `r\le q^{a-1}<q`. Thus the source count has the exact disjoint decomposition

\[
D_{1,a}(N)=D_{\rm prime}(N)+D_{\rm semi}^{(a)}(N).
\]

This is a one-count in the physical prime `p`: the same representation is not to be recounted under several divisor placements created later by a convolution identity.

For `a=19/10`,

\[
r\le q^{9/10}
\iff
r^{10}\le q^9.
\]

Since `y=rq`, this is equivalent to

\[
r^{19}\le y^9
\iff r\le y^{9/19},
\]

and equivalently

\[
q=y/r\ge y^{10/19}.
\]

This `9/19`–`10/19` split is physical factor geometry and nothing more.

---

## 3. The exact Li–Liu pointwise sieve weight

Li–Liu define

\[
\mathscr A=\{N-p:p<(1-\varepsilon)N,\ p\text{ prime}\}.
\]

Every `y\in\mathscr A` therefore satisfies `y>\varepsilon N`.

Their fundamental Proposition 4.1 uses

\[
\tau=\frac{a-1}{a}-\varepsilon
\]

and the pointwise weight

\[
\begin{aligned}
w_{\alpha,\tau}(y)=
&\ 1_{P^-(y)\ge N^\alpha}
-1_{\Omega(y)=2}1_{P^-(y)\ge N^\tau}\\
&+1_{\Omega(y)\ge3}1_{P^-(y)\ge N^\tau}
-1_{\Omega(y)\ge3}1_{P^-(y)\ge N^\alpha}.
\end{aligned}
\]

The source's case analysis is exact:

- `P^-(y)<N^alpha`: weight `0`;
- `N^alpha<=P^-(y)<N^tau` and `Omega(y)=2`: weight `+1`;
- same least-prime interval and `Omega(y)>=3`: weight `0`;
- `P^-(y)>=N^tau` and `y` prime: weight `+1`;
- `P^-(y)>=N^tau` and `Omega(y)>=2`: weight `0`.

Thus

\[
\sum_{y\in\mathscr A}w_{\alpha,\tau}(y)
=
D_{\rm prime}^{\mathscr A}(N)
+D_{\rm semi}^{\mathscr A,[\alpha,\tau)}(N)
\]

exactly, while

\[
D_{1,a}(N)\ge\sum_{y\in\mathscr A}w_{\alpha,\tau}(y)
\]

is one-sided.

For `a=1.9`, the optimized parameters later used are

\[
\alpha=\frac4{53},\qquad
\beta=\frac4{33},\qquad
\gamma=\frac3{11},\qquad
\tau=\frac9{19}-\varepsilon.
\]

Therefore the semiprimes positively certified at the earliest branch-labelled stage have

\[
N^{4/53}\le r<N^{9/19-\varepsilon},
\qquad
q>\varepsilon N^{10/19+\varepsilon}.
\]

Both prime factors are fixed-power large, hence `>R=exp((log log(3N))^3)` for sufficiently large `N`.

This distinction matters: the **full** `D_{1,1.9}` semiprime branch can include smaller `r`; the published positive certificate that one can cleanly label before Buchstab expansion uses the narrower `[N^{4/53},N^{9/19-eps})` branch.

---

## 4. The later Li–Liu weighted certificate and inequality directions

Li–Liu's sharpened Proposition 4.3 gives

\[
\begin{aligned}
4D_{1,a}(N)\ge{}&3G_1+G_2-4G_3-G_4-G_5+G_6+G_7\\
&-2G_8-G_9-G_{10}-G_{11}-G_{12}+O(N^{1-\alpha}).
\end{aligned}
\]

The exact supports are:

\[
G_1=S(\mathscr A;\mathscr P(N),N^\alpha),
\qquad
G_2=S(\mathscr A;\mathscr P(N),N^\beta),
\]

\[
G_3=\sum_{N^\tau\le \ell\le N^{1/2}\atop(\ell,N)=1}
 S(\mathscr A_\ell;\mathscr P(N),\ell),
\]

\[
G_4=\sum_{N^\alpha\le \ell\le N^{1/3}\atop(\ell,N)=1}
 S(\mathscr A_\ell;\mathscr P(N),N^\alpha),
\]

\[
G_5=\sum_{N^\alpha\le \ell\le N^\gamma\atop(\ell,N)=1}
 S(\mathscr A_\ell;\mathscr P(N),N^\alpha),
\]

\[
G_6=\sum_{N^\alpha\le \ell_1\le \ell_2\le N^\beta\atop(\ell_1\ell_2,N)=1}
 S(\mathscr A_{\ell_1\ell_2};\mathscr P(N),N^\alpha),
\]

\[
G_7=\sum_{N^\alpha\le \ell_1\le N^\beta\le \ell_2\le N^\gamma\atop(\ell_1\ell_2,N)=1}
 S(\mathscr A_{\ell_1\ell_2};\mathscr P(N),N^\alpha),
\]

\[
G_8=\sum_{N^\gamma\le \ell_1\le \ell_2\le(N/\ell_1)^{1/2}\atop(\ell_1\ell_2,N)=1}
 S(\mathscr A_{\ell_1\ell_2};\mathscr P(N\ell_1),\ell_2),
\]

\[
G_9=\sum_{N^\alpha\le \ell_1\le N^{1/3}\le \ell_2\le(N/\ell_1)^{1/2}\atop(\ell_1\ell_2,N)=1}
 S(\mathscr A_{\ell_1\ell_2};\mathscr P(N\ell_1),\ell_2),
\]

\[
G_{10}=\sum_{N^\beta\le \ell_1\le N^\gamma\le \ell_2\le(N/\ell_1)^{1/2}\atop(\ell_1\ell_2,N)=1}
 S\!\left(\mathscr A_{\ell_1\ell_2};\mathscr P(N\ell_1),(N/\ell_1\ell_2)^{1/2}\right),
\]

with `G11,G12` the corresponding four-extracted-prime Buchstab pieces in the source's `alpha/beta/gamma` ranges.

The sign directions are not optional:

| master coefficient | terms | legal analytic direction |
|---|---|---|
| positive | `G1,G2,G6,G7` | lower-bound sieve, using lower weights `lambda_l^-` |
| negative | `G3,G4,G5,G8,G9,G10,G11,G12` | upper bound, using upper weights `lambda_l^+` and/or Chen switching/Buchstab upper treatment |

The source's well-factorable linear-sieve inequalities have the form

\[
S(\mathscr B,\mathscr P,z)
\le XV(z)\{F(\log Q/\log z)+E\}
+\sum_l\sum_{d\mid P(z)}\lambda_l^+(d)r(\mathscr B,d),
\]

and

\[
S(\mathscr B,\mathscr P,z)
\ge XV(z)\{f(\log Q/\log z)+E\}
+\sum_l\sum_{d\mid P(z)}\lambda_l^-(d)r(\mathscr B,d).
\]

The final lower bound is therefore a pooled **one-sided sieve certificate**, not an exact branchwise signed identity. Prime and semiprime labels have already been merged into the same scalar `+1` at Proposition 4.1. One cannot attach a signed Route135 estimate to the final scalar `0.0004` and then recover the lost branch label.

---

## 5. Exact bridge to the project hard face

Route116 reduces the relevant project obstruction to

\[
\mathcal P_R(N)
=(\Lambda\oplus\nu_R)(N)
=\sum_{x+y=N}\Lambda(x)\nu_R(y)+o(N/\log N),
\]

with

\[
\nu_R(y)=\mu(y)1_{s_R(y)\le R},
\qquad
s_R(y)=\prod_{\ell\mid y,\ \ell\le R}\ell.
\]

Take a Li–Liu Proposition-4.1 semiprime

\[
y=rq,\qquad N^{4/53}\le r<N^{9/19-\varepsilon}.
\]

For sufficiently large `N`, `r,q>R`. Hence

\[
s_R(rq)=1,
\qquad
\nu_R(rq)=\mu(rq)=+1.
\]

If the first share is the Li–Liu prime `p=N-rq`, then

\[
\Lambda(p)\nu_R(rq)=\log p.
\]

Thus there is a genuine exact **support-level overlap before the Route125 transform**:

\[
\boxed{(p,r,q)\text{ in the certified Li–Liu semiprime branch}
\Longrightarrow
(p,rq)\text{ is a positive atom of }\mathcal P_R(N).}
\]

This is the strongest literal support bridge G764 finds.

It is not yet a useful upper bound for that positive atom set because Route116/118/121 preserve a signed Möbius aggregate, whereas Li–Liu needs a nonnegative branch count.

---

## 6. First-share obstruction: the physical prime forces `A=1`

Route121 identifies the `q=1` hard core as

\[
\sum_{ab+y=N}\mu(a)\mu(y)\log b.
\]

Route125 then applies the second-share log lift and obtains smooth boxes of

\[
\mathcal S_{A,B,M,F}(N)
=-\sum_{ab+mf=N}
\mu(a)\kappa(m)
\frac{\log b\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu.
\]

Now specialize the physical first additive share to the Li–Liu prime `p`:

\[
ab=p.
\]

Since `p` is prime, the divisor pairs are

\[
(a,b)=(1,p),(p,1).
\]

Their weights in `\mu(a)\log b` are respectively

\[
\log p,\qquad -\log1=0.
\]

Therefore

\[
\boxed{a=1\text{ is the only nonzero first-share placement on the physical Li–Liu prime support}.}
\]

In dyadic language the literal support has

\[
A=1,\qquad \alpha_{\rm proj}=0.
\]

But Route135 assumes a central/macroscopic first divisor length

\[
A\ge N^{1/2}(\log N)^{-B_0}.
\]

So a Route135 `A\asymp\sqrt N` box does not contain any nonzero tuplewise contribution after the first share has been fixed to a prime.

This is not a technical boundary loss. It is a support identity.

### Consequence for the BC frequency

After gcd extraction `g=(a,m)` Route125 has nonzero Poisson frequency length

\[
H\asymp \frac{AM}{gN}.
\]

On the literal prime specialization `a=A=1`, necessarily `g=1`, and every divisor `m\mid rq<N` satisfies `M<N`. Thus

\[
H\asymp M/N<1.
\]

There is no material nonzero-frequency family on which the Route135 Bettin–Chandee `10/19` calculation could act. The `10/19` wall is created in the **central `A\asymp N^{1/2}` transformed convolution**, not on the literal `p`-prime tuple.

This does not prove the `A=1` endpoint contribution small; it proves the opposite strategic point: **Route135 is simply not the theorem for that endpoint.**

---

## 7. Second-share obstruction: one semiprime becomes three signed placements

Let

\[
y=rq
\]

with distinct primes `r<q`. For

\[
\kappa=\mu*\mu
\]

one has

\[
\kappa(1)=1,
\qquad
\kappa(r)=\kappa(q)=-2,
\qquad
\kappa(rq)=4.
\]

Route125 uses the exact identity

\[
\mu(y)=-\frac1{\log y}\sum_{mf=y}\kappa(m)\log f.
\]

The four divisor pairs of `rq` give

\[
\begin{array}{c|c|c}
(m,f)&\kappa(m)&-\kappa(m)\log f/\log(rq)\\
\hline
(1,rq)&1&-1\\
(r,q)&-2&2\log q/\log(rq)\\
(q,r)&-2&2\log r/\log(rq)\\
(rq,1)&4&0
\end{array}
\]

and therefore

\[
-1+\frac{2\log q}{\log(rq)}+\frac{2\log r}{\log(rq)}=1=\mu(rq).
\]

After multiplying by the prime-side factor `\Lambda(p)=\log p`, the physical positive semiprime atom `+\log p` is exactly

\[
-\log p
+2\log p\frac{\log q}{\log(rq)}
+2\log p\frac{\log r}{\log(rq)}.
\]

This is the required weight-by-weight map.

### Placement geometry

On the Li–Liu macroscopic corridor:

- `(m,f)=(r,q)` has `M=r\le N^{9/19+o(1)}` and a long `f=q`;
- `(m,f)=(q,r)` has `M=q\ge N^{10/19+o(1)}` and a short `f=r`;
- `(m,f)=(1,rq)` is a separate negative placement.

The Route135 theorem at `A\asymp N^{1/2}` closes only the strict BC polygon, in particular `M<N^{10/19-\delta}` for fixed margin. It explicitly does not close the large-`M`/short-`f` exterior.

Hence even in a hypothetical setting where the first-share `A` obstruction were repaired, the physical semiprime cannot be identified with the attractive `m=r` slice. Its exact reconstruction forces the companion `m=q` slice.

Near the physical endpoint

\[
\log_N r\to 9/19,
\qquad
\log_N q\to10/19,
\]

its normalized coefficient tends to

\[
\frac{2(9/19)}{1}=\frac{18}{19},
\]

so the uncontrolled placement is not a negligible tail.

---

## 8. Where the two appearances of `10/19` come from

The two rational exponents arise from different equations.

### Li–Liu

For `a=1.9`,

\[
\tau=\frac{a-1}{a}-\varepsilon=\frac9{19}-\varepsilon.
\]

The positive semiprime support has `r<N^tau`; since `rq>eps N`,

\[
q>\varepsilon N^{1-\tau}
=\varepsilon N^{10/19+\varepsilon}.
\]

So `10/19` is a physical-factor exponent.

### Route135

Write the project dyadic lengths

\[
A=N^{\alpha_{\rm proj}},
\qquad
M=N^{\beta_{\rm proj}}.
\]

After gcd extraction and Poisson, Bettin–Chandee yields the hostile-certified exponent conditions

\[
E_1=\frac7{10}(\alpha_{\rm proj}+\beta_{\rm proj})
+\frac14\max(\alpha_{\rm proj},\beta_{\rm proj})+\frac3{20}<1,
\]

\[
E_2=\frac78(\alpha_{\rm proj}+\beta_{\rm proj})
+\frac18\max(\alpha_{\rm proj},\beta_{\rm proj})<1.
\]

At the independent central first-share length

\[
\alpha_{\rm proj}=1/2,
\]

the first boundary occurs at

\[
\beta_{\rm proj}=10/19.
\]

Thus `10/19` is a transformed exponential-sum frontier conditional on a separate `A\asymp\sqrt N` divisor family.

The equality of the rational numbers is structurally suggestive because the exact log lift can choose the physical large factor as `m`. It is **not** a theorem-variable equality because the lift simultaneously chooses other divisors and because the physical prime collapses the independent `A` coordinate.

---

## 9. Complete variable/interface classification

| Li–Liu object | Route/project object | classification |
|---|---|---|
| fixed even `N` | fixed target `N` | **exact** |
| physical prime `p=N-rq` | first additive share `x=ab` | **exact at share level** |
| `p` prime | `Lambda(p)=sum_{ab=p}mu(a)log b` | **exact**, but only nonzero placement `a=1,b=p` |
| physical complement `rq` | second additive share `y=mf` | **exact at share level** |
| `r` | project log-lift `m` | **not unique**; one placement has `m=r`, another has `m=q`, another `m=1` |
| `q` | project log-lift `m` | **not unique**; can be `m=q` only in one signed placement |
| Li–Liu `tau=9/19-eps` | Route135 `beta_proj` | **unrelated variables** |
| Li–Liu physical `q>=N^(10/19+o)` | Route135 `M>=N^(10/19+o)` | **transform-dependent coincidence only** |
| Li–Liu parameter `beta=4/33` | project `beta_proj=log_N M` | **unrelated** |
| Li–Liu extracted primes `ell_i` in `G_i` | Route125 `a,m` | **unrelated unless a fresh exact transform derives them** |
| Li–Liu sieve moduli / `lambda_l^+,-` | Route125 physical convolution divisors | **unrelated** |
| Li–Liu Chen-switching variable | Route125 Poisson/BC variable | **unrelated without a new derivation** |
| Route125 `g=(a,m),a0,m0,h` | BC trilinear variables | **exact only after gcd split + Poisson** |

A name, symbol, or matching exponent is never enough to move an estimate across these rows.

---

## 10. Why a whole-box signed estimate cannot delete a positive semiprime subset

Route135 proves

\[
\mathcal S_{A,B,M,F}(N)=o(N/\log N)
\]

for a **complete signed smooth box** inside the strict BC polygon. The cancellation uses the physical arithmetic coefficients

\[
\mu(a)\kappa(m)
\]

and the complete transformed support.

The Li–Liu branch to be removed is a nonnegative count of tuples with all of the following restrictions:

- first share `p` prime;
- second share exactly a semiprime `rq`;
- ordered prime factors `r<q`;
- `r\le q^{9/10}`;
- at the clean Proposition-4.1 interface, `N^{4/53}\le r<N^{9/19-eps}`;
- one count per physical `p`.

Restricting a small signed sum to a positive arithmetic sub-support need not leave a small sum. There is no monotonicity implication

\[
|\text{whole signed box}|=o(X)
\quad\Longrightarrow\quad
\text{positive semiprime submass}=o(X).
\]

Indeed, the exact `rq` log-lift already exhibits the cancellation problem locally: one positive physical atom is represented by a negative placement plus two positive placements. Taking an absolute value, deleting one placement, or reusing its sign later changes the identity.

This is precisely the kind of sign loss forbidden by the task protocol.

---

## 11. Normalization and endpoint mismatch

Li–Liu's final theorem is an unweighted representation count at scale

\[
C(N)N/\log^2N.
\]

Route116/125/135 carries a `\Lambda(p)` factor and is stated on a log-weighted scale `o(N/log N)`.

On a fixed macroscopic `p` interval, partial summation can in principle translate `\Lambda(p)` weights into one factor of `log N`. But that does not create the missing support theorem, and it is not globally automatic here:

- Li–Liu only requires `p<(1-eps)N`; it does not impose a lower macroscopic bound on `p` in the definition of `A`;
- Route135 excludes tiny additive-share endpoints from its central theorem;
- the first-share central divisor support has already disappeared when `p` is specialized to a prime.

So a scale comparison alone cannot repair the bridge.

---

## 12. Precise obstruction certificate

A claimed direct Li–Liu-to-Route135 semiprime deletion fails if **any** of the following six items is not repaired. All six fail for the naive bridge.

### O1 — first-share support failure

Physical `p` prime forces the unique nonzero divisor placement `a=1,b=p`, while Route135 requires central `A>=sqrt(N)L^{-B}`.

**Status:** exact obstruction.

### O2 — second-share one-to-many failure

Physical `rq` maps to `(1,rq),(r,q),(q,r)` with coefficients `-1`, `2log q/log(rq)`, `2log r/log(rq)`. No single `M` equals “the semiprime variable”.

**Status:** exact obstruction.

### O3 — exterior-placement failure

The mandatory `m=q,f=r` placement lies at `M>=N^(10/19+o)` and carries fixed-proportion weight; Route135 explicitly excludes that large-`M`/short-`f` region.

**Status:** exact theorem-interface obstruction.

### O4 — positive-subset versus signed-whole-box failure

Route135 bounds signed complete boxes; Li–Liu needs an upper bound for a nonnegative prime/semiprime-restricted submass. No audited monotone localization theorem transfers the estimate.

**Status:** exact logical obstruction to the proposed inference.

### O5 — Li–Liu one-sided sieve-direction failure

The final `G_i` certificate uses lower estimates on positive terms and upper estimates on negative terms. Prime and semiprime labels are merged before those estimates. A signed project estimate cannot be inserted after that merge unless it is first converted into an exact identity or correctly oriented inequality for a named Li–Liu term.

**Status:** exact proof-architecture obstruction.

### O6 — normalization/endpoint failure

Route135 is a log-weighted central theorem; Li–Liu's conclusion is an unweighted global count. A valid bridge must restore endpoint boxes and prove the weight normalization at the same one-sided scale.

**Status:** unresolved interface, not supplied by current Route135.

Together O1–O5 already refute a direct theorem-level bridge; O6 is an additional requirement even after those are repaired.

---

## 13. What a future successful bridge would have to prove

The exact overlap at Route116 means the idea is not vacuous. A future route could still succeed, but it must intervene **before** Li–Liu's branch label and project signs are lost.

A sufficient interface would need all of the following.

1. Start from Proposition 4.1's branch-labelled identity, or from an earlier exact Li–Liu sieve sum, not from the final scalar `0.0004`.
2. Replace the prime indicator/prime sum by a full identity that retains every `a,b` divisor placement and prove a one-sided relation after recombination; do not simply discard `a=1` or manufacture a central `A` shell.
3. For every physical `rq`, keep all three nonzero log-lift placements with the coefficients derived in Section 7.
4. Control the `m=q,f=r` exterior together with the `m=r,f=q` interior and the negative `m=1` placement; an interior-only BC estimate is insufficient.
5. Preserve all Li–Liu `lambda^-`/`lambda^+` inequality directions and every physical `mu/kappa` sign until the theorem that consumes it.
6. After gcd extraction and Poisson, map the actual transformed variables to Bettin–Chandee; never identify `r` or `q` with a BC letter before this step.
7. Restore zero modes, frequency tails, boundary collars, tiny additive-share endpoints, gcd families, and all dyadic boxes.
8. Recombine to an exact or correctly oriented upper bound for the **actual nonnegative Li–Liu semiprime contribution** at scale `o(C(N)N/log^2N)` (or with an explicit constant smaller than the available positive margin).
9. Substitute that bound back into a branch-sensitive Li–Liu certificate and recompute the final numerical constant.
10. Send any apparent Goldbach closure to independent hostile duplicates before promotion.

The neighboring G765 task is naturally aimed at item 8, but G764 itself proves that Route135 alone does not supply it.

---

## 14. Claim-status table

| claim | status |
|---|---|
| Li–Liu theorem `(1+1.9)` with constant `0.0004` | **literature / primary-source checked** |
| `r<=q^(9/10)` iff `r<= (rq)^(9/19), q>=(rq)^(10/19)` | **proved_lemma** |
| Proposition-4.1 branch weight and `N^(4/53)<=r<N^(9/19-eps)` certified semiprime support | **literature / exact source reconstruction** |
| certified Li–Liu semiprime is positive Route116 hard-face support | **proved_lemma** |
| prime first share has only nonzero placement `a=1,b=p` | **proved_lemma** |
| semiprime log lift has the three displayed nonzero signed placements | **proved_lemma** |
| `m=q` placement is Route135 large-`M` exterior near the Li–Liu corridor | **proved_lemma + certified project scope** |
| Route135 can delete the positive Li–Liu semiprime branch | **refuted** |
| numerical `10/19` gives a direct variable identification | **refuted** |
| a future pre-positivity signed bridge could exist after repairing O1–O6 | **open** |
| Goldbach conjecture | **OPEN** |

## Final parent-facing conclusion

The exact support audit does not merely say that the two `10/19` exponents have different names. It identifies exactly what happens to a physical Li–Liu tuple under the project transforms:

\[
\boxed{
(p,r,q)
\longmapsto
(a,b)=(1,p),
\quad
(m,f)=(1,rq),(r,q),(q,r)
}
\]

with weights

\[
\boxed{
\log p\times
\left(
-1,
\frac{2\log q}{\log(rq)},
\frac{2\log r}{\log(rq)}
\right).
}
\]

That map is exact and preserves the one-count only after all placements are recombined. It puts the first share outside Route135 and forces one second-share component into Route135's own `M>=N^(10/19+o(1))` exterior. Hence **no current Route135/Bettin–Chandee smooth-box theorem gives a legal upper bound for the actual positive Li–Liu semiprime mass.**

Goldbach remains **OPEN**.
