# G240 RESULT — hostile zero-mode recombination for the Route106 giant-prime boundary

Date: 2026-08-30  
Durable child: `goldbach-g240-260830`  
Logical session: `s_f44348091458754dd60c1d54`

## Verdict

**PASS for the requested `h=0` problem, with an important correction to the naive cancellation story.**

For every fixed smooth largest-first Route106 central block in a compact two-dimensional exponent region
\[
(t_1,t_2)\in K\Subset (17/33,9/17)^2,
\]
with
\[
R=\exp((\log\log(3N))^3),\qquad C_i=N^{t_i+o(1)},
\]
the complete Poisson zero mode, after the two small Möbius cofactors are kept coupled, satisfies
\[
\boxed{Z_0(N)=o(N/\log N)}
\]
uniformly on `K` and on fixed compact additive-share supports.

It is **not** correct to explain this by freezing the two giant-prime harmonic densities and invoking `K00`. That would miss the first-order dependence of
\[
\frac1{\log(C_i u_i/m_i)}
\]
on `m_i`. The product of the two first Taylor terms differentiates both reciprocal-zeta zeros and revives the Route100 double-log residue. More precisely, the zero mode has a genuine sub-target singular-series term
\[
\boxed{
Z_0(N)=N\,\mathfrak S(N)\,I_N+o(N/\log^2N),
}
\tag{G240.1}
\]
where the explicit fixed-share functional `I_N` is of size `O(log^{-2}N)`. Thus
\[
Z_0(N)\ll \frac{N\mathfrak S(N)}{\log^2N}+o(N/\log^2N)
=o(N/\log N),
\]
since `mathfrak S(N) << loglog(3N)`.

If the normalized smooth profile is fixed as `N` varies and `log C_i=t_i log N+o(log N)`, then
\[
\boxed{
I_N=\frac1{\log^2N}
\left(
\frac{(1-t_1)(1-t_2)}{t_1^2t_2^2}\,J_\Psi+o(1)
\right),
}
\tag{G240.2}
\]
with
\[
J_\Psi=\iiint \Psi(u_1,u_2,v)\,\frac{du_1}{u_1}\frac{du_2}{u_2}\,dv.
\]
This is the precise mixed singular-series coefficient for the normalized central block.

The `p_1=p_2` diagonal is power-negligible, all `gcd(m_1,m_2)>1` layers are retained exactly through the condition `g|N`, and fixed-share endpoints introduce no extra main.

A separate restoration check against Baker's primary Theorem 2 gives the natural two-dimensional off-zero region
\[
\boxed{
 t_+ + \frac{11}{12}t_-<1,
\qquad t_+=\max(t_1,t_2),\quad t_-=\min(t_1,t_2),
}
\tag{G240.3}
\]
inside the Route106 corridor; the other Baker term imposes
\[
\frac{11}{10}t_+ + \frac45t_-<1,
\]
but is weaker throughout this corridor. On the diagonal, (G240.3) is `t<12/23`, exactly Route114/G206. Restoring `m_i`, gcd reductions, frequencies, smooth partitions, and exceptional target primes costs only `N^{o(1)}log^{O(1)}N` on compact subsets. Therefore the G240 zero mode creates no obstruction to deleting a Baker-covered central block at the `o(N/log N)` scale. The full off-zero transfer should nevertheless remain subject to its independent hostile audit rather than being inferred merely from G240.

Goldbach remains **OPEN**.

---

## 1. Exact zero-mode density, including nonprimitive layers

Write
\[
c_i=p_i m_i,
\qquad m_i\le R,
\]
with `mu(m_i) != 0`. In the largest-first macroscopic boundary, the giant primes satisfy `p_i>R` for large `N`.

First take `p_1 != p_2`. Then neither giant prime can divide the opposite small cofactor, and therefore
\[
\gcd(c_1,c_2)=\gcd(m_1,m_2)=:g.
\tag{1.1}
\]
Because the `m_i` are squarefree on Möbius support, writing
\[
m_1=ga_0,\qquad m_2=gc_0
\]
makes `g,a_0,c_0` pairwise coprime. The physical equation
\[
p_1m_1b+p_2m_2d=N
\tag{1.2}
\]
has a solution only if
\[
\boxed{g\mid N.}
\tag{1.3}
\]
After division by `g`, Poisson summation in `d` uses modulus
\[
q_0=p_1a_0=p_1m_1/g.
\]
Its exact zero frequency has lattice density
\[
\frac1{q_0}=\frac g{p_1m_1}=\frac g{c_1}.
\tag{1.4}
\]
There is no `1/phi(q_0)` factor.

Let `y=c_2d`. Since `dd=dy/c_2`, the zero-mode measure becomes
\[
\boxed{
\frac g{c_1}\,dd
=\frac g{c_1c_2}\,dy
=\frac{dy}{[c_1,c_2]}.
}
\tag{1.5}
\]
For distinct giant primes this factors exactly as
\[
\boxed{
\frac{1_{g\mid N}}{[c_1,c_2]}
=\frac1{p_1p_2}\,
\frac{1_{g\mid N}}{[m_1,m_2]}
}
\tag{1.6}
\]
for the full pair sum.

Thus the requested nonprimitive layers are not an error term. The target-dependent indicator `1_{g|N}` remains attached to the coupled double Möbius kernel and is precisely the same gcd structure as Route100/G170/G171.

---

## 2. Fixed-share smooth form

After the change of variable `y=Nv`, put
\[
u_i=\frac{c_i}{C_i}=\frac{p_im_i}{C_i}.
\]
The fixed smooth central localizers can be collected into a uniformly smooth compactly supported function
\[
\Psi(u_1,u_2,v),
\]
with `u_i` bounded above and below by fixed positive constants and `v` supported in a fixed compact subinterval of `(0,1)`.

The physical logarithms are
\[
B_1(u_1,v)=\log\frac{N(1-v)}{C_1u_1},
\qquad
B_2(u_2,v)=\log\frac{Nv}{C_2u_2}.
\tag{2.1}
\]
Uniformly on the central support,
\[
B_i=O(\log N),
\qquad
\frac{B_i}{\log N}=1-t_i+o(1).
\tag{2.2}
\]
Combining (1.5) with the two physical logarithms gives the exact continuous zero-mode form before the giant-prime sums are evaluated.

---

## 3. Giant-prime PNT gives harmonic denominators, not constants

For fixed `m<=R` and a fixed smooth compact prime-shell weight, the strong prime number theorem gives uniformly in the present macroscopic range
\[
\sum_p \frac1p\,\Phi(pm/C)
=
\int \Phi(u)\frac{du}{u\log(Cu/m)}
+O_A((\log N)^{-A})
\tag{3.1}
\]
for every fixed `A`, after allowing the harmless subpower family of `m` values. The actual PNT error is much smaller than every power of `log N` because `p=N^{t+o(1)}` with fixed `t>1/2`.

Applying (3.1) twice to (1.6) gives
\[
Z_0^{\ne\mathrm{diag}}
=
N\iiint
\Psi B_1B_2\,
\mathcal A_N(\lambda_1,\lambda_2)
\frac{du_1}{u_1}\frac{du_2}{u_2}\,dv
+O_A(N(\log N)^{-A}),
\tag{3.2}
\]
where
\[
z_i:=\log\frac R{m_i},
\qquad
\lambda_i:=\log\frac{C_i u_i}{R},
\tag{3.3}
\]
and
\[
\boxed{
\mathcal A_N(\lambda_1,\lambda_2)
=
\sum_{\substack{m_1,m_2\le R\\(m_1,m_2)\mid N}}
\frac{\mu(m_1)\mu(m_2)}{[m_1,m_2]}
\frac1{(\lambda_1+z_1)(\lambda_2+z_2)}.
}
\tag{3.4}
\]
Because `lambda_i+z_i=log(C_i u_i/m_i)`, this is exact at the PNT-main level.

Equation (3.4) answers one of the main G240 questions affirmatively:

> after summing the giant primes by PNT, the coefficient is a smooth two-variable perturbation of the exact Route100 reciprocal-lcm Möbius kernel. It is not a product of two one-variable sums and must not be factored.

---

## 4. The hostile Taylor check: `K11` survives

Let
\[
K_{ab}(R;N)
:=
\sum_{\substack{m_1,m_2\le R\\(m_1,m_2)\mid N}}
\frac{\mu(m_1)\mu(m_2)}{[m_1,m_2]}
\left(\log\frac R{m_1}\right)^a
\left(\log\frac R{m_2}\right)^b.
\tag{4.1}
\]
Route100, with the G170/G171/G217 shrinking-contour repairs, gives
\[
K_{11}=\mathfrak S(N)+O_A(L^{-A}),
\tag{4.2}
\]
\[
K_{00},K_{10},K_{01}=O_A(L^{-A}),
\tag{4.3}
\]
for every fixed `A`, where `L=log N`.

The same actual shrinking contour also gives
\[
\boxed{K_{20},K_{02}=O_A(L^{-A}).}
\tag{4.4}
\]
For example, the Perron kernel for `K20` is proportional to `1/(s^3t)`. In
\[
F_N(s,t)=\zeta(1+s)^{-1}\zeta(1+t)^{-1}H_N(s,t),
\]
the factor `zeta(1+t)^{-1}/t` is analytic at `t=0`; shifting the `t` contour first crosses no residue. The remaining integral has the same `R^{-delta}` zero-free saving, with only polynomial logarithmic loss. `K02` is symmetric. As in G217, this must be done with finite Perron and on the actual shrinking contours; a fixed negative strip is not a valid uniform substitute.

Now `z_i<=log R=o(L)` and `lambda_i\asymp L` uniformly. Expanding through quadratic order,
\[
\frac1{\lambda_i+z_i}
=
\frac1{\lambda_i}
-
\frac{z_i}{\lambda_i^2}
+
\frac{z_i^2}{\lambda_i^3}
+O\left(\frac{z_i^3}{L^4}\right).
\tag{4.5}
\]
The constant, single-linear, and pure-quadratic terms are killed by (4.3)-(4.4). The product of the two linear terms is **positive** and gives
\[
\frac{K_{11}}{\lambda_1^2\lambda_2^2}
=
\frac{\mathfrak S(N)}{\lambda_1^2\lambda_2^2}
+O_A(L^{-A-4}).
\tag{4.6}
\]

For the higher mixed terms no extra residue analysis is needed. The crude absolute kernel satisfies
\[
\sum_{m_1,m_2\le R}\frac{(m_1,m_2)}{m_1m_2}
\ll (\log R)^3,
\tag{4.7}
\]
so
\[
|K_{ab}|\ll (\log R)^{a+b+3}.
\tag{4.8}
\]
Since `log R=(loglog(3N))^3`, terms such as `K12/L^5`, `K21/L^5`, and the cubic Taylor remainders are `o(L^{-4})`. Consequently
\[
\boxed{
\mathcal A_N(\lambda_1,\lambda_2)
=
\frac{\mathfrak S(N)}{\lambda_1^2\lambda_2^2}
+o(L^{-4})
}
\tag{4.9}
\]
uniformly on the fixed compact block.

This is the central G240 point. Freezing the prime harmonic weights at `1/(t_1L t_2L)` would see only `K00` and incorrectly suggest arbitrary-log smallness. The first derivative in **both** prime harmonic densities supplies exactly the two logarithmic cutoff factors required to expose the reciprocal-zeta double residue.

---

## 5. Exact surviving zero-mode functional

Substitute (4.9) into (3.2). Define
\[
\boxed{
I_N
:=
\iiint
\Psi(u_1,u_2,v)
\frac{B_1(u_1,v)B_2(u_2,v)}
{\lambda_1(u_1)^2\lambda_2(u_2)^2}
\frac{du_1}{u_1}\frac{du_2}{u_2}\,dv.
}
\tag{5.1}
\]
Then
\[
Z_0^{\ne\mathrm{diag}}
=N\mathfrak S(N)I_N+o(N/L^2).
\tag{5.2}
\]
Since `B_1B_2=O(L^2)` and `lambda_1^2lambda_2^2\asymp L^4`,
\[
I_N=O(L^{-2}).
\tag{5.3}
\]
This proves the required target estimate
\[
Z_0^{\ne\mathrm{diag}}
=O(N\mathfrak S(N)L^{-2})+o(NL^{-2})
=o(N/L).
\tag{5.4}
\]

If the scaled profile `Psi` is fixed and `log C_i=t_iL+o(L)`, then uniformly on its compact support
\[
\frac{B_1}{L}\to1-t_1,
\qquad
\frac{\lambda_1}{L}\to t_1,
\]
and similarly on side 2. Dominated convergence gives (G240.2).

Thus there is a real singular-series main, but it is smaller than the Goldbach target by one full logarithm.

---

## 6. Diagonal `p_1=p_2`, target primes, and endpoints

### 6.1 Common giant prime

If `p_1=p_2=p`, then
\[
p(m_1b+m_2d)=N,
\]
so necessarily `p|N`. In the present corridor `p>N^{1/2+delta}` up to a subpower factor, for some fixed `delta>0` on every compact exponent set, and therefore at most one such giant prime can divide `N`.

For that one prime, a crude bound over `m_1,m_2<=R` and the one-dimensional solution lattice gives
\[
Z_{0,\mathrm{diag}}
\ll R^{O(1)}\frac NpL^2
=N^{1-t_{\min}+o(1)}L^2
=o(N/L).
\tag{6.1}
\]
So the diagonal is power-negligible. Removing it from the two independent prime PNT sums also costs only a power-negligible reciprocal-square prime contribution.

### 6.2 Giant primes dividing `N`

For `p_1!=p_2`, a giant prime may divide `N` without changing (1.1): the gcd is still exactly the small `g`. Such target primes are at most `O(1)` in the macroscopic range and are harmless in the zero-mode PNT bookkeeping. They matter only as exceptional noncoprime phases in the off-zero Baker step, where they are removed separately.

### 6.3 Fixed-share endpoints

The central support has `v` bounded away from `0,1`, and `t_i<1`, so
\[
b\asymp N^{1-t_1},\qquad d\asymp N^{1-t_2}
\]
tend to infinity. Hence `b=1` and `d=1` do not occur. Smooth prime-shell and additive-share endpoints have no sharp half-weight main. If these blocks are later completed into global additive collars, the Route100/G170 boundary-corrector bookkeeping must be restored; that global completion is outside the G240 central fixed-share problem.

---

## 7. Baker restoration ledger and the two-dimensional covered region

G240 is a zero-mode task, but its final sentence asks that any combination with the off-zero estimate restore every family factor. I therefore rechecked the exponent ledger directly against Baker 2012 rather than multiplying the G206 diagonal statement by analogy.

For fixed `m_1,m_2`, put `g=(m_1,m_2)` and orient Poisson so that `t_+=max(t_1,t_2)` is the outer side. After division by `g`, the outer primitive modulus has the form
\[
q_0=p_+\frac{m_+}{g}=N^{t_++o(1)}.
\tag{7.1}
\]
The inner prime has size
\[
x=p_-=N^{t_-+o(1)}.
\tag{7.2}
\]
Because `m_- >= g`, the inner prime is never polynomially larger than the outer modulus, and throughout the Route106 corridor `x>=q_0^{1/2+delta}` up to subpower factors.

For a nonzero Poisson frequency `h`, the phase is, schematically,
\[
e_{q_0}(A_h\overline{p_-}).
\]
Any common divisor of `A_h` with the small factor `m_+/g` can be divided from the modulus, changing it only by `R^{O(1)}`. The giant outer prime cannot divide a nonzero relevant `h` because the Fourier length is
\[
H\asymp \frac{q_0}{D_-}
=\frac{C_+C_-}{gN}
=N^{t_++t_--1+o(1)}/g
\ll p_+.
\tag{7.3}
\]
The only remaining giant noncoprime exception is `p_+|N`, and there are at most `O(1)` such primes; they are power-negligible.

For each fixed small-parameter packet, Baker Theorem 2 may therefore be applied to the restricted outer modulus set. Its complete-modulus average is
\[
Q^{11/10}x^{4/5}+Qx^{11/12},
\tag{7.4}
\]
and the proof's equation (3.1) gives the same estimate on fixed relative prime intervals, allowing the smooth prime weights by partial summation.

The Poisson Fourier prefactor is `D_-/q_0`, while the number of relevant frequencies is `H=q_0/D_-` up to smooth/polylogarithmic tails. Thus
\[
\frac{D_-}{q_0}\,H=1
\tag{7.5}
\]
at the power scale: restoring frequencies does not add a positive exponent. Summing all `m_i<=R`, gcd splits, small phase divisors, and the bounded smooth/dyadic partition costs at most
\[
R^{O(1)}L^{O(1)}=N^{o(1)}.
\tag{7.6}
\]
Therefore the two Baker terms are power-saving precisely when
\[
\frac{11}{10}t_+ + \frac45t_-<1,
\tag{7.7}
\]
\[
t_+ + \frac{11}{12}t_-<1.
\tag{7.8}
\]
Inside `(17/33,9/17)^2`, (7.8) is the stronger inequality, because
\[
\left(t_++\frac{11}{12}t_-\right)
-
\left(\frac{11}{10}t_++\frac45t_-\right)
=-\frac{t_+}{10}+\frac{7t_-}{60}>0.
\tag{7.9}
\]
Thus the natural two-dimensional Baker region is (G240.3). At `t_1=t_2=t`, it becomes `23t/12<1`, namely `t<12/23`.

On every compact subset of (G240.3), the off-zero estimate has a fixed power margin; (7.6) is absorbable. Adding the G240 zero mode therefore still gives `o(N/L)` for the complete smooth central block. Because the sibling G239 task was specifically commissioned as an independent hostile audit of this off-zero transfer, the parent should use G239 as the independent promotion check for the full-block statement rather than treating the present zero-mode analysis as a substitute for that audit.

---

## 8. Claim classification

| Claim | G240 status |
|---|---|
| exact zero-mode Poisson density `g/c1` | **proved exact** |
| product-coordinate density `1/[c1,c2]` | **proved exact** |
| for `p1!=p2`, `gcd(c1,c2)=gcd(m1,m2)` | **proved exact in the largest-first range** |
| nonprimitive condition `g|N` | **retained exactly** |
| giant-prime PNT harmonic weight `1/log(C_i u_i/m_i)` | **proved from standard strong PNT with smooth partial summation** |
| PNT-reduced coefficient is a smooth perturbation of Route100 lcm kernel | **yes, exact at PNT-main level** |
| freezing prime densities and using only `K00` | **invalid / misses the leading mixed term** |
| `K11` mixed term | **survives and equals `mathfrak S(N)`** |
| `K20,K02` | **no-residue, arbitrary-log small on the actual shrinking contour** |
| zero mode arbitrary-log small | **false in general** |
| zero mode `o(N/log N)` | **proved uniformly on fixed compact central regions** |
| leading zero-mode functional | **`N mathfrak S(N) I_N` with `I_N=O(log^-2 N)`** |
| common giant-prime diagonal | **power-negligible** |
| fixed-share endpoint main | **none** |
| two-dimensional Baker exponent ledger | **(7.7)-(7.8), with (7.8) dominant in Route106 corridor** |
| full Baker transfer independent hostile certification | **to be cross-checked with sibling G239 before parent promotion** |
| Goldbach conjecture | **OPEN** |

## Sources independently checked

Project sources read directly: protocol; Routes100, 103, 106, 114; G170, G171, G206, G217, G227, G230; and the exact sibling G239 task specification.

Primary source checked directly: Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), Theorem 2 and proof equation (3.1). Cached primary PDF SHA-256:

`2B1B0690E08489B077BB632FEF2D6EA777EBE6684DC02EFE5D6AF9E67127CBDA`

Detailed provenance, derivation, and failure-mode ledger are in `outputs/G240/TRACE.md`.
