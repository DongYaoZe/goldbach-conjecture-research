# G492 TRACE — joint audit of the remaining polylogarithmic M2 lifts

Date: 2026-08-30  
Durable child: `goldbach-g492-260830`  
Logical session: `s_d9866486a1e0645db73ab8ca`  
Owned write scope: `outputs/G492` only.

## 0. Protocol and task

G492 asks whether the Route206 residual family
\[
1\le s\le (\log N)^B
\]
can be summed jointly with the primitive conductor/Gauss moment so that all literal lifts `s>1` become arbitrary-logarithmically or fixed-power negligible, leaving only the primitive face `s=1`.

The requested tests are exact orthogonality in `s`, finite-divisor expansion of `(h,s)=1`, amplification, hybrid large sieve, and possible cancellation from `chi(s)/phi(s)`. The Goldbach target `N` is fixed and adversarial throughout.

No Lean/lake. No push. No target average.

## 1. Sources and independently checked Route206 interface

Before using Route206 as a reduction, I independently checked its theorem-facing interface against:

- `PARENT_ROUTE_190_M2_joint_Gauss_character_critical_target.md`;
- hostile-certified `PARENT_ROUTE_194_hostile_certified_repaired_M2_conductor_critical.md`;
- `outputs/G448/RESULT.md`, SHA-256
  `339b6db84bcfa3e115449be68b82dea7755df177019de0573c0016b218339d0c`;
- `outputs/G478/RESULT.md`, SHA-256
  `32872271aa0c800f0f235fdca054a255a14185d0fbb452a62cbf7affd07dfcd7`;
- certified Route201/Route204 exact primitive-projector and Gauss/root-number reassembly notes.

Primary theorem interfaces independently inspected:

1. Robert C. Vaughan, *Math 571 Chapter 5: The Large Sieve* (2025), Theorem 4. Cached primary PDF SHA-256
   `4661a4e7660609e2967b05e315a131634663eb1c168d6f562cc9b8ed3ea91a1c`.
   The theorem is the primitive-character multiplicative large sieve, with the `q/phi(q)` weight and conductor term `N+Q^2`.
2. D. R. Heath-Brown, *Burgess's Bounds for Character Sums*, arXiv:1203.5219v2. Cached text SHA-256
   `fb80051d07ff02159861285107e8367f81db6de7f46b3a2f261ce99bfc42813d`.
   The introduction states the usual Burgess estimate and the mean-value length restrictions; a polylogarithmic interval is far below every fixed-power source-legal Burgess threshold.

The exact M2 scales are
\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2+o(1)},\qquad
U=P_1P_2=QH=N^{\beta+o(1)},
\qquad \frac47<\beta<\frac7{12}.
\tag{T1}
\]

On the fixed-power critical primitive-numerator layer `(Nh,q)=1`, write the squarefree modulus as
\[
q=rs,\qquad (r,s)=1.
\]
The induced-character Gauss factorization is exactly
\[
\tau_q(\chi;A)
=c_s(A)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
\tag{T2}
\]
Since `(A,q)=1`, `c_s(A)=mu(s)`, and the outer physical sign `mu(q)=mu(r)mu(s)` cancels the lift sign:
\[
\boxed{
\mu(q)\tau_q(\chi;A)
=\mu(r)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
}
\tag{T3}
\]
There is no surviving `mu(s)` in the literal lift coefficient.

Because `(N,q)=1` on this layer and `N` is even, `q`, hence `s`, is odd. Also `(s,N)=1`. Thus the residual G492 lift set is
\[
\mathcal S_B(N)
:=\{s\le L^B:s\text{ squarefree},\ s\text{ odd},\ (s,N)=1\},
\qquad L=\log N.
\tag{T4}
\]

The exact near-primitive moment may be written schematically as
\[
\begin{aligned}
\mathfrak G_{\le B}
={}&
\sum_{s\in\mathcal S_B(N)}
\sum_{r:\,rs\asymp Q}^{sf}
\frac{\mu(r)}{\phi(r)\phi(s)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(s)\overline{\chi^*(N)}\\
&\qquad\times H_{\chi^*}^{(s)}D_{\chi^*}\,W_{r,s},
\end{aligned}
\tag{T5}
\]
where
\[
H_{\chi}^{(s)}
=\sum_{h\asymp H\atop(h,s)=1}a_h\overline{\chi(h)},
\qquad
D_\chi=P_{1,\chi}P_{2,\chi}.
\tag{T6}
\]
At polylogarithmic `s`, the prime boxes are much larger than `s`, so the exact prime-side `(p_i,s)=1` restriction is automatic on the M2 prime support. Smooth localizers only supply bounded/polylogarithmic outer weights.

Route206's diagonal condition holds with enormous room over the *entire* residual range:
\[
L^{2B}H<Q
\tag{T7}
\]
for every fixed `B`, because `beta<7/12`. Hence the Route206 compression to `s<=L^B` is accepted as a legal starting reduction for G492.

## 2. Exact all-small-lift character Gram matrix

The central G492 check is stronger than a generic hybrid large sieve.

Fix a conductor `r` and absorb every legal outer weight into coefficients `c_{s,h}`. Consider
\[
L_{r,\chi}
:=\sum_{s\in\mathcal S_B(N)}
\sum_{h\asymp H\atop(h,sr)=1}
 c_{s,h}\,\chi(s)\overline{\chi(h)}.
\tag{T8}
\]
Only `s` with `rs` in the physical `q~Q` support are retained; taking an arbitrary subset does not affect the argument.

If two pairs contribute to the same character residue, then
\[
s_1h_2\equiv s_2h_1\pmod r.
\tag{T9}
\]
Since `s_i<=L^B`, `h_i~H`, and `r\gg Q/L^B`, (T7) gives
\[
|s_1h_2-s_2h_1|<r
\]
for all sufficiently large `N`. Thus (T9) is literal integer equality
\[
s_1h_2=s_2h_1.
\tag{T10}
\]
The retained exact coprimalities `(s_i,h_i)=1` make both fractions reduced, so
\[
\boxed{s_1=s_2,\qquad h_1=h_2.}
\tag{T11}
\]
Therefore `(s,h)->s\bar h (mod r)` is injective on the entire polylog-lift support, and full character orthogonality gives the exact Parseval identity
\[
\boxed{
\sum_{\chi\bmod r}|L_{r,\chi}|^2
=\phi(r)
\sum_{s,h}|c_{s,h}|^2.
}
\tag{T12}
\]
There are **no cross-`s` terms at all** in this quadratic energy.

This establishes a structural no-free-lunch for the most natural proposed joint treatment: summing all remaining lifts before the character Cauchy step does not create destructive interference in the lift-frequency second moment. It diagonalizes exactly.

## 3. Primitive characters do not hide an energy gain

One might object that (T12) sums all characters while (T5) uses primitive characters. Prime conductors show that no hidden gain is available from this distinction.

For prime `r`, the primitive characters are exactly the nonprincipal characters. Let `M_r` be the number of nonzero `(s,h)` coefficients in (T8). Injectivity gives the full energy `(r-1) sum|c|^2`. Removing the principal character subtracts only
\[
\left|\sum_{s,h}c_{s,h}\right|^2
\le M_r\sum_{s,h}|c_{s,h}|^2.
\]
But
\[
M_r\ll L^B H=o(r)
\]
because `r\gg Q/L^B`. Consequently
\[
\boxed{
\sum_{\chi\bmod r}^{*}|L_{r,\chi}|^2
\ge (r-1-M_r)\sum_{s,h}|c_{s,h}|^2
=(1-o(1))r\sum_{s,h}|c_{s,h}|^2
}
\tag{T13}
\]
on every such prime-conductor packet.

Thus the primitive subspace is itself asymptotically an isometry for this sparse polylog-lift transform. The standard second moment is not merely a loose all-character upper bound.

## 4. Why `chi(s)/phi(s)` alone cannot delete all `s>1`

The inverse-totient weight creates genuine decay only when `s` grows. It does not shrink a fixed lift with `N`.

For example, on the infinite adversarial target family `N=2^k`, the fixed lift `s=3` is admissible whenever the physical squarefree `q=3r` packet is present. Its coefficient has
\[
\frac1{\phi(3)}=\frac12,
\qquad
\frac1{\phi(3)^2}=\frac14.
\tag{T14}
\]
So no estimate based only on the norm of the inverse-totient lift coefficients can supply a factor tending to zero uniformly in `N`.

The finite checker records the cumulative odd-squarefree mass
\[
\sum_{3\le s\le X\atop s\ {m odd,sf}}\frac1{\phi(s)^2},
\]
which numerically stabilizes near a positive constant (already `>0.4` by `X=100`). This is a diagnostic, not an infinite asymptotic claim; the single `s=3` term (T14) is already enough for the uniform no-decay conclusion.

Likewise, for any fixed admissible `s_0>1`, multiplication by `chi(s_0)` is unitary in character space, `(h,s_0)=1` removes only a fixed-density finite-prime subset, and the conductor remains `r~Q/s_0=N^{1/2+o(1)}`. Route206/G478's block estimate then gives only an `s_0`-dependent constant improvement, not a logarithmic or power saving in `N`. After the original `H^{-1}` normalization the ordinary Cauchy/large-sieve method stays at the physical `N^{1+o(1)}` power scale.

This is a **standard-method criticality statement**, not a lower bound for the true signed packet.

## 5. Finite-divisor expansion of `(h,s)=1`

The exact expansion is
\[
1_{(h,s)=1}=\sum_{d\mid(h,s)}\mu(d).
\tag{T15}
\]
For squarefree `s`, write `s=dt` and `h=d\ell`. Then
\[
\boxed{
\frac{\chi(s)}{\phi(s)}H_\chi^{(s)}
=
\sum_{dt=s}
\frac{\mu(d)}{\phi(d)\phi(t)}\chi(t)
\sum_{\ell}a_{d\ell}\overline{\chi(\ell)}.
}
\tag{T16}
\]
The identity was checked exactly in `checker.py`.

Equation (T16) can make a Möbius factor `mu(d)` visible, including the `t=1` face. But this does not restore the missing independent `mu(s)` oscillation:

- `d` is tied to the divisibility `h=d ell`;
- `dt=s<=L^B`, so every new variable is still only polylogarithmic;
- the physical `r` support still depends on the product `s=dt`;
- summing the whole expansion and then taking the character second moment must reproduce the exact diagonal norm (T12).

Thus finite-divisor expansion is a useful coordinate change but supplies no arbitrary-log or fixed-power gain by itself. Isolating the Möbius-looking `t=1` face would be a component estimate, not a bound for the whole expanded packet.

## 6. Amplification and hybrid large sieve

### Natural lift amplifier

For an amplifier using only the small-lift character values,
\[
A_\chi=\sum_{s\le L^B}\alpha_s\chi(s),
\]
orthogonality in this sub-conductor range gives exactly its diagonal norm; there is no surplus family size to harvest. Multiplication by one `chi(s_0)` is unitary, and a multi-`s` amplifier pays the square norm `sum|alpha_s|^2` in the same character family.

Therefore a generic amplifier whose only new arithmetic input is the polylog set `{chi(s)}` cannot create a free gain after Cauchy. A successful amplifier would have to be designed around, and prove a new correlation with, the **joint** factor
\[
\mu(r)\tau_r(\chi)\overline{\chi(N)}D_\chi,
\]
which is precisely a new theorem rather than a consequence of amplification bookkeeping.

### Hybrid large sieve

Treating `(s,h)` as a combined Dirichlet polynomial has effective support size at most `L^B H=o(r)`, while the conductor family has scale `r~Q/L^{O(1)}`. The generic multiplicative large-sieve conductor term is still `r^2`; more importantly, (T12)--(T13) show that the lift-frequency Gram matrix is already diagonal/sharp before any generic hybrid inequality is invoked.

Hence a hybrid large sieve does not produce an additional logarithmic saving on the assigned family without a new phase-sensitive input.

## 7. Gauss/root-number reassembly: the lift phase is not independent randomness

The remaining plausible source of cancellation is to keep `chi(s)` attached to the Gauss/root-number factor instead of separating its second moment.

Opening the primitive Gauss sum and summing primitive characters has an exact reassembly formula. In the notation
\[
K_r(a,b)
:=\sum_{\chi\bmod r}^{*}\tau_r(\chi)\chi(a)\overline{\chi(b)},
\]
Route204's certified identity is
\[
K_r(a,b)
=\sum_{d\mid r}\phi(d)
 e_d\!\left(b\bar a\,\overline{r/d}\right).
\tag{T17}
\]
For prime `r` this is simply
\[
\boxed{
K_r(a,b)=(r-1)e_r(b\bar a)+1.
}
\tag{T18}
\]
The checker independently verified (T18) numerically in 48 nontrivial cases.

In G492 take
\[
a=s p_1p_2,\qquad b=Nh.
\]
Then the top divisor of (T17) is exactly
\[
\phi(r)e_r\!\left(Nh\overline{s p_1p_2}\right),
\tag{T19}
\]
namely the original reciprocal kernel with `s` inserted as a fixed small cofactor. Thus the normalized root-number phase and `chi(s)` do not become an independent random source; their exact character average reassembles the physical additive phase.

This does **not** prove that the linear sum over distinct `s>1` cannot cancel. It proves only that such cancellation is not supplied for free by Gauss/root-number orthogonality. Any successful cross-`s` estimate must be a genuinely new joint reciprocal/Gauss/conductor theorem.

## 8. Principal and zero terms

The principal-character conductor is already power-negligible in the hostile-certified Route194/G448 ledger:
\[
\mathcal B_{\rm princ}\ll N^{\beta+o(1)},
\qquad \beta<7/12.
\tag{T20}
\]
G492 does not reopen it.

The theorem-facing Route190 moment is explicitly one separated **nonzero material-frequency** block `h~H`. The zero Poisson mode is outside (T5), so the small-lift argument neither uses it nor creates a new zero-mode claim.

## 9. What remains open after G492

The audited standard mechanisms do **not** prove arbitrary-log or fixed-power negligibility of all `s>1`. The sharp remaining positive target can nevertheless be stated more narrowly than Route194.

Define the nonprimitive polylog-lift aggregate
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
\tag{T21}
\]

Any theorem of the form
\[
\boxed{
\mathfrak G_{>1,B}
\ll_{A,B}Q^2H\,L^{-A}
}
\tag{T22}
\]
for every requested `A`, uniformly in the fixed adversarial target and legal Route125 localizers, would delete **all** literal `s>1` lifts after restoring `H^{-1}`, leaving only `s=1`. A fixed-power estimate `Q^2H N^{-eta}` would of course be stronger.

Crucially, (T22) must exploit the *linear* joint phase across `s`, `r`, the Gauss sum and the semiprime polynomial before the exact diagonal second moments destroy it. G492 supplies no proof of (T22).

## 10. Finite diagnostics

`outputs/G492/checker.py` has SHA-256
`2a1a987a23c3c6af051ca31fbf55a7efcbb302784de15e140bd35ee7c3cdebf2` at creation time.

It verifies:

- 764 induced-Gauss / outer-Möbius cancellation cases, max error `8.269e-14`;
- exact reduced-pair diagonal on 88 `(s,h)` pairs;
- 833 divisor-expansion cases, max error `5.344e-15`;
- 48 prime-conductor Gauss reassembly cases, max error `4.450e-12`;
- the nondecaying fixed-small-lift inverse-totient `L^2` mass.

Final line:

`ALL G492 CHECKS PASSED`

These are finite algebra/numerical diagnostics only; they do not prove an infinite cancellation theorem.

## 11. Classification

- Route206 polylog compression interface: **independently checked / accepted**.
- Exact all-small-lift full-character Gram diagonal: **proved lemma**.
- Prime-conductor primitive near-isometry: **proved lemma**.
- `chi(s)/phi(s)` alone deletes fixed `s>1`: **NO**.
- Finite-divisor expansion creates a new independent lift sign: **NO**.
- Natural small-lift amplification gives a free gain: **NO at the norm/orthogonality level**.
- Generic hybrid large sieve beats the critical wall: **NO at the audited interface**.
- Gauss/root-number averaging gives independent randomness in `s`: **NO; exact reassembly returns the reciprocal kernel**.
- Arbitrary-log/fixed-power bound for the full linear aggregate (T21): **OPEN**.
- Primitive face `s=1`: **OPEN / still critical**.
- Whole M2 deletion: **NO**.
- Goldbach conjecture: **OPEN**.
