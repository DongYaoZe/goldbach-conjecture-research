# G506 RESULT — blind end-to-end duplicate of Route216 full Vaughan-B U1 integration

Date: 2026-08-31  
Durable child: `goldbach-g506-260830`  
Logical session: `s_00c3044f167143958f7e67d8`

## Classification

**PASS WITH NOTATION/RESTORATION REPAIR ONLY.**

G506 independently reconstructs the Route216 integration before unblinding G484/Route216 and confirms the substantive theorem. The blind provisional was frozen read-only at SHA-256

`89e56528523bdec89c738e5b2fce033ebeb7299abff8d25768742d5d48597aa1`.

After unblinding, the independent derivation agrees with Route216 and G484 on the complete theorem region, Vaughan integration, and survivor anatomy. The only differences are harmless notation and the more robust full-cell formulation of the grouped B coefficient.

Thus G506 supplies the requested independent end-to-end duplicate of Route216. Given the already-hostile-certified Route205 input, Route216's stated `END-TO-END DUPLICATE PENDING` gate is mathematically discharged.

Goldbach remains open.

---

## 1. The complete asymmetric Vaughan identity

On the residual-free U1 packet put
\[
Q=N^{1/2},
\qquad
P=N^\beta,
\qquad
\frac9{16}<\beta<\frac7{12},
\]
and use Route200's asymmetric cutoffs
\[
U=P^{2/5},
\qquad
V=P^{5/8}.
\]

For arbitrary positive cutoffs U,V, Dirichlet-convolution algebra gives
\[
\boxed{
\Lambda=A-B+C+D
}
\tag{1.1}
\]
with
\[
A=\mu_{\le U}*\log,
\]
\[
B=\Lambda_{\le V}*\mu_{\le U}*1,
\]
\[
C=1*\mu_{>U}*\Lambda_{>V},
\]
\[
D=\Lambda_{\le V}.
\]
Indeed, since `log=Lambda*1` and `mu*1=epsilon`,
\[
A-B+C
=\mu_{\le U}*\Lambda_{>V}*1
 +\mu_{>U}*\Lambda_{>V}*1
=\Lambda_{>V},
\]
and adding D gives Lambda.

This exact identity does **not** require Irving's symmetric choice `U=V<=P^{1/3}`. G506 therefore does not alter the hypotheses of Irving's published prime theorem; it uses the identity algebraically and attaches separate legal estimates to its surviving pieces.

A finite local sanity check verified (1.1) for several unrelated integer cutoffs and all `2<=n<300`; the convolution calculation above is the proof.

---

## 2. A is globally fixed-power safe

Expanding
\[
A(n)=\sum_{dk=n\atop d\le U}\mu(d)\log k,
\]
dyadically localize `d~L`, `k~M`, with `LM~P` and `L<=U`. Partial summation handles `log k` and the smooth physical cutoff. Irving's Type-I bound gives
\[
\sum_{q\sim Q}\max_{(a,q)=1}|A_q(a)|
\ll N^{o(1)}\left(P+Q^{3/2}U\right).
\tag{2.1}
\]
Therefore
\[
A\ll
N^{\beta+o(1)}
+N^{3/4+2\beta/5+o(1)}.
\]
The binding fixed-power margin is
\[
\boxed{
\delta_A(\beta)
=\frac{5-8\beta}{20}>0.
}
\tag{2.2}
\]
At the hostile top `beta->7/12`, the Type-I exponent tends to
\[
\boxed{59/60}.
\]
Hence A is negligible for **all physical moduli q**, including the eventual nonfactorable survivor family.

The complete material-frequency count does not change this exponent: the Type-I estimate is uniform in the numerator and the number of physical h's cancels the inherited Route125 `H^{-1}` normalization.

---

## 3. C and D vanish on the physical box

The U1 variable lies in a fixed compact dyadic box `n~P`.

For
\[
C=1*\mu_{>U}*\Lambda_{>V},
\]
any contributing term has
\[
n=dmk,
\qquad d>U,
\qquad m>V,
\]
so
\[
n>UV=P^{41/40}.
\]
This is impossible on `n~P` for all sufficiently large P. Thus C is identically zero.

For
\[
D=\Lambda_{\le V},
\]
we have `V=P^{5/8}=o(P)`, hence D is also identically zero on `n~P`.

Therefore the complete asymptotic packet is
\[
\boxed{\Lambda=A-B}
\]
on the physical U1 box.

---

## 4. The entire B packet compresses to one fixed-n coefficient

The naked arithmetic B coefficient is
\[
B(n)
=\sum_{dmk=n\atop d\le U,\,m\le V}
\mu(d)\Lambda(m).
\tag{4.1}
\]
Grouping **before** any Type-II/III subdivision,
\[
|B(n)|
\le
\sum_{m|n}\Lambda(m)\tau(n/m)
\le
\tau(n)\log n.
\tag{4.2}
\]
Thus already at the naked coefficient level
\[
B(n)=N^{o(1)}.
\]

After restoring the bounded smooth/gcd/divisor weights in a legal Route125 separated cell, the robust reusable statement is
\[
\boxed{
|\eta_n|
\ll
\tau_3(n)(\log N)^{O(1)}
=N^{o(1)}.
}
\tag{4.3}
\]

The reciprocal phase is
\[
e_q(K\overline n),
\]
and depends only on the product `n=dmk`. Therefore there is no need to retain a balanced `P^{1/3}xP^{1/3}xP^{1/3}` cell after grouping. That cell is only one representation face of the complete B coefficient.

This is the decisive G506 integration point: **Route205 can be attached to the whole B packet.**

---

## 5. Route205 deletes every fixed-margin factorable B family

Let a physical squarefree modulus be assigned exactly once to
\[
q=ab,
\qquad
a\asymp N^\theta,
\qquad
b\asymp N^{1/2-\theta}.
\]
Under additive reciprocity,
\[
e_{ab}(K\bar n)
=e_n(-K\overline{ab})
 e\!\left(\frac{K}{abn}\right),
\]
so `n~P` becomes Irving's averaged modulus while a,b are the reciprocal variables.

Route205's hostile-certified, fully restored exponents are
\[
E_1=\beta+\frac14+\frac\theta2,
\qquad
E_2=\frac\beta2+\frac34-\frac\theta4.
\tag{5.1}
\]
Put
\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta.
\tag{5.2}
\]
Then
\[
1-E_1=\frac{\nu-\theta}{2},
\qquad
1-E_2=\frac{\theta-\lambda}{4}.
\]
Hence the whole grouped B packet is fixed-power negligible exactly on strict selected-divisor cells
\[
\boxed{
\lambda<\theta<\nu.
}
\tag{5.3}
\]
For any fixed theorem margin `eta>0`, the subwindow
\[
\lambda+\eta\le\theta\le\nu-\eta
\]
has a fixed positive power saving which absorbs (4.3), all dyadic selected-divisor scales, smooth families and divisor losses.

Since A is already globally safe and C,D vanish, this proves:

\[
\boxed{
\text{every fixed-margin Route205-factorable physical-q subfamily has complete residual-free U1 contribution }O(N^{1-\delta+o(1)}).
}
\tag{5.4}
\]

This is a **whole-U1 factorable-modulus theorem** on the residual-free U1 root, not merely a balanced-Type-III theorem.

---

## 6. Exact structural complement

In the strict strip
\[
\frac9{16}<\beta<\frac7{12},
\]
we have
\[
2\lambda<\nu,
\qquad
2\nu>\frac12.
\tag{6.1}
\]

Consider a squarefree physical modulus
\[
q\asymp N^{1/2}
\]
with no divisor exponent in the open interval `(lambda,nu)`.

If every prime factor were at most `N^lambda`, multiply prime factors until a partial product first exceeds `N^lambda`. The first crossing is at most `N^{2lambda}<N^nu`, giving a forbidden divisor. Therefore q contains a prime
\[
\pi\ge N^{\nu-o(1)}.
\]
It is unique because two such primes have product exponent greater than `1/2`.

Write
\[
q=\pi s.
\]
If `s>N^lambda`, the no-middle-divisor hypothesis forces `s>=N^nu`, again contradicting the total modulus exponent. Hence
\[
\boxed{
s\le N^{\lambda+o(1)}.
}
\]
Thus the strict structural complement is exactly
\[
\boxed{
q=\pi s,
\qquad
\pi\text{ a unique giant prime},
\qquad
\pi\ge N^{\nu-o(1)},
\qquad
s\le N^{\lambda+o(1)}.
}
\tag{6.2}
\]
Conversely such a modulus has no divisor in the middle window, up to the standard dyadic endpoint `o(1)` widths.

---

## 7. The actual fixed-margin survivor includes transition collars

Route205 is not an equality-line or moving-margin theorem. For fixed `eta>0` it deletes only moduli with a selected divisor in
\[
[\lambda+\eta,\nu-\eta].
\]
Therefore the undeleted family is larger than the strict structural complement.

A modulus may possess middle divisors, but all of them may lie in
\[
(\lambda,\lambda+\eta)
\cup
(\nu-\eta,\nu),
\]
or on the equality/subpower boundary. Such a transition modulus need not contain a structural giant prime at exponent `>=nu`.

The honest survivor is therefore
\[
\boxed{
\text{giant-prime}\times\text{tiny-cofactor structural core}
\;\cup\;
\text{factorization transition/equality collars}.
}
\tag{7.1}
\]

One may not send `eta=eta(N)->0` using the current theorem interface. The beta endpoint slices `beta=9/16` and `beta=7/12` are likewise not filled by continuity.

---

## 8. End-to-end restoration audit

### Zero frequency

The complete Route125 zero mode is removed **globally before** any physical-q factorization, using hostile-certified Route135:
\[
\boxed{Z^{(0)}\ll_J N(\log N)^{-J}.}
\]
No sectorwise zero-mode estimate is asserted.

### Numerator gcd / nonprimitive material layers

The Vaughan identity is imposed on the original n-coefficient. Grouping B at fixed n commutes with gcd bookkeeping because the reciprocal kernel depends only on n and q, not on an internal factorization `dmk=n`. Additive reciprocity does not require `(K,q)=1`; Irving Lemma 3.2 handles arbitrary numerator through its gcd decomposition. Thus no new polynomial gcd family appears.

### Material frequencies

There are
\[
H\asymp QP/N
\]
material frequencies. The inherited Route125 factor `H^{-1}` cancels this count at fixed-power scale. Route205's exponents (5.1) are already the fully restored packet exponents. The Archimedean reciprocity factor remains bounded because
\[
|K|\ll QP=abP.
\]

### Prime powers

Replacing the prime indicator by Lambda creates proper prime powers only in the original n-variable. A crude full-q bound is
\[
Q P^{1/2}
=N^{1/2+\beta/2}
<N^{19/24+o(1)},
\]
so they are power-negligible. Prime powers occurring inside the internal `Lambda(m)` of B are part of the exact Vaughan identity, not a subtraction error, and are included in (4.3).

### Signed Mobius/kappa and one-count selector

The physical `mu(q)` sign is retained in Route205's deterministic bounded pair mask. Each selected q is counted exactly once. The inherited signed U1/kappa coefficient is preserved in the bounded coefficient ledger; G506 uses no favorable cancellation from that sign.

### Family restoration

- A has only logarithmically many d-dyads.
- B is grouped before internal d/m/k subdivision, so no polynomial factorization-family count is restored.
- selected divisor scales, smooth/tensor decompositions, Abel steps and divisor functions contribute only `N^{o(1)}`.
- transition/equality collars are retained explicitly rather than hidden in an `o(1)` exponent.

All of these agree with the late Route216/G484 comparison.

---

## 9. Blind comparison verdict

The frozen provisional was produced before opening G484 or Route216. After unblinding:

- Route216 SHA-256: `d1c1d41cd3aa5a4b2acc9bc5d600fa11893e6708425b0b6819dd6032409fdff9`;
- G484 RESULT SHA-256: `f72713219939ecde20ae0f505fb4fe4473541bede8e0f5cb47dbf62903a5c17e`.

The substantive derivations agree.

The only repairs are:

1. final parent notation uses `Lambda=A-B+C+D`; the provisional absorbed the minus sign into B and swapped the labels of the two empty pieces;
2. the exact naked B bound `tau(n)log n` is strengthened to the fully restored cell statement `tau_3(n)(log N)^{O(1)}`;
3. the cleanest nonprimitive formulation uses Irving's arbitrary-numerator gcd decomposition directly rather than describing every layer via primitive descent.

None changes the theorem region, exponent margins, or survivor anatomy.

Therefore
\[
\boxed{\textbf{G506 = PASS.}}
\]

---

## 10. Integrated residual-free U1 map

Combining only the certified inputs audited here:

- for
  \[
  \frac{11}{20}<\beta<\frac9{16},
  \]
  Route188 deletes the complete residual-free U1 atom;
- for
  \[
  \frac9{16}<\beta<\frac7{12},
  \]
  Route205 + the now independently duplicated full Vaughan integration deletes every fixed-margin factorable physical-q subfamily;
- the remaining post-`9/16` families are the giant-prime × tiny-cofactor structural core, factorization transition/equality collars, and beta endpoint packets.

This is still only a theorem on the residual-free primitive-squarefree U1 root. Other H5 anatomies and the surviving modulus core are not closed.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

No Lean/lake command was run. No push was performed. G506 wrote only under `outputs/G506/`.
