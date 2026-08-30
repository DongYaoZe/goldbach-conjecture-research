# G446 RESULT - hostile audit of the M2 joint Gauss-character critical compression

Status: **REPAIR. Core critical-wall reduction survives; the all-character large-sieve proof needs exact conductor repair. No M2 deletion. Goldbach OPEN.**

Blind provisional SHA-256:
`ba3784ddf65fb6b4acfd64cbb3d45787e893c160828e1069a02c33704cf4008a`.

G418 frozen RESULT SHA-256 independently verified:
`7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07`.

## Final verdict

The central Route190/G418 claim is **correct after repair**:

\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad P^2=QH=N^\beta,
\qquad 4/7<\beta<7/12,
\]

and exact multiplicative-character compression of

\[
\mathcal B=
H^{-1}\sum_{q\sim Q}\mu(q)\sum_{h\sim H}
\sum_{p_1,p_2\sim P}W\,e_q(Nh\overline{p_1p_2})
\]

reduces the direct fixed-power excess to an **exact power-critical wall**

\[
\boxed{\mathcal B\ll N^{1+o(1)}}.
\]

No ordinary separate second/fourth-moment refinement audited here gives a fixed-power saving on the whole M2 block. A genuinely joint phase theorem is still required.

However, G418's written derivation contains a real theorem-interface gap: it treats all characters modulo `q` as though the primitive-character large sieve could be applied after replacing every Gauss sum by the uniform bound `sqrt(q)`. That shortcut is false for the semiprime polynomial length `U=P^2=QH>Q`. Exact conductor-dependent Gauss factors repair the argument and preserve the final exponent.

Therefore the correct classification is

\[
\boxed{\textbf{REPAIR, not FAIL and not literal PASS}.}
\]

## 1. Exact character identity: PASS

For `(a,s)=1` and `x` a unit modulo `s`, with

\[
\tau_s(\chi)=\sum_{y\bmod s}\chi(y)e_s(y),
\]

unit-group Fourier inversion gives

\[
\boxed{
e_s(a\bar x)=\frac1{\varphi(s)}
\sum_{\chi\bmod s}\tau_s(\chi)\overline{\chi}(a)\chi(x).
}
\tag{1.1}
\]

This agrees with G418 (418.2). `outputs/G446/character_check.py` independently checks the normalization on small moduli.

For `g=(A,q)`, `q=gs`, `A=ga`,

\[
\boxed{e_q(A\bar x)=e_s(a\bar x),\qquad (a,s)=1.}
\tag{1.2}
\]

Thus primitive numerator descent is exact.

## 2. The squarefree/imprimitive Gauss ledger: repair required

The outer `mu(q)` forces `q` squarefree. If `chi mod q` is induced by primitive `chi^* mod r` and

\[
q=rm,\qquad (r,m)=1,
\]

then

\[
\boxed{
\tau_q(\chi)=\mu(m)\chi^*(m)\tau_r(\chi^*),
\qquad |\tau_r(\chi^*)|=\sqrt r.
}
\tag{2.1}
\]

Hence the physical coefficient is

\[
\boxed{
\mu(q)\tau_q(\chi)
=\mu(r)\chi^*(m)\tau_r(\chi^*).
}
\tag{2.2}
\]

Two consequences are essential.

First, imprimitive characters are often **much smaller** than the crude `sqrt(q)` Gauss bound; principal characters have `|tau_q(chi_0)|=1` for squarefree q. Second, the lift Möbius sign does not survive: the `mu(m)` in `mu(q)` cancels the `mu(m)` in the induced Gauss sum, leaving the phase `chi^*(m)`.

G418 notes only the upper bound `|tau_q(chi)|<=q^{1/2+o(1)}` and then applies a `Q^2` large-sieve moment to all characters. That loses precisely the information needed to make the all-character moment legal.

## 3. Explicit counterexample to the literal all-character moment step

G418 (418.5) claims, at fixed-power level,

\[
\sum_{q\sim Q}\sum_{\chi\bmod q}
|P_{1,\chi}P_{2,\chi}|^2
\ll Q^{2+o(1)}U,
\qquad U=P^2=QH.
\tag{3.1}
\]

As written with **all** characters, this is false.

Restrict just to prime moduli `q~Q`. Their principal character satisfies, for the positive unweighted prime box,

\[
P_{i,\chi_0}\asymp P/\log P,
\]

so the principal-character contribution alone is

\[
\gg \frac{Q}{\log Q}\frac{P^4}{\log^4P}.
\]

The claimed right side, with the true prime L2 mass, has power scale

\[
Q^2P^2.
\]

Their ratio at N-power level is

\[
\boxed{\frac{P^2}{Q}=H=N^{\beta-1/2}},
\]

which lies between `N^(1/14)` and `N^(1/12)`. This is a genuine fixed-power contradiction to the literal all-character `Q^2U` moment.

The issue is not cosmetic: the standard multiplicative large sieve in the form

\[
\sum_{r\le R}\sum_{\chi\bmod r}^{*}
\left|\sum_n a_n\chi(n)\right|^2
\ll (R^2+X)\sum_n|a_n|^2
\tag{3.2}
\]

is a primitive-character theorem. One must descend conductors before applying it.

## 4. Exact conductor decomposition repairs the critical wall

Let the primitive conductor be

\[
R=N^\rho,\qquad 0\le\rho\le1/2.
\]

Using (2.1)-(2.2), including the number of squarefree lifts `q=rm~Q`, and applying (3.2) at conductor `R` to the h-polynomial and semiprime polynomial gives the repaired physical bound

\[
F(R)
\ll N^{o(1)}\frac{P}{\sqrt{RH}}
\sqrt{(R^2+H)(R^2+P^2)}.
\tag{4.1}
\]

Its N-exponent is

\[
\boxed{
f_\beta(\rho)=
\frac14-\frac\rho2
+\frac12\max(2\rho,\beta-\tfrac12)
+\frac12\max(2\rho,\beta).
}
\tag{4.2}
\]

Equivalently,

\[
f_\beta(\rho)=
\begin{cases}
\frac14+\frac32\rho,&\rho\ge\beta/2,\\
\frac14+\frac12\rho+\frac12\beta,&(\beta-1/2)/2\le\rho\le\beta/2,\\
\beta-\frac12\rho,&0\le\rho\le(\beta-1/2)/2.
\end{cases}
\tag{4.3}
\]

Therefore

\[
\boxed{f_\beta(1/2)=1},
\]

and `f_beta(rho)<1` for every fixed-power gap `rho<=1/2-eta`. In the top branch, `R<=QN^{-eta}` gains at least `N^{-3eta/2}`.

The principal conductor `R=1` is especially harmless: with its exact Gauss factor the physical exponent is only `beta<7/12`.

Thus the imprimitive characters do **not** push Route190 above exponent 1. They instead show that the correct critical family is the near-full-conductor range

\[
R=Q N^{-o(1)}.
\]

This is the main repair to G418's proof.

## 5. Primitive numerator descent: wording repair

G418 derives, for `d=(Nh,q)=N^{lambda+o(1)}` in its first descent range,

\[
N^{1-3\lambda/2+o(1)}.
\]

This is correct as an exponent formula, but the statement that every nontrivial gcd layer is power-saving is too strong. A fixed integer `d>1`, or any subpower `d=N^{o(1)}`, has `lambda=0` and remains at

\[
N^{1+o(1)}
\]

at fixed-power scale. Only `d>=N^eta` gives a fixed-power improvement.

The repair is straightforward: include all subpower numerator-descended moduli

\[
q'=Q N^{-o(1)}
\]

among the critical variants of the joint theorem. Fixed-power descents are already handled by the standard moment bound.

So numerator descent still does **not** create an exponent above 1, but primitive `d=1` is not literally the only critical layer.

## 6. Full h restoration and smooth tensor separation: PASS

The blind audit independently confirms G418's two important normalization points.

1. The full material frequency family `h~H` must remain. The character second moment contributes `Q^2H`, and the original Poisson factor is `H^{-1}`. Freezing h would manufacture a false gain.
2. A compact smooth Route125 localizer can be tensor-separated with only polylogarithmic/subpower families and arbitrarily small smooth tails. This does not alter the N-power, but it prevents a single accidental logarithm from being promoted to an `o(N/log N)` theorem without a full log ledger.

The prime-product multiplicity is also benign: labeled boxes give bounded representation multiplicity; coincident boxes contribute only the ordered/unordered factor 2. The square diagonal `p_1=p_2` is absent in primitive squarefree M2 and is power-small if inserted and subtracted during factorization.

## 7. Why separate second/fourth moments still cannot cross the wall

After the conductor repair, focus on primitive characters of prime moduli `q~Q`. This subfamily alone already shows fixed-power saturation.

For the h-polynomial, `H<q`, so orthogonality gives

\[
\sum_{\chi\ne\chi_0}|H_\chi|^2\asymp qH.
\]

Summed over prime q, this has `Q^2H` power scale.

For one prime polynomial, since `P<q`,

\[
\sum_{\chi\ne\chi_0}|P_\chi|^2\asymp q\,\#\{p\asymp P\}.
\]

Cauchy across the `~q` nonprincipal characters forces

\[
\sum_{\chi\ne\chi_0}|P_\chi|^4
\gg q\,(\#\{p\asymp P\})^2,
\]

so the fourth moment has exactly the standard `Q^2P^2` N-power up to logarithms. Hence no uniform theorem that merely improves the separate h-second or prime-fourth moments can replace the `Q^2` conductor term by `Q^{2-delta}`.

The equivalent `L^2-L^4-L^4` Holder allocation for the two prime sums reproduces the same critical exponent.

### Short-character bounds do not help

Here

\[
H=Q^{2\beta-1},
\qquad 1/7<2\beta-1<1/6.
\]

Pólya-Vinogradov gives `sqrt(Q) log Q`, worse than the trivial `H`. Burgess becomes nontrivial only beyond the `Q^{1/4+o(1)}` threshold, also much longer than the material h-range. Smaller conductors where Burgess can help are already power-safe by (4.2).

Therefore the whole residual-free M2 block still requires a **genuinely joint** phase theorem (or a structurally different method that never factorizes these moments).

## 8. Repaired exact joint theorem target

Route190's numerical target remains right, but its scope must be sharpened.

On the primitive numerator layer define the **exact all-character** moment

\[
\mathfrak G_{\rm exact}
=\sum_{q\sim Q}^{sf}\frac{\mu(q)}{\varphi(q)}
\sum_{\chi\bmod q}
\tau_q(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi},
\tag{8.1}
\]

with the exact conductor-dependent `tau_q(chi)`, not the uniform replacement `sqrt q`.

A sufficient theorem on every compact M2 beta-strip is

\[
\boxed{
\mathfrak G_{\rm exact}
\ll Q^2H\,N^{-\eta}
}
\tag{8.2}
\]

for some fixed `eta>0`, uniformly in fixed adversarial `N` and the legal Route125 separated localizers, **and uniformly under the subpower numerator-descent/coprimality variants**. Equivalently, after conductor decomposition it is enough to prove the corresponding primitive-character estimate uniformly for the near-full conductors `r=QN^{-o(1)}` and lift phases `chi^*(m)`; all conductors with `r<=QN^{-eta_0}` are already fixed-power small by (4.2).

Restoring `H^{-1}` gives

\[
\mathcal B\ll N^{1-\eta+o(1)}=o(N/\log N).
\]

Thus **any fixed positive joint power gain still suffices**, exactly as Route190 intended.

If every tensor/descent restoration is explicitly only `log^C N`, a sufficiently large joint logarithmic saving would also suffice. No such ordinary separate-moment saving is obtained here.

## 9. PASS / FAIL / REPAIR table

| Claim | G446 classification |
|---|---|
| Exact reciprocal character Fourier completion | **PASS** |
| Full `h~H` and `H^{-1}` restoration | **PASS** |
| Smooth tensor separation costs no fixed N-power | **PASS** |
| Prime-product multiplicity / `p_1\ne p_2` bookkeeping | **PASS** |
| Standard method lands at power exactly `N^1` | **PASS after conductor repair** |
| Apply primitive large sieve directly to all characters after `|tau|<=sqrt q` | **FAIL** |
| Exact conductor decomposition restores the `N^1` ceiling | **PASS / proved repair** |
| Physical `mu(q)` gives extra cancellation on imprimitive lifts | **FAIL**; its lift Möbius factor cancels in the Gauss formula |
| Every nontrivial numerator gcd layer is fixed-power small | **REPAIR**; only fixed-power gcds are |
| Separate second/fourth moments yield a fixed-power whole-M2 saving | **FAIL** |
| Any fixed-power gain in the repaired joint Gauss-character moment deletes residual-free M2 | **PASS (conditional theorem interface)** |
| M2/H5/Goldbach is proved | **FAIL / open** |

## 10. Final research conclusion

The blind duplicate independently recovered the same strategic compression as G418, so the new coordinate is real: character completion removes the previous direct-FS fixed-power deficit and exposes a genuinely critical joint moment.

But the proof cannot legally skip conductor bookkeeping. The correct chain is

\[
\boxed{
\text{exact character completion}
\to
\text{exact Gauss conductor decomposition}
\to
\text{primitive large sieve by conductor}
\to
N^{1+o(1)}.
}
\]

After this repair, lower conductors and fixed-power numerator descents are easier, while near-full conductors/subpower descents remain exactly critical. That leaves the same sharp research target: simultaneous cancellation in

\[
\mu(q)\tau_q(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}
\]

before separate Cauchy/Hölder destroys the phase.

**Goldbach remains open.**
