# G490 RESULT — blind hostile certification of the M2 polylog lift compression

Date: 2026-08-30  
Durable child: `goldbach-g490-260830`  
Logical session: `s_5b7b123a837dd4526720e630`

## Verdict

**PASS — independent blind hostile certification of G478 / Route206.**  
**Component reduction only; no whole-M2 deletion. Goldbach remains OPEN.**

G490 independently rederived the near-primitive M2 lift compression from hostile-certified Route194/G448 conductor coordinates **before** reading G478 or Route206. The blind provisional derivation was frozen read-only first:

`PROVISIONAL.md` SHA-256  
`865986f6f1c3768d9f428a4a11bfda09fc0a6d65bc50ebae809ab5905a852635`.

Only after that freeze was G478/Route206 opened. The two derivations agree on the exact mechanism, exponent, family count, transition guardrail, and remaining obstruction.

The certified statement is as follows.

Let
\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2+o(1)},\qquad
U=P_1P_2=QH,
\qquad \frac47<\beta<\frac7{12}.
\]
In the Route194 squarefree conductor coordinates
\[
q=rs,
\]
localize a lift block by
\[
s\asymp S,
\qquad
r\asymp R_c:=Q/S.
\]
On the primitive numerator layer the exact induced-Gauss identity has already cancelled the apparent lift Möbius sign:
\[
\mu(q)\tau_q(\chi;A)
=\mu(r)\chi^*(s)\overline{\chi^*(A)}\tau_r(\chi^*).
\]
Thus the genuine lift coefficient is
\[
\boxed{\chi^*(s)/\phi(s),}
\]
not `mu(s)`.

If the dyadic block lies with fixed support margin inside
\[
\boxed{S^2H<Q,}
\tag{490.1}
\]
then summing the complete lift family before character Cauchy gives
\[
\boxed{
\mathfrak G(S)\ll Q^2H\,S^{-2}(\log N)^C,
}
\tag{490.2}
\]
for one fixed bookkeeping exponent `C`. Restoring Route125's exact `H^{-1}` Poisson normalization,
\[
\boxed{
\mathcal B(S)\ll N\,S^{-2}(\log N)^C.
}
\tag{490.3}
\]
Consequently, for every requested `A>0`, there is a fixed `B=B(A)` such that the complete lift tail
\[
\boxed{s>(\log N)^B}
\tag{490.4}
\]
is
\[
\boxed{O_A(N(\log N)^{-A}).}
\tag{490.5}
\]
The critical conductor family can therefore be compressed from `s=N^{o(1)}` to
\[
\boxed{1\le s\le(\log N)^B,}
\tag{490.6}
\]
including the primitive slice `s=1`.

The primitive slice and fixed small lifts remain critical. Route206 is a real dimension reduction, not an M2 proof.

---

## 1. Exact lift × material-frequency polynomial

G448's conductor factorization gives, on a dyadic lift block,
\[
\mathfrak G(S)
=
\sum_{r\asymp R_c}^{sf}
\frac{\mu(r)}{\phi(r)}
\sum_{\chi^*\bmod r}^{*}
\tau_r(\chi^*)\overline{\chi^*(N)}
P_{1,\chi^*}P_{2,\chi^*}L_{r,\chi^*},
\tag{490.7}
\]
where
\[
L_{r,\chi}
=
\sum_{s\asymp S\atop(s,r)=1}
\frac{W_r(s)\chi(s)}{\phi(s)}
\sum_{h\asymp H\atop(h,s)=1}
a_h\overline{\chi(h)}.
\tag{490.8}
\]
The smooth condition `rs~Q` is inside `W_r(s)`.

Condition (490.1) implies
\[
S<\sqrt{Q/H}=N^{(1-\beta)/2}<N^{\beta/2}\asymp P_i,
\]
since `beta>1/2`. Hence no prime in either `P_i` box can divide `s`; the exact factors `P_{i,chi}^{(s)}` reduce to `P_{i,chi}` throughout the compression range. Thus all essential lift dependence really is concentrated in (490.8).

---

## 2. Hostile check of the pure diagonal claim

For fixed `r`, expand `|L_{r,chi}|^2` and use character orthogonality. The surviving relation is
\[
\boxed{s_1h_2\equiv s_2h_1\pmod r.}
\tag{490.9}
\]

Because the supports are dyadic, the literal integer step requires a fixed constant margin in (490.1), e.g. after absorbing support constants
\[
C_0S^2H\le Q.
\tag{490.10}
\]
Since `r~Q/S`, (490.10) guarantees
\[
0<s_ih_j<r.
\]
Therefore (490.9) is the integer equality
\[
s_1h_2=s_2h_1.
\tag{490.11}
\]

The retained exact conductor restriction is
\[
(s_i,h_i)=1.
\tag{490.12}
\]
Hence `s_i/h_i` is reduced for both pairs, and uniqueness of a reduced fraction gives
\[
\boxed{s_1=s_2,\qquad h_1=h_2.}
\tag{490.13}
\]

This is the decisive theorem mechanism. It uses neither a random-sign assumption nor a nonexistent lift Möbius sign.

### Finite hostile checks

`outputs/G490/CHECKER.py` exhaustively tested toy dyadic boxes in the no-wrap range and found no off-diagonal collisions. It also located both failure modes required by the hostile audit:

- dropping `(s,h)=1` permits the exact equal-ratio collision `(2,2)` versus `(3,3)`;
- dropping the size barrier permits reduced modular off-diagonals, e.g.
  \[
  (s_1,h_1)=(2,3),\quad(s_2,h_2)=(3,2),\quad r=5,
  \]
  for which `4=9 mod 5` although `4!=9`.

So both hypotheses are structurally necessary.

---

## 3. Exact lift-frequency second moment

Equation (490.13) gives, after enlarging primitive characters to all characters for an upper bound,
\[
\sum_{\chi\bmod r}|L_{r,\chi}|^2
\ll
\phi(r)
\sum_{s\asymp S}\frac{|W_r(s)|^2}{\phi(s)^2}
\sum_{h\asymp H}|a_h|^2.
\tag{490.14}
\]

The totient mass has the strong uniform bound
\[
\boxed{
\sum_{s\asymp S}\frac1{\phi(s)^2}\ll \frac1S.
}
\tag{490.15}
\]
A self-contained proof is available from
\[
\frac n{\phi(n)}
=
\sum_{d\mid n}\frac{\mu^2(d)}{\phi(d)}.
\]
After squaring, counting multiples of `[d,e]`, and using `n~S`, the remaining double Euler series has local factor `1+O(p^{-2})` and hence converges absolutely. Thus no hidden `loglog` loss is needed in (490.15).

The legal smooth material weights satisfy
\[
\sum_{h\asymp H}|a_h|^2\ll H(\log N)^{O(1)}.
\]
Summing `r~R_c` yields
\[
\boxed{
\sum_{r\asymp R_c}\frac r{\phi(r)}
\sum_{\chi^*\bmod r}^{*}|L_{r,\chi^*}|^2
\ll
R_c^2\frac HS(\log N)^{C_1}.
}
\tag{490.16}
\]
The factor `S^{-1}` is the genuine lift compression.

---

## 4. Prime-pair moment and the same threshold

Put
\[
D_\chi=P_{1,\chi}P_{2,\chi}
=
\sum_{u\asymp U}c_u\chi(u).
\]
Ordered semiprime factorization has bounded multiplicity, so
\[
\sum_u|c_u|^2\ll U(\log N)^{C_2}.
\]
The classical primitive-character multiplicative large sieve gives
\[
\sum_{r\asymp R_c}\frac r{\phi(r)}
\sum_{\chi^*\bmod r}^{*}|D_\chi|^2
\ll (R_c^2+U)U(\log N)^{C_2}.
\tag{490.17}
\]

But
\[
R_c^2\ge U
\iff
\frac{Q^2}{S^2}\ge QH
\iff
S^2H\le Q.
\tag{490.18}
\]
Thus the **same condition** that kills all modular lift-frequency off-diagonals also makes the prime-pair large-sieve moment conductor-dominated.

This matching of the two thresholds is an important consistency check; no extra hidden range condition appears.

---

## 5. Cauchy ledger and final `S^{-2}` gain

For primitive `chi mod r`,
\[
|\tau_r(\chi)|=\sqrt r.
\]
Use
\[
\frac{\sqrt r}{\phi(r)}
=
\left(\frac r{\phi(r)}\right)^{1/2}
\left(\frac1{\phi(r)}\right)^{1/2},
\]
then Cauchy with (490.16) and the corresponding weighted form of (490.17). One obtains
\[
\begin{aligned}
|\mathfrak G(S)|
&\ll
\left(R_c^2\frac HS\right)^{1/2}
\left(R_c^{-1}(R_c^2+U)U\right)^{1/2}
(\log N)^C.
\end{aligned}
\tag{490.19}
\]
Under (490.18),
\[
|\mathfrak G(S)|
\ll R_c^{3/2}\sqrt{HU/S}(\log N)^C.
\]
Since `U=QH=R_cSH`,
\[
\sqrt{HU/S}=H\sqrt{R_c},
\]
and therefore
\[
\boxed{
\mathfrak G(S)\ll R_c^2H(\log N)^C
=Q^2H S^{-2}(\log N)^C.
}
\]
This is (490.2).

All restorations here have fixed logarithmic cost: smooth tensor/localizer pieces, physical logarithmic weights, totient weights, dyadic decomposition, and bounded semiprime representation multiplicity. In particular the argument does not hide an uncontrolled `N^{o(1)}` that could swallow the desired logarithmic gain.

---

## 6. Whole growing-lift tail

After the exact `H^{-1}` factor,
\[
\mathcal B(S)\ll NS^{-2}L^C,
\qquad L=\log N.
\]
The dyadic `S^{-2}` tail is geometrically summable. For a prescribed `A`, choosing for instance
\[
B>\frac{A+C+2}{2}
\]
gives arbitrary logarithmic saving for every block with `S>=L^B` that has the strict margin (490.10).

At the first-regime transition
\[
S\asymp\sqrt{Q/H}=Q^{1-\beta},
\]
there need not be literal diagonalization, but this is already a polynomial lift. Hostile-certified Route194/G448 gives fixed-power conductor saving on this transition collar and all larger lifts. Hence the two inputs combine without a gap and prove the complete tail statement (490.4)--(490.5).

On every compact M2 beta strip, the transition has a fixed positive power of `Q`; its existing fixed-power saving absorbs every logarithmic/localizer cost.

---

## 7. Unblind comparison and certification status

After freezing the blind provisional, G490 read:

- `outputs/G478/RESULT.md`, SHA-256 `32872271aa0c800f0f235fdca054a255a14185d0fbb452a62cbf7affd07dfcd7`;
- `PARENT_ROUTE_206_M2_polylog_lift_compression.md`, SHA-256 `28e1e8d7fa5815556769f9b3b59bf5545ef13860ad085e07a457daefcf802896`.

The statements matched the blind proof exactly. In particular G478 already says **with fixed margin** inside `S^2H<Q`, so G490's provisional concern about the strict boundary is a confirmation of G478's own guardrail, not a defect requiring modification.

Therefore:

- G478 main block bound: **PASS**;
- G478 pure-diagonal mechanism: **PASS**;
- full family/log ledger: **PASS**;
- arbitrary-log deletion of `s>log^B N`: **PASS**;
- transition handling by G448: **PASS**;
- claim that primitive/fixed small lifts are deleted: **not claimed and remains false/unproved**;
- whole M2 deletion: **not claimed**.

G490 supplies the blind hostile duplicate requested by Route206. The parent may therefore promote Route206's polylog-lift compression from **hostile duplicate pending** to **hostile-certified component reduction**.

---

## 8. Smallest honest remaining theorem target

After Route194 plus hostile-certified G478/G490 compression, a successor near-primitive theorem no longer needs uniformity over every subpower lift `s=N^{o(1)}`. For each requested logarithmic accuracy it suffices to control only
\[
\boxed{1\le s\le(\log N)^B}
\]
with the exact twist
\[
\chi^*(s)/\phi(s)
\]
and the retained `(h,s)=1` condition.

The indispensable face remains `s=1`, where there is no lift sum and no `S^{-2}` gain. A fixed positive-power joint primitive-conductor Gauss theorem stable under these polylogarithmic twists would still delete the balanced residual-free M2 component; G490 does not prove that theorem.

## Final classification

| Claim | G490 verdict |
|---|---|
| lift `mu(s)` survives exact conductor decomposition | **NO; refuted by Route194/G448 input** |
| summing `s` before Cauchy is legal in strict first regime | **PASS** |
| `(s,h)=1` plus no-wrap forces `s1=s2,h1=h2` | **PASS / proved independently** |
| `sum_{s~S} phi(s)^(-2) << 1/S` | **PASS / independently proved** |
| full block bound `Q^2 H S^-2 log^C` | **PASS** |
| all `s>log^B N` arbitrary-log negligible | **PASS** |
| exact transition included without margin | **NO; margin required, already stated by G478** |
| primitive `s=1` removed | **NO** |
| whole M2 removed | **NO** |
| Route206 hostile certification | **YES, G490 supplies blind duplicate** |
| Goldbach conjecture | **OPEN** |

No Lean/lake command was run. No push was performed. G490 writes only under `outputs/G490/`.
