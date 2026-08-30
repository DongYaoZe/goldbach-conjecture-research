# G249 RESULT — complementary-divisor attack on Route118 post-BV large-d region

Date: 2026-08-30  
Durable child: `goldbach-g249-260830`  
Logical session: `s_6b2ce7b225d72b2afca65194`

## Verdict

**[proved_lemma + sharp structural no-go]** The complementary-divisor viewpoint gives one genuine unconditional strengthening of Route118, but it does **not** make the remaining Type-II core accessible to ordinary one-Möbius Bombieri–Vinogradov technology.

Let
\[
L:=\log(3N),\qquad R:=\exp((\log\log(3N))^3),
\]
let `c_R(q)` and `Q_A=N^{o(1)}` be the selector coefficient and high-`q` cutoff from Route118/G243, and put
\[
X_q=N/q,\qquad
D_q:=\frac{X_q^{1/2}}{(\log X_q)^B}.
\]
Route118 leaves
\[
\mathcal T(N):=
\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\ d/(d,q)>D_q}}
\mu(d)\mu(m)\log k.
\tag{G249.1}
\]
The `q`-support is only `q=1` or the short `R`-smooth large-radical band of Route118.

G249 proves the following.

1. **Exact gcd-normalized complementary form.**  If `g=(d,q)`, then every nonzero term has `g` squarefree, `g|N`, and after
   \[
   d=ga,\qquad q=gb,\qquad M=N/g,
   \]
   one has `(a,q)=1`,
   \[
   ak+bm=M,
   \qquad a>D_q,
   \qquad \mu(d)=\mu(g)\mu(a).
   \]
   Therefore
   \[
   \boxed{
   T_q=
   \sum_{\substack{g\mid \operatorname{rad}(q)\\g\mid N}}
   \mu(g)
   \sum_{\substack{ak+(q/g)m=N/g\\a>D_q\\(a,q)=1}}
   \mu(a)\mu(m)\log k.
   }
   \tag{G249.2}
   \]
   The complementary-divisor bound sharpens to
   \[
   \boxed{
   k<\frac{\sqrt{Nq}}{g}(\log X_q)^B.
   }
   \tag{G249.3}
   \]
   Thus the gcd split gives a real factor `1/g` improvement over the coarse `k<sqrt(Nq) log^B` bound.

2. **A genuine new deletion: logarithmic additive-share collars.**  For every fixed final saving `A>0`, choose `C=C(A)` large and put
   \[
   H:=N/L^C.
   \]
   Then the part of (G249.1) with either
   \[
   dk\le H\qquad\text{or}\qquad qm\le H
   \]
   is
   \[
   \boxed{O_A(NL^{-A}).}
   \tag{G249.4}
   \]
   Hence Route118 may be sharpened to the **central additive corridor**
   \[
   \boxed{
   \begin{aligned}
   \mathcal P_R(N)
   &=\sum_{q\le Q_A}c_R(q)
   \sum_{\substack{dk+qm=N\\d/(d,q)>D_q\\dk>H,\ qm>H}}
   \mu(d)\mu(m)\log k\\
   &\qquad+O_A(NL^{-A}).
   \end{aligned}}
   \tag{G249.5}
   \]
   This is a genuine portion of the post-BV remainder removed unconditionally.

3. **`k=1` vanishes, but `k=2` is already a full hard atom.**  The `k=1` layer is exactly zero because `log 1=0`.  However, for the isolated `q=1` slice and even `N=2M`, the fixed `k=2` layer is
   \[
   T_{1,2}=\log 2\sum_{d>D_1}\mu(d)\mu(N-2d),
   \tag{G249.6}
   \]
   with positivity understood.  Since
   \[
   \mu(2r)=-\mu(r)1_{(r,2)=1},
   \]
   this becomes
   \[
   \boxed{
   T_{1,2}
   =-\log2\sum_{\substack{1\le r<M-D_1\\r\ \mathrm{odd}}}
   \mu(r)\mu(M-r).
   }
   \tag{G249.7}
   \]
   The omitted terminal segment has only `O(D_1)` terms, hence is `O_A(NL^{-A})` relative to any fixed target log saving because `D_1=N^{1/2}L^{-B}`.

   More importantly, after the new collar deletion (G249.4), `H\gg D_1` and the surviving `q=1,k=2` central layer is
   \[
   \boxed{
   -\log2
   \sum_{\substack{H/2<r<M-H/2\\r\ \mathrm{odd}}}
   \mu(r)\mu(M-r),
   }
   \tag{G249.8}
   \]
   differing from the full parity-restricted additive Möbius self-convolution at target `M` by only `O(H)=O(NL^{-C})` terms.  Thus **small or even fixed `k` is not a Type-I region**.  A proof that simply tries to show every polylogarithmic `k` layer negligible already needs new natural-weight, single-target two-Möbius information at `k=2`.

4. **Fixed `q,g,k` is exactly a two-linear-form Möbius correlation.**  In (G249.2), put `b=q/g`, `M=N/g`, and for a fixed `k` let
   \[
   h=(b,k),\quad b=hb_1,\quad k=hk_1.
   \]
   If `h\nmid M` there is no solution.  If `h|M`, then after division the solutions are
   \[
   a=a_0+b_1t,\qquad m=m_0-k_1t,
   \tag{G249.9}
   \]
   over an interval in `t`, with the extra periodic condition `(a,q)=1`.  Hence the layer is a natural-weight correlation
   \[
   \sum_t \mu(a_0+b_1t)\mu(m_0-k_1t)
   \tag{G249.10}
   \]
   (times `mu(g) log k` and interval indicators).  Applying one-Möbius BV to either factor would require treating the other Möbius sign as an admissible smooth/bounded-variation coefficient; it is not.  Cauchy merely destroys the sign and gives no log saving.

5. **A second exact divisor identity does not restore one-sign BV.**  Opening
   \[
   \log k=\sum_{r\mid k}\Lambda(r),\qquad k=r\ell,
   \]
   and grouping `e=d\ell` gives exactly
   \[
   \boxed{
   T_q=
   \sum_{er+qm=N}\mu(m)\Lambda(r)A_q(e;D_q),
   }
   \tag{G249.11}
   \]
   where
   \[
   \boxed{
   A_q(e;D):=
   \sum_{\substack{d\mid e\\ d/(d,q)>D}}\mu(d).
   }
   \tag{G249.12}
   \]
   For `e>1`, since `sum_{d|e}mu(d)=0`,
   \[
   A_q(e;D)=
   -\sum_{\substack{d\mid e\\ d/(d,q)\le D}}\mu(d).
   \tag{G249.13}
   \]
   At `q=1` the right side is exactly a truncated divisor convolution of Möbius.  Letendre's arXiv:1903.05629 gives moment information for such truncated divisor sums **averaged over the cutoff for a fixed integer**; Route118 evaluates one deterministic cutoff `D_q` along a fixed additive family, so that theorem does not transfer.  Formula (G249.11) also resurrects the prime weight `Lambda(r)`, producing a fixed-target prime/Möbius-type correlation rather than a one-Möbius AP discrepancy.

6. **Signed `q` cancellation is not unlocked by the complementary coordinate.**  Without the survivor condition, fixing the reflected share `y=N-dk` gives the exact selector recombination
   \[
   \sum_{q\mid y}c_R(q)\mu(y/q)=\nu_R(y).
   \]
   In the post-BV remainder, however, the indicator
   \[
   d/(d,q)>D_q
   \]
   depends arithmetically on `q`; in (G249.11) the same dependence is carried by `A_q(e;D_q)`.  It is a divisor spike, not a smooth function of `q`.  The reciprocal-zeta moments of `c_R` therefore cannot be applied by replacing this kernel with a constant profile without a new theorem controlling the resulting error.

**Goldbach remains OPEN.**  G249 removes logarithmic endpoint collars and gives a sharper exact complementary parametrization, but the central `q=1,k=2` atom proves that complementary-divisor shortness by itself does not reduce Route118 to current one-sign BV technology.

---

## 1. Proof of the gcd-normalized form

Let a nonzero term of (G249.1) be fixed and put `g=(d,q)`.  Since `mu(d) != 0`, `d` is squarefree, hence `g` is squarefree.  Write
\[
d=ga,\qquad q=gb.
\]
The definition of `g` gives `(a,b)=1`.  In addition, if a prime divided both `a` and `g`, then `p^2|d`, contradicting `mu(d) != 0`; hence `(a,g)=1`, and therefore `(a,q)=1`.

The equation becomes
\[
g(ak+bm)=N.
\]
Thus `g|N`, and after `M=N/g` one gets `ak+bm=M`.  Conversely, if `g|rad(q)`, `g|N`, `(a,q)=1` and `ak+(q/g)m=N/g`, then `g=(ga,q)` and `mu(ga)=mu(g)mu(a)`.  This proves (G249.2).

Since `ak<M`,
\[
k<M/a<M/D_q.
\]
Using `M=N/g` and `D_q=sqrt(N/q)/(log X_q)^B` gives
\[
\frac{M}{D_q}
=\frac{N/g}{\sqrt{N/q}}(\log X_q)^B
=\frac{\sqrt{Nq}}g(\log X_q)^B,
\]
which is (G249.3).

---

## 2. Divisor-in-progressions lemma and deletion of additive collars

For an interval `I subset [1,N]` of length at most `H`, uniformly in `q`,
\[
\boxed{
\sum_{\substack{n\in I\\n\equiv N\pmod q}}\tau(n)
\ll \frac{H}{q}\tau(q)L+\sqrt N.
}
\tag{G249.14}
\]
Indeed,
\[
\tau(n)\le 2\sum_{u\le\sqrt N,\ u\mid n}1.
\]
For fixed `u`, write `g=(u,q)`.  The congruence `uv=N (mod q)` has no solution unless `g|N`; when it is soluble, `v` lies in one residue class modulo `q/g`.  In an interval of induced length `H/u`, the number of `v` is at most
\[
\frac{Hg}{uq}+1.
\]
Hence the left side of (G249.14) is
\[
\ll \frac Hq\sum_{u\le\sqrt N}\frac{(u,q)}u+\sqrt N.
\]
Using
\[
(u,q)=\sum_{r\mid(u,q)}\varphi(r)
\]
gives
\[
\sum_{u\le Y}\frac{(u,q)}u
\le (1+\log Y)\sum_{r\mid q}\frac{\varphi(r)}r
\ll \tau(q)L,
\]
proving (G249.14).

Now ignore the Type-II condition and the Möbius signs in the collar.  For each reflected integer `n=N-qm`,
\[
\sum_{dk=n}|\mu(d)|\log k\le L\tau(n).
\]
Thus for either interval `n<=H` or `N-H<=n<N`, the contribution for fixed `q` is
\[
\ll \frac{H}{q}\tau(q)L^2+\sqrt N L.
\tag{G249.15}
\]
Summing with `|c_R(q)|` over `q<=Q_A`, use Route118/G243's
\[
\sum_q\frac{|c_R(q)|\tau(q)}q\ll(\log R)^4
\]
and the elementary bound `|c_R(q)|<=tau(q)`, hence
\[
\sum_{q\le Q_A}|c_R(q)|\ll Q_A\log(2Q_A)=N^{o(1)}.
\]
Therefore the total collar is
\[
\ll H L^2(\log R)^4+N^{1/2+o(1)}.
\tag{G249.16}
\]
Taking `H=N/L^C` with `C=C(A)` sufficiently large proves (G249.4).

This proof uses only absolute values in a region already small by additive length, so it does not spend any conjectural two-sign cancellation.

---

## 3. Why fixed small `k` is still Type II

From (G249.2), fix `q,g,k` and write `b=q/g`, `M=N/g`.  Set `h=(b,k)`.  If `h|M`, divide by `h` to obtain
\[
k_1a+b_1m=M_1,
\qquad (k_1,b_1)=1.
\]
All integral solutions lie on one affine line (G249.9).  The Type-II cutoff becomes an interval cutoff on `t` together with periodic gcd exclusions.  No variable remains over which Murty–Vatwani Proposition 3 sees a single Möbius sequence with a deterministic bounded-variation weight: the second factor is itself Möbius on another affine form.

### The decisive `q=1,k=2` endpoint

For `q=1`, `g=b=1`; the fixed-`k` layer is simply
\[
\log k\sum_{d>D_1}\mu(d)\mu(N-kd).
\]
At `k=1` it vanishes.  At `k=2`, `N=2M` gives (G249.7).

After imposing the central corridor `2d>H` and `N-2d>H`, one has
\[
H/2<d<M-H/2.
\]
With `r=M-d`, (G249.8) follows.  Extending the interval to all `1<=r<M` costs at most `H+O(1)` terms.  Thus the positive collar deletion does not remove the fixed-`k` obstruction; it isolates its central natural-weight form even more cleanly.

The available Chowla literature does not provide this uniform pointwise statement.  In particular:

- Matomäki–Radziwiłł–Tao, arXiv:1503.05121, averages ordinary two-point/higher correlations over many shifts;
- Tao, arXiv:1509.05422, proves the logarithmically averaged two-point Chowla/Elliott theorem for fixed affine forms;
- neither theorem gives a natural-weight estimate for every moving target `M` in (G249.8).

This is used only as a literature-status statement, not as an impossibility theorem.

---

## 4. Second divisor identity and its endpoint anatomy

Open `log k` by
\[
\log k=\sum_{r\mid k}\Lambda(r),
\]
write `k=r ell`, and set `e=d ell`.  Grouping all divisors `d|e` gives (G249.11)-(G249.12).

Several endpoint checks are exact:

- `e=1` gives `A_q(1;D_q)=0` because `D_q>1` asymptotically;
- for a prime power `e=p^j`, the only squarefree divisors are `1,p`, so
  \[
  A_q(p^j;D_q)=
  \begin{cases}
  -1,&p/(p,q)>D_q,\\
  0,&p/(p,q)\le D_q;
  \end{cases}
  \]
- in particular if `p|q`, the prime-power endpoint vanishes because `p/(p,q)=1`;
- if `q=1`, then `A_1(e;D)=-M(e,D)` for `e>1`, where
  \[
  M(e,D):=\sum_{d\mid e,\ d\le D}\mu(d).
  \]

Patrick Letendre, *Truncated convolution of Möbius function and multiplicative energy of an integer n*, arXiv:1903.05629, studies moments of this `M(e,z)` as `z` varies for a fixed `e`.  The theorem is relevant structurally but does not estimate the deterministic value `z=D_q` uniformly along the additive equation `er+qm=N`.

Trying instead to view (G249.11) as a Möbius progression in `m` leaves the arithmetic weight `Lambda(r)A_q(e;D_q)`, where `r=(N-qm)/e`; this is not the monotone `O(L)` weight that enabled Route118's Type-I Abel summation.  Thus the second identity merely moves the parity/two-sign difficulty; it does not create a new Murty–Vatwani range.

---

## 5. Selector and prime-power/gcd endpoint ledger

- `q=1`: survives with coefficient `c_R(1)=1`.
- `q>1` prime power: **exactly absent**, because `rad(q)=p<=R`, hence Route118 gives `c_R(q)=0`.
- any nonzero gcd slice `g=(d,q)`: `g` is squarefree and `g|N`.
- fixed `k=1`: **exactly zero**.
- fixed prime-power `k=p^j>=2`: not killed in general; at `q=1` it is
  \[
  j\log p\sum_{d>D_1}\mu(d)\mu(N-p^jd),
  \]
  another fixed-target two-linear-form Möbius correlation.
- second-identity prime-power `e=p^j`: vanishes iff `p/(p,q)<=D_q`, and otherwise contributes coefficient `-1`.

These checks rule out hidden endpoint singularities or a missing `k=1` main term.

---

## 6. What reciprocal-zeta cancellation can and cannot do here

The selector coefficient has useful signed structure, but the complementary transformation does not make the post-BV kernel slowly varying in `q`.

For fixed `d,k`, `q` is restricted by the exact divisor condition `q|N-dk`, carries `mu((N-dk)/q)`, and is further cut by
\[
d/(d,q)>D_q.
\]
After the second identity, this becomes the equally sharp divisor coefficient `A_q(e;D_q)`.  Consequently a Mellin/reciprocal-zeta cancellation argument that only knows smooth moments of `c_R(q)` does not control the actual kernel.

One may of course restore the exact full selector identity by adding back the Type-I terms already known negligible in aggregate.  That observation is consistent with Route118, but it does not estimate the central two-Möbius atom (G249.8).

---

## 7. Minimal sharpened target after G249

Combining Route118 with (G249.4), the remaining theorem may be posed on the central corridor only:
\[
\boxed{
\sum_{q\le Q_A}c_R(q)
\sum_{\substack{dk+qm=N\\d/(d,q)>D_q\\dk>N/L^C,\ qm>N/L^C}}
\mu(d)\mu(m)\log k=o(N/L).
}
\tag{G249.17}
\]
Equivalently, one may use the exact gcd-normalized form (G249.2), with the sharper complement bound (G249.3).

Any proposed proof based solely on “`k` is short” must pass the `q=1,k=2` test (G249.8).  Any proposed second-divisor/BV proof must explain how it controls the deterministic truncated coefficient (G249.12) together with the resurrected `Lambda` factor.  Any proposed signed-`q` proof must control the divisor-spike dependence of the survivor indicator rather than only moments of `c_R`.

---

## 8. Classification

### Proved internally

- Exact gcd-normalized formula (G249.2).
- Exact sharper complementary bound (G249.3).
- Uniform divisor-in-progression bound (G249.14).
- Both logarithmic additive-share collars are arbitrary-log negligible, yielding (G249.5).
- Fixed `q,g,k` parameterization as a two-linear-form Möbius correlation.
- Exact `q=1,k=1` vanishing.
- Exact `q=1,k=2` reduction (G249.7) and central version (G249.8).
- Exact second-divisor identity (G249.11)-(G249.13).
- Prime-power/gcd endpoint formulas above.

### Literature-dependent / independently checked

- Murty–Vatwani Proposition 3 (Siebert–Wolke): maximal all-residue Möbius BV through `x^(1/2)/log^B x`; cached primary PDF independently inspected.
- Matomäki–Radziwiłł–Tao arXiv:1503.05121: averaged Chowla over many shifts.
- Tao arXiv:1509.05422: logarithmically averaged two-point Chowla/Elliott for fixed affine forms.
- Letendre arXiv:1903.05629: moments of truncated Möbius divisor convolution as cutoff varies.

### Open

- Natural-weight, fixed-target cancellation of the central `q=1,k=2` atom at `o(N/log N)` scale.
- Any theorem using the `k`-average or signed selector aggregate to cancel that atom together with the remaining `k,q` layers.
- Route118's full central Type-II aggregate (G249.17).
- Goldbach conjecture.

## Bottom line

Complementary divisors are useful, but only up to a clear boundary.  They give a sharper `1/g` bound for `k` and allow both additive endpoint collars to be removed to arbitrary logarithmic order.  They do **not** turn the remainder into a one-Möbius progression problem: the fixed `k=2,q=1` layer is already a central, length-`asymp N` two-Möbius additive correlation, and the second exact divisor identity merely trades it for a truncated Möbius-divisor coefficient coupled to `Lambda`.

So G249 records **real but limited progress**: Route118 can be narrowed to a central additive corridor, while the hoped-for “large `d` implies short `k`, therefore BV closes the rest” mechanism has a sharp structural no-go.  Goldbach remains open.
