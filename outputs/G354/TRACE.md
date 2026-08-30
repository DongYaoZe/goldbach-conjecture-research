# G354 TRACE — primary-source Baker audit for Route139 and the 13/24 ledger

Date: 2026-08-30
Durable child: `goldbach-g354-260830`
Logical session: `s_779a7e774aa0f9fb0a1ce415`
Status: independent hostile audit; Goldbach remains OPEN.

## 0. Protocol / isolation

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G354.md`;
- current synthesis Routes135–139, including both Route139 notes;
- Route125 only to recover the already-certified inherited Poisson phase and normalization;
- Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), from the cached primary PDF text at `outputs/G206/sources/baker_2012.txt` / PDF sibling.

I did **not** read G351 or G352 `RESULT.md`/`TRACE.md`, as explicitly forbidden by the task.

All child-owned writes are under `outputs/G354`. No Lean/lake and no push.

## 1. Primary theorem exactly as used

Baker defines
\[
S_q(a;x)=\sum_{x<p\le 2x\atop (p,q)=1} e_q(a\bar p),
\qquad (a,q)=1.
\]

**Baker 2012, Theorem 2, p.352** states
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
\bigl(Q^{11/10}x^{4/5}+Qx^{11/12}\bigr)Q^\varepsilon,
\tag{T2}
\]
for
\[
Q^{1/2}\le x\le 2Q.
\tag{B-range}
\]
The averaging variable is the modulus `q`. The phase numerator may vary arbitrarily with `q` because the theorem places `max_{(a,q)=1}` inside the modulus sum.

The theorem is not pointwise in `q`; Route139 is allowed to use it because the Route125 box already sums over the outer modulus variable `a_0`. Fixed target `N` is untouched.

### Short/smooth interval form from the proof

On p.362 Baker introduces
\[
S_q(a;x,\beta)=\sum_{x<p\le(1+\beta)x}e_q(a\bar p),
\qquad 0<\beta\le1,
\]
and equation (3.1) is exactly the same RHS as (T2). The proof on pp.362–364 treats the interval `K=(x,(1+\beta)x]` through Heath–Brown Type I/II sums. The displayed estimates depend on the scale `x,Q`, not on a lower bound for the interval length. Thus the proof supplies the cumulative short-interval bound needed for Abel summation on any fixed dyadic prime block.

Consequently, for a fixed smooth weight `W` supported in `[1,2]`, or for a family of such weights with uniformly polylogarithmic total variation,
\[
\sum_{q\sim Q}\max_{(a,q)=1}
\left|\sum_p W(p/P)e_q(a\bar p)\right|
\ll L^{O(1)}
\bigl(Q^{11/10}P^{4/5}+QP^{11/12}\bigr)Q^\varepsilon
\tag{B-smooth}
\]
whenever `Q^{1/2}<=P<=2Q`. The `log p/log(rp)` prime-peel factor and the inherited fixed smooth/Mellin amplitudes have this admissible variation after Route125 separation.

## 2. Exact Route139 arithmetic before Baker

The lifted Route125 box is
\[
\mathcal S
=-\sum_{ab+mf=N}\mu(a)\kappa(m)
\frac{\log b\,\log f}{\log(mf)}W,
\qquad \kappa=\mu*\mu.
\tag{2.1}
\]

Let
\[
g=(a,m),\qquad a=ga_0,\qquad m=gm_0,\qquad (a_0,m_0)=1.
\]
Since `mu(a) != 0`, `a` is squarefree. Since `kappa(m) != 0`, `m` is cube-free. Write uniquely
\[
g=hg_1,\qquad m_0=hm_1,
\]
so
\[
m=h^2g_1m_1=g h m_1.
\]
Write the residual cube-free factor uniquely as
\[
m_1=u v^2,\qquad (u,v)=1,
\]
with `u,v` squarefree. Then
\[
m=g h u v^2,
\qquad
\kappa(m)=\kappa(g_1)\kappa(u).
\tag{2.2}
\]
For squarefree `u>1`,
\[
\kappa(u)
=-\frac{2}{\log u}\sum_{p\mid u}\kappa(u/p)\log p.
\tag{2.3}
\]
Put `u=rp` in one dyadic peeled-prime block.

The inherited nonzero Poisson phase is
\[
e_{a_0}\!\left((N/g)j\,\overline{m_0}\right)
=
e_{a_0}\!\left((N/g)j\,\overline{h r v^2}\,\bar p\right).
\tag{2.4}
\]
All factors `h,r,v,p` are coprime to `a_0` because they divide `m_0` and `(a_0,m_0)=1`.

## 3. The primitivity correction

Baker requires a primitive phase numerator. The numerator in (2.4) need not be primitive modulo `a_0`.

Let
\[
d=\gcd((N/g)j,a_0),
\qquad a_0=dq.
\tag{3.1}
\]
The inverse factor `\overline{h r v^2}` is a unit modulo `a_0`, so it does not alter this gcd. Write the full numerator as `dK_1`; then
\[
(K_1,q)=1.
\]
For every prime `p` in the block, `(p,a_0)=1`, hence `(p,q)=1`, and exactly
\[
e_{a_0}(dK_1\bar p)=e_q(K_1\bar p).
\tag{3.2}
\]
Therefore the **true Baker modulus is the descended modulus**
\[
\boxed{q=a_0/d},
\tag{3.3}
\]
not `a_0` unless `d=1`.

This is the one correction needed to the informal Route139 statement. The Baker window must be imposed relative to the descended dyadic scale `Q`, i.e.
\[
\boxed{Q^{1/2}\le P\le2Q},
\qquad Q\asymp A/(gd).
\tag{3.4}
\]
A block with `P` in the old `a_0`-window but `P>2q` after descent is not licensed by Theorem 2 and belongs to the complement of this Baker component.

### Descent family count

For fixed `g,j,N`, every possible `d` in (3.1) divides `(N/g)j`. Thus
\[
\#\{d\}\le \tau((N/g)j)=N^{o(1)}
\]
uniformly in the material frequency range. We may split by `d` at subpolynomial cost.

For fixed `d`, the map `a_0=dq` is injective, and all inherited restrictions (squarefree `a_0`, coprimalities, fixed-`N` conditions, dyadic subfamilies) merely select an arbitrary subset of `q\sim Q`. Since Baker bounds the sum of nonnegative maxima over **all** `q\sim Q`, any such restriction is legal.

The primitive numerator `K_1` may depend on `q`; Baker's inner `max` explicitly permits this.

## 4. Frequency normalization

Let `F` be the smooth `f`-length. In the central Route125 box, `MF\asymp N`. Poisson summation in the progression modulo `a_0` contributes
\[
\frac{F}{a_0}
\]
and material nonzero frequencies satisfy
\[
|j|\ll L^C\frac{a_0}{F}.
\]
Hence the frequency family count is
\[
J\asymp L^{O(1)}\frac{a_0}{F}
\asymp L^{O(1)}\frac{AM}{gN},
\tag{4.1}
\]
and
\[
\boxed{(F/a_0)J=L^{O(1)}}.
\tag{4.2}
\]
After descent `a_0=dq`, this remains `(F/(dq))*(dq/F)=1` on each dyadic block. Thus there is no missing polynomial frequency factor and no extra polynomial gain: the Poisson prefactor and the number of material frequencies cancel.

The zero mode is not touched here; Route135 has already closed it and G354 does not reopen it.

## 5. Full family restoration

Use power scales
\[
A=N^\alpha,\quad M=N^\beta,\quad
 g=N^\delta,\quad h=N^\eta,\quad
 v=N^\nu,\quad r=N^\rho,\quad
 d=N^\sigma,\quad p=N^\tau.
\]
Since
\[
m=g h r p v^2,
\]
we have
\[
\tau=\beta-\delta-\eta-2\nu-\rho.
\tag{5.1}
\]
The descended Baker modulus has exponent
\[
Q=N^{\alpha-\delta-\sigma}.
\tag{5.2}
\]

After the Poisson/frequency cancellation, Baker already sums the full modulus and prime families. The remaining polynomial family restoration is:

- `v`: `V=N^nu` possibilities;
- `r`: `sum_{r~R}|kappa(r)| << R log R`, hence `R=N^rho` up to logarithms.

The `g,h` choices are divisor strata of the fixed target/gcd architecture and cost `N^{o(1)}`; `kappa(g_1)` also costs only `N^{o(1)}`. Dyadic decompositions, Mellin modes and `d`-splits are logarithmic/subpolynomial.

Thus Baker term 1 contributes
\[
VR\,Q^{11/10}P^{4/5}N^{o(1)},
\]
and term 2 contributes
\[
VR\,Q P^{11/12}N^{o(1)}.
\]
Using (5.1)–(5.2) gives the independently derived descended exponents
\[
\boxed{
E_{B,1}(\sigma)=
\frac{11}{10}\alpha+\frac45\beta
-\frac{19}{10}\delta-\frac45\eta-\frac35\nu
+\frac15\rho-\frac{11}{10}\sigma,
}
\tag{5.3}
\]
\[
\boxed{
E_{B,2}(\sigma)=
\alpha+\frac{11}{12}\beta
-\frac{23}{12}\delta-\frac{11}{12}\eta-\frac56\nu
+\frac1{12}\rho-\sigma.
}
\tag{5.4}
\]
Setting `sigma=0` recovers exactly Route139's displayed `E_B1,E_B2`.

## 6. Optimization and the 13/24 wall

Baker's exact dyadic range is
\[
\frac12(\alpha-\delta-\sigma)
\le \tau
\le \alpha-\delta-\sigma
\tag{6.1}
\]
at the power level (`P<=2Q` changes no exponent).

Both (5.3) and (5.4) increase with `rho`. Since `tau` decreases when `rho` increases, the best Baker block takes the largest allowed peeled prime,
\[
P\asymp Q,
\qquad \tau=\alpha-\delta-\sigma.
\]
Then
\[
\rho=\beta-\alpha-\eta-2\nu+\sigma
\tag{6.2}
\]
and
\[
\boxed{
E_{B,1}^{\rm opt}
=\beta+\frac9{10}\alpha
-\frac{19}{10}\delta-\eta-\nu-\frac9{10}\sigma,
}
\tag{6.3}
\]
\[
\boxed{
E_{B,2}^{\rm opt}
=\beta+\frac{11}{12}\alpha
-\frac{23}{12}\delta-\eta-\nu-\frac{11}{12}\sigma.
}
\tag{6.4}
\]
Every positive `delta,eta,nu,sigma` improves the bound. The worst layer is therefore
\[
\delta=\eta=\nu=\sigma=0.
\]
There
\[
E_{B,1}^{\rm opt}=\beta+\frac9{10}\alpha,
\qquad
E_{B,2}^{\rm opt}=\beta+\frac{11}{12}\alpha.
\tag{6.5}
\]
At `alpha=1/2`, power saving against the `N` scale requires
\[
\beta<1-\frac9{20}=\frac{11}{20}
\]
from term 1 and
\[
\boxed{\beta<1-\frac{11}{24}=\frac{13}{24}}
\tag{6.6}
\]
from term 2. Since `13/24 < 11/20`, term 2 binds.

Thus `13/24` is not created by a forgotten Poisson frequency factor or by using the wrong modulus normalization. It is the genuine boundary obtained by balancing Baker's `Q P^{11/12}` term against the residual `r`-family when `P` is pushed to the largest legal primitive modulus scale.

Nonprimitive descent makes the optimized exponents *smaller* by `9 sigma/10` and `11 sigma/12`; it cannot create a worse wall than the primitive layer.

## 7. What is and is not certified

Certified by this audit (`proved_lemma` + `literature` input):

1. Baker Theorem 2 maps legally to any fixed-`N` Route139 peeled-prime block **whose prime window is defined after full phase descent** by (3.4).
2. Arbitrary restrictions of the outer descended modulus family are harmless.
3. Smooth prime weights are legal via Baker's own short-interval proof form and partial summation.
4. The Poisson prefactor/frequency normalization is correct.
5. The generic exponents (5.3)–(5.4) and optimized exponents (6.3)–(6.4) are correct.
6. The primitive `A~N^(1/2)` component boundary is genuinely `beta=13/24`.

Not certified / still open:

- the giant-prime peel complement;
- the all-small-prime peel complement;
- blocks whose old `a_0`-window ceases to be Baker-admissible after nonprimitive descent;
- recombination of these complements into a complete Route125/H5 exterior-box theorem.

Therefore one must **not** state that Route139 proves the whole box for `M<N^(13/24)`. It proves a corrected Baker-accessible arithmetic component crossing the complete BC wall `10/19`.

## 8. Exact checker

`baker_ledger_check.py` verifies:

- the squarefree prime-peel coefficient identity on 305 squarefree `u<500`;
- exact phase descent (3.2) in 107,070 finite `(a0,K,p)` cases;
- the rational coefficient algebra for (5.3)–(5.4);
- the optimized formulas (6.3)–(6.4);
- the square-root thresholds `11/20` and `13/24` and that `13/24` is binding.

Output is preserved in `baker_ledger_check.txt`.

This computation is evidence/checking only; the phase-descent and exponent statements above have exact algebraic proofs.

## 9. Primary-source ledger

Roger C. Baker, “Kloosterman sums with prime variable”, *Acta Arithmetica* 156.4 (2012), 351–372.

- p.351: definition of `S_q(a;x)`, with `(a,q)=1` and prime variable `p` coprime to `q`;
- p.352, Theorem 2: modulus-average estimate (T2), exact range `Q^(1/2)<=x<=2Q`;
- p.362: definition of `S_q(a;x,beta)` and equation (3.1), the same target estimate for the short interval;
- pp.362–364: proof of Theorem 2 by Heath–Brown Type I/II decomposition, giving the short-interval form used for partial summation.

No withdrawn DRZ input is used.

Goldbach remains **OPEN**.

## 10. Final freeze record

After full RESULT readback and the independent checker rerun:

- `RESULT.md` was frozen read-only and was not modified afterward.
- Frozen RESULT SHA-256: `f72cf012fa9965729573bb18c62306a9263c2c1273a9213b6d3009315d21dabb`.
- `RESULT.sha256` stores the same digest.
- Pre-write scoped status for `outputs/G354` was empty and the directory was absent.
- Pre-freeze `git diff --check -- outputs/G354` passed.
- Intended final child-owned file set: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `baker_ledger_check.py`, `baker_ledger_check.txt`.
- The workspace had many unrelated concurrent changes before G354 began; they are not G354 writes.
- G354 read Baker's cached primary source under `outputs/G206/sources/` but did not modify it, and did not read G351/G352 RESULT/TRACE.
- No Lean/lake and no push were used.

The frozen RESULT is ready for durable completion reference `sha256:f72cf012fa9965729573bb18c62306a9263c2c1273a9213b6d3009315d21dabb`.
