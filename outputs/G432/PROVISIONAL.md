# G432 PROVISIONAL — blind residual-n square-root extension from Route171

Date: 2026-08-30
Status: **BLIND PROVISIONAL, frozen before reading G422 / Route178 / G420.**
Goldbach remains **OPEN**.

This note is derived only from `PARENT_ROUTE_171_hostile_certified_H4_reduced_E_collar.md`, the project protocol, and the primary Murty–Vatwani / Siebert–Wolke Möbius Bombieri–Vinogradov theorem. It deliberately does not use the forbidden comparison sources named in `tasks/G432.md`.

## Provisional verdict

The residual Möbius variable `n`, rather than the short/singleton complementary variable used in the small-modulus Route171 collar, supports a genuine square-root extension in the exact `E>X` sector.

Let `Y` denote the upper scale of the normalized free residual `n` interval in one exact H4 state, after the Route171 reductions. For every final logarithmic saving exponent `S`, there is a fixed constant `C_S` such that the complete exact `E`-subfamily satisfying

\[
\boxed{
E\le Y^{1/2}(\log N)^{-C_S}
}
\tag{P.1}
\]

is negligible after restoring the finite-prime coprimality condition, the selected Type-II lower gate `GE>Y_q`, interval endpoints, and all reciprocal outer families. The argument is insensitive to whether `E>X`; hence (P.1) provisionally deletes the whole overlap with the exact `E>X` sector.

The first theorem-facing survivor of this orientation is therefore

\[
\boxed{
E>Y^{1/2}(\log N)^{-C_S},
}
\tag{P.2}
\]

together with any independent H4 transition layers already outside Route171's normalized packet. No claim beyond the square-root Möbius BV level is made.

The main subtlety is the finite-prime coprimality expansion. It is **not** enough to pay the `rho_B` variable at fixed `B`; the correct estimate is a joint Euler ledger in `(g,A,F,H,J)`.

---

## 1. Exact residual progression from Route171

Route171 starts with

\[
q=p^e v h,\qquad A=p^e h,
\]

and a nonzero Möbius tuple

\[
g=(d,m),\qquad d=gD,\qquad m=gn.
\]

Since both Möbius coefficients are nonzero, the relevant factors are squarefree on their support and

\[
(g,D)=1,\qquad(g,n)=1,\qquad(D,n)=1.
\tag{P.3}
\]

Define

\[
F=(D,A),\qquad D=F D_1,
\]

\[
H=\gcd\!\left(D_1,\frac{N}{gF}\right),
\qquad
E=D_1/H.
\tag{P.4}
\]

Because `D` is squarefree, `F,H,E` are pairwise coprime; (P.3) also gives

\[
(g,FHE)=1.
\tag{P.5}
\]

The original equation `dk+qm=N` becomes

\[
D_1k+\frac AFvn=\frac N{gF}.
\tag{P.6}
\]

Since `H` divides both `D_1` and the right side, while `(n,H)=1` and `(A/F,H)=1`, solvability forces the corresponding `H`-part into the non-Möbius coefficient. After the exact forced division, Route171's second normalization states

\[
\boxed{d/(d,q)=GE.}
\tag{P.7}
\]

In particular the free `n` progression is reduced modulo the full `E`: there is an exact residue `a_E` with

\[
n\equiv a_E\pmod E,
\qquad(a_E,E)=1.
\tag{P.8}
\]

The finite checker `CHECKER.py` reconstructs this algebra on 2001 exact small states (in the primitive `q`–`g` coprime layer) and verifies the formulas for `F,H,E`, the reduced residue, and `d/(d,q)=gE` in that layer.

---

## 2. Exact finite-prime coprimality convolution

From (P.3)–(P.5), the free Möbius variable has the extra condition

\[
(n,B)=1,
\qquad
\boxed{B=gFH.}
\tag{P.9}
\]

Define

\[
\rho_B(J)=
1_{\{p:p\mid J\}\subseteq\{p:p\mid B\}}.
\tag{P.10}
\]

Equivalently, the Euler factor of `rho_B` is `(1-X)^{-1}` at primes dividing `B` and `1` at all other primes. Then exactly

\[
\boxed{
\mu(n)1_{(n,B)=1}=(\mu*\rho_B)(n).
}
\tag{P.11}
\]

Proof: at `p\nmid B`, the Euler factor is the ordinary Möbius factor `1-X`; at `p|B`, `(1-X)(1-X)^{-1}=1`, so all positive powers of `p` are deleted. `CHECKER.py` verifies (P.11) for every `B<=60`, `n<=120`.

Because `(B,E)=1`, every `J` on the support of `rho_B` satisfies

\[
(J,E)=1.
\tag{P.12}
\]

Writing `n=Jr` therefore leaves the modulus exactly `E`; only the residue changes by multiplication by `J^{-1} mod E`:

\[
r\equiv a_E\bar J\pmod E.
\tag{P.13}
\]

This is important: the finite-prime cleanup does **not** enlarge or reduce the complementary modulus.

---

## 3. Primary Möbius Bombieri–Vinogradov input

Primary source independently checked:

M. Ram Murty and Akshaa Vatwani,
**A remark on a conjecture of Chowla**, J. Ramanujan Math. Soc. 33 (2018), 111–123.
Local primary PDF SHA-256:

`8c24673584e4bf71975467b39b33b48806a1dce410510a262d4b81d102e6257e`.

Proposition 3, printed p.115, explicitly cites Corollary 1 of:

H. Siebert and D. Wolke,
**Über einige Analoga zum Bombierischen Primzahlsatz**, Math. Z. 122 (1971), 327–341, DOI `10.1007/BF01110168`.

For every `A_0>0` there exists `B_MV(A_0)>0` such that

\[
\boxed{
\sum_{q\le x^{1/2}(\log x)^{-B_{MV}(A_0)}}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a\ (q)}\mu(n)\right|
\ll_{A_0}x(\log x)^{-A_0}.
}
\tag{P.14}
\]

The exact features used here are:

1. all residue classes are allowed, not only reduced classes;
2. the endpoint is maximal (`max_{y<=x}`), so arbitrary incomplete intervals cost only endpoint/Abel factors;
3. the modulus average is absolute and positive, so any exact `E`-subfamily may be restricted without penalty;
4. the square-root level is measured against the actual Möbius summation scale `x`.

The cached primary Siebert–Wolke page 328 was located independently; Murty–Vatwani's Proposition 3 is the directly readable modern statement used for the exact quantifiers.

---

## 4. Why `rho_B` must be paid jointly

If one fixes `B`, then

\[
\sum_J\frac{\rho_B(J)}J
=
\prod_{p|B}(1-p^{-1})^{-1},
\]

which is harmless in total mass, but a polylogarithmic tail cutoff is not uniformly arbitrary-logarithmically small at fixed `B`. The correct ledger keeps the reciprocal outer variables visible.

For any fixed `0<eta<1`,

\[
\sum_J\frac{\rho_B(J)J^\eta}{J}
=
\prod_{p|B}
\left(1-p^{-(1-\eta)}\right)^{-1}.
\tag{P.15}
\]

Let

\[
R_\eta(n)=\prod_{p|n}
\left(1-p^{-(1-\eta)}\right)^{-1}.
\]

Since `F|A`, submultiplicativity gives

\[
R_\eta(gFH)\le R_\eta(g)R_\eta(F)R_\eta(H).
\]

For fixed `eta<1`, every local activation factor is bounded by a constant depending only on `eta`; hence

\[
\sum_{n\le Z}\frac{R_\eta(n)}n\ll_\eta(\log Z)^{c_\eta},
\tag{P.16}
\]

and similarly

\[
\sum_{A\le Z}\frac1A\sum_{F|A}R_\eta(F)
\ll_\eta(\log Z)^{c'_\eta}.
\tag{P.17}
\]

Consequently the exact joint radical ledger has only a fixed logarithmic cost:

\[
\boxed{
\sum_{g,A,H}
\frac1{gAH}
\sum_{F|A}
\sum_J\frac{\rho_{gFH}(J)J^\eta}{J}
\ll_\eta (\log N)^{\Gamma_\eta},
}
\tag{P.18}
\]

for some fixed `Gamma_eta` determined only by the pre-existing divisor-power/tensor weight class.

At the level without extra divisor powers, a crude direct ledger is already

\[
\sum_g\frac1g
\sum_H\frac1H
\sum_A\frac{\tau(A)}A
\max_{B\le N^{O(1)}}\frac B{\phi(B)}
\ll (\log N)^4\log\log N,
\tag{P.19}
\]

so the issue is never a polynomial family count.

The reason (P.18) is stronger than a fixed-`B` tail statement is local: to activate a prime `p` in `J`, that prime must occur in `g`, `F`, or `H`, and one of those outer variables contributes a reciprocal `p^{-1}`. Thus the joint local Euler factor is `1+O_eta(1/p)`. The finite checker verifies this local mechanism for `eta=1/2` on a prime sample.

---

## 5. Small-J square-root BV and exact logarithmic loss

Take `eta=1/2`. Let `Gamma` denote the fixed total logarithmic exponent from:

- the joint Euler ledger (P.18);
- the already-present smooth/Mellin tensor separations;
- Abel summation / interval endpoint variation;
- fixed divisor-power weights.

For final target `S`, put

\[
D_S=2(S+\Gamma+4),
\qquad
J_0=(\log N)^{D_S}.
\tag{P.20}
\]

### Large `J`

By (P.18),

\[
\sum_{J>J_0}rac{\rho_B(J)}J
\le J_0^{-1/2}
\sum_J\frac{\rho_B(J)J^{1/2}}J.
\]

After the full reciprocal outer sum this is

\[
\ll (\log N)^{-S-4},
\tag{P.21}
\]

with room for the fixed analytic log weights. Trivial counting of `r<=Y/J` preserves the `Y/J` factor, so no cancellation theorem is needed in this tail.

### Small `J`

For `J<=J_0`, the residual Möbius length is

\[
x\asymp Y/J.
\]

If

\[
E\le Y^{1/2}(\log N)^{-C_S},
\]

then

\[
E\le x^{1/2}(\log N)^{D_S/2-C_S}.
\tag{P.22}
\]

Thus it suffices to choose

\[
\boxed{
C_S\ge
B_{MV}(S+\Gamma+4)+D_S/2
=
B_{MV}(S+\Gamma+4)+(S+\Gamma+4).
}
\tag{P.23}
\]

Since `log x<=log N`, the stronger factor `(log N)^{-B}` in (P.22) lies inside the source level `(log x)^{-B}`. On any long residual scale `x>=N^c` with fixed `c>0`, the source saving `(log x)^{-A_0}` is equivalent to `(log N)^{-A_0}` up to a fixed constant.

This records the exact new logarithmic loss from the `rho_B` cleanup: **one extra half of the chosen `J`-cut exponent**, not a subpower loss. No hidden `sqrt(J)` is ignored.

---

## 6. Short-`Y` / large-`g` layers

The square-root statement must also be checked when the residual interval is too short to use `log x asymp log N`.

There are two independent protections.

### 6.1 Absolute short-length protection

For `Y<=N^{1/2}` the full modulus range in (P.1) has at most `sqrt(Y)` moduli. For each `E`, the progression contains at most `Y/E+1` integers. Therefore, even before Möbius cancellation,

\[
\sum_{E\le\sqrt Y}
\#\{n\le Y:n\equiv a_E\pmod E\}
\ll Y\log(2Y)+\sqrt Y.
\tag{P.24}
\]

Restoring the fixed reciprocal/tensor ledger costs only `(log N)^{O(1)}`. Hence

\[
Y\le N^{1/2}
\quad\Longrightarrow\quad
\text{short layer}=N^{1/2+o(1)},
\tag{P.25}
\]

which is much smaller than `N(log N)^{-S}` for every fixed `S`.

### 6.2 Forced-gcd protection

Also `g|N`, because `g` divides both `d` and `m` and hence divides `dk+qm=N`. Therefore

\[
\sum_{g|N\atop g>G}\frac1g
\le \frac{\tau(N)}G
=N^{o(1)}G^{-1}.
\tag{P.26}
\]

Any severe compression caused by a large `g` is therefore power-saving after the exact reciprocal restoration; it must not be replaced by an unrestricted harmonic count over arbitrary `g`.

Thus the provisional square-root deletion has no extra short-`Y` exception.

---

## 7. Selected lower gate, endpoints, and arbitrary E-subfamilies

The surviving Route171/Type-II packet carries the selected lower gate

\[
GE>Y_q.
\tag{P.27}
\]

For the residual-`n` argument this gate is only a restriction on the set of moduli `E` admitted for fixed outer data. Murty–Vatwani Proposition 3 bounds the positive sum over **all** moduli in its square-root range, so imposing (P.27), `E>X`, dyadic anatomy conditions, or any other exact `E`-subfamily can only decrease the majorant.

No endpoint completion is required. The source already has `max_{y<=x}`; a general interval is a difference of two partial sums, and the inherited smooth/logarithmic weight is removed by Abel summation at a fixed power of `log N`, included in `Gamma`.

Equality boundaries are not promoted: the useful statement is with the explicit logarithmic margin (P.1).

---

## 8. Provisional classification

- normalized free `n` lies in a reduced class modulo `E`: **proved from Route171 algebra**;
- `B=gFH`, `(B,E)=1`, and `mu(n)1_(n,B)=1=(mu*rho_B)(n)`: **proved lemma**;
- paying `rho_B` at fixed `B` is enough for an arbitrary-log tail: **NO**;
- paying `rho_B` jointly with `1/(gAHJ)` has fixed-log Euler cost: **proved lemma**;
- the large-`J` tail can be cut at a polylogarithmic `J_0` with arbitrary log saving: **proved from the joint moment**;
- the small-`J` range incurs exactly a `J_0^{1/2}` loss in the square-root level, absorbed by (P.23): **proved**;
- `GE>Y_q`, `E>X`, and arbitrary exact `E`-subfamily restrictions obstruct the BV average: **NO**;
- short-`Y` / large-`g` layers create a new exception: **provisionally NO**, by (P.24)–(P.26);
- complete exact deletion `E<=sqrt(Y)(log N)^(-C_S)` for every normalized H4 state: **PROVISIONAL YES**;
- first genuine residual-n survivor: **`E>sqrt(Y)(log N)^(-C_S)`**;
- Goldbach conjecture: **OPEN**.

This provisional result is intentionally frozen before any comparison with G422, Route178, or G420.