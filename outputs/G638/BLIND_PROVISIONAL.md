# G638 BLIND PROVISIONAL — H4 coherent r_g={1,2} recombination and third pole

Date: 2026-08-31
Blind fence: written before reading `outputs/G630`, Route295, Route298, or any synthesis derived from them.
Inputs used: hostile-certified Routes261/279/288, plus the pre-G630 Route250/251/282 definitions needed to unpack the already-certified bare coefficient. No G630-derived source was read.

## Provisional classification

**PROVED BARE-ARITHMETIC LEMMA / OPEN LOCALIZED ASYMPTOTIC.**

On the complete coherent exceptional H4 branch `r_g in {1,2}`, the r_g=1 and r_g=2 rows do **not** cancel at the exceptional pole. In the only genuinely paired 2-adic cell, the normalized local recombination factor is

\[
\boxed{1-2^{-s-i\tau}},
\]

which is nonzero at every real exceptional zero `s=beta0>0` because

\[
|2^{-\beta_0-i\tau}|=2^{-\beta_0}<1.
\]

Moreover the target-coprime outer variable is literally a new `mu(v)chi(v)` direction and therefore contributes another

\[
\boxed{1/L(s,\chi)}
\]

factor, with a nonzero finite target Euler multiplier. Thus, at the **bare separated pole algebra** level, the coherent H4 exceptional main has a third exceptional pole direction in addition to the primitive-projector pole and the long-`n` exceptional pole.

This is not a full localized triple-residue asymptotic. The physical `(M,g)=1` mask, compact factor/ratio localizers, endpoints and the material-`tau` kernel remain coupled to the rows and must stay explicit.

Goldbach remains OPEN.

---

## 1. Certified starting point

For one heavy-H4 row Route261 gives

\[
q=Bu=ga,\qquad C=gc,\qquad C-qn=gM,\qquad (a,c)=1,
\]

and, after the primitive collapse,

\[
\mathcal P_q^{(\tau)}(gM)
=1_{\mu^2(g)=1}1_{(M,g)=1}\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
\]

The physical H4 coefficient also contains `mu(u)`. Hence the signed factor which must be preserved is

\[
\boxed{\mu(u)\mu(g)g^{-i\tau}.}
\]

Route279 supplies a possible primitive real exceptional character `chi` of conductor

\[
q_0=2^\nu d,\qquad d\ \text{odd},\qquad \nu\in\{0,2,3\},
\]

with simple real zero `beta0`, and the primitive-projector exceptional pole

\[
-\frac{L'(s-i\tau,\chi)}{L(s+i\tau,\chi)}
\]

at `s=beta0-i tau` with residue

\[
-\frac{L'(\beta_0-2i\tau,\chi)}{L'(\beta_0,\chi)}.
\]

The same-character long-`n` branch has coefficient `mu(n)chi(n)`, hence a second `1/L(s,chi)` pole direction.

The coherent condition is

\[
Q_*:=q_0/(q_0,2)\mid c,
\]

equivalently

\[
r_g=q_0/(q_0,c)\in\{1,2\}.
\]

For `r_g=1`,

\[
\chi(c-an)=\chi(-a)\chi(n),
\]

while for the repaired `r_g=2` collar (`nu=2` or `3`),

\[
\boxed{\chi(c-an)=-\chi(-a)\chi(n)}.
\]

The latter sign is checked independently below from the primitive real characters modulo 4 and modulo 8.

---

## 2. Squarefree target-sharing split and exact bare coefficient

Split squarefree `u` uniquely as

\[
u=hv,\qquad h\mid\operatorname{rad}(C),\qquad (v,C)=1.
\]

Then

\[
g_h=(Bh,C)
\]

is independent of `v`, because `(v,C)=1`. Write

\[
\sigma(r_g)=
\begin{cases}
+1,&r_g=1,\\
-1,&r_g=2.
\end{cases}
\]

On the coherent same-character unit support, the complete **bare arithmetic coefficient** is

\[
\sigma(r_g)
\mu(hv)\mu(g_h)g_h^{-i\tau}
\chi\!\left(-\frac{Bhv}{g_h}\right).
\]

Since `(v,C)=1` and `g_h` is independent of `v`, this factors exactly as

\[
\boxed{
A_{\tau}(h)\,\mu(v)\chi(v),
}
\]

where

\[
A_{\tau}(h)
=
\sigma(r_g(h))
\mu(h)\mu(g_h)g_h^{-i\tau}
\chi\!\left(-\frac{Bh}{g_h}\right).
\]

This identity is coefficientwise at the bare arithmetic level. It does **not** remove the physical `(M,g_h)=1` mask or the localized integral attached to that row.

---

## 3. Independent mod-4/8 phase check

For `nu=2`, the primitive 2-adic character is the nontrivial character modulo 4. If `a,n` are odd, then

- `r_g=1` means `c=0 mod 4`, and
  \[
  \chi_4(c-an)=\chi_4(-a)\chi_4(n);
  \]
- `r_g=2` means `c=2 mod 4`, and direct evaluation on the two odd residue classes gives
  \[
  \chi_4(c-an)=-\chi_4(-a)\chi_4(n).
  \]

For `nu=3`, both primitive real characters modulo 8 satisfy the analogous table. If `c=0 mod 8`, the sign is `+`; if `c=4 mod 8`, the sign is `-`.

`blind_local_check.py` checks every odd residue class for the mod-4 character and both primitive real mod-8 characters.

---

## 4. Exact 2-adic recombination table

Assume now `nu in {2,3}`. Put

\[
b=v_2(B),\qquad c_2=v_2(C),\qquad \epsilon=v_2(h)\in\{0,1\}.
\]

Because `v` is target-coprime, it is odd on this branch. On a nonempty squarefree primitive row,

\[
\gamma:=v_2(g_h)=b+\epsilon\le1.
\]

Also `a=Bh/g_h` is odd, and

\[
v_2(C/g_h)=c_2-b-\epsilon.
\]

Therefore

\[
r_g=
\begin{cases}
1,&c_2-b-\epsilon\ge\nu,\\
2,&c_2-b-\epsilon=\nu-1,
\end{cases}
\]

and the row is incoherent if `c_2-b-epsilon<nu-1`.

Normalize by the common odd/unit character factor. The 2-adic sign contributed by the **physical pair** `mu(u)mu(g)` is

\[
(-1)^{\epsilon+\gamma}=(-1)^b,
\]

which is independent of `epsilon`. The `g^{-i tau}` factor contributes

\[
2^{-i\tau(b+\epsilon)},
\]

and the outer Dirichlet factor `h^{-s}` contributes `2^{-s epsilon}`.

Set

\[
x:=2^{-s-i\tau}.
\]

The normalized nonempty 2-adic local factors are then:

| `b=v2(B)` | `v2(C)` | coherent rows | normalized factor |
|---:|---:|---|---|
| 0 | `nu-1` | only `epsilon=0`, `r_g=2` | `-1` |
| 0 | `nu` | `epsilon=0`: `r_g=1`; `epsilon=1`: `r_g=2` | `1-x` |
| 0 | `>=nu+1` | both rows have `r_g=1` | `1+x` |
| 1 | `nu` | only `epsilon=0`, `r_g=2` | `+2^{-i tau}` |
| 1 | `>=nu+1` | only `epsilon=0`, `r_g=1` | `-2^{-i tau}` |
| `>=2` | any | squarefree `g` impossible | empty |

The only cell in which an `r_g=1` row and an `r_g=2` row genuinely recombine is therefore

\[
\boxed{v_2(B)=0,\qquad v_2(C)=\nu,}
\]

and its exact bare local polynomial is

\[
\boxed{1-2^{-s-i\tau}.}
\]

At the exceptional pole `s=beta0`,

\[
|1-2^{-\beta_0-i\tau}|
\ge 1-2^{-\beta_0}>0.
\]

Hence **the two coherent rows do not cancel at the exceptional pole**.

The same lower bound also proves `1+x` is nonzero there; the singleton factors are trivially nonzero.

This is stronger than saying the collar is “not attenuated”: even the most cancellation-friendly exact bare recombination has a strictly nonzero local factor at `beta0`.

---

## 5. Why the physical Möbius signs do not restore cancellation

The tempting but incorrect comparison is to line up the `r_g=1` and `r_g=2` character phases at equal weight and observe their opposite signs.

That comparison drops two pieces of physical arithmetic:

1. moving from the `epsilon=0` target-sharing row to the `epsilon=1` row changes `h` by a factor 2, hence the outer Dirichlet weight by `2^{-s}`;
2. it simultaneously changes `g` by a factor 2, hence contributes `2^{-i tau}`.

The two Möbius signs from `mu(h)` and `mu(g)` cancel each other in this move, so the only relative minus sign is exactly the repaired `r_g=2` character phase. The correct ratio is therefore

\[
-2^{-s-i\tau},
\]

not `-1`.

This yields `1-2^{-s-i tau}`, not zero.

---

## 6. The target-coprime variable creates a third 1/L direction

For fixed target-sharing `h`, the moving variable is `v` with `(v,C)=1`, and its coefficient is exactly `mu(v)chi(v)`. Therefore for `Re s>1`, directly from the Euler product,

\[
\begin{aligned}
\sum_{(v,C)=1}\frac{\mu(v)\chi(v)}{v^s}
&=\prod_{p\nmid C}(1-\chi(p)p^{-s})\\
&=\frac1{L(s,\chi)}
\prod_{p\mid C}(1-\chi(p)p^{-s})^{-1}.
\end{aligned}
\]

The factors with `p|q0` are harmless because `chi(p)=0`. For every other fixed target prime,

\[
|\chi(p)p^{-\beta_0}|\le p^{-\beta_0}<1,
\]

so the finite correction is nonzero at `beta0`.

Summing the finitely many target-sharing `h` rows produces

\[
\boxed{
F_\tau(s)=\frac{E_{B,C,\chi,\tau}(s)}{L(s,\chi)},
}
\]

and the 2-adic table above proves directly that the mixed `r_g=1/2` local factor of `E` is nonzero at `beta0`. The remaining finite target factors are nonzero on every nonempty coherent support by the same `1-p^{-beta0}` triangle inequality / singleton argument inherited in Route288.

Thus

\[
\boxed{E_{B,C,\chi,\tau}(\beta_0)\ne0.}
\]

Because `beta0` is a simple zero of `L(s,chi)`, this outer target-coprime direction has a simple pole with bare residue

\[
\boxed{
\operatorname*{Res}_{s=\beta_0}F_\tau(s)
=\frac{E_{B,C,\chi,\tau}(\beta_0)}{L'(\beta_0,\chi)}\ne0.
}
\]

This is a **third exceptional pole direction**:

1. primitive-projector pole from `-L'/L`;
2. long-`n` same-character `mu(n)chi(n)` pole from `1/L`;
3. outer target-coprime `mu(v)chi(v)` pole from another `1/L`.

The statement is about separated arithmetic Dirichlet factors. It is not yet a theorem that the physical H4 packet equals the product of three independent residues.

---

## 7. Physical guardrails: what is not proved

The full H4 exceptional main still contains all of the following and none may be dropped:

- `1_{(M,g_h)=1}`;
- the compact `u`, `g`, factor and ratio localizers;
- the row-dependent transformation `E=gE'`, `E0 -> E0/g`, `R -> gR` from Route261;
- endpoints/macroscopic support restrictions;
- the material `tau` integration kernel;
- the primitive-projector residue
  \[
  -L'(\beta_0-2i\tau,\chi)/L'(\beta_0,\chi);
  \]
- the long-`n` exceptional residue and its local coefficient;
- the finite target-sharing coefficient just computed.

In particular, the paired rows have different `h` and `g`, so their localized integrals need not be identical. The factor `1-2^{-s-i tau}` is the exact **bare arithmetic recombination factor**, not a license to replace the physical localized pair by a scalar multiple of one row.

Likewise no pointwise or integrated cancellation in `tau` is claimed. The material-`tau` kernel must be carried through a future matched-pole extraction.

The `(M,g)` mask cannot be discarded in an attempted row pairing. On the coherent 2-adic unit support the 2-part of the mask is benign (`M` is odd), but the complete odd mask and localized row geometry are still physical.

---

## 8. Provisional conclusion

Blind derivation finds:

\[
\boxed{r_g=1\text{ and }r_g=2\text{ do not cancel at the bare exceptional pole}.}
\]

The exact mixed local recombination factor is

\[
\boxed{1-2^{-s-i\tau}},
\]

nonzero at `s=beta0`.

The target-coprime outer variable independently supplies

\[
\boxed{E_\tau(s)/L(s,\chi)}
\]

with nonzero finite factor at `beta0`, hence a third simple exceptional pole direction.

What remains open is the **complete localized matched-pole asymptotic/recombination**, not the bare 2-adic pole algebra.

Goldbach remains OPEN.
