# G455 RESULT — Irving averaged-prime-reciprocal extension of the Route166 fixed-power first-high polygon

## Classification

**Verdict: positive local extension (`proved_lemma`, literature-dependent), not yet independently hostile-certified.**

For the Route179 first-high form of the post-root Route166 packet, fix a smooth additive-share cell and fixed positive-power scales
\[
P=N^{\alpha+o(1)},\qquad S=N^{\nu+o(1)},\qquad \alpha>\frac12,\quad \nu>0.
\]
After the certified size-biased first-high collapse, no deterministic low-prime prefix survives. Replacing only Route166's Bettin--Chandee treatment of the coprime nonzero-frequency hard-hard sector by Irving's averaged reciprocal-prime Theorem 1.1 gives a strictly larger theorem-facing region:
\[
\boxed{
15\alpha+10\nu<8,\qquad
19\alpha+10\nu<10,\qquad
34\alpha+21\nu<18.
}
\tag{I}
\]
For every compact subset of (I), the localized first-high component is
\[
O(N^{1-c})+O_A(N(\log N)^{-A})
\]
for some fixed `c>0`, up to the inherited smooth/logarithmic weights and the subpower original low-divisor family. The principal term remains governed by Route179's weighted-Möbius Bombieri--Vinogradov theorem.

In the post-root half-plane `alpha>1/2`, the first Irving inequality is redundant. The exact binding envelope is
\[
\boxed{
0<\nu<
\begin{cases}
\dfrac{18-34\alpha}{21},&\dfrac12<\alpha\le \dfrac{30}{59},\\[6pt]
\dfrac{10-19\alpha}{10},&\dfrac{30}{59}\le\alpha<\dfrac{10}{19}.
\end{cases}}
\tag{II}
\]
The corner is
\[
\boxed{(\alpha,\nu)=\left(\frac{30}{59},\frac{2}{59}\right)},
\]
and the new zero-height right endpoint is
\[
\boxed{\alpha<\frac{10}{19}=0.526315\ldots .}
\]
Thus the old Route166 zero-height wall `17/33=0.515151...` moves right by
\[
\frac{10}{19}-\frac{17}{33}=\frac7{627}.
\]
At the old wall itself, the new theorem still permits
\[
\boxed{0<\nu<\frac7{330}}.
\]

A clean exact witness outside Route166 is
\[
\boxed{\alpha=\frac{13}{25},\qquad \nu=\frac1{100}.}
\tag{W}
\]
Route166 fails because
\[
33\alpha+36\nu=\frac{438}{25}>17.
\]
For Irving, the three normalized average-bound exponents are respectively
\[
\frac{79}{80},\qquad \frac{499}{500},\qquad \frac{1789}{1800},
\]
so the second moment has margin `1/500`; after the outer Cauchy inequality this gives a `1/1000` power saving before epsilon/polylogarithmic losses.

This is a local analytic extension only. It does not claim that Route179's subpower theorem covers positive powers, does not delete other Route119/Goldbach obstructions, and does not prove Goldbach.

---

## 1. Exact input after the first-high collapse

Route179 proves, on squarefree reflected support,
\[
\mu(y)=-\sum_{s\mid y\atop s>R\ {
m prime}}
\mu(y/s)\frac{\log s}{\log H_R(y)},
\qquad
R=\exp((\log\log(3N))^3),
\]
with
\[
H_R(y)=\prod_{p\mid y,\,p>R}p.
\]
Using
\[
\frac{\log s}{\log(sH_R(\ell))}
=\int_0^\infty (\log s)s^{-u}H_R(\ell)^{-u}\,du,
\]
the theorem-facing short-prime weight and long coefficient separate as
\[
(\log s)s^{-u},\qquad b_u(\ell)=\mu(\ell)H_R(\ell)^{-u},
\qquad |b_u(\ell)|\le1.
\]
The complete prime-weighted `u` family has only `O(1)` dyadic mass. Hence for the power ledger it is enough to fix `u`; logarithms and the `u` integral cost no power of `N`.

The physical Route166/I29B first-high cell, after the original low divisor `m<=R` and target-gcd reduction, has the same exact equation
\[
m_1 p b+\ell_1s=N',
\tag{1.1}
\]
with `m_1=N^{o(1)}`, `p~P`, `s~S`, and the retained compatibility
\[
\ell_1s\equiv N'\pmod{m_1}.
\tag{1.2}
\]
The principal prime-progression part is already arbitrary-logarithmically small by Route179's weighted-Möbius BV theorem. G455 changes only the nonzero hard-hard estimate.

For fixed positive `nu`, `S>R` automatically. No subpower endpoint result is being invoked here.

---

## 2. Second moment and exact CRT phase

Cauchy in the long `ell_1` variable has length
\[
L\asymp N/S
\]
and gives
\[
|D_{m_1}|^2\ll L(\log N)^{O(1)}T_{m_1}.
\tag{2.1}
\]
To obtain a power saving from the natural `N` scale, the second moment target is
\[
T_0\asymp \frac{N^2}{L}=NS.
\tag{2.2}
\]

For `s_1\ne s_2`, `p_1\ne p_2`, the exact Route166/I28B CRT formula is
\[
\frac{\rho}{m_1p_1p_2}
\equiv
\frac{N'}{m_1p_1p_2s_1}
+rac{N'(s_1-s_2)}{m_1}
 \frac{\overline{p_1s_2}}{s_1p_2}
\pmod1,
\tag{2.3}
\]
up to the already-certified integral/trivial term. Compatibility from the two retained `m_1` congruences implies
\[
s_1\equiv s_2\pmod{m_1},
\]
so
\[
C:=N'\frac{s_1-s_2}{m_1}\in\mathbb Z.
\]
Poisson has modulus `m_1p_1p_2`, prefactor
\[
\asymp \frac{L}{m_1P^2},
\]
and material frequency length
\[
\boxed{H\asymp \frac{m_1P^2}{L}=\frac{m_1P^2S}{N}.}
\tag{2.4}
\]

Now fix `(m_1,s_2,h)` and put
\[
\boxed{q=s_1p_2.}
\tag{2.5}
\]
The nonflat phase in (2.3) becomes exactly
\[
e_q\!\left(a_{s_1,s_2,h}\,\overline{p_1}\right),
\qquad
a_{s_1,s_2,h}
\equiv hC\,\overline{s_2}\pmod q.
\tag{2.6}
\]
Thus the correct Irving reciprocal prime is the *giant prime* `p_1`, while the averaged modulus is the composite product `s_1p_2`.

The first term of (2.3) contributes the smooth factor
\[
e\!\left(\frac{hN'}{m_1s_1p_1p_2}\right).
\]
At the top frequency (2.4) its phase changes by only `O(1)` across `p_1~P`; the inherited Fourier and `log(pb)` amplitudes have the same smooth fixed-share control already used in Route166. Abel/partial summation therefore transfers Irving's unweighted prime bound to this smooth `p_1` sum at only polylogarithmic cost.

I checked (2.3)--(2.6) independently on `357840` exact finite CRT instances, including nontrivial `m_1`; every case agreed modulo one.

---

## 3. Why Irving absorbs the missing factor families

Let
\[
Q:=SP.
\]
Because `S` and `P` are separated fixed-power prime scales in the region below, every integer `q=s_1p_2` has a unique such representation. The product dyadic range `[SP,4SP]` is split into `O(1)` standard dyadic `q` intervals.

Irving's Theorem 1.1 states
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;P)|
\ll_\varepsilon
\left(Q^{5/4}P^{5/8}+QP^{9/10}+Q^{7/6}P^{13/18}\right)Q^\varepsilon,
\tag{3.1}
\]
in the range
\[
Q^{2/3}\ll P\ll Q^{3/2}.
\tag{3.2}
\]
Our desired family is a subset of the `q` sum in (3.1), and the maximum over `a` is exactly what permits the target-dependent residue (2.6).

For fixed `(m_1,s_2,h)`, after absolute values,
\[
\sum_{s_1\sim S}\sum_{p_2\sim P}
\left|\sum_{p_1\sim P}w(p_1)
 e_{s_1p_2}(a_{s_1,s_2,h}\overline{p_1})\right|
\ll N^{o(1)}B_I(SP,P),
\tag{3.3}
\]
where
\[
B_I(Q,P)=Q^{5/4}P^{5/8}+QP^{9/10}+Q^{7/6}P^{13/18}.
\]
Restoring `s_2` and all nonzero Poisson frequencies gives
\[
\begin{aligned}
T_{m_1,\rm off}^{\rm prim}
&\ll N^{o(1)}
\frac{L}{m_1P^2}\,S\,H\,B_I(SP,P)\\
&=\boxed{N^{o(1)}S\,B_I(SP,P)},
\end{aligned}
\tag{3.4}
\]
because the Poisson prefactor and frequency count cancel exactly:
\[
\frac{L}{m_1P^2}H=1.
\]
This is the crucial normalization. There is **no** later `S`, `P`, or modulus-family restoration: `s_1,p_2` are already inside Irving's `L^1` average.

Comparing (3.4) with the second-moment target (2.2), it is enough that
\[
\boxed{B_I(SP,P)<N^{1-c}.}
\tag{3.5}
\]
Writing `P=N^alpha`, `S=N^nu`, the three exponents in (3.5) are
\[
E_1=\frac{15}{8}\alpha+\frac54\nu,
\qquad
E_2=\frac{19}{10}\alpha+\nu,
\qquad
E_3=\frac{17}{9}\alpha+\frac76\nu.
\tag{3.6}
\]
Thus `E_i<1` is exactly (I).

On a compact strict subset, (3.4) gains a fixed power. The original `m<=R=N^{o(1)}` cells and all smoothing partitions can then be restored harmlessly, exactly as in I28B/Route166.

The range (3.2) causes no new restriction. It is equivalent on the lower side to
\[
\alpha\ge2\nu.
\]
But (I), with `alpha>1/2`, gives `nu<1/21`, hence `2nu<alpha`; the upper side of (3.2) is automatic.

---

## 4. Reduced-residue hostile audit

Irving requires `(a,q)=1`. For (2.6), since `s_2` is coprime to `q`, nonprimitivity can only come from the integer
\[
hN'\frac{s_1-s_2}{m_1}.
\]
The short and giant factors behave differently.

### 4.1 Giant factor `p_2`

In (I), `alpha+nu<1`, hence from (2.4)
\[
H<P
\]
by a fixed power (the subpower `m_1` is harmless). Also `|s_1-s_2|\ll S<P`. Therefore `p_2` cannot divide `h` or `(s_1-s_2)/m_1`.

The only bad possibility is `p_2|N'`. Since `p_2>\sqrt N` and `N'\le N`, there is at most one such giant prime for fixed `N'`. Bound the `p_1` sum trivially. Its entire second-moment contribution is
\[
\ll N^{o(1)}S^2P,
\]
so relative to `NS` it is
\[
\frac{SP}{N}=N^{\alpha+\nu-1},
\]
a fixed power saving throughout (I).

### 4.2 Short factor `s_1`

Because `m_1<s_1` and `s_1\ne s_2`,
\[
s_1\nmid (s_1-s_2)/m_1.
\]
Hence the bad cases are `s_1|h` or `s_1|N'`.

If `s_1|h`, write `h=s_1k`. The reciprocal phase descends exactly from modulus `s_1p_2` to modulus `p_2`. There are `O(H/S)` such frequencies for each `s_1`. Apply Irving again with `Q=P`, `x=P`. The largest of the three source exponents there is
\[
P^{19/10},
\]
which is `<N^{1-c}` whenever
\[
\alpha<10/19.
\]
This is already forced by `19alpha+10nu<10`. The same restoration calculation gives
\[
T_{s_1|h}\ll N^{o(1)}S B_I(P,P),
\]
so it is power-small relative to `NS`.

If `s_1|N'`, the number of primes `s_1~S` dividing the fixed target is at most
\[
\frac{\log N}{\log S}=\nu^{-1}+o(1),
\]
a constant for fixed positive `nu`. Again the phase descends to modulus `p_2`, and the same Irving `B_I(P,P)` estimate applies.

Thus every nonprimitive layer is either Irving-controlled after exact modulus descent or directly power-small. Pointwise fixed `N` is preserved throughout.

---

## 5. All other Route166 sectors remain easier

The Irving polygon lies very far inside the inequalities needed by the already-certified easy pieces.

1. **Short-copy diagonal `s_1=s_2`.** Route166/I29B gives
   \[
   D_{\rm diag}\ll N S^{-1/2+o(1)}=N^{1-\nu/2+o(1)},
   \]
   a fixed power saving for every fixed `nu>0`.

2. **Equal giant primes `p_1=p_2`, `s_1\ne s_2`.** Hard-hard implies
   \[
   p\mid \ell_1(s_1-s_2).
   \]
   In the primitive sector `p\nmid\ell_1` and `|s_1-s_2|<p`, so it vanishes. Mean pieces retain the `1/p` gain.

3. **Zero frequency.** After solving the common `m_1` residue, the two centered prime kernels have equal zero densities and cancel pointwise.

4. **Hard-mean/mean-mean floor errors.** Their second-moment ratio is bounded by
   \[
   N^{\alpha+\nu-1+o(1)},
   \]
   which is power-small in (I).

5. **Squarefree `s|ell` correction.** Fixed positive `S` supplies an explicit `S^{-1}`-type power gain; the stronger I29D subpower repair is not needed.

6. **Physical endpoints and largest-prime condition.** `p>sqrt N` by the fixed post-root margin; `S<P`; `b=0` is removed before Cauchy; `b=1` is absent/killed by the inherited logarithmic weight. Since `alpha<10/19`, the quotient length is still macroscopic.

Nothing in this list reintroduces either Route166 inequality.

---

## 6. Exact binding inequalities

Route166's BC conditions are
\[
33\alpha+36\nu<17,
\qquad
\alpha+\nu<8/15.
\]
For `1/2<alpha<17/33`, the first is genuinely binding. Indeed the two upper bounds for `nu` meet only at
\[
\alpha=11/15,
\]
far outside the post-root Route166 interval.

For Irving, the three upper bounds are
\[
\nu<\frac{8-15\alpha}{10},
\qquad
\nu<\frac{10-19\alpha}{10},
\qquad
\nu<\frac{18-34\alpha}{21}.
\]
When `alpha>1/2`, the first exceeds the second by `(2alpha-1)/5`, so it never binds. The second and third meet exactly when
\[
\alpha=\frac{30}{59},
\qquad
\nu=\frac2{59}.
\]
This proves (II).

The new envelope strictly contains the old Route166 polygon. In the lower piece,
\[
\frac{18-34\alpha}{21}-\frac{17-33\alpha}{36}
=\frac{97-177\alpha}{252}>0
\]
through the relevant range. In the upper piece,
\[
\frac{10-19\alpha}{10}-\frac{17-33\alpha}{36}
=\frac{95-177\alpha}{180}>0
\]
through the old wall. Beyond `alpha=17/33`, Irving continues to `alpha<10/19` with positive `nu`.

---

## 7. Baker and Fouvry--Shparlinski are weaker here

Using exactly the same orientation `Q=SP`, `x=P`:

- Baker's quoted average theorem gives
  \[
  B_B\ll Q^{11/10}P^{4/5}+QP^{11/12},
  \]
  hence
  \[
  \boxed{19\alpha+11\nu<10,
  \qquad23\alpha+12\nu<12.}
  \tag{7.1}
  \]

- Fouvry--Shparlinski's averaged theorem gives
  \[
  B_{FS}\ll Q^{13/10}P^{3/5}+Q^{13/12}P^{5/6},
  \]
  hence
  \[
  \boxed{19\alpha+13\nu<10,
  \qquad23\alpha+13\nu<12.}
  \tag{7.2}
  \]

Fouvry--Shparlinski is termwise weaker than Baker in the positive-`nu` direction. Baker is also strictly inside Irving on the post-root half-plane: its first inequality implies Irving's `19alpha+10nu<10`, while
\[
\frac{18-34\alpha}{21}-\frac{12-23\alpha}{12}
=\frac{75\alpha-36}{252}>0
\qquad(\alpha\ge1/2).
\]
So no proof-level refinement from these earlier average theorems improves the Irving polygon.

Irving's stronger fixed-numerator Theorem 1.3/Lemma 3.2 is not source-legal here: the numerator in (2.6) varies with `(s_1,s_2,h)` and, via `\bar s_2 mod q`, with the modulus itself. The maximum-over-residue Theorem 1.1 is the correct source interface.

---

## 8. Why the Route185 fixed-cofactor reciprocity is not the best orientation

Route185 succeeds because its cofactor `c=N^{o(1)}`. Character expansion of the residual `mod c` twist costs only `c^{1/2}=N^{o(1)}`.

Here the analogous cofactor would be `c=s_1~S=N^nu`. Exact reciprocity can move the `s_1` factor out of the main modulus, but character expansion modulo `s_1` then costs at least `S^{1/2}`. Even granting an optimistically perfect Irving average over the remaining `p_2~P` moduli, the second moment becomes schematically
\[
T\ll S^{5/2}B_I(P,P),
\]
instead of the direct bound `S B_I(SP,P)`. The corresponding optimistic inequalities include
\[
15\alpha+12\nu<8,
\qquad
19\alpha+15\nu<10,
\qquad
34\alpha+27\nu<18,
\]
which are strictly worse than (I) near the relevant frontier.

Thus the Route185 idea is valuable as a structural comparison but the fixed-positive-power cofactor is too expensive. The key G455 improvement is precisely to **keep `s_1` inside the averaged modulus** rather than character-expand it away.

The opposite orientation, trying to use the short prime `s` itself as Irving's reciprocal prime variable, also fails the theorem range: it would require roughly `S\ge P^{2/3}`, whereas throughout (II) `nu\ll alpha`.

---

## 9. New hostile frontier / theorem target

Within the present exact normalization, Irving's first term is never extremal post-root. The genuine source barriers are:

- for
  \[
  \frac12<\alpha<\frac{30}{59},
  \]
  the `Q^{7/6}P^{13/18}` term, producing
  \[
  \boxed{34\alpha+21\nu=18};
  \]

- for
  \[
  \frac{30}{59}<\alpha<\frac{10}{19},
  \]
  the `QP^{9/10}` term, producing
  \[
  \boxed{19\alpha+10\nu=10}.
  \]

Therefore a theorem that moves G455 further must improve Irving's **average over varying composite moduli `q=s p` with a modulus-dependent reduced numerator**, not merely a fixed-modulus prime reciprocal sum or a fixed-numerator average. In particular, improving only the `Q^{5/4}P^{5/8}` term would not move the post-root boundary.

This is the exact hostile extremizer after all current weights/restoration.

---

## 10. Final scope

What G455 proves:

- fixed pointwise even target `N`;
- fixed positive-power first-high `s=N^{nu+o(1)}` only;
- Route179 first-high collapse, so no low-prefix obstruction;
- smooth fixed-share post-root cells;
- full principal term kept and handled by weighted-Möbius BV;
- a new off-zero local deletion region (I)/(II), strictly larger than Route166;
- exact nonprimitive residue descent, with no target averaging.

What it does **not** prove:

- that the Route179 subpower theorem extends automatically to positive powers;
- deletion of every first-high positive-power cell;
- any statement about the separate Route119 survivor or other completion faces;
- Goldbach.

\[
\boxed{\text{Goldbach remains open.}}
\]
