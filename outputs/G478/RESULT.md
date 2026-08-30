# G478 RESULT — lift-twist orthogonality compresses near-primitive M2 to polylogarithmically many lifts

Date: 2026-08-30  
Durable child: `goldbach-g478-260830`

## Verdict

**Positive component reduction / no whole-M2 deletion. Goldbach remains OPEN.**

Route194 leaves the balanced residual-free M2 critical family in conductor coordinates
\[
q=rs,
\qquad r=QN^{-o(1)},
\qquad s=N^{o(1)},
\]
with exact lift coefficient
\[
\frac{\chi^*(s)}{\phi(s)},
\]
not a Möbius sign.

G478 proves that if a dyadic lift block has
\[
s\asymp S,
\qquad r\asymp R_c:=Q/S,
\]
and lies with fixed margin inside
\[
\boxed{S^2H<Q,}
\tag{1}
\]
then summing the entire lift family **before** the character Cauchy step gives
\[
\boxed{
\mathfrak G(S)
\ll Q^2H\,S^{-2}(\log N)^C.
}
\tag{2}
\]
Here
\[
Q=N^{1/2},
\qquad
H=N^{\beta-1/2},
\qquad
U=P_1P_2=N^\beta=QH,
\qquad
\frac47<\beta<\frac7{12},
\]
and `C` is a fixed localizer/logarithmic bookkeeping constant.

This improves G448's first-regime conductor estimate
\[
Q^2H S^{-3/2}N^{o(1)}
\]
by an additional factor `S^{-1/2}` coming from genuine character cancellation in the lift twist.

After restoring the Route125 Poisson factor `H^{-1}`,
\[
\boxed{
\mathcal B(S)
\ll N S^{-2}(\log N)^{C_*}.
}
\tag{3}
\]
Therefore, for every requested fixed `A>0`, one can choose a fixed `B=B(A)` such that the complete tail
\[
\boxed{s>(\log N)^B}
\]
is `O_A(N log^{-A}N)`. The unresolved conductor family may thus be reduced from all `s=N^{o(1)}` to only
\[
\boxed{1\le s\le(\log N)^B,}
\tag{4}
\]
a polylogarithmic number of literal lifts.

The primitive face `s=1` remains exactly critical. Fixed small lifts also receive only constant savings. Hence this is a genuine compression useful to a later joint theorem, not an M2 deletion.

---

## 1. Exact Route194 starting point

On the primitive numerator layer, Route194/G448 gives
\[
\mu(q)\tau_q(\chi;A)
=
\mu(r)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*),
\]
for squarefree `q=rs`, so the hoped-for `mu(s)` sign cancels exactly.

The dyadic conductor block is
\[
\begin{aligned}
\mathfrak G(S)
={}&
\sum_{r\asymp R_c}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\overline{\chi^*(N)}P_{1,\chi^*}P_{2,\chi^*}\\
&\times
\sum_{s\asymp S\atop rs\asymp Q}
\frac{W(rs/Q)\chi^*(s)}{\phi(s)}H_{\chi^*}^{(s)},
\end{aligned}
\tag{5}
\]
where
\[
H_\chi^{(s)}
=
\sum_{h\asymp H\atop(h,s)=1}a_h\overline{\chi(h)}.
\tag{6}
\]

Inside (1), and in particular throughout all subpower lift blocks, one also has
\[
S<P_i\asymp Q^\beta.
\]
Hence no prime in either prime box divides `s`, so the exact restrictions satisfy
\[
P_{i,\chi}^{(s)}=P_{i,\chi}.
\]
All nontrivial `s`-dependence is therefore in the lift twist and the h-coprimality.

---

## 2. Lift × h energy is purely diagonal

For fixed `r`, define
\[
L_{r,\chi}
=
\sum_{s\asymp S}
\frac{W(rs/Q)\chi(s)}{\phi(s)}
\sum_{h\asymp H\atop(h,s)=1}a_h\overline{\chi(h)}.
\tag{7}
\]

Summing over all characters modulo `r` and using exact character orthogonality produces the congruence
\[
s_1h_2\equiv s_2h_1\pmod r.
\tag{8}
\]

On fixed dyadic supports, condition (1) with margin implies
\[
|s_1h_2-s_2h_1|<r.
\]
Thus (8) is the literal equality
\[
s_1h_2=s_2h_1.
\tag{9}
\]

Crucially Route194 retains
\[
(s_i,h_i)=1.
\]
Therefore both fractions `s_i/h_i` are reduced, and (9) forces
\[
\boxed{s_1=s_2,\qquad h_1=h_2.}
\tag{10}
\]
So the lift×frequency character energy has no off-diagonal at all.

This is exactly where the task's instruction to retain `s`-dependent coprimality matters: the coprimality is the mechanism that kills scalar-multiple solutions.

A self-contained divisor expansion gives
\[
\sum_{s\asymp S}\frac1{\phi(s)^2}\ll\frac1S.
\tag{11}
\]
Hence
\[
\boxed{
\sum_{r\asymp R_c}\frac r{\phi(r)}
\sum_{\chi\bmod r}^{*}|L_{r,\chi}|^2
\ll R_c^2\frac HS(\log N)^C.
}
\tag{12}
\]

---

## 3. Cauchy after the complete lift sum

Put
\[
D_\chi=P_{1,\chi}P_{2,\chi}
=
\sum_{n\asymp U}c_n\chi(n).
\]
The ordered semiprime coefficient has
\[
\sum_n|c_n|^2\ll U(\log N)^C.
\]

Vaughan's primitive-character multiplicative large sieve (Theorem 4) gives
\[
\sum_{r\asymp R_c}\frac r{\phi(r)}
\sum_{\chi}^{*}|D_\chi|^2
\ll(R_c^2+U)U(\log N)^C.
\tag{13}
\]
Therefore
\[
\sum_{r\asymp R_c}\frac1{\phi(r)}
\sum_{\chi}^{*}|D_\chi|^2
\ll R_c^{-1}(R_c^2+U)U(\log N)^C.
\tag{14}
\]

For primitive `chi`,
\[
|\tau_r(\chi)|=\sqrt r,
\qquad
\frac{\sqrt r}{\phi(r)}
=
\left(\frac r{\phi(r)}\right)^{1/2}
\left(\frac1{\phi(r)}\right)^{1/2}.
\]
Cauchy using (12) and (14) yields
\[
\mathfrak G(S)
\ll
\left(R_c^2\frac HS\right)^{1/2}
\left(R_c^{-1}(R_c^2+U)U\right)^{1/2}
(\log N)^C.
\tag{15}
\]

Condition (1) is equivalent at power scale to
\[
R_c^2>U.
\]
Using `R_c=Q/S` and `U=QH`, (15) becomes exactly (2):
\[
\boxed{
\mathfrak G(S)\ll Q^2H S^{-2}(\log N)^C.
}
\]

At polynomial lift scale `S=Q^delta`, this gives a `Q^{-2delta}` moment gain in the strict first regime, improving the earlier `Q^{-3delta/2}` there. Polynomial lifts were already harmless by Route194; the new strategic gain is at logarithmic/subpower scale.

---

## 4. Polylogarithmic compression

Equation (3) gives
\[
\mathcal B(S)\ll NS^{-2}L^{C_*},
\qquad L=\log N.
\]
Choose
\[
B>\frac{A+C_*}{2}.
\]
Then every `S>=L^B` contributes `O_A(NL^{-A})`, and the dyadic `S^{-2}` tail is geometrically summable. Thus the whole near-primitive lift family outside (4) is arbitrary-log negligible.

The future theorem-facing family has only `O(L^B)` lift values and retains exactly
\[
\frac{\chi^*(s)}{\phi(s)},
\qquad
(h,s)=1.
\]
This is the requested genuine shrinkage of the critical family.

---

## 5. Why Burgess / Pólya–Vinogradov do not make the remaining family finite

For the residual family `s<=L^B`,
\[
r=Q L^{-O(1)},
\qquad
S=r^{o(1)}.
\]

Heath-Brown's primary statement of Burgess gives, for cube-free `r` and fixed `k>=2`,
\[
\sum_{M<n\le M+T}\chi(n)
\ll_{\varepsilon,k}
T^{1-1/k}r^{(k+1)/(4k^2)+\varepsilon}.
\]
It beats the trivial interval length only when
\[
\frac{\log T}{\log r}>rac{k+1}{4k}+O(\varepsilon),
\]
and the right side is always `>1/4` for fixed `k`. A polylogarithmic lift interval has exponent `o(1)`, so Burgess is not nontrivial in the source-legal range. Heath-Brown's corresponding mean-value theorem also requires a fixed positive-power length and does not apply at polylog scale.

Pólya–Vinogradov has conductor scale `sqrt(r) log r`, vastly larger than the trivial polylogarithmic lift length.

The arithmetic factor `1/phi(s)` and `(h,s)=1` do not create a hidden legal use of these pointwise theorems: after ordinary divisor expansion they only produce character intervals no longer than the original lift interval.

No pretentious theorem is invoked positively. A stronger short-character theorem would need uniform control of all primitive characters on polylogarithmic intervals with the exact arithmetic twist and coprimality; this is outside the audited source interfaces.

Thus G478 proves a polylog compression, not a finite-lift deletion.

---

## 6. Endpoint and no-free-lunch facts

1. **Primitive face `s=1`.** No `S^{-2}` asymptotic gain exists. This is exactly the Route194 primitive joint Gauss target and remains open.
2. **Fixed small `s>1`.** The gain is only a constant `s^{-2}`, so these cells cannot be discarded at `o(N/log N)` merely from G478.
3. **Slowly growing lift.** Any `S->infinity` gives genuine decay; `S=(log N)^B` gives `(log N)^{-2B}` before bookkeeping.
4. **First-regime boundary.** At `S=Q^(1-beta)`, one has `S^2H=Q`; the literal-congruence argument has no fixed margin. G478 uses a strict margin. Route194/G448 remains the authority at the transition and beyond.
5. **Fixed adversarial target.** `N` remains fixed; its character phase has modulus one and no target averaging is used.

---

## 7. Parent-facing consequence

The corrected successor theorem can be sharpened.

It is no longer necessary to state a new joint theorem uniformly over all subpower lifts `s=N^{o(1)}`. For each desired logarithmic accuracy it suffices to prove the near-primitive joint Gauss estimate uniformly for only
\[
1\le s\le(\log N)^B,
\]
including the exact primitive slice `s=1`, with the `chi(s)/phi(s)` twist and h-coprimality preserved.

A fixed positive-power primitive joint theorem stable under these polylogarithmic twists would still delete the balanced residual-free M2 component together with Route194/G478. G478 does not prove such a theorem.

---

## 8. Reproducibility and classification

`outputs/G478/checker.py` / `checker.txt` verify exact exponent identities and a finite CRT-diagonal model. Final line:

`ALL G478 EXACT CHECKS PASSED`

| Claim | G478 verdict |
|---|---|
| exact lift coefficient `chi*(s)/phi(s)` | **hostile-certified Route194/G448 input** |
| summing lifts before Cauchy is legal | **YES** |
| retained `(h,s)=1` creates pure lift-energy diagonal | **proved lemma** |
| `sum_{s~S}1/phi(s)^2 << 1/S` | **proved lemma** |
| semiprime character large sieve | **primary-source literature** |
| new block bound `Q^2 H S^-2 log^C` | **proved component theorem** |
| compress all `s=N^o(1)` tails to `s<=log^B N` | **proved arbitrary-log consequence** |
| Burgess/PV further reduce polylog lifts to a finite family | **NO in their source-legal ranges** |
| primitive `s=1` face removed | **NO** |
| whole M2 deleted | **NO** |
| Goldbach conjecture | **OPEN** |

**Goldbach remains OPEN.**
