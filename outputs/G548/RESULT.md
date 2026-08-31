# G548 RESULT — blind hostile certification of the late G533 M1 determinant reduction

Date: 2026-08-31
Logical LSM session: `s_babbe575d6689f93bece5560`

## Final verdict

\[
\boxed{\textbf{PASS}}
\]

G548 independently reconstructs the late G533 determinant reduction **before** reading G533/Route234, freezes that blind result, and then confirms substantive agreement after unblinding.

The independently certified conclusions are:

1. the whole low-quotient region
   \[
   \boxed{|r|\le Q/K}
   \]
   on the G514 determinant surface is genuinely fixed-power subcritical;
2. the exact dyadic physical mass is
   \[
   \boxed{\mathfrak D_R(N)\ll HQRN^{o(1)}};
   \]
3. the `r=0` face is power-negligible;
4. on `(a,r)=1`, the surviving determinant points form an affine chain of actual length `asymp K`;
5. undoing `a=ell t_2` gives the literal source-legal Bettin–Chandee coordinate
   \[
   \boxed{\ell u-rq=N,\qquad \ell\asymp Q/H,\quad u=t_2pt_1\asymp QH};
   \]
6. Bettin–Chandee Corollary `c1`, with all coefficient norms, aspect factors and physical H restoration included, is polynomially too weak everywhere in strict M1;
7. the certified determinant survivor is exactly
   \[
   \boxed{Q/K<|r|\ll Q};
   \]
8. the remaining theorem must exploit the internal factorization of `u=t_2(pt_1)` or, equivalently, signed length-K affine mixing. Treating the long coefficient as an arbitrary L2 sequence loses the only remaining K-geometry.

No M1 closure follows. **Goldbach remains OPEN.**

---

## 1. Exact low-R count

Start from the G514 principal determinant surface

\[
\boxed{ab-qr=N}
\]
with

\[
a\asymp A:=Q/K,\qquad
b\asymp B:=QK,\qquad
q\asymp Q,\qquad |r|\ll Q.
\]

For nonzero r, put

\[
e=(a,r),\qquad a=e a_0,\qquad r=e r_0,\qquad(a_0,r_0)=1.
\]

The determinant congruence is

\[
q r\equiv -N\pmod a.
\]
Hence solvability is equivalent to

\[
\boxed{e\mid N}.
\]

After division by e,

\[
q r_0\equiv -N/e\pmod{a_0},
\]
so q lies in exactly one residue class modulo

\[
\boxed{a/e}.
\]

Therefore the q-box contains

\[
\boxed{
\frac{Q}{a/e}+O(1)
=\frac{Qe}{a}+O(1)
\asymp eK+O(1)
}
\]
possible lifts before the b-window and other physical selectors are imposed.

On a dyadic block `|r|\asymp R`, summing the exact gcd layers gives

\[
\begin{aligned}
\#\mathcal D_R
&\ll
\sum_{e\mid N}
\frac{A}{e}\frac{R}{e}(1+eK)\\
&\ll QRN^{o(1)}.
\end{aligned}
\]

The compressed `a,b` coefficients have only divisor/polylogarithmic multiplicities, and G514's determinant packet carries the outer physical factor H. Thus

\[
\boxed{
\mathfrak D_R(N)\ll HQRN^{o(1)}.
}
\tag{1}
\]

Relative to the raw critical scale `Q^2H`, the exact trivial ratio is

\[
\boxed{R/Q}.
\]

Consequently, for every fixed `delta>0`,

\[
R\le QK^{-\delta}
\Longrightarrow
\mathfrak D_R(N)\ll Q^2H K^{-\delta}N^{o(1)}.
\tag{2}
\]

In particular,

\[
\boxed{
|r|\le Q/K
\Longrightarrow
\mathfrak D(N)\ll Q^2H K^{-1}N^{o(1)}.
}
\tag{3}
\]

This deletion is purely arithmetic counting; no Möbius cancellation or spectral theorem is used.

---

## 2. Zero quotient and endpoint/gcd guardrails

If `r=0`, then

\[
ab=N.
\]
There are only `N^{o(1)}` possible physical `(a,b)` pairs and `O(Q)` q-values, so

\[
\boxed{
\mathfrak D_{r=0}(N)\ll HQN^{o(1)}
=Q^2H Q^{-1}N^{o(1)}.
}
\tag{4}
\]

The low-R proof already includes every nontrivial `(a,r)=e` layer and the exact fixed-target condition `e|N`. The q-lift count was taken over **all integers q**, so squarefree, primitive, coprime, prime-factor and endpoint restrictions only reduce the family. The `+O(1)` in the lift count pays dyadic interval endpoints.

Thus no gcd, nonprimitive, sign, or endpoint cell invalidates (1)–(3).

---

## 3. Exact affine form of the survivor

On the primitive gcd layer `(a,r)=1`, choose one solution `(q_0,b_0)`. Then every integer solution is

\[
\boxed{
q=q_0+ja,\qquad b=b_0+jr,\qquad j\in\mathbb Z.
}
\tag{5}
\]

The q-window has length Q and step `a\asymp Q/K`, so it permits

\[
\boxed{|J|\asymp Q/a\asymp K}.
\tag{6}
\]

The b-window allows

\[
B/R=QK/R\ge K
\]
for every `R<=Q`, so the q-box is the binding constraint. The actual affine chain length is therefore K throughout the determinant range.

The hard high-R packet contains literal correlations of the form

\[
\boxed{
\sum_{j\sim K}
\mu(q_0+ja)\,\beta(b_0+jr).
}
\tag{7}
\]

This is the correct short signed mixing object after the low-R count has been removed.

---

## 4. Literal source-legal Bettin–Chandee map

The compressed variable `a=ell t_2` is **not** a legal smooth Bettin–Chandee slot because it carries a prime factor. Undo it.

The M1 identities give

\[
\ell\asymp Q/H,\qquad
t_2\asymp H/K,\qquad
b=pt_1\asymp QK.
\]

Set

\[
\boxed{u:=t_2pt_1\asymp QH.}
\tag{8}
\]

The determinant becomes

\[
\boxed{\ell u-rq=N.}
\tag{9}
\]

The long coefficient remains the actual three-factor convolution

\[
\boxed{
\gamma_u^{(K)}
=\sum_{t_2pt_1=u}
\gamma_{t_2}\lambda_p\delta_{t_1},
}
\tag{10}
\]
with

\[
\boxed{
\|\gamma^{(K)}\|_2\ll(QH)^{1/2}N^{o(1)}.
}
\tag{11}
\]

For `r>0`, Corollary c1 is applied with

\[
M_1=Q/H,\qquad M_2=R,\qquad
N_1=Q,\qquad N_2=QH,\qquad \Delta=N,
\]
where the two smooth slots are `(ell,r)` and the arbitrary coefficient slots are

\[
\alpha_q=\mu(q),\qquad
\beta_u=\gamma_u^{(K)}.
\]

For `r<0`, write `r=-s` and use the swapped determinant

\[
sq-\ell u=-N,
\]
so the smooth slots are still exactly `(s,ell)` and the arbitrary slots `(u,q)`. Thus both signs are literal c1 instances without placing arithmetic prime/Möbius weights in a smooth source slot.

The coefficient norms are

\[
\boxed{
\|\alpha\|_2\ll Q^{1/2},\qquad
\|\beta\|_2\ll(QH)^{1/2}N^{o(1)}.
}
\tag{12}
\]

---

## 5. Bettin–Chandee aspect and exact failure

Corollary c1 uses

\[
\mathcal R_{BC}
=
\frac{M_1N_2}{M_2N_1}
+
\frac{M_2N_1}{M_1N_2}.
\]

Here

\[
M_1N_2=(Q/H)(QH)=Q^2,\qquad
M_2N_1=RQ,
\]
so

\[
\boxed{
\mathcal R_{BC}=Q/R+R/Q.
}
\tag{13}
\]

The primary source gives error

\[
E_{BC}\ll
(\eta\mathcal R_{BC})^{3/2}
\|\alpha\|\|\beta\|
(N_1N_2)^{7/20}
(N_1+N_2)^{1/4+\varepsilon}
(M_1M_2)^\varepsilon.
\]

The inherited smoothness parameter satisfies `eta=N^{o(1)}`. Inserting (12) and the determinant lengths gives, before the physical H factor,

\[
\boxed{
E_{BC}(R)\ll
Q^{39/20}H^{11/10}
\left(Q/R+R/Q\right)^{3/2}N^{o(1)}.
}
\tag{14}
\]

Restoring the complete physical H factor,

\[
\boxed{
E_{BC}^{phys}(R)\ll
Q^{39/20}H^{21/10}
\left(Q/R+R/Q\right)^{3/2}N^{o(1)}.
}
\tag{15}
\]

Relative to critical `Q^2H`,

\[
\boxed{
\frac{E_{BC}^{phys}(R)}{Q^2H}
\ll
Q^{-1/20}H^{11/10}
\left(Q/R+R/Q\right)^{3/2}N^{o(1)}.
}
\tag{16}
\]

The aspect factor is minimized at `R\asymp Q`. Write

\[
H=Q^\upsilon,\qquad \frac17<\upsilon<\frac16
\]
for strict M1. Then the best BC excess exponent is

\[
\boxed{
\Delta_{BC}(\upsilon)
=-\frac1{20}+\frac{11}{10}\upsilon
=\frac{22\upsilon-1}{20}.
}
\tag{17}
\]

Hence

\[
\boxed{
\frac3{28}<\Delta_{BC}<\frac2{15}.
}
\tag{18}
\]

So even at its optimal quotient aspect, Corollary c1 is larger than the **critical** target by a fixed positive Q-power everywhere in M1. For smaller R it becomes still worse through `(Q/R)^{3/2}`.

Therefore

\[
\boxed{\text{Bettin--Chandee c1 has no nonempty strict M1 cell.}}
\tag{19}
\]

This no-go is independent of any treatment of the c1 main term: the printed error alone is already too large.

---

## 6. Principal/main term ledger

Corollary c1 contains the genuine main term

\[
\sum_{(n_1,n_2)|\Delta}
\frac{(n_1,n_2)}{n_1n_2}
\alpha_{n_1}\beta_{n_2}
\int
f\!\left(\frac{x+\Delta}{n_2}\right)
 g\!\left(\frac{x}{n_1}\right)dx.
\]

G548 does **not** discard it.

On the primitive `(q,u)=1` physical face it retains the exact Möbius coefficient `mu(q)`. Even without using any Möbius cancellation, support gives the physical absolute envelope

\[
\boxed{
MT_{BC}^{phys}(R)\ll HQRN^{o(1)}.
}
\tag{20}
\]

Thus the main term is automatically harmless on the low-R region already deleted by (3), while near `R\asymp Q` it may be critical and would require separate signed treatment if a future error theorem were strong enough.

Any joint `(q,u)` gcd layer is a fixed-target divisor layer because the determinant forces a common divisor to divide N. Rescaling by that divisor only shortens the two arbitrary BC sequence lengths; the primitive layer is the hostile power case.

---

## 7. Blind comparison with G533 / Route234

The blind provisional was frozen before any G533/Route234 read at

`512C82DB81E5C06156F44617122652FA6F13C8C98471EB60F727B627E97A9A12`.

After unblinding, the independent G548 conclusions agree with G533/Route234 on every substantive point:

- forced target gcd `e|N`;
- q-lift modulus `a/e` and `O(Ke)` lift count;
- `HQR` dyadic physical mass;
- full `K^{-1}` deletion through `Q/K`;
- `r=0` deletion;
- length-K affine chain;
- pre-compression determinant `ell u-rq=N`;
- true three-prime coefficient norm;
- BC aspect `Q/R+R/Q`;
- restored error ratio `Q^{-1/20}H^{11/10}` at best aspect;
- M1 excess interval `(3/28,2/15)`;
- exact survivor `Q/K<|r|<<Q`;
- necessity of factorization-sensitive signed K-mixing.

No repair is required.

Accordingly G548 independently discharges Route234's G533 promotion gate.

### Parent-safe promotion recommendation

Promote the G533 low-quotient determinant deletion / literal Bettin–Chandee no-go from one-child candidate to

\[
\boxed{\textbf{HOSTILE-CERTIFIED PARTIAL REDUCTION}.}
\]

This promotion does **not** close M1.

---

## 8. Exact surviving range and sharp theorem target

After the certified elementary deletion, the determinant quotient may be restricted to

\[
\boxed{Q/K<|r|\ll Q.}
\tag{21}
\]

The sharp factorization-sensitive theorem target is

\[
\boxed{
H\sum_{\substack{
\ell u-rq=N,\\
\ell\sim Q/H,\ q\sim Q,\ |r|\sim R,\ u\sim QH}}
 f(\ell)g(r)\mu(q)\gamma_u^{(K)}
\ll Q^2H K^{-\eta}N^{o(1)}
}
\tag{22}
\]
for some fixed `eta>0`, uniformly on the surviving R-blocks, fixed adversarial N, and all inherited selectors, where

\[
t_2\sim H/K,\qquad pt_1\sim QK
\]
inside `gamma_u^(K)` must remain visible.

Equivalently, on `(a,r)=1`, a near-random mean-square for the affine packet

\[
\sum_{j\sim K}
\mu(q_0+ja)\beta(b_0+jr)
\]
would supply the desired K-saving.

Any determinant theorem that only sees an arbitrary L2 sequence `gamma_u` erases K and cannot exploit the surviving geometry.

---

## 9. Validation / protocol status

- `outputs/G548/CHECKER.ps1` passed 936 finite gcd/lift/affine instances;
- the BC endpoint gaps `3/28` and `2/15` were independently checked in PowerShell;
- the blind `PROVISIONAL.md` remained unchanged after unblinding;
- only `outputs/G548/` was written;
- no Lean/lake was run;
- no push was performed;
- after reading the task, no Git, Python, or Python LWS CLI command was invoked.

The one pre-task Python LWS bind attempt failed with `unknown child dispatch` before the task prohibition was known; no binding occurred. Per the task's infrastructure instruction, durable registry completion is recorded as **deferred** rather than forcing the broken Python LWS path.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
