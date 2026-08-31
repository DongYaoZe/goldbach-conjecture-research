# G650 BLIND PROVISIONAL — exact proportional Gram and PSD no-go

Date: 2026-08-31
Durable child: `goldbach-g650-260831`
Logical session: `s_4887ce058c21d3b5e49f4098`

## Blindness fence

This provisional was derived before reading `outputs/G645`, Route306, Route310, or any synthesis derived from them. Inputs used were only the project protocol plus hostile-certified Routes253/291/301 and their non-forbidden evidence chain.

Goldbach remains OPEN.

## Provisional verdict

**PASS-CANDIDATE / exact structural reconstruction.**

The complete U1 equality `k=0` proportional object is exactly a positive Gram indexed by the rational physical slope

\[
\vartheta(x):=\frac{h}{rp}\in\mathbf Q^\times,
\]

where one physical tuple `x` contains the signed material frequency `h`, residual `r`, giant prime `p`, all one-count labels, fixed prescribed-window labels, and every inherited smooth/localizer/gcd weight. If the complete complex physical coefficient on that tuple is denoted `a_n(x)`, with every surviving Möbius/kappa/root-number/one-count sign retained inside `a_n`, then for one hard prime `n\asymp P` the exact zero-shift term is

\[
\boxed{
\mathcal G_{n,0}
=\sum_{x,y:\,\vartheta(x)=\vartheta(y)}a_n(x)\overline{a_n(y)}
=\sum_{\theta\in\mathbf Q^\times}
\left|\sum_{x:\,\vartheta(x)=\theta}a_n(x)\right|^2.
}
\tag{P650.1}
\]

Any outer nonnegative hard-prime/localizer weights preserve this as a sum of nonnegative fibre squares.

The Route253 parameterization is the same statement in reduced pair coordinates. If two legal tuples lie in one slope fibre, exact equality gives

\[
h_1r_2p_2=h_2r_1p_1.
\]

The equality size margin forces `p_1=p_2=p`, after which, writing `d=(|h_1|,|h_2|)`,

\[
h_1=\sigma ad,\quad h_2=\sigma bd,\quad (a,b)=1,
\]

one gets

\[
r_1=as,\qquad r_2=bs.
\]

Thus the common rational slope on that pair is

\[
\boxed{
\vartheta=\frac{\sigma d}{sp}.
}
\tag{P650.2}
\]

All one-count and prescribed-window information remains inside the fibre amplitude in (P650.1); no representation count is discarded or recompressed.

On squarefree residual support,

\[
\mu(r_1)\mu(r_2)=\mu(a)\mu(b),
\]

so the common-cofactor `s` sign is already squared away inside the Gram. There is no legal post-positivity reuse of `\mu(s)`.

## Exact PSD kernel no-go

Let `\Omega` be the physical tuple index set and let `K=(K_{xy})_{x,y\in\Omega}` be any positive-semidefinite Hermitian kernel introduced before the final Cauchy/positive norm. Suppose it is required to **kill every proportional pair entry**, i.e.

\[
K_{xy}=0\qquad\text{whenever}\qquad \vartheta(x)=\vartheta(y).
\tag{P650.3}
\]

Since `x=y` is always a proportional pair, (P650.3) gives

\[
K_{xx}=0\qquad\forall x.
\]

Positive semidefiniteness implies the matrix Cauchy--Schwarz inequality

\[
|K_{xy}|^2\le K_{xx}K_{yy}=0.
\]

Hence

\[
\boxed{K\equiv0.}
\tag{P650.4}
\]

Therefore there is **no nontrivial PSD kernel/projector whose pair kernel vanishes on every ratio diagonal while retaining any off-ratio information**.

Equivalent block form: decompose

\[
\ell^2(\Omega)=\bigoplus_{\theta}\mathcal H_\theta,
\qquad
\mathcal H_\theta:=\ell^2\{x:\vartheta(x)=\theta\}.
\]

If a PSD operator has zero diagonal block on every `\mathcal H_\theta`, then operator Cauchy--Schwarz forces every off-block to vanish as well. So an all-positive pre-Cauchy separator cannot delete all proportional blocks and keep nonzero-shift cross-fibre information.

### Important scope distinction

There are nonzero PSD orthogonal projections that kill a chosen **one-dimensional fibre-sum vector** inside each `\mathcal H_\theta`, for example projection onto the orthogonal complement of the all-ones vector. That does **not** contradict (P650.4): such a projector has nonzero diagonal entries and does not vanish on every proportional pair. It changes the quadratic form by introducing signed within-fibre compensation. It is usable only if an independent exact physical identity proves that the target quantity is represented by that projected form. Positivity alone cannot justify replacing the original Gram by it.

Thus any legal full proportional compensation must be an explicit subtraction/indefinite identity, a quotient/centering identity proved before positivity, or another transform whose error and operator norm are audited. It cannot arise merely by inserting a nontrivial PSD pair filter that is zero on the ratio diagonal.

## All-positive prescribed-window threshold with no zero compensation

Route291 gives, for exactly `J` primes in fixed prescribed positive-power windows, the proportional `D`-face raw support

\[
Q_0P\,L^{-1-J-|D|+o(1)},
\qquad L=\log N,
\]

when the changed-window product is within the `H` ratio scale. If **no zero-shift compensation at all** is allowed, the largest positive `k=0` contribution is the literal diagonal `D=\varnothing`:

\[
\boxed{
\mathcal E^{(0),+}_{J,\mathrm{raw}}
\ll Q_0P L^{-J-1+o(1)}.
}
\tag{P650.5}
\]

This dominates the nonzero-shift raw energy `Q_0P L^{-2J-2+o(1)}` for every `J\ge1`.

Using the hostile-certified conservative complete-central equality restoration budget

\[
B_{eq}=6,
\]

the all-positive zero-shift bound restores to

\[
\mathcal E^{(0),+}_{J}
\ll Q_0P L^{5-J+o(1)}.
\tag{P650.6}
\]

The physical square-root identity

\[
\frac{Q_0}{\sqrt H}(Q_0P)^{1/2}=N
\]

then gives

\[
\boxed{
|\mathcal U^{(0),+}_J|
\ll N L^{(5-J)/2+o(1)}.
}
\tag{P650.7}
\]

To obtain `o(N/L)` one needs

\[
\frac{5-J}{2}<-1,
\]

i.e.

\[
\boxed{J>7.}
\tag{P650.8}
\]

Hence the smallest all-positive prescribed-window threshold with **no zero compensation** is

\[
\boxed{J_{\min}^{\mathrm{no\ zero\ compensation}}=8.}
\tag{P650.9}
\]

`J=7` is exactly the `N/L` boundary and cannot be promoted to little-oh. This is distinct from Route301's conditional `J=4` threshold with exact full proportional centering and `J=7` threshold after legal literal-diagonal compensation.

## Provisional classification

- exact rational-slope Gram (P650.1): **proved algebraic identity from hostile-certified incidence**;
- Route253 proportional parameterization / slope (P650.2): **proved from equality size geometry**;
- common `s` Möbius sign survives after positivity: **false; it squares out**;
- nontrivial PSD pair kernel vanishing on every ratio diagonal: **impossible, proved by PSD Cauchy--Schwarz**;
- fibre-internal orthogonal centering projection exists abstractly: **yes, but it is not a positive pairwise deletion of the original Gram and needs an independent physical identity**;
- all-positive no-zero-compensation prescribed-window threshold under `B_eq=6`: **`J_min=8`, with `J=7` boundary**;
- whole U1 equality: **OPEN**;
- Goldbach: **OPEN**.
