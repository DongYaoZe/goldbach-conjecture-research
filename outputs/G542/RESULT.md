# G542 RESULT — independent hostile certification of the two-split MPSSh U1 component

Date: 2026-08-31

## Verdict

\[
\boxed{\textbf{PASS / INDEPENDENT HOSTILE CERTIFICATION}}
\]

G542 independently reproduces and certifies G526's two-residual-split MPSSh component before reading G526 or its derived synthesis.

On the hostile-certified Route200/205/213 primitive squarefree giant-prime/tiny-residual balanced Type-III component, write

\[
q=pr\asymp N^{1/2},\qquad
p=N^{1/2-\rho+o(1)}\ \text{prime},\qquad
r=N^{\rho+o(1)},
\]

and

\[
d,\ell,k\asymp T=P^{1/3}=N^{\beta/3+o(1)},
\qquad \frac9{16}<\beta<\frac7{12},
\qquad 0\le\rho\le2\beta-1.
\]

Splitting exactly two of `d,ell,k` into residue classes modulo `r` turns the residual CRT character into a bounded **unary** coefficient on the unsplit variable.  The prime-field theorem-facing lengths are exactly

\[
\boxed{T,\quad T/r,\quad T/r.}
\]

With the optimal Macourt--Petridis--Shkredov--Shparlinski Theorem 6.1 assignment

\[
\boxed{X=T,\qquad Y=Z=T/r,}
\]

the Ayyad--Cochrane--Zheng multiplicative-energy estimate for translated inverse intervals and exact fractional-moment restoration of the two residue families give

\[
\boxed{
|\mathcal B_{2\rm split}|
\lesssim
p^{1/4}T^{30/13}r^{23/52}.
}
\tag{1}
\]

Relative to `T^3=N^beta`, this is the theorem factor

\[
\boxed{
N^{1/8-3\beta/13+5\rho/26+o(1)}.
}
\tag{2}
\]

Route200's already-certified missing exponent is

\[
\Delta_{200}(\beta)=\frac{16\beta-9}{24}.
\]

After restoring that full deficit, the net exponent is

\[
\boxed{
\frac{-39+68\beta+30\rho}{156}.
}
\tag{3}
\]

Hence the exact strict component deletion region is

\[
\boxed{68\beta+30\rho<39.}
\tag{4}
\]

Equivalently, inside the inherited post-`9/16` structural core,

\[
\boxed{
\frac9{16}<\beta<\frac{39}{68},
\qquad
0\le\rho<\frac{39-68\beta}{30}.
}
\tag{5}
\]

The physical ceiling `rho<=2beta-1` is automatically weaker in (5).  The formal residual ceiling at the old wall `beta=9/16` is

\[
\boxed{\rho<1/40},
\]

and the zero-height right endpoint is

\[
\boxed{\beta<39/68=0.573529\ldots .}
\]

This is a local balanced Type-III component theorem. It does **not** close the whole grouped Vaughan-B/U1 packet, transition/equality collars, H5, or Goldbach.

---

## 1. Blind hostile duplication certificate

Before freezing `PROVISIONAL.md`, G542 did **not** read:

- G505;
- G510;
- G524;
- G525;
- G526;
- Route229;
- Route233;
- Route234;
- any synthesis derived from G526.

The blind derivation used only the protocol/task, hostile-certified pre-MPSSh geometry, and primary literature.

Frozen blind provisional SHA-256:

`f471f028962f48ef095d9d52cc09a4aa87a3f1150785b7a99a304038cc2d68fb`

`PROVISIONAL.md` was set read-only before unblinding and remained unchanged afterward.

After the freeze, G526/Route229/Route234 were read.  Every substantive normalization, theorem hypothesis, restoration exponent and exceptional-sector conclusion agreed with the blind G542 derivation. No repair to the provisional mathematics was required.

---

## 2. Exact CRT map

On the primitive component `(d ell k,pr)=1`, CRT gives

\[
 e_{pr}(K\overline{d\ell k})
 =
 e_p\!\left(K\overline r\,\overline d\,\overline\ell\,\overline k\right)
 e_r\!\left(K\overline p\,\overline d\,\overline\ell\,\overline k\right).
\tag{6}
\]

Split, for example,

\[
d=a+rx,\qquad \ell=b+ry,\qquad (ab,r)=1.
\]

The residual factor is now

\[
\boxed{
 e_r(C_{a,b}\overline k),
\qquad C_{a,b}=K\overline p\,\overline a\,\overline b\pmod r,
}
\tag{7}
\]

so it is a modulus-one unary twist of the existing `k` coefficient.

Modulo the giant prime, set `c_a=a\bar r`, `c_b=b\bar r`. Then

\[
\boxed{
 e_p\!\left(
 K\overline r^{\,3}
 \overline{(x+c_a)(y+c_b)k}
 \right)
}
\tag{8}
\]

is exactly a three-set product character in `F_p` after passing to inverse sets.  No approximate CRT step or target averaging is used.

The Möbius/kappa signs and inherited Type-III coefficients remain unary bounded/divisor-log-bounded weights; ordinary smooth tensorization costs only `N^{o(1)}`.

---

## 3. Split-count minimality: precise statement

The hostile audit finds an important wording distinction.

- **Zero splits:** the residual factor depends jointly on all three variables.
- **One split:** the residual factor depends jointly on the two unsplit variables.
- **Two splits:** the residual factor is unary, as in (7).
- **Three splits:** the residual factor is constant, but the third shortening is unnecessary.

Therefore

\[
\boxed{
\text{two splits are exactly minimal for the unary MPSSh }S\text{ interface.}
}
\]

However, Macourt--Petridis--Shkredov--Shparlinski Theorem 6.1 also contains a more general `T` theorem with arbitrary bounded **pairwise** coefficients.  Thus one split is already source-legal for that weaker theorem.

So “two is minimal for MPSSh legality” is false if read literally; the correct statement is “two is minimal for the stronger unary/separable `S` interface which produces the tiny-residual polygon (4).”  G526 independently records the same distinction.

---

## 4. Primary MPSSh theorem interface

The primary paper defines

\[
S(\mathcal X,\mathcal Y,\mathcal Z)
=\sum_{x,y,z}\alpha_x\beta_y\gamma_z e_p(xyz)
\]

with arbitrary unary coefficients bounded by one, and

\[
T(\mathcal X,\mathcal Y,\mathcal Z)
=\sum_{x,y,z}\rho_{x,y}\sigma_{x,z}\tau_{y,z}e_p(xyz)
\]

with arbitrary pairwise coefficients bounded by one.

Theorem 6.1 gives

\[
\boxed{
S\lesssim
p^{1/4}X^{3/4}Y^{21/26}Z^{1/2}E^\times(\mathcal Z)^{1/8},
\qquad Y\le p^{1/2},
}
\tag{9}
\]

and

\[
\boxed{
T\lesssim
p^{1/8}X^{7/8}Y^{47/52}Z^{47/52}+XYZ^{3/4},
\qquad Y,Z\le p^{1/2}.
}
\tag{10}
\]

Here `lesssim` means a `p^{o(1)}` loss.  The printed theorem has no hidden ordering condition such as `X>=Y>=Z`.

Primary source cached under G542:

- `sources/mpssh_primary.tex`, SHA-256 `f8538608572f63747b9a7216638d491f65ab8728119381abf9bdc70a2ff58fa0`.

---

## 5. Exact one-long/two-short geometry

Each balanced variable has length

\[
T=N^{\beta/3+o(1)}.
\]

Fixing a residue class modulo `r=N^{rho+o(1)}` leaves an arithmetic-progression block of length

\[
U=T/r=N^{\beta/3-\rho+o(1)}.
\]

Exactly two splits therefore give

\[
\boxed{\{T,U,U\}.}
\]

The prime-field inverse map is injective on each block.  In the final polygon, `T<p` by a fixed power and `(p,r)=1`, so no two distinct localized integers collapse modulo `p` and zero is absent.

---

## 6. Translated/inverted interval energy

A split variable is

\[
d=a+rm.
\]

Modulo `p`,

\[
\overline d=\overline r\,(m+a\overline r)^{-1}.
\]

Hence its field set is a nonzero dilation of the inverse of a translated interval.

Ayyad--Cochrane--Zheng's primary box theorem gives, for an interval `I` of length `U`,

\[
\boxed{
E^\times(I)
\ll \frac{U^4}{p}+U^2\log^2p.
}
\tag{11}
\]

Multiplicative energy is exactly invariant under inversion and nonzero dilation, so the same estimate applies to the theorem-facing split inverse set.  If

\[
U\le\sqrt p,
\]

then

\[
\boxed{E^\times(I^{-1})\ll U^{2+o(1)}.}
\tag{12}
\]

The primary ACZ PDF is cached at `sources/ayyad_cochrane_zheng_1996.pdf`, SHA-256

`a208233520373a89b64ae6c8f93b29276a284eaa8fb3e529ea6093374d72ea6a`.

---

## 7. Exhaustive `X,Y,Z` assignment audit

Using (12), the unary theorem becomes

\[
S\lesssim p^{1/4}X^{3/4}Y^{21/26}Z^{3/4}.
\tag{13}
\]

The effective powers sum to

\[
\frac34+\frac{21}{26}+\frac34=\frac{30}{13}.
\]

### Optimal A: long X

Take

\[
(X,Y,Z)=(T,U,U).
\]

For actual residue-block lengths `U_a,U_b`, concavity gives

\[
\sum_aU_a^{21/26}\le r^{5/26}T^{21/26},
\qquad
\sum_bU_b^{3/4}\le r^{1/4}T^{3/4}.
\]

Therefore

\[
\boxed{
B_A\lesssim
p^{1/4}T^{30/13}r^{23/52}.
}
\tag{14}
\]

The key family cost is

\[
\boxed{r^{23/52}},
\]

not a guessed `r^2` and not a free `r^0`.

### B: long Y

Take `(X,Y,Z)=(U,T,U)`.  Both split variables land in exponent-`3/4` roles, so the residue penalty is `r^(1/2)`. The resulting strict line is

\[
68\beta+39\rho<39,
\]

strictly weaker for positive `rho`, and the long set is also subject to `Y<=sqrt(p)`.

### C: long Z

Take `(X,Y,Z)=(U,U,T)`.  The residue penalty again equals `r^(23/52)`, so this ties A at power level.  It additionally requires the long energy slot to satisfy `T<=sqrt(p)` in order to use (12).  That condition is automatic inside (5), but A is the cleaner theorem orientation.

There is no omitted unary permutation with a larger source-legal region.

---

## 8. Theorem side conditions are automatic in the polygon

For optimal A,

\[
Y=Z=U=T/r.
\]

Both MPSSh's size condition and the ACZ nearly-diagonal energy branch require

\[
U\le\sqrt p,
\]

equivalently

\[
4\beta-6\rho\le3.
\]

This holds with fixed margin throughout (5).  Even the tied long-Z orientation's stronger condition

\[
T\le\sqrt p
\iff4\beta+6\rho\le3
\]

holds throughout (5).  A PowerShell-only exact checker independently verifies both implications.

---

## 9. Exact residue-family restoration and polygon

Equation (14) gives

\[
\begin{aligned}
B_A
&\lesssim
N^{\frac14(1/2-\rho)}
N^{(30/13)(\beta/3)}
N^{(23/52)\rho}\\
&=
N^{1/8+10\beta/13+5\rho/26+o(1)}.
\end{aligned}
\]

Dividing by `T^3=N^beta` produces

\[
N^{1/8-3\beta/13+5\rho/26+o(1)}.
\]

Adding Route200's exact deficit gives

\[
\frac18-\frac{3\beta}{13}+\frac{5\rho}{26}
+\frac{16\beta-9}{24}
=
\boxed{
\frac{-39+68\beta+30\rho}{156}.
}
\]

This is negative with fixed margin exactly under (4).

The polygon line meets the structural ceiling `rho=2beta-1` at

\[
\beta=69/128<9/16,
\]

so no additional physical `rho` cap binds in the actual post-wall interval.

As an exact witness, G526's point

\[
(\beta,\rho)=\left(\frac{113}{200},\frac1{200}\right)
\]

has

\[
39-68\beta-30\rho=\frac{43}{100},
\]

hence final exponent surplus

\[
\boxed{43/15600}.
\]

G542's derivation did not need this witness, but it provides a simple post-unblind numerical cross-check.

---

## 10. One-split `T` side architecture

One split leaves a pairwise residual coefficient and is therefore legal for the printed `T` theorem.  Its best relevant first-term orientation gives

\[
350\beta-18\rho<195,
\]

while the mandatory long-set condition from `Y,Z<=sqrt(p)` gives

\[
\rho\le\frac12-\frac{2\beta}{3}.
\]

These can overlap post-wall only while

\[
\boxed{\beta<102/181=0.563535\ldots .}
\]

The second `T` term is easier in the whole current beta strip.  Thus one split yields a genuine but narrow pairwise side component; it does not improve the main two-split tiny-residual polygon or its `39/68` right endpoint.

This independently verifies why the useful notion of “minimal” is minimality for the **unary `S` gain**, not for theorem syntax alone.

---

## 11. Nonunit, zero/principal, exceptional-numerator and prime-power sectors

### Nonunits

The component is primitive: `(d ell k,pr)=1`.  The split residue classes are therefore units modulo `r`, and the unsplit variable remains a unit.  Restricting fractional-moment sums to reduced residue classes only decreases them.

On the giant-prime side, every balanced variable is `<p` by a fixed power in (5), so zero modulo `p` is absent automatically.

### Zero/principal

G542 estimates only the nonzero material balanced Type-III packet.  The hostile-certified pre-MPSSh integration removes the complete Route125 zero mode globally before the physical-`q` partition.  G542 does not re-delete or reconstruct that principal/zero packet.

### Exceptional numerator

The material-frequency length is

\[
H=N^{\beta-1/2+o(1)}.
\]

Throughout (5), `H<p` by a fixed power. Therefore a nonzero material frequency cannot be divisible by the giant prime.  If the prime-field numerator contains the fixed target `N`, nonprimitivity reduces to `p|N`.

For fixed adversarial `N`, only `O(1)` giant primes `p>N^{1/3+o(1)}` can divide `N`; this exceptional family is directly power-negligible. No average over targets is used.

A gcd between the residual numerator and `r` causes no theorem problem: the residual phase after two splits is merely a bounded unary coefficient.

### Prime powers

The modulus component is primitive squarefree.  The giant factor occurs only once; since `p>N^{1/3+o(1)}` and `q~N^{1/2}`, `p^2` cannot divide `q`.  Nonsquarefree residual moduli remain in the inherited prime-power correction rather than this theorem.

Prime powers in a von-Mangoldt Type-III coefficient are source-legal after logarithmic normalization because MPSSh accepts arbitrary bounded unary coefficients; they need not be replaced by primes before applying the theorem.

---

## 12. Fixed-target, signs, and family-count guardrails

- `N` stays fixed and adversarial throughout.
- No target averaging occurs in MPSSh or the energy estimate.
- Möbius/kappa signs are retained as theorem coefficients.
- No cancellation credit is taken from those signs outside the cited theorem.
- Divisor/log amplitudes and smooth tensorization cost only `N^{o(1)}`.
- The two split residue families are restored by their actual fractional moments, producing `r^(23/52)`.
- Equality `68beta+30rho=39` is not a theorem point because the primary theorem and localizations carry subpower losses.
- Transition/equality collars and the complete grouped Vaughan-B/U1 atom remain outside this component certificate.

---

## 13. Independent checker

Because the G542 task forbids Python, the audit uses

- `CHECKER.ps1`;
- `CHECKER.txt`.

The checker uses integer arithmetic and passed all tests. It verifies:

1. the exact equivalence between the restored saving inequality and `68beta+30rho<39`;
2. automatic inclusion in `rho<2beta-1`;
3. the MPSSh/energy `sqrt(p)` conditions for the optimal assignments;
4. the strict comparison `23/52<1/2`;
5. the old-wall residual ceiling `1/40`;
6. the zero-height endpoint `39/68`.

The finite grid is diagnostic only; the algebra above is the proof.

---

## 14. Post-unblind comparison and promotion consequence

After the blind freeze, G542 read G526 and its parent-facing synthesis.

G526 frozen RESULT SHA-256:

`676444377ee43579fdd97522e72bd1c774487dec92bacefe6f893d4325b80873`

G526 independently has the same:

- CRT formula and exact two-split unary reduction;
- one-split pairwise legality nuance;
- `(T,T/r,T/r)` theorem sizes;
- ACZ inverse-interval energy;
- optimal `X=T,Y=Z=T/r` assignment;
- exact `r^(23/52)` restoration;
- relative exponent (2);
- final exponent (3);
- polygon (4)/(5);
- `1/40` left-wall residual ceiling;
- `39/68` right endpoint;
- one-split side wedge ending at `102/181`;
- exceptional/nonunit/zero/prime-power ledger;
- component-only scope.

Route229 explicitly classified G526's two-split result as a high-confidence parent-checked candidate requiring a fresh independent duplicate before hostile promotion. G542 is that fresh duplicate.

Therefore the parent may promote the two-split MPSSh balanced Type-III component from **candidate** to **hostile-certified component theorem**, subject to the same strict fixed-margin and component-vs-whole guardrails.

---

## 15. Infrastructure / completion status

The G542 packet itself states that Git, Python and the Python LWS CLI are under repair and instructs children to defer registry completion rather than block mathematics.

Accordingly:

- after reading the task, G542 invoked no Git, Python or Python LWS CLI;
- two pre-task-read Python-LWS bind attempts had already failed with `unknown child dispatch` and changed no Goldbach workspace file;
- all Goldbach-workspace writes are under `outputs/G542`;
- `PROVISIONAL.md` was frozen read-only before unblinding;
- `RESULT.md` will be frozen read-only and hashed with PowerShell `Get-FileHash`;
- durable child registry completion is **deferred by explicit task instruction** until the infrastructure repair is over;
- the native Local Shell Goal session is completed normally.

No Lean/lake. No push.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
