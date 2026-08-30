# G440 RESULT — blind hostile duplicate of G436 residual-free later-U1 Irving/Vaughan extension

Date: 2026-08-30  
Durable child: `goldbach-g440-260830`  
Logical session: `s_7945d31433c784eb0211b2fb`

## Final verdict

\[
\boxed{\textbf{PASS.}}
\]

G440 independently reproduces the G436 residual-free later-U1 extension under the required file-level blind fence. `PROVISIONAL.md` was frozen read-only **before** `outputs/G436/*` or any G436-derived parent was read.

Frozen blind provisional SHA-256:

`f79a4512f551846db5a62b922a721cfd685d08c5fe58aed5cdf4eb601cb4d3db`.

The hostile-certified conclusion for the exact primitive-squarefree residual-free U1 atom is

\[
\boxed{
\frac{11}{20}<\beta<\frac{9}{16},
\qquad r=1,
\qquad \tau=\beta,
}
\tag{1}
\]

with a fixed power saving after full Route125/Route175 theorem-facing restoration. The equality endpoint `beta=9/16` is **not** promoted.

Moreover,

\[
\boxed{\beta=9/16}
\tag{2}
\]

is a sharp no-fixed-power boundary for the precise interface

> Irving Lemma 3.1 + standard Vaughan identity with `U<=x^(1/3)`.

At the hostile top `beta->7/12`, the best bound obtainable from this exact interface has exponent

\[
\boxed{N^{73/72+o(1)}},
\tag{3}
\]

so the exact remaining gain is

\[
\boxed{N^{-1/72-\varepsilon}=P^{-1/42-\varepsilon}}.
\tag{4}
\]

This is a local H5 component theorem only. **Goldbach remains OPEN.**

---

## 1. Independence and sources

Before freezing `PROVISIONAL.md`, G440 read only:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G440.md`;
- hostile-certified Route175;
- hostile-certified Route186;
- Route125 theorem-facing normalization;
- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2.

The primary Irving PDF was copied into G440-owned scope:

`outputs/G440/sources/irving2013.pdf`

SHA-256:

`e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`.

Physical PDF p.5 (Lemma 3.1) and p.10 (Lemma 3.4 and Vaughan setup) were rendered and visually checked. Only after the blind provisional freeze did G440 read `outputs/G436/RESULT.md`, SHA-256

`f401eaf330db4bdbf32fd2b52b934515ea53a4b425801b35dcde7c3094c63ca1`.

The post-freeze comparison found no mathematical discrepancy.

---

## 2. Literal Irving inputs

Irving Lemma 3.1 states, for

\[
1\le L,M\le Q,
\]

arbitrary bounded Type-II coefficient arrays, integer `k>=1`, and `epsilon>0`,

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_{\epsilon,k}
Q\left(
Q^{1/(2k)}L^{1-1/(2k)}M^{1/2}
+L^{1-1/(2k)}M
\right)Q^\epsilon.
}
\tag{5}
\]

Irving Lemma 3.4 gives Type I

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
\ll_\epsilon (LM+Q^{3/2}L)Q^\epsilon.
}
\tag{6}
\]

Irving p.10 explicitly supplies the theorem-facing Vaughan architecture:

- replace the prime indicator by `Lambda`;
- prime powers contribute only `x^(1/2+epsilon)` per modulus;
- remove `log p` by partial summation;
- choose `U=V<=x^(1/3)`;
- reduce to Type I `L<=U` and Type II `U<=L<=x/U`, with `LM~x`;
- divisor-bounded Vaughan coefficients are absorbed into `Q^epsilon`;
- the Type-II product cutoff is removable by Fourier analysis.

These are exactly the source properties used below.

---

## 3. Residual-free root and specialized bound

The task and hostile-certified Route175 give

\[
r=1,
\qquad \tau=\beta,
\qquad Q=N^{1/2},
\qquad P=N^\beta,
\qquad \frac{11}{20}<\beta<\frac7{12}.
\tag{7}
\]

Put `x=P` and choose the maximal balanced Vaughan parameter

\[
U=x^{1/3}.
\tag{8}
\]

For Type II, `LM~x`. Since Lemma 3.1 allows arbitrary coefficients in both variables, interchange the variables so that the larger factor is in the `L` slot:

\[
x^{1/2}\le L\le x^{2/3},
\qquad
M\asymp x/L.
\tag{9}
\]

All literal source lengths are legal because throughout the task strip

\[
x^{2/3}=P^{2/3}<Q
\]

with a fixed power margin (`beta<7/12<3/4`).

Take `k=2` in (5). Then

\[
T_{II}
\ll N^{o(1)}
\left(
Q^{5/4}x^{1/2}L^{1/4}
+QxL^{-1/4}
\right).
\]

The first term is worst at `L=x^(2/3)` and the second at `L=x^(1/2)`, giving

\[
\boxed{
T_{II}
\ll N^{o(1)}
\left(Q^{5/4}x^{2/3}+Qx^{7/8}\right).
}
\tag{10}
\]

Type I from (6) gives

\[
\boxed{
T_I\ll N^{o(1)}\left(x+Q^{3/2}x^{1/3}\right).
}
\tag{11}
\]

Prime powers add only

\[
Qx^{1/2+o(1)}.
\tag{12}
\]

Hence the complete specialized reciprocal-prime bound is

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll N^{o(1)}
\left(
Q^{5/4}x^{2/3}
+Qx^{7/8}
+Q^{3/2}x^{1/3}
+x
+Qx^{1/2}
\right).
}
\tag{13}
\]

This is exactly the independently reproduced G436 bound.

---

## 4. Exact exponent range

Substitute

\[
Q=N^{1/2},\qquad x=P=N^\beta.
\]

The five exponents in (13) are

\[
\frac58+\frac{2\beta}{3},
\qquad
\frac12+\frac{7\beta}{8},
\qquad
\frac34+\frac\beta3,
\qquad
\beta,
\qquad
\frac12+\frac\beta2.
\tag{14}
\]

The first is binding. It is `<1` precisely when

\[
\frac58+\frac{2\beta}{3}<1
\iff
\boxed{\beta<\frac9{16}}.
\tag{15}
\]

At the edge `beta=9/16`, the five exponents are

\[
1,
\qquad
\frac{127}{128},
\qquad
\frac{15}{16},
\qquad
\frac9{16},
\qquad
\frac{25}{32}.
\tag{16}
\]

Thus only the first Type-II term reaches the target, and the equality endpoint carries no fixed power saving.

Therefore (1) is the exact strict deletion range furnished by this attachment.

---

## 5. Why `9/16` is a genuine sharp wall for this exact interface

The point requiring the most hostile care is whether a different Vaughan parameter, higher Irving moment, or reversed factor orientation can cross (2).

Write

\[
x=Q^\sigma.
\]

At `beta=9/16`,

\[
\sigma=\frac98.
\]

Because standard Vaughan requires

\[
U\le x^{1/3},
\]

the Type-II geometry necessarily contains a dyadic cell at power scale

\[
(L_{\rm big},M_{\rm small})
=(x^{2/3},x^{1/3}).
\tag{17}
\]

Taking a smaller `U` does not remove this cell; it only enlarges the Type-II range.

### Larger factor in the `L` slot

For general integer `k>=1`, Lemma 3.1 gives Q-exponents

\[
A_k
=1+\frac1{2k}
+\sigma\left(\frac56-\frac1{3k}\right),
\tag{18}
\]

\[
B_k
=1+\sigma\left(1-\frac1{3k}\right).
\tag{19}
\]

At `sigma=9/8`,

\[
A_k=\frac{31}{16}+\frac1{8k},
\qquad
B_k=\frac{17}{8}-\frac3{8k}.
\tag{20}
\]

Hence:

- `k=1`: `A_1=33/16>2`;
- `k=2`: `A_2=2` exactly;
- `k=3`: `B_3=2` exactly;
- `k>=4`: `B_k>2`.

No integer moment gives both terms `<Q^2`.

### Swapped factor orientation

If the small factor is placed in `L`, the Q-exponents become

\[
A'_k
=1+\frac1{2k}
+\sigma\left(\frac23-\frac1{6k}\right),
\tag{21}
\]

\[
B'_k
=1+\sigma\left(1-\frac1{6k}\right).
\tag{22}
\]

At `sigma=9/8`, `k=1` has `A'_1=33/16>2`, while every `k>=2` has

\[
B'_k\ge B'_2=\frac{65}{32}>2.
\]

Thus swapping the two variables also fails.

Therefore the barrier (2) is a property of the exact source interface, not a parameter-optimization artifact.

---

## 6. Exact top deficit and optimal moment

At the hostile top

\[
\beta=\frac7{12},
\qquad
\sigma=\frac76,
\]

the mandatory cell (17), with the larger factor in `L`, gives

\[
A_k=\frac{71}{36}+\frac1{9k},
\qquad
B_k=\frac{13}{6}-\frac7{18k}.
\tag{23}
\]

The integer-moment optimum is `k=2`:

\[
\max(A_2,B_2)=\frac{73}{36}
\]

in Q-units, i.e.

\[
\boxed{\frac{73}{72}}
\]

in N-units. For `k=1` the first term is worse; for `k>=3` the second term is already worse than the `k=2` maximum. The swapped orientation is also worse.

Thus the exact deficit of this interface at the top is

\[
\frac{73}{72}-1=\frac1{72}.
\]

Since `P=N^(7/12)`, this is equivalent to the additional saving

\[
\boxed{P^{-1/42-\varepsilon}}.
\tag{24}
\]

This improves the pre-Irving residual-free target `P^{-1/21}` by a factor two in the exponent, but does not eliminate the interval `9/16<beta<7/12`.

---

## 7. Full theorem-facing restoration audit

### Material frequencies and fixed target

Route125 gives the nonzero Poisson frequency scale

\[
H\asymp\frac{AM}{N}.
\]

On the reduced residual-free root

\[
A=Q=N^{1/2},
\qquad M=P,
\]
so

\[
H\asymp\frac PQ.
\tag{25}
\]

For each fixed material frequency the prime sum has the form

\[
\sum_{p\sim P\atop(p,q)=1}w(p/P)e_q(K\bar p).
\tag{26}
\]

The fixed Goldbach target is present only through the literal numerator `K`. Irving's max over primitive numerators is pointwise in `q`; no target or frequency average is introduced.

The hostile-certified Route175 normalization already certifies smooth/Abel transfer and complete material-frequency restoration. The `H` frequency count cancels the Route125 Poisson `H^{-1}` prefactor at fixed-power scale.

### Divisor-bounded coefficients and smooth weights

Irving p.10 explicitly allows the divisor-bounded Vaughan coefficients at `Q^epsilon` cost and removes the Type-II product condition by Fourier analysis. Smooth dyadic prime weights are transferred by partial summation/Abel at only logarithmic/subpower cost.

### Prime powers

After replacing primes by `Lambda`, proper prime powers cost

\[
QP^{1/2+o(1)},
\]
whose exponent is

\[
\frac12+\frac\beta2<1.
\]

### Exact numerator descent

For fixed frequency let

\[
d=(K,q),
\qquad q=dq',
\qquad K=dK'.
\]

Then

\[
e_q(K\bar p)=e_{q'}(K'\bar p),
\qquad (K',q')=1.
\tag{27}
\]

For a fixed exact `d`, the restricted `q'` family can be enlarged to `q'~Q/d`; the number of possible exact `d|K` is `N^{o(1)}`.

The specialized Lemma-3.1 proof remains source-legal when

\[
P^{2/3}\le Q'=Q/d.
\tag{28}
\]

If (28) fails, then `d>Q/P^(2/3)`, while the trivial descended estimate is

\[
\ll (Q/d)P.
\tag{29}
\]

Since throughout the whole task strip

\[
\beta<\frac7{12}<\frac35,
\]
we have

\[
\frac{Q}{P^{2/3}}\ge\frac{P}{Q}.
\]

Thus every source-bad descended layer satisfies `d>P/Q`, and (29) is power-saving relative to `N=Q^2`. No descent collar shrinks (1).

---

## 8. Post-unblinding comparison with G436

After the provisional freeze, G440 read G436.

The two derivations agree exactly on:

- the five-term specialized bound (13);
- the strict range `11/20<beta<9/16`;
- the nonpromotion and sharpness of `beta=9/16` for the exact interface;
- literal Lemma-3.1 length legality;
- Vaughan parameter range and Type-II orientation;
- divisor-bounded coefficients;
- prime powers and smooth weights;
- complete material-frequency restoration with fixed adversarial target;
- exact numerator descent and source-bad trivial layers;
- top exponent `73/72`;
- remaining gain `N^-1/72=P^-1/42`.

No repair is required.

G440 additionally made the swapped-factor obstruction explicit in (21)--(22), removing a possible loophole in the sharpness statement.

---

## 9. Parent-safe statement

### Residual-free later-U1 Irving/Vaughan lemma

On the hostile-certified reduced primitive-squarefree U1 root, for the exact residual-free atom

\[
r=1,
\qquad \tau=\beta,
\qquad Q=N^{1/2},
\qquad P=N^\beta,
\]

Irving Lemma 3.1 plus the standard Vaughan decomposition deletes every fixed-margin cell

\[
\boxed{11/20<\beta<9/16}
\]

after complete Route125/Route175 theorem-facing restoration.

The endpoint `beta=9/16` is not covered and is a sharp boundary of this exact Irving-Lemma-3.1 + standard Vaughan interface. At `beta->7/12`, any continuation using only this interface still needs an additional saving of

\[
\boxed{N^{-1/72-\varepsilon}=P^{-1/42-\varepsilon}}.
\]

The interval

\[
\boxed{9/16<\beta<7/12}
\]

therefore remains a genuinely new theorem/decomposition target.

## Goldbach status

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
