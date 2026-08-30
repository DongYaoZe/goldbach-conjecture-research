# G416 PROVISIONAL — blind hostile squarepart × first-crossing pure-tiny audit

Date: 2026-08-30
Durable child: `goldbach-g416-260830`
Status: **blind provisional, written before reading outputs/G402/* or Route172/derived synthesis**

## Verdict before unblinding

**Positive reduced-component theorem, with a real beta projection `beta<3/4`.**

On the hostile-certified Route153/156/160/161 reduced reciprocal root, write on cube-free `kappa=mu*mu` support

\[
m=u v^2,\qquad u,v\ \text{squarefree},\qquad (u,v)=1,
\]
\[
V=N^\nu,\qquad U=N^\sigma,\qquad \sigma:=\beta-2\nu.
\]

For the nontrivial squarefree-kernel range
\[
\frac12<\beta<\frac34,\qquad 0\le \nu<\beta-\frac12,
\]
the two exact Route160 Fouvry--Shparlinski orientation windows simplify to

\[
W_1=(a_1,b_1),\qquad
 a_1=3\beta-2\nu-\frac32,\qquad
 b_1=2-3\beta+2\nu,
\]
\[
W_2=(a_2,b_2),\qquad
 a_2=4\beta-4\nu-2,\qquad
 b_2=\frac32-2\beta.
\]

They have the same width
\[
w=\frac72-6\beta+4\nu
\]
and are mirror images under `tau -> sigma-tau`:
\[
a_2=\sigma-b_1,\qquad b_2=\sigma-a_1.
\]
Their signed displacement is
\[
h:=a_2-a_1=b_2-b_1=\sigma-\frac12.
\]

The true **pure-tiny no-good cap** is the leftmost lower endpoint of the physical good-prime set
\[
G_{\beta,\nu}=W_1\cup W_2:
\qquad
\boxed{a(\beta,\nu):=\min(a_1,a_2).}
\]
Equivalently, while `nu<beta-1/2`, both lower endpoints are positive and
\[
a(\beta,\nu)=
\begin{cases}
3\beta-2\nu-\frac32,& \sigma\ge\frac12,\\[2mm]
4\beta-4\nu-2,& \sigma\le\frac12.
\end{cases}
\]
Thus a pure-tiny kernel means, with fixed theorem margin understood,
\[
P^+(u)\le N^{a(\beta,\nu)+o(1)}.
\]
This is only the pure-tiny subfamily of the no-good anatomy; no claim is made here about other no-good fibers using gaps or upper complementary prime ranges.

## 1. Primary Fouvry--Shparlinski input and restored `v` ledger

Primary source independently read before unblinding:

É. Fouvry and I. E. Shparlinski, *A ternary quadratic form over primes*, primary PDF SHA-256

`DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

The exact source interface is Lemma 2.4, journal p.295, together with Lemma 2.3 p.294 and Corollary 2.6 pp.295--296. Lemma 2.4 treats
\[
S(a,q,\beta,L,M,(M_\ell))
=\sum_{\ell\le L,(\ell,q)=1}
\sum_{m\le M_\ell,(m,q)=1}
\beta_m e_q(a\bar\ell\bar m),
\]
with `(a,q)=1`, arbitrary complex inner sequence `beta_m`, variable cutoffs `1<=M_ell<=M`, and literal source conditions
\[
L,M\le q.
\]
Corollary 2.6 gives, after summing `q~Q`,
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S|
\ll \|\beta\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right),
\]
and swapping the two physical factor orientations gives the reflected asymmetric bound.

For a first-crossing factorization `u=de` with
\[
D=N^\delta,\qquad E=N^{\sigma-\delta},\qquad Q=N^{1/2},
\]
fixing `v` and applying Corollary 2.6 gives raw exponents
\[
\frac58+\frac34\sigma-\frac14\delta,
\qquad
\frac12+\frac34\sigma+\frac14\delta.
\]
Restoring the complete `v~V` family costs exactly `+nu`, hence
\[
E_1=\frac58+\frac34\beta-\frac12\nu-\frac14\delta,
\qquad
E_2=\frac12+\frac34\beta-\frac12\nu+\frac14\delta.
\]
The swapped orientation similarly gives
\[
E_3=\frac58+\frac12\beta+\frac14\delta,
\qquad
E_4=\frac12+\beta-\nu-\frac14\delta.
\]
These exactly rederive Route160's four restored exponents. There is **no second hidden `V` factor**.

The literal conditions `D,E<Q` and `E_i<1` give the two Route160 windows. In the present nontrivial range `nu<beta-1/2`, the source-length bounds are strictly weaker than the displayed power bounds, so the windows simplify exactly to `W1,W2` above. In particular every accepted crossing cell has
\[
0<\delta<\frac12,\qquad 0<\sigma-\delta<\frac12,
\]
so both literal FS source lengths stay below `Q=N^{1/2}` with fixed margin.

## 2. Exact first-crossing partition

For squarefree
\[
u=\prod p_i
\]
and threshold `Y`, choose a uniformly random permutation of its prime divisors and stop at the first prefix product `d>Y`; write `u=de`. Averaging over permutations gives the exact deterministic weight from Route169,
\[
\lambda_Y(d,e)
=\frac{c_Y(d)}{s\binom{s+\omega(e)}s},
\qquad s=\omega(d),
\]
where
\[
c_Y(d)=\#\{p\mid d:d/p\le Y<d\}.
\]
These weights form a partition of unity over first-crossing pairs. After fixing depth `s`, the coefficient separates into a `d`-factor and an `e`-factor; on squarefree support `kappa(u)=kappa(d)kappa(e)`. The number of depths and dyadic cells is `N^{o(1)}`. There is no `omega(u)` family loss.

If every prime factor of `u` is at most `N^{a+o(1)}` and `Y=N^y`, every first-crossing factor satisfies
\[
y<\delta<y+a+o(1).
\]
Therefore a first-crossing deletion using only the existing Route160 FS interfaces is possible **iff** one can place an interval of exponent length `a` inside one connected component of
\[
G_{\beta,\nu}=W_1\cup W_2.
\]
This is the exact interval-packing problem. The threshold need not be symmetric about `sigma/2`.

## 3. Solving the interval packing exactly

Both good windows have length `w` and relative shift `h`. Hence the maximal connected-component length is
\[
C(\beta,\nu)=
\begin{cases}
w+|h|,& |h|<w \quad(\text{overlap}),\\
w,& |h|\ge w \quad(\text{disjoint}).
\end{cases}
\]
A fixed-margin first-crossing interval exists exactly when
\[
\boxed{C(\beta,\nu)>a(\beta,\nu).}
\]
Necessity is literal: the crossing factor can occupy every dyadic exponent cell in an interval of width `a+o(1)`, so if every connected good component has length at most `a`, some crossing cell is outside both FS windows. Sufficiency is constructive: choose a largest good component `(L_c,U_c)` and, on a compact strict subregion, put
\[
y=L_c+\frac{C-a}{2},
\]
with a small theorem-margin perturbation. Then the complete crossing interval lies inside the good component.

Solving `C>a` gives the following maximal strict wedge. For the project post-BC range one intersects it with `beta>10/19`, but the geometric statement itself starts at `beta>1/2`:

\[
\boxed{
\begin{array}{ll}
\frac12<\beta<\frac9{16}: & 0\le\nu<\beta-\frac12,\\[1mm]
\frac9{16}\le\beta<\frac7{12}: & 2\beta-\frac98<\nu<\beta-\frac12,\\[1mm]
\frac7{12}\le\beta<\frac9{14}: & \frac{11\beta-6}{10}<\nu<\beta-\frac12,\\[2mm]
\frac9{14}\le\beta<\frac{13}{20}: & \frac{5\beta-3}{2}<\nu<\beta-\frac12,\\[2mm]
\frac{13}{20}\le\beta<\frac34: & \frac{20\beta-11}{16}<\nu<\beta-\frac12.
\end{array}}
\]
At `beta=9/16` the lower equality `nu=0` is the old strict Route169 wall and is not included; the other displayed boundary equalities are likewise transition collars unless another theorem supplies margin.

An exact-rational checker compared this piecewise region against the unsimplified criterion `C>a` on 64,740 rational `(beta,nu)` grid points and returned `PASS` with zero mismatches.

### Why `beta<3/4` is real

For large `beta`, the two FS windows are disjoint. Forcing a symmetric threshold `y=(sigma-a)/2` would put the crossing interval through the central gap and would falsely stop the method near `beta=2/3`.

The correct optimization instead places the full crossing interval inside one of the two disjoint FS windows; the complementary factor lies in the reflected window automatically. In the final regime the condition is
\[
\frac{20\beta-11}{16}<\nu<\beta-\frac12.
\]
Its width is
\[
\left(\beta-\frac12\right)-\frac{20\beta-11}{16}
=\frac{3-4\beta}{16}>0
\]
exactly for
\[
\boxed{\beta<\frac34.}
\]
At `beta=3/4` it collapses to a point, so the strict projection is genuinely
\[
\boxed{\frac12<\beta<\frac34}
\]
(or `10/19<beta<3/4` in the post-BC H5 application).

## 4. Coprimality, squarepart, selector, frequency, and descent audit

### Cube-free/squarepart algebra

For `kappa=mu*mu`,
\[
\kappa(p)=-2,\qquad \kappa(p^2)=1,\qquad \kappa(p^e)=0\ (e\ge3).
\]
Hence cube-free `m` has the unique decomposition `m=uv^2` above and
\[
\boxed{\kappa(m)=\kappa(u).}
\]
Repeated prime powers therefore create no hidden coefficient growth on the squarepart side.

### Coprimality

On the reduced Route153 reciprocal component, the inverse support already imposes coprimality with the theorem modulus. Since `(u,v)=1`, fixing `v` leaves one-variable restrictions such as `(e,v)=1` in the arbitrary FS coefficient slot. Any outer coprimality restriction against fixed `v` can be expanded exactly by
\[
1_{(d,v)=1}=\sum_{c\mid(d,v)}\mu(c).
\]
On a layer `c|v`, write `d=cd'`; because `(c,q)=1`, `\bar c` is absorbed into the primitive numerator, the literal outer source length only decreases from `D` to `D/c`, and the divisor family is `N^{o(1)}` with negative source powers. The analogous pairwise coprimality expansion introduces only shortened factor lengths. Thus there is no positive-power gcd/coprimality tax inside the reduced reciprocal component.

This does **not** promote the theorem to original physical-modulus-overlap layers lying outside the Route153/160/161 reduced component. Those layers remain a separate anatomy problem. They therefore do not shrink the stated reduced-component wedge, but G416 does not silently claim their deletion.

### Material frequency

The Route125 material Poisson frequency length is determined by the total `m~N^beta`, not by `U`; splitting `u=de` and fixing/restoring `v` does not replace it by a kernel-scale frequency. The already-certified Route156/160 ledger cancels the material-frequency family against the original Poisson prefactor at power scale. Hence no hidden factor `N^nu`, `N^{beta-2nu}`, or frequency-length factor is missing from `E1--E4`.

### Numerator descent

For each material frequency let
\[
c=(K_j,q),\qquad q=cq',\qquad K_j=cK'_j.
\]
Then exactly
\[
e_q(K_j\overline{dev^2})
=e_{q'}(K'_j\overline{dev^2}),
\qquad (K'_j,q')=1.
\]
Multiplication by the unit `\bar v^2` does not alter the exact numerator gcd. Exact `c|K_j` families are `N^{o(1)}`; good layers inherit negative powers of `c`. The large-descent tail after full `V` restoration is bounded by the certified Route161 expression
\[
N^{\beta-\nu+\max(\delta,\sigma-\delta)+o(1)},
\]
and every literal Route160-good factor cell lies inside its power-saving range
\[
2\beta-3\nu-1<\delta<1-\beta+\nu.
\]
Thus numerator descent does not shrink the first-crossing region.

### Selector and `v` overlap

The good set `G_{beta,nu}` is frozen on the physical `(beta,nu)` block before any numerator descent. It is not redefined as `q'` changes. This is necessary to keep the residual coefficient independent of the theorem modulus. First-crossing depths/dyadic boxes and exact gcd layers contribute only `N^{o(1)}`.

Inside the reduced component, `(v,q)=1` makes `\bar v^2` a unit and `v` merely twists the primitive numerator; the full `v` family has already been paid exactly once in `E1--E4`. No second `V` or overlap multiplicity appears.

## 5. `u=1` and large-squarepart transitions

If
\[
\nu>\beta-\frac12,
\]
Route160's absolute squarepart-family count gives
\[
N^{1/2+\beta-\nu+o(1)}=N^{1-\delta+o(1)},
\]
so the whole tagged squarepart family is already power-saving. Equality `nu=beta-1/2` is the transition collar.

At `u=1`, necessarily `m=v^2`, `nu=beta/2`, and `kappa(m)=1`; no first crossing exists. Direct counting gives
\[
N^{1/2+\beta/2+o(1)},
\]
power-saving for every fixed `beta<1`.

The first-crossing wedge approaches the large-squarepart transition as `beta -> 3/4-`; in the last regime its width is `(3-4beta)/16`, so it collapses exactly at the same `beta=3/4` projection wall. This is a geometric transition, not a hidden `V` loss.

## 6. Reusable provisional statement

**Lemma G416.P (blind provisional).** Fix a compact subset of the strict region above. On the hostile-certified reduced Route153/156/160/161 reciprocal root with fixed even target `N`, let `m=uv^2` be cube-free, `V=N^nu`, `U=N^(beta-2nu)`, and suppose the squarefree kernel is pure-tiny relative to the physical Route160 good set:
\[
P^+(u)\le N^{a(beta,nu)-eta}
\]
for a fixed sufficiently small theorem margin `eta>0`. Then an exact first-crossing partition of `u` can be placed inside one connected component of the two physical FS windows, and every resulting factor cell is deleted with a fixed power saving after restoring the complete `v` family, all material frequencies, and arbitrary exact numerator descent. No hidden selector, `V`, source-length, or descent power loss occurs.

The strict beta projection of this reduced-component pure-tiny theorem is real and equals `beta<3/4`.

The statement is deliberately **not** a theorem for all no-good squarepart anatomy and does not include unreduced original physical-modulus-overlap layers outside the certified Route153/160/161 component.

Goldbach remains **OPEN**.
