# G177 TRACE — squarefree/smooth Kloosterman averages versus Route089

Date: 2026-08-29
Durable child: `goldbach-g177-260829`
Logical session: `s_fcbbd23f755c10113e9ab88d`
Mode: Goal

## 0. Scope and constraints

Task: hostile duplicate audit of whether the current Shao–Shparlinski–Wijaya squarefree/smooth Kloosterman technology can legally attach to Route089, either before or after the Route088 Poisson transform / the G167 completion interface.

Hard constraints followed:

- only task-authored workspace files are under `outputs/G177`;
- no Lean/lake;
- no push;
- zero modes, Cauchy diagonals and the exact `d=1` centered atom are never silently discarded;
- all theorem applications are checked against modulus type, normalization, weight, interval length and averaging variable.

## 1. Inputs read

Project material read in full where relevant:

- `00_RESEARCH_PROTOCOL.md`;
- `synthesis/PARENT_ROUTE_088_symmetric_Poisson_Bettin_Chandee_candidate.md`;
- `synthesis/PARENT_ROUTE_089_BV_BC_root_bridge_to_high_high_parity.md`;
- `synthesis/PARENT_ROUTE_090_high_high_short_factor_second_moment_target.md`;
- `synthesis/PARENT_ROUTE_093_shell_vs_cumulative_zero_mode_deletion_rule.md`;
- `outputs/G165/{TRACE,RESULT}.md` through `outputs/G169/{TRACE,RESULT}.md`.

Primary sources checked independently:

1. Xuancheng Shao, Igor E. Shparlinski, Laurence P. Wijaya, *Sums of Kloosterman sums over square-free and smooth integers*, Bulletin of the Australian Mathematical Society 113 (2026), 404–416, DOI `10.1017/S0004972725100609`. Cambridge lists online publication 20 Nov 2025. This is the **current formal source**.
2. The same paper's arXiv source `arXiv:2411.12113v1`, submitted 18 Nov 2024. arXiv currently has only v1. The formal journal version is materially stronger in the smooth-number section because it states the result for general nonexceptional trace functions.
3. Maxim A. Korolev, Igor E. Shparlinski, *Sums of algebraic trace functions twisted by arithmetic functions*, Pacific J. Math. 304 (2020), 505–522; arXiv `1804.01337v2`. This source is explicitly cited by the current SSW article and is the obvious signed-Möbius reciprocal-trace loophole, so it was read rather than ignored.
4. Sandro Bettin, Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, cached primary TeX `literature/bettin_chandee_1502.00769_source`, read by in-memory gzip decompression. The exact trilinear theorem and perturbation remark were checked directly.

The formal SSW journal version, not the older arXiv text, is used below whenever they differ.

## 2. Exact Route088/089 object

On a smooth fixed-share `d>1` packet, after exact gcd extraction

\[
g=(a,c),\qquad a=ga_0,\qquad c=gc_0,\qquad N=gN_0,
\]

squarefree Möbius support gives pairwise coprimality of `g,a0,c0` and

\[
\mu(a)\mu(c)=\mu(a_0)\mu(c_0).
\]

The lattice equation is

\[
a_0b+c_0d=N_0,
\]

and Poisson in the smooth `d` variable gives, for nonzero frequencies,

\[
e\!\left(N_0h\frac{\overline{c_0}}{a_0}\right),
\qquad
H_g\asymp \frac{AC}{gN},
\qquad
\text{Poisson prefactor}\asymp \frac{gD}{A}.
\]

For the favorable primitive component `g=1`, suppressing only polylogarithmic/smooth-separation losses,

\[
\mathcal E(A,C)
\asymp
\frac DA
\sum_{a\asymp A}\mu(a)
\sum_{c\asymp C}\mu(c)
\sum_{0<|h|\lesssim H}
\nu_h(a,c)
 e\!\left(Nh\frac{\bar c}{a}\right),
\qquad
H=\frac{AC}{N}.
\tag{2.1}
\]

Route088 succeeds because Bettin–Chandee acts **directly** on this reciprocal-fraction object before a parity-destroying Cauchy step. Route089 asks whether something newer reaches the residual high-high region.

## 3. What the current SSW paper actually proves

### 3.1 The modulus is a fixed prime

SSW Section 3.1 explicitly declares that `p` always denotes a prime. Both main theorems are fixed-prime-modulus statements. The phrase "over square-free integers" refers to the **parameter being summed**, not to the modulus.

Thus the headline squarefree theorem is not a theorem about Kloosterman sums modulo squarefree composite `q`.

This already mismatches both natural Route moduli:

- before Cauchy, the denominator `a_0` ranges over arbitrary squarefree Möbius support and may be prime, semiprime, near-prime or factor-rich composite;
- after the G167 dispersion/completion step, the generic modulus is
  \[
  q=\operatorname{lcm}(a_1,a_2),
  \]
  hence squarefree but generically composite of size `A^2`.

No SSW theorem averages over this varying modulus family.

### 3.2 Squarefree theorem means `|mu|`, not signed `mu`

The squarefree sum is

\[
Q_{s,p}(X)=\sum_{n\le X}|\mu(n)|\,\mathrm{Kl}_{s,p}(n),
\]

with normalized Kloosterman sums. The weight is the **positive squarefree indicator**.

The proof begins from the identity

\[
|\mu(n)|=\sum_{d^2\mid n}\mu(d),
\]

so the `mu(d)` that appears after inclusion–exclusion is only a square-divisor Möbius coefficient. It does not restore the parity sign `mu(n)` needed by Route089.

Replacing `|mu(n)|` by `mu(n)` is not a cosmetic change: it asks for cancellation with the exact sign that Route089 is trying to preserve.

### 3.3 Exact squarefree range and strength

For even positive integer `ell`, SSW Theorem 2.1 applies in the range

\[
p^{1/2+2/\ell}\le X\le p
\]

and gives, in normalized Kloosterman notation,

\[
Q_{s,p}(X)
\ll
X^{1/2}p^{1/4}
\left(\frac{p^{1/2+2/\ell}}{X}\right)^{1/[2(4\ell-3)]}
 p^{o(1)}.
\tag{3.1}
\]

For `X=p`, choosing `ell=8` yields

\[
Q_{s,p}(p)\ll p^{3/4-1/232+o(1)}.
\tag{3.2}
\]

If `X=p^theta`, the exponent of the right side of (3.1) is

\[
b_\ell(\theta)
=\frac\theta2+\frac14
+\frac{1/2+2/\ell-\theta}{2(4\ell-3)},
\]

so the saving from the trivial length `p^theta` is

\[
\delta_\ell(\theta)=\theta-b_\ell(\theta).
\tag{3.3}
\]

A numerical exact-formula scan over even `ell` gave:

- `theta=1/2`: no fixed `ell` satisfies the theorem threshold;
- `theta=9/17`: best `ell=136`, `delta≈0.01471947`;
- `theta=0.6`: best `ell=40`, `delta≈0.05015924`;
- `theta=0.75`: best `ell=16`, `delta≈0.12602459`;
- `theta=1`: `ell=8`, `delta=59/232≈0.25431034`.

The last number is important only as a **fantasy calibration** below: the theorem can be strong at a full-length prime-modulus squarefree argument, but Route089 does not generate that object.

### 3.4 The squarefree theorem does not extend to reciprocal traces

The current formal article explicitly says that its crucial Lemma 3.3, the Type-I input for Theorem 2.1, is presently only known in the needed form for Kloosterman sums and that it is not clear how to extend Theorem 2.1 to arbitrary trace functions.

This matters because for a prime denominator `p`, the pre-Cauchy reciprocal phase

\[
c\longmapsto e_p(r/c)
\]

is indeed a bounded-conductor rational exponential trace function. Therefore it would be **wrong** to reject it merely because it is a "fraction". The correct rejection is sharper: SSW's **squarefree** theorem does not apply to this general trace function, while the trace-function theorem in the paper is the **smooth-number** theorem, not the squarefree one.

### 3.5 Smooth theorem is general trace, but has the wrong integer class and sign

The formal journal version extends the smooth-number theorem to a nonexceptional isotypic trace function `K` modulo a fixed prime `p` of bounded conductor. For

\[
R_K(X,y)=\sum_{n\in S(X,y)}K(n),
\]

it gives the Theorem 2.2 bound of the shape

\[
|R_K(X,y)|
\le
\Psi(X,y)y^{1/2}p^\beta X^{-\gamma+o(1)},
\]

with the paper's saddle-point-dependent `beta,gamma`; in the very smooth regime the `y^{1/2}` factor can be removed. Thus it genuinely includes reciprocal rational exponential traces such as `e_p(r/n)` when nonexceptional.

But the Route variable is

\[
\sum_{c\asymp C}\mu(c)e_p(r/c),
\]

not the positive sum over all `y`-smooth `c`. Restricting to smooth integers loses the signed Möbius weight and leaves a large rough/squarefree complement. Such a partial arithmetic restriction is not a complete physical shell, and Route093 expressly forbids treating a partial arithmetic subsector as if a shell main/error had disappeared.

Hence Theorem 2.2 gives no complete Route089 factor box.

## 4. Kloosterman sum versus fraction versus trace: exact distinctions

Three objects must not be conflated:

1. Bettin–Chandee controls a trilinear **Kloosterman fraction** directly:
   \[
   \sum_{a,m,n}\nu_a\alpha_m\beta_n
   e\!\left(\vartheta a\bar m/n\right).
   \]
   This is why Route088 can act before Cauchy.
2. SSW Theorem 2.1 controls normalized complete **Kloosterman sums** `Kl_{s,p}(n)` as `n` ranges over squarefree integers, with fixed prime modulus `p`.
3. For fixed prime `p`, `e_p(r/c)` is a rational-function **trace function** in `c`; the SSW smooth theorem sees this class, but the SSW squarefree theorem does not.

Thus "fraction versus Kloosterman sum" is not by itself a proof of irrelevance because reciprocal exponentials are trace functions. The theorem interface still fails because the only SSW signed/squarefree-looking result is the positive `|mu|` Kloosterman theorem, not a signed-Möbius general-trace theorem.

## 5. Post-Cauchy completion: the modulus and normalization losses return

Following the independently checked G167 interface, Cauchy in the `c`-side of (2.1) and expansion gives pairs `(a1,a2)`, with

\[
r=(a_1,a_2),\qquad
q=\operatorname{lcm}(a_1,a_2)=\frac{a_1a_2}{r},
\]

and combined reciprocal phase

\[
e\!\left(NK\frac{\bar c}{q}\right),
\qquad
K=h_1\frac{a_2}{r}-h_2\frac{a_1}{r}.
\]

For generic coprime pairs,

\[
q=a_1a_2\asymp A^2,
\qquad q\ \text{squarefree composite}.
\tag{5.1}
\]

Completion in `c` gives

\[
\sum_c W(c/C)e\!\left(NK\frac{\bar c}{q}\right)
=
\frac Cq
\sum_k \widehat W(kC/q)S(k,NK;q).
\tag{5.2}
\]

The dual `k` length and determinant span are

\[
R\asymp \frac qC\asymp\frac{A^2}{C},
\qquad
L\asymp AH\asymp\frac{A^2C}{N}.
\tag{5.3}
\]

### 5.1 Normalized versus unnormalized Kloosterman

For prime `q=p`, SSW uses the normalized classical Kloosterman trace

\[
\mathrm{Kl}_{2,p}(u)=p^{-1/2}S(1,u;p)
\]

(up to the paper's standard normalization convention). Hence a completion written with the classical unnormalized `S` carries a restored factor `p^{1/2}`.

Equivalently, for a primitive multiplier,

\[
e_p(r\bar c)
=
\frac1p\sum_m S(m,r;p)e_p(-mc)
=
\frac1{\sqrt p}\sum_m \mathrm{Kl}_{2,p}(mr)e_p(-mc).
\tag{5.4}
\]

Any proposed use of SSW on (5.2) that inserts a normalized `Kl` bound but forgets the `q^{1/2}` conversion is off by a power and is invalid.

### 5.2 The averaged SSW variable is not a Route squarefree variable

After completion, the variable `k` runs through a Fourier interval with smooth coefficient `\widehat W(kC/q)`. It is not constrained to be squarefree. The other Kloosterman index is the determinant variable `K`, a sparse difference

\[
K=h_1a_2/r-h_2a_1/r,
\]

not a squarefree parameter either.

One may algebraically split `k` or `K` into squarefree/nonsquarefree parts, but SSW then bounds at most one artificially selected component and leaves the complement. It does not bound the original completed sum.

Moreover the determinant coefficient sequence is sparse and weighted; Theorem 2.1 is not an arbitrary-coefficient bilinear theorem.

### 5.3 The actual critical length misses the squarefree theorem threshold

On the symmetric line `A=C=N^t`, generic (5.1) gives

\[
q\asymp A^2,
\qquad
R=A=\sqrt q.
\]

SSW Theorem 2.1 requires

\[
X\ge q^{1/2+2/\ell}
\]

for a fixed even `ell`. Thus the natural completed Fourier length `R=\sqrt q` is **exactly below every fixed-ell admissible threshold**.

At the first post-BC symmetric collar `t=17/33`, the determinant span is

\[
L=N^{3t-1}=q^{9/17}.
\]

Even under the deliberately false favorable assumptions that

- `q` were prime rather than generic composite;
- every determinant `K` were squarefree;
- its sparse/arbitrary coefficient were replaced by the theorem's admissible unit weight;

SSW's best saving at exponent `9/17` is only about

\[
q^{-0.01471947}.
\]

The G167 post-Cauchy root normalization requires a fixed-modulus saving stronger than `q^{-1/4}` merely to bring the full Route box below exponent `N^1`. Thus this fantasy application is far too weak in the actual near-root length regime.

For comparison, at the completely unreal `X=q` endpoint SSW gives `q^{-59/232}` relative saving, slightly stronger than `q^{-1/4}`. Inserted into the G167 root calibration `N^{9/8-\delta/2}`, it would formally yield

\[
N^{9/8-59/464}=N^{463/464}.
\]

This is useful diagnostically: the theorem is not numerically weak in every imaginable geometry; it is simply attached to the **wrong modulus, wrong variable, wrong weight and wrong length** for Route089.

## 6. Lemma 3.3 loophole checked

SSW Lemma 3.3 is a fixed-prime Type-I estimate for sums schematically

\[
\sum_{d\le D}\sum_{n\in I_d}\alpha_d\,\mathrm{Kl}_{s,p}(d^r n),
\qquad |\alpha_d|\ll1,
\]

under explicit `D,N,p,ell` conditions. It is stronger structurally than Theorem 2.1's final unit squarefree sum because it allows a bounded outer coefficient.

Could it absorb the determinant weight after (5.2)? Only in a **fixed prime** modulus and only if the remaining Kloosterman argument can be organized as the required product with an unweighted interval in the second variable (smooth interval weights can be handled by partial summation). Generic Route pairs have `q=lcm(a1,a2)` squarefree composite, so the lemma still misses the dominant modulus family.

Prime `q` after this Cauchy step occurs only in highly overlapping/diagonal-type states (for squarefree `a_i`, essentially both supported on the same prime factor), not in the generic `q~A^2` off-diagonal family. Thus Lemma 3.3 cannot certify a relative-open Route089 factor box.

The SSW paper itself explicitly warns that this lemma is the obstacle to extending the squarefree theorem to general trace functions.

## 7. Signed Möbius reciprocal trace: Korolev–Shparlinski loophole

Because `e_p(r/c)` is a trace function, I checked the directly relevant signed-Möbius theorem rather than stopping at SSW.

Korolev–Shparlinski define

\[
M_p(K,X)=\sum_{n\le X}\mu(n)K(n)
\]

for a nonexceptional bounded-conductor isotypic trace function modulo a **prime** `p`. Their Theorem 2.1 gives, for fixed `epsilon>0` and

\[
X\ge p^{1/2+\epsilon},
\]

\[
M_p(K,X)
\ll
\epsilon^{-1}X\frac{\log\log p}{\log p}.
\tag{7.1}
\]

Their examples explicitly include rational exponential traces `e(psi(n)/p)` except the exceptional linear-character form. Therefore, for fixed prime `p` and `r not congruent 0 mod p`, the reciprocal trace

\[
K(c)=e_p(r/c)
\]

is a legitimate input.

This is the closest legal pre-Cauchy theorem to the Route089 signed object.

### 7.1 Smooth dyadic intervals are not the fatal issue

(7.1) is stated for initial intervals. A dyadic interval `[C/2,C]` is a difference of two prefixes, and a smooth physical weight can be treated by partial summation, provided the relevant prefix lengths remain in the theorem range. In the symmetric root/high-high geometry `C~p`, this is satisfied. Thus I do **not** reject (7.1) on a superficial smooth-weight objection.

### 7.2 Degenerate trace states remain

The reciprocal trace is nonexceptional only when the numerator is nonzero modulo `p`. In Route088 it is `r=Nh`. Prime denominators with `p|N` (or, outside the first collar, `p|h`) give a constant/degenerate trace and must be separated. To favor the method, the estimate below grants `(Nh,p)=1`; the final failure therefore does not rely on degeneracy.

### 7.3 Restore the outer prime family and Poisson factors

Restrict (2.1) to the arithmetic slice where `a=p` is prime, `p~A`, grant `(Nh,p)=1`, and use (7.1) for the `c`-sum. Triangle summation over the prime denominator family gives `~A/log A` moduli, and there are `H` frequencies. Hence

\[
\mathcal E_{a\ \mathrm{prime}}(A,C)
\ll
\frac DA\cdot\frac{A}{\log A}\cdot H\cdot
C\frac{\log\log A}{\log A}
\cdot N^{o(1)}.
\]

Using `D=N/C` and `H=AC/N`,

\[
\boxed{
\mathcal E_{a\ \mathrm{prime}}(A,C)
\ll
AC\frac{\log\log A}{(\log A)^2}N^{o(1)}.
}
\tag{7.2}
\]

On `A=C=N^t`, this is

\[
N^{2t}\frac{\log\log N}{(\log N)^2}N^{o(1)}.
\tag{7.3}
\]

At `t=1/2` it is `N loglog N/log^2 N`, which is `o(N/log N)`. But for every fixed power `t>1/2`, the extra factor `N^{2t-1}` defeats the logarithms. In particular it does not reach the first post-BC collar `t>17/33`.

And (7.2) is only a **prime-denominator arithmetic slice**, not a Route089 factor box: the semiprime, near-prime and factor-rich squarefree `a` remain.

A useful hostile fantasy is to pretend (7.1) held uniformly for **all squarefree composite denominators** with no loss. Then the outer modulus count is `A`, not `A/log A`, and the same restoration gives only

\[
AC\frac{\log\log A}{\log A}.
\tag{7.4}
\]

At the root `AC~N`, (7.4) is larger than `N/log N` by a factor `loglog A`. Thus even this fictitious composite extension would not supply the arbitrary-log/power control that Route089 needs through simple triangle aggregation. A modulus average retaining the outer Möbius sign would still be required.

The SSW introduction notes older power-saving signed-Möbius trace results in longer ranges, but those are likewise fixed-prime-modulus statements. They can improve prime-denominator subfamilies; they do not repair the missing composite/varying-modulus theorem needed for a full factor box.

## 8. Fourier completion of the signed Möbius sequence: Parseval loss

For fixed prime `q`, one can write the exact finite Fourier expansion

\[
e_q(r\bar c)
=q^{-1}\sum_m S(m,r;q)e_q(-mc).
\]

If

\[
A_q(m)=\sum_{c\asymp C}\mu(c)w(c)e_q(-mc),
\]

then exact Parseval gives

\[
\sum_{m\bmod q}|A_q(m)|^2
=q\sum_c|\mu(c)w(c)|^2
\asymp qC
\]

on a typical full squarefree-density interval. For `C~q`,

\[
\|A_q\|_2\asymp q.
\]

Thus completing first does not magically turn signed Möbius into a friendly squarefree unit weight; it converts it into essentially full Fourier `L^2` energy. SSW Theorem 2.1 cannot be applied to the `m`-sum with coefficients `A_q(m)`, and a Cauchy treatment reproduces precisely the normalization loss already isolated by G168.

## 9. CRT / composite-modulus escape checked

For squarefree composite denominator `a`, one can factor the additive character modulo `a` into local characters through CRT. This does **not** turn the Route sum into independent SSW sums modulo the prime factors:

- the same `c` is present in all local factors;
- the product is a trace-like object over a composite ring, not one fixed finite field `F_p`;
- the modulus varies with `a`;
- SSW supplies no theorem averaging these products over squarefree `a` while retaining `mu(a)`.

Applying prime-modulus bounds factor by factor and taking absolute values destroys precisely the multiplicative/sign structure one hoped to exploit. No legal CRT shortcut was found.

## 10. Relation to Route090 and Route093

SSW does not touch the Route090 exact high-high second-moment target

\[
\sum_{b,d}|M_{b,d}(N)|^2,
\]

whose expansion contains a four-Möbius affine correlation. Its statements are one-variable fixed-prime trace/Kloosterman averages, not an averaged Chowla theorem for the different-slope affine system.

Route093 remains relevant to bookkeeping: even if one bounds a selected prime/smooth/squarefree arithmetic component, that does not authorize deletion of a partial physical shell or its zero mode. Only complete smooth physical shells may use the promoted zero-mode deletion rule. The exact `d=1` centered atom remains globally coupled under Route085.

## 11. Hostile checklist verdict

- **Prime/composite modulus:** FAIL for a full Route box. SSW fixes prime `p`; Route has varying squarefree composite `a` and generic post-Cauchy `q=lcm(a1,a2)`.
- **Kloosterman sum versus fraction:** direct Route fraction is a rational trace for prime denominator, so the simplistic distinction alone is insufficient; nevertheless SSW squarefree theorem is Kloosterman-only and cannot be transferred to that trace.
- **Squarefree indicator versus Möbius sign:** FAIL. SSW squarefree theorem uses `|mu|`, not `mu`.
- **Smooth theorem:** object-class match for reciprocal trace, but support/sign mismatch; positive smooth integers are not signed squarefree Möbius support.
- **Interval length:** actual symmetric completed Fourier length is `sqrt(q)`, below every fixed-ell SSW squarefree threshold. Near the first post-BC collar the longer determinant span is only `q^(9/17)` and is sparse/arbitrarily weighted anyway.
- **Averaging variable:** FAIL. SSW averages the Kloosterman/trace argument at fixed prime modulus; Route's crucial squarefree variable is often the varying denominator/modulus. Completion produces Fourier/determinant variables without squarefree unit weight.
- **Normalization:** a `q^(1/2)` factor must be restored when converting SSW normalized Kloosterman sums back to classical `S`; omitting it gives a false gain.
- **Cauchy/completion factors:** after restoration, the G167 fixed-modulus interface needs more than `q^(-1/4)` saving at the root. Actual admissible SSW lengths do not provide anything close, and the generic modulus is not prime in the first place.
- **Signed reciprocal trace loophole:** Korolev–Shparlinski is legal for fixed prime denominator, but after outer prime/frequency restoration yields (7.2), no strict power-high-high extension and no full factor box.

## 12. Final trace conclusion

The current 2026 SSW paper does **not** certify any complete Route089 high-high factor box. Its formal journal trace-function extension is real and must be acknowledged, but it belongs to the positive smooth-number theorem; it does not preserve the signed Möbius squarefree structure needed by Route089.

The strongest exact intersection found is not a new factor box but a thin arithmetic subfamily: fixed/varying **prime** denominator with nondegenerate reciprocal trace can use Korolev–Shparlinski signed-Möbius cancellation. Simple restoration gives `AC loglog A/log^2 A` for the prime-denominator slice, useful at the exact root but power-too-large for strict high-high and already subsumed strategically by the direct Route088 BC bridge.

Therefore the residual theorem-facing obstruction remains a modulus-averaged/direct reciprocal estimate that preserves the long signed Möbius coefficient across the varying squarefree denominator family, or a genuinely different global recombination. No Goldbach closure is obtained.

## 13. Final artifact hash

Independent PowerShell `Get-FileHash -Algorithm SHA256` verification:

`RESULT.md` SHA-256 = `0e7cbd7a0c1e89814b5ae46080e6fabb72c1703774e6b41ceabf76a12f48cee9`
