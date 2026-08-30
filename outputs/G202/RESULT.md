# G202 RESULT — fixed-target additive reformulation isolates a logarithmic theorem gap

## Classification

**Verdict:** `negative_certificate` for the audited existing additive-divisor / shifted-convolution / circle-method black boxes, with a `proved_lemma` reformulation and exceptional-layer reduction.

I find **no certified nonempty interval**

\[
\boxed{\frac{17}{33}<t<\frac9{17}}
\]

on which the *entire* balanced-semiprime cell is controlled by the currently audited fixed-target theorems.

The change of viewpoint is nevertheless useful. The hard cell is exactly a positive fixed-target convolution of two restricted ternary coefficients,

\[
(P_{Q_1}*P_{Q_2}*L_B)(x)
\quad\text{against}\quad
(P_{P_1}*P_{P_2}*L_D)(N-x),
\]

with two prime slots and one dense logarithmic slot on each side. Its expected main is only

\[
\boxed{\asymp N/\log^2N},
\]

so Route085 does **not** require a power saving in `N`: a uniform fixed-target upper bound `O(N/log^{1+delta}N)` for any `delta>0` would already kill the cell legally. None of DFI, Pitt, ABL, Topacogullari, the current Lau generalization, or the averaged circle-method results inspected supplies this two-sided four-prime-restricted estimate.

This is not a Goldbach proof and not an impossibility theorem for a new sieve/circle argument.

---

## 1. Exact balanced-semiprime cell

On the Route086 `d>1` branch,

\[
T_N^{(d>1)}
=
\sum_{ab+cd=N}\mu(a)\mu(c)\log b\log d.
\tag{1}
\]

Restrict to the balanced-semiprime anatomy

\[
a=q_1q_2\asymp A=N^t,
\qquad
c=p_1p_2\asymp C=N^t,
\tag{2}
\]

where `q_i,p_i` are distinct primes in the prescribed dyadic factor windows

\[
q_i\asymp Q_i,\quad p_i\asymp P_i,\qquad
Q_1Q_2\asymp P_1P_2\asymp N^t,
\tag{3}
\]

and in the balanced core

\[
Q_i,P_i=N^{t/2+O(\eta)}.
\tag{4}
\]

The quotient variables are

\[
b\asymp B=N^{1-t},
\qquad
d\asymp D=N^{1-t}.
\tag{5}
\]

Since both semiprimes are squarefree,

\[
\boxed{\mu(a)\mu(c)=+1.}
\tag{6}
\]

Thus this anatomy is a **positive** cell. No Mobius cancellation survives inside it.

Throughout the target corridor,

\[
\frac{17}{66}<\frac t2<\frac9{34},
\qquad
\frac8{17}<1-t<\frac{16}{33}.
\tag{7}
\]

So each side consists of two prime factors of size about `N^0.26` and a longer dense quotient of size about `N^0.48`.

---

## 2. Exact coefficients on `x` and `y`

Let `S_A(a)` denote the exact one-count semiprime selector/weight for the chosen `a` anatomy, and `S_C(c)` the corresponding `c` selector. The one-count convention matters:

- if the two prime-factor windows are disjoint or ordered, use the ordered factorization once;
- if they overlap, impose `q_1<q_2` and `p_1<p_2`, or equivalently put a factor `1/2` on ordered distinct pairs;
- the diagonal `q_1=q_2` / `p_1=p_2` is absent because the Mobius support is squarefree.

For smooth dyadic shell weights `W_A,W_B,W_C,W_D`, define

\[
\boxed{
\alpha_t(x)
=
\sum_{a\mid x}
S_A(a)
W_A(a/A)
W_B\!\left(\frac{x/a}{B}\right)
\log(x/a),
}
\tag{8}
\]

\[
\boxed{
\beta_t(y)
=
\sum_{c\mid y}
S_C(c)
W_C(c/C)
W_D\!\left(\frac{y/c}{D}\right)
\log(y/c).
}
\tag{9}
\]

Expanding the selectors, (8) is exactly

\[
\alpha_t(x)
=
\sum_{\substack{q_1q_2b=x\\q_i\ {m prime}\ {m in\ the\ factor\ box}}}
 w_A(q_1,q_2)
 W_A(q_1q_2/A)W_B(b/B)\log b,
\tag{10}
\]

and (9) is the analogous sum over `p_1p_2d=y` with the exact `log d` weight.

Hence the balanced-semiprime contribution is exactly

\[
\boxed{
\mathcal B_t(N)
=
\sum_{x+y=N}\alpha_t(x)\beta_t(y),
}
\tag{11}
\]

with any extra fixed-share smooth factor `Omega(x/N)` simply attached to `alpha_t(x)` (since `y=N-x`). No modulus viewpoint is needed to state (11).

For a rectangular factor box and ignoring only the harmless one-count convention, this is the restricted Dirichlet-convolution notation

\[
\alpha_t=P_{Q_1}*P_{Q_2}*L_B,
\qquad
\beta_t=P_{P_1}*P_{P_2}*L_D,
\tag{12}
\]

where `P_Q(n)=1_{n prime}W(n/Q)` and `L_B(n)=log(n)W(n/B)`.

---

## 3. Nonprimitive and `p|N` layers are already power-small

The additive coordinate makes several nuisance layers elementary.

### 3.1 Coprime `a,c`

For `(a,c)=1`, all integer solutions of

\[
ab+cd=N
\]

have the form

\[
(b,d)=(b_0+ck,d_0-ak).
\tag{13}
\]

Since `t>1/2`,

\[
B,D\asymp N^{1-t}<N^t\asymp A,C.
\]

Therefore a fixed coprime pair `(a,c)` contributes at most **one** pair `(b,d)` to fixed dyadic quotient boxes.

### 3.2 One common large prime

If `a` and `c` share a prime `g\asymp N^{t/2}`, then `g|N`. There are only `O_t(1)` such possible primes. Write

\[
a=gq,\qquad c=gp,\qquad q,p\asymp N^{t/2}.
\]

After division by `g`, the solution step in `b,d` is `p,q\asymp N^{t/2}`. Hence each `(p,q)` gives

\[
O\!\left(1+\frac{N^{1-t}}{N^{t/2}}\right)
=O(N^{1-3t/2})
\tag{14}
\]

admissible quotient pairs. Summing the two prime families and restoring `log b log d` gives

\[
\boxed{N^{1-t/2+o(1)}},
\tag{15}
\]

which is fixed-power smaller than `N/log N` throughout the corridor.

If `a=c` (both prime factors shared), then `a|N`; the whole layer is only

\[
N^{1-t+o(1)}.
\tag{16}
\]

### 3.3 A large prime factor divides `N`, but `(a,c)=1`

A prime in a window `\asymp N^{t/2}` dividing `N` has only `O_t(1)` possibilities. Fixing such a factor removes one `N^{t/2}` prime family. By §3.1, each remaining coprime `(a,c)` has at most one quotient solution, so the total is at most

\[
N^{3t/2+o(1)}.
\tag{17}
\]

Since

\[
\frac{3t}{2}<\frac{27}{34}<1,
\]

this is again fixed-power negligible.

Thus the only full-scale residual is the genuinely primitive core with four independently varying large prime factors and no prime factor forced by `N`.

---

## 4. Expected main term: `N/log^2 N`, not `N/log N`

On one side there are, at power scale,

\[
\frac{Q_1Q_2B}{\log Q_1\log Q_2}
\asymp
\frac{N}{\log^2N}
\tag{18}
\]

triples `(q_1,q_2,b)`. The exact quotient weight `log b\asymp log N` therefore gives

\[
\|\alpha_t\|_1\asymp \frac{N}{\log N},
\qquad
\|\beta_t\|_1\asymp \frac{N}{\log N}
\tag{19}
\]

under standard smooth prime-number-theorem heuristics.

A fixed-target convolution of two length-`N` sequences of these masses has natural main scale

\[
\boxed{
\frac{\|\alpha_t\|_1\|\beta_t\|_1}{N}
\asymp \frac{N}{\log^2N}.
}
\tag{20}
\]

Equivalently, before local singular factors the six-variable volume predicts

\[
N\,rac{\log B\log D}
{\log Q_1\log Q_2\log P_1\log P_2}
\asymp \frac{N}{\log^2N}.
\tag{21}
\]

For exactly balanced factors, the logarithmic ratio in (21) is

\[
\frac{16(1-t)^2}{t^4}\frac1{\log^2N},
\tag{22}
\]

up to the selector/ordering convention and the fixed smooth singular integral.

The formal expected major-arc shape is therefore

\[
\mathcal B_t(N)
\sim
\mathfrak S_{\rm BS}(N)\,\mathcal J_t(W)\,
\frac{N}{\log^2N},
\tag{23}
\]

where `mathfrak S_BS` is the local-density series and `mathcal J_t` the fixed-share singular integral. **Equation (23) is a heuristic main-term ledger, not a proved asymptotic in this child.**

This changes the required theorem strength. Since Route085 asks for `o(N/log N)`, it would suffice to prove

\[
\boxed{
\mathcal B_t(N)\ll \frac{N}{\log^{1+\delta}N}
}
\tag{24}
\]

for any fixed `delta>0`, uniformly in every fixed even `N` and in compact anatomy boxes. A power saving `N^{1-delta}` is much stronger than necessary.

---

## 5. Exact theorem-interface audit

### 5.1 DFI: fixed target, wrong coefficients

Duke–Friedlander–Iwaniec's primary 1994 theorem treats

\[
\sum_{am+bn=h}\tau(m)\tau(n)f(am,bn),
\tag{25}
\]

or, after opening the two divisor functions, the complete four-factor equation. It is genuinely a fixed-target additive-divisor theorem and its delta method is structurally relevant.

But (11) is not (25): it retains **four prime-slot restrictions** and two quotient logarithms. Dropping those prime restrictions loses `log^{-4}N`, exactly the density that makes the expected main in (20) subcritical. DFI is therefore not a black-box upper bound of the needed strength.

### 5.2 Topacogullari: `d_3 x d_2`, not two ternary sides

Topacogullari's 2015 paper proves a fixed-shift asymptotic for `d_3 x d_2` and a dual fixed-target analogue. This verifies that a target of size comparable to the variables is not itself the fatal issue.

However our coefficient is restricted ternary on **both** sides. Fixing one prime factor on one side can turn that side formally into a two-factor object, but the theorem does not simultaneously average the resulting power-sized fixed-prime family while retaining the three prime restrictions on the other slots. Dropping them again loses the required logarithmic saving.

The 2018 generalized theorem, and Lau's 2025 improvement, still have the shape

\[
d_k(n)\,d(n+h),
\]

not a two-sided `d_3 x d_3` theorem with prime-slot weights.

### 5.3 Pitt / ABL: wrong second sequence

Pitt's 1995 theorem and ABL's exact generalization control a ternary-divisor-type product against a GL(2) Hecke coefficient,

\[
\sum_{k,l,m}G(k,l,m)\lambda(rklm+f).
\tag{26}
\]

ABL's bilinear proposition likewise has an automorphic Hecke coefficient on the affine side. Our `beta_t(N-x)` is neither a Hecke coefficient nor a sequence admitted by those statements.

### 5.4 Circle method averaged over the target is insufficient

Matomaki–Radziwill–Tao prove expected correlations of higher divisor functions for **almost all shifts** in a long range and an analogous binary-Goldbach result after averaging targets. Route085 needs every sufficiently large fixed even `N`. An exceptional-set/averaged-target theorem cannot certify the present child.

### 5.5 The delta symbol is not itself the missing estimate

DFI's delta symbol can detect

\[
q_1q_2b+p_1p_2d=N,
\]

but after Voronoi/Poisson/dispersion the four prime-slot restrictions remain in bilinear/trilinear Kloosterman families. That is a proof framework, not a black-box cancellation theorem. In particular, merely saying “apply the circle method” does not produce (24).

---

## 6. Why unrestricted divisor domination and raw `L^2` do not recover the logarithms

Pointwise,

\[
\alpha_t(x)\le (\log N)d_3(x),
\qquad
\beta_t(y)\le (\log N)d_3(y).
\tag{27}
\]

But replacing the restricted coefficients by `d_3` destroys all four prime-density factors. Even granting an unrestricted fixed-target `d_3 x d_3` asymptotic, (27) would be many logarithms too large for (24). Therefore an unrestricted ternary additive-divisor theorem would not, by simple domination, solve the cell.

The same issue appears in Parseval. There are about `N/log^2N` one-sided triples, and the exact `log b` weight has size `~log N`. Up to divisor-multiplicity `N^{o(1)}`,

\[
\|\alpha_t\|_2^2,\ \|\beta_t\|_2^2
\ll N^{1+o(1)}.
\tag{28}
\]

Hence Cauchy gives only

\[
\mathcal B_t(N)\ll N^{1+o(1)},
\tag{29}
\]

one decisive logarithmic level short of Route085. The new theorem must preserve some prime-density information after the fixed-target coupling.

---

## 7. Route093 main-term legality

There is **no legal zero-mode deletion** for this arithmetic anatomy by itself. Route093's arbitrary-log zero-mode cancellation is a theorem for complete smooth two-Mobius shells, not for a positive semiprime subsector on which the Mobius signs have frozen to `+1`.

That does not obstruct a direct additive attack. If one proves an asymptotic of shape

\[
\mathcal B_t(N)
=
M_{\rm BS}(N;t)+O(N/\log^{1+\delta}N)
\tag{30}
\]

with

\[
M_{\rm BS}(N;t)\ll N/\log^{1+\delta'}N,
\tag{31}
\]

then both the main and error are retained and the cell is harmless. The expected (23) would satisfy this with room to spare. This workflow respects Route093 completely.

Thus the additive reformulation **improves the target specification**: do not seek cancellation of this cell's main; prove that its own positive main is sparse enough.

---

## 8. Corridor decision

The audited theorem interfaces do not exhibit a `t`-dependent crossing inside

\[
17/33<t<9/17.
\]

Instead the obstruction is structural over the whole corridor:

1. both sides of (11) are restricted ternary coefficients;
2. four power-sized prime slots must remain visible to retain `log^{-4}N` density;
3. the target `x+y=N` is fixed, not averaged;
4. current fixed-target divisor theorems have at most one ternary side (or two binary sides), while current two-higher-divisor circle results are averaged over shifts/targets.

Therefore

\[
\boxed{\text{certified complete balanced-semiprime interval from audited current theorems: empty}.}
\tag{32}
\]

The primitive core already fails the black-box match, so no claim about the entire cell can be made even though the nonprimitive and `p|N` layers are power-small by §3.

---

## 9. Exact missing theorem suggested by G202

A sufficient successor theorem is substantially weaker than the power-saving modulus bounds previously sought.

For every compact `I subset (17/33,9/17)` and fixed smooth balanced factor windows, prove uniformly for every large even `N` and every `t in I` that

\[
\boxed{
\sum_{x+y=N}
\big(P_{Q_1}*P_{Q_2}*L_B\big)(x)
\big(P_{P_1}*P_{P_2}*L_D\big)(y)
\ll_I \frac{N}{\log^{1+\delta}N}
}
\tag{33}
\]

for some `delta>0`, with the exact semiprime one-count convention and smooth product restrictions included.

An asymptotic with the expected `N/log^2N` main is even better. A sieve-enhanced DFI/delta-method argument, or a fixed-target dispersion theorem that accepts four prime-slot coefficients, has the right shape. The existing papers audited here do not state (33).

---

## Source provenance

- W. Duke, J. B. Friedlander, H. Iwaniec, **A quadratic divisor problem**, *Invent. Math.* 115 (1994), 209–217, DOI `10.1007/BF01231758`.
- N. J. E. Pitt, **On shifted convolutions of zeta^3(s) with automorphic L-functions**, *Duke Math. J.* 77 (1995), 383–406, DOI `10.1215/S0012-7094-95-07711-4`.
- N. J. E. Pitt, **On an analogue of Titchmarsh's divisor problem for holomorphic cusp forms**, *J. Amer. Math. Soc.* 26 (2013), 735–776, DOI `10.1090/S0894-0347-2012-00750-4`.
- B. Topacogullari, **The shifted convolution of divisor functions**, arXiv:`1506.02608`.
- B. Topacogullari, **On a certain additive divisor problem**, arXiv:`1512.05770`.
- B. Topacogullari, **The shifted convolution of generalized divisor functions**, arXiv:`1605.02364`, *IMRN* 2018.
- E. Assing, V. Blomer, X. Li, local primary source `literature/assing_blomer_li_2005.13915.tex`, especially Theorem `thm1`, Theorem `lem5`, Proposition `lem9`, and the DFI delta-symbol section.
- K. Matomaki, M. Radziwill, T. Tao, **Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges**, arXiv:`1707.01315`.
- N. Ng, **The sixth moment of the Riemann zeta function and ternary additive divisor sums**, arXiv:`1610.04977`.
- C. F. Lau, **Smoothed Shifted Convolutions of Generalised Divisor Functions**, arXiv:`2509.07556` (2025).

## Final status

- Exact `x+y=N` coefficient: **derived**.
- `log b`, `log d`, dyadic prime-factor restrictions and multiplicity convention: **retained**.
- Nonprimitive / large-prime-dividing-`N` layers: **fixed-power negligible**.
- Expected semiprime-cell main: **`N/log^2 N` scale, heuristic ledger**.
- Route093 partial-sector zero-mode deletion: **not used / not legal**.
- Existing fixed-target theorem controlling the primitive four-prime core on any subinterval of `(17/33,9/17)`: **not found in the audited sources**.
- Complete interval obtained: **empty**.
- New theorem target: fixed-even-`N` restricted `(P_2*1) x (P_2*1)` convolution with any saving beyond `N/log N`.
- Goldbach closure: **NO**.
