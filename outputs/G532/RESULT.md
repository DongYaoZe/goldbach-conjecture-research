# G532 RESULT — M1 bilinear prime-product character mean: separated moments and present large-values inputs do not cross the low-conductor wall

Date: 2026-08-31  
Durable child: `goldbach-g532-260831`  
Logical session: `s_6c333621dee811dfafd23a62`

## Executive verdict

**NEGATIVE closure certificate, with a sharper mixed large-value theorem target. Goldbach remains OPEN.**

Let
\[
Q=N^{1/2},\qquad X=PT_1=QK,
\]
and on a primitive conductor block `d\asymp D<K` write
\[
P_\chi:=\sum_{p\asymp P}\beta_p\chi(p),
\qquad
T_\chi:=\sum_{t\asymp T_1}\delta_t\chi(t).
\]
The exact Route125 tensor separation gives
\[
\sum_{p,t_1}a_{p,t_1}\chi(pt_1)=P_\chi T_\chi.
\]
After the already-audited induced-modulus multiplicity, the theorem-facing positive energy is
\[
\mathcal E_D
\asymp
\frac{N^{o(1)}}D
\sum_{d\asymp D}\sum_{\chi\bmod d}^{*}
|P_\chi T_\chi|^2.
\tag{0.1}
\]
The target is
\[
\boxed{\mathcal E_D\ll QX N^{o(1)}}.
\tag{0.2}
\]
Define the normalized prime biases
\[
U_\chi:=\frac{|P_\chi|}{P},\qquad
V_\chi:=\frac{|T_\chi|}{T_1}.
\]
Since `X=PT_1=QK`, (0.2) is equivalent at power scale to
\[
\boxed{
\sum_{d\asymp D}\sum_{\chi\bmod d}^{*}
U_\chi^2V_\chi^2
\ll \frac DK N^{o(1)}.
}
\tag{0.3}
\]
This is the correct mixed theorem. It is genuinely stronger than applying separate large sieves to `P_\chi` and `T_\chi`.

At the hostile limiting geometry
\[
\boxed{
Q=K^6,\qquad P=K^4,\qquad T_1=K^3,
\qquad X=K^7,
}
\tag{0.4}
\]
and with
\[
D=K^\theta,\qquad 0<\theta<1,
\]
the ordinary all-separated large-sieve/moment bound is
\[
\mathcal E_D\ll X^2D^{-1}N^{o(1)},
\]
so relative to `QX` it misses by exactly
\[
\boxed{
\frac{X^2/D}{QX}=\frac KD=K^{1-\theta}
=N^{(1-\theta)/12}.
}
\tag{0.5}
\]
Thus every genuine fixed-power separation below `K` leaves a genuine fixed-power gap. Only the already-known polylogarithmic collar `D=K N^{o(1)}` is harmless at the project's `N^{o(1)}` scale.

G532 tested the requested mechanisms independently:

- direct second moment of the semiprime coefficient;
- separate fourth and sixth moments;
- all fixed higher moments using prime-supported multiplicative energy;
- q-aspect simultaneous large values;
- duality / bilinear large-sieve reformulations;
- character-power amplification and high-order-character results;
- real/exceptional character isolation.

None of the audited unconditional inputs produces the missing factor `D/K` in (0.3).

The strongest source-facing negative result is especially sharp. Montgomery--Vaughan's current q-aspect Huxley large-value theorem (their *Multiplicative Number Theory III*, Theorem 27.15) gives, for a prime-supported polynomial of length `L`,
\[
R_L(w)
:=\#\{\chi^*: |L_\chi|\ge wL\}
\ll
\left(w^{-2}+\frac{D^2}{L^2}w^{-6}\right)N^{o(1)}
\tag{0.6}
\]
for primitive conductors up to `D`, after setting the t-aspect parameter to a constant. At the hostile top, every character dangerous for (0.3) satisfies
\[
U_\chi V_\chi\gtrsim \sqrt{D/K},
\]
so, because `U_\chi,V_\chi\le N^{o(1)}`, each factor lies at least at the scale `\sqrt{D/K}` up to harmless subpowers. On that entire dangerous range, the sixth-power correction in (0.6) is smaller than the quadratic branch by the fixed factors
\[
\boxed{K^{-6}\ \text{for }P,\qquad K^{-4}\ \text{for }T_1.}
\tag{0.7}
\]
Hence the sophisticated q-aspect large-value theorem collapses precisely on the needed levels to
\[
R_P(u)\ll u^{-2}N^{o(1)},
\qquad
R_T(v)\ll v^{-2}N^{o(1)}.
\tag{0.8}
\]
Without a theorem correlating the two large-value events for the **same character**, (0.8) gives at best
\[
R_{P,T}(u,v)\le \min(R_P(u),R_T(v)),
\]
which has no `D/K` factor and is compatible with one or a few simultaneously large characters. Thus current q-aspect Huxley large values do not prove (0.3).

The minimal successor theorem can be stated directly in large-value form. On every significant dyadic level, one needs roughly
\[
\boxed{
R_{P,T}(u,v)
:=\#\{\chi^*:U_\chi\asymp u,\ V_\chi\asymp v\}
\ll
\frac DK\,(uv)^{-2}N^{o(1)}
}
\tag{0.9}
\]
(or any integrated substitute strong enough to imply (0.3)). This is a **simultaneous same-character prime-bias theorem**. Multiplying two marginal large-value probabilities is not legitimate.

Exceptional real characters remain a sharp obstruction. If a primitive real character of conductor
\[
d=K^\theta
\]
has a real zero
\[
\beta_\chi=1-\delta,
\]
the explicit-formula danger model gives
\[
U_\chi\asymp P^{-\delta},\qquad
V_\chi\asymp T_1^{-\delta},
\]
and therefore its single-character contribution relative to `QX` is
\[
\boxed{
K^{1-\theta-14\delta}N^{o(1)}.
}
\tag{0.10}
\]
It is harmless only beyond the exact hostile-top threshold
\[
\boxed{
\delta>\frac{1-\theta}{14}.
}
\tag{0.11}
\]
The ordinary zero-free separation `\delta\asymp c/\log D` supplies only a constant-factor reduction in (0.10), not a `K`-power. Landau--Page uniqueness applies only to the much thinner very-near-one exceptional strip and therefore does not imply that every character capable of violating (0.3) is the unique Page/Siegel character. The possible exceptional quadratic character must still be treated inside the full covariance/signed architecture or explicitly projected in a theorem; uniqueness by itself is not smallness.

For comparison, a genuinely natural unary prime variance would vastly overclose G532. If
\[
\sum_{d\asymp D}\sum_{\chi}^{*}|T_\chi|^2
\ll D^2T_1N^{o(1)},
\]
then trivializing `P_\chi` yields
\[
\frac{\mathcal E_D}{QX}\ll \frac{PD}{Q}N^{o(1)}
=K^{\theta-2+o(1)},
\tag{0.12}
\]
which at `D=K` saves `K^{-1}=N^{-1/12}`. The symmetric theorem for `P_\chi` saves
\[
K^{\theta-3},
\tag{0.13}
\]
and at `D=K` gives `K^{-2}=N^{-1/6}`. Under GRH for all relevant primitive Dirichlet L-functions, square-root prime-twist bounds on **both** factors would instead give
\[
\frac{\mathcal E_D}{QX}\ll \frac DQ N^{o(1)}
=K^{\theta-6+o(1)},
\tag{0.14}
\]
with hostile-top margin `K^{-5}=N^{-5/12}` at `D=K`. These are diagnostics, not unconditional inputs.

Accordingly, G532 does not delete the Route224 mesoscopic conductor band. It sharpens its theorem interface:

> **The remaining positive-variance theorem is not “take more moments”. It is a joint anti-pretentious / simultaneous-large-values theorem for the two prime scales on the same primitive character, with the induced `1/d` weight built in, plus an honest exceptional-real-character clause.**

The signed determinant route of G514 remains a separate possible bypass. G532 makes no sectorwise inference from it.

**M1 remains open. Binary Goldbach remains OPEN.**

---

## 1. Certified starting point and normalization

The repaired Route207/G496/G512 conductor decomposition gives, after principal reduced-residue centering,
\[
V_A\ll QX N^{o(1)}+\mathcal E_{<K}.
\]
For squarefree physical modulus `q=dr\asymp Q`, a primitive character modulo `d` induces with the local factor `1_{(pt_1,r)=1}`. G512 and G511 prove that the exact induced local-coprimality corrections are fixed-power smaller in M1, while the compatible q-multiples carry total weight
\[
\sum_{r\asymp Q/d}\frac{\mu^2(dr)}{\phi(dr)}
\ll \frac{N^{o(1)}}d.
\]
Thus the theorem-facing dyadic low-conductor envelope is exactly (0.1) at power scale.

The principal primitive conductor `d=1` is absent: it was removed by centering. Fixed/polylogarithmic primitive conductors are already arbitrary-logarithmically small by the Siegel--Walfisz audit in G513. G532 therefore concerns the live mesoscopic region
\[
(\log N)^B\ll D<K
\]
on fixed-power `K` cells.

On a tensor-separated Route125 packet,
\[
a_{p,t_1}=\beta_p\delta_{t_1}
\]
with total tensor mass `N^{o(1)}`, and multiplicativity gives exactly
\[
\sum_{p,t_1}a_{p,t_1}\chi(pt_1)=P_\chi T_\chi.
\]
No sign remains inside the positive square. In particular the outer M1 Möbius sign and the constant three-prime `\kappa=-8` cannot be used after this positive-variance step.

Dividing (0.1) by
\[
QX=QPT_1=\frac{X^2}{K}
\]
gives (0.3).

### Single-character necessary condition

One primitive character contributes
\[
\frac{\mathcal E_\chi}{QX}
=\frac KD U_\chi^2V_\chi^2N^{o(1)}.
\tag{1.1}
\]
Consequently any theorem proving (0.2) must in particular exclude, or account separately for, characters satisfying
\[
\boxed{U_\chi V_\chi\gg \sqrt{D/K}.}
\tag{1.2}
\]
Because the energy is positive, other characters cannot cancel such a contribution.

This necessary condition is an important guardrail: an aggregate theorem that still permits one fully correlated primitive character cannot imply the desired positive-energy estimate.

---

## 2. Hostile-top exponent ledger

At the limiting strict M1 face,
\[
K=N^{1/12-o(1)},\qquad Q=K^6,\qquad P=K^4,
\qquad T_1=K^3,\qquad X=K^7.
\]
Write `D=K^\theta`, `0<\theta<1`.

The standard primitive large sieve applied directly to the semiprime coefficient gives
\[
\sum_{d\asymp D}\sum_{\chi}^{*}|P_\chi T_\chi|^2
\ll (D^2+X)X N^{o(1)}.
\]
Since `X\gg D^2`, after the induced `1/D` weight this is
\[
\mathcal E_D\ll X^2D^{-1}N^{o(1)}.
\]
Relative to `QX` the exponent defect is exactly (0.5).

The task-owned exact-rational checker verifies, for several rational `\theta`, all formulas in Sections 2, 5, and 9 and ends with

`ALL G532 EXPONENT CHECKS PASSED`.

---

## 3. Separate fourth moments reproduce the wall exactly

The prime support is useful enough to make the multiplicative energy essentially diagonal, but not enough to create a negative power.

For a fixed integer `r>=1`, expand
\[
P_\chi^r
=\sum_n c_r(n)\chi(n),
\]
where `c_r(n)` is supported on products of `r` primes from the P-dyadic block. Unique factorization implies
\[
\sum_n|c_r(n)|^2\ll P^rN^{o(1)}.
\tag{3.1}
\]
The same statement holds for `T_\chi^r` with `T_1` in place of `P`.

For `r=2`, the primitive large sieve gives
\[
\sum_{d\asymp D}\sum_{\chi}^{*}|P_\chi|^4
\ll (D^2+P^2)P^2N^{o(1)}
\ll P^4N^{o(1)},
\tag{3.2}
\]
because `P>D` with a large fixed-power margin. Similarly,
\[
\sum_{d\asymp D}\sum_{\chi}^{*}|T_\chi|^4
\ll T_1^4N^{o(1)}.
\tag{3.3}
\]
Cauchy therefore yields
\[
\sum_{d\asymp D}\sum_{\chi}^{*}
|P_\chi|^2|T_\chi|^2
\le
\left(\sum|P_\chi|^4\right)^{1/2}
\left(\sum|T_\chi|^4\right)^{1/2}
\ll X^2N^{o(1)}.
\tag{3.4}
\]
After `1/D` this is exactly `X^2/D`: no improvement over the semiprime large sieve.

The prime-supported fourth moment is therefore **not** the missing theorem. Its multiplicative energy is already as small as one could expect up to subpowers; the loss comes from allowing the same character to be simultaneously coherent with both prime blocks.

---

## 4. Sixth and all fixed higher separated moments cannot help at N-power scale

Equation (3.1) and the primitive large sieve imply for every fixed integer `r>=2`
\[
\sum_{d\asymp D}\sum_{\chi}^{*}
U_\chi^{2r}\ll N^{o(1)},
\qquad
\sum_{d\asymp D}\sum_{\chi}^{*}
V_\chi^{2r}\ll N^{o(1)}.
\tag{4.1}
\]
There is no negative power of `K` in these normalized moment bounds; the long Dirichlet-polynomial term dominates the conductor term.

Applying Hölder to `\sum U_\chi^2V_\chi^2` with separated moments can therefore produce at best an `N^{o(1)}` bound. The fourth-fourth choice is the critical one because its Hölder exponents sum exactly to one. Using sixth moments introduces an unused family-count exponent unless it is interpolated back with lower moments, and cannot create the required factor `D/K`.

Equivalently: all fixed separated moments permit a model with one character having `U_\chi,V_\chi\asymp1`. Such a model obeys every estimate (4.1) but violates (0.3) whenever `D/K` is a fixed negative power.

Thus the answer to the task's fourth/sixth-moment test is definitive:

\[
\boxed{\text{higher separated moments do not cross the wall.}}
\]

This is not because prime multiplicative energy was bounded crudely. The energy (3.1) already exploits prime unique factorization and is optimal at N-power scale.

---

## 5. q-aspect Huxley large values: the higher-order branch is inactive on every dangerous level

The most useful current source for this test is Hugh Montgomery and Robert Vaughan, *Multiplicative Number Theory III*, current online draft, Chapter 27. Their Theorem 27.15 states a q-aspect large-value estimate for primitive characters with varying moduli `q_r<=Q`. For a Dirichlet polynomial of dyadic length `L`, coefficient energy
\[
G=\sum|a_n|^2,
\qquad
G_2=\sum d(n)|a_n|^2,
\]
and a selected family of `R` primitive character/t-pairs, it gives
\[
\sum_{r\le R}|D(s_r,\chi_r)|^2
\ll
LG+
R^{2/3}L^{1/3}D^{2/3}T^{1/3}
G_2^{2/3}G^{1/3}\log(DT),
\tag{5.1}
\]
after renaming their maximum modulus `Q` to the present conductor bound `D`.

For a smooth prime-supported polynomial, `G,G_2\ll L N^{o(1)}`. Take one point `t=0` per character and a constant t-range parameter. If the selected characters satisfy
\[
|L_\chi|\ge wL,
\]
then (5.1) implies
\[
\boxed{
R_L(w)
\ll
\left(
w^{-2}
+
\frac{D^2}{L^2}w^{-6}
\right)N^{o(1)}.
}
\tag{5.2}
\]
This is exactly the q-aspect Huxley-type marginal large-value estimate relevant to G532.

Now specialize to the hostile top and `D=K^\theta`.
A character dangerous by (1.2) obeys
\[
U_\chi V_\chi\gtrsim s,
\qquad
s:=\sqrt{D/K}=K^{(\theta-1)/2}.
\]
Since neither normalized factor exceeds `N^{o(1)}`, after absorbing that subpower slack into the strict fixed-power margins, every dangerous dyadic level has `u,v>=s` at power scale.

For the P-polynomial, the ratio of the `w^{-6}` term to the `w^{-2}` term at the smallest dangerous level is
\[
\frac{D^2}{P^2}s^{-4}
=
K^{2\theta-8}K^{2(1-\theta)}
=\boxed{K^{-6}}.
\tag{5.3}
\]
For the T1-polynomial it is
\[
\frac{D^2}{T_1^2}s^{-4}
=
K^{2\theta-6}K^{2(1-\theta)}
=\boxed{K^{-4}}.
\tag{5.4}
\]
At larger `u,v` these ratios only decrease.

Hence **every level capable of violating the G532 target lies in the quadratic branch of the current large-value theorem**. The sixth-power term is not merely insufficient: it is fixed-power irrelevant exactly where it would be needed.

Therefore
\[
R_P(u)\ll u^{-2}N^{o(1)},
\qquad
R_T(v)\ll v^{-2}N^{o(1)}
\]
on the dangerous levels. A joint cell satisfies only
\[
R_{P,T}(u,v)
\le\min(R_P(u),R_T(v)).
\]
For example, if `u<=v`, this gives
\[
R_{P,T}(u,v)u^2v^2\ll u^2N^{o(1)},
\]
which can be order one. The target cell mass is `D/K=K^{\theta-1}`.

This proves that Theorem 27.15, even with the actual prime coefficient energy inserted optimally, does not imply the G532 mixed target on any fixed-power separated block `D=K^\theta`, `\theta<1`.

---

## 6. What a successful simultaneous-large-values theorem must add

Dyadically decompose the normalized biases. A cell `(u,v)` contributes
\[
\frac KD R_{P,T}(u,v)u^2v^2N^{o(1)}
\tag{6.1}
\]
to `\mathcal E_D/(QX)`.

Thus a clean sufficient cell theorem is
\[
R_{P,T}(u,v)
\ll
\frac DK(uv)^{-2}N^{o(1)},
\tag{6.2}
\]
uniformly over the significant levels, with trivial/family bounds used at very small levels. Summing logarithmically many cells then gives (0.3).

The essential new factor is
\[
\boxed{D/K.}
\]
At the hostile top `D=K^\theta`, it is
\[
K^{\theta-1}=N^{-(1-\theta)/12}.
\]
No marginal theorem can manufacture it by pretending that the two events are independent. The same primitive character appears in both prime sums.

A more flexible successor theorem could instead prove (0.3) directly, but it must have the same mathematical content: joint exclusion of simultaneous prime bias.

---

## 7. Duality and the bilinear large sieve are coordinate changes, not a saving

One can rewrite the product as the bilinear character polynomial
\[
P_\chi T_\chi
=
\sum_{p,t_1}\beta_p\delta_{t_1}\chi(pt_1).
\]
Applying multiplicative-large-sieve duality to the compressed semiprime sequence recovers
\[
(D^2+X)X,
\]
and after the induced weight gives the same `X^2/D` bottom-conductor term.

Alternatively, standard bilinear character large-sieve inequalities control an `L^1` family of the bilinear polynomial by factors of the shape
\[
(\sqrt P+D)(\sqrt{T_1}+D)
\|\beta\|_2\|\delta\|_2N^{o(1)}.
\]
In M1, `D<K`, `P>K^4`, and `T_1>K^3`, so the square-root length terms dominate. Converting such an `L^1` estimate back to the positive square requires a supremum or another moment; without a new pointwise prime-bias theorem this returns the same wall.

The dual operator has the same singular value. Duality cannot by itself remove the low-conductor coherent direction that G496 identified.

---

## 8. Amplification and powers of a high-order character do not automatically multiply one bad character into many

A natural idea is to suppose `\chi` is high order and amplify a large `P_\chi` or `T_\chi` by considering powers `\chi^j`. This has a basic logical gap.

A large first Fourier coefficient of a probability measure on the unit circle does not force its higher Fourier coefficients to be large unless the first coefficient is already very close to one. For any small `0<u<1/2`, the measure with density
\[
1+2u\cos\theta
\]
(after normalization) has first Fourier coefficient `u` and all Fourier coefficients of order at least two equal to zero. Finite root-of-unity approximations give the same guardrail.

The G532 dangerous threshold
\[
U_\chi V_\chi\gtrsim K^{(\theta-1)/2}
\]
is a **small polynomial bias**, tending to zero. It is nowhere near the almost-total clustering regime in which a deterministic power-orbit amplifier would be available.

Recent high-order-character results reinforce, rather than remove, this mismatch. Mangerel (JLMS 2024) and Mangerel--You, *Large sums of high order characters II* (2024), obtain cancellation for a character or for most powers `\chi^\ell`, with savings governed by the character order / iterated logarithms and with hypotheses formulated for short ordinary character sums. They do not state a varying-primitive-modulus theorem giving the fixed `K^{-(1-\theta)}` factor in the same-character product of **two prime-supported dyadic sums**. In particular, an `o_{d\to\infty}(1)` or iterated-log saving cannot pay a fixed-power `D/K` deficit on a fixed-power M1 cell.

The pretentious-large-sieve framework likewise allows one to isolate a small list of especially correlated characters and improve the remainder. For prime counting at a length `x=q^A` with fixed `A` (here the hostile ratios are only `A=3` and `A=4` at `D=K`), its displayed gains are powers of fixed ratios such as `\log q/\log x=1/A`, not powers of the global parameter `N`. It therefore does not imply (0.3); moreover, the exceptional characters it isolates are precisely the directions that cannot be left untreated in a positive energy.

Thus no audited amplification theorem turns one G532-dangerous character into enough independently large characters to let a family mean value defeat it.

---

## 9. Exceptional real character: exact hostile-top danger curve

Let `\chi` be primitive real of conductor
\[
d=K^\theta
\]
and suppose `L(s,\chi)` has a real zero
\[
\beta=1-\delta.
\]
For a smooth dyadic von-Mangoldt/prime weight at length `L`, the explicit-formula worst main term has normalized size `L^{-\delta}` at N-power scale. Therefore
\[
U_\chi\asymp P^{-\delta}=K^{-4\delta},
\qquad
V_\chi\asymp T_1^{-\delta}=K^{-3\delta}.
\]
Substitution into (1.1) yields
\[
\boxed{
\frac{\mathcal E_\chi}{QX}
\asymp
K^{1-\theta-14\delta}N^{o(1)}.
}
\tag{9.1}
\]
The exact transition is (0.11).

This quantifies three distinct regimes.

1. **Page/Siegel-scale zero.** If `\delta=o(1)`, the character can retain essentially the full `K^{1-\theta}` low-conductor defect.
2. **Classical nonexceptional zero-free width.** A separation `\delta\gg1/\log D` changes (9.1) only by a constant factor, because
   \[
   K^{-14c/\log D}
   =\exp(-14c/\theta).
   \]
   It does not create a fixed power of `K`.
3. **Power-safe zero gap.** To make this individual character harmless by explicit-formula size alone requires the fixed gap
   \[
   1-\beta>\frac{1-\theta}{14}.
   \]

Landau--Page says that at most one primitive quadratic character lies in a much thinner very-near-one exceptional region. It does **not** say all primitive characters with a prime-twist bias large enough to violate (1.2) lie in that region. Consequently G532 refuses the inference
\[
\text{“unique exceptional character”}\Rightarrow\text{“all other positive energy is safe”.}
\]

If the unique exceptional character is projected, its actual M1 contribution still has to be treated in the full q-dependent covariance/signed object, as required by the separate G531 program. G532 does not detach it and declare it small.

---

## 10. Complex characters and ordinary real characters are not eliminated by the current mixed moment inputs

Complex primitive characters have no Siegel real zero, but this alone does not imply the fixed-power pointwise bound required by (1.2). The classical zero-free strip has width only `\asymp1/\log D` at polynomial conductor, which is not enough to turn a prime sum at length `D^A` for fixed `A` into a fixed negative power of `D`.

The q-aspect large-value theorem in Section 5 includes complex and ordinary real characters and still allows `O(1)` characters at the high normalized levels. Separate fourth/higher moments do likewise. Thus current inputs do not reduce the positive G532 obstruction to the traditional exceptional quadratic character alone.

This is consistent with G513's earlier source audit: the surviving band is mesoscopic and contains complex, ordinary real, and possibly one Page/Siegel character.

---

## 11. Comparison with stronger sufficient hypotheses

The negative result above is not a scale impossibility. The desired estimate is far above random square-root behavior.

### 11.1 One unary random-scale prime variance

If the `T_1` prime family satisfied the G511 target
\[
\sum_{d\asymp D}\sum_\chi^*|T_\chi|^2
\ll D^2T_1N^{o(1)},
\]
then `|P_\chi|\le PN^{o(1)}` gives
\[
\mathcal E_D
\ll
P^2DT_1N^{o(1)}.
\]
At the hostile top this has ratio
\[
\boxed{
\frac{\mathcal E_D}{QX}
\ll K^{\theta-2+o(1)}.
}
\tag{11.1}
\]
Even at `\theta=1` it saves `K^{-1}=N^{-1/12}`.

The symmetric P-variance theorem gives
\[
\boxed{
\frac{\mathcal E_D}{QX}
\ll K^{\theta-3+o(1)},
}
\tag{11.2}
\]
and at `D=K` saves `K^{-2}=N^{-1/6}`.

Thus G511's unary target is stronger than minimally necessary, but would close G532 with substantial margin.

### 11.2 GRH diagnostic

Under GRH for all relevant primitive Dirichlet L-functions, smooth prime twists satisfy square-root-size bounds up to logarithms:
\[
|P_\chi|\ll P^{1/2}N^{o(1)},
\qquad
|T_\chi|\ll T_1^{1/2}N^{o(1)}.
\]
There are `O(D^2)` primitive characters in the block, so
\[
\mathcal E_D\ll DXN^{o(1)}.
\]
Hence
\[
\boxed{
\frac{\mathcal E_D}{QX}
\ll
\frac DQ N^{o(1)}
=
K^{\theta-6+o(1)}.
}
\tag{11.3}
\]
At the hostile top `D=K` the margin is `K^{-5}=N^{-5/12}`.

This confirms that the obstruction is specifically the unconditional control of rare common character bias, not the average random scale.

---

## 12. Minimal theorem targets after G532

G532 leaves two clean positive-variance successors.

### Target A — direct mixed primitive-character second moment

For every live dyadic mesoscopic block `D<K`, prove
\[
\boxed{
\sum_{d\asymp D}\frac1d
\sum_{\chi\bmod d}^{*}
|P_\chi T_\chi|^2
\ll QPT_1 N^{o(1)}.
}
\tag{12.1}
\]
The theorem must allow the exact smooth prime weights arising from Route125 and the `q/d` local-coprimality restoration at `N^{o(1)}` cost.

### Target B — simultaneous large-value sparsity

Prove an integrated or dyadic form of
\[
\boxed{
R_{P,T}(u,v)
\ll
\frac DK(uv)^{-2}N^{o(1)}
}
\tag{12.2}
\]
on the significant levels, with a separate explicit exceptional-real clause. This says that the two prime biases are **not merely individually rare but jointly rarer by the precise low-conductor factor `D/K`**.

For fixed-power `D=K^\theta`, the required new saving is exactly
\[
K^{-(1-\theta)}
=N^{-(1-\theta)/12}.
\]
This is the exponent margin requested by G532.

An exceptional-projection variant is acceptable only if:

1. the nonexceptional family satisfies (12.1)/(12.2); and
2. the projected exceptional character is treated inside the full q-dependent M1 covariance or signed determinant coordinate, not discarded as a positive error.

---

## 13. Mechanism verdict table

| mechanism | G532 verdict |
|---|---|
| direct semiprime primitive large sieve | **wall** `X^2/D`; misses by `K/D` |
| separate prime second moments | **wall** unless one has the new random-scale prime variance of G511 |
| fourth moment × fourth moment | **exactly same wall** |
| sixth moments | **no improvement; Hölder family factor is worse/interpolates back to wall** |
| arbitrary fixed separated moments | **no K-power gain**; normalized moments are `N^{o(1)}` |
| prime-supported multiplicative energy | **already used optimally at N-power scale**; only divisor/log gains |
| Montgomery--Vaughan q-aspect large values | **no closure**; `w^-6` branch is `K^-6`/`K^-4` below leading branch on all dangerous levels |
| multiply marginal large-value probabilities | **illegal**; same character, no independence |
| duality | **coordinate change**; same operator norm/wall |
| standard bilinear character large sieve | **no positive-square gain beyond wall** |
| character-power amplification | **not automatic at polynomially small bias** |
| Mangerel / Mangerel--You high-order results | **wrong quantitative/interface scale**; iterated-log/order cancellation, not `D/K` joint prime bias |
| pretentious large sieve / finite exceptional list | **valuable structure but no fixed N-power on `x=d^A` with fixed A; exceptions remain live** |
| Landau--Page uniqueness | **does not imply positive-energy closure** |
| real zero gap `1-beta>(1-theta)/14` | **single-character sufficient at hostile top** |
| G511 unary natural prime variance | **would close with at least `N^-1/12` hostile-top margin** |
| GRH on relevant L-functions | **would close strongly; hostile-top `N^-5/12` mixed margin** |
| unconditional full G532 target | **OPEN** |
| M1 / Goldbach | **OPEN** |

---

## 14. Source and provenance audit

Project inputs read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G532.md` and Wave20 batch manifest;
- `synthesis/PARENT_ROUTE_207_M1_centered_covariance_critical_reduction.md`;
- `synthesis/PARENT_ROUTE_224_M1_mesoscopic_conductor_and_determinant_frontier.md`;
- G496 RESULT/TRACE;
- G511 RESULT;
- G512 RESULT/TRACE;
- G513 RESULT/TRACE;
- G514 RESULT/TRACE.

Primary/current analytic sources independently inspected:

1. **Hugh L. Montgomery and Robert C. Vaughan, *Multiplicative Number Theory III*, current online draft**, Chapter 27, especially Theorem 27.15 (equation (27.55)). G532 used its varying-primitive-modulus large-value theorem exactly as in Section 5. The source defines `G` and `G_2` in (27.38); prime support makes both coefficient energies the length scale up to `N^{o(1)}`.
2. **Alexander P. Mangerel, “Large sums of high-order characters,” Journal of the London Mathematical Society (2024), DOI 10.1112/jlms.12841.** The relevant results average short sums over powers of one high-order character and provide order/iterated-log cancellation; they are not a varying-conductor two-prime mixed mean.
3. **Alexander P. Mangerel and Yichen You, “Large sums of high order characters II,” arXiv:2405.00544 (2024).** Theorem 1.1 gives an alternative between cancellation of `\chi` and mean-square cancellation over its powers, with iterated-log quantitative savings. This again does not supply the fixed `D/K` same-character product theorem.
4. **Pretentious large-sieve notes / framework of Granville--Harper--Soundararajan**, inspected only as an interface guardrail: it removes a bounded list of highly correlated characters and gives improvements governed by the ratio of logarithmic scales. For the fixed hostile length-to-conductor powers `3` and `4`, it does not state (12.1), and its exceptional directions cannot be ignored in a positive square.

The ordinary primitive multiplicative large sieve and induced-conductor bookkeeping are inherited only from the already hostile source audit G512; G532 does not silently replace all characters modulo the physical modulus by primitive full-conductor characters.

No claim here treats a current large-value theorem as a joint theorem when it is only marginal. No Elliott--Halberstam, GRH, or unproved zero-density hypothesis is imported into the unconditional verdict.

No Lean/lake command was run. No push was performed. All G532-owned writes are under `outputs/G532/`.
