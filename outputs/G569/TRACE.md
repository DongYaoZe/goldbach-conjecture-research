# G569 TRACE — direct I30 small-cross-gcd balanced product-sensitive second moment attack

Date: 2026-08-31  
Durable child: `goldbach-g569-260831`  
Logical session: `s_34524e106c53e432fb6fd485`

## 0. Protocol and scope

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G569.md`, SHA-256 `f925843573080f4eae4253e6cb50adf0527890969a941f3ec8e6284982373ab0`.

The task asks for a direct attack on the residual central I30 second moment after the hostile-certified Route214/G501 reduction. The fixed Goldbach target is an arbitrary adversarial even integer throughout. There is no target average. No Lean/lake and no push are used. G553 is read only as requested guidance; none of its proposed estimates is imported as a theorem.

The durable registry contained `goldbach-g569-260831` rather than the prompt's old `-260830` suffix; that exact persisted child was bound before substantive work.

## 1. Certified starting packet

Hostile-certified input:

- `synthesis/PARENT_ROUTE_214_candidate_I30_joint_fourier_extension.md`, SHA-256 `149164b55f18c343db7a287bc6040cc3d73e5c829d39a7628a43903b9d34194f`;
- `outputs/G501/RESULT.md`, SHA-256 `0273e0ffc5aba86f29a02469319c53519c796c349a4f13c2abc8295562797ddf`.

The relevant transformed Type-II packet has, after the already-certified joint product Fourier step and modulus-level absolute value, the shape

\[
W_C(A)
=
\sum_{l\sim L}\sum_{m\sim M}
\alpha_l\beta_m\,e_C(A\overline{lm}),
\qquad
C\asymp P,
\qquad
LM\asymp P,
\]

with the central balanced sector

\[
L,M=P^{1/2+o(1)}.
\]

The coefficient arrays are fixed in `C` and divisor-bounded; at this certified theorem interface they are arbitrary Type-II arrays. In particular, no literal surviving one-variable Möbius or `kappa` sign may be invented after the modulus-level absolute value. The target second moment is

\[
\mathcal M(P;A)
:=
\sum_{C\asymp P}|W_C(A)|^2,
\]

and the desired improvement is

\[
\mathcal M(P;A)\ll P^{11/4-\delta}
\]

for some fixed `delta>0`, uniformly on a fixed strict cell and in the inherited legal smooth localizers.

The assigned residual sector has

\[
(l_i,m_i)\le P^{1/8+o(1)},
\qquad
(l_1m_1,l_2m_2)\le P^{1/6+o(1)}.
\]

G553's proposed large-cross-gcd deletion was not used as an input theorem.

## 2. Primary-source audit

### 2.1 Irving

Primary source:

- A. J. Irving, source TeX `outputs/G483/sources/irving-src/kloost_paper2.tex`, SHA-256 `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

Irving's Type-II argument fixes one factor, applies Cauchy, and after reciprocity reaches an incomplete reciprocal sum in the modulus variable with modulus `l m_1 m_2`. Weil's square-root estimate is then restored through a positive second moment. In the balanced `Q=P`, `L=M=P^{1/2}` geometry the critical term is `P^{15/8}` before the outer restoration, exactly the Route214/G501 wall. Thus iterating the same fixed-factor Cauchy/Weil step cannot see the interaction between both product factorizations.

### 2.2 Bettin–Chandee

Primary source:

- Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, `outputs/G55/bettin_chandee_primary.tex`, SHA-256 `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.

Theorem `thm:boundTri` is the trilinear Kloosterman-fraction estimate

\[
\mathcal B(M,N,A)
=
\sum_{a,m,n}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\overline m}{n}\right)
\]

with

\[
\mathcal B
\ll
\|\alpha\|\|\beta\|\|\nu\|
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20+\varepsilon}(M+N)^{1/4}
+(AMN)^{3/8+\varepsilon}(AN+AM)^{1/8}
\right).
\]

Compressing `lm` to one product coordinate discards precisely the two factorizations G569 is instructed to preserve. The existing compressed calibration is `P^{29/10}`, still above `P^{11/4}` by `P^{3/20}`; the arithmetic gap was independently checked in `checker.py`.

### 2.3 Pascadi factorable/composite modulus theorem

Primary source:

- Alexandru Pascadi, *Non-abelian amplification and bilinear forms with Kloosterman sums*, `outputs/G305/sources/pascadi/main.tex`, SHA-256 `89bbb2e677d13d8f1f8a0b6e5f3c95bbaaf9152bb67bb6f628a3d5927330425b`.

Theorem `thm:MN-bilinear-forms-composite` states, for `c=dd'e`, `d'|d`, `(d,e)=1`, and the indicated square-factor parameter `f`,

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\ll
\|\alpha\|\|\beta\|c^{1+o(1)}
\left(
\frac{dM^3N}{c^3}+\frac{fM^2}{c^2}+\frac{f}{d^2}
\right)^{1/6}.
\]

Pascadi also proves `cor:MN-bilinear-forms-avg-c`, averaging complete Kloosterman forms over `c\asymp C` with a **fixed common divisor** `q|c` and modulus-dependent arrays dominated by fixed envelopes.

For an lcm modulus `c=ab\asymp P^2` with `a,b\asymp P`, choosing the visible factor `d\asymp f\asymp P` and `M=N\asymp P` makes all three displayed parenthetical terms `P^{-1}`, so the fixed-modulus kernel gains `P^{-1/6}`. This does not solve G569: the factor `a` varies with each product pair. Fixing `a` to make it the common divisor in the modulus-average corollary removes the missing `a`-average, while choosing only the truly fixed small gcd gives no useful factorable structure. The corollary cannot be applied with a dyadic-but-varying divisor as though it were one fixed `q`.

### 2.4 Blomer–Pascadi all-moduli bilinear theorem

Primary source:

- Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, `literature/blomer_pascadi_2607.24311/main.tex`, SHA-256 `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.

Their balanced theorem gives

\[
\sum_{m,n}\alpha_m\beta_n S(am,n;c)
\ll
\|\alpha\|\|\beta\|c^{1+o(1)}
\left(
\frac{N^{1/8}}{c^{3/32}}
+\frac{N^{5/16}}{c^{3/16}}
+\frac{N^{2/3}}{c^{7/18}}
\right).
\]

At `N=\sqrt c`, this saves `c^{-1/32}`. In G569's completed primitive lcm coordinate, however, after CRT one factor has modulus `a\asymp P` while the natural `(b,k)` lengths are both `\asymp P`, i.e. full-modulus length rather than the square-root regime. Alternatively treating the whole lcm `ab\asymp P^2` gives a different obstruction: the lcm itself varies with `(a,b)`, and applying a fixed-modulus theorem independently loses the required global modulus average.

## 3. First unconditional gain: close products are harmless

Put

\[
n=lm,
\qquad
\gamma_n:=\sum_{lm=n}\alpha_l\beta_m.
\]

Because the Type-II arrays are divisor-bounded and the number of factorizations is at most a divisor function,

\[
|\gamma_n|\le P^{o(1)}.
\]

Expand the second moment:

\[
\mathcal M
=
\sum_{C\asymp P}
\sum_{n_1,n_2\asymp P}
\gamma_{n_1}\overline{\gamma_{n_2}}
 e_C\!\left(A(\overline{n_1}-\overline{n_2})\right),
\]

with the inherited unit restrictions understood.

The exact product diagonal `n_1=n_2` contributes only

\[
\ll P^{2+o(1)}.
\]

For `D>=1`, the number of ordered pairs `n_1,n_2\asymp P` satisfying

\[
0<|n_1-n_2|\le D
\]

is `O(PD)`. Paying the physical `C\asymp P` family trivially therefore gives

\[
\boxed{
\mathcal M_{0<|n_1-n_2|\le D}
\ll P^{2+o(1)}(D+1).
}
\]

Hence for every fixed `eta>0`,

\[
D\le P^{3/4-\eta}
\quad\Longrightarrow\quad
\boxed{
\mathcal M_{\rm close}
\ll P^{11/4-\eta+o(1)}.
}
\]

This is a genuine fixed-power component deletion and uses neither G553 nor any new external theorem.

Therefore the unresolved central core may be sharpened to

\[
\boxed{
|l_1m_1-l_2m_2|\ge P^{3/4-o(1)}.
}
\]

## 4. Internal gcd wall is exactly the elementary counting boundary

Dyadically let

\[
(l,m)\asymp H.
\]

Writing `l=hl'`, `m=hm'` shows that the number of balanced factor pairs in a block `h\asymp H` is

\[
\ll P^{1+o(1)}H^{-1}.
\]

Thus for two sides with internal gcd blocks `H_1,H_2`, even paying all `C\asymp P` trivially gives

\[
\boxed{
\mathcal M(H_1,H_2)
\ll
P^{3+o(1)}(H_1H_2)^{-1}.
}
\]

Consequently

\[
H_1H_2\ge P^{1/4+\eta}
\]

is already `P^{11/4-\eta+o(1)}`. The assigned residual conditions `H_i\le P^{1/8+o(1)}` therefore sit exactly at the elementary boundary `H_1H_2=P^{1/4+o(1)}`. This explains rather than removes the `1/8` wall.

## 5. Cross gcd without G553: the trivial count is insufficient

Let

\[
g=(n_1,n_2)\asymp G,
\qquad
n_1=ga,\quad n_2=gb,\quad (a,b)=1.
\]

The number of product-value pairs with `g\asymp G` is at most

\[
P^{2+o(1)}G^{-1}.
\]

After paying `C\asymp P`,

\[
\mathcal M_G\ll P^{3+o(1)}G^{-1}.
\]

At the top of the assigned residual range `G=P^{1/6}`, this is

\[
P^{17/6+o(1)},
\]

which exceeds `P^{11/4}` by the fixed exponent `1/12`. Thus no claimed large-cross-gcd deletion is being smuggled in from G553; a genuinely oscillatory estimate is needed even near the `1/6` boundary.

## 6. Exact lcm reciprocity preserving both products

Let

\[
n_1=ga,\qquad n_2=gb,\qquad(a,b)=1,
\qquad
L=[n_1,n_2]=gab.
\]

Assume `(C,n_1n_2)=1`, which is the Type-II inverse support. Additive reciprocity gives

\[
e_C(A\overline n)
=
e\!\left(\frac{A}{Cn}\right)
 e_n(-A\overline C).
\]

Using one inverse of `C` modulo `L` for both factors gives the exact squared-phase identity

\[
\boxed{
 e_C(A\overline{n_1})
 \overline{e_C(A\overline{n_2})}
 =
 e\!\left(\frac{A(b-a)}{CL}\right)
 e_L\!\left(A(a-b)\overline C\right).
}
\tag{6.1}
\]

This was verified in 46,435 exact finite cases by `checker.py` (maximum numerical error `2.976e-13`).

A useful arithmetic fact is

\[
\boxed{(a-b,ab)=1.}
\tag{6.2}
\]

Thus the new finite numerator is primitive against the large coprime quotient factors unless non-primitivity already comes from `A`. In particular no `gcd(a-b,ab)` loss is hiding in the far-difference core.

The real factor in (6.1) is smooth on `C\asymp P`. In the inherited Route214/G501 ranges, `|A|` is at most the legal conductor scale, and

\[
\frac{|A||a-b|}{PL}=P^{o(1)}
\]

(in the main central power ledger it is `O(1)`). It can therefore be included in the smooth `C`-weight without creating a new power loss.

## 7. Completion and the primitive `g=1` double-Kloosterman core

For a smooth dyadic `C`-weight `\Psi`, Poisson summation on residue classes modulo `L` gives schematically, with the standard Fourier transform convention,

\[
\sum_{(C,L)=1}\Psi(C/P)e_L(B\overline C)
=
\frac{P}{L}
\sum_{k\in\mathbb Z}
\widehat\Psi(kP/L)S(B,k;L),
\]

up to the harmless sign convention in `k`. Hence the material dual length is

\[
|k|\ll L/P\,P^{o(1)}\asymp P/G.
\]

Already the primitive subfamily `g=1` is a compulsory part of any whole-core theorem. There

\[
L=ab,\qquad a,b\asymp P,\qquad(a,b)=1,\qquad B=A(a-b).
\]

CRT gives the exact factorization

\[
\boxed{
S(A(a-b),k;ab)
=
S(-A,k\overline b;a)
S(A,k\overline a;b).
}
\tag{7.1}
\]

Here `\bar b` is modulo `a` and `\bar a` modulo `b`. `checker.py` verified (7.1) in 5,688 finite cases, with maximum error `6.426e-13`, including nonunit values of `A`.

Equation (7.1) is the main structural output of G569. It preserves both product factorizations, but it also exhibits the obstruction precisely: the two Kloosterman factors are **cross-coupled**. The first modulus `a` sees `\bar b`; the second modulus `b` sees `\bar a`.

If one fixes `a`, the natural `b`- and `k`-ranges both have length `\asymp a`, not `\sqrt a`. Thus the strongest current square-root-length fixed-modulus bilinear theorems do not give their headline gain on this factor. Bounding the other Kloosterman factor first by Weil destroys the cross-coupled phase before a second theorem can use it. Conversely, treating `ab` as a single modulus recovers square-root argument lengths but loses the required average over its varying factorization.

This is a genuine theorem-interface mismatch rather than an exponent bookkeeping accident.

## 8. Why the tested published interfaces do not close the far core

### 8.1 Bettin–Chandee

Compressing each `lm` to a single variable forgets the exact factorization that produced (7.1). The known compressed exponent remains `29/10`, a gap `3/20` above `11/4`.

### 8.2 Pascadi fixed factorable modulus

For one fixed `ab` the factorization can produce a real kernel saving (the model `d=f=M=N=P`, `c=P^2` gives `P^{-1/6}`). But there are a `P^2`-scale family of possible lcm moduli/product pairs. Applying the fixed-modulus theorem independently does not recover the missing global average.

### 8.3 Pascadi modulus average

The modulus-average corollary requires a fixed common divisor `q` of every modulus in that average. In G569 the useful large divisor is the varying product quotient `a` or `b`. Freezing it makes the corollary legal but discards the same outer family whose cancellation is needed. Taking only the genuinely fixed small gcd does not expose the balanced factorization.

### 8.4 Blomer–Pascadi

The `c^{-1/32}` critical saving applies when both argument lengths are `\sqrt c`. After CRT at fixed factor `a`, both remaining natural lengths are `\asymp a`. Treating the full lcm `ab` restores square-root length but again changes the problem into a varying-modulus/factorization average outside the printed fixed-modulus theorem.

### 8.5 Spectral/Kuznetsov interpretation

The lcm completion has indeed manufactured complete Kloosterman sums, so a spectral route is conceptually natural. But standard one-level Kuznetsov averages levels/moduli independently of the coefficient sequence. Here the level `ab`, the numerator `A(a-b)`, and the two factorizations are locked together. The current published fixed-level/fixed-common-divisor interfaces do not perform that coupled average.

## 9. Signed pre-second-moment alternative: where it must begin

At the Route214/G501 transformed Type-II interface the modulus-level absolute value has already been taken and Vaughan's Type-II coefficients are certified only as fixed divisor-bounded arbitrary arrays. Therefore G569 cannot legally assert a surviving Möbius or `kappa` sign in `alpha_l` or `beta_m` and invoke Möbius cancellation.

A signed alternative is still viable as a **different future route**, but it must reopen the physical Route214 packet before that absolute-value/Cauchy step and carry the original Möbius/`kappa` anatomy through both product factorizations. That is outside the certified starting object of this child.

The Type-I coprimality Möbius expansion in G501 is unrelated: Type II absorbs its coprimality into the arbitrary arrays, so that fixed divisor sign cannot be recycled as a central Type-II random sign.

## 10. Sharpened surviving theorem target

Combining the proved component deletions, a successor theorem no longer needs to treat the whole naive central second moment. For any fixed small `eta>0`, it suffices to prove a fixed saving on the sector

\[
\boxed{
\begin{gathered}
l_i,m_i=P^{1/2+o(1)},\\
(l_i,m_i)\le P^{1/8+o(1)},\\
(l_1m_1,l_2m_2)\le P^{1/6+o(1)},\\
|l_1m_1-l_2m_2|\ge P^{3/4-\eta},
\end{gathered}}
\]

while preserving the original factorized coefficient

\[
\alpha_{l_1}\beta_{m_1}
\overline{\alpha_{l_2}\beta_{m_2}}.
\]

A theorem of the form

\[
\boxed{
\mathcal M_{\rm hard}(P;A)
\ll P^{11/4-\delta}
}
\]

for some fixed `delta>0`, uniformly in the inherited fixed adversarial target and legal smooth localizers, would finish the residual central second-moment task together with the already-proved close-product and side-layer estimates.

The primitive `g=1` lcm-completed coordinate (7.1) is a minimal diagnostic subproblem for such a theorem: it asks for simultaneous cancellation in a coupled `(a,b,k)` family of two complete Kloosterman sums, not for another independent fixed-modulus estimate.

## 11. Side layers and component-vs-whole discipline

G569 modifies only the central transformed Type-II main-prime layer.

- **Principal layer:** remains under the inherited certified Route214/G501 treatment; no new claim is made.
- **Zero frequency:** remains under the inherited centered-density cancellation; G569's completion concerns the nonzero Type-II packet.
- **Nonunit numerator:** identities (6.1) and (7.1) remain algebraically valid, but analytic Kloosterman bounds must retain `(A,L)` gcd factors. Since `(a-b,ab)=1`, any new non-primitivity comes from `A`, not from the product difference. No uniform deletion of these gcd layers is claimed here beyond inherited descents.
- **Prime powers:** remain under G501's physical prime-power removal; G569 does not enlarge them to the completed lcm family.
- **G553 large-cross-gcd proposal:** guidance only, not used to certify any G569 estimate.

Therefore the verdict is a **positive component localization and structural sharpening, not a complete I30 deletion**. Binary Goldbach remains OPEN.

## 12. Reproducibility

`outputs/G569/checker.py` verifies:

1. exact lcm reciprocity (6.1): 46,435 cases;
2. `(a-b,ab)=1`: 1,507 coprime pairs;
3. CRT double-Kloosterman factorization (7.1): 5,688 cases;
4. close-product, internal-gcd, cross-gcd and literature-comparison exponent arithmetic;
5. finite close-product pair counts.

Final line:

`ALL G569 CHECKS PASSED`

No computational check is used as a proof of Goldbach or of an infinite analytic estimate; it only validates the exact algebra and exponent ledger used above.
