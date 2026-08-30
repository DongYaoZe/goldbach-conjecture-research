# G461 RESULT — constructive attack on the M1 nonresonant sqrt-K gap

Date: 2026-08-30
Durable child: `goldbach-g461-260830`

## Verdict

**No new fixed-power M1 deletion from the audited standard tools, but a sharper positive reduction is proved.**

On the primitive squarefree M1 root, after the Route197 resonance packet `t_2 | h` is removed, the remaining short-frequency sum admits an exact centered product-residue decomposition. Applying the standard multiplicative large sieve to the centered `p t_1` residue distribution and ordinary additive orthogonality to the nonresonant `(h,t_2)` frequencies gives

\[
\boxed{
\mathcal D_{nr}\ll Q^2H\,N^{o(1)}=QM\,N^{o(1)}.
}
\tag{0.1}
\]

Here

\[
Q=N^{1/2},\qquad M=PT_1T_2=N^\beta,
\qquad H=M/Q,
\]

and

\[
\boxed{K=\frac{H}{T_2}=\frac{PT_1}{Q}.}
\tag{0.2}
\]

On the actual gap cells `K\ge1`, the centered dispersion argument gains **exactly the missing factor `sqrt(K)` at the power level** relative to the Route197 benchmark

\[
QM K^{1/2+o(1)}.
\]

If `K=N^{-\delta}` with fixed `\delta>0`, the Route197 benchmark is already power-saving after the Poisson prefactor, so G461 does not replace it there. The centered reduction is aimed at `K\ge1` and the transition `K=N^{o(1)}`.

However (0.1) lands on the critical raw scale `QM`, not below it. Restoring the Route125 Poisson factor `H^{-1}` gives `Q^2=N` at power scale, so this is not yet `o(N/log N)`. Hence G461 does **not** certify a nonempty new fixed-power M1 deletion region.

The sharp new theorem target is consequently much weaker than a fresh `sqrt(K)` gain from scratch. After the centered reduction, it suffices to prove **any genuine saving beyond the critical covariance**, for example

\[
\boxed{
\mathcal D_{nr}
\ll Q^2H\,K^{-\eta}N^{o(1)}
\qquad(\eta>0),
}
\tag{0.3}
\]

on fixed-power cells with `K>1`, or an arbitrary-log version

\[
\boxed{
\mathcal D_{nr}\ll_A Q^2H(\log N)^{-A}
}
\tag{0.4}
\]

for boundary/subpower `K` cells. The theorem must act **before** the signed `q`-average or the product-residue covariance is replaced by separate positive moments.

Goldbach remains **OPEN**.

---

## 1. Exact M1 geometry reconstructed independently

Work on the Route162 M1 squarefree fiber

\[
u=p t_1t_2,
\]

with

\[
\frac47<\beta<\frac7{12},
\qquad
m_-:=2-3\beta\le\tau:=\log_NP\le m_+:=4\beta-2.
\]

Let

\[
T_i=N^{\sigma_i},\qquad \sigma_1\ge\sigma_2,
\qquad \sigma_1+\sigma_2=\beta-\tau.
\]

Every tiny prime satisfies

\[
\sigma_i\le a:=3\beta-\frac32
\]

with fixed margin in a strict cell.

At the primitive Route125 root the nonzero Poisson phase is

\[
e_q\!\left(Nh\,\overline{p t_1t_2}\right),
\qquad q\asymp Q=N^{1/2},
\]

and the material frequency length is

\[
H=\frac{M}{Q}=N^{\beta-1/2}.
\]

The occupancy parameter is

\[
K=\frac{H}{T_2}=\frac{PT_1}{Q}.
\]

Since `sigma_1<=a`,

\[
\log_NK
=\tau+\sigma_1-\frac12
\le \tau-m_-+o(1).
\tag{1.1}
\]

At the top M1 scale `tau=m_+`,

\[
\log_NK\le m_+-m_-=7\beta-4<\frac1{12},
\tag{1.2}
\]

so

\[
K^{1/2}<N^{1/24}
\]

with fixed margin on every compact hostile cell. This reproduces the size statement in Route197 without using G454/G460 outputs.

Also

\[
HT_2<Q
\]

with fixed margin throughout the M1 range, because `sigma_2<=a` and `beta<7/12<5/8` imply

\[
\beta-\frac12+\sigma_2
\le4\beta-2<\frac12.
\tag{1.3}
\]

---

## 2. Exact nonresonant block

After the already-separated smooth/Mellin modes are normalized, one primitive squarefree arithmetic core has the form

\[
\mathcal S_{nr}
=
\sum_{q\asymp Q}\mu(q)
\sum_{\substack{t_2\asymp T_2\\ t_2\ {
m prime}}}
\sum_{\substack{h\asymp H\\ t_2\nmid h}}
\gamma_{q,h,t_2}
\sum_{\substack{p\asymp P\\ p\ {
m prime}}}
\sum_{\substack{t_1\asymp T_1\\ t_1\ {
m prime}}}
\alpha_p\beta_{t_1}
\,e_q\!\left(Nh\overline{p t_1t_2}\right),
\tag{2.1}
\]

where all reciprocal variables are coprime to `q`, the displayed coefficients have divisor/polylogarithmic size, and the fixed adversarial target `N` is never averaged.

The exact Route125 block carries the Poisson prefactor

\[
H^{-1}=\frac{Q}{M}
\]

at power scale. The one-logarithm smooth/log weight from the logarithmic lift is part of the final restoration ledger and cannot be ignored when a bound is only logarithmically below critical.

The result below concerns the arithmetic core (2.1). It is a primitive-root theorem target; no new nonprimitive descent theorem is silently inferred for the new covariance estimate.

---

## 3. Nonresonant collision rigidity

For fixed `q`, consider

\[
y(h,t_2):=h\overline{t_2}\pmod q.
\]

Suppose

\[
y(h_1,t_{2,1})\equiv y(h_2,t_{2,2})\pmod q.
\]

Then

\[
q\mid h_1t_{2,2}-h_2t_{2,1}.
\]

Because `HT_2<q` with fixed dyadic margin, the integer on the right has absolute value `<q`, hence

\[
h_1t_{2,2}=h_2t_{2,1}.
\tag{3.1}
\]

If `t_{2,1}` and `t_{2,2}` are distinct primes, (3.1) forces

\[
t_{2,1}\mid h_1,
\qquad
t_{2,2}\mid h_2.
\]

These are precisely resonance states removed from (2.1). Therefore on the nonresonant packet

\[
\boxed{(h,t_2)\mapsto h\overline{t_2}\pmod q\quad\text{is injective}.}
\tag{3.2}
\]

This exact injection is the key input on the frequency side.

---

## 4. Center the product-residue distribution before squaring multiplicities

Put

\[
X:=PT_1=QK,
\qquad
Y:=HT_2.
\tag{4.1}
\]

For a reduced residue `a mod q`, define

\[
A_q(a)
:=
\sum_{p\asymp P}
\sum_{t_1\asymp T_1}
\alpha_p\beta_{t_1}
\,1_{p t_1\equiv a\ (q)}
\]

and

\[
\overline A_q
:=
\frac1{\phi(q)}
\sum_{(pt_1,q)=1}\alpha_p\beta_{t_1}.
\]

Let

\[
\Delta_q(a)=A_q(a)-\overline A_q.
\tag{4.2}
\]

For fixed `(h,t_2)`, since inversion permutes reduced residues,

\[
\sum_{p,t_1}\alpha_p\beta_{t_1}
 e_q\!\left(Nh\overline{p t_1t_2}\right)
=
\overline A_q\,c_q(Nh\overline{t_2})
+
\sum_{a\in(\mathbb Z/q\mathbb Z)^*}
\Delta_q(a)e_q\!\left(Nh\overline{a t_2}\right).
\tag{4.3}
\]

For squarefree `q` and primitive numerator,

\[
c_q(Nh\overline{t_2})=\mu(q).
\]

Thus the outer `mu(q)` makes the principal contribution positive rather than oscillatory. But it is harmless by size:

\[
\mathcal S_{prin}
\ll
Q\cdot\frac{X}{Q}\cdot H T_2\,N^{o(1)}
=QH^2N^{o(1)}.
\tag{4.4}
\]

After the Route125 factor `H^{-1}`, this is

\[
\ll QH N^{o(1)}=M N^{o(1)}=N^{\beta+o(1)},
\]

a fixed-power saving against `N` because `beta<7/12`.

Hence the live part is the centered covariance

\[
\boxed{
\mathcal D_{nr}
:=
\sum_{q\asymp Q}\mu(q)
\sum_{a\in(\mathbb Z/q\mathbb Z)^*}
\Delta_q(a)B_q(a),
}
\tag{4.5}
\]

where

\[
B_q(a)
=
\sum_{t_2\asymp T_2}
\sum_{h\asymp H\atop t_2\nmid h}
\gamma_{q,h,t_2}
 e_q\!\left(Nh\overline{a t_2}\right).
\tag{4.6}
\]

This is the exact theorem-facing object recommended by G461.

---

## 5. Separate L2 energies give exactly the missing `sqrt(K)` — and no more

### 5.1 Product-residue variance

Let

\[
c_n:=\sum_{pt_1=n}\alpha_p\beta_{t_1}.
\]

Multiplicative character orthogonality gives

\[
\sum_{a\in(\mathbb Z/q\mathbb Z)^*}|\Delta_q(a)|^2
=
\frac1{\phi(q)}
\sum_{\chi\ne\chi_0}
\left|\sum_n c_n\chi(n)\right|^2.
\tag{5.1}
\]

The standard multiplicative large sieve, obtained from the Montgomery–Vaughan large sieve after conductor decomposition, gives

\[
V_A:=
\sum_{q\asymp Q}
\sum_a|\Delta_q(a)|^2
\ll
\left(Q+\frac XQ\right)
\sum_n|c_n|^2\,N^{o(1)}.
\tag{5.2}
\]

Here `X=QK` and `K<<Q`, while the product-factorization multiplicity is divisor-bounded, so

\[
\sum_n|c_n|^2\ll XN^{o(1)}.
\]

Therefore

\[
\boxed{V_A\ll QX N^{o(1)}.}
\tag{5.3}
\]

### 5.2 Nonresonant frequency energy

By (3.2), the frequencies

\[
r_{h,t_2}:=Nh\overline{t_2}\pmod q
\]

are distinct on the nonresonant packet. Since inversion maps the reduced residue set into itself,

\[
\begin{aligned}
\sum_{a\in(\mathbb Z/q\mathbb Z)^*}|B_q(a)|^2
&\le
\sum_{z\bmod q}
\left|
\sum_{h,t_2}^{nr}
\gamma_{q,h,t_2}e_q(r_{h,t_2}z)
\right|^2\\
&\ll qY N^{o(1)}
\end{aligned}
\]

by ordinary additive orthogonality. Summing `q~Q` gives

\[
\boxed{V_B\ll Q^2Y N^{o(1)}.}
\tag{5.4}
\]

### 5.3 Critical Cauchy bound

Cauchy in the **already centered covariance** gives

\[
|\mathcal D_{nr}|
\le V_A^{1/2}V_B^{1/2}
\ll
Q^{3/2}(XY)^{1/2}N^{o(1)}.
\]

But

\[
XY
=(QK)(HT_2)
=QH^2
\]

because `KT_2=H`. Hence

\[
\boxed{
|\mathcal D_{nr}|
\ll Q^2H N^{o(1)}
=QM N^{o(1)}.
}
\tag{5.5}
\]

On the live gap `K\ge1`, relative to the Route197 benchmark `QM sqrt(K)`, this is precisely a factor `sqrt(K)` improvement. For fixed-power `K<1`, one should retain the already-better Route197 benchmark instead.

The obstruction is that (5.5) is **critical**, not power-saving. After multiplication by `H^{-1}` it is `N^{1+o(1)}`.

Thus ordinary centered L2 dispersion solves the occupancy defect at the power level but does not finish the analytic estimate.

---

## 6. Why prime sparsity does not safely turn the critical bound into a theorem

On a compact cell where all three prime scales are fixed positive powers, one may optimistically insert

\[
\#\{p\sim P\}\ll P/\log P,
\quad
\#\{t_i\sim T_i\}\ll T_i/\log T_i.
\]

Because the large-sieve/Cauchy route takes square roots of the product and frequency energies, this yields at most a schematic factor

\[
(\log P\log T_1\log T_2)^{-1/2}
\asymp (\log N)^{-3/2}
\]

when all three exponents are bounded below.

The Route125 logarithmic lift itself carries one macroscopic logarithm (`log b * log f / log(mf)`), and some M1 cells allow a tiny scale to be subpower. Hence this bookkeeping does not uniformly upgrade (5.5) to the required `o(N/log N)` after full restoration.

G461 therefore does not promote a log-only deletion from prime density.

---

## 7. Signed `q`-average: the remaining usable sign is exactly where it must stay

The principal term cannot use the outer sign: for squarefree `q`,

\[
\mu(q)c_q(c)=\mu(q)^2=1
\]

when `(c,q)=1`.

The centered term (4.5), however, still contains

\[
\sum_{q\asymp Q}\mu(q)(\cdots).
\]

Any argument replacing this by

\[
\sum_q|\cdots|
\]

before gaining beyond (5.5) loses the only unexplored signed modulus cancellation.

Classical zero-free-region/Mertens cancellation does not apply directly because the summand changes with `q` through its residue field and reciprocal phase. Thus a useful signed-`q` theorem must be genuinely joint in `q` and the centered residue incidence.

---

## 8. Additive reciprocity is scale-neutral here

With

\[
m=pt_1t_2\asymp M
\]

and `(m,q)=1`, additive reciprocity gives exactly

\[
\boxed{
 e_q(Nh\overline m)
 =e_m(-Nh\overline q)
 \,e\!\left(\frac{Nh}{qm}\right).
}
\tag{8.1}
\]

Since

\[
\frac{N}{qm}\asymp\frac1H,
\]

the last factor is merely a smooth `h/H` oscillation and can be absorbed into the existing weight.

The reciprocal modulus becomes `m~M`, while the `q` interval has length

\[
Q=\frac MH.
\]

A generic completion of the `q` interval modulo `m` therefore has dual length

\[
\boxed{m/Q\asymp H.}
\tag{8.2}
\]

Thus reciprocity recreates a second material-frequency family of length `H`; it does not compress the short-frequency geometry. In addition it places the Möbius coefficient `mu(q)` inside an incomplete inverse sum modulo the three-prime composite `m`, for which none of the audited inputs gives the needed uniform covariance saving.

Conclusion: additive reciprocity is a useful equivalent formulation, but no deletion follows from completion plus existing large-sieve input.

---

## 9. Four-variable Gauss-character formulation also stops at the same wall

For `(Nhpt_1t_2,q)=1`, multiplicative Fourier inversion gives

\[
 e_q\!\left(Nh\overline{pt_1t_2}\right)
 =
\frac1{\phi(q)}
\sum_{\chi\bmod q}
\tau(\chi)\overline{\chi}(Nh)
\chi(pt_1t_2).
\tag{9.1}
\]

The principal character is exactly the harmless Ramanujan piece of Section 4.

For the nonprincipal characters the exact nonresonant `(h,t_2)` restriction can be kept as one coupled factor. If one adds back the already removed resonance packet, the full four-variable benchmark factors schematically as

\[
\frac{\mu(q)}{\phi(q)}
\sum_{\chi\ne\chi_0}
\tau(\chi)\overline\chi(N)
H_{\overline\chi}P_\chi T_{1,\chi}T_{2,\chi}.
\tag{9.2}
\]

Taking absolute values and applying separate fourth-moment large sieves to the four Dirichlet polynomials gives, since all four physical lengths are below `Q`,

\[
\sum_{q,\chi}|F_L(\chi)|^4
\ll Q^2L^2N^{o(1)}.
\tag{9.3}
\]

Using `|tau(chi)|<=Q^{1/2}N^{o(1)}` and Hölder, (9.2) again gives

\[
\boxed{QM N^{o(1)}}
\]

at the raw scale.

So the four-variable character formulation confirms the centered-residue diagnosis: **separate positive moments reach criticality exactly but cannot go below it**. Any character-theoretic advance must keep the Gauss phase, the outer `mu(q)`, and the four Dirichlet polynomials in one genuinely joint moment.

---

## 10. Direct product-residue incidence interpretation

Because

\[
X=PT_1=QK,
\]

a physical product `x=pt_1~X` occupying residue `a mod q` may be written

\[
x=a+kq,
\qquad |k|\ll K.
\tag{10.1}
\]

Thus `K` is literally the number of possible quotient slots above one modulus-sized residue interval. The Route197 `sqrt(K)` defect is an occupancy fluctuation.

Centering `A_q(a)` subtracts the mean occupancy before Cauchy and is exactly why Section 5 recovers `sqrt(K)`. But once `Delta_q(a)` and `B_q(a)` are separated into their own L2 energies, the covariance information is gone and the estimate stops at `QM`.

Therefore the desired new input is not a better bound for either positive energy alone. It is a **centered semiprime-residue / inverse-frequency covariance theorem**.

---

## 11. Sharp new theorem target

A scope-correct theorem may be stated as follows. This target is only needed on the actual nonresonant gap `K\ge1`; fixed-power `K<1` is already favorable in the Route197 benchmark.

### M1 centered covariance target

Let the parameters satisfy the strict M1 relations in Section 1, let `K>1`, and let the coefficients in (2.1) be the divisor-bounded smooth weights arising from the Route125 tensor cells. Define `Delta_q` and `B_q` by (4.2), (4.6). Prove, uniformly for every fixed even adversarial `N`,

\[
\boxed{
\left|
\sum_{q\asymp Q}\mu(q)
\sum_{a\in(\mathbb Z/q\mathbb Z)^*}
\Delta_q(a)B_q(a)
\right|
\ll
Q^2H K^{-\eta}N^{o(1)}
}
\tag{11.1}
\]

for some fixed `eta>0`.

Because `K=N^{\kappa+o(1)}` on a fixed-power live cell, every `eta>0` gives a fixed power saving after the Route125 prefactor and therefore deletes that cell.

For cells where `K` is only subpower, the alternative

\[
\boxed{
\mathcal D_{nr}\ll_AQ^2H(\log N)^{-A}
}
\tag{11.2}
\]

with sufficiently large arbitrary `A` is enough.

Equivalent theorem-facing formulations are:

1. the signed centered product-residue covariance (11.1);
2. a joint Gauss-character moment improving (9.2) before Hölder;
3. after reciprocity, a signed Möbius inverse-sum theorem modulo `m=pt_1t_2` that retains the complete `h` family and gains beyond the dual-length `H` barrier.

The centered covariance form is the cleanest because it isolates exactly the information destroyed by all current positive-moment methods.

---

## 12. Attack ledger

| attack | result | obstruction / value |
|---|---|---|
| nonresonant collision rigidity | **positive** | `(h,t_2)` frequencies are injective mod `q` after `t_2|h` removal |
| centered `pt_1` residue distribution + separate L2 | **positive near-miss** | gains exactly `sqrt(K)` but stops at raw `QM` |
| signed `q` average by elementary Möbius cancellation | **no theorem** | centered summand depends arithmetically on the varying modulus; principal loses the sign |
| additive reciprocity | **scale-neutral** | dual `q` completion length is exactly `M/Q=H` |
| four-variable character large sieve | **critical** | separate fourth moments again give `QM` |
| direct `p,t_1` incidence after quotient `k` | **new theorem target** | must correlate centered short-quotient semiprime fluctuations with the inverse-frequency test before squaring |

---

## 13. Source / status ledger

Project inputs used as certified geometry or target description:

- `00_RESEARCH_PROTOCOL.md`;
- Route125, for the exact post-Poisson phase and `H=M/Q` normalization;
- Route156, only for background on fixed-target numerator descent; no new covariance descent is inferred;
- Route162, for the hostile M1 anatomy;
- Route197, **only as the target description requested by G461**;
- Route199, only as a current live-front cross-check.

Adjacent G407/G419/G454/G460 task packets were read only to delimit the question. **No G454 or G460 RESULT/TRACE was read.**

Primary large-sieve source independently checked:

H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134, especially Theorem 1, equation (1.4). Its arithmetic/multiplicative character form is the standard corollary used in (5.2) and (9.3).

Finite computation was used only to check a toy centered decomposition, the nonresonant injection, and endpoint algebra; it is not a proof input.

## Classification

- collision rigidity (3.2): **proved lemma**;
- centered decomposition and principal bound: **proved lemma**;
- critical separate-energy bound (5.5): **literature-dependent on the standard large sieve + internally checked normalization**;
- additive reciprocity scale ledger: **proved algebraic reduction**;
- four-variable critical benchmark: **literature-dependent large-sieve near-miss**;
- theorem (11.1)/(11.2): **open**;
- new fixed-power M1 deletion from G461: **none**;
- Goldbach conjecture: **OPEN**.
