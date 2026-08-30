# G402 RESULT — first-crossing deletion on squarepart no-good kernels

Date: 2026-08-30  
Durable child: `goldbach-g402-260830`  
Logical session: `s_791deb5c19b07223c8666eb5`

## Verdict

**Positive candidate integration on the reduced Route153 reciprocal root. Goldbach remains OPEN.**

I independently rederived the Route160/161 squarepart FS geometry from primary Fouvry--Shparlinski Lemma 2.4 / Corollary 2.6, independently checked the G395 first-crossing combinatorics, and then optimized the first-crossing divisor threshold on each physical `(beta,nu)` block.

The result is stronger than the original squarefree G395 strip but must **not** be promoted merely because G395 was positive. The new squarepart attachment is a `candidate_breakthrough` pending hostile duplication/integration.

On cube-free support write
\[
m=u v^2,
\qquad u,v\ \text{squarefree},\quad (u,v)=1,
\]
with
\[
M=N^\beta,\qquad V=N^\nu,
\qquad U=N^\gamma,
\qquad \gamma:=\beta-2\nu.
\]
At the reduced Route153 root,
\[
Q=A=N^{1/2}.
\]

For the **pure tiny no-good squarefree-kernel branch**, the exact open-limit tiny-prime cap inherited from Route160/161 is
\[
\boxed{
a_*(\beta,\nu)
=
\min\!\left(
3\beta-2\nu-\frac32,
4\beta-4\nu-2
\right)
}
\tag{402.1}
\]
throughout the nontrivial squarepart collar
\[
0\le\nu<\beta-\frac12,
\qquad \frac12<\beta<\frac34.
\]
Equivalently,
\[
\boxed{
a_*(\beta,\nu)=
\begin{cases}
3\beta-2\nu-\frac32,
&\gamma\ge\frac12,\\[1mm]
4\beta-4\nu-2,
&\gamma\le\frac12.
\end{cases}}
\tag{402.2}
\]
At fixed theorem margins the actual selector survivor cap is `a_*+O(eta)`; every compact point in the strict region below has enough positive room to absorb a sufficiently small fixed collar.

Assume the pure tiny no-good kernel satisfies
\[
P^+(u)\le N^{a_*+o(1)}.
\]
Then an exact first-crossing divisor selector can be inserted after restoring the **entire** `v` family and can be assigned to the two certified Route160 FS orientations whenever
\[
\boxed{
0\le\nu<\beta-\frac12
}
\tag{402.3}
\]
and
\[
\boxed{
\nu>
\begin{cases}
2\beta-\dfrac98,
& \dfrac12<\beta\le\dfrac7{12},\\[2mm]
\dfrac{11\beta-6}{10},
& \dfrac7{12}\le\beta\le\dfrac9{14},\\[2mm]
\dfrac{5\beta-3}{2},
& \dfrac9{14}\le\beta\le\dfrac{13}{20},\\[2mm]
\dfrac{20\beta-11}{16},
& \dfrac{13}{20}\le\beta<\dfrac34.
\end{cases}}
\tag{402.4}
\]
The formulas agree at the three internal breakpoints. All theorem inequalities are strict fixed-margin statements; equality lines remain collars.

Consequently the **maximal beta projection of this Route160/161 + first-crossing architecture is**
\[
\boxed{\frac12<\beta<\frac34.}
\tag{402.5}
\]
In the actual post-BC application one starts at `beta>10/19`. The projection really reaches arbitrarily close to `3/4`; at `beta=3/4` the allowed `nu` interval collapses to a point and no fixed-margin cell remains.

This does **not** mean every Route160/161 no-good kernel is deleted: (402.4) deletes the pure tiny/T0 branch only. Non-tiny bad-prime intervals, original physical modulus-overlap anatomy `(q,m)>1`, and other H5 survivor shapes remain separate.

---

## 1. Re-derivation of the squarepart FS windows

Let a first-crossing divisor of the squarefree kernel have size
\[
d\asymp N^\lambda,
\qquad e=u/d\asymp N^{\gamma-\lambda}.
\]
For fixed `v`, primary Fouvry--Shparlinski Corollary 2.6 gives
\[
Q^{5/4}D^{1/2}E^{3/4}+QDE^{3/4}
\]
for one orientation. Restoring the complete `v~V` family gives exactly
\[
E_1=\frac58+\frac34\beta-\frac12\nu-\frac14\lambda,
\qquad
E_2=\frac12+\frac34\beta-\frac12\nu+\frac14\lambda.
\tag{402.6}
\]
Swapping the two reciprocal variables gives
\[
E_3=\frac58+\frac12\beta+\frac14\lambda,
\qquad
E_4=\frac12+\beta-\nu-\frac14\lambda.
\tag{402.7}
\]
These are exactly the Route160 four exponents with the peeled prime exponent `tau` replaced by the composite first-crossing divisor exponent `lambda`. This replacement is source-legal because FS Lemma 2.4 requires an arbitrary outer integer variable, not a prime.

The primary source requires both reciprocal lengths to be at most `Q=N^{1/2}`. Combining source lengths with `E_i<1` yields the two exact windows
\[
\max\!\left(0,\gamma-\frac12,3\beta-2\nu-\frac32\right)
<\lambda<
\min\!\left(\frac12,\gamma,2-3\beta+2\nu\right),
\tag{402.8}
\]
\[
\max\!\left(0,\gamma-\frac12,4\beta-4\nu-2\right)
<\lambda<
\min\!\left(\frac12,\gamma,\frac32-2\beta\right).
\tag{402.9}
\]

Now restrict to the genuinely nontrivial squarepart collar
\[
0\le\nu<\beta-\frac12.
\tag{402.10}
\]
Then all max/min branches simplify **exactly**:
\[
\boxed{
W_1=
\left(
3\beta-2\nu-\frac32,
2-3\beta+2\nu
\right),
}
\tag{402.11}
\]
\[
\boxed{
W_2=
\left(
4\beta-4\nu-2,
\frac32-2\beta
\right).
}
\tag{402.12}
\]
Indeed the two lower endpoints are positive, while each displayed upper endpoint is strictly below both `1/2` and `gamma`.

The two intervals have the same width
\[
\boxed{
w=\frac72-6\beta+4\nu,
}
\tag{402.13}
\]
and are translates of one another:
\[
L_2-L_1=U_2-U_1=\gamma-\frac12.
\tag{402.14}
\]
Thus Route160's projected nonempty-window condition is simply
\[
\nu>\frac32\beta-\frac78.
\tag{402.15}
\]

---

## 2. Exact tiny no-good cap

Freeze the Route161 theorem-good set `G=G_{beta,nu}` on the **physical** `(beta,nu)` block before any numerator descent. The open-limit smallest theorem-good prime exponent is the smaller left endpoint of (402.11)--(402.12). Therefore the pure tiny no-good component has cap (402.1).

Writing `gamma=beta-2nu`, the relative shift (402.14) gives the cleaner branch form (402.2):

- if `gamma>=1/2`, `W1` is the left interval and the cap is `L1`;
- if `gamma<=1/2`, `W2` is the left interval and the cap is `L2`.

Under (402.10), `a_*>0`. At the large-squarepart boundary `nu=beta-1/2`, the open-limit cap collapses to zero.

This is only the **tiny** part of the bad-prime set. If `W1` and `W2` are disjoint, there can also be non-tiny no-good prime scales in the gap or above the good union. G402 does not absorb them into the first-crossing theorem.

---

## 3. Exact first-crossing decomposition survives squareparts

For squarefree
\[
u=\prod_{i=1}^k p_i
\]
and a fixed threshold `Y`, randomly permute the prime factors and stop when the running product first exceeds `Y`. Let the selected prefix be `d`, write `e=u/d`, and put `s=omega(d)`. Define
\[
c_Y(d)=\#\{p\mid d:d/p\le Y<d\}.
\]
An independent combinatorial count gives
\[
\boxed{
\lambda_Y(d,e)=
\frac{c_Y(d)}{s\binom{s+\omega(e)}s}.
}
\tag{402.16}
\]
Every permutation has one first crossing, hence
\[
\sum_{de=u\atop(d,e)=1}\lambda_Y(d,e)=1.
\tag{402.17}
\]
For fixed `s`, (402.16) separates exactly into a `d`-only factor and an `e`-only factor.

On cube-free support
\[
\kappa(m)=\kappa(u),
\]
so the squarepart contributes no new signed coefficient. The exact separated identity becomes
\[
\boxed{
\kappa(m)
=\sum_s\sum_{de=u\atop(d,e)=1}
A_{Y,s}(d)B_s(e),
}
\tag{402.18}
\]
with
\[
A_{Y,s}(d)=
\kappa(d)1_{\omega(d)=s}\frac{c_Y(d)}s,
\qquad
B_s(e)=
\kappa(e)\binom{s+\omega(e)}s^{-1}.
\tag{402.19}
\]
Both coefficients are divisor-bounded by `N^{o(1)}` and only `O(log N)` values of `s` occur.

For fixed squarepart `v`, retain
\[
B_s(e)1_{(e,v)=1}
\]
in the arbitrary FS inner coefficient. The outer restriction `(d,v)=1` is removed only after the signed inner absolute value is formed. Thus the full `v` family costs exactly the explicit `V=N^nu` factor already present in (402.6)--(402.7); there is no second hidden `V` from the selector.

---

## 4. First-crossing interval fitting

Assume the pure tiny support
\[
P^+(u)\le N^{a_*}
\]
at the open-limit exponent level. Choose `Y=N^T`. Then every selected first-crossing divisor satisfies
\[
\boxed{T<\lambda\le T+a_*.}
\tag{402.20}
\]
If `T>a_*`, the selected divisor is necessarily composite. If the whole interval lies in `W1 union W2`, every selected dyadic `lambda` cell can be assigned to a legal FS orientation.

Because `W1` and `W2` have equal width and are translates, this becomes an exact interval-packing problem. Solving it yields (402.4).

A concrete legal threshold may be chosen as follows.

### Regime I: `beta<7/12`
Take
\[
\boxed{T=\frac34-\beta=\frac{U_2}{2}.}
\tag{402.21}
\]
The selected interval is covered by the good union precisely when
\[
\nu>2\beta-\frac98.
\]
For `beta<9/16` the right side is negative, so the squarefree cell `nu=0` is allowed. At `beta=9/16`, `nu=0` is exactly the no-margin wall.

### Regimes II--III: `7/12<beta<13/20`
Use the connected overlap of the two windows and take
\[
\boxed{T=1-\frac32\beta+\nu=\frac{U_1}{2}.}
\tag{402.22}
\]
For
\[
\frac7{12}<\beta<\frac9{14},
\]
the endpoint-fit condition is binding and gives
\[
\nu>\frac{11\beta-6}{10}.
\]
For
\[
\frac9{14}<\beta<\frac{13}{20},
\]
the overlap itself becomes binding and gives
\[
\nu>\frac{5\beta-3}{2}.
\]

### Regime IV: `13/20<beta<3/4`
The windows need not overlap. The left `W2` interval alone is wide enough. Again set
\[
\boxed{T=\frac34-\beta.}
\tag{402.23}
\]
Then `(T,T+a_*]` lies strictly inside `W2` exactly when
\[
\nu>\frac{20\beta-11}{16}.
\]

The three internal beta breakpoints are exact:
\[
\frac7{12},\qquad\frac9{14},\qquad\frac{13}{20}.
\]
The adjacent lower-bound formulas agree at each breakpoint.

---

## 5. Exact beta projection

The first-crossing region also requires the nontrivial squarepart upper bound
\[
\nu<\beta-\frac12.
\]
The last regime is nonempty exactly when
\[
\frac{20\beta-11}{16}<\beta-\frac12,
\]
i.e.
\[
\boxed{\beta<\frac34.}
\tag{402.24}
\]
At `beta=3/4`, both sides equal `1/4` and the fixed-margin region disappears.

Thus the first-crossing squarepart candidate reaches every beta below `3/4`, which is also the maximal Route160 projected beta. It cannot exceed `3/4` using only the present FS squarepart architecture.

Useful checkpoint widths of the admissible `nu` wedge are:

- at `beta=9/16`, the squarefree boundary is reached;
- at `beta=7/12`, the lower threshold is `1/24` and the upper nontrivial boundary is `1/12`;
- at `beta=9/14`, the lower threshold is `3/28` and the available width is `1/28`;
- at `beta=13/20`, the lower threshold is `1/8` and the available width is `1/40`;
- in the final regime the width is
  \[
  \frac{3-4\beta}{16},
  \]
  which tends to zero as `beta->3/4`.

On the squarefree face `nu=0`, (402.4) gives independently
\[
\boxed{\beta<\frac9{16}}
\tag{402.25}
\]
for this exact first-crossing architecture. This strictly extends the conservative `beta<15/28` range stated in G395, but remains a candidate pending the dedicated hostile/maximal-range audits.

---

## 6. Source lengths and no factor endpoints

Every selected interval in (402.4) lies in `W1 union W2`, so the primary source restrictions are automatic:
\[
0<\lambda<\frac12,
\qquad
0<\gamma-\lambda<\frac12.
\tag{402.26}
\]
In particular
\[
T+a_*<\gamma,
\]
so the selected divisor never equals the whole kernel. Both selected factors have positive fixed-power length.

Since `T>a_*`, the outer selected divisor contains at least two tiny prime factors. The residual `e` is also nontrivial. Thus neither the old `d=1` nor `e=1` factorization endpoint is reintroduced in the first-crossing region.

---

## 7. Coprimality and coefficient ledger

The exact first-crossing identity is supported on `(d,e)=1`. Remove this coupling by
\[
1_{(d,e)=1}=\sum_{c\mid d,e}\mu(c).
\tag{402.27}
\]
For fixed `c`, write `d=c\ell`, `e=cm`. In either FS orientation both reciprocal lengths shrink by `1/c`. Corollary 2.6 therefore gains `c^{-5/4}` in the first term and `c^{-7/4}` in the second. Hence the complete c-family is absolutely summable.

The full theorem-facing family costs are:

1. `v~V`: explicitly paid in (402.6)--(402.7);
2. first-crossing `s=omega(d)`: `O(log N)`;
3. dyadic selected `d,e` cells: `N^{o(1)}` / polylogarithmic;
4. gcd expansion `c`: absolutely summable;
5. smooth/BV/Mellin pieces: polylogarithmic;
6. exact numerator-gcd layers: `N^{o(1)}` after Route156 descent;
7. material Poisson frequencies: no power cost because the original Route125 frequency length
   \[
   H\asymp N^{\beta-1/2}
   \]
   is canceled by the original Poisson prefactor `H^{-1}`.

Crucially, `H` depends on the **total** `m` exponent `beta`, not on the kernel exponent `gamma`; restoring `v` does not create an extra frequency factor.

---

## 8. Numerator descent remains compatible

Keep the first-crossing threshold and the orientation assignment frozen on the physical `(beta,nu)` block. Do **not** redefine them after descent.

For the material frequency numerator `K_j`, let
\[
g=(K_j,q),\qquad q=gq'.
\]
Since `v` is a unit on the reduced physical-overlap root,
\[
(K_j\overline{v^2},q)=(K_j,q),
\]
so squarepart multiplication commutes with numerator descent.

On good descent layers the same FS component is applied at `q'`; negative descent powers cause no new family loss. If one reciprocal variable exceeds `q'`, the Route156/161 large-gcd tail has size
\[
\boxed{
N^{\beta-\nu+\max(\lambda,\gamma-\lambda)+o(1)}.
}
\tag{402.28}
\]
It is power-saving whenever
\[
2\beta-3\nu-1<\lambda<1-\beta+\nu.
\tag{402.29}
\]
A direct comparison gives
\[
L_1,L_2>2\beta-3\nu-1,
\qquad
U_1,U_2<1-\beta+\nu
\]
throughout (402.10). Therefore **every** first-crossing cell selected from `W1 union W2` automatically lies inside the large-gcd tail-saving interval. Numerator nonprimitivity does not shrink (402.4).

---

## 9. Large-squarepart and `u=1` transitions

The first-crossing mechanism is needed only in
\[
\nu<\beta-\frac12.
\]
For
\[
\boxed{\nu>\beta-\frac12,}
\]
absolute family counting already gives
\[
N^{1/2+\beta-\nu+o(1)}=N^{1-\delta+o(1)},
\]
so the complete squarepart cell is power-saving without a first crossing.

At the exact boundary `nu=beta-1/2`, this crude count is critical. Simultaneously the open-limit tiny cap (402.1) collapses to zero. Thus the pure fixed-power tiny branch disappears in the zero-collar limit, but no blanket theorem for the entire equality-line no-good anatomy is claimed.

At the degenerate kernel endpoint
\[
u=1,\qquad m=v^2,
\]
there is no first crossing. Direct counting gives
\[
\boxed{N^{1/2+\beta/2+o(1)}},
\]
power-saving for every fixed `beta<1`.

These trivial transitions are logically separate from the `beta<3/4` first-crossing projection.

---

## 10. Physical modulus overlap is not numerator descent

Everything above is on the reduced Route153/160/161 reciprocal root where the inverse variables and squarepart are units modulo the physical modulus.

Original physical overlap
\[
(q,m)>1
\]
is a different anatomy from numerator descent
\[
(K_j,q)>1.
\]
G402 does **not** identify them or claim that Route156 removes physical overlap. In particular, squarepart factors shared with the original modulus require their own gcd/repeated-prime analysis.

Therefore (402.4) is not a whole H5 theorem.

---

## 11. Reproducibility

`outputs/G402/checker.py` uses exact rational arithmetic. It independently verifies:

- literal interval fitting against `W1 union W2` on 71,960 rational `(beta,nu)` cells;
- equivalence with the piecewise formula (402.4);
- the explicit threshold choices;
- primary source length constraints;
- the Route156/161 large-gcd tail interval on 15,699 feasible cells;
- exact breakpoint arithmetic;
- independent finite first-crossing probability/partition identities.

Final checker output:

```text
piecewise feasibility cells: 71960
threshold/source/descent cells: 15699
breakpoints: PASS
finite first-crossing instances: 23
ALL ASSERTIONS PASSED
```

These finite calculations verify algebra and combinatorics only; they are not evidence for Goldbach itself.

---

## 12. Classification

| Statement | G402 verdict |
|---|---|
| cube-free `m=u v^2`, `kappa(m)=kappa(u)` | **certified inherited algebra / independently checked** |
| FS squarepart exponents (402.6)--(402.7) | **literature-dependent, independently rederived from primary Cor.2.6** |
| simplified windows (402.11)--(402.12) | **proved exponent lemma** |
| exact tiny cap (402.1)--(402.2) | **proved exponent/anatomy lemma on the pure tiny branch** |
| first-crossing probability and separated weights | **proved lemma; independently finite-checked** |
| full `v` restoration introduces another selector/frequency power | **NO** |
| `(d,e)=1` causes a polynomial restoration loss | **NO; convergent gcd expansion** |
| first-crossing source-length endpoints | **strictly legal throughout (402.4)** |
| arbitrary numerator descent shrinks the region | **NO on the reduced root; large-gcd tail remains saving** |
| first-crossing pure-tiny squarepart deletion on (402.4) | **candidate_breakthrough pending hostile duplication/promotion** |
| maximal beta projection of this architecture | **`beta<3/4`** |
| squarefree first-crossing projection | **`beta<9/16` candidate architecture limit** |
| all Route160/161 no-good kernels | **NOT deleted; only pure tiny/T0 branch here** |
| physical modulus-overlap anatomy | **separate / OPEN here** |
| complete H5 | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 13. Provenance

Primary source independently inspected:

- É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), Lemma 2.4 p.295 and Corollary 2.6 pp.295--296. Cached PDF SHA-256:
  `DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.

Project inputs independently read/checked:

- Route156 SHA-256 `6063F27AADF8689E874076F247881931BFC2F5903516E69E480FAEC722EDA0BB`;
- Route158 SHA-256 `533C25CEE0C29E62335145FDE9C776D726CA7DF59726841BF2F710AA7B347F3C`;
- Route160 SHA-256 `CFABC5A3ABACE276CD0D1E7FE246B8AC22B01605121B55AA0C85912D90367A61`;
- Route161 SHA-256 `94C9CDA8B5CDBE8366308E46FAD85A432634379E81FBB33FAA6D31438E17EE82`;
- frozen G395 RESULT SHA-256 `B51A3733CF3378DEB25146D4C83C887C5A719A577F6CAEECB18919FE4EBFB719`.

G395's positive conclusion was **not** treated as certified. Its combinatorial selector was independently recounted and the squarepart theorem interface/exponent region was independently derived here.

**Goldbach remains OPEN.**
