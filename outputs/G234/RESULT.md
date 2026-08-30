# G234 RESULT — joint ordinary+centered boundary coupling still closes back to the Route107 obstruction

Date: 2026-08-30  
Durable child: `goldbach-g234-260830`  
Logical session: `s_142d3f36f068df56d27edd87`

## Verdict

**`proved structural obstruction / partial one-sided localization / no Goldbach closure`.**

The requested attack was carried out on the full asymmetric strict-high packet
\[
H_R(N)=\sum_{x+y=N}Q_R(x)\Bigl(Q_R(y)+\mathfrak S(N)\mu(y)1_{y>R}\Bigr)
\tag{G234.1}
\]
without first splitting it into the ordinary Goldbach error and the centered `C_mu` term.

There are two complementary conclusions.

1. **A completely joint short-divisor completion is exact, but it returns the original coupled Route085/100 scalar.** If
   \[
   G_N(1)=\mathfrak S(N),\qquad G_N(d)=\log d\ (d>1),
   \]
   and
   \[
   A_R:=\mu_{\le R}*\log,\qquad B_R:=\mu_{\le R}*G_N,
   \]
   then
   \[
   Q_R=\Lambda-A_R,
   \qquad
   Q_R^G:=Q_R+\mathfrak S\mu\,1_{>R}
   =\Lambda+\mathfrak S\mu-B_R.
   \]
   Hence, keeping ordinary and centered pieces coupled throughout,
   \[
   \boxed{
   H_R
   =T_N-(\Lambda\oplus B_R)-\bigl(A_R\oplus(\Lambda+\mathfrak S\mu)\bigr)
     +(A_R\oplus B_R),
   }
   \tag{G234.2}
   \]
   where
   \[
   T_N:=\Lambda\oplus(\Lambda+\mathfrak S\mu).
   \]
   The three subtracted/added terms are exactly Route100's low-`c`, low-`a`, and low-low packets **with the centered atom still included**. Route100 therefore gives
   \[
   \boxed{
   H_R(N)=T_N-\mathfrak S(N)N+O_A(N\log^{-A}N).
   }
   \tag{G234.3}
   \]
   This is the joint, unsplit version of the Route107 consistency theorem. Full completion does not create a new easier scalar.

2. **Before full completion, the centered top atom cannot in general be cancelled by the ordinary cutoff-crossing residual.** There is an explicit nonboundary class on which the ordinary coefficient is identically zero while the centered signed atom survives. This leaves a Route109-type fixed-`N` signed correlation with no ordinary partner. Generic Fourier cancellation plus Cauchy loses a factor `N^{1/2}` and is far above the Route100 counterexample threshold `e^gamma N/log N`.

Thus G234 does not obtain an `o(N/log N)` lower bound on the full dangerous union. It gives an exact reason why the most natural ordinary+centered boundary couplings either leave a centered-only signed class or, once completed far enough to remove it, reconstruct the Route107 obstruction.

Goldbach remains **OPEN**.

---

## 1. Joint high coefficient: do not split the centered atom first

Write
\[
R=\exp((\log\log(3N))^3),
\qquad \mathfrak S=\mathfrak S(N).
\]
Define
\[
Q_R^G(n):=(\mu_{>R}*G_N)(n).
\tag{G234.4}
\]
Because the only exceptional value of `G_N` is at `1`,
\[
\boxed{
Q_R^G(n)=Q_R(n)+\mathfrak S\mu(n)1_{n>R}.
}
\tag{G234.5}
\]
Thus the packet in the task is simply
\[
\boxed{H_R=Q_R\oplus Q_R^G.}
\tag{G234.6}
\]
This is the correct coordinate for a genuinely joint attack.

Now use the exact total convolutions
\[
\mu*\log=\Lambda,
\qquad
\mu*G_N=\Lambda+\mathfrak S\mu.
\tag{G234.7}
\]
For the low-divisor pieces define
\[
A_R:=\mu_{\le R}*\log,
\qquad
B_R:=\mu_{\le R}*G_N.
\tag{G234.8}
\]
Then
\[
Q_R=\Lambda-A_R,
\qquad
Q_R^G=\Lambda+\mathfrak S\mu-B_R.
\tag{G234.9}
\]
Note also the exact coefficient identity
\[
B_R(n)=A_R(n)+\mathfrak S\mu(n)1_{n\le R};
\tag{G234.10}
\]
the centered atom belongs to the low packet only when the whole integer itself is `<=R`.

Expanding (G234.6) gives (G234.2) directly, without ever forming separate completed ordinary and centered scalars.

---

## 2. The three joint low packets are exactly Route100 packets

Each term in (G234.2) has a direct physical interpretation.

### Low second Möbius divisor
\[
(\Lambda\oplus B_R)(N)
=\sum_{c\le R}\mu(c)\sum_{d<N/c}G_N(d)\Lambda(N-cd),
\tag{G234.11}
\]
which is precisely Route100's low-`c` packet. Hence
\[
\Lambda\oplus B_R
=\mathfrak S N+O_A(NL^{-A}).
\tag{G234.12}
\]

### Low first Möbius divisor
\[
\bigl(A_R\oplus(\Lambda+\mathfrak S\mu)\bigr)(N)
=\sum_{a\le R}\mu(a)\sum_{b<N/a}\log b
 \bigl(\Lambda(N-ab)+\mathfrak S\mu(N-ab)\bigr),
\tag{G234.13}
\]
which is Route100's low-`a` packet. Therefore
\[
A_R\oplus(\Lambda+\mathfrak S\mu)
=\mathfrak S N+O_A(NL^{-A}).
\tag{G234.14}
\]

### Low-low overlap
\[
(A_R\oplus B_R)(N)
=\sum_{a,c\le R}\mu(a)\mu(c)
 \sum_{ab+cd=N}\log b\,G_N(d),
\tag{G234.15}
\]
which is the Route100 low-low overlap, including the centered `d=1` face. Hence
\[
A_R\oplus B_R
=\mathfrak S N+O_A(NL^{-A}).
\tag{G234.16}
\]

Substitution proves (G234.3):
\[
\boxed{H_R=T_N-\mathfrak S N+O_A(NL^{-A}).}
\]
This is not obtained by separately identifying `r_Lambda-SN` and `S C_mu`; it is a direct joint completion of the full `G_N` coefficient.

Therefore **any strategy that sums the short-divisor faces completely enough to use the Route100 low-boundary estimates has already returned to the original coupled obstruction**.

---

## 3. One-toggle coupling: the centered atom is a top-vertex defect

Let `y>R` be squarefree, fix a prime `p|y`, and put
\[
h=y/p.
\]
Route106's one-toggle identity for `Q_R` gives
\[
Q_R(y)=
-\sum_{\substack{m\mid h\\m\le R<pm}}
 \mu(m)\log\frac{y}{pm}
+(\log p)\sum_{\substack{m\mid h\\m>R}}\mu(m).
\]
Since `mu(y)=-mu(h)`, the **joint** coefficient is exactly
\[
\boxed{
Q_R^G(y)=
-\sum_{\substack{m\mid h\\m\le R<pm}}
 \mu(m)\log\frac{y}{pm}
+(\log p)\sum_{\substack{m\mid h\\m>R}}\mu(m)
-\mathfrak S\mu(h).
}
\tag{G234.17}
\]

This formula explains precisely what ordinary+centered coupling can and cannot do.

### If `h>R`
The top divisor `m=h` is present in the ordinary residual tail. Its coefficient is changed from
\[
(\log p)\mu(h)
\]
to
\[
(\log p-\mathfrak S)\mu(h).
\tag{G234.18}
\]
For a genuine giant prime `p>R`, Route100's bound `mathfrak S<<loglog N` gives
\[
\frac{\mathfrak S}{\log p}
\ll \frac{\log\log N}{(\log\log N)^3}
\ll (\log\log N)^{-2}.
\tag{G234.19}
\]
So before the second toggle the centered atom is a relatively small perturbation of this one top residual.

But this does **not** yield a lower bound: the entire constant `log p` residual is exactly what the second toggle cancels against the rest of the Boolean face. Treating the top term by absolute value before that cancellation repeats the G226 failure mode.

### If `h<=R`
The residual tail is empty. The first crossing sum contains the top crossing `m=h`, but its logarithmic weight is
\[
\log\frac{y}{ph}=\log 1=0.
\]
Thus the centered atom has **no same-face ordinary partner at all**:
\[
Q_R^G(y)=Q_R(y)-\mathfrak S\mu(h),
\qquad
\text{top ordinary crossing weight}=0.
\tag{G234.20}
\]
This rules out any uniform argument that tries to absorb the centered atom into the one-toggle/two-toggle logarithmic boundary by pointwise domination.

Applying the second toggle to (G234.17) boundaryizes the ordinary residual exactly as in Route106, but the `mathfrak S mu(y)` top-corner defect remains. If one modifies the toggle so that the defect is included in the cube, it is merely redistributed to new face deltas; summing those faces back restores the same atom.

---

## 4. A centered-only class where the ordinary coefficient is exactly zero

Route108 gives the sharp nonboundary formula. Suppose
\[
s_R(y):=\prod_{\substack{p\mid y\\p\le R}}p\le R
\]
and `y` is squarefree. If `s_R(y)` contains at least two distinct primes, then
\[
\boxed{Q_R(y)=0.}
\tag{G234.21}
\]
Therefore on the signed class
\[
\mathcal Z_R:=
\{y>R:\mu(y)\ne0,\ s_R(y)\le R,\ \omega(s_R(y))\ge2\}
\tag{G234.22}
\]
one has the exact identity
\[
\boxed{Q_R^G(y)=\mathfrak S\mu(y).}
\tag{G234.23}
\]

This is a direct obstruction to local ordinary+centered cancellation: on `Z_R` there is literally no ordinary second-side coefficient to pair with the centered atom.

The class is arithmetically nontrivial. For example, asymptotically take fixed small radical `6`, choose large primes `p,q,r` on a common growing scale with `p,q,r>R(N)`, and set
\[
y=6pq,\qquad x=2r,\qquad N=x+y.
\]
For sufficiently large scale, `N` is even, `s_R(y)=6`, `mu(y)=+1`, and
\[
Q_R(y)=0,\qquad Q_R(x)=-\log2.
\]
The individual full-packet term is then
\[
-\mathfrak S(N)\log2<0.
\tag{G234.24}
\]
This is **not** a claim that these terms dominate the complete convolution; it proves only that exact same-pair ordinary cancellation cannot eliminate the centered danger.

---

## 5. Keep Route109 signed: a structural subclass inherits the same Fourier cancellation

The task forbids replacing the Route109 sequence by its positive-parity subset. The centered-only class can be kept signed.

Define
\[
\nu_R^{(2)}(n)
:=\mu(n)1_{s_R(n)\le R}1_{\omega(s_R(n))\ge2}.
\tag{G234.25}
\]
Let
\[
b_R^{(2)}(s):=\mu(s)1_{s\le R}1_{\omega(s)\ge2},
\qquad
a_R(u):=\mu(u)1_{P^-(u)>R}.
\]
The same unique-small-radical argument as Route109 gives coefficientwise
\[
\boxed{\nu_R^{(2)}=b_R^{(2)}*a_R.}
\tag{G234.26}
\]
No parity projection has been made; the full Möbius sign is retained.

Consequently, on a macroscopic interval `X~N`, Route109/G153 gives
\[
\sup_\theta
\left|\sum_{n\le X}\nu_R^{(2)}(n)e(n\theta)\right|
\ll_B \frac{X}{L^B}
 \sum_{s\le R}\frac{|\mu(s)|}{s}
\ll_B \frac{X\log R}{L^B}.
\tag{G234.27}
\]
Since `log R=(loglog N)^3`, one spare logarithm gives arbitrary fixed log-saving:
\[
\boxed{
\sup_\theta|S_{\nu_R^{(2)}}(\theta)|
\ll_A X L^{-A}.
}
\tag{G234.28}
\]
Thus the obstruction is **not** a catastrophic `R`- or `R^2`-cardinality loss. The signed structural selector aggregates for only `O(log R)` reciprocal cost.

---

## 6. Why the signed Fourier saving is still far above the Goldbach threshold after Cauchy

Restrict the first side also to Route108 nonboundary support and set
\[
F_R(x):=Q_R(x)1_{s_R(x)\le R}.
\]
Route108's explicit trichotomy gives pointwise
\[
|F_R(x)|\le\log N.
\tag{G234.29}
\]
Hence Parseval gives
\[
\|S_{F_R}\|_2\le N^{1/2}\log N.
\tag{G234.30}
\]
The centered-only nonboundary subpacket is
\[
\mathcal Z_R^{\rm nb}(N)
:=\mathfrak S
\sum_{x+y=N}F_R(x)\nu_R^{(2)}(y).
\tag{G234.31}
\]
Using only (G234.28) and Cauchy/Parseval,
\[
\begin{aligned}
|\mathcal Z_R^{\rm nb}(N)|
&\le \mathfrak S\,
 \sup_\theta|S_{\nu_R^{(2)}}(\theta)|
 \int_0^1|S_{F_R}(\theta)|\,d\theta\\
&\ll_A \mathfrak S\,N^{3/2}L^{1-A}.
\end{aligned}
\tag{G234.32}
\]
For every **fixed** `A`, this is asymptotically much larger than
\[
N/L.
\]
Indeed the ratio contains
\[
N^{1/2}L^{2-A},
\]
which tends to infinity for every fixed `A`.

Therefore Route109's excellent one-variable pseudorandomness does not, by itself, approach the Route100 counterexample scale. The aggregation loss in the small-radical variable is only logarithmic; the fatal loss is the `N^{1/2}` created when the fixed-target convolution is decoupled by Cauchy.

This quantitatively reproduces the G226 warning in the present signed centered setting.

---

## 7. Comparison with the Route100 counterexample constant

Route100 records that every sufficiently large Goldbach counterexample would force
\[
\boxed{
H_R(N)\le-(e^\gamma-o(1))\frac{N}{\log N}.
}
\tag{G234.33}
\]
A successful one-sided closure would therefore need a lower bound exceeding this negative constant, for example
\[
H_R(N)\ge-(e^\gamma-\delta)\frac N{\log N}
\]
for some fixed `delta>0`, or the stronger `o(N/log N)` estimate.

The G234 accounting gives:

- **joint complete low-boundary errors:** `O_A(NL^{-A})`, safely below the target scale, but they leave the exact unresolved scalar `T_N-SN`;
- **small-radical signed aggregation:** only `log R=(loglog N)^3`, harmless by itself;
- **generic Fourier+Cauchy on the surviving signed centered-only class:** `N^{3/2}` up to logarithms, far too large;
- **giant-prime top residual:** centered perturbation is relatively `O((loglog N)^{-2})` when a top ordinary residual exists, but there is a complementary `h<=R` class where the ordinary top weight is exactly zero, and in the `h>R` class the ordinary residual is itself cancelled by the second toggle.

Thus no certified estimate produced here improves the full dangerous packet to `o(N/log N)` or below the `e^gamma` counterexample constant.

---

## 8. The exact dichotomy exposed by G234

The constructive joint attack reaches a sharp no-free-lunch dichotomy.

### Stay before completion
Then Route108 lets one discard nonboundary/nonboundary ordinary terms, and Route106 moves ordinary negative support to cutoff crossings. But the centered coefficient contains the signed class `Z_R` where
\[
Q_R(y)=0,\qquad Q_R^G(y)=\mathfrak S\mu(y).
\]
The correct whole signed selector has strong one-variable Fourier cancellation, yet the fixed-`N` correlation remains beyond that input.

### Complete enough to smooth the short divisor
Then the three joint low packets become Route100 low-boundary packets and one obtains exactly
\[
H_R=T_N-\mathfrak S N+O_A(NL^{-A}),
\]
which is the original coupled Route085/100 obstruction. Splitting `T_N` afterward yields Route107, but the obstruction has already returned **before** any such split.

So the ordinary and centered pieces can certainly be coupled algebraically. What is missing is a genuinely new fixed-target theorem that exploits the signed boundary interaction **without either Cauchy-decoupling it or completing it all the way back to `T_N`**.

---

## 9. Finite diagnostic

`outputs/G234/check_joint_packet.py` independently checked:

- `Q_R^G=Q_R+S mu 1_{>R}`;
- `Q_R=Lambda-A_R` and `Q_R^G=Lambda+S mu-B_R`;
- the unsplit joint completion identity (G234.2);
- the one-toggle joint formula (G234.17);
- the centered-only class (G234.21)--(G234.23).

Diagnostic range/result:

- joint additive-completion cases: **2442 PASS**;
- one-toggle joint cases: **1839 PASS**;
- zero-ordinary centered-only class hits: **69 PASS**;
- mismatches: **0**.

These computations are diagnostic only; the displayed convolution/toggle arguments are the proofs.

---

## 10. Final classification

- Full second coefficient `Q_R^G=mu_{>R}*G_N`: **EXACT**.
- Joint unsplit low-boundary inclusion-exclusion (G234.2): **EXACT**.
- Joint completion `H_R=T_N-S(N)N+O_A(NL^{-A})`: **PROVED from Route100**.
- A full ordinary+centered completion yields a new easier scalar: **FALSE**.
- One-toggle centered atom changes the top ordinary residual `log p` to `log p-S` when `y/p>R`: **EXACT**.
- For giant `p>R`, this is a relative `O((loglog N)^-2)` perturbation before second-toggle cancellation: **PROVED**, but not a lower bound.
- When `y/p<=R`, the same-face ordinary top crossing has weight `log 1=0`, so the centered atom has no pointwise ordinary partner: **EXACT**.
- Complete-small-radical signed class `Z_R` has `Q_R=0` and `Q_R^G=S mu`: **EXACT**.
- Signed structural selector `nu_R^(2)` inherits Route109 Fourier cancellation with only reciprocal `log R` aggregation: **PROVED from Route109/G153**.
- Fourier cancellation plus Cauchy controls the fixed-`N` centered-only convolution at `N/log N` scale: **NO; polynomial `N^{1/2}` loss remains**.
- A lower bound beating the Route100 `e^gamma N/log N` counterexample threshold: **NOT PROVED**.
- Goldbach conjecture: **OPEN**.

## Bottom line

G234 finds no hidden ordinary+centered cancellation capable of closing the strict-high packet. The most important new exact observation is that the centered top atom is a **degree-zero top-vertex defect** of the divisor cube: the degree-one logarithmic weight vanishes at the identical `d=1` face, and there is a large structural signed class where `Q_R(y)` vanishes identically while `S mu(y)` survives. Keeping that class signed preserves Route109's logarithmic aggregation gain but still leaves a fixed-target correlation beyond one-variable Fourier methods. If one instead completes the short-divisor faces far enough to exploit the known low-boundary theorems, the full ordinary+centered packet returns directly to `T_N-SN`, i.e. the Route107 obstruction in coupled form.
