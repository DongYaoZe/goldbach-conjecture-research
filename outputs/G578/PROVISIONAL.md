# G578 PROVISIONAL — blind hostile duplicate before G569/Route246/247

Date: 2026-08-31
Status: **BLIND PROVISIONAL PASS on the close-product deletion and lcm/double-Kloosterman coordinate; no whole-I30 claim.**

## Blind fence

Before this file was frozen I read only the project protocol and the required Route214/G501 material. I did **not** read `outputs/G569/*`, Route246/247 material derived from G569, or Route241. No theorem beyond the already certified Route214/G501 interface is used positively below; the new claims are proved directly.

## 1. The theorem-facing Type-II product may be grouped by its product

After the Route214 no-residue-split transform and legal enlargement to a dense transformed-modulus interval, one Type-II block has the form

\[
T=\sum_{q\asymp Q_*}\left|\sum_{n\asymp P}\gamma_n e_q(A\bar n)\,W_q(n)\right|,
\qquad Q_*=P\,N^{o(1)},
\]

on the mesoscopic/subpower I30 localizers relevant here. The convolution coefficient

\[
\gamma_n=\sum_{\ell m=n}\alpha_\ell\beta_m(\text{fixed localizers})
\]

satisfies \(|\gamma_n|\le P^{o(1)}\): product representations are divisor-bounded. All fixed short/localizer families restore with only \(N^{o(1)}\) multiplicity.

Cauchy in the dense modulus variable gives

\[
T^2\le Q_*\,\mathcal M,
\]

where, after opening the square,

\[
\mathcal M=
\sum_{n_1,n_2\asymp P}\gamma_{n_1}\overline{\gamma_{n_2}}
\sum_{q\asymp Q_*\atop(q,n_1n_2)=1}
W(q;n_1,n_2)
 e_q\!\left(A(\bar n_1-\bar n_2)\right).
\]

The dense modulus interval is essential: completion below would not be legal on the original sparse physical prime/semiprime family. Route214/G501 already certifies enlargement before this second-moment step.

## 2. Exact diagonal

For \(n_1=n_2\) the phase is identically 1. Since

\[
\sum_{n\asymp P}|\gamma_n|^2\ll P^{1+o(1)},
\]

and the modulus family has \(Q_*=P N^{o(1)}\) members,

\[
\mathcal M_{\rm diag}\ll Q_*P^{1+o(1)}=P^{2+o(1)}.
\]

Therefore

\[
T_{\rm diag}\ll Q_*^{1/2}\mathcal M_{\rm diag}^{1/2}=P^{3/2+o(1)},
\]

strictly below the Route214 binding \(P^{15/8+o(1)}\) scale. The diagonal must remain separate from the lcm reciprocity transform.

## 3. Close-product off-diagonal count

Let

\[
D=P^{3/4-\eta},\qquad \eta>0\text{ fixed}.
\]

The number of ordered integer pairs \(n_1,n_2\asymp P\) with

\[
0<|n_1-n_2|\le D
\]

is \(O(PD)\). Product multiplicities contribute only \(P^{o(1)}\). Hence, paying the dense modulus sum trivially,

\[
\mathcal M_{\rm close}\ll Q_*\,P D\,P^{o(1)}
=P^{11/4-\eta+o(1)}.
\]

After the outer Cauchy factor,

\[
\boxed{
T_{\rm close}\ll P^{15/8-\eta/2+o(1)}.
}
\]

Thus every fixed \(\eta>0\) deletes the close-product off-diagonal component by a fixed \(P^{-\eta/2}\) saving relative to the Route214 \(P^{15/8}\) critical branch. Subpower localizers cannot consume this fixed power.

The count remains valid after internal-gcd stratification. If \(g=(n_1,n_2)\), write \(n_1=ga,n_2=gb\). For fixed \(g\), close pairs are

\[
O\!\left(\frac Pg\left(1+\frac Dg\right)\right),
\]

and summing over \(g\) gives \(O(P\log P+PD)=PD\,P^{o(1)}\). No hidden gcd-family power is lost.

## 4. Exact lcm reciprocity on the remaining off-diagonal

Put

\[
g=(n_1,n_2),\qquad n_1=ga,\quad n_2=gb,\quad(a,b)=1,
\]

and

\[
L=\operatorname{lcm}(n_1,n_2)=gab.
\]

For every transformed modulus \(q\) with \((q,n_1n_2)=1\),

\[
\bar n_1-\bar n_2
\equiv (b-a)\bar L\pmod q.
\]

Therefore

\[
e_q\!\left(A(\bar n_1-\bar n_2)\right)
=e_q\!\left(A(b-a)\bar L\right).
\]

Additive reciprocity gives the exact identity

\[
\boxed{
e_q\!\left(A(b-a)\bar L\right)
=e_L\!\left(-A(b-a)\bar q\right)
 e\!\left(\frac{A(b-a)}{qL}\right).
}
\]

This requires only \((q,L)=1\); **no assumption \((A,L)=1\)** is made.

Because \(n_i\asymp P\), one has \(|b-a|/L\ll1/P\). The Route214 conductor ledger gives \(|A|\ll P^2N^{o(1)}\) on material frequencies, so the flat reciprocity factor and inherited smooth q-weight have \(N^{o(1)}\)-bounded derivatives on q-scale \(Q_*=P N^{o(1)}\). Smooth completion modulo \(L\) therefore has dual length

\[
\boxed{|k|\ll (L/Q_*)N^{o(1)}=(L/P)N^{o(1)}.}
\]

At power scale this is the claimed \(L/P\) dual length. The completed arithmetic object is

\[
S(A(a-b),k;L)
\]

(up to the harmless sign convention from swapping \(a-b\) and \(b-a\)), with the full gcd dependence of its first argument retained.

## 5. Primitive internal-gcd face g=1: exact double-Kloosterman CRT factorization

Define

\[
S(m,k;c)=\sum_{x\bmod c}^{*}e_c(m\bar x+kx).
\]

When \(g=1\), \(L=ab\) and \((a,b)=1\). CRT gives exactly

\[
\boxed{
S(A(a-b),k;ab)
=S(-A,k\bar b;a)\,S(A,k\bar a;b).
}
\]

Indeed, modulo \(a\), \(A(a-b)\bar b\equiv-A\), while modulo \(b\), \(A(a-b)\bar a\equiv A\). This identity is valid even when \(A\) is nonunit modulo \(a\) or \(b\). Any future Weil-type estimate must therefore retain the corresponding gcd factors; they are not silently set to 1.

For \(g>1\), the exact lcm completion remains valid with modulus \(L=gab\), but a clean two-factor CRT split is not asserted unless additional pairwise coprimality with \(g\) is established. This internal-gcd sector must remain separately bookkept.

## 6. Product and cross-gcd bookkeeping

Grouping \((\ell,m)\) by \(n=\ell m\) absorbs all internal representation and cross-gcd patterns into the divisor-bounded coefficient \(\gamma_n\); it does not assume unique factorization into the original Type-II dyadic factors. On the \(g=1\) face, \((n_1,n_2)=1\) automatically forces every factor of any representation of \(n_1\) to be coprime to every factor of any representation of \(n_2\), so there is no hidden cross-gcd restoration. On \(g>1\), those patterns stay inside the explicit internal-gcd sector and are not promoted to the clean double-Kloosterman coordinate.

## Blind provisional verdict

**PASS.** Independently of G569, the close-product off-diagonal

\[
0<|n_1-n_2|\le P^{3/4-\eta}
\]

is fixed-power negligible, with a \(P^{-\eta/2}\) gain relative to the Route214 binding branch; the exact diagonal is smaller; the complementary off-diagonal has the exact lcm reciprocity/completion coordinate with dual length \(L/P\) up to subpower localizers; and the \(g=1\) face factors into the stated pair of Kloosterman sums with nonunit-A gcds retained.

This proves only a component deletion and structural coordinate. It does **not** close the far-product \(g>1\), Kloosterman-average, equality/collar, or whole-I30 problem. Goldbach remains OPEN.
