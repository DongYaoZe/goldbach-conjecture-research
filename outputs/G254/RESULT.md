# G254 RESULT — selector small-radical structure does not remove Route117's tiny-m obstruction

Date: 2026-08-30  
Durable child: `goldbach-g254-260830`  
Logical session: `s_8b82e6e78da4c37545d25c0b`

## Verdict

**[proved reduction + negative theorem-interface certificate]** The selector condition

\[
\nu_R(y)=\mu(y)1_{s_R(y)\le R},
\qquad
R=\exp((\log\log(3N))^3),
\]

does give exact extra structure inside Route117's highly unbalanced large-`bd`/tiny-`m` geometry, but it does **not** make the first nonempty layer `m=2` controllable by the currently audited beta-sieve, all-residue Möbius Bombieri--Vinogradov, reciprocal-zeta, or complementary-divisor mechanisms.

The main conclusions are:

1. **A legal common coordinate exists, but one must insert the selector before Route117's proper-divisor transform.** For a high-divisor cutoff `Q>1`, the selector-projected high-`a` packet is exactly
   \[
   \boxed{
   \mathcal H_R(Q;N)=
   -\sum_{\substack{b\ge2,d\ge1,m\ge2\\dm>Q\\bdm<N}}
   (\log b)\mu(d)\nu_R(N-bdm).
   }
   \tag{G254.1}
   \]
   Endpoint/central cutoffs may be inserted identically on both sides. It is **not** legitimate to inherit Route117's naked low-`bd` BV deletion merely by multiplying its survivor by the selector. Consequently `bd>Q_*` is used below only as an exact geometric subregion of (G254.1), not as a proved approximation to the whole selector packet.

2. **[proved lemma] Some fixed `m` layers vanish identically from forced gcd structure.** Let `g=(N,m)`. Since `g|N-bdm` for every `(b,d)`, the entire layer is zero if either `g` is not squarefree or `s_R(g)>R`. If `g` is squarefree and `s_R(g)<=R`, then writing `N-bdm=gz`, every nonzero term satisfies `(g,z)=1` and
   \[
   \boxed{
   \nu_R(gz)=\mu(g)\mu(z)1_{(g,z)=1}
   1_{s_R(z)\le R/s_R(g)}.
   }
   \tag{G254.2}
   \]
   This is a genuine selector gain for special `m`, but it is not uniform.

3. **[proved reduction] The first nonempty layer `m=2` survives for every even `N`.** Write `N=2M`. Then exactly
   \[
   \boxed{
   \nu_R(2z)=
   -\mu(z)1_{z\ \mathrm{odd}}1_{s_R(z)\le R/2}.
   }
   \tag{G254.3}
   \]
   Hence the large-`bd` `m=2` sublayer is
   \[
   \boxed{
   \mathcal T_2(N)=
   \sum_{\substack{b,d\\2d>Q,\ bd>Q_*\\2bd<N}}
   (\log b)\mu(d)\mu(M-bd)
   1_{M-bd\ \mathrm{odd}}
   1_{s_R(M-bd)\le R/2},
   }
   \tag{G254.4}
   \]
   with the inherited central endpoint restriction if desired.

4. **[hard-correlation certificate] Selector sparsity leaves a constant-`b`, fixed-target two-Möbius correlation of density far above the target.** There is a uniform choice using only `b=2` or `b=3`:
   - if `M` is odd, the `b=2` rough subcell contains
     \[
     (\log2)\sum_{d\in I}\mu(d)\mu(M-2d)
     1_{P^-(M-2d)>R};
     \tag{G254.5}
     \]
   - if `M` is even and `3\nmid M`, the `b=3`, odd-`d` subcell contains
     \[
     (\log3)\sum_{d\in I}\mu(d)\mu(M-3d)
     1_{P^-(M-3d)>R};
     \tag{G254.6}
     \]
   - if `M` is even and `3\mid M`, write `M-3d=3(M/3-d)` and restrict to odd `d` with `3\nmid M/3-d`; the selector retains the rough cofactor and one gets, up to a fixed sign,
     \[
     (\log3)\sum_{d\in I'}\mu(d)\mu(M/3-d)
     1_{P^-(M/3-d)>R}.
     \tag{G254.7}
     \]

   The intervals `I,I'` are macroscopic under Route117's central restrictions. Standard dimension-one fundamental-lemma counting gives `asymp |I|/log R` admissible rough reflected values, up to fixed local-density factors. Since
   \[
   \log R=(\log\log(3N))^3,
   \]
   this support scale is
   \[
   \asymp \frac{N}{(\log\log N)^3}\gg \frac N{\log N}.
   \tag{G254.8}
   \]
   Therefore selector/rough-support sparsity followed by triangle inequality is quantitatively insufficient. Genuine cancellation of the two Möbius signs is still required.

5. **The exact selector factorizations do not remove the second sign.** Using Route109/G236 and Route118,
   \[
   \nu_R=b_R*(h_R*\mu)=c_R*\mu,
   \]
   so for fixed `m`
   \[
   \boxed{
   \mathcal T_m(N)=
   -\sum_q c_R(q)
   \sum_{mdb+qu=N}
   (\log b)\mu(d)\mu(u),
   }
   \tag{G254.9}
   \]
   with the inherited geometric restrictions. The selector has moved the reflected Möbius sign from `N-bdm` to `u`; it has not converted the problem into a one-sign progression sum.

6. **Reciprocal-zeta cancellation gives no pointwise escape on the retained hard subcell.** Route120 proves
   \[
   \sum_q\frac{c_R(q)}q=O_A((\log N)^{-A}),
   \]
   but Route121/G247 proves that on every selector-retained share `s_R(y)<=R`, all nonzero `q>1` correction terms are absent at that same share. On the rough subcells (G254.5)--(G254.7), the `q=1` atom is therefore literally isolated. The reciprocal zero moment describes the global exclusion projector, not a same-share cancellation mechanism for these retained values.

7. **Complementary `b/d` grouping loops exactly back to a dilated prime-selector face.** Put `n=bd` and
   \[
   G_{m,Q}(n):=
   \sum_{\substack{d\mid n\\dm>Q}}
   \mu(d)\log(n/d).
   \tag{G254.10}
   \]
   Then exactly
   \[
   \boxed{
   \mathcal T_m(N)=
   -\sum_{\substack{n>Q_*\\mn<N}}
   G_{m,Q}(n)\nu_R(N-mn).
   }
   \tag{G254.11}
   \]
   Completing the divisor sum gives
   \[
   \boxed{
   G_{m,Q}(n)=
   \Lambda(n)-
   \sum_{\substack{d\mid n\\dm\le Q}}
   \mu(d)\log(n/d).
   }
   \tag{G254.12}
   \]
   Thus the completion introduces
   \[
   \sum_n\Lambda(n)\nu_R(N-mn),
   \tag{G254.13}
   \]
   the fixed-dilation analogue of Route116/118's reflected prime-selector face. Expanding `Lambda` reconstructs the same two-sign divisor geometry. This is the exact loop requested in the task; no progress is obtained unless a new estimate controls (G254.13) jointly with its low-divisor correction before absolute values.

8. **Largest certified `M`: none beyond the empty range.** The proper-divisor variable begins at `m=2`, and the `m=2` layer already contains the open fixed-target correlations (G254.5)--(G254.7). Hence the audited machinery proves no nonempty uniform range
   \[
   2\le m\le M
   \]
   to be `o(N/log N)`. In particular, G254 obtains neither `M=(log N)^C` nor `M=N^delta` for any fixed positive `C` or `delta`. This is a theorem-interface limitation, not a proof that cancellation across several `m` layers is impossible.

**Goldbach remains OPEN.**

---

## 1. Why the common-coordinate step matters

Route117 starts from a naked q=1 two-Möbius residual, while Route121 describes the selector projection of the same master centered face. Their transformed supports cannot simply be intersected after separate estimates.

Start instead from Route121's exact identity
\[
\mathcal P_R(N)
=\sum_{ab+y=N}\mu(a)\nu_R(y)\log b.
\tag{1.1}
\]
For a high-`a` cutoff `Q>1`, isolate
\[
\mathcal H_R(Q;N)
=\sum_{\substack{ab+y=N\\a>Q\\b\ge2}}
\mu(a)\nu_R(y)\log b.
\tag{1.2}
\]
Now, and only now, use
\[
\mu(a)=-\sum_{dm=a,\ m\ge2}\mu(d).
\tag{1.3}
\]
This gives (G254.1) coefficientwise. A finite checker independently verified this identity.

Route117's theorem that the naked sum with `bd<=Q_*` is small uses maximal Möbius BV on the unweighted reflected factor `mu(N-bdm)`. Multiplication by
`1_{s_R(N-bdm)<=R}` changes that sum, so the already-proved naked estimate cannot be intersected with selector support after the fact. The region `bd>Q_*` is nevertheless a perfectly legal exact subregion of (G254.1), and that is the region tested in G254.

This distinction is important: the negative conclusion below does **not** claim that the selector-projected high-`a` packet is equal to its `bd>Q_*` part up to the old Route117 error. It says that even the geometrically corresponding tiny-`m`, large-`bd` subregion does not become tractable by the proposed selector mechanisms.

---

## 2. Fixed `m`: exact forced-gcd selector lemma

Fix `m>=2` and let
\[
y=N-bdm,
\qquad g=(N,m).
\]
Because `g|m`, one has `g|bdm`, hence `g|y` for every `(b,d)`.

If `p^2|g`, then `p^2|y`, so `mu(y)=0` identically. Likewise, since every small prime dividing `g` also divides `y`,
\[
s_R(g)\mid s_R(y),
\]
and `s_R(g)>R` kills the selector identically.

Assume now that `g` is squarefree and `s_R(g)<=R`, and write `y=gz`. If `mu(y) !=0`, then `(g,z)=1`; consequently
\[
\mu(y)=\mu(g)\mu(z),
\qquad
s_R(y)=s_R(g)s_R(z),
\]
which proves (G254.2).

Thus the selector can delete individual `m` values whose forced target gcd is arithmetically bad. But this mechanism has no uniform initial range: for every even `N`, `m=2` has `g=2`, which is squarefree and has `s_R(g)=2<=R` for large `N`.

---

## 3. Exact `m=2` reduction

Write `N=2M`, `y=N-2bd=2z`, so `z=M-bd`.

If `z` is even, `mu(2z)=0`. If `z` is odd, then
\[
\mu(2z)=-\mu(z),
\qquad
s_R(2z)=2s_R(z).
\]
This proves (G254.3), hence (G254.4).

The reduction is stronger than a vague statement that the selector makes the reflected value sparse: it says exactly what remains. The reflected sign is still a Möbius function on the affine form `M-bd`, with only a small-radical cutoff.

### 3.1 Constant-b hard slices for every parity class

The `R`-rough values are a subset of the selector support because their small radical is `1`. This produces an especially clean diagnostic.

If `M` is odd, take `b=2`; then `M-2d` is odd, so (G254.5) occurs on a macroscopic interval of `d`.

If `M` is even and `3` does not divide `M`, take `b=3` and odd `d`. Then `M-3d` is odd and nonzero mod `3`, allowing the rough subcell (G254.6).

If `M` is even and `3|M`, put
\[
M-3d=3w,
\qquad w=M/3-d.
\]
Restrict `d` to odd residue classes with `3\nmid w`. If `w` is `R`-rough, then
\[
s_R(2(M-3d))=s_R(6w)=6\le R
\]
for large `N`, so the selector keeps this entire subcell. Since `mu(6w)=mu(w)` on this restriction, the correlation is (G254.7) up to its fixed overall sign.

Thus every even target contains a constant-`b`, `m=2` selector-retained subproblem of the schematic form
\[
\sum_{d\in I}\mu(d)\mu(A-d)
1_{P^-(A-d)>R}
\quad\text{or}\quad
\sum_{d\in I}\mu(d)\mu(A-2d)
1_{P^-(A-2d)>R}.
\tag{3.1}
\]
This is a fixed-target, unweighted two-Möbius correlation. Existing one-Möbius progression BV does not estimate it.

### 3.2 Why selector sparsity is quantitatively too weak

For these fixed-modulus long progressions, the standard dimension-one fundamental lemma gives the expected rough density
\[
\prod_{p\le R}(1-1/p)\asymp\frac1{\log R}
\]
with only fixed local-factor modifications from parity or modulus `3`. Since the `d` intervals have macroscopic length,
\[
\#\{d\in I:P^-(A-cd)>R\}
\asymp \frac{|I|}{\log R}.
\tag{3.2}
\]
At the present cutoff,
\[
\frac1{\log R}=\frac1{(\log\log(3N))^3},
\]
which is vastly larger than `1/log N`. So even if every surviving term were bounded only by its support indicator, the resulting scale is too large. The missing ingredient is sign cancellation, not a sharper count of selector support.

---

## 4. What the exact selector factorizations do to fixed `m`

Route109/G236 gives
\[
\nu_R=b_R*(h_R*\mu),
\quad b_R(s)=\mu(s)1_{s\le R},
\quad h_R(h)=1_{P^+(h)\le R}.
\tag{4.1}
\]
Thus (G254.1) expands to the exact linear equation
\[
bdm+shu=N
\tag{4.2}
\]
with signs `mu(d)mu(s)mu(u)`. The smooth/small variables can have good reciprocal aggregation, as in G236, but the two independent Möbius signs `mu(d)` and `mu(u)` remain.

Route118's compression is even cleaner:
\[
\nu_R=c_R*\mu,
\qquad
c_R(q)=1_{P^+(q)\le R}\sum_{s|q,\ s\le R}\mu(s),
\tag{4.3}
\]
so (G254.9) follows.

For fixed `(m,q,d)`, summing the `b` variable makes `u` run in a single residue class modulo the actual modulus
\[
A_{m,q}(d):=\frac{md}{(md,q)}.
\tag{4.4}
\]
This gives a genuine additional Type-I deletion inside the exact `c_R` expansion. Fix a selector cutoff `Q_{\mathrm{sel}}=N^{o(1)}` (for example Route118's `exp(O((loglog N)^4))`) and put `X_q=N/q`. On the sub-sum
\[
q\le Q_{\mathrm{sel}},
\qquad
A_{m,q}(d)\le \frac{X_q^{1/2}}{(\log X_q)^B},
\tag{4.5}
\]
maximal all-residue Möbius BV applies after Abel summation. For fixed `(m,q,A)`, writing `g=(md,q)` gives `md=Ag` with `g|q`, so there are at most `tau(q)` possible `d` values. Hence, for every prescribed `C`, the fixed-`m` Type-I sub-sum is bounded by
\[
\ll
NL^{1-C}\sum_{q\le Q_{\mathrm{sel}}}
\frac{|c_R(q)|\tau(q)}q
\ll NL^{1-C}(\log R)^4.
\tag{4.6}
\]
Choosing spare logarithms makes this `O_A(NL^{-A})`. The same argument tolerates any fixed power of `log N` many `m` values by choosing additional spare powers in the BV input.

This is only a **partial** deletion: G254 does not claim that the separate `q>Q_{\mathrm{sel}}` part of a fixed-`m` expansion is negligible, and (4.6) does not touch the complementary sector where (4.4) is large. In particular the `q=1` atom has actual modulus `md`; the `m=2`, constant-small-`b` slices above contain `d` extending to a fixed positive proportion of `N`, hence far beyond the BV range. The new orientation therefore reproduces the same one-sided phenomenon as Route117: another Type-I region is removable, but the unbalanced tiny-`m` remainder survives.

Taking absolute values over the remaining `d` values would discard the second Möbius cancellation and is quantitatively fatal.

---

## 5. Beta-sieve test

The cached Grimmelt--Teräväinen primary source was checked directly. Its beta pre-sieve fundamental-lemma lemma gives a pointwise approximation whose error is controlled by a divisor-square factor times a geometric tail
\[
\sum_{r>(s-\beta-1)/2}4^{-r},
\qquad s=\frac{\log D}{\log R}.
\tag{5.1}
\]
Thus, exactly as in G236, an unsigned roughness indicator can be approximated extremely accurately when the sieve level is deep relative to `R`.

Apply this philosophy to the rough subcells (G254.5)--(G254.7). The approximation error can be made small in ranges where enough sieve level is available. The main term, however, still contains
\[
\mu(d)\mu(A-cd).
\tag{5.2}
\]
Opening a beta-sieve divisor only adds congruence conditions to the affine reflected value; it does not remove either Möbius sign. The obstacle is therefore not the beta sieve's fundamental-lemma accuracy. It is the fixed-target two-sign correlation left after the roughness condition has been encoded.

This sharply contrasts with G236's one-small-prime sector, where the beta sieve approximated an **unsigned** rough factor and the remaining main term contained only one Möbius progression to which all-residue BV could be applied after exact gcd grouping.

---

## 6. All-residue Möbius BV test

Murty--Vatwani Proposition 3, checked directly from the cached primary PDF, is maximal over endpoints and over all residue classes and reaches moduli `x^{1/2}/log^B x`. This is exactly the right theorem for any one-sign progression that emerges from (G254.9).

It is not a theorem for
\[
\sum_d\mu(d)\mu(A-cd),
\tag{6.1}
\]
nor for the two-sign equation
\[
mdb+qu=N
\tag{6.2}
\]
when both `d` and `u` remain live beyond the Type-I range.

Consequently the best legal use is the one-sided Type-I deletion (4.5)--(4.6). It is arbitrary-log small for each fixed `m` and remains so after summing polylogarithmically many `m` values with spare BV powers. The constant-`b`, `m=2` hard slices explicitly inhabit the complementary large-modulus regime. No checked consequence of Möbius BV supplies the required fixed-target cancellation there.

---

## 7. Reciprocal-zeta cancellation test

Route120 gives
\[
C_R(z)=M_R(z)H_R(z),
\qquad
C_R(1)=\sum_q\frac{c_R(q)}q=O_A(L^{-A}),
\tag{7.1}
\]
while
\[
-\sum_q\frac{c_R(q)\log q}{q}
=C_R'(1)=(e^\gamma+o(1))\log R.
\tag{7.2}
\]
So even a smoothly varying reciprocal kernel requires careful first-order control.

For G254 the stronger problem is structural. Route121/G247 proves that if `s_R(y)<=R`, no supported `q>1` divisor can occur at that same additive share. Therefore the rough subcells in Section 3 are literally `q=1` cells. A reciprocal cancellation across `q=1` and `q>R` can only occur globally across different selector-excluded shares; it cannot cancel these retained terms coefficientwise.

The fixed-`m` kernel is also not a high-order-flat smooth function of `log q/log N`; it carries exact divisibility and changing affine lattices. Hence Route120's smooth-test zero moment does not apply.

---

## 8. Complementary divisor grouping: exact return to the prime-selector face

For fixed `m`, group `n=bd`. The factor-pair coefficient is (G254.10), and the fixed-`m` large-`bd` sublayer becomes (G254.11).

The full divisor identity
\[
\sum_{d|n}\mu(d)\log(n/d)=\Lambda(n)
\tag{8.1}
\]
gives (G254.12). Therefore a completion of the large-`d` condition produces the term
\[
\boxed{
\sum_n\Lambda(n)\nu_R(N-mn),
}
\tag{8.2}
\]
plus the compensating low-`d` piece.

This is not merely reminiscent of Route116: at `m=1` it is exactly the reflected prime-selector face `(Lambda oplus nu_R)(N)`. At fixed `m>=2` it is the same obstruction on a dilated additive line. If one expands `Lambda=mu*log`, the factorization again yields the two-sign affine equation already present in (G254.9).

Thus complementary divisor completion forms a closed algebraic loop:

\[
\text{large-}d\text{ fixed-}m\text{ layer}
\longrightarrow
\text{dilated prime-selector} + \text{low-}d\text{ correction}
\longrightarrow
\text{two-Möbius affine core}.
\]

Any future use of this completion must exploit cancellation between the two completed pieces before absolute values; estimating the prime-selector term separately simply returns to the known obstruction.

---

## 9. Quantitative answer for `m<=M`

The task asks for the largest `M` for which the contribution of `m<=M` can be proved `o(N/log N)`.

The answer from the audited mechanisms is:

\[
\boxed{\text{No nonempty uniform range is proved.}}
\tag{9.1}
\]

The transformed sum starts at `m=2`, and that first layer already contains (G254.5)--(G254.7). Accordingly:

- no fixed `M>=2` is certified by the tested method package;
- no polylogarithmic `M=(log N)^C` is certified;
- no power range `M=N^delta` with `delta>0` is certified.

Special `m` satisfying the forced-gcd annihilators of Section 2 vanish exactly, so there can be substantial target-dependent deletion inside a larger `m` set. But because `m=2` survives for every even target, these deletions do not produce a uniform initial interval.

This statement is intentionally limited: it does **not** prove that the sum over several `m` values cannot exhibit cancellation that is absent termwise. It says that no such cross-`m` theorem emerges from the tested selector factorization, beta sieve, current Möbius BV, reciprocal-zeta moment, or complementary-divisor regrouping.

---

## 10. Finite algebra checks

A child-owned checker `outputs/G254/selector_tiny_m_check.py` was used only as corroboration. It verifies:

- the legal selector-before-transform common-coordinate identity;
- `nu_R=c_R*mu` on finite ranges and the absence of `q>1` corrections on retained shares;
- the exact `m=2` identity (G254.3);
- the complementary `n=bd` grouping (G254.11).

Preserved output:

```text
PASS common-coordinate proper-divisor transform: 9 cases
PASS selector/c_R identities: 2495 checks
PASS m=2 selector reduction: 5994 checks
PASS complementary b/d grouping: 48 cases
```

Computation is not used as proof.

---

## 11. Source audit

### Project sources read directly

- `00_RESEARCH_PROTOCOL.md`
- Routes109, 116, 117, 118, 121
- G236, G242, G243, G247
- Route120 was additionally read because the task explicitly asks to test reciprocal-zeta cancellation.

### Primary sources checked directly

1. **M. Ram Murty and Akshaa Vatwani, _A remark on a conjecture of Chowla_.** Cached PDF `literature/murty_vatwani_chowla.pdf`. Proposition 3 (citing Siebert--Wolke) was checked directly: the theorem is maximal in the endpoint, maximizes over all residue classes, and averages moduli through the square-root/log range. A text extraction preserved under G254 has SHA-256
   `3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`.

2. **Lasse Grimmelt and Joni Teräväinen, _The Exceptional Set in Goldbach's Problem with two Chen Primes_, arXiv:2508.16400.** The cached arXiv source was extracted only under `outputs/G254/gt2508`. Lemma `lem_fundlem` was checked directly; it gives the beta-sieve pointwise fundamental-lemma defect with the geometric `4^{-r}` tail used above.

Detailed derivations and provenance are preserved in `outputs/G254/TRACE.md`.

---

## Final classification

- legal selector-before-Route117 proper-divisor coordinate: **PROVED exact**;
- post-hoc intersection of Route117's naked BV survivor with selector support: **NOT justified** without a new estimate;
- fixed-`m` forced-gcd annihilation criterion: **PROVED exact**;
- `m=2` selector reduction to (G254.4): **PROVED exact**;
- selector retains constant-`b` rough/cofactor-rough two-Möbius subcells for every even target: **PROVED structurally**;
- rough-support sparsity alone reaches `o(N/log N)`: **NO; density is only about `1/log R`**;
- beta-sieve fundamental lemma accurately encodes roughness: **YES**;
- beta sieve thereby removes the second Möbius sign: **NO**;
- all-residue Möbius BV removes the truncated-`q`, actual-modulus Type-I portion (4.5), even for polylogarithmically many `m` with spare log powers: **PROVED**;
- all-residue Möbius BV controls the remaining fixed-target two-sign large-modulus sector: **NO theorem identified**;
- reciprocal-zeta zero moment cancels the retained rough `q=1` atom pointwise: **NO**;
- complementary `b/d` completion gives a new closed estimate: **NO; it loops to the dilated reflected prime-selector face**;
- any nonempty uniform `m<=M` range proved `o(N/log N)`: **NO**;
- Goldbach conjecture: **OPEN**.

## Bottom line

The small-radical selector is useful enough to kill certain target-dependent fixed-`m` layers exactly, but the worst Route117 tiny-`m` phenomenon survives immediately at `m=2`. After a legal common-coordinate derivation, the selector-retained `m=2` layer contains macroscopic constant-`b` rough/cofactor-rough fixed-target two-Möbius correlations. Their support density is about `1/log R`, far too large for sparsity alone, and on those retained shares the `q>R` selector corrections vanish identically. Beta-sieve accuracy and one-Möbius BV can remove Type-I collars but do not supply the missing two-sign cancellation. Complementary divisor completion returns exactly to a dilated prime-selector obstruction.

So G254 gives a structural negative result rather than a closure: **the selector does not convert Route117's tiny-`m` survivor into a presently tractable one-sign problem.**
