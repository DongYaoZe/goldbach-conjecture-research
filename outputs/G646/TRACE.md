# G646 TRACE — direct U1 prime-residual affine-E2 covariance attack

Date: 2026-08-31
Durable child: `goldbach-g646-260831`
Logical session: `s_dddc15cf5222be27fee3dbfa`
Write scope: `outputs/G646/` only

Goldbach is treated as OPEN throughout.

## T00 — task and source discipline

Read first:

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G646.md`

Then read the exact maintained U1 chain needed for this task:

- Route253 — equality centered-incidence structure;
- Route262 — hostile-certified nonzero-shift two-prime sieve interface;
- Route276 — repaired prime-residual equality borderline;
- Route293 — affine-E2 covariance theorem target;
- Routes298/300 — maintained Wave26 frontier;
- G550/G562/G575/G583/G590/G591/G628 exact ledgers.

No blind fence is imposed by G646.

The only external source checked during the new attack was Natalie Evans, *Correlations of Almost Primes*, Math. Proc. Camb. Phil. Soc. 174 (2023), 301–344, arXiv:2102.12297v3. The Cambridge primary article states an E2–E2 Hardy–Littlewood asymptotic for almost all additive shifts and explicitly retains the singular-series main. G646 uses this only as a theorem-interface/no-go comparison, never as a positive black box.

No external theorem is used positively in the new G646 proof. The positive local-root formula and Selberg upper-sieve facts are inherited hostile-certified project inputs from Route262/G590/G591. All new G646 statements below are elementary deductions from those certified inputs.

## T01 — exact prime-residual affine state

Work on a fixed compact strict U1 equality cell

\[
\frac9{16}<\beta<\frac7{12}.
\]

The exact scales are

\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad H=P/Q_0=N^{\beta-1/2},
\]

\[
R=H^2=N^{2\beta-1},\qquad G=N^{3/2-2\beta},
\]

with

\[
RG=Q_0,\qquad HRG=P.
\tag{646.1}
\]

On the physical prime-residual component

\[
q_i=r_ip_i,
\qquad r_i\asymp R\text{ prime},
\qquad p_i\asymp G\text{ prime}.
\]

G628 proves

\[
(q_1,q_2)=1
\]

and, after

\[
e=(h_1,h_2)\mid k,
\qquad h_i=e a_i,
\qquad(a_1,a_2)=1,
\]

the live bounded nonzero shift is

\[
\boxed{a_2q_1-a_1q_2=c n,\qquad c:=k/e\ne0,}
\tag{646.2}
\]

with fixed prime `n~P` and bounded nonzero integer `c`.

For fixed residual primes put

\[
\boxed{A:=a_2r_1,\qquad B:=a_1r_2,\qquad C:=cn.}
\tag{646.3}
\]

Then the two giant primes satisfy

\[
\boxed{Ap_1-Bp_2=C.}
\tag{646.4}
\]

Route262/G590 prove on every nonempty state

\[
(A,B)=1,\qquad(AB,C)=1.
\tag{646.5}
\]

Given one solution, the exact affine parameterization is

\[
p_1=u_0+Bt,\qquad p_2=v_0+At,
\tag{646.6}
\]

with a containing parameter interval of length

\[
X\asymp \frac{G}{\max(|A|,|B|)}.
\tag{646.7}
\]

On a normal material cell `|a_i|~H/e`, `A,B~HR/e=H^3/e`, hence

\[
X=N^{3-5\beta+o(1)},
\tag{646.8}
\]

which is a fixed positive power throughout the strict strip. The endpoint exponent tends to `1/12` at `beta->7/12`.

## T02 — inherited exact local root count

For a prime `ell`, Route262/G590 define

\[
\nu(\ell)
=\#\{t\bmod\ell:(u_0+Bt)(v_0+At)\equiv0\pmod\ell\}.
\]

Using (646.5), the exact formula is

\[
\boxed{
\nu(\ell)=
\begin{cases}
1,&\ell\mid ABC,\\
2,&\ell\nmid ABC.
\end{cases}}
\tag{646.9}
\]

and admissibility forces `2|ABC`, so `nu(2)=1`.

The corresponding exact local product is

\[
\boxed{
\mathfrak S(A,B,C)
=2C_2
\prod_{\substack{\ell\mid ABC\\\ell>2}}
\frac{\ell-1}{\ell-2},
}
\tag{646.10}
\]

where

\[
C_2:=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right).
\]

This was previously used only as an upper-sieve local factor. G646 asks what it implies after exact principal/uniform centering.

## T03 — new lemma: the affine arithmetic main is uniformly separated from 1

Every correction factor in (646.10) is `>1`. Hence

\[
\mathfrak S(A,B,C)\ge2C_2.
\tag{646.11}
\]

A completely elementary fixed lower bound suffices. Separate the prime `3`:

\[
C_2
=\frac34
\prod_{\ell\ge5\text{ prime}}
\left(1-\frac1{(\ell-1)^2}\right).
\]

For nonnegative `x_j<1`,

\[
\prod_j(1-x_j)\ge1-\sum_jx_j.
\]

Also

\[
\sum_{\ell\ge5\text{ prime}}\frac1{(\ell-1)^2}
\le
\sum_{m=4}^{\infty}\frac1{m^2}
<\frac1{16}+\int_4^\infty\frac{dx}{x^2}
=\frac5{16}.
\]

Therefore

\[
C_2>\frac34\left(1-\frac5{16}\right)
=\frac{33}{64}.
\]

Thus on **every** admissible G646 affine prime-pair cell,

\[
\boxed{
\mathfrak S(A,B,C)>
\frac{33}{32}
=1+\frac1{32}.
}
\tag{646.12}
\]

Classification: **proved lemma**.

This is deliberately weaker than the numerical value `2 C_2≈1.3203`; no numerical evaluation is required for the proof.

## T04 — exact Ramanujan/divisor-mode expansion

Let

\[
m:=\operatorname{rad}(AB).
\]

For a prime `ell` not dividing `AB`, the local factor in (646.10) is exactly

\[
1+\frac{c_\ell(C)}{(\ell-1)^2},
\tag{646.13}
\]

because the prime Ramanujan sum satisfies

\[
c_\ell(C)=
\begin{cases}
\ell-1,&\ell\mid C,\\
-1,&\ell\nmid C.
\end{cases}
\]

For `ell|AB`, the local factor is `ell/(ell-1)`. Hence the Euler product factors exactly as

\[
\boxed{
\mathfrak S(A,B,C)
=
\frac m{\phi(m)}
\prod_{\ell\nmid m}
\left(1+\frac{c_\ell(C)}{(\ell-1)^2}\right).
}
\tag{646.14}
\]

The product is absolutely convergent away from the finitely many primes dividing `C`, so multiplicative expansion gives

\[
\boxed{
\mathfrak S(A,B,C)
=
\frac m{\phi(m)}
\sum_{\substack{d\ge1\\(d,m)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{646.15}
\]

Since `m` is squarefree,

\[
\frac m{\phi(m)}
=\prod_{\ell|m}\left(1+\frac1{\ell-1}\right)
=\sum_{s|m}\frac{\mu^2(s)}{\phi(s)}.
\]

Therefore

\[
\boxed{
\mathfrak S(A,B,C)
=
\sum_{s|m}\frac{\mu^2(s)}{\phi(s)}
\sum_{\substack{d\ge1\\(d,m)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{646.16}
\]

The unique term `(s,d)=(1,1)` equals exactly `1`. Thus

\[
\boxed{
\mathfrak S(A,B,C)-1
}
\tag{646.17}
\]

is an explicit sum of nontrivial small-prime divisor/Ramanujan modes.

Classification: **proved exact identity**.

### Parity mode

Admissibility has `2|ABC` and `(AB,C)=1`, so exactly one of the following occurs:

1. `2|AB`, in which case the nontrivial `s=2,d=1` mode contributes `+1`;
2. `2|C`, in which case `2\nmid AB` and the nontrivial `s=1,d=2` mode contributes
   \[
   c_2(C)/\phi(2)^2=+1.
   \]

So after the uniform `(1,1)` mode there is always an **exact same-scale positive parity mode**. Odd-prime modes renormalize it to the final positive factor (646.12), but parity already shows why principal-character centering is not arithmetic centering.

Classification: **proved structural obstruction**.

## T05 — target/modulus coherence of the low Ramanujan modes

Here

\[
C=cn,
\]

with bounded nonzero `c` and prime `n~P`. For every `d<n` with `(d,n)=1`,

\[
(cn,d)=(c,d),
\]

so the Ramanujan sum depends only on the gcd with `c`:

\[
\boxed{c_d(cn)=c_d(c).}
\tag{646.18}
\]

The dominant small `d` modes in (646.15) are therefore **coherent throughout the whole prime `n~P` family**. Averaging the prime modulus `n` does not randomize them.

Similarly the large prime factors `r_1,r_2,n` entering `ABC` modify (646.10) only by

\[
1+O(R^{-1})+O(P^{-1}),
\]

so the principal arithmetic bias is controlled by the small-prime divisors of `a_1a_2c`, not by the adversarial target.

Classification: **proved elementary reduction**.

## T06 — what this does to “Selberg sieve with centered main subtraction”

The exact principal-character centering in Route253/G575 removes the uniform residue mode modulo `n`:

\[
1_{h_1q_2\equiv h_2q_1\ (n)}-\frac1{n-1}.
\]

That operation does **not** remove the nontrivial small-prime modes (646.16).

Suppose, only as an idealized comparison, that one possessed a Hardy–Littlewood-strength asymptotic for each legal fixed affine prime-pair cell:

\[
\mathcal I(A,B,C)
=
\mathfrak S(A,B,C)\,\mathcal V(A,B,C)
+O(\mathcal V L^{-\delta}),
\tag{646.19}
\]

where `mathcal V` is the matching archimedean/uniform prime-pair volume. Then subtracting only the principal/uniform prediction `mathcal V` gives

\[
\mathcal I-\mathcal V
=
(\mathfrak S-1)\mathcal V
+O(\mathcal V L^{-\delta}).
\tag{646.20}
\]

By (646.12), for a positive coefficient-blind cell the first term has size at least

\[
\frac1{32}\mathcal V,
\]

which is the **same logarithmic order** as the uncentered two-prime main.

Therefore:

\[
\boxed{
\text{an ideal positive prime-pair asymptotic plus only uniform centering still does not give the fifth log.}
}
\tag{646.21}
\]

This is stronger than saying the current Selberg upper sieve is too weak. It shows that its natural arithmetic main is different from the uniform main that the character projector subtracts.

Important scope: the actual G646 coefficient contains signed/complex material and root-number weights. G646 does **not** prove a positive lower bound for the physical covariance. Equation (646.21) is a no-go for coefficient-blind positive centered-sieve/asymptotic architectures. A genuinely signed slope-pair theorem may cancel the arithmetic main and remains possible.

Classification: **proved architecture no-go, not a lower bound for the physical packet**.

## T07 — no free slope-pair averaging

A tempting response is to average `mathfrak S-1` over the slope pair. Positive averaging does not solve the problem, because (646.12) holds pointwise:

\[
\mathfrak S(A,B,C)-1>1/32.
\]

So no positive average over `(a_1,a_2,r_1,r_2)` can make the arithmetic bias zero. Any saving from slope dispersion must retain a **signed/oscillatory physical weight**.

The project currently certifies only the material estimate

\[
|c_h|\ll (1+|h|/H)^{-12},
\qquad
H^{-1}\sum_h|c_h|(1+|h|/H)^3\ll1,
\]

from G583. There is no certified zero-mean or multiplicative orthogonality of `c_h` against the divisor modes in (646.16). G628 also proves that the Archimedean and modular h-phases have only `O(1)` oscillations on the material scale.

Thus the new arithmetic-main cancellation is itself a real theorem requirement; it is not furnished by the current smooth normalization.

## T08 — why separate positive character covariance still saturates

G628 already proves that for prime conductor `n~P`, since `R,G<n`, separate all-character second moments of the prime polynomials are exact diagonals. G646 sharpens the interpretation:

- principal-character removal is an `n`-adic uniform centering;
- the parity and odd small-prime modes (646.16) live at moduli unrelated to `n`;
- for every fixed small `d`, (646.18) makes them coherent in `n`.

Therefore a large sieve which first passes to positive norms in the separate `r` and `p` sequences cannot remove this arithmetic bias. A successful character theorem must keep the **joint slope/residual/material coefficient** until it has cancelled the nontrivial `(s,d)` spectrum.

No existing source-legal theorem checked in this project has this interface.

## T09 — fixed-shift compressed coordinate

There is a useful alternate way to see the same obstruction. Multiply each semiprime by its reduced material slope:

\[
m_i:=a_iq_i=a_ir_ip_i.
\]

Equation (646.2) becomes the exact additive relation

\[
\boxed{m_1-m_2=cn.}
\tag{646.22}
\]

and `m_i~P/e`. The dense factor `a_i~H/e` means this is not the same object as Evans' pure `E_2(m)E_2(m+h)` correlation; it is a weighted three-factor convolution with the exact coprimality `(a_1,a_2)=1` and physical material coefficients.

This coordinate is nevertheless useful conceptually:

- it explains why the missing object is an additive covariance on the P-scale;
- it also explains why a Hardy–Littlewood arithmetic main is natural;
- the bounded shift parameter is `c=k/e`, while the physical additive shift itself is the macroscopic fixed value `cn~P/e`;
- target averaging is still absent.

No checked current fixed-shift theorem accepts the actual dense-slope plus two-prime factorization with arbitrary physical weights and yields the required uniform logarithmic remainder.

## T10 — Evans primary-source comparison

Evans' primary Cambridge article proves asymptotics of the shape

\[
\text{E2 correlation}
\sim
\mathfrak S(h)\times(\text{product of one-point densities})
\]

for almost all additive shifts in specified ranges, with a restricted prime factor in the strongest E2–E2 theorem.

This source is not applicable to G646 because:

1. G646 has one fixed adversarial target and no permissible almost-all target/shift replacement;
2. after gcd extraction the live geometry has unequal growing slopes before compression;
3. after compression, the sequence contains the dense material factor with exact coprimality/one-count weights;
4. the shift `cn` is macroscopic, not an independently averaged short shift;
5. most importantly for the present attack, Evans' theorem **retains** the singular-series main rather than making it disappear under uniform centering.

Thus Evans supports the identification of the arithmetic main as the right object to model, but supplies no legal G646 estimate.

## T11 — sharpened theorem deficit

Route293 states one missing theorem:

\[
\mathcal E_{\rm raw}^{pr,cent}
\ll Q_0P L^{-4-\delta}.
\]

G646 splits this into two logically distinct tasks.

### Stage A — arithmetic-main cancellation/compensation

Let `W` denote the **actual signed/complex physical outer coefficient** after exact zero-shift compensation, including `c_h`, the root-number/reciprocity phase, one-count selector, localizers and all inherited gcd restrictions. Let `mathcal V(A,B,C)` denote the matching uniform archimedean prime-pair volume on the affine cell.

A sufficient first target is

\[
\boxed{
\left|
\sum_{\rm legal\ cells}
W\,(\mathfrak S(A,B,C)-1)\,\mathcal V(A,B,C)
\right|
\ll Q_0P L^{-4-\delta}.
}
\tag{646.23}
\]

Equivalently, using (646.16), prove fixed-log cancellation in the complete nontrivial divisor/Ramanujan spectrum `(s,d)ne(1,1)`.

This stage is absent from a coefficient-blind positive Selberg argument.

### Stage B — singular-series-centered fluctuation

After the arithmetic main is separated, prove

\[
\boxed{
\left|
\sum_{\rm legal\ cells}
W\,
\bigl(\mathcal I(A,B,C)-\mathfrak S(A,B,C)\mathcal V(A,B,C)\bigr)
\right|
\ll Q_0P L^{-4-\delta}.
}
\tag{646.24}
\]

A single theorem may prove (646.23) and (646.24) jointly, but any correct proof must account for both mechanisms. Merely proving an affine prime/E2 asymptotic with the standard singular series is not enough.

The parity mode shows that even Stage A contains a coherent order-one local component. A useful successor may therefore need a `W`-tricked/local-mode projector inserted before positivity, followed by an exact restoration of the removed arithmetic main. Such a projector is not currently constructed.

Classification: **new sharper open theorem interface**.

## T12 — consequence for the logarithmic ledger

If both (646.23) and (646.24) hold with any fixed `delta>0`, then Route293's desired raw energy estimate follows:

\[
\mathcal E_{\rm raw}^{pr,cent}
\ll Q_0P L^{-4-\delta}.
\]

The inherited Route125 lift then gives the fixed normalized cell

\[
|\mathcal U_{pr}|
\ll N L^{-1-\delta/2+o(1)}
=o(N/L),
\]

subject to Route276/G605's existing restoration condition when the symbolic `ell(N),M_eq(N)` factors are reintroduced.

G646 proves neither Stage A nor Stage B. Therefore it produces **no U1 deletion**.

## T13 — exact finite checker

Created `outputs/G646/check_g646.py`.

It verifies:

- 87,472 exact local-root and Euler/Ramanujan-mode identities on finite legal affine systems;
- six finite Euler-product identities;
- 199 exact rational U1 exponent ledgers;
- the rational fixed-gap proof target `S(A,B,C)-1>1/32`;
- the exact `R=H^2`, `RG=Q0`, `HRG=P`, and affine parameter exponent `3-5 beta` bookkeeping.

Current output:

```text
local-root/mode identities checked: 87472
finite Euler-product cases checked: 6
U1 exponent ledgers checked: 199
uniform singular-series gap proof target: S(A,B,C)-1 > 1/32
G646 exact structural checks: PASS
```

Finite checks diagnose algebra only; they do not prove the missing prime covariance theorem.

## T14 — final classification

G646 classification:

\[
\boxed{
\textbf{SHARPENED NEGATIVE / ARITHMETIC-MAIN OBSTRUCTION + TWO-STAGE THEOREM TARGET.}
}
\]

What is newly proved:

1. the Route293 affine two-prime singular series is uniformly separated from the uniform principal main:
   \[
   \mathfrak S(A,B,C)-1>1/32;
   \]
2. it has the exact divisor/Ramanujan decomposition (646.16), whose `(1,1)` term is precisely the uniform mode and whose remaining modes are the missing arithmetic covariance;
3. parity always contributes an exact nontrivial same-scale positive mode;
4. dominant small Ramanujan modes are coherent in `n~P` and cannot be removed by prime-modulus averaging;
5. therefore coefficient-blind positive Selberg/asymptotic centering cannot furnish the extra logarithm even if upgraded to an ideal Hardy–Littlewood asymptotic;
6. the correct successor must control both the signed arithmetic main (646.23) and the singular-series-centered fluctuation (646.24).

What is not proved:

- no fixed `L^{-delta}` physical covariance gain;
- no source-legal current theorem for Stage A or B;
- no U1 whole-route closure;
- no Goldbach proof.

Goldbach remains **OPEN**.
