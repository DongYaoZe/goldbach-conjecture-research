# G575 PROVISIONAL — blind verdict before reading G562

Date: 2026-08-31

## Provisional verdict

**REPAIR.**

At exact equality

\[
R=H^2,\qquad RG=Q_0,\qquad HRG=P,
\]

with prime `n~P`, the weighted `h×p` residue rigidity is valid with fixed-power margin throughout every compact strict `9/16<beta<7/12` cell, even after the legal fixed-polylog material extension:

\[
h_1\overline{p_1}\equiv h_2\overline{p_2}\pmod n
\quad\Longrightarrow\quad
(h_1,p_1)=(h_2,p_2).
\]

However, the **full** `(h,r,p)` zero-shift incidence is not literal diagonal. From

\[
h_1r_2p_2=h_2r_1p_1
\]

one first gets `p_1=p_2`; then every solution is exactly

\[
\boxed{
h_1=\sigma a d,\quad h_2=\sigma b d,
\quad r_1=a s,\quad r_2=b s,
\quad (a,b)=1,
}
\]

with the inherited squarefree/coprimality restrictions. Thus there is a complete proportional Gram family.

For squarefree residuals,

\[
\mu(r_1)\mu(r_2)
=\mu(as)\mu(bs)
=\boxed{\mu(a)\mu(b)},
\]

so the Möbius sign of the common factor `s` squares away. It cannot be invoked for cancellation after the positive second-moment/Gram expansion.

The joint character incidence is exactly

\[
\frac1{n-1}\sum_{\chi\ne\chi_0}|T_n(\chi)|^2
=
\sum_{1,2}a_{n,1}\overline{a_{n,2}}
\left(
1_{h_1r_2p_2\equiv h_2r_1p_1\ (n)}-\frac1{n-1}
\right).
\]

Principal-character centering therefore does **not** remove zero-shift pairs: they still carry weight `1-1/(n-1)`.

Every congruent pair has

\[
h_1r_2p_2-h_2r_1p_1=k n,
\qquad |k|\ll (\log N)^{B_h},
\]

because `HRG=P`. The safe successor theorem must therefore remove both deterministic pieces:

1. the principal/uniform residue mode; and
2. the **entire** `k=0` proportional Gram, not just the literal diagonal.

Only then is it legitimate to ask for the genuinely subdiagonal bounded-shift estimate

\[
\boxed{
\mathcal E_{\mathrm{cent},\,k\ne0}
\ll
Q_0P(\log N)^{-2-2\eta}
}
\]

(after all fixed G550 source logs are charged), uniformly for fixed adversarial `N`. This is an **OPEN theorem target**; no target averaging is used.

### Blind classifications

- weighted `h×p` rigidity: **proved / PASS**;
- zero-shift = literal diagonal only: **refuted**;
- common-factor `mu(s)` survives as cancellation: **refuted**;
- principal centering alone removes proportional floor: **refuted**;
- full proportional zero-shift classification: **proved**;
- doubly-centered nonzero-shift subdiagonal theorem: **open**.

The final classification against the actual G562 RESULT/TRACE is deferred until after this file is frozen read-only.

**Goldbach remains OPEN.**
