# U1 物理前置表达式（2026-09-05 摘录）

# 原件：outputs/G981/RESULT.md

以下是准备任务时的原文摘录，保留原章节编号。原作者的“proved/PASS”是待本批审查的历史状态，不代表本批验收。

## 2. Exact pretrace packet and reciprocity

Fix one sufficiently large adversarial even target `N`.  On one strict U1 equality cell put

\[
Q:=Q_0=N^{1/2},\qquad P=N^\beta,
\qquad H=P/Q=N^{\beta-1/2},
\tag{2.1}
\]

with

\[
\frac9{16}<\beta<\frac7{12}.
\tag{2.2}
\]

On the prime-residual terminal packet,

\[
q=rp\asymp Q,
\]

where `r` is the physical residual and `p` is the unique giant prime.  G923 proves that `p>r` by a fixed power throughout the strip, so the map `(r,p)->q` preserves the physical one-count.

After the already-certified one-copy coefficient separation, the live packet has the form

\[
\frac1H\sum_h c_h
\sum_{q\in\mathcal Q_{\rm phys}} b_{q,h}
\sum_{n\asymp P}\Lambda(n)
 e_q(Nh\bar n),
\tag{2.3}
\]

up to fixed-dimensional smooth/Stieltjes superposition and already-controlled exceptional layers.  Formula (2.3) is obtained from the original reciprocal orientation by the exact G923 identity

\[
 e_n(-Nh\bar q)e\!\left(\frac{Nh}{nq}\right)
=e_q(Nh\bar n).
\tag{2.4}
\]

The coefficient notation in (2.3) is schematic only.  The exact discipline is:

- the actual Poisson coefficient is retained;
- physical one-count/gcd/local data may depend jointly on `(q,h)`;
- there is no arbitrary discrete dependence on the running hard variable `n` outside the reciprocal kernel;
- the residual Möbius/root-number chronology is not reused after positivity.

The last point is essential for the Vaughan factorization below.

---


## 4. Exact Type-II one-factor completion

Fix one Type-II cell with

\[
U\le V,\qquad UV\asymp P,
\qquad H\lesssim U\le P^{1/2},
\qquad V\le Q.
\tag{4.1}
\]

After the legal coefficient separation described above, one atom has the exact schematic form

\[
T_q(U,V)
=\frac1H
\sum_h\sum_{u\asymp U}\sum_{v\asymp V}
A_{q}(h,u)B_q(v)
 e_q(Nh\overline{uv}),
\tag{4.2}
\]

with `(uv,q)=1` inserted exactly.  This coprimality factor separates as `(u,q)=(v,q)=1`.

Define the unnormalized finite Fourier transform

\[
\widehat B_q(k)
:=\sum_{v\asymp V\atop(v,q)=1}
B_q(v)e_q(-kv).
\tag{4.3}
\]

Fourier inversion on `Z/qZ` gives the exact completion identity

\[
\boxed{
T_q(U,V)
=\frac1{Hq}
\sum_{h,u}\sum_{k\bmod q}
A_q(h,u)\widehat B_q(k)
S(k,Nh\bar u;q).
}
\tag{4.4}
\]

Using the exact symmetry

\[
S(a,b;q)=S(b,a;q),
\tag{4.5}
\]

define the physical ratio-residue coefficient

\[
\boxed{
\Gamma_q(z)
:=\sum_{h,u:\ Nh\bar u\equiv z\ (q)}A_q(h,u).
}
\tag{4.6}
\]

Then

\[
\boxed{
T_q(U,V)
=\frac1{Hq}
\sum_{z,k\bmod q}
\Gamma_q(z)\widehat B_q(k)S(z,k;q).
}
\tag{4.7}
\]

This is the central G981 pretrace normal form.

**Classification:** exact finite Fourier/Kloosterman algebra.

---

# 原件：outputs/G1043/RESULT.md

以下是准备任务时的原文摘录，保留原章节编号。原作者的“proved/PASS”是待本批审查的历史状态，不代表本批验收。

## 8. Weakest sufficient successor theorem

The natural pointwise version would be:

### UPC-point(theta)

For the actual physical vectors arising above,

`|sum_{z,k} Gamma_q(z)Bhat_q(k)S(z,k;q)|`

`<< qH^{-theta}||Gamma_q||_2||Bhat_q||_2N^{o(1)}`,

with fixed `theta>0`.

However the **weaker and preferable** statement is aggregate, because it retains the physical `q`-sign before positivity and avoids contradicting the exact full-vector norm:

### UPC-agg(theta)

For every compact `K subset (9/16,7/12)`, after exact one-count, Abel separation, Vaughan cutoff `U0=H`, and finite atom decomposition,

`|(1/H) sum_{q in Q_phys} (b_q/q) sum_{z,k} Gamma_q(z)Bhat_q(k)S(z,k;q)|`

`<<_K N H^{-theta}N^{o(1)}`      (8.1)

for some fixed `theta>0`.

This is the sharp successor target.

### Why any theta>0 suffices

Let

`eta_K=min_{beta in K}(beta-1/2)>0`.

Then

`H^{-theta}=N^{-theta(beta-1/2)}<=N^{-theta eta_K}`.

Thus (8.1) gives a fixed power margin `N^{1-c_K}` with

`c_K=theta eta_K>0`.

Equivalently, since `q=N^{1/2}`,

`H^{-theta}=q^{-delta}`, `delta=theta(2beta-1)>0`.

Therefore the required **incremental** covariance exponent is simply

`theta>0`.

No `theta=1/2` is needed at this stage; that half-material resource has already been recovered exactly in Section 7.

---
