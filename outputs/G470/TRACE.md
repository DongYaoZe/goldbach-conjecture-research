# G470 TRACE — near-critical two-parameter Vaughan tradeoff

Date: 2026-08-30  
Durable child: `goldbach-g470-260830`  
Logical session: `s_52011a2d96727fa38bf50e69`

## 0. Task / protocol fence

Task: explore two-parameter Vaughan cutoffs
\[
U=P^u,\qquad V=P^v,\qquad u+v\le 1,
\]
particularly the near-critical regime `u+v≈1`, on the residual-free U1 post-`9/16` packet
\[
Q=N^{1/2},\qquad P=N^\beta,\qquad 9/16<\beta<7/12.
\]
Optimize all four Vaughan pieces using Irving/Baker/Fouvry--Shparlinski and exact Route125 restoration. Ask whether the surviving high-high cofactor
\[
k=P^{1-u-v}
\]
can avoid the `P^(1/3)^3` obstruction and realize the G442 balance window approaching `theta=3/7`.

Read:
- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G470.md`;
- Route125, Route188, Route200, Route202, Route203;
- G440, G442, G451.

No Lean/lake. No push. Only `outputs/G470` is written.

## 1. Primary sources independently inspected

### Helfgott / literal two-parameter Vaughan identity

Primary source copy already cached in G451:
`outputs/G451/sources/helfgott_1501.05438.eprint`, SHA-256
`5825df09c5759d6abe7d4226350c10c5f22c7c105cd2f684c307927e2e81f26d`.

Exact extracted source file:
`outputs/G451/sources/helfgott/intromin.tex`, SHA-256
`373958cef6724ec3244e09fd30d358f716ef648f6292f3e032d4027a18e3900c`.

The operational identity, confirmed by the derivation and the later formula `S_{I,1}-S_{I,2}+S_{II}+S_{0,infty}`, is
\[
\Lambda
=\mu_{\le U}*\log
-\mu_{\le U}*\Lambda_{\le V}*1
+\mu_{>U}*\Lambda_{>V}*1
+\Lambda_{\le V}.
\tag{T1}
\]
The displayed source equation in `intromin.tex` has a sign inconsistency on the second term (it prints a plus), but the immediately following derivation has the minus sign and the operational decomposition explicitly uses `S_{I,1}-S_{I,2}`. G470 uses the derived/operational sign in (T1). The sign does not affect the piecewise upper-bound no-go, but it is recorded for provenance.

### Irving 2013

Primary PDF:
`outputs/G440/sources/irving2013.pdf`, SHA-256
`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.
Text extraction SHA-256:
`2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.

Independently inspected:
- Lemma 3.1, arbitrary Type-II coefficients, `1<=L,M<=Q`, all integer moments `k>=1`;
- Lemma 3.2, fixed numerator, no max over numerator;
- Lemma 3.4, Type I, `(LM+Q^(3/2)L)Q^eps`;
- Theorem 1.1 prime average and Theorem 1.3 fixed-numerator prime average;
- Section 4 Vaughan normalization / prime-power handling.

### Fouvry--Shparlinski 2011

Primary PDF:
`outputs/G362/sources/fouvry_shparlinski_2011.pdf`, SHA-256
`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.
Text SHA-256:
`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Independently inspected printed pp.295--296:
- Lemma 2.4;
- Corollaries 2.5, 2.6;
- Lemma 2.7
\[
S\ll q^\varepsilon(LM^{1/2}+q^{1/4}L^{1/2}M).
\]
Also used the prime-average theorem quoted literally by Irving as
\[
\sum_{q\sim Q}\max_a|S_q(a;x)|
\ll Q^\varepsilon(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}).
\]

### Baker 2012

Primary PDF:
`outputs/G206/sources/baker_2012_prime_kloosterman.pdf`, SHA-256
`2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`.
Text SHA-256:
`a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`.

Theorem 2:
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll Q^\varepsilon(Q^{11/10}x^{4/5}+Qx^{11/12}),
\qquad Q^{1/2}\le x\le2Q.
\]

## 2. Exact Route125/188 theorem-facing scale

Route188 already certifies that on the residual-free U1 packet the material frequency length
\[
H\asymp P/Q
\]
cancels the Route125 Poisson `H^{-1}` prefactor at fixed-power scale. Thus a theorem-facing reciprocal-prime average
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;P)|
\]
must be `N^(1-delta+o(1))` for some fixed `delta>0` to delete the component. No target average is introduced. Exact numerator descent is inherited and can only shorten the modulus; the no-go below already occurs on the primitive layer.

The Poisson zero/principal mode is separate and is not reopened by G470.

## 3. Four Vaughan pieces

Write (T1) as `A-B+C+D`:
\[
A=\mu_{\le U}*\log,
\quad
B=\mu_{\le U}*\Lambda_{\le V}*1,
\quad
C=\mu_{>U}*\Lambda_{>V}*1,
\quad
D=\Lambda_{\le V}.
\]

For a fixed-margin `v<1`, `D` has no support on `n~P`.

For `A`, Irving Lemma 3.4 gives
\[
A\ll N^{o(1)}(P+Q^{3/2}U).
\]
Therefore a necessary condition for the four-piece architecture to have any chance is
\[
\boxed{u<a_I(\beta):=\frac1{4\beta}.}
\tag{T2}
\]
If this fails, `A` alone is not power-saving.

## 4. Binary theorem windows

Consider a dyadic reciprocal product `P` split into a small side `P^theta` and a large side `P^(1-theta)`, `0<=theta<=1/2`. All witness lengths below are `<Q` with fixed margin throughout the target strip.

### 4.1 Fouvry--Shparlinski Lemma 2.7

Take `L=P^(1-theta)`, `M=P^theta`. Summing the pointwise Lemma 2.7 over `q~Q` gives
\[
Q P^{1-\theta/2}+Q^{5/4}P^{1/2+\theta/2}.
\]
Both terms are `<N=Q^2` exactly on
\[
\boxed{
F_-(\beta)<\theta<F_+(\beta),
}
\tag{T3}
\]
where
\[
F_-=2-\frac1\beta,
\qquad
F_+=\frac{3}{4\beta}-1.
\]

### 4.2 Irving Lemma 3.1

With the larger factor in the `L` slot, moment `k` gives
\[
Q^{1+1/(2k)}P^{1-1/(2k)-\theta(k-1)/(2k)}
+Q P^{1-1/(2k)+\theta/(2k)}.
\]
For `k=2`, both terms save exactly on
\[
\boxed{
I_-(\beta)<\theta<I_+(\beta),
}
\tag{T4}
\]
with
\[
I_-=3-\frac{3}{2\beta},
\qquad
I_+=\frac2\beta-3.
\]

`k=1` has the first term `Q^(3/2)P^(1/2)`, which is already `>N` for every `beta>1/2`.
For every `k>=3`, the second-term upper endpoint is
\[
H_k=\frac{k}{\beta}-(2k-1),
\]
and because `1/beta-2<0`,
\[
H_k\le H_3=\frac3\beta-5.
\]
On every post-`9/16` cell,
\[
H_3<F_+.
\tag{T5}
\]
Hence higher Irving moments cannot bridge the gap below.

### 4.3 The strict post-9/16 gap

For
\[
9/16<\beta<7/12,
\]
exactly
\[
\boxed{
F_+<\frac13<I_-.
}
\tag{T6}
\]
Thus the interval
\[
\boxed{
\mathcal G_\beta=(F_+,I_-)
=
\left(
\frac{3}{4\beta}-1,
3-\frac{3}{2\beta}
\right)
}
\tag{T7}
\]
is uncovered by FS Lemma 2.7 and by every Irving Lemma-3.1 integer moment.
Its width is
\[
\boxed{
|\mathcal G_\beta|
=4-\frac{9}{4\beta}>0.
}
\tag{T8}
\]
It opens from the single point `theta=1/3` at `beta=9/16` and tends to
\[
\boxed{(2/7,3/7)}
\]
at `beta->7/12`.

### 4.4 Other checked FS/Irving variants do not fill the gap

- Irving Lemma 3.2, even optimistically suppressing its conductor factor, is useful only for
  \[
  F_-<\theta<3/\beta-5,
  \]
  and `3/beta-5<F_+` by (T5).
- FS Corollary 2.6 with the small variable in `L` reproduces the `k=2` Irving exponents. With the other orientation, its useful lower threshold is
  \[
  \theta>4-2/\beta>I_-.
  \]
- In the whole gap one has
  \[
  \beta\theta>\beta F_+=3/4-\beta>1/6,
  \]
  so both factors exceed `Q^(1/3)`. Therefore FS Corollary 2.5(b,c), which require a short factor at most `q^(1/3)`, are not legal. Corollary 2.5(a) gives, after summing `q`,
  \[
  QP^{15/16},
  \]
  whose exponent `1/2+15beta/16` is `>1` throughout the target strip.

## 5. Prime-specific theorems cannot rescue a gap block by freezing the cofactor

Suppose the Lambda/primality factor has length `X=P^(1-theta)` and the other factor(s), total length `P^theta`, are restored absolutely.

The binding displayed terms become:

- Baker second term:
  \[
  QX^{11/12}P^\theta,
  \qquad
  E_B=\frac12+\frac\beta{12}(11+\theta)>1;
  \]
- Fouvry--Shparlinski prime-average second term:
  \[
  Q^{13/12}X^{5/6}P^\theta,
  \qquad
  E_{FS}=\frac{13}{24}+\frac\beta6(5+\theta)>1;
  \]
- Irving Theorem 1.1 `Q X^(9/10)` term:
  \[
  QX^{9/10}P^\theta,
  \qquad
  E_{Ir}=\frac12+\frac\beta{10}(9+\theta)>1.
  \]

Each inequality already fails algebraically at `theta=0` for every `beta>9/16`, and the exponent increases with `theta`. In the actual gap the source length hypotheses are satisfied where invoked. Therefore none of these prime-specific black boxes plus absolute cofactor restoration fills `G_beta`.

## 6. Exact minimax no-go over all `u+v<=1`

The following is the central G470 result. It is a no-go for **separate estimation of the four Vaughan pieces using the audited Irving/Baker/FS interfaces**. It is not an impossibility theorem for cross-piece cancellation or a new trilinear theorem.

Assume first `u+v<1`; equality is treated at the end.

### Case A: `u>=a_I`

Then the A piece `Q^(3/2)U` is already non-saving. Done.

Hence assume (T2): `u<a_I`.

### Case B: `v>=1/3`

#### B1. `u>=1/3`

The B piece contains the balanced dyadic cell
\[
(d,\ell,k)\asymp(P^{1/3},P^{1/3},P^{1/3}).
\]
Every binary grouping has small side `theta=1/3`, which lies strictly in `G_beta` by (T6). The natural Type-I grouping `(d ell) x k` has weighted side exponent `2/3>a_I`, so Lemma 3.4 does not save it.

#### B2. `u<1/3`

Choose any
\[
\theta\in(\max\{u,F_+\},I_-).
\tag{T9}
\]
This interval is nonempty because both `u` and `F_+` are `<1/3<I_-`.
Put
\[
s=1-v.
\]

If `theta<s`, the C piece contains the `k=1` face
\[
d\asymp P^\theta,
\qquad
\ell\asymp P^{1-\theta},
\qquad
k=1,
\]
because `theta>u` and `1-theta>v`. Its only nontrivial binary small side is `theta in G_beta`.

If `theta>=s`, the B piece contains the `d=1` face
\[
d=1,
\qquad
\ell\asymp P^{1-\theta},
\qquad
k\asymp P^\theta,
\]
because `1-theta<=v`. Again the nontrivial binary small side is `theta in G_beta`. Its Type-I weighted side has exponent `1-theta>1/2>a_I`, so Type I is also non-saving.

Thus for every `v>=1/3`, either a gap-scale B/C face or the balanced `1/3^3` cell survives.

### Case C: `v<1/3`

Since `u<a_I<1/2`, strict `u+v<1` leaves a nonempty high-high C sector. Define
\[
y=\frac{\max\{v,F_+\}+1/3}{2},
\qquad
z=\frac{I_--y}{2},
\qquad
x=1-y-z.
\tag{T10}
\]
Then
\[
v<y<1/3<I_-,
\qquad
F_+<y<I_-.
\]
Also
\[
1-I_- -a_I
=\frac{5}{4\beta}-2>0
\]
throughout `beta<7/12<5/8`, and `x>1-I_-`; hence
\[
x>u.
\]
Thus `(x,y,z)` is a legal C dyadic cell.

Its three possible binary small-side exponents are
\[
\theta_x=1-x=\frac{I_-+y}{2}\in(F_+,I_-),
\]
\[
\theta_y=y\in(F_+,I_-),
\]
and
\[
\theta_z=z<\frac{I_--F_+}{2}.
\]
But
\[
I_--F_+<F_-
\]
for every `beta<5/8`, so
\[
\theta_z<F_-.
\]
Hence every binary grouping of this C triple is outside every useful FS/Irving window: two groupings land in the strict theorem gap and the third lies below the FS lower threshold. The only natural Type-I grouping has weighted side `(d ell)` of exponent
\[
x+y=1-z>1/2>a_I,
\]
so Type I also fails.

This closes the `v<1/3` possibility.

### Equality `u+v=1`

If `u>=a_I`, A already fails. If `u<a_I` and `v>=1/3`, the same B argument applies: for `u<1/3`, (T9) has `theta>u=1-v`, so the `d=1` B face exists; for `u>=1/3`, the balanced B cell exists. If `v<1/3`, then `u>2/3>a_I`, returning to the first case. Therefore exponent equality supplies no post-`9/16` fixed-power escape. Constant-level `UV>2P` is separately covered by Route202's exact recombination/no-free-lunch lemma.

## 7. Near-critical cofactor corollary

Let
\[
w=1-u-v
\]
be the high-high cofactor exponent. If A is to save, `u<a_I`. Therefore
\[
w<\frac23-a_I
\quad\Longrightarrow\quad
v>\frac13.
\]
The `v>=1/3` gap/balanced dichotomy already kills the architecture. Thus every
\[
\boxed{
w< w_{\rm crit}(\beta):=rac23-\frac1{4\beta}}
\tag{T11}
\]
is certainly in the minimax no-go region.

At the lower and upper hostile limits,
\[
\boxed{
w_{\rm crit}\to\frac29\quad(\beta\downarrow9/16),}
\]
\[
\boxed{
w_{\rm crit}\to\frac5{21}\quad(\beta\uparrow7/12).}
\]
Hence a cofactor of size even `P^(0.22--0.24)` is still inside this theorem-interface no-go, a fortiori a genuinely near-critical `P^o(1)` or very short fixed-power cofactor.

## 8. Exact checker

Created `outputs/G470/check_g470.py`.
It verifies with exact rational arithmetic:
- all endpoint identities and strict orderings;
- `F_+<1/3<I_-` and gap width `4-9/(4beta)`;
- all Irving integer moments through `k=29`, with the analytic monotonicity argument recorded above covering all `k>=3`;
- FS/Irving auxiliary-window exclusions;
- prime-specific residual-restoration failures;
- the explicit C-triple witness;
- 5760 rational cutoff tuples, classified into A / balanced-B / C-k=1 / C-triple hostile witnesses.

Clean run:
```
G470 exact algebra checks: PASS
cutoff witnesses checked: 5760
witness classes: {'C-triple': 3200, 'C-k=1': 1320, 'B-balanced': 440, 'A': 800}
gap endpoints at hostile top -> 2/7, 3/7
near-critical cofactor no-go threshold -> 2/9 to 5/21
```

## 9. Scope / status

Status of the mathematical output:
- primary theorem statements: `literature`;
- exponent-window algebra and cutoff witness construction: `proved_lemma` within the stated theorem interfaces;
- conclusion: **method-specific sharp minimax no-go**, not a lower bound for the original signed prime sum.

The Vaughan signs have not been discarded conceptually: the result says separate positive estimation of the four pieces cannot win. A cross-piece cancellation mechanism of the G469 type, preserved `mu(q)` cancellation, or a genuinely weighted Type-III theorem is outside this no-go.

No post-`9/16` cell is certified by the G470 architecture. Goldbach remains OPEN.
