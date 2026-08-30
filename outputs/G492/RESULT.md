# G492 RESULT — polylog M2 lifts: exact joint orthogonality is diagonal, so standard lift tools give no further deletion

Date: 2026-08-30  
Durable child: `goldbach-g492-260830`

## Verdict

**PROVED STRUCTURAL NO-GAIN FOR THE ASSIGNED STANDARD SMALL-LIFT MECHANISMS / NO M2 DELETION. Goldbach remains OPEN.**

G492 independently checked the Route206 interface and accepts its compression of the near-primitive M2 conductor family to
\[
\boxed{1\le s\le(\log N)^B.}
\]
However, summing these literal small lifts jointly does **not** yield a further arbitrary-logarithmic or fixed-power saving from any of the mechanisms requested in the task—exact lift orthogonality, finite-divisor expansion of `(h,s)=1`, natural amplification, generic hybrid large sieve, or treating `chi(s)/phi(s)` as an independent source of cancellation.

The decisive reason is stronger than a mere failure to find a theorem: throughout the full polylogarithmic range, the lift-frequency character Gram matrix is **exactly diagonal**. The primitive-character subspace is also asymptotically an isometry on prime-conductor packets. Thus the obvious joint second-moment route has no cross-`s` energy to cancel.

This is a structural no-free-lunch result for the audited methods, **not** a proof that the true linear sum over `s>1` cannot cancel. A genuinely joint cross-lift/Gauss/conductor theorem remains open.

---

## 1. Exact accepted Route206 interface

For the balanced residual-free M2 core,
\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2+o(1)},\qquad
U=P_1P_2=QH=N^{\beta+o(1)},
\qquad \frac47<\beta<\frac7{12}.
\tag{1}
\]

On the critical primitive-numerator layer `(Nh,q)=1`, write the squarefree modulus
\[
q=rs,\qquad (r,s)=1.
\]
The exact induced Gauss formula is
\[
\tau_q(\chi;A)
=c_s(A)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
\]
Since `(A,q)=1`, `c_s(A)=mu(s)`, while `mu(q)=mu(r)mu(s)`. Hence
\[
\boxed{
\mu(q)\tau_q(\chi;A)
=\mu(r)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
}
\tag{2}
\]
The lift Möbius sign cancels exactly. The surviving literal lift coefficient is
\[
\boxed{\chi^*(s)/\phi(s).}
\]

Because `(N,q)=1` and `N` is even, every critical `s` is odd and coprime to `N`. Put
\[
\mathcal S_B(N)
=\{s\le L^B:s\text{ squarefree and odd},\ (s,N)=1\},
\qquad L=\log N.
\tag{3}
\]
The exact residual moment has the form
\[
\begin{aligned}
\mathfrak G_{\le B}
={}&
\sum_{s\in\mathcal S_B(N)}
\sum_{r:\,rs\asymp Q}^{sf}
\frac{\mu(r)}{\phi(r)\phi(s)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(s)\overline{\chi^*(N)}\\
&\qquad\times H_{\chi^*}^{(s)}D_{\chi^*}W_{r,s},
\end{aligned}
\tag{4}
\]
where
\[
H_\chi^{(s)}
=\sum_{h\asymp H\atop(h,s)=1}a_h\overline{\chi(h)},
\qquad
D_\chi=P_{1,\chi}P_{2,\chi}.
\tag{5}
\]

For every fixed `B`,
\[
\boxed{L^{2B}H<Q}
\tag{6}
\]
with fixed power room because `beta<7/12`. Therefore Route206's exact-literal-congruence argument is valid uniformly on the whole residual polylog family. The Route206 compression is thus accepted as a legitimate starting point for G492.

---

## 2. Exact joint orthogonality across all remaining lifts

Fix `r` and absorb the legal smooth weights into coefficients `c_{s,h}`. Define
\[
L_{r,\chi}
=\sum_{s\in\mathcal S_B(N)}
\sum_{h\asymp H\atop(h,sr)=1}
 c_{s,h}\chi(s)\overline{\chi(h)}.
\tag{7}
\]

Character orthogonality identifies two pairs only if
\[
s_1h_2\equiv s_2h_1\pmod r.
\tag{8}
\]
But `s_i<=L^B`, `h_i~H`, and `r\gg Q/L^B`, so (6) implies
\[
|s_1h_2-s_2h_1|<r.
\]
Thus (8) is integer equality. Since the exact Route194 support retains `(s_i,h_i)=1`, both fractions are reduced and
\[
\boxed{s_1=s_2,\qquad h_1=h_2.}
\tag{9}
\]

Consequently the map `(s,h)->s\bar h mod r` is injective on the complete polylog support, and
\[
\boxed{
\sum_{\chi\bmod r}|L_{r,\chi}|^2
=\phi(r)\sum_{s,h}|c_{s,h}|^2.
}
\tag{10}
\]
There are literally no off-diagonal cross-lift terms to exploit in this second moment.

This answers the task's first and most natural idea: **joint exact orthogonality in `s` does not create cancellation; it diagonalizes the family.**

---

## 3. Primitive-character restriction does not reveal a hidden gain

For prime conductor `r`, primitive characters are all nonprincipal characters. If `M_r` is the number of active `(s,h)` pairs, then removing the principal character from (10) costs at most
\[
M_r\sum|c_{s,h}|^2.
\]
Since
\[
M_r\ll L^BH=o(r),
\]
one obtains
\[
\boxed{
\sum_{\chi\bmod r}^{*}|L_{r,\chi}|^2
\ge (r-1-M_r)\sum|c_{s,h}|^2
=(1-o(1))r\sum|c_{s,h}|^2.
}
\tag{11}
\]
Thus on prime-conductor packets the primitive subspace is itself asymptotically an isometry. The diagonal scale is genuine; it is not an artifact of enlarging from primitive to all characters.

---

## 4. Why `chi(s)/phi(s)` does not delete fixed lifts

The inverse-totient factor helps only when `s` grows with `N`. A fixed admissible lift has a fixed coefficient.

For example, on the infinite fixed-target family `N=2^k`, the lift `s=3` is admissible on the primitive layer, and
\[
\frac1{\phi(3)}=\frac12,
\qquad
\frac1{\phi(3)^2}=\frac14.
\tag{12}
\]
Therefore no argument based only on the norm of `1/phi(s)` can produce a factor tending to zero uniformly in the adversarial target.

For any fixed admissible `s_0>1`, multiplication by `chi(s_0)` is unitary in character space, `(h,s_0)=1` is only a finite-prime restriction, and `r~Q/s_0` remains at the same `N^{1/2}` power scale. Route206's `S^{-2}` gain is then only an `s_0`-dependent constant. After the original `H^{-1}` Poisson normalization, ordinary Cauchy plus the primitive multiplicative large sieve remains at the critical physical `N^{1+o(1)}` power scale.

This does not assert the true signed fixed-`s_0` packet is large; it says the audited standard method does not make it asymptotically negligible.

---

## 5. Finite-divisor expansion is an exact coordinate change, not a new sign source

Expanding
\[
1_{(h,s)=1}=\sum_{d\mid(h,s)}\mu(d)
\]
and writing `s=dt`, `h=d ell`, gives the exact identity
\[
\boxed{
\frac{\chi(s)}{\phi(s)}H_\chi^{(s)}
=
\sum_{dt=s}
\frac{\mu(d)}{\phi(d)\phi(t)}\chi(t)
\sum_\ell a_{d\ell}\overline{\chi(\ell)}.
}
\tag{13}
\]

This does expose a Möbius-looking `mu(d)`, including a `t=1` component, but it is not the lost independent lift sign:

- `d` is tied to the condition `d|h`;
- `dt=s<=L^B` remains polylogarithmic;
- the conductor support still depends on the whole product `s=dt`;
- recombining all divisor terms must reproduce the exact diagonal energy (10).

Hence no whole-packet log/power saving follows from the divisor expansion alone. A favorable individual divisor face cannot be promoted to the full M2 component without controlling the other faces.

---

## 6. Amplification and hybrid large sieve

A natural small-lift amplifier
\[
A_\chi=\sum_{s\le L^B}\alpha_s\chi(s)
\]
has its character norm fixed by the same exact orthogonality. Multiplication by one `chi(s_0)` is unitary, while a multi-lift amplifier pays its full diagonal coefficient norm. Thus amplification based only on the values `{chi(s):s<=L^B}` produces no free gain after Cauchy.

Likewise, combining `(s,h)` into one hybrid character polynomial does not create a longer useful averaging dimension. Its support has length at most `L^BH=o(r)`, and the generic large-sieve conductor term remains `r^2`. Equations (10)--(11) show that this is already sharp at the lift-frequency Gram-matrix level.

A successful amplifier or hybrid theorem would therefore need a new correlation with the full joint factor
\[
\mu(r)\tau_r(\chi)\overline{\chi(N)}D_\chi,
\]
not merely a repackaging of the small-lift character polynomial.

---

## 7. Gauss/root-number phase also gives no automatic cross-lift randomness

Keeping `chi(s)` attached to the Gauss factor rather than separating its second moment is the only remaining plausible direction among the assigned mechanisms. But exact primitive-character reassembly shows there is no independent random root-number phase.

Let
\[
K_r(a,b)
=\sum_{\chi\bmod r}^{*}\tau_r(\chi)\chi(a)\overline{\chi(b)}.
\]
The certified exact identity is
\[
K_r(a,b)
=\sum_{d\mid r}\phi(d)
 e_d\!\left(b\bar a\,\overline{r/d}\right).
\tag{14}
\]
For prime `r`,
\[
\boxed{K_r(a,b)=(r-1)e_r(b\bar a)+1.}
\tag{15}
\]

Putting
\[
a=s p_1p_2,\qquad b=Nh
\]
shows that the top divisor is precisely
\[
\phi(r)e_r\!\left(Nh\overline{s p_1p_2}\right),
\tag{16}
\]
the original reciprocal phase with the literal lift `s` inserted as a small cofactor. Thus Gauss/root-number averaging reassembles the physical kernel rather than supplying an extra independent sign.

Again, this does **not** rule out cancellation in the *linear sum across different lifts*. It rules out obtaining that cancellation for free from root-number orthogonality.

---

## 8. Principal and zero terms

The principal character is already power-negligible in the hostile-certified conductor ledger:
\[
\boxed{
\mathcal B_{\rm princ}\ll N^{\beta+o(1)},
\qquad \beta<7/12.
}
\tag{17}
\]
G492 does not reopen it.

The Route190 theorem-facing M2 moment is a separated **nonzero material-frequency** block `h~H`; the zero Poisson mode is outside this G492 small-lift moment. No new zero-mode assertion is made.

---

## 9. Sharp remaining theorem after G492

The meaningful unresolved object is now the **linear aggregate of nonprimitive polylog lifts**
\[
\boxed{
\begin{aligned}
\mathfrak G_{>1,B}
:={}&
\sum_{\substack{1<s\le L^B\\s\in\mathcal S_B(N)}}
\sum_{r:\,rs\asymp Q}^{sf}
\frac{\mu(r)}{\phi(r)\phi(s)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(s)\overline{\chi^*(N)}\\
&\qquad\times H_{\chi^*}^{(s)}D_{\chi^*}W_{r,s}.
\end{aligned}
}
\tag{18}
\]

Any theorem giving, for every fixed `A`,
\[
\boxed{
\mathfrak G_{>1,B}
\ll_{A,B}Q^2H(\log N)^{-A}
}
\tag{19}
\]
uniformly in the fixed adversarial target and the legal Route125 localizers would delete **all** `s>1` lifts and leave only `s=1`. Any fixed-power bound would be stronger.

G492 does not prove (19). Its contribution is to show that (19) must exploit genuinely **linear cross-`s`, cross-conductor, Gauss/semiprime phase cancellation before Cauchy**. It cannot be obtained merely from the small-lift coefficient norm, exact lift orthogonality, divisor expansion, a generic amplifier, or the standard hybrid large sieve.

---

## 10. Reproducibility

`outputs/G492/checker.py` independently checks the exact algebraic interfaces. Its final run reports:

- 764 induced-Gauss factorization / outer-Möbius cancellation cases, max error `8.269e-14`;
- 88 reduced `(s,h)` pairs with no off-diagonal collision;
- 833 finite-divisor-expansion cases, max error `5.344e-15`;
- 48 prime-conductor Gauss reassembly cases, max error `4.450e-12`;
- a nondecaying fixed-small-lift inverse-totient `L^2` mass.

Final line:

`ALL G492 CHECKS PASSED`

These computations verify finite identities only.

## 11. Claim classification

| Item | G492 verdict |
|---|---|
| Route206 compression to `s<=log^B N` | **independently checked / accepted** |
| joint small-lift full-character energy | **exactly diagonal** |
| prime-conductor primitive energy | **asymptotically saturated / proved lemma** |
| `chi(s)/phi(s)` alone deletes every fixed `s>1` | **NO** |
| divisor expansion creates an independent useful lift sign | **NO** |
| natural lift amplification gives a free gain | **NO at the audited norm level** |
| generic hybrid large sieve gives extra log/power saving | **NO at the audited interface** |
| Gauss/root-number average supplies independent randomness | **NO; it reassembles the reciprocal phase** |
| arbitrary-log/fixed-power bound for aggregate `s>1` moment (18) | **OPEN** |
| primitive face `s=1` | **OPEN / critical** |
| whole M2 deletion | **NO** |
| Goldbach conjecture | **OPEN** |

**Goldbach remains OPEN.**
