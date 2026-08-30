# G448 RESULT — conductor lifting removes all polynomial lifts, but the lift Möbius sign cancels exactly and the near-primitive M2 wall survives

Date: 2026-08-30  
Durable child: `goldbach-g448-260830`  
Logical session: `s_5d5280bee496870a43ec12f1`

## Classification

**Verdict:** `partial_positive / lift-sign-refuted / near-primitive-target`.

G448 attacks the Route190 joint Gauss-character moment by decomposing every character modulo the squarefree Route125 modulus by its primitive conductor. The decomposition is exact and produces a useful conductor theorem, but it does **not** close any complete M2 beta strip.

The central facts are:

1. If `q=rs` is squarefree and `chi mod q` is induced by the primitive character `chi* mod r`, then on the primitive numerator layer `(A,q)=1`,
   \[
   \boxed{
   \tau_q(\chi;A)
   =\mu(s)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
   }
   \tag{448.1}
   \]
2. Since the Route190 modulus coefficient is
   \[
   \mu(q)=\mu(r)\mu(s),
   \]
   the hoped-for lift sign cancels **exactly**:
   \[
   \boxed{
   \mu(q)\tau_q(\chi;A)
   =\mu(r)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
   }
   \tag{448.2}
   \]
   There is no surviving `mu(s)` available for a random-sign or Möbius-cancellation argument.
3. Nevertheless the smaller Gauss conductor gives a real gain when the lift quotient is polynomially large. For every compact M2 beta strip and every fixed
   \[
   0<\delta<\frac5{12},
   \]
   the total contribution of characters with
   \[
   \boxed{s=q/r\ge Q^\delta}
   \]
   obeys
   \[
   \boxed{
   \mathfrak G_{s\ge Q^\delta}
   \ll Q^2H\,Q^{-3\delta/2+o(1)}.
   }
   \tag{448.3}
   \]
   After restoring the Route125 material-frequency prefactor `H^{-1}` this becomes
   \[
   \boxed{
   \mathcal B_{s\ge Q^\delta}
   \ll N^{1-3\delta/4+o(1)},
   }
   \tag{448.4}
   \]
   hence this whole large-lift conductor region is deletable at `o(N/log N)`.
4. The principal character is much smaller still:
   \[
   \boxed{
   \mathfrak G_{\rm princ}\ll QH^2N^{o(1)},
   \qquad
   H^{-1}\mathfrak G_{\rm princ}\ll QH=N^{\beta+o(1)}.
   }
   \tag{448.5}
   \]
5. The unresolved fixed-power obstruction is therefore sharply localized to the **near-primitive conductor family**
   \[
   \boxed{s=q/r\le Q^\delta,}
   \tag{448.6}
   \]
   and in particular the exact primitive slice `s=1`. Fixed or subpower lift quotients give no fixed-power conductor drop. The `s=1` slice is precisely a primitive-character version of the original Route190 joint moment and still sits at the critical `Q^2H` scale under ordinary Cauchy + multiplicative large sieve.

Thus conductor lifting yields a literal theorem on a large arithmetic subfamily, but it does not provide a complete M2 deletion. The correct successor target is a **near-primitive conductor-twisted joint Gauss theorem**, not a signed-Möbius theorem in the lift quotient.

Goldbach remains open.

---

## 1. Route190 normalization retained exactly

The residual-free balanced M2 anatomy is
\[
\frac47<\beta<\frac7{12},
\qquad
Q=N^{1/2},
\qquad
P_1,P_2=N^{\beta/2+o(1)},
\]
\[
H=N^{\beta-1/2+o(1)},
\qquad
U=P_1P_2=N^{\beta+o(1)}=QH.
\tag{448.7}
\]

After the Route125 smooth tensor separation, one primitive-numerator character block is
\[
\boxed{
\mathfrak G
=\sum_{q\sim Q}^{sf}
\frac{\mu(q)}{\phi(q)}
\sum_{\chi\bmod q}
\tau_q(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi},
}
\tag{448.8}
\]
where
\[
H_\chi=\sum_{h\sim H}w_H(h)\overline{\chi(h)},
\qquad
P_{i,\chi}=\sum_{p\sim P_i}w_i(p)\chi(p).
\tag{448.9}
\]
The separated smooth weights have polylogarithmic normalized derivative cost. The original Route125 Poisson normalization is
\[
\boxed{H^{-1}.}
\tag{448.10}
\]

The unique fixed-power worst numerator layer is `(Nh,q)=1`; the nontrivial gcd layers were already reduced in G418 and are power-saving. Since the fixed Goldbach target `N` is even, `(N,q)=1` also makes the primitive-layer modulus `q` odd. No average over `N` is introduced anywhere below.

Ordinary Cauchy + multiplicative large sieve gives only
\[
\mathfrak G\ll Q^2H N^{o(1)},
\tag{448.11}
\]
which becomes `N^{1+o(1)}` after (448.10). G448 keeps the complete `h` family and asks whether conductor lifting improves (448.11).

---

## 2. Exact conductor/Gauss factorization

Let `chi mod q` have primitive conductor `r|q`, induced by `chi* mod r`, and write
\[
q=rs.
\tag{448.12}
\]
For the squarefree Route190 modulus,
\[
(r,s)=1,
\qquad r,s\text{ squarefree}.
\tag{448.13}
\]

For an arbitrary integer `A`, define
\[
\tau_q(\chi;A)
=\sum_{x\bmod q}\chi(x)e_q(Ax).
\tag{448.14}
\]
CRT splits the additive character into its `r` and `s` components. Since the induced character is `chi*` on the `r` component and principal on the lift component, one obtains exactly
\[
\tau_q(\chi;A)
=
\left(\sum_{x_r\in(\mathbb Z/r\mathbb Z)^*}
\chi^*(x_r)e_r(A\bar s x_r)\right)
\left(\sum_{x_s\in(\mathbb Z/s\mathbb Z)^*}
 e_s(A\bar r x_s)\right).
\tag{448.15}
\]
The second factor is the Ramanujan sum `c_s(A)`. Primitivity of `chi*` gives
\[
\sum_{x_r}\chi^*(x_r)e_r(Bx_r)
=\overline{\chi^*(B)}\tau_r(\chi^*)
\tag{448.16}
\]
for every `B`, with the right side interpreted as zero when `(B,r)>1`. Hence
\[
\boxed{
\tau_q(\chi;A)
=c_s(A)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
}
\tag{448.17}
\]

This gives the complete vanishing/factorization law needed here.

- If `(A,r)>1`, then (448.17) vanishes.
- For `A=1`, the usual imprimitive Gauss sum is nonzero exactly when the lift quotient is squarefree and coprime to the primitive conductor. In the present squarefree `q` family that condition is automatic.
- If `(A,q)=1`, then
  \[
  c_s(A)=\mu(s),
  \]
  and (448.17) reduces to (448.1).
- For the principal character, `r=1`, `s=q`, and
  \[
  \tau_q(\chi_0;A)=c_q(A).
  \]

The finite checker `conductor_lift_checker.py` verified (448.17) in 4,088 squarefree induced-character/additive-frequency cases, including nonprimitive additive frequencies, with maximum numerical error `2.191e-12`. It separately verified the exact `mu(s)` cancellation on the primitive numerator layer.

Riesel--Vaughan's primary paper gives the corresponding classical energy statement: if `q*` is the conductor of `chi`, then `|tau(chi)|^2=q*` when `q/q*` is squarefree and coprime to `q*`, and zero otherwise. Their conductor decomposition is an independent source-level cross-check of the modulus/conductor ledger. G448 needs the phase-sensitive refinement (448.17), which is proved directly above rather than imported heuristically.

---

## 3. The lift Möbius sign disappears, not merely weakens

On the primitive Route190 layer `A=Nh` with `(A,q)=1`, insert (448.1) and
\[
\mu(q)=\mu(r)\mu(s).
\]
Then
\[
\mu(q)\tau_q(\chi;A)
=\mu(r)\mu(s)^2
\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*)
\]
and squarefreeness gives
\[
\boxed{
\mu(q)\tau_q(\chi;A)
=\mu(r)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
}
\tag{448.18}
\]

Thus the literal conductor decomposition of (448.8) is
\[
\boxed{
\begin{aligned}
\mathfrak G
={}&\sum_{rs\sim Q}^{sf}
\frac{\mu(r)}{\phi(r)\phi(s)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(s)\overline{\chi^*(N)}\\
&\hspace{3em}\times
H_{\chi^*}^{(s)}
P_{1,\chi^*}^{(s)}
P_{2,\chi^*}^{(s)},
\end{aligned}}
\tag{448.19}
\]
where
\[
H_{\chi^*}^{(s)}
=\sum_{h\sim H\atop(h,s)=1}w_H(h)\overline{\chi^*(h)},
\tag{448.20}
\]
\[
P_{i,\chi^*}^{(s)}
=\sum_{p\sim P_i\atop(p,s)=1}w_i(p)\chi^*(p).
\tag{448.21}
\]
Coprimality with `r` is already encoded by extending `chi*` by zero.

Equation (448.19) is the key G448 structural result. The lift quotient remains present, but its coefficient is
\[
\boxed{\chi^*(s)/\phi(s),}
\tag{448.22}
\]
not `mu(s)chi*(s)/phi(s)`.

Therefore a proof which says "sum the conductor lifts with the Möbius signs `mu(s)` before Cauchy" is not merely unproved; it is based on a sign which the exact Gauss law cancels identically.

The surviving arithmetic sign is `mu(r)` on the primitive conductor itself.

---

## 4. Principal character is power-negligible

For `chi_0 mod q`, the conductor is `r=1`, so on `(Nh,q)=1`
\[
\tau_q(\chi_0)=\mu(q).
\]
The outer modulus coefficient therefore gives
\[
\mu(q)\tau_q(\chi_0)=1.
\tag{448.23}
\]
There is no oscillation, but the normalization is enough.

Using only the trivial lengths in (448.9),
\[
|H_{\chi_0}|\ll H,
\qquad
|P_{1,\chi_0}P_{2,\chi_0}|\ll U,
\]
and `phi(q)=Q^{1+o(1)}` on `q~Q`, one gets
\[
\mathfrak G_{\rm princ}
\ll
Q\frac{HU}{Q}N^{o(1)}
=HU N^{o(1)}
=QH^2N^{o(1)}.
\tag{448.24}
\]
After restoring `H^{-1}`,
\[
\boxed{
\mathcal B_{\rm princ}
\ll QH N^{o(1)}
=U N^{o(1)}
=N^{\beta+o(1)}.
}
\tag{448.25}
\]
Since `beta<7/12`, this is a large fixed-power saving. The physical Route125 logarithms and all polylogarithmic smoothing costs are harmless here.

Hence the principal character is not the M2 wall.

---

## 5. A literal large-lift conductor theorem

Dyadically localize
\[
s\asymp S,
\qquad
r\asymp R=Q/S.
\tag{448.26}
\]
For one fixed `s`, discard the harmless phases `mu(r)`, `chi*(s)` and `overline{chi*(N)}` only **after** the exact cancellation (448.18). Since
\[
|\tau_r(\chi^*)|=r^{1/2},
\qquad
\phi(r)=r^{1+o(1)},
\]
Cauchy over `(r,chi*)` gives
\[
\begin{aligned}
|\mathfrak G_s|
\ll{}&\frac{R^{-1/2+o(1)}}{\phi(s)}
\left(\sum_{r\asymp R}\sum_{\chi^*}^{*}
|H_{\chi^*}^{(s)}|^2\right)^{1/2}\\
&\times
\left(\sum_{r\asymp R}\sum_{\chi^*}^{*}
|P_{1,\chi^*}^{(s)}P_{2,\chi^*}^{(s)}|^2\right)^{1/2}.
\end{aligned}
\tag{448.27}
\]

The classical multiplicative large sieve gives, uniformly in the fixed lift `s`,
\[
\sum_{r\asymp R}\sum_{\chi^*}^{*}
|H_{\chi^*}^{(s)}|^2
\ll (R^2+H)H\,N^{o(1)},
\tag{448.28}
\]
while unique factorization of the ordered prime product gives
\[
\sum_n|c_n^{(s)}|^2\ll U N^{o(1)}
\]
and hence
\[
\sum_{r\asymp R}\sum_{\chi^*}^{*}
|P_{1,\chi^*}^{(s)}P_{2,\chi^*}^{(s)}|^2
\ll (R^2+U)U\,N^{o(1)}.
\tag{448.29}
\]
The `s`-dependent coprimality exclusions only decrease coefficient norms.

Since
\[
\sum_{s\asymp S}\frac1{\phi(s)}=N^{o(1)},
\tag{448.30}
\]
triangle over the dyadic lift block gives
\[
\boxed{
\mathfrak G(S)
\ll
R^{-1/2}
\sqrt{(R^2+H)H}
\sqrt{(R^2+U)U}\,N^{o(1)}.
}
\tag{448.31}
\]

This already sums the whole conductor-lift family in the block and restores its cardinality through `1/phi(s)`; no missing factor `S` is hidden.

### Piecewise M2 evaluation

Recall
\[
H=Q^{2\beta-1+o(1)},
\qquad
U=Q^{2\beta+o(1)}.
\tag{448.32}
\]

#### A. `1<=S<=Q^{1-beta}`

Here `R^2>=U`, so (448.31) becomes
\[
\boxed{
\mathfrak G(S)
\ll Q^2H\,S^{-3/2}N^{o(1)}.
}
\tag{448.33}
\]

#### B. `Q^{1-beta}<=S<=Q^{3/2-beta}`

Here `H<=R^2<=U`, and
\[
\boxed{
\mathfrak G(S)
\ll Q^2H\,
Q^{-(1-\beta)}S^{-1/2}N^{o(1)}.
}
\tag{448.34}
\]

#### C. `Q^{3/2-beta}<=S<=Q`

Here `R^2<=H`, and
\[
\boxed{
\mathfrak G(S)
\ll Q^2H\,
Q^{-(5/2-2\beta)}S^{1/2}N^{o(1)}.
}
\tag{448.35}
\]
Even at `S=Q`, the ratio to the critical wall is
\[
Q^{-2(1-\beta)}
\le Q^{-5/6+o(1)}.
\]

The three formulas agree at their transition scales. Exact rational checks are included in `conductor_lift_checker.py`.

### Uniform consequence

Across the full open M2 strip,
\[
1-\beta>\frac5{12}.
\]
Therefore, for every fixed
\[
0<\delta<\frac5{12},
\]
all dyadic blocks with `S>=Q^delta` satisfy
\[
\boxed{
\mathfrak G(S)
\ll Q^2H\,Q^{-3\delta/2+o(1)}.
}
\tag{448.36}
\]
Summing `O(log Q)` lift blocks preserves the same fixed power, proving (448.3).

This is a genuine theorem, not a heuristic conductor count.

---

## 6. Why the full M2 moment still does not improve

The gain in §5 begins only when the lift quotient is polynomially large. The exact conductor decomposition retains the following near-primitive family:
\[
1\le s\le Q^\delta,
\qquad r\asymp Q/s.
\tag{448.37}
\]

At `s=1`, the character is primitive modulo `q=r`, and (448.19) is exactly
\[
\boxed{
\sum_{r\sim Q}^{sf}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\overline{\chi^*(N)}
H_{\chi^*}P_{1,\chi^*}P_{2,\chi^*}.
}
\tag{448.38}
\]
Ordinary Cauchy + multiplicative large sieve returns
\[
Q^2H N^{o(1)}
\]
with no conductor gain at all.

Fixed small `s>1` is the same fixed-power geometry: `r~Q/s` is still of size `Q^{1+o(1)}`, `|tau_r|~Q^{1/2+o(1)}`, and the twist `chi*(s)` has modulus one. Formula (448.33) gives only a constant or subpower factor `s^{-3/2}`, not `N^{-eta}`.

Thus conductor lifting alone cannot prove a complete beta strip. There is a literal primitive slice with no lift to sum, and arbitrarily small/subpower lifts do not change any `N` exponent.

This is a structural no-go for the proposed *source* of the gain, not an impossibility theorem for cancellation in (448.38). A new theorem could still exploit the surviving joint phase
\[
\boxed{
\mu(r)\tau_r(\chi^*)\overline{\chi^*(N)}
H_{\chi^*}P_{1,\chi^*}P_{2,\chi^*}.
}
\tag{448.39}
\]
But that is precisely a new primitive-conductor Gauss-moment theorem, not Möbius cancellation in the lift quotient.

---

## 7. Summing lifts before Cauchy: exact audit

For fixed primitive conductor `r` and primitive character `chi*`, the lift variable enters (448.19) schematically as
\[
\sum_{s:\,rs\sim Q}
\frac{\chi^*(s)}{\phi(s)}
H_{\chi^*}^{(s)}
P_{1,\chi^*}^{(s)}P_{2,\chi^*}^{(s)}W(rs/Q).
\tag{448.40}
\]
There is no `mu(s)`.

When `Q/r` is long, ordinary character-sum cancellation in `chi*(s)` is conceivable and can only improve the already power-saving large-lift range of §5. It cannot fix the near-primitive range because:

- at `s=1` there is no lift sum at all;
- for fixed small `s`, the sum has only finitely many lift points;
- for `s=N^{o(1)}`, any saving depending only on lift length is at most subpower unless a new joint theorem also uses the conductor/Gauss phase.

Thus "sum the lifts before Cauchy" is a useful reorganization for low conductors, but it does not cross the Route190 fixed-power wall uniformly.

The energy precedent in Riesel--Vaughan is consistent with this conclusion: after squaring a Gauss sum the lift factor becomes `mu(s)^2`, so ordinary energy cannot recover a signed lift either. In the present *linear* signed moment the cancellation is even sharper: the Route190 `mu(s)` is exactly consumed before any Cauchy step.

---

## 8. General additive frequencies and numerator gcd layers

Equation (448.17) also records what happens off the primitive numerator layer:
\[
\tau_q(\chi;A)
=c_s(A)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
\]
If a prime divisor of the lift quotient also divides `A`, the Ramanujan factor is not `-1` at that prime; it may instead have size `p-1`. Therefore one must not extend the primitive-layer `mu(s)` cancellation formula blindly to `(A,q)>1`.

Route190/G418 already gives the legal treatment: put
\[
d=(Nh,q),
\qquad q=dq',
\qquad Nh=dA',
\]
then the reciprocal phase descends exactly to primitive numerator modulo `q'`. Those `d>1` layers are fixed-power smaller; the unique critical layer is `d=1`.

Accordingly G448 applies its conductor theorem only after the already-certified numerator descent. The general Ramanujan formula above is retained to prevent a false sign transfer across the gcd layers.

No target average is used; `N` remains an arbitrary fixed even integer throughout.

---

## 9. Full Route125 restoration ledger

### Material frequencies

The theorem-facing moment contains the complete `h~H` Dirichlet polynomial. No individual frequency is frozen. After all conductor estimates, the original Route125 Poisson factor `H^{-1}` is restored exactly. Hence (448.3) yields (448.4), while the near-primitive wall remains exactly `N^{1+o(1)}` under the standard estimate.

### Smooth weights

Route125/G418 supplies a finite polylogarithmic tensor/Fourier--Mellin separation of the smooth transformed weight. In the conductor coordinates `q=rs`, for fixed `s` the separated `q`-weight is simply a bounded smooth outer coefficient in `r` and can be discarded in the Cauchy upper bound. The `s`-dependent coprimality restrictions in (448.20)--(448.21) only decrease the relevant `L^2` coefficient norms.

All tensor pieces, dyadic `S` blocks, Abel endpoint operations and divisor functions cost `N^{o(1)}` only.

### Route125 logarithms

The physical factor
\[
\frac{\log b\log f}{\log(mf)}
\]
is at most logarithmic on the macroscopic M2 support. Every fixed-power gain in §4 or §5 absorbs this and any other polylogarithmic loss. No logarithmic deletion is claimed for the unresolved near-primitive moment.

### Prime support

The semiprime coefficient product has bounded ordered representation multiplicity, so
\[
\sum_n|c_n^{(s)}|^2\ll U N^{o(1)}
\]
uniformly in `s`. No extra `P_1P_2` family factor is restored after (448.29).

---

## 10. Sharpened theorem target after G448

Choose any fixed
\[
0<\delta_0<\frac5{12}.
\]
Define the near-primitive conductor moment
\[
\boxed{
\begin{aligned}
\mathfrak G_{\rm near}(\delta_0)
:={}&
\sum_{\substack{rs\sim Q\\s\le Q^{\delta_0}}}^{sf}
\frac{\mu(r)}{\phi(r)\phi(s)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\chi^*(s)\overline{\chi^*(N)}\\
&\times
H_{\chi^*}^{(s)}P_{1,\chi^*}^{(s)}P_{2,\chi^*}^{(s)}.
\end{aligned}}
\tag{448.41}
\]

A sufficient successor theorem on any compact M2 beta strip is:
\[
\boxed{
\mathfrak G_{\rm near}(\delta_0)
\ll Q^2H\,Q^{-\eta}
}
\tag{448.42}
\]
for some fixed `eta>0`, uniformly in fixed adversarial `N` and the legal Route125 smooth localizers.

Combined with (448.36), this would give for the whole joint moment
\[
\mathfrak G
\ll Q^2H
\left(Q^{-\eta}+Q^{-3\delta_0/2}\right)N^{o(1)},
\]
and hence, after `H^{-1}`,
\[
\mathcal B
\ll
N^{1-\min(\eta/2,3\delta_0/4)+o(1)}.
\tag{448.43}
\]
That would delete the balanced residual-free M2 core.

The theorem must exploit the near-primitive joint conductor phase, especially the `s=1` slice. It should **not** be formulated as a theorem exploiting `mu(s)`, because no such coefficient exists after exact Gauss factorization.

Equivalently, the indispensable primitive subtarget is already
\[
\boxed{
\sum_{r\sim Q}^{sf}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\overline{\chi^*(N)}
H_{\chi^*}P_{1,\chi^*}P_{2,\chi^*}
\ll Q^2H\,Q^{-\eta}.
}
\tag{448.44}
\]
G448 does not prove (448.42) or (448.44).

---

## 11. Primary-source and project-source provenance

Project inputs read independently:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `tasks/G448.md`, SHA-256 `D92F388E9C6756F85629866E751E5F6BBB92B0F7D20022AFDA2DF548C08AE71E`.
- Route125, SHA-256 `353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085`.
- Route162, SHA-256 `F59E827CE58928B8C8F1CD55132967BEEEED5D185DB73386BAACCD4CC1757A5D`.
- Route190, SHA-256 `92BC30A96972EC5575F51A46C63479C87DCF5A3E2738A8C2659B30981AA28707`.
- Frozen G418 RESULT, SHA-256 `7005A9EF592FDC99CE9FDF66388498F87F67A97E8681432FA82E60AB6B1F6B07`.

Primary/classical source checks:

- H. Riesel and R. C. Vaughan, *On sums of primes*, Arkiv för Matematik 21 (1983), 45--74, DOI `10.1007/BF02384300`. On printed p.65 they decompose the Gauss energy by primitive conductor and record `|tau(chi)|^2=q*` when the lift quotient is squarefree and coprime to the conductor, and zero otherwise. This directly cross-checks the conductor magnitude/vanishing law used here.
- H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119--134, DOI `10.1112/S0025579300004708`. The classical multiplicative character large sieve is the only external analytic inequality used in §5.

The exact phase formula (448.17), the cancellation (448.18), and the M2 lift exponent ledger are derived in this child and checked independently by `conductor_lift_checker.py`; no random-sign hypothesis is used.

---

## 12. Final parent-facing classification

| Claim | G448 verdict |
|---|---|
| Every `chi mod q` on squarefree `q` decomposes uniquely by primitive conductor `r|q` | verified |
| General induced Gauss factorization | `(448.17)` proved |
| Primitive numerator gives a lift factor `mu(s)` inside the Gauss sum | verified |
| Route190 outer `mu(q)` leaves a usable `mu(s)` lift sign | **refuted: it cancels exactly** |
| Principal character is critical | refuted; final scale `N^{beta+o(1)}` |
| Polynomial lift `s>=Q^delta` is critical | refuted; gain at least `Q^{-3delta/2}` in the moment |
| Conductors `r<=Q^{1-delta}` can be deleted for fixed `delta<5/12` | proved on the M2 joint moment |
| Fixed/subpower lift quotients automatically give a fixed-power gain | no |
| Primitive `s=1` slice disappears after conductor decomposition | no; it is the core surviving target |
| Summing lifts before Cauchy yields full M2 closure | no |
| A surviving `mu(s)`-signed conductor theorem is the right target | no; wrong sign ledger |
| Near-primitive joint Gauss theorem `(448.42)` would close M2 | yes, sufficient new theorem target |
| Goldbach conjecture | open |

## Bottom line

Conductor decomposition is useful, but for a different reason than the proposed Möbius-lift heuristic. The exact induced Gauss sum contributes its own `mu(s)`, so the Route190 modulus sign `mu(q)` consumes the lift Möbius sign completely. What remains is a primitive-conductor sign `mu(r)` and a unit twist `chi*(s)`.

The reduction nevertheless proves that **all polynomially imprimitive characters are already harmless**: every fixed conductor drop `q/r>=Q^delta` gives a power saving, uniformly throughout the balanced M2 strip. The principal character is even smaller. Thus Route190 can be sharpened from an all-character target to a near-primitive target.

The fixed-power M2 wall is now concentrated in `s<=Q^delta`, above all the primitive slice `s=1`. Closing it requires cancellation in the joint primitive-conductor phase `mu(r) tau_r(chi*) overline{chi*(N)} H_chi P1_chi P2_chi`; it cannot come from a nonexistent lift Möbius sign.

No Lean/lake command was run. No push was performed. This child wrote only under `outputs/G448/`.
