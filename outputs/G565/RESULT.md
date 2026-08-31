# G565 RESULT — hostile `m=3`, `N=2^j` top-collar attack: exact 2-adic localization, but the conductor-square covariance survives

Date: 2026-08-31  
Official durable child: `goldbach-g565-260831`  
Logical session: `s_ebe62b6c8b564c9c595715e3`

## Verdict

**PARTIAL POSITIVE STRUCTURAL REDUCTION / NO COMPLETE `m=3` DELETION. M2 and Goldbach remain OPEN.**

G565 specializes the hostile-certified fixed-small proper-projector survivor to the mandatory arithmetic test

\[
m_0=3,\qquad N=2^j,
\]

and starts from the G551 incidence, with the subsequent G558/G559 repairs incorporated:

\[
\boxed{d'\mid 2^j-3kp_1p_2,}
\tag{1}
\]

where

\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2+o(1)},\qquad
P=N^{\beta/2+o(1)},
\qquad \frac47<\beta<\frac7{12},
\tag{2}
\]

\[
D=Q/3,\qquad
K=D/H,\qquad
U=P^2=QH=N^{\beta+o(1)}.
\tag{3}
\]

The correct live dual region is not literally one fixed dyadic `k~K` block: by G559 it is a **near-top subpower/polylogarithmic collar**

\[
\boxed{|k|=K N^{o(1)},}
\tag{4}
\]

with every fixed-power lower-frequency band already negligible.

G565 obtains three exact arithmetic simplifications that are special to the hostile power-of-two target.

1. **Automatic unit support.** Since every critical `d'` is odd, coprime to `3`, and coprime to `N=2^j`, any solution of (1) automatically satisfies
   \[
   \boxed{(kp_1p_2,d')=1.}
   \tag{5}
   \]
   Thus no new nonunit descendant survives inside the divisor incidence.
2. **Exact absence of resonance.** The equality
   \[
   2^j=3kp_1p_2
   \]
   is impossible. G559 in fact proves this more generally for every admissible fixed proper quotient `m_0>1`, because primitive-numerator support has `(N,m_0)=1`.
3. **Exact 2-adic descent.** If
   \[
   t=v_2(k),
   \]
   then `t<j` throughout the live range and, because `p_1,p_2` are odd,
   \[
   \boxed{v_2(2^j-3kp_1p_2)=t.}
   \tag{6}
   \]
   Writing `k=2^t k_0`, `k_0` odd, gives
   \[
   \boxed{
   d'\mid 2^{j-t}-3k_0p_1p_2,
   }
   \tag{7}
   \]
   and the integer on the right is odd and prime to `3`.

Because the G551/G559 absolute incidence estimate is linear in the cardinality of the `k` family, the subfamily

\[
2^T\mid k
\]

costs at most

\[
\boxed{2^{-T}Q^2H(\log N)^{O(1)}}
\tag{8}
\]

at the theorem-facing scale. Consequently, for every requested logarithmic accuracy, choosing `2^T=(\log N)^B` with `B` sufficiently large makes all

\[
v_2(k)\ge T
\]

arbitrary-log negligible. The whole live `m=3` problem may therefore be reduced to

\[
\boxed{v_2(k)=O_A(\log\log N),}
\tag{9}
\]

and in particular the odd-`k` layer `t=0` remains a constant-density critical subfamily.

This is a genuine new localization, but it does **not** create a fixed power on the surviving low-`t` layers. After replacing `j` by `j-t`, (7) has exactly the same conductor-square geometry as (1).

The main-layer character form is schematically

\[
\boxed{
\mathcal M_j
=
\sum_{d\asymp D}^{sf}\frac{\mu(d)}{\phi(d)}
\sum_{\chi\ne\chi_0}
\overline{\chi(2)}^{\,j}\chi(3)
K_\chi P_{1,\chi}P_{2,\chi},
}
\tag{10}
\]

with the exact smooth localizers and coprimalities inherited from the projector/Poisson reduction. Its lengths satisfy the exact fixed-power identity

\[
\boxed{KP^2=DQ=3D^2.}
\tag{11}
\]

Thus the surviving covariance is still at total product length conductor-square. Ordinary same-character Cauchy plus the multiplicative large sieve remains exactly critical.

Even completing the very long `k` character sum by Pólya--Vinogradov does not close the gap. With

\[
|K_\chi|\ll D^{1/2}(\log D)^{O(1)}
\]

and the generic semiprime character energy, one gets only

\[
\boxed{\mathcal M_j\ll D^{3/2+\beta+o(1)},}
\tag{12}
\]

where the desired scale is `D^2`. The residual miss is exactly

\[
\boxed{D^{\beta-1/2}},
\qquad
\beta-\frac12\in\left(\frac1{14},\frac1{12}\right).
\tag{13}
\]

So square-root cancellation in the long top-dual variable by itself is insufficient. Completing that variable also essentially returns to the original short-`h` Gauss/reciprocal coordinate; it does not generate a free new source of cancellation.

Finally, G565 maps the incidence to the closest current convolution theorem. Put

\[
X:=3KU=N^{1+o(1)}.
\]

Then

\[
3K=X^{1/2-\delta+o(1)},
\qquad
U=X^{1/2+\delta+o(1)},
\qquad
\boxed{\delta=\beta-\frac12\in\left(\frac1{14},\frac1{12}\right).}
\tag{14}
\]

Thomas Wright's newly announced *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, arXiv:2608.27732v1 (31 Aug 2026), states in its current abstract a nearly balanced convolution theorem for

\[
0<\delta<\frac1{68}
\tag{15}
\]

at modulus scale `Q=X^{1/2+epsilon}`. This is an important near miss but has **no overlap at all** with (14). The full primary text was not locally cached/auditable during G565, so this source is used only for the advertised abstract-level frontier, not as a positive theorem input.

A Wright-II-shaped theorem valid at `q~X^{1/2}` and extending the imbalance to every fixed

\[
\delta<\frac1{12}
\]

(with the required small-modulus equidistribution for the long semiprime coefficient) would be stronger than necessary and would delete the entire fixed `m=3` component after the principal/gcd bookkeeping. No such current theorem is claimed.

The best direct successor remains a **signed same-character/product-incidence theorem** retaining `mu(d)`, the complete near-top collar, and all gcd descendants. A fixed positive power or arbitrary logarithmic gain suffices.

Goldbach remains **OPEN**.

---

## 1. Certified starting coordinate and G559 repairs

The nonprimitive M2 conductor lifts have been hostile-certified by G517/G535 as the negative proper primitive-projector correction. Route240 further certifies that all proper quotients larger than a polylogarithm are arbitrary-log negligible, leaving fixed small quotients such as `m=3` as genuine live components.

G551 then applies material-frequency Poisson at fixed `m_0`. G558 independently blind-reproduces the transform. G559 hostile-audits it and supplies the final corrected form used here.

After expanding the `h`-coprimality and writing

\[
d=cd',\qquad h=c\ell,
\]

squarefreeness gives the exact surviving sign

\[
\boxed{\mu(d)\mu(c)=\mu(d').}
\tag{16}
\]

The Poisson amplitude is `H/c`, the dual length is

\[
\boxed{K=D/H}
\tag{17}
\]

independently of `c`, and the dual congruence is, up to the harmless Fourier sign convention,

\[
\boxed{d'\mid N-3kp_1p_2.}
\tag{18}
\]

For every requested `A`, G559's corrected live collar can be taken in the form

\[
K(\log N)^{-B(A)}
\lesssim |k|
\lesssim
K(\log N)^{C(A)},
\tag{19}
\]

with lower frequencies and upper Fourier tails arbitrary-log negligible. Thus one must not replace the full live family by a single constant-ratio dyadic block without an additional partition/restoration argument.

G559 also repairs two mode statements:

- `k=0` is exactly absent on every genuine gcd layer;
- the principal character after multiplicative detection is not identically zero because of `1_{(k,d')=1}`, but Möbius inversion plus a second Poisson step bounds the complete principal contribution by
  \[
  QH^2N^{o(1)},
  \]
  a large fixed-power saving relative to `Q^2H`.

These repairs are incorporated throughout G565.

---

## 2. Hostile arithmetic of `m=3`, `N=2^j`

### 2.1 Local coprimality

On the fixed proper quotient `m=3`, the physical modulus is `q=3d`, squarefree. Therefore

\[
(d,6)=1.
\tag{20}
\]

Primitive-numerator support gives `(N,d)=1`, automatic for `N=2^j` once `d` is odd.

Suppose (18) holds. If a prime `r|d'` also divided `k`, `p_1`, or `p_2`, then

\[
3kp_1p_2\equiv0\pmod r,
\]

while (18) would force

\[
2^j\equiv0\pmod r,
\]

contradicting oddness of `r`. Hence (5) holds exactly.

This removes any concern that the top-collar incidence secretly contains a large nonunit subfamily. It does not create cancellation; it merely cleans the theorem interface.

### 2.2 Modulo 3

For every tuple,

\[
2^j-3kp_1p_2\equiv2^j\equiv(-1)^j\pmod3.
\tag{21}
\]

Thus the entire difference is prime to `3`. Every divisor and complementary divisor is automatically prime to `3`.

The fixed multiplier therefore removes one local prime but only by a constant local factor. It does not produce logarithmic or power decay.

### 2.3 Resonance

The equality

\[
2^j=3kp_1p_2
\]

would imply `3|2^j`, impossible. Hence the top-collar divisor problem has no equality singularity.

As G559 notes, the actual reason is more general: an admissible fixed proper quotient `m_0` satisfies `(N,m_0)=1`, while resonance would force `m_0|N`.

---

## 3. Exact 2-adic localization

Let `k\ne0` and

\[
t=v_2(k).
\]

Throughout the live collar,

\[
|k|\ll K N^{o(1)}=N^{1-\beta+o(1)}<N^{1/2-o(1)},
\]

so for sufficiently large `N=2^j`, `t<j`.

Write

\[
k=2^t k_0,
\qquad k_0\text{ odd}.
\]

Since `p_1,p_2` are odd,

\[
2^j-3kp_1p_2
=2^t\left(2^{j-t}-3k_0p_1p_2\right).
\tag{22}
\]

The parenthesis is even minus odd, hence odd. Therefore

\[
\boxed{v_2(2^j-3kp_1p_2)=t.}
\tag{23}
\]

As `d'` is odd, the exact divisor condition is equivalent to

\[
\boxed{d'\mid2^{j-t}-3k_0p_1p_2.}
\tag{24}
\]

This shows that every 2-adic layer is literally another member of the same fixed-target family with a smaller power-of-two exponent.

Now take a threshold `T`. In any interval/collar of total `k`-length `K_*`, the number of integers divisible by `2^T` is

\[
\ll K_*/2^T+1.
\]

The G551/G559 absolute incidence ledger is linear in the number of admitted dual frequencies. Hence, including every gcd branch and smooth factor,

\[
\mathcal C_3(v_2(k)\ge T)
\ll
2^{-T}Q^2H(\log N)^C
+QH\,N^{o(1)}.
\tag{25}
\]

The second term is harmless on every compact M2 strip. Given `A`, choose

\[
2^T\ge(\log N)^{A+C+10}.
\]

Then

\[
\boxed{
\mathcal C_3(v_2(k)\ge T)
\ll_A Q^2H(\log N)^{-A}.
}
\tag{26}
\]

Equivalently, all live mass may be restricted to

\[
\boxed{t\le O_A(\log\log N).}
\tag{27}
\]

No target averaging or Möbius randomness is used.

### Why this does not finish the problem

The odd layer `t=0` has positive density in every live `k` collar. Its incidence is simply

\[
d'\mid2^j-3k_0p_1p_2,
\qquad k_0\text{ odd},
\]

with exactly the same lengths. More generally, every `t=O(log log N)` only changes `k` by a polylogarithmic factor and shifts `j` by `O(log log N)`.

Thus parity gives a useful arbitrary-log tail deletion but no fixed-power improvement in the core.

---

## 4. Complementary divisors and why full Möbius inversion is not a free cancellation

Put

\[
F=2^j-3kp_1p_2.
\]

In the surviving low-`t` region, write

\[
F=2^tF_0,
\qquad F_0\text{ odd},\quad (F_0,3)=1.
\]

The physical divisor `d'` is an odd squarefree divisor of `F_0` in a smooth/dyadic shell around `D/c`. Writing

\[
F_0=d'e
\]

introduces a complementary divisor `e` of comparable polynomial scale in the top collar. Therefore the full identity

\[
\sum_{r|F_0}\mu(r)=0\qquad(|F_0|>1)
\]

does not imply cancellation in the one physical divisor shell: completing the missing divisors merely introduces another central-size shell.

Even on a squarefree integer `F_0`, the pairing `d'\leftrightarrow e` has

\[
\mu(e)=\mu(F_0)\mu(d'),
\]

so the pair cancels only when `mu(F_0)=-1` and reinforces when `mu(F_0)=+1`. There is no fixed-target theorem controlling this sign on the G565 family.

This is not a lower bound for the physical sum. It only rules out the purely formal argument that whole-divisor Möbius inversion automatically makes the central dyadic shell small.

---

## 5. Semiprime structure and the same-character wall

On the main `c=1` layer, multiplicative detection of

\[
3kp_1p_2\equiv2^j\pmod d
\]

gives (10), where

\[
K_\chi=\sum_{k\in\mathcal K}\alpha_k\chi(k),
\qquad
P_{i,\chi}=\sum_{p_i\sim P}\beta_i(p_i)\chi(p_i).
\]

The exact lengths are

\[
K=D/H,\qquad P^2=QH,\qquad KP^2=DQ=3D^2.
\]

In `D`-exponents,

\[
\boxed{K=D^{2-2\beta+o(1)},}
\qquad
\boxed{P=D^{\beta+o(1)}.}
\tag{28}
\]

Thus

\[
2-2\beta\in\left(\frac56,\frac67\right),
\qquad
\beta\in\left(\frac47,\frac7{12}\right).
\]

Each prime variable is longer than `D^{1/2}`; nevertheless ordinary separate character moments do not create a fixed power. On prime moduli `d`, exact character orthogonality already forces the natural second-moment scale for the long `k` polynomial, and the legal same-box semiprime cells similarly saturate the natural semiprime energy at fixed-power level. This is the fixed-small-`m` analogue of the general M2 no-free-lunch architecture.

The outer phase

\[
\overline{\chi(2)}^{\,j}\chi(3)
\tag{29}
\]

has modulus one. Without averaging in `j` it cannot be discarded as “random target phase,” but neither does it improve any absolute character moment. A theorem that exploits it would be a genuinely fixed-target same-character covariance theorem.

### Prime-conductor hostile slice

If `d` itself is prime, then

\[
\mu(d)=-1
\]

is constant. Hence no proof whose only source of cancellation is a random-sign heuristic for the modulus Möbius coefficient can establish the uniform fixed-`m=3` theorem. The phase/semiprime/frequency structure must do real work.

Again this is an architecture warning, not a lower bound for the complete sum.

---

## 6. Completing the long `k` variable is still too weak

For every nonprincipal character modulo `d`, Pólya--Vinogradov gives

\[
|K_\chi|\ll D^{1/2}(\log D)^{O(1)}.
\tag{30}
\]

Treat the semiprime product as one coefficient sequence `b_u`. The multiplicative large sieve gives at power scale

\[
\sum_{d\sim D}\sum_\chi
\left|\sum_{u\sim U}b_u\chi(u)\right|^2
\ll D^2U\,N^{o(1)},
\]

because `U<D^2`. Cauchy for the remaining character family then yields (12):

\[
\mathcal M_j\ll D^{3/2}U^{1/2}N^{o(1)}
=D^{3/2+\beta+o(1)}.
\]

The exact excess is

\[
D^{\beta-1/2},
\]

namely `D^{1/14}` at the lower M2 boundary and tending to `D^{1/12}` at the upper boundary.

Thus even square-root completion of the top dual frequency does not pay the full family ledger.

A multiplicative Fourier completion of `K_chi` into its dual short variable has dual length

\[
D/K=H.
\]

It therefore returns, up to Gauss factors and smooth transforms, to the original short material-frequency coordinate from which G551 started. This is an involutive reorganization of the critical geometry, not a new power saving.

---

## 7. Closest binary-convolution formulation and the 31-Aug-2026 frontier

For theorem comparison, absorb the fixed multiplier `3` into the `k` coefficient and combine the two primes into the semiprime coefficient `b_u`. Let

\[
X:=3KU.
\]

By (3),

\[
X=N^{1+o(1)}.
\]

The two factor lengths are

\[
3K=X^{1-\beta+o(1)},
\qquad
U=X^{\beta+o(1)}.
\]

Writing

\[
\delta=\beta-\frac12,
\]

this is exactly

\[
3K=X^{1/2-\delta+o(1)},
\qquad
U=X^{1/2+\delta+o(1)},
\]

with

\[
\boxed{\frac1{14}<\delta<\frac1{12}.}
\tag{31}
\]

The congruence is

\[
(3k)u\equiv2^j\pmod d,
\qquad d\asymp X^{1/2}.
\tag{32}
\]

Thus the fixed `m=3` incidence is naturally a nearly balanced multiplicative-convolution discrepancy at square-root moduli, but with an imbalance much larger than the currently announced nearly-balanced frontier.

Thomas Wright's arXiv:2608.27732v1 was announced on 31 Aug 2026. Its current public abstract states an arbitrary-log mean discrepancy theorem, for one small-modulus-equidistributed coefficient sequence, in the range

\[
M=X^{1/2-\delta},\qquad N=X^{1/2+\delta},
\qquad 0<\delta<1/68,
\]

at modulus scale `Q=X^{1/2+epsilon}`. It improves the previous `1/112` imbalance cited there.

G565 has

\[
\delta>1/14>1/68,
\]

so there is no overlap. In particular, this same-day preprint does not change the fixed-small-`m` verdict.

The source was not locally cached and the full arXiv page/PDF was unavailable through the present primary-source fetch path; consequently G565 records only the abstract-level advertised theorem and does not rely on uninspected hypotheses for any positive claim.

### A clean sufficient extension

A strong future theorem of the following type would delete fixed `m=3`:

> For every `A>0`, uniformly for fixed `a` coprime to the moduli and for the legal G565 smooth coefficients, if
> \[
> M=X^{1/2-\delta},\quad N_1=X^{1/2+\delta},\quad q\asymp X^{1/2},
> \]
> with `0<delta<1/12-epsilon`, then
> \[
> \sum_{q\asymp X^{1/2}}
> \left|
> \sum_{mn\equiv a\,(q)}\alpha_m\beta_n
> -\frac1{\phi(q)}
> \sum_{(mn,q)=1}\alpha_m\beta_n
> \right|
> \ll_A X(\log X)^{-A}.
> \]

Applied with `m=3k`, `n=u=p_1p_2`, `a=2^j`, this is stronger than the signed `mu(d)` estimate required by G565. The small-modulus equidistribution of the smooth semiprime coefficient is a separate standard input that would have to be verified in a formal attachment.

This formulation also shows quantitatively how far the current theorem is from the G565 core: the announced imbalance threshold must move from `1/68` to at least the hostile M2 range `1/14--1/12`.

---

## 8. Principal, zero, nonunit, and prime-diagonal ledger

The special-target attack does not reopen any previously removed mode.

- **Zero dual frequency:** exactly absent by G559.
- **Exact resonance:** exactly absent, as in Section 2.3.
- **Principal character:** nonzero after the coprimality restriction, but G559 proves it is `QH^2N^{o(1)}`, fixed-power below `Q^2H`.
- **Nonunit incidence:** automatically absent by (5).
- **Prime square/diagonal:** the physical squarefree M2 anatomy excludes `p_1=p_2`; if inserted temporarily during a factorization, its family length is `P` rather than `P^2`, producing a fixed-power loss and hence a negligible component under the same top-collar count.
- **Large proper quotient:** already arbitrary-log negligible by hostile-certified Route237; G565 concerns only the literal fixed quotient `3`.
- **Primitive `m=1`:** not part of this child and remains open.

---

## 9. Weakest exact successor theorem after G565

Let `L=log N`. For each requested `A`, choose the G559 near-top collar

\[
\mathcal K_A=
\left\{k:
K L^{-B(A)}\lesssim|k|\lesssim K L^{C(A)}
\right\},
\]

and after the G565 2-adic deletion restrict further to

\[
v_2(k)<T_A,
\qquad 2^{T_A}=L^{B_2(A)}.
\]

A literal sufficient theorem retaining every gcd branch is

\[
\boxed{
\begin{aligned}
&\sum_{c\ll H}\frac Hc
\sum_{d'\asymp D/c}^{sf}\mu(d')
\sum_{p_1,p_2\asymp P}
\sum_{\substack{k\in\mathcal K_A\\v_2(k)<T_A\\
d'\mid 2^j-3kp_1p_2}}
\alpha_{c,d',k,p_1,p_2}\\
&\hspace{8em}
\ll_A Q^2H L^{-A},
\end{aligned}}
\tag{33}
\]

uniformly for every fixed `j` and every legal Route125 localizer. Any fixed-power improvement is stronger and sufficient.

The main-layer same-character shadow is

\[
\boxed{
\sum_{d\asymp D}^{sf}\frac{\mu(d)}{\phi(d)}
\sum_{\chi\ne\chi_0}
\overline{\chi(2)}^{\,j}\chi(3)
K_\chi P_{1,\chi}P_{2,\chi}
\ll_A D^2L^{-A}.
}
\tag{34}
\]

A theorem only for (34) does not automatically restore all `c>1` descendants; G559's correction must be respected. Conversely, an absolute nearly-balanced convolution theorem as in Section 7 would be stronger than (33) and would bypass the outer `mu(d)` sign completely.

Equation (34) is the sharpest fixed-target same-character formulation exposed by this child. The special target appears only as the deterministic unit twist `overline{chi(2)}^j`; exploiting it without a target average is precisely part of the missing theorem.

---

## 10. Classification

| Claim | G565 verdict |
|---|---|
| fixed-small proper-projector reduction | **hostile-certified input** |
| G551/G558 h-Poisson incidence | **PASS with G559 repairs** |
| live frequencies are literally one `k~K` dyadic block | **NO; corrected to near-top `K N^{o(1)}` collar** |
| `m=3,N=2^j` resonance | **exactly absent** |
| incidence contains nonunit `k,p_1,p_2` factors modulo `d` | **NO; unit support automatic** |
| `3` can divide the complementary difference | **NO; difference is `±1 mod 3`** |
| exact `v_2` identity (23) | **proved_lemma** |
| `v_2(k)>=T` tail | **arbitrary-log negligible for polylog `2^T`** |
| odd / bounded-`v_2` top collar | **still critical** |
| full-divisor Möbius identity deletes physical dyadic `d` shell | **NO** |
| random `mu(d)` can be assumed | **NO; prime-`d` slice has constant `-1`** |
| standard same-character large sieve | **critical, no power** |
| Pólya--Vinogradov on `K_chi` closes component | **NO; leaves `D^(beta-1/2)` excess** |
| target `2^j` gives a free character-moment saving | **NO; only deterministic unit twist without target averaging** |
| Wright II arXiv:2608.27732 current abstract covers G565 | **NO; `delta<1/68` versus G565 `delta>1/14`** |
| withdrawn DRZ 2601.00292 improvement used | **NO** |
| fixed `m=3` component deleted | **NO / OPEN** |
| primitive `m=1` M2 | **OPEN** |
| Goldbach | **OPEN** |

---

## 11. Provenance

Project sources independently read/audited:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G565.md`, SHA-256 `a500ef93a5898745998c8f928cf175577cce70523d9d7c271c20da8ee7942614`;
- Wave22 manifest, SHA-256 `6b195011f0e4390799074936959aa9c671250d191f6e3b70c08e1b002cc45a82`;
- G551 RESULT, SHA-256 `c90cceecc084ad4452212da6e273d0e92993efdebff8d84606eeff9de6352b22`;
- G551 TRACE, SHA-256 `36798295a5b73c2fd23e03e9ee8380a94aed74f5452d39c8ee6db8819d52f911`;
- blind G558 RESULT, SHA-256 `2ad43398f6e02d9bd68677dc6e42528e69d4acdaed59bf6852b2e5c830f47a2b`;
- hostile G559 RESULT, SHA-256 `df0f251948f6505a2e79127b1f90a808716574b9da612005de7e8b47e6fcc06b`;
- G535 RESULT, SHA-256 `2f10f721935c34274b86dc8959599b6ece4854da56f048fc72caf29bdc05eff8`;
- G517 RESULT, SHA-256 `7bd1deff406d08178a7c05e2ca2e05e0e2c15a023b3a2aa07bc14636200dc331`;
- maintained Route240, SHA-256 `9ebdfca4af11ca473f3f73a139d58c92ae0e0b9d83867d90c1db5c9061ceb556`.

Current-literature audit:

- Thomas Wright, *Trilinear Kloosterman fractions I: partially fixed moduli and unbalanced convolutions*, arXiv:2604.25177; primary arXiv abstract available and consistent with the project-cached theorem audit.
- Thomas Wright, *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, arXiv:2608.27732v1, announced 31 Aug 2026. Current public abstract/metadata advertises the `delta<1/68` nearly-balanced range. Full primary text was not locally cached/fetched, so no positive result depends on unstated hypotheses from this paper.
- Étienne Fouvry and Maksym Radziwiłł, *Level of distribution of unbalanced convolutions*, arXiv:1811.08672 / Ann. ENS; used only as the predecessor frontier stated in Wright's work and in the project audit.
- The invalidated advertised Dong--Robles--Zeindler 2026 improvement is deliberately excluded following G559/Route132.

Exact finite/algebraic checks run by G565 verified:

- `K=D^(2-2 beta+o(1))`, `P=D^(beta+o(1))`;
- the M2 imbalance interval `delta in (1/14,1/12)`;
- the Pólya--Vinogradov residual excess `D^(beta-1/2)`;
- sample instances of the exact 2-adic identity `v2(2^j-3kp1p2)=v2(k)`;
- `1/68<1/14`, hence no current Wright-II abstract-range overlap.

These finite checks validate algebra only and are not evidence for Goldbach.

## Bottom line

The special hostile target `m=3, N=2^j` is cleaner than a generic fixed proper quotient, but not analytically easier by a fixed power. Its exact arithmetic removes resonance, nonunits, the prime `3`, and all high 2-adic dual layers. After those deletions, however, a constant-density odd/low-`v_2` near-top collar survives with the same conductor-square same-character geometry:

\[
\boxed{
3kp_1p_2\equiv2^j\pmod d,
\quad
K P^2\asymp D^2,
\quad
k=K N^{o(1)}.
}
\]

The closest newly announced nearly-balanced convolution theorem is still far from the required imbalance. The remaining theorem must exploit a genuinely joint fixed-target covariance or extend near-balanced dispersion from the present `delta<1/68` frontier to the hostile M2 range up to `delta<1/12`.

**Goldbach remains OPEN.**
