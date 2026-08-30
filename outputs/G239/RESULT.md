# G239 RESULT — hostile audit of Baker attachment to the Route106 giant-prime boundary

Date: 2026-08-30  
Durable child: `goldbach-g239-260830`  
Logical session: `s_c9e242d3c7655fd6550ab06c`

## Verdict

**PASS WITH A REQUIRED RESTORATION REPAIR.**

Baker's Theorem 2 really does control the **complete nonzero-frequency family** of the fixed-share ordinary largest-first Route106 block
\[
\sum_{m_1,m_2\le R}\mu(m_1)\mu(m_2)
\sum_{p_i\ {m prime},\ p_im_i\asymp C_i}
\sum_{p_1m_1b+p_2m_2d=N}\log b\log d,
\]
with
\[
R=\exp((\log\log(3N))^3),\qquad C_i=N^{t_i+o(1)},
\qquad \frac{17}{33}<t_i<\frac9{17},
\]
through the strict Baker polygon
\[
\boxed{
\frac{11}{10}T+\frac45S<1,
\qquad
T+\frac{11}{12}S<1,
}
\qquad T=\max(t_1,t_2),\ S=\min(t_1,t_2).
\]
In this particular corridor the second inequality is always stronger, so the exact covered region is equivalently
\[
\boxed{
\frac{17}{33}<t_i<\frac9{17},
\qquad
\max(t_1,t_2)+\frac{11}{12}\min(t_1,t_2)<1.
}
\]
For ordered exponents `S<=T` this is
\[
\boxed{
\frac{17}{33}<S<\frac{12}{23},
\qquad
S\le T<1-\frac{11}{12}S.
}
\]
The diagonal endpoint is `t=12/23`; as `S` tends to `17/33` from above, the limiting upper value of `T` is `19/36`.

The repair is important. Route115 says that after cancelling the nonprimitive phase the reduced modulus is still `N^{T+o(1)}`, and then treats `S<=T` as if this automatically supplied Baker's exact hypothesis `x<=2Q`. That is not literally sufficient when `t_1=t_2`: cancellation of a small factor as large as `R` can make the reduced modulus smaller than the opposite prime interval by a subpower factor. The transfer is nevertheless repairable with **no exponent loss** by using the two equivalent Poisson orientations and choosing the orientation after the small nonprimitive gcd is known. Details follow.

Goldbach remains **OPEN**.

---

## 1. Primitive reduction for distinct giant primes

Put
\[
c_1=p_1m_1,\qquad c_2=p_2m_2.
\]
For `p_1!=p_2`, the giant primes exceed `R`, hence
\[
(c_1,c_2)=(m_1,m_2)=:g.
\]
Write
\[
m_1=ga,\qquad m_2=gc,\qquad (a,c)=1.
\]
There are no solutions unless `g|N`. If `g|N`, with `n=N/g`, the equation becomes
\[
q_1b+q_2d=n,
\qquad
q_1=p_1a,
\quad
q_2=p_2c,
\quad
(q_1,q_2)=1.
\tag{1}
\]
Poisson in `d` gives reciprocal phase
\[
e_{q_1}(nh\,\overline{p_2c}).
\]
Outside the giant-prime exceptional cases below, `p_1\nmid Nh`; hence
\[
s_1:=(nh,q_1)=(nh,a)\mid a.
\]
Cancelling the nonprimitive phase gives the primitive modulus
\[
q_1'=\frac{q_1}{s_1}=p_1\frac{a}{s_1},
\tag{2}
\]
and a numerator coprime to `q_1'`. The inner prime `p_2` is automatically coprime to `q_1'` because `p_2>R` and `p_2!=p_1`.

The symmetric Poisson representation in `b` gives, analogously,
\[
s_2=(nh,c)\mid c,
\qquad
q_2'=p_2\frac{c}{s_2}.
\tag{3}
\]
The two Fourier representations are the same one-dimensional lattice Poisson expansion, with the usual reciprocal-phase identity; changing orientation only changes a harmless unit-modulus phase and the corresponding Fourier transform normalization.

Crucially,
\[
\boxed{
\frac{q_1'}{p_2}\frac{q_2'}{p_1}
=\frac{ac}{s_1s_2}\ge1.
}
\tag{4}
\]
Therefore at least one of the two reduced moduli is at least comparable to the opposite prime variable. A smooth two-way partition may be inserted so that on one part `p_2<=2q_1'`, while on the complementary part the transposed representation has `p_1<=2q_2'`. Baker's interval form (proof equation (3.1)) and partial summation absorb this extra fixed smooth partition.

This is the missing exact comparability argument in Route115.

---

## 2. Baker hypotheses after all small-factor restorations

For the first orientation the outer modulus has scale
\[
Q\asymp q_1'=N^{t_1+o(1)},
\]
and the inner prime has scale
\[
x\asymp p_2=N^{t_2+o(1)}.
\]
The second orientation exchanges the indices.

The upper condition `x<=2Q` is ensured by the orientation partition just described. The lower condition `Q^{1/2}<=x` follows uniformly because throughout the whole corridor
\[
\min(t_1,t_2)>\frac12\max(t_1,t_2)
\]
with a fixed exponent margin; the subpower factors `a,c,s_i,g<=R` cannot erase that margin.

For each fixed nonzero frequency and fixed small data, the map
\[
p_i\mapsto q_i'=p_i\cdot(\text{fixed integer }\le R)
\]
is injective. Baker already sums over **all** moduli in a dyadic interval, so restricting to these prime-times-small-factor moduli costs nothing. Repetitions of the same numerical outer modulus arising from different choices of `m_i,g,s_i` are handled by applying Baker separately to the small-data packets; their total multiplicity is `R^{O(1)}=N^{o(1)}`.

The `m_i`, gcd, nonprimitive-gcd, smooth/dyadic, and partial-summation restorations therefore contribute only
\[
R^{O(1)}(\log N)^{O(1)}=N^{o(1)}.
\tag{5}
\]

---

## 3. Poisson frequency multiplicity

Let the `d`-length be `D_2=N^{1-t_2+o(1)}`. Before phase reduction the primitive lattice modulus is
\[
q_1=p_1a=N^{t_1+o(1)}.
\]
The effective nonzero Fourier range is
\[
|h|\ll HN^\varepsilon,
\qquad
H\asymp\frac{q_1}{D_2}=N^{t_1+t_2-1+o(1)}.
\]
The Poisson amplitude contributes `D_2/q_1=H^{-1}`. Thus restoring the whole `h`-family costs no power of `N` beyond the standard Fourier-truncation/Baker epsilon loss:
\[
\frac{D_2}{q_1}\,H=1.
\tag{6}
\]
The same identity holds in the transposed orientation.

Small factors shared by `h` and `a` or `c` are exactly the `s_i` in (2)-(3); they do not create an additional frequency multiplicity. They only replace the Baker modulus by a small-factor quotient, already covered by (4)-(5).

---

## 4. Both Baker terms and the exact exponent region

Baker Theorem 2 states
\[
\sum_{q\sim Q}\max_{(A,q)=1}|S_q(A;x)|
\ll
\left(Q^{11/10}x^{4/5}+Qx^{11/12}\right)Q^\varepsilon
\]
for `Q^{1/2}<=x<=2Q`.

Taking the orientation with outer exponent `T` and inner exponent `S` gives, after (5)-(6),
\[
\boxed{
E_{\ne0}
\ll
N^{\frac{11}{10}T+\frac45S+o(1)}
+
N^{T+\frac{11}{12}S+o(1)}.
}
\tag{7}
\]
Hence fixed power saving is exactly the strict region
\[
\frac{11}{10}T+\frac45S<1,
\qquad
T+\frac{11}{12}S<1.
\tag{8}
\]

To compare the terms,
\[
\left(\frac{11}{10}T+\frac45S\right)
-
\left(T+\frac{11}{12}S\right)
=\frac{6T-7S}{60}.
\]
Across the present corridor,
\[
\frac ST>\frac{17/33}{9/17}=\frac{289}{297}>\frac67,
\]
so `6T-7S<0`. Thus the second Baker term is always the larger one here, and (8) is equivalent to
\[
\boxed{T+\frac{11}{12}S<1.}
\tag{9}
\]
The power-saving gap is
\[
\delta(t_1,t_2)=1-T-\frac{11}{12}S>0.
\]
All restoration factors are `N^{o(1)}`; for a fixed point in the strict region, Baker's arbitrary epsilon may be chosen smaller than the fixed gap, so
\[
E_{\ne0}=N^{1-\delta+o(1)}=o(N/\log N).
\]
At the boundary `T+11S/12=1`, the theorem's epsilon and polylogarithmic losses prevent the required little-o conclusion.

---

## 5. `p_1=p_2`, giant primes dividing `N`, and other exceptional cases

### Equal giant prime
If `p_1=p_2=p`, then the original equation forces `p|N`. Since every giant prime in this corridor is `>N^{1/2+o(1)}`, there is at most one such `p`. After dividing by `p`, the remaining additive scale is `N/p=N^{1-t+o(1)}`. Summing trivially over `m_1,m_2<=R` and the remaining lattice points gives
\[
\ll R^{O(1)}N^{1-t}(\log N)^{O(1)}
\le N^{16/33+o(1)},
\]
which is power-negligible compared with `N/log N`.

### A giant prime dividing `N` off the diagonal
Suppose `p_1|N` and `p_1!=p_2`. Reducing the original equation modulo `p_1` forces `p_1|d`, because `p_2m_2` is coprime to `p_1`. But
\[
d=N^{1-t_2+o(1)}<N^{t_1-o(1)}\asymp p_1
\]
since `t_1+t_2>1`. Hence there are no central off-diagonal solutions for large `N`. The same argument applies with the indices exchanged.

### Giant prime dividing `h`
The Fourier range exponent is `t_1+t_2-1`, which is strictly smaller than either giant-prime exponent because each `t_i<1`. Hence, after taking the usual small Fourier-truncation epsilon, `|h|<p_i`; a nonzero `h` cannot be divisible by a giant prime. This leaves only the small gcds `s_i` already treated above.

---

## 6. The zero frequency is separate

**Baker says nothing about `h=0`.** The local zero mode is generally `N`-scale before the signed `m_1,m_2` shell is recombined, so it cannot be discarded termwise.

I separately checked Route115's zero-mode mechanism against the hostile-certified Route100 kernels. For distinct giant primes the zero density contains
\[
\frac{N}{p_1p_2[m_1,m_2]}
\]
with the two logarithmic physical weights. Prime harmonic summation turns the prime variables into a smooth factor
\[
\frac{L^2}
{(\log(C_1u)-\log m_1)(\log(C_2v)-\log m_2)}.
\]
Expanding this only through first order in `log m_i/L` produces constant and linear combinations of `K_{00},K_{10},K_{01}`, all `O_A(L^{-A})` by Route100. The remaining quadratic Taylor error is bounded absolutely by
\[
\frac{(\log R)^2}{L^2}
\sum_{m_1,m_2\le R}
\frac{(m_1,m_2)}{m_1m_2}
\ll
\frac{(\log R)^5}{L^2}.
\]
Since `log R=(loglog N)^3`,
\[
N\frac{(\log R)^5}{L^2}=o(N/L).
\]
The macroscopic prime PNT errors remain arbitrary-log small after the same absolute reciprocal-`m` mass is summed. Thus, **separately from Baker and conditional only on the already certified Route100 kernel estimates**, the complete signed `h=0` shell of this fixed smooth block is indeed `o(N/L)`. The equal-prime diagonal is covered by the negligible estimate above.

This zero-mode conclusion is not used to justify (7), and no termwise zero-mode smallness is asserted.

---

## 7. Primary-source check

I independently opened the cached publisher PDF

`outputs/G206/sources/baker_2012_prime_kloosterman.pdf`

and verified:

- Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156 (2012), Theorem 2;
- hypothesis `Q^{1/2}<=x<=2Q`;
- bound `Q^{11/10}x^{4/5}+Qx^{11/12}` times `Q^epsilon`;
- proof equation (3.1), which states the same bound for the short interval sum `S_q(a;x,beta)` and is the input needed for smooth partial summation.

PDF SHA-256:

`2B1B0690E08489B077BB632FEF2D6EA777EBE6684DC02EFE5D6AF9E67127CBDA`.

---

## Final classification

| Item | G239 verdict |
|---|---|
| Baker primary theorem/hypotheses | **independently verified** |
| Complete outer modulus family | **yes; built into Baker Theorem 2** |
| Restore `m_1,m_2` | **yes, `R^{O(1)}=N^{o(1)}` cost** |
| `gcd(m_1,m_2)` reduction | **exact; no solutions unless `g|N`** |
| Nonprimitive phase | **repair required; cancel small gcd and use two Poisson orientations** |
| Baker upper hypothesis after cancellation | **not automatic in Route115 as written; repaired with no exponent loss** |
| Baker lower hypothesis | **uniformly satisfied by the corridor** |
| Frequency family | **prefactor cancels frequency count; only epsilon/polylog loss** |
| Repeated outer moduli | **only `R^{O(1)}` restoration multiplicity** |
| `p_1=p_2` | **power-negligible, forces `p|N`** |
| `p_i|N`, off diagonal | **no central solutions for large `N`** |
| small factors shared by `h` | **absorbed into reduced modulus; no new exponent** |
| exact off-zero bound | `N^{max(E_1,E_2)+o(1)}` |
| exact corridor region | `T+11S/12<1` |
| `h=0` | **separate; not Baker; signed shell is `o(N/L)` using Route100 kernels** |
| Goldbach conjecture | **OPEN** |
