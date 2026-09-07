# G989 RESULT — exact nonzero-frame recentering of the G933 restricted-Parseval matrix

Date: 2026-09-01
Durable child: `goldbach-g989-260901`
Logical session: `s_a4512a9197596d51a07ed7c4`

## Verdict

\[
\boxed{\textbf{EXACT MATRIX RECENTERING / SHARPER SUCCESSOR THEOREM; THE ANALYTIC COVARIANCE BOUND REMAINS OPEN.}}
\]

G933 correctly isolates the missing second prime-density logarithm in the centered sampling discrepancy

\[
\mathcal M_d=n_2E_d+\mathcal D_d.
\]

G989 finds that G933's proposed sufficient difference-energy condition is nevertheless **miscentered by one deterministic rank-one component**.  The physical inverse-prime samples live among the `d-1` nonzero additive residues, not among all `d` residues.  Recenter restricted Parseval against that exact nonzero frame before applying any positive norm.

For one hard large-divisor cell let

\[
A_d(x)=\sum_{u\in U_d}c_u e_d(ux),
\qquad
E_d=\sum_{u\in U_d}|c_u|^2,
\qquad
S_d=A_d(0)=\sum_{u\in U_d}c_u,
\tag{989.1}
\]

where the G867 injectivity identifies

\[
U_d=\{C_dh\overline{p_1}\pmod d\}
\]

with no collisions on the hard branch.  Let

\[
\mathcal S_2=\{\overline{p_2}\pmod d:p_2\text{ in the physical second-prime support}\},
\qquad n_2=|\mathcal S_2|.
\]

Because `0\notin\mathcal S_2`, define the **nonzero-frame centered sampler**

\[
\nu_d(x)=
\begin{cases}
1_{\mathcal S_2}(x)-\dfrac{n_2}{d-1},&x\ne0,\\[4pt]
0,&x=0.
\end{cases}
\tag{989.2}
\]

Then exactly

\[
\boxed{
\mathcal M_d
=\frac{n_2}{d-1}\bigl(dE_d-|S_d|^2\bigr)
+\mathcal K_d,
}
\tag{989.3}
\]

where

\[
\boxed{
\mathcal K_d
:=\sum_{x\ne0}\nu_d(x)|A_d(x)|^2.
}
\tag{989.4}
\]

This is the correct centered restricted-Parseval matrix covariance.  The first term is the exact density projection onto the complete **nonzero** additive frame.  It differs from G933's `n_2E_d` only by a power-small rank-one correction.

Equivalently, if

\[
G_d(u,v)=\sum_{p_2}e_d((u-v)\overline{p_2}),
\tag{989.5}
\]

then the sampled Gram matrix has the exact decomposition

\[
\boxed{
G_d
=\frac{n_2}{d-1}(dI-J)+K_d,
}
\tag{989.6}
\]

on the physical frequency space `U_d`, where `J` is the all-ones rank-one matrix and

\[
\mathcal K_d=c^*K_dc.
\]

Thus a direct operator theorem

\[
\boxed{
\|K_d\|_{\ell^2(U_d)\to\ell^2(U_d)}
\ll \frac d{(\log P)^2}
}
\tag{989.OP}
\]

would recover the full second prime-density logarithm **without any frequency-by-frequency absolute restoration**.

G989 does **not** prove (989.OP).  What it does prove is a sharper exact difference-spectrum reduction which removes an irrelevant deterministic floor from G933's earlier energy target.

Define

\[
C_d(k)=\sum_{u-v\equiv k\,(d)}c_u\overline{c_v},
\tag{989.7}
\]

and

\[
q_d:=\frac{|S_d|^2-E_d}{d-1}.
\tag{989.8}
\]

Since

\[
\sum_{k\ne0}C_d(k)=|S_d|^2-E_d,
\]

we have the exact Pythagorean identity

\[
\boxed{
\sum_{k\ne0}|C_d(k)|^2
=\frac{(|S_d|^2-E_d)^2}{d-1}
+\sum_{k\ne0}|C_d(k)-q_d|^2.
}
\tag{989.9}
\]

The first term is precisely the uniform mean of the nonzero physical difference spectrum.  It is not an arithmetic fluctuation and should not be paid inside a positive norm.

Moreover, writing the G933 prime reciprocal coefficient for `k\ne0` as

\[
\widehat\mu_d(k)=\sum_{p_2}e_d(k\overline{p_2}),
\tag{989.10}
\]

one obtains exactly

\[
\boxed{
\mathcal K_d
=\sum_{k\ne0}igl(C_d(k)-q_d\bigr)\widehat\mu_d(k)
=\mathcal D_d+n_2q_d.
}
\tag{989.11}
\]

Thus the large deterministic component in (989.9) contributes to G933's discrepancy only through the harmless scalar correction `-n_2q_d`; it never needs to be estimated by Cauchy against the full Fourier norm.

The exact Fourier-side variance identity is

\[
\boxed{
 d\sum_{k\ne0}|C_d(k)-q_d|^2
 =\sum_{x\ne0}
 \left(
 |A_d(x)|^2-\frac{dE_d-|S_d|^2}{d-1}
 \right)^2.
}
\tag{989.12}
\]

Hence the corrected sufficient energy theorem is

\[
\boxed{
\sum_{k\ne0}|C_d(k)-q_d|^2
\ll
\frac{dE_d^2}{n_2(\log P)^4}.
}
\tag{989.BE}
\]

By Parseval for the inverse-prime sampling measure,

\[
\sum_{k\ne0}|\widehat\mu_d(k)|^2
=dn_2-n_2^2\le dn_2,
\tag{989.13}
\]

so (989.BE) implies

\[
|\mathcal K_d|
\ll
\frac{dE_d}{(\log P)^2}.
\tag{989.14}
\]

The density main in (989.3) is power-smaller than the same target.  In prime-indicator normalization,

\[
n_2\asymp \frac P{\log P},
\qquad
E_d\asymp \frac{HP}{\log P},
\qquad
P=d^{\beta+o(1)},
\qquad
H=d^{2\beta-1+o(1)},
\qquad
\frac47<\beta<\frac7{12}.
\tag{989.15}
\]

The main-term ratio is

\[
\frac{n_2E_d}{dE_d/(\log P)^2}
\asymp \frac{P\log P}{d}
=d^{\beta-1+o(1)}=o(1).
\tag{989.16}
\]

Also, if `m_d=|U_d|\ll HP/\log P`, then Cauchy gives `|S_d|^2\le m_dE_d`, and the rank-one correction satisfies

\[
\frac{n_2|q_d|}{dE_d/(\log P)^2}
\ll
\frac{n_2m_d(\log P)^2}{d^2}
\ll
\frac{H^2}{d}\,d^{o(1)}
=d^{4\beta-3+o(1)}.
\tag{989.17}
\]

At the two M2 endpoints the exponent in (989.17) is respectively

\[
-\frac57,
\qquad
-\frac23.
\tag{989.18}
\]

So the new baseline correction is decisively harmless.

### Why G933's raw energy target is too strong

G933 proposed the sufficient condition

\[
\sum_{k\ne0}|C_d(k)|^2
\ll
\frac{dE_d^2}{n_2(\log P)^4}.
\tag{989.19}
\]

Identity (989.9) shows that this condition pays the nonzero-difference mean before testing any covariance.  In a coherent flat model `c_u=1` on `m_d` occupied frequencies,

\[
E_d=m_d,
\qquad
|S_d|^2=m_d^2,
\]

so the deterministic term alone is

\[
\asymp \frac{m_d^4}{d}.
\tag{989.20}
\]

With

\[
m_d\asymp \frac{HP}{\log P},
\qquad
n_2\asymp\frac P{\log P},
\]

the ratio of (989.20) to the right side of (989.19) is

\[
\asymp
(\log P)\,d^{7\beta-4+o(1)}.
\tag{989.21}
\]

At `\beta=4/7` the power exponent is `0` and the logarithm already prevents the bound; for every interior `\beta>4/7` the obstruction grows by a fixed power, reaching exponent `1/12` at `\beta=7/12`.

Therefore (989.19) cannot be the right coefficient-uniform matrix theorem.  The failure comes from a deterministic mean component, not from the genuine centered covariance.  G989 replaces it by (989.BE).

### A concrete weaker successor threshold

The corrected theorem has substantial power slack.  For a flat packet `E_d\asymp m_d`, a weighted analogue of an additive-energy estimate of the form

\[
\boxed{
\sum_{k\ne0}|C_d(k)-q_d|^2
\ll E_d^2\,m_d^{1/2}d^{o(1)}
}
\tag{989.22}
\]

would imply (989.BE) throughout the entire M2 strip.  Indeed

\[
\frac{E_d^2m_d^{1/2}d^{o(1)}}{dE_d^2/(n_2(\log P)^4)}
\ll
 d^{(5\beta-3)/2+o(1)},
\tag{989.23}
\]

up to powers of `\log P`.  Since `\beta<7/12<3/5`, this is power-small.  The spare power is

\[
\frac{3-5\beta}{2},
\tag{989.24}
\]

which equals `1/14` at `\beta=4/7` and `1/24` at `\beta=7/12`.

For flat weights, (989.22) is the familiar `m_d^{5/2+o(1)}` balanced-energy scale.  G989 does **not** prove such an incidence/energy theorem for the actual ratio set

\[
\{h\overline p\pmod d:h\asymp H,\ p\asymp P\text{ prime}\}
\]

uniformly for every adversarial rough squarefree hard modulus `d`.  Frozen G935/G936 likewise do not supply it: G935 isolates an analogous joint-spectrum/fourth-moment obstruction, while G936 finds strong local Kloosterman technology but no black-box fixed-level covariance theorem with the exact physical interface.

So the minimal next attack is no longer G933's raw `\sum|C(k)|^2` condition.  It is one of the following genuinely centered statements:

1. the direct restricted-frame operator bound (989.OP);
2. the balanced difference-energy bound (989.BE);
3. the punctured centered fourth-moment form (989.12) with right side `d^2E_d^2/(n_2(\log P)^4)`;
4. a stronger but still sufficient incidence-style estimate such as (989.22).

Any of these avoids frequency-by-frequency absolute restoration and preserves the fixed-target chronology.

No physical Möbius/kappa/root-number sign is reused.  The entire G989 step occurs inside the already-positive G933 sampled moment.  No target averaging is introduced.  No external theorem is used positively in the new proof.

\[
\boxed{\textbf{G989 sharpens the matrix target but does not prove the required covariance estimate. M2 and binary Goldbach remain OPEN.}}
\]

---

## Claim ledger

| Claim | G989 status |
|---|---|
| G933 split `M_d=n_2E_d+D_d` | frozen/hash-valid input |
| exact nonzero-frame split (989.3) | **NEW PROVED LEMMA** |
| sampled Gram decomposition `G=n_2(dI-J)/(d-1)+K` | **NEW PROVED LEMMA** |
| exact rank-shift `Kquad=D_d+n_2q_d` | **NEW PROVED LEMMA** |
| exact Pythagorean difference-energy split (989.9) | **NEW PROVED LEMMA** |
| punctured centered fourth-moment identity (989.12) | **NEW PROVED LEMMA** |
| old G933 raw energy criterion contains a deterministic floor | **NEW PROVED OBSTRUCTION** |
| coherent flat model violates the raw criterion across M2 | **NEW exact scale consequence** |
| balanced energy criterion (989.BE) is sufficient for the full second log | **NEW PROVED SUFFICIENT CRITERION** |
| weighted `E_d^2m_d^{1/2}` balanced energy would suffice throughout M2 | **NEW proved exponent consequence** |
| actual balanced covariance / operator theorem | **OPEN** |
| M2 deletion | **NOT PROVED** |
| binary Goldbach | **OPEN** |

---

## Diagnostics

`outputs/G989/CHECKER.py` verifies:

- the endpoint exponent ledger in (989.17), (989.21), and (989.24);
- the exact identity (989.12) on finite prime-modulus toy cells;
- the exact nonzero-frame decomposition (989.3);
- the rank shift `Kquad=D+n_2q`;
- the exact Pythagorean split (989.9).

The recorded run ends with

```text
G989_CENTERED_MATRIX_CHECKER_PASS
```

These finite computations are diagnostics only.  The promoted claims are the exact algebraic identities and symbolic scale inequalities above.
