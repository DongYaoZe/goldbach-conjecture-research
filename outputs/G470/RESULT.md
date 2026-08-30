# G470 RESULT — near-critical two-parameter Vaughan tradeoff

Date: 2026-08-30  
Durable child: `goldbach-g470-260830`  
Logical session: `s_52011a2d96727fa38bf50e69`

## Verdict

\[
\boxed{\textbf{SHARP METHOD-SPECIFIC MINIMAX NO-GO.}}
\]

For the residual-free U1 packet
\[
Q=N^{1/2},\qquad P=N^\beta,\qquad \frac9{16}<\beta<\frac7{12},
\]
consider the literal two-parameter Vaughan decomposition with
\[
U=P^u,\qquad V=P^v,\qquad u+v\le1.
\]
Estimate its four pieces separately using the currently audited generic reciprocal interfaces of Irving and Fouvry--Shparlinski, together with Baker/Fouvry--Shparlinski/Irving prime-specific averages whenever a prime factor is frozen from the remaining cofactors, and restore the exact Route125 material-frequency normalization.

Then there is **no nonempty post-`9/16` parameter cell** in this architecture.

The obstruction can be stated exactly. Generic binary reciprocal estimates leave the strict small-side gap
\[
\boxed{
\mathcal G_\beta
=
\left(
\frac{3}{4\beta}-1,
3-\frac{3}{2\beta}
\right),
}
\tag{1}
\]
whose width is
\[
\boxed{
4-\frac{9}{4\beta}>0.
}
\tag{2}
\]
It is born from the point `theta=1/3` at `beta=9/16` and tends to
\[
\boxed{(2/7,3/7)}
\]
as `beta->7/12`.

For every admissible pair `(u,v)`, either

1. the Type-I `A` piece already fails;
2. the `B` piece contains the balanced `P^(1/3) x P^(1/3) x P^(1/3)` cell;
3. a `B`/`C` face has its only nontrivial binary small side inside (1); or
4. for `v<1/3`, one can construct a legal `C` triple whose three binary groupings consist of two gap scales and one scale below the Fouvry--Shparlinski lower window.

Thus allowing a short surviving high-high cofactor does **not** realize G442's desired balance approaching `theta=3/7`. In fact, if
\[
w:=1-u-v
\]
is its exponent, then every
\[
\boxed{
w<\frac23-\frac1{4\beta}}
\tag{3}
\]
is already forced into the no-go region. This threshold runs from
\[
\boxed{\frac29}
\quad(\beta\downarrow9/16)
\]
to
\[
\boxed{\frac5{21}}
\quad(\beta\uparrow7/12).
\]
Hence even a `P^(0.22--0.24)` cofactor is still too short to escape, a fortiori a genuinely near-critical `u+v≈1` cofactor.

This is a theorem-interface no-go for **separate estimation of Vaughan pieces**. It is not an impossibility theorem for cross-piece cancellation, preserved `mu(q)` cancellation, or a genuinely weighted Type-III theorem. Goldbach remains **OPEN**.

---

## 1. Sources and exact theorem-facing normalization

Primary sources independently inspected:

- H. A. Helfgott, cached source bundle `outputs/G451/sources/helfgott_1501.05438.eprint`, SHA-256 `5825df09c5759d6abe7d4226350c10c5f22c7c105cd2f684c307927e2e81f26d`; extracted `intromin.tex`, SHA-256 `373958cef6724ec3244e09fd30d358f716ef648f6292f3e032d4027a18e3900c`.
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2; cached PDF SHA-256 `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.
- E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), cached PDF SHA-256 `dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.
- R. C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), cached PDF SHA-256 `2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`.

The operational two-parameter Vaughan identity used is
\[
\Lambda
=\mu_{\le U}*\log
-\mu_{\le U}*\Lambda_{\le V}*1
+\mu_{>U}*\Lambda_{>V}*1
+\Lambda_{\le V}.
\tag{4}
\]
Helfgott's displayed equation in the cached `intromin.tex` prints a plus sign on the second term, but the immediately following derivation gives the minus sign and the operational sum is explicitly `S_{I,1}-S_{I,2}+S_{II}+S_{0,infty}`. G470 records and uses the derived/operational sign. The no-go below estimates pieces positively, so this source typo does not affect its validity.

Route188 already certifies the residual-free Route125 restoration: the material frequency length is
\[
H\asymp P/Q,
\]
and the Poisson factor `H^{-1}` cancels this family count at fixed-power scale. Thus every theorem-facing nonzero-frequency packet must be `N^{1-delta+o(1)}` for some fixed `delta>0`. The fixed Goldbach target remains inside the primitive numerator and is never averaged.

The zero/principal mode is separate and is not reopened.

---

## 2. The four Vaughan pieces and the Type-I constraint

Write (4) as
\[
A-B+C+D,
\]
with
\[
A=\mu_{\le U}*\log,
\quad
B=\mu_{\le U}*\Lambda_{\le V}*1,
\quad
C=\mu_{>U}*\Lambda_{>V}*1,
\quad
D=\Lambda_{\le V}.
\]

For fixed-power `v<1`, `D` has no support on `n~P`.

For `A`, Irving Lemma 3.4 gives
\[
A\ll N^{o(1)}(P+Q^{3/2}U).
\]
Therefore a necessary condition for any four-piece success is
\[
\boxed{u<a_I(\beta):=\frac1{4\beta}.}
\tag{5}
\]
If (5) fails, `A` alone is non-saving.

---

## 3. Exact binary theorem windows

Let a dyadic product of total size `P` be split into a small side `P^theta` and a large side `P^(1-theta)`, where `0<=theta<=1/2`.

### 3.1 Fouvry--Shparlinski Lemma 2.7

Use the large side as `L` and the small side as `M`. After summing Lemma 2.7 over `q~Q`,
\[
T_{FS}
\ll N^{o(1)}
\left(
Q P^{1-\theta/2}
+Q^{5/4}P^{1/2+\theta/2}
\right).
\]
Both terms are `<N` exactly when
\[
\boxed{
F_-(\beta)<\theta<F_+(\beta),
}
\tag{6}
\]
where
\[
F_-=2-\frac1\beta,
\qquad
F_+=\frac{3}{4\beta}-1.
\tag{7}
\]

### 3.2 Irving Lemma 3.1

With the larger factor in Irving's `L` slot, moment `k` gives
\[
Q^{1+1/(2k)}P^{1-1/(2k)-\theta(k-1)/(2k)}
+QP^{1-1/(2k)+\theta/(2k)}.
\tag{8}
\]
For `k=2` this saves exactly on
\[
\boxed{
I_-(\beta)<\theta<I_+(\beta),
}
\tag{9}
\]
with
\[
I_-=3-\frac{3}{2\beta},
\qquad
I_+=\frac2\beta-3.
\tag{10}
\]

`k=1` is unusable because its first term is `Q^(3/2)P^(1/2)>N` for `beta>1/2`.
For every `k>=3`, the second-term upper endpoint is
\[
H_k=\frac{k}{\beta}-(2k-1).
\]
Since `1/beta-2<0`, `H_k<=H_3=3/beta-5`; and on every post-`9/16` cell
\[
\frac3\beta-5<F_+.
\tag{11}
\]
Thus no higher integer moment reaches the gap identified below.

### 3.3 The gap

For every
\[
\frac9{16}<\beta<\frac7{12},
\]
one has the strict ordering
\[
\boxed{
F_+<\frac13<I_-.
}
\tag{12}
\]
Hence
\[
\boxed{
\mathcal G_\beta=(F_+,I_-)
}
\]
is uncovered by FS Lemma 2.7 and by every Irving Lemma-3.1 integer moment.

Its width is exactly (2). At the hostile top,
\[
F_+\to\frac27,
\qquad
I_-\to\frac37.
\]
This is the precise reason that G442's ideal `theta->3/7` cannot be reached merely by sliding Vaughan cutoffs: before arriving at `3/7`, one has to cross the entire theorem gap `(2/7,3/7)`.

### 3.4 Other checked generic variants

They do not fill the gap:

- Irving Lemma 3.2, even suppressing its conductor factor optimistically, reaches only up to `theta<3/beta-5<F_+`.
- FS Corollary 2.6 in one orientation reproduces the Irving `k=2` exponents; the reverse orientation begins only above `theta>4-2/beta>I_-`.
- Throughout `G_beta`, both factors exceed `Q^(1/3)`, so FS Corollary 2.5(b,c) is not legal. Corollary 2.5(a), after the modulus sum, gives `QP^(15/16)`, which is already larger than `N` in the target strip.

---

## 4. Prime-specific averages plus absolute cofactor restoration also fail

Suppose the Lambda factor has length
\[
X=P^{1-\theta}
\]
and all remaining cofactors of total length `P^theta` are restored absolutely.

The binding displayed terms give:

### Baker Theorem 2
\[
QX^{11/12}P^\theta,
\qquad
E_B=\frac12+\frac\beta{12}(11+\theta)>1.
\tag{13}
\]

### Fouvry--Shparlinski prime-average theorem
\[
Q^{13/12}X^{5/6}P^\theta,
\qquad
E_{FS}=\frac{13}{24}+\frac\beta6(5+\theta)>1.
\tag{14}
\]

### Irving Theorem 1.1
\[
QX^{9/10}P^\theta,
\qquad
E_{Ir}=\frac12+\frac\beta{10}(9+\theta)>1.
\tag{15}
\]

Each already fails at `theta=0` for every `beta>9/16`, and worsens as `theta` increases. Therefore no audited prime-specific black box rescues a gap block by freezing its cofactor.

---

## 5. Exact minimax no-go for all `u+v<=1`

This is the main proved lemma within the stated theorem interfaces.

Assume first `u+v<1`.

### Case 1: `u>=a_I`

Then `A` fails by (5).

Hence assume `u<a_I` from now on.

### Case 2: `v>=1/3`

#### 2a. `u>=1/3`

Then `B` contains the balanced dyadic cell
\[
(d,\ell,k)\asymp(P^{1/3},P^{1/3},P^{1/3}).
\]
Every binary grouping has small side `theta=1/3`, which lies strictly in `G_beta` by (12). A Type-I grouping places a weighted side of exponent `2/3>a_I`, so Irving Lemma 3.4 does not save it.

#### 2b. `u<1/3`

Choose any
\[
\theta\in(\max\{u,F_+\},I_-).
\tag{16}
\]
This interval is nonempty because `u,F_+<1/3<I_-`.
Let `s=1-v`.

If `theta<s`, `C` contains the `k=1` face
\[
d\asymp P^\theta,
\qquad
\ell\asymp P^{1-\theta},
\qquad
k=1,
\]
because `theta>u` and `1-theta>v`. Its unique nontrivial binary small side lies in `G_beta`.

If `theta>=s`, `B` contains the `d=1` face
\[
d=1,
\qquad
\ell\asymp P^{1-\theta},
\qquad
k\asymp P^\theta,
\]
because `1-theta<=v`. Again its only nontrivial binary small side lies in `G_beta`, and the Type-I weighted side has exponent `1-theta>1/2>a_I`.

Thus every `v>=1/3` choice contains a bad gap face or the balanced triple.

### Case 3: `v<1/3`

Define
\[
y=\frac{\max\{v,F_+\}+1/3}{2},
\qquad
z=\frac{I_--y}{2},
\qquad
x=1-y-z.
\tag{17}
\]
Then
\[
v<y<1/3<I_-,
\qquad
F_+<y<I_-.
\]
Moreover
\[
1-I_- -a_I
=\frac{5}{4\beta}-2>0
\]
throughout `beta<7/12`, so `x>u`. Hence `(x,y,z)` is a legal `C` cell.

Its three binary small-side exponents are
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
But for every `beta<5/8`, in particular for the entire target strip,
\[
I_--F_+<F_-.
\]
Therefore
\[
\theta_z<F_-.
\]
So every binary grouping of this explicit C-triple is bad: two land in `G_beta`, and the third lies below the FS lower threshold. A Type-I grouping has weighted exponent `x+y=1-z>1/2>a_I`, so it also fails.

This closes the `v<1/3` branch.

### Equality `u+v=1`

If `u>=a_I`, `A` fails. If `u<a_I` and `v>=1/3`, the preceding B argument still applies: for `u<1/3` the `d=1` B face exists, while for `u>=1/3` the balanced B cell exists. If `v<1/3`, then `u>2/3>a_I`, so A fails.

At constant level, a stronger condition such as `UV>2P` is separately subject to Route202's exact Möbius-recombination no-free-lunch lemma: killing the rough high-high piece by a fixed-power margin and recombining the remaining terms reconstructs the original `Lambda` projector.

Hence no `u+v<=1` power-scale cutoff choice produces a post-`9/16` cell from the audited separate-piece interfaces.

---

## 6. Quantitative near-critical cofactor corollary

Let
\[
w=1-u-v.
\]
If `A` is to save, then `u<a_I`. Consequently
\[
w<\frac23-a_I
\quad\Longrightarrow\quad
v>\frac13.
\]
But the entire `v>=1/3` region is already killed by the gap/balanced dichotomy. Therefore
\[
\boxed{
w<w_{crit}(\beta):=\frac23-\frac1{4\beta}}
\tag{18}
\]
is certainly impossible for this architecture.

Exact endpoint limits are
\[
w_{crit}\to\frac29
\quad(\beta\downarrow9/16),
\]
\[
w_{crit}\to\frac5{21}
\quad(\beta\uparrow7/12).
\]

Thus the task's intended near-critical regime is not merely marginally unsuccessful: a much longer surviving cofactor, of power roughly `0.22--0.24`, is still trapped by the same minimax obstruction.

---

## 7. Exact computational checker

`outputs/G470/check_g470.py` uses exact rational arithmetic to verify:

- all endpoint identities and orderings;
- `F_+<1/3<I_-` and gap width `4-9/(4beta)`;
- all Irving moments through `k=29`, with the monotonicity proof above covering every `k>=3`;
- auxiliary FS/Irving window exclusions;
- prime-specific absolute-cofactor failures;
- the explicit `v<1/3` C-triple witness;
- 5760 rational cutoff tuples classified into constructive hostile witness classes.

Clean output:

```text
G470 exact algebra checks: PASS
cutoff witnesses checked: 5760
witness classes: {'C-triple': 3200, 'C-k=1': 1320, 'B-balanced': 440, 'A': 800}
gap endpoints at hostile top -> 2/7, 3/7
near-critical cofactor no-go threshold -> 2/9 to 5/21
```

---

## 8. Scope guardrail and parent-safe statement

### Proved within the stated interfaces

- The FS and Irving binary power-saving windows and their strict post-`9/16` gap.
- Higher Irving moments and the audited FS variants do not bridge that gap.
- Baker/FS/Irving prime-specific averages followed by absolute cofactor restoration do not bridge it.
- For every power-scale two-parameter Vaughan choice `u+v<=1`, at least one hostile A/B/C witness exists when the four pieces are estimated separately with these interfaces.
- Every near-critical cofactor satisfying (18) is therefore ruled out by this architecture.

### Not proved / outside G470

G470 does **not** rule out:

- cancellation between differently signed Vaughan pieces before absolute values;
- a preserved signed `mu(q)` modulus average;
- a genuinely weighted q-averaged Type-III theorem keeping all three inverse factors;
- a new theorem that fills any positive portion of `G_beta`;
- another decomposition whose analytic pieces are not reduced to the audited separate-piece binary/prime-specific interfaces.

Accordingly the reusable conclusion is:

> **G470 Vaughan minimax no-go.** On the residual-free U1 post-`9/16` packet, pure two-parameter Vaughan cutoff tuning, including the near-critical `UV≈P` strategy with a short surviving high-high cofactor, cannot produce a new cell when the four pieces are estimated separately by the currently audited Irving/Baker/Fouvry--Shparlinski reciprocal inputs. The obstruction is the strict gap (1), tending to `(2/7,3/7)` at the hostile top.

The live frontier remains a coefficient-sensitive weighted Type-III or signed pre-positive-moment mechanism.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
