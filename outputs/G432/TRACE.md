# G432 TRACE — blind hostile duplicate of the residual-n square-root H4 extension

Date: 2026-08-30
Durable child: `goldbach-g432-260830`
Logical session: `s_5af35a2fd8c2e6023d1ec812`
Owned write scope: `outputs/G432` only.

## 0. Independence / freeze discipline

The G432 task imposed an explicit blind phase:

> Before freezing `PROVISIONAL.md`, do not read `outputs/G422/*`, Route178, or G420.

That rule was followed literally.

Blind-phase sources:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G432.md`;
- `synthesis/PARENT_ROUTE_171_hostile_certified_H4_reduced_E_collar.md`;
- primary Murty–Vatwani PDF `literature/murty_vatwani_chowla.pdf`, SHA-256
  `8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`;
- Siebert–Wolke bibliographic/provenance material, including the cached primary page 328 and the citation in Murty–Vatwani Proposition 3.

The independent blind derivation was written to `PROVISIONAL.md`, exact-checker validated, then frozen read-only **before** any forbidden source was opened.

Frozen blind provisional SHA-256:

`f07dee4b72797e89e6cae2a335005a6e540cf7f5e078279392fbca01a092036f`.

After that freeze, the hostile-comparison phase opened, as explicitly permitted:

- `outputs/G422/RESULT.md`, SHA-256
  `5f55cf760bb94b13227981d975e10f238ffdd8d78652b8ecec9ac6a289358c11`;
- `synthesis/PARENT_ROUTE_178_residual_n_BV_H4_candidate.md`, SHA-256
  `7d9b7dcef762ff04cbad43d67bafe49aa6543b5b8f54d23b4a73e3609b5badec`;
- `outputs/G420/RESULT.md`, SHA-256
  `b209e3af2cd77df041e8bc0bd1e3ecaa38cc98795b4d6f45b473263d4773e6d6`.

`PROVISIONAL.md` remained frozen and unchanged after comparison.

No Lean/lake command was run. No push/reset/clean. No shared synthesis file was modified.

---

## 1. Blind provisional result and what comparison changed

The independent provisional already found the key mechanism:

- orient the normalized equation along the long residual Möbius variable `n`;
- remove the finite-prime restriction with
  \[
  \mu(n)1_{(n,B)=1}=(\mu*\rho_B)(n),\qquad B=gFH;
  \]
- **do not** pay the `rho_B` Euler factor pointwise in a frozen target-gcd state;
- sum it jointly with reciprocal outer factors so every activated prime is already charged by at least one reciprocal `p^{-1}`;
- use the all-residue, maximal-endpoint Möbius Bombieri–Vinogradov theorem on the full selected `E` family.

The blind provisional predicted the residual-square-root deletion

\[
E\le Y^{1/2}L^{-C_S},\qquad L=\log N,
\]

including its overlap with `E>X`.

The hostile comparison found **no substantive counterexample**, but it exposed four presentation/ledger repairs that are mandatory in the final proof.

### Repair 1 — full second normalization

The blind note stopped before the complete `T,J,u,G` layer. The exact hostile-certified normalization is

\[
E k+A_0nJu=C,
\qquad
q=AHJu,
\qquad
\frac d{(d,q)}=GE,
\tag{T.1}
\]

with

\[
C=N/(gFH).
\]

On `v\asymp V`,

\[
X\asymp V/(HJ),
\qquad
Y\asymp N/(gAV),
\tag{T.2}
\]

and therefore

\[
\boxed{XY\asymp N/(gAHJ).}
\tag{T.3}
\]

This exact product identity is the reciprocal outer ledger that makes the residual-`n` estimate globally useful.

### Repair 2 — notation collision

The exact normalization already contains an outer gcd variable `J`. The semigroup factor introduced by `mu*rho_B` must therefore be denoted by another letter, say `t`. The final proof uses `t` throughout.

### Repair 3 — large-semigroup-factor `+1` term

The blind provisional said trivial counting “preserves `Y/t`”. That is incomplete when summing over moduli: for one residue modulo `E`,

\[
\#\{r\le Y/t:r\equiv a(E)\}
\le \frac{Y}{tE}+1.
\tag{T.4}
\]

The `+1` contribution is essential. It is harmless only after one also uses the semigroup-count Rankin bound

\[
\#\{t\le Y:t\in\mathcal S(B)\}
\le Y^{1/2}\mathcal R_{1/2}(B).
\tag{T.5}
\]

Since the new modulus ceiling is

\[
Q_n=Y^{1/2}L^{-C},
\]

the complete `+1` contribution is

\[
Q_n\#\mathcal S_B(Y)
\ll YL^{-C}\mathcal R_{1/2}(B).
\tag{T.6}
\]

Thus the main theorem survives, but this term must be present in the proof.

### Repair 4 — short residual scale

The exact H4 slope is

\[
q=AHJu=Av\asymp AV\le Q_\partial=N^{o(1)}.
\tag{T.7}
\]

Hence

\[
Y\asymp N/(gAV).
\]

If `Y<N^\delta`, then `g>N^{1-\delta-o(1)}`. Since `g|N`, the reciprocal divisor tail gives a fixed power saving. This is cleaner and safer than the blind provisional's generic “short `Y` absolute count” by itself.

---

## 2. Independent reconstruction of the exact Route171 algebra

Starting from a nonzero Möbius tuple,

\[
q=p^evh,\qquad A=p^eh,
\]

\[
g=(d,m),\qquad d=gD,\qquad m=gn.
\]

Squarefreeness gives pairwise coprimalities among the Möbius factors where required. Put

\[
F=(D,A),\qquad D=FD_1,\qquad A=FA_0,
\]

\[
H=\gcd\!\left(D_1,\frac{N}{gF}\right),
\qquad D_1=HE,
\qquad v=Hw.
\]

Then

\[
E k+A_0nw=C,
\qquad
C=N/(gFH).
\tag{T.8}
\]

Now put

\[
T=(g,A),\qquad g=Tg_1,
\]

\[
J=(g_1,w),\qquad w=Ju,\qquad G=g_1/J.
\]

This gives (T.1). Since `F,H,E` divide the squarefree `D`, they are pairwise coprime; also `(g,FHE)=1`.

The exact sign identity is

\[
\boxed{
\mu(v)\mu(d)\mu(m)
=
\mu(F)\mu(E)\mu(J)\mu(n)\mu(u).
}
\tag{T.9}
\]

Indeed `D=FHE` and `v=HJu`; the two `mu(H)` factors cancel and `mu(g)^2=1`.

The reduced residual congruence is

\[
\boxed{
n\equiv C(A_0Ju)^{-1}\pmod E,}
\tag{T.10}
\]

because `(E,A_0JuC)=1` in the normalized state.

The finite-prime exclusion on `n` is

\[
(n,gFHE)=1.
\]

The reduced residue already forces `(n,E)=1`, so the extra finite-prime parameter is exactly

\[
\boxed{B=gFH.}
\tag{T.11}
\]

Consequently `(B,E)=1`.

### Independent finite checker

After hostile comparison, `CHECKER.py` was replaced by a new independent implementation, not copied from G422/G420. It constructs original nonzero-Möbius tuples and rederives all normalized variables.

It verified on 50,000 exact tuples, including 5,308 with `E>X`:

1. `Ek+A0*n*J*u=C`;
2. `q=AHJu`;
3. `d/(d,q)=GE`;
4. reducedness of both the `n` and `u` congruences;
5. exact sign factorization (T.9);
6. `(B,E)=1` and `(n,BE)=1`;
7. singleton uniqueness for the old `u` orientation when `E>X`.

It also separately checks the finite-prime convolution and Rankin inequalities below.

---

## 3. Primary external theorem

Primary modern source independently read:

M. Ram Murty and Akshaa Vatwani,
*A remark on a conjecture of Chowla*,
J. Ramanujan Math. Soc. 33 (2018), 111–123.

Printed p.115, Proposition 3, explicitly citing Corollary 1 of H. Siebert and D. Wolke,
*Über einige Analoga zum Bombierischen Primzahlsatz*, Math. Z. 122 (1971), 327–341.

For every `A_*>0` there exists `B_MV(A_*)>0` such that

\[
\boxed{
\sum_{q\le x^{1/2}(\log x)^{-B_{MV}(A_*)}}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a(q)}\mu(n)\right|
\ll_{A_*}x(\log x)^{-A_*}.
}
\tag{T.12}
\]

The quantifiers needed by G432 are exactly present:

- average over the modulus;
- maximum over **all** residue classes;
- maximum over all prefix endpoints;
- no average over the external fixed target `N`.

The original Siebert–Wolke paper was bibliographically rechecked; the directly readable theorem statement used in the proof is Murty–Vatwani Proposition 3 reproducing the cited corollary.

---

## 4. Exact `mu*rho_B` identity

Let `rho_B(t)` be the indicator of the multiplicative semigroup generated by primes dividing `B`. Then

\[
\boxed{
\mu(n)1_{(n,B)=1}=(\mu*\rho_B)(n).
}
\tag{T.13}
\]

At a prime not dividing `B`, the Euler factor remains `1-X`; at a prime dividing `B`, `(1-X)(1-X)^{-1}=1`, deleting every positive power of that prime.

Because `(B,E)=1`, every `t` with `rho_B(t)=1` is coprime to `E`. Writing `n=tr` changes only the residue:

\[
r\equiv C(A_0Ju t)^{-1}\pmod E,
\tag{T.14}
\]

and keeps the exact modulus `E`.

The checker verifies (T.13) over a finite grid and verifies the Rankin bounds used below.

---

## 5. Hostile audit of the joint radical Euler ledger

For fixed `0<eta<1`, define

\[
\mathcal R_\eta(B)
=
\sum_{t\in\mathcal S(B)}t^{-1+\eta}
=
\prod_{\ell|B}(1-\ell^{-1+\eta})^{-1}.
\tag{T.15}
\]

The proof uses `eta=1/2`.

A pointwise-in-`B` treatment is the wrong accounting. The correct object after restoring the short `u` family is, schematically,

\[
N
\sum_{\mathcal O}
\frac{(\log p)\mathcal R_{1/2}(gFH)}{gAHJ},
\tag{T.16}
\]

because `XY=N/(gAHJ)`.

Every prime `ell|B=gFH` is already charged by a reciprocal outer factor:

- `ell|g` gives `1/g`;
- `ell|H` gives `1/H`;
- `ell|F` and `F|A` gives `1/A`.

At such a prime, insertion of the Rankin factor changes the activated local contribution by at most

\[
\frac1{\ell(1-\ell^{-1/2})}=O(1/\ell).
\tag{T.17}
\]

Thus the joint Euler product still has local factors `1+O(1/ell)` and costs only a fixed power of `log N` (in fact the pivotal smooth part is a fixed power of `log R`). Overlaps such as `ell|g` and `ell|A` only improve the reciprocal power.

Therefore

\[
\boxed{
\sum_{\mathcal O}
\frac{(\log p)\mathcal R_{1/2}(gFH)}{gAHJ}
\ll L^{C_0}
}
\tag{T.18}
\]

for some fixed `C_0` determined by the already-certified outer weight class.

This is the central hostile point. No `N^{o(1)}` family loss is needed here.

---

## 6. Residual-n square-root proof

Fix a dyadic `v\asymp V`. The short/free scale and residual scale are

\[
X\asymp V/(HJ),
\qquad
Y\asymp N/(gAV).
\tag{T.19}
\]

For fixed outer variables and `u`, the residual weighted progression is

\[
\sum_{n\in I_{E,u}\atop n\equiv b_{E,u}(E),(n,B)=1}
\mu(n)W_{E,u}(n),
\tag{T.20}
\]

with

\[
W_{E,u}(n)=\log\frac{C-A_0Jun}{E}
\]

plus inherited smooth interval cuts. Endpoint size plus total variation is `O(L)`.

The exact selected modulus family may contain:

- `E>X`;
- squarefree/reduced anatomy;
- physical slope restrictions;
- the Route127 lower gate
  \[
  GE>Y_q
  \]
  (equivalently the exact actual-modulus Type-II lower gate);
- `q\le Q_\partial`;
- any dyadic H4 support restrictions.

For fixed `u` and outer state, none of these restrictions depends on the moving Möbius variable `n`. Hence they define a legal subfamily of the modulus sum in (T.12).

### 6.1 Macroscopic residual scales

Take a fixed small `delta>0` and first assume

\[
Y\ge N^\delta.
\tag{T.21}
\]

Choose

\[
T_0=L^D,
\qquad
Q_n=Y^{1/2}L^{-C}.
\tag{T.22}
\]

#### Small semigroup factors `t<=T_0`

After `n=tr`, the ordinary Möbius length is `x\asymp Y/t`. Since `t<=L^D`,

\[
Q_n
\le
(Y/t)^{1/2}L^{D/2-C}.
\]

If

\[
C\ge B_{MV}(A_*)+D/2+2,
\tag{T.23}
\]

then for sufficiently large `N`, every selected `E<=Q_n` lies inside the source square-root level for `x\asymp Y/t`. Because `Y/t>=N^{\delta-o(1)}`, `log x\asymp L`.

Murty–Vatwani plus Abel gives

\[
\sum_{E\le Q_n}^{\rm selected}
\left|
\sum_r \mu(r)W(tr)
\right|
\ll
\frac{Y}{t}L^{1-A_*}.
\tag{T.24}
\]

Summing `t<=T_0` is bounded by `mathcal R_{1/2}(B)`.

#### Large semigroup factors `t>T_0`

No cancellation theorem is used. By (T.4), summing the `Y/(tE)` part over `E<=Q_n` gives

\[
\ll YL^2 T_0^{-1/2}\mathcal R_{1/2}(B).
\tag{T.25}
\]

For the `+1` term, Rankin gives

\[
\#\{t\le O(Y):t\in\mathcal S(B)\}
\ll Y^{1/2}\mathcal R_{1/2}(B),
\]

so

\[
Q_n\#\mathcal S_B(Y)
\ll YL^{-C}\mathcal R_{1/2}(B).
\tag{T.26}
\]

Including the logarithmic weight,

\[
\boxed{
\text{large-}t\text{ per fixed }u
\ll
Y\mathcal R_{1/2}(B)
\left(L^2T_0^{-1/2}+L^{1-C}\right).
}
\tag{T.27}
\]

This is the term omitted in the blind provisional and explicitly repaired here.

### 6.2 Restore `u` and the outer families

There are `O(X)` possible `u` values before using its Möbius sign. Multiplying (T.24)/(T.27) by `X` and using (T.3) converts the cell scale to

\[
\frac{N}{gAHJ}\mathcal R_{1/2}(B)
\left(
L^{1-A_*}+L^2T_0^{-1/2}+L^{1-C}
\right).
\tag{T.28}
\]

Now apply the legal joint Euler restoration (T.18).

Let `C_0` also absorb all fixed dyadic/Mellin/Abel powers not explicitly displayed. A concrete sufficient parameter choice is

\[
A_*=S+C_0+4,
\tag{T.29}
\]

\[
D=2(S+C_0+4),
\tag{T.30}
\]

and

\[
\boxed{
C_S
=
B_{MV}(S+C_0+4)+S+C_0+6.
}
\tag{T.31}
\]

This is not claimed minimal. It records the structural logarithmic loss exactly enough for reuse:

- `B_MV(...)` is the source's square-root logarithmic loss;
- `S+C_0+4=D/2` is the **only new modulus loss** caused by cutting the semigroup variable at a polynomial-log scale;
- the final `+2` is fixed endpoint/dyadic slack.

No `exp(C(loglog N)^2)` modulus loss survives in this joint orientation.

---

## 7. Short-Y / large-g hostile audit

Suppose

\[
Y<N^\delta.
\]

From the exact slope

\[
q=Av\asymp AV\le Q_\partial=N^{o(1)}
\]

and `Y\asymp N/(gAV)`, one gets

\[
g>N^{1-\delta-o(1)}.
\tag{T.32}
\]

Also `g|N` since `g|(d,m)` and `dk+qm=N`. Thus

\[
\sum_{g|N\atop g>N^{1-\delta-o(1)}}\frac1g
\le
\tau(N)N^{-1+\delta+o(1)}.
\tag{T.33}
\]

The complete selected `E` family under `E<=sqrt(Y)L^{-C}` can now be bounded trivially. Summing the `u` and `n` populations costs `O(XYL)` up to subpower representation multiplicities, and

\[
XY\asymp N/(gAHJ).
\]

Therefore the short residual layer is

\[
N^{\delta+o(1)},
\]

a fixed power saving for any fixed `delta<1`. No short-`Y` exception remains.

This hostile check is essential: treating `g` as an unrestricted harmonic variable would be too weak; `g|N` must be retained until the tail is paid.

---

## 8. Lower gate, interval endpoints, and arbitrary E restriction

The exact Type-II lower gate `GE>Y_q` is not a problem. Once the outer variables and `u` are frozen it is simply an `E`-selection, independent of `n`. The same is true of `E>X`, squarefreeness, exact gcd anatomy, and the physical `q<=Q_partial` support.

Murty–Vatwani is an `L^1` modulus theorem. Therefore

\[
\sum_{E\in\mathscr E}|M(E)|
\le
\sum_{E\le Q_n}\max_a\max_y|M(E;a,y)|
\]

for any exact selected subfamily `mathscr E` contained in the source range. No family count is restored after the theorem.

The maximal endpoint handles arbitrary inherited intervals as two prefixes. Abel summation for `log k` costs one fixed `L` factor, already included in `C_0`/the displayed `L`.

---

## 9. Hostile verdict on G422 / Route178 square-root clause

After the blind derivation, frozen provisional, comparison repair, primary-source check, and independent exact checker:

### PASS

For every fixed `S>0` there exists `C_S>0` such that the **complete exact Route171 normalized H4 family** satisfying

\[
\boxed{
E\le
\left(\frac{N}{gAV}\right)^{1/2}
L^{-C_S}
}
\tag{T.34}
\]

contributes

\[
\boxed{O_S(NL^{-S}).}
\tag{T.35}
\]

This proof does not use `E>X`; therefore the deletion is valid for all exact normalized H4 states in the square-root range. In particular it hostile-certifies the G422 assigned sparse/compressed subfamily

\[
\boxed{
X<E\le Y^{1/2}L^{-C_S}.
}
\tag{T.36}
\]

The **first survivor of the residual-`n` orientation** is

\[
\boxed{E>Y^{1/2}L^{-C_S}.}
\tag{T.37}
\]

Inside G432's assigned `E>X` sector this means

\[
\boxed{
E>\max\{X,\,Y^{1/2}L^{-C_S}\}.
}
\tag{T.38}
\]

G432 does not independently hostile-certify the separate G420 `E<=X` theorem as a whole; it only notes that, if G420 is separately promoted, Route178's combined local normalized survivor is exactly the beyond-residual-square-root region (T.37).

---

## 10. Classification

- blind provisional produced before forbidden source access: **YES, frozen and hash-stable**;
- exact second normalization / sign / residual congruence: **proved / finite hostile-checked**;
- `mu(n)1_(n,gFH)=1=(mu*rho_{gFH})(n)`: **proved lemma**;
- joint `rho_B` + `1/(gAHJ)` Euler ledger costs fixed log powers: **proved lemma**;
- fixed-`B` tail alone is the right ledger: **NO**;
- large-`t` `+1` term can be omitted: **NO; repaired by semigroup-count Rankin bound**;
- arbitrary exact `E`-subfamily / selected gate obstructs MV: **NO**;
- short `Y` creates a survivor: **NO; large target-gcd tail is power-saving**;
- deletion `E<=sqrt(Y)L^{-C_S}` valid for all exact normalized H4 states: **HOSTILE PASS**;
- G422 `E>X` sparse/compressed deletion: **HOSTILE PASS**;
- first residual-`n` survivor: **beyond square root, (T.37)/(T.38)**;
- beyond-square-root theorem: **OPEN**;
- whole H4 packet: **OPEN**;
- Goldbach conjecture: **OPEN**.
## 11. Freeze record

- RESULT frozen read-only at: 2026-08-30T19:10:40+08:00
- RESULT SHA-256: `0fc86c753edac1bed1709610a7141c630e325469e5fe26b7e2caa98488bd7b45`
- Blind PROVISIONAL SHA-256 rechecked unchanged: `f07dee4b72797e89e6cae2a335005a6e540cf7f5e078279392fbca01a092036f`
- Final hostile checker and strict UTF-8 validation: PASS.
