# G120 RESULT — Route064 full-centered sign survives, with two bookkeeping qualifications

## Verdict

**MAIN BULK FORMULA SURVIVES HOSTILE AUDIT.** I could not refute Route064's sign or strict-endpoint algebra. Starting directly from Huang–Li's high-divisor definition and the repaired Route006 triangle, the complete coprime-modulus centered coefficient of `Lambda(N-m)` is exactly

\[
\boxed{
C_{N,\alpha}(m)=P^*_{N,\alpha}(m)-\mu(m)J_N(m),
}
\]

where

\[
P^*_{N,\alpha}(m)
=\mu(m)\!
\sum_{\substack{k\mid m\\k<m/\alpha\\(k,N)=1}}
\mu(k)\log\frac{k}{m},
\]

and, crucially, the mean is the **whole** kernel

\[
\boxed{
J_N(m)=
\sum_{\substack{k\le x_m\\(k,N)=1}}
\frac{\mu(k)}{\varphi(k)}\log\frac{k}{m},
\qquad
x_m=\left\lceil\frac m\alpha\right\rceil-1.
}
\]

Thus the mean enters with the sign `-mu(m)J_N(m)`. G106 gives, whenever `x_m` is in its admissible range (in particular `x_m>=alpha` for `alpha=exp((loglog N)^3)`),

\[
J_N(m)=-\mathfrak S(N)+O_A((\log N)^{-A}),
\]

so the full centered coefficient is

\[
\boxed{
C_{N,\alpha}(m)
=P^*_{N,\alpha}(m)
+\mathfrak S(N)\mu(m)
+O_A((\log N)^{-A}).
}
\]

After restoring the negligible noncoprime physical sector, `P^*` is the physical high-divisor coefficient `W_high` on squarefree support. Therefore Route064 has the **correct plus sign** in front of `S(N)mu(m)`.

---

## 1. Source-level sign and endpoint

Huang–Li's primary TeX defines

\[
\Lambda(m)=\sum_{d\mid m}\mu(d)\log(1/d)
\]

and the high side with `d>alpha`. Replacing `d=m/k` gives exactly

\[
\log(1/d)=\log(k/m),
\qquad
k<m/\alpha.
\]

There is no extra minus sign. The strict inequality is essential.

The source itself drops the moving condition in the last swapped line of its displayed equation `e4.1`; the correct swap is the Route006 triangle `n<N-alpha k`. Route064 uses the repaired geometry, not the dropped-endpoint rectangle.

The exact integer endpoint is

\[
x_m=\lceil m/\alpha\rceil-1.
\]

A finite exact test at `alpha=3`, `m=105` has `m/alpha=35`. Correctly excluding `k=35` gives

\[
W_{\rm high}(105)=-\log3.
\]

Using the wrong weak inequality `k<=35` incorrectly adds the low boundary divisor `d=3=alpha` and changes the result to `0`.

---

## 2. Alpha-rough composite: the answer is `+S(N)mu(m)`

Let `m` be squarefree composite with

\[
P^-(m)>\alpha.
\]

The only low divisor is `1`, whose logarithmic weight is zero. Since the total Möbius-log divisor sum is `Lambda(m)=0` for squarefree composite `m`,

\[
W_{\rm low}(m)=W_{\rm high}(m)=0.
\]

Moreover such an `m` has at least two prime factors `>alpha`, so `m/alpha` already exceeds an integer divisor `>alpha`; hence `x_m>alpha` and G106 applies directly. Away from the nonprimitive residue exception,

\[
\boxed{
C_{N,\alpha}(m)
=+\mathfrak S(N)\mu(m)
+O_A((\log N)^{-A}).
}
\]

So the alternatives in the task resolve unambiguously: **plus**, not minus and not zero.

The exact checker used `N=202`, `alpha=3`, `m=35=5\cdot7`, `N-m=167` prime, and found `W_high=0` exactly.

---

## 3. Unique small prime: the parent sign is also correct in the G106 range

Let

\[
m=pr,
\qquad
p\le\alpha<P^-(r),
\]

with `m` squarefree. The only low divisors are `1,p`, so

\[
W_{\rm low}(m)=+\log p,
\qquad
W_{\rm high}(m)=-\log p.
\]

Since `mu(m)=-mu(r)`, the exact clean coefficient is

\[
C_{N,\alpha}(m)
=-\log p+\mu(r)J_N(m).
\]

Therefore, whenever `x_m` lies in the G106 coefficient range,

\[
\boxed{
C_{N,\alpha}(m)
=-\log p-\mathfrak S(N)\mu(r)
+O_A((\log N)^{-A}).
}
\]

There is no full-centered `log r` survivor. Route063's `log r` term belongs to its **divisor-supported mean packet**. The omitted off-divisor moduli in `J_N(m)` are nonzero and must be restored before interpreting the centered coefficient.

The exact checker at `N=202`, `alpha=3`, `m=105=3\cdot35`, `N-m=97` prime gives `W_high=-log3` and verifies

\[
C=P-\mu(m)J_{\rm whole}
\]

exactly. Restricting `J` to `k|m` gives a different coefficient; the off-divisor mean is visibly nonzero.

### Necessary pointwise qualification

Route064's global formula is safe, but its unique-small-prime statement should be read with a range condition. `x_m>=alpha` is **not automatic** for every `m=pr`: if `p` is tiny and `r` is only just above `alpha`, then `m` can be below `O(alpha^2)`. In that short range the exact formula remains

\[
-\log p+\mu(r)J_N(m),
\]

and G106 does not yet replace `J_N(m)` pointwise by `-S(N)`.

For `alpha=exp((loglog N)^3)`, the whole exceptional `m\ll alpha^2=N^{o(1)}` range is globally negligible, so this does **not** invalidate Route064 equation (2.4). It is a pointwise wording correction only.

---

## 4. Hidden endpoint / small-range checks

### `k=1`

For every squarefree `m>alpha`, the `k=1` physical term is

\[
\mu(m)\log(1/m),
\]

while the `k=1` mean subtraction is its exact negative. Hence `D_1=0` pointwise. No hidden terminal term survives.

### `m<=alpha`

Then `m/alpha<=1`, so `x_m=0`. There is no high-divisor modulus and

\[
P=J=C=0
\]

exactly. Thus the asymptotic expression `W_high+S(N)mu(m)` is **not** a pointwise formula in this tiny omitted range; Route064 only uses it after absorbing `m<N^{o(1)}` globally.

### Proper prime powers in the complement

The Huang–Li squarefree replacement removes `m=q^ell`, `ell>=2`, before the low/high split. The resulting fixed error is the standard

\[
O(N^{1/2}(\log N)^3).
\]

Such terms are not governed by the squarefree centered coefficient formula.

### Residue coprimality deletion

`P^*=W_high` is not literally pointwise when `(k,N)>1` terms are removed. If `k|m` and `(k,N)>1`, then `n=N-m` shares that prime; `Lambda(n)neq0` forces `n=p^j` with `p|N`.

Exact example: `N=30`, `alpha=2`, `m=21`, `n=9=3^2`. The full physical high coefficient is `0`, but the coprime physical coefficient is `-log7`; the deleted noncoprime piece is `+log7`.

Aggregated over the high side,

\[
R_{\rm nc}(\alpha)
\ll \frac N\alpha(\log N)^2
\]

(up to harmless log factors), so at `alpha=exp((loglog N)^3)` it is `O_A(N/log^A N)` for every fixed `A`.

In particular, if the unique small prime `p|N` (notably `p=2` for even `N`), then `N-pr` is divisible by `p`; any nonzero `Lambda(N-pr)` is a prime-power exception, not primitive bulk.

---

## 5. Alpha-invariance survives, but the proof needs one extra term

For the coprime-modulus definition of `E_triangle`, the exact decomposition after the squarefree replacement is

\[
\widetilde r(N)
=S_1(\alpha)+M_\triangle(\alpha)
+\mathcal E_\triangle(\alpha)
+R_{\rm nc}(\alpha)
+PP_{\rm fixed}.
\]

Therefore the exact difference between two cutoffs is

\[
\boxed{
\begin{aligned}
\mathcal E_\triangle(\alpha_1)-\mathcal E_\triangle(\alpha_2)
={}&-[S_1(\alpha_1)-S_1(\alpha_2)]\\
&-[M_\triangle(\alpha_1)-M_\triangle(\alpha_2)]\\
&-[R_{\rm nc}(\alpha_1)-R_{\rm nc}(\alpha_2)].
\end{aligned}}
\]

The noncoprime deletion is **not fixed bookkeeping**. The finite exact checker exhibits a nonzero change in `R_nc` when the cutoff changes.

Hence Route064 Section 5 is slightly incomplete as written: in addition to the two displayed admissibility hypotheses for `S1` and `M_triangle`, one must require the noncoprime deletion to be negligible (or retain it inside the definition of the centered scalar).

For the intended subpower / larger admissible cutoffs this repair is harmless, because each `R_nc(alpha_i)=O_A(N/log^A N)`. Consequently

\[
\boxed{
\mathcal E_\triangle(N;\alpha_1)
-
\mathcal E_\triangle(N;\alpha_2)
=O_A(N/\log^A N)
}
\]

still follows. So the claimed **approximate alpha-invariance survives**, but not quite for the reason stated in the parent note.

---

## 6. Exact checker

`outputs/G120/exact_centered_checker.py` performs all finite checks using exact rational coefficients in the formal basis `{log p}`. It verifies:

- `C=P^*-mu(m)J_whole` exactly;
- `k=1` cancellation;
- strict `k<m/alpha` endpoint;
- rough `W_high=0`;
- unique-small `W_high=-log p`;
- a concrete noncoprime prime-power exception;
- nonzero off-divisor mean contribution;
- the exact cutoff-difference identity including `Delta R_nc`.

All assertions pass.

---

## Classification

| Claim | G120 verdict |
|---|---|
| exact switched centered sign `P^*-mu(m)J` | **proved exact** |
| `x_m=ceil(m/alpha)-1` strict endpoint | **proved exact / source-confirmed before Huang–Li's dropped endpoint** |
| whole mean `J=-L+log(x/m)A` | **proved exact** |
| G106 implies `J=-S(N)+small` in admissible range | **survives** |
| alpha-rough full-centered coefficient | **`+S(N)mu(m)`; parent correct** |
| unique-small full-centered bulk coefficient | **`-log p-S(N)mu(r)`; parent correct in G106 range** |
| full-centered unsuppressed `log r` | **refuted; factor-restricted artifact** |
| Route064 unique-small formula pointwise for every `m=pr` | **needs small-`m` qualification** |
| `(k,N)>1` deletion is fixed bookkeeping across alpha | **false** |
| approximate alpha-invariance for intended admissible cutoffs | **survives after adding negligible `R_nc(alpha)`** |
| Goldbach | **open** |

## Bottom line

The adversarial attempt did **not** reverse Route064's main sign. Restoring the entire Route006 mean really changes the divisor-supported Route063 picture: the complete bulk coefficient is

\[
W_{\rm high,\alpha}(m)+\mathfrak S(N)\mu(m),
\]

not a derivative-sized `log r` packet. Thus alpha-rough composites carry `+S(N)mu(m)`, while clean unique-small-prime complements carry `-log p-S(N)mu(r)`.

Two repairs should be made in the parent synthesis: restrict the unique-small pointwise asymptotic to the G106-valid `x_m` range (absorbing the `N^{o(1)}` remainder globally), and include the cutoff-dependent noncoprime deletion in the alpha-invariance subtraction. Neither repair reopens the hoped-for `log r` survivor or changes the global parity obstruction. Goldbach remains open.
