# G657 RESULT — no automatic physical-sign cancellation of the U1 affine-E2 arithmetic main

Date: 2026-08-31  
Durable child: `goldbach-g657-260831`  
Logical session: `s_8c9a58b0dd82ca282a7a66d2`

## Verdict

\[
\boxed{\textbf{NO AUTOMATIC CANCELLATION; EXPLICIT ARITHMETIC-MAIN COMPENSATION IS REQUIRED.}}
\]

Starting only from hostile-certified Route293 and reconstructing the physical coefficient/sign normalization before comparison with later notes, G657 obtains the following.

1. On every admissible prime-residual affine cell the exact local-density Euler product is
   \[
   \boxed{
   \mathfrak S(A,B,C)
   =2C_2\prod_{\substack{\ell\mid ABC\\\ell>2}}
   \frac{\ell-1}{\ell-2}
   }
   \tag{657.1}
   \]
   and
   \[
   \boxed{\mathfrak S(A,B,C)>33/32>1.}
   \tag{657.2}
   \]
   This is an exact statement about the Hardy--Littlewood/local-density main; it is **not** a proved asymptotic for the physical prime-pair count.
2. The exact physical pair coefficient before positivity is
   \[
   \boxed{
   W_{12}
   =c_{h_1}\overline{c_{h_2}}\,
   \mu(r_1)\mu(r_2)\,
   w_n(h_1,r_1,p_1)
   \overline{w_n(h_2,r_2,p_2)},
   }
   \tag{657.3}
   \]
   with the inherited one-count/smooth/gcd and archimedean reciprocity weights inside `w_n`. On the Route293 **prime-residual** component `r_i` are primes, hence
   \[
   \boxed{\mu(r_1)\mu(r_2)=+1.}
   \tag{657.4}
   \]
   There is no Möbius sign left to average in this component.
3. The normalized prime-modulus Gauss/root-number phase does not produce a sign in the character energy. For every nonprincipal primitive character modulo prime `n`, `|tau(chi)|^2=n`, so a normalized root number `epsilon_n(chi)=tau(chi)/sqrt n` satisfies
   \[
   \epsilon_n(\chi)\overline{\epsilon_n(\chi)}=1.
   \tag{657.5}
   \]
   Thus root-number orthogonality **reassembles the incidence / cancels phasewise**; it does not negate the singular-series main.
4. Principal-character centering subtracts only the **uniform** local mode. If the natural affine prime-pair main is written as
   \[
   \mathfrak S(A,B,C)\mathcal V(A,B,C),
   \]
   then uniform centering leaves
   \[
   \boxed{(\mathfrak S(A,B,C)-1)\mathcal V(A,B,C).}
   \tag{657.6}
   \]
5. There is an exact parity obstruction inside (657.6): after the unique uniform mode is removed, the nontrivial `2`-adic divisor/Ramanujan mode has coefficient **+1 on every admissible cell**. Therefore any global signed cancellation must already cancel a parity submain of the same archimedean scale as the uniform main. It is not created by a delicate odd-prime tail.
6. None of the four proposed free mechanisms yields an exact cancellation:
   - Möbius structure: constant `+1` on the prime-residual pair;
   - root-number orthogonality: normalized phase cancels with its conjugate;
   - material / `1<->2` / `k<->-k` symmetry: Hermitian conjugation, not antisymmetry;
   - recombination with the already-retained principal or zero-shift term: the uniform term has already been spent in principal centering, while zero-shift compensation lives on `k=0` and the affine arithmetic main is on `k!=0`.
7. Consequently the correct next normalization is to **name and carry an explicit arithmetic main**. One must either prove signed cancellation of that main, find a genuine opposite physical component, or subtract it as an arithmetic projector and restore it separately. It may not be silently discarded.

No whole U1 deletion is proved. **U1 equality remains OPEN. Goldbach remains OPEN.**

---

## 1. Route293 geometry and the affine prime pair

On a fixed normalized Route293 prime-residual equality cell,

\[
q_i=r_i p_i,
\qquad r_i\asymp R\text{ prime},
\qquad p_i\asymp G\text{ prime},
\]
with
\[
(q_1,q_2)=1.
\]
For bounded nonzero shift write
\[
e=(h_1,h_2),\qquad h_i=e a_i,\qquad(a_1,a_2)=1,
\]
and
\[
c=k/e\ne0.
\]
The exact relation is
\[
\boxed{a_2q_1-a_1q_2=cn,}
\tag{657.7}
\]
where `n~P` is prime and the Goldbach target `N` remains fixed and adversarial.

Freeze `a_i,r_i,c,n` and set
\[
A=a_2r_1,\qquad B=a_1r_2,\qquad C=cn.
\tag{657.8}
\]
Then the giant primes satisfy
\[
\boxed{Ap_1-Bp_2=C.}
\tag{657.9}
\]

### Coprimality derived directly

The equality scales give `r_i~R=H^2` while `|a_i|<=H/e`; hence for large `N`, `r_i>|a_j|`. Since `(a_1,a_2)=1` and `(q_1,q_2)=1`, no prime can divide both `A` and `B`. Therefore
\[
\boxed{(A,B)=1.}
\tag{657.10}
\]

On any nonempty giant-prime cell one also has
\[
\boxed{(AB,C)=1.}
\tag{657.11}
\]
Indeed, if `ell|A` and `ell|C`, then (657.9) gives `ell|Bp_2`; by `(A,B)=1`, `ell|p_2`. But every prime factor of `A=a_2r_1` is at most `R`, whereas `p_2~G` and in strict U1 equality `G>>R` by a fixed power. This is impossible. The `B` case is symmetric.

Finally, because `p_1,p_2` are odd and `(A,B)=1`,
\[
\boxed{2\mid ABC.}
\tag{657.12}
\]
If `A,B` are both odd then `C` is even; otherwise `AB` is even.

Given one integer solution `(u_0,v_0)`, all solutions are
\[
p_1=u_0+Bt,\qquad p_2=v_0+At.
\tag{657.13}
\]
The physical normalized cell selects a positive-length `t` interval.

---

## 2. Exact local root counts and singular series

For a prime `ell`, let `nu(ell)` be the number of residue classes `t mod ell` for which
\[
\ell\mid (u_0+Bt)(v_0+At).
\]

Because `(A,B)=1` and `(AB,C)=1`:

- if `ell` divides `ABC`, exactly one of the two forms has a root (or the two roots coincide), so
  \[
  \nu(\ell)=1;
  \]
- if `ell` does not divide `ABC`, both forms have one root and the roots are distinct, since simultaneous vanishing would force `ell|C`, so
  \[
  \nu(\ell)=2.
  \]

Thus
\[
\boxed{
\nu(\ell)=
\begin{cases}
1,&\ell\mid ABC,\\
2,&\ell\nmid ABC.
\end{cases}}
\tag{657.14}
\]

The normalized local factor is
\[
\frac{1-\nu(\ell)/\ell}{(1-1/\ell)^2}.
\]
Hence
\[
\begin{cases}
\displaystyle \frac{\ell}{\ell-1},&\ell\mid ABC,\\[1ex]
\displaystyle \frac{\ell(\ell-2)}{(\ell-1)^2},&\ell\nmid ABC.
\end{cases}
\tag{657.15}
\]

Since `2|ABC`, the `ell=2` factor is exactly `2`. Multiplying the odd-prime generic factors gives (657.1), where
\[
C_2=\prod_{\ell>2}
\left(1-\frac1{(\ell-1)^2}\right).
\]

### Uniform lower gap

Write
\[
C_2=\frac34\prod_{\ell\ge5}
\left(1-\frac1{(\ell-1)^2}\right).
\]
Using
\[
\prod_j(1-x_j)\ge1-\sum_jx_j
\]
and
\[
\sum_{m=4}^{\infty}\frac1{m^2}
<\frac1{16}+\int_4^\infty\frac{dx}{x^2}
=\frac5{16},
\]
one gets
\[
C_2>\frac34\cdot\frac{11}{16}=\frac{33}{64}.
\]
Therefore
\[
\boxed{\mathfrak S(A,B,C)>33/32.}
\tag{657.16}
\]
All exceptional odd-prime factors in (657.1) are greater than one.

Classification: (657.14)--(657.16) are **proved elementary/local-density lemmas**. G657 does **not** assert an unconditional Hardy--Littlewood asymptotic for the growing affine prime pair.

---

## 3. Archimedean volume with the real physical weight

Let
\[
L_1(t)=u_0+Bt,\qquad L_2(t)=v_0+At.
\]
For one exact physical cell, retain the actual smooth/one-count/material weight in a function `Psi(t)`; it may be complex. With ordinary prime indicators define the matching archimedean volume
\[
\boxed{
\mathcal V_{\Psi}(A,B,C)
:=
\int_{I(A,B,C)}
\frac{\Psi(t)}{\log L_1(t)\,\log L_2(t)}\,dt.
}
\tag{657.17}
\]
If the physical normalization uses `Lambda`-weighted prime sums, the corresponding logarithms are absorbed into `Psi`; no mathematical claim changes.

The natural local-density main is therefore
\[
\boxed{
\mathcal M_{\rm loc}(A,B,C;\Psi)
=\mathfrak S(A,B,C)\mathcal V_{\Psi}(A,B,C).
}
\tag{657.18}
\]
Equation (657.18) is the **formal Hardy--Littlewood / singular-series main**, not an imported theorem for the exact fixed-target packet.

For a tensor cell where the outer physical coefficient is separated as `W` and the prime-variable archimedean weight is real/smooth, (657.18) is equivalently written
\[
W\mathfrak S(A,B,C)\mathcal V(A,B,C).
\]
G657 never requires this tensorization: the joint-weight version (657.17) is exact as a definition.

---

## 4. The exact physical sign and why Möbius cannot cancel the main

The certified pre-triangle coefficient can be kept jointly as
\[
a_n(h,r,p)=c_h\mu(r)w_n(h,r,p).
\]
Thus one covariance pair carries
\[
W_{12}
=c_{h_1}\overline{c_{h_2}}
\mu(r_1)\mu(r_2)
 w_n(h_1,r_1,p_1)
\overline{w_n(h_2,r_2,p_2)}.
\tag{657.19}
\]

On Route293's prime-residual component each `r_i` is prime, so
\[
\mu(r_i)=-1,
\qquad
\boxed{\mu(r_1)\mu(r_2)=+1.}
\tag{657.20}
\]
Likewise the squarefree E2 modulus `q_i=r_ip_i` has fixed Möbius sign `+1` when that representation is used.

Therefore the singular-series main has **no oscillating Möbius coefficient on this component**. Any surviving cancellation must come from the joint material/smooth coefficient, not from `mu`.

Classification: **proved exact sign lemma**.

---

## 5. Root-number orthogonality reassembles; it does not cancel

For prime modulus `n` and a nonprincipal character `chi`, let
\[
\tau(\chi)=\sum_{x\bmod n}\chi(x)e(x/n).
\]
The standard finite-sum calculation gives
\[
|\tau(\chi)|^2=n.
\]
Hence the normalized root number
\[
\epsilon_n(\chi)=\tau(\chi)/\sqrt n
\]
has unit modulus.

In the character energy the same mode occurs against its conjugate, so
\[
\boxed{
\epsilon_n(\chi)\overline{\epsilon_n(\chi)}=1.
}
\tag{657.21}
\]
This is why the exact joint character identity is an incidence Gram matrix: the normalized Gauss/root-number phase disappears from the positive same-character energy rather than generating a negative arithmetic projector.

The principal character is separately removed by the uniform centering. Therefore character/root-number orthogonality supplies **no exact cancellation of** `(S-1)V`.

Classification: **proved finite character/Gauss identity**; no external theorem is used.

---

## 6. Principal centering versus the arithmetic main

The exact nonprincipal character covariance has the form
\[
\sum_{1,2}W_{12}
\left(
1_{h_1r_2p_2\equiv h_2r_1p_1\ (n)}
-\frac1{n-1}
\right).
\tag{657.22}
\]
The second term is the **uniform principal prediction**.

If the affine prime pair is replaced only for main-term bookkeeping by its natural local-density model, the first term contributes `S V`, while the principal subtraction contributes `V`. Therefore
\[
\boxed{
\text{centered arithmetic main}
=(\mathfrak S(A,B,C)-1)\mathcal V(A,B,C).
}
\tag{657.23}
\]

This is not a new positive asymptotic claim; it is the exact main that any future Hardy--Littlewood/Selberg-centered theorem must subtract rather than replacing `S` by `1`.

---

## 7. Exact divisor/Ramanujan decomposition and the parity submain

Put
\[
m=\operatorname{rad}(|AB|).
\]
For primes not dividing `m`, the local factor can be written using the Ramanujan sum. Multiplicativity gives
\[
\boxed{
\mathfrak S(A,B,C)
=\frac m{\phi(m)}
\sum_{\substack{d\ge1\\(d,m)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{657.24}
\]
Since `m` is squarefree,
\[
\frac m{\phi(m)}
=\sum_{s\mid m}\frac{\mu^2(s)}{\phi(s)}.
\]
Therefore
\[
\boxed{
\mathfrak S(A,B,C)-1
=
\sum_{\substack{s\mid m,\ d\ge1,(d,m)=1\\(s,d)\ne(1,1)}}
\frac{\mu^2(s)}{\phi(s)}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{657.25}
\]
The omitted `(s,d)=(1,1)` term is exactly the uniform principal mode.

### Parity mode

Because `2|ABC` and `(AB,C)=1`, exactly one of the following holds:

- `2|AB`: the term `(s,d)=(2,1)` occurs with coefficient `1/phi(2)=+1`;
- `2∤AB`, hence `2|C`: the term `(s,d)=(1,2)` occurs with coefficient `c_2(C)/phi(2)^2=+1`.

Thus
\[
\boxed{
\mathfrak S(A,B,C)-1
\text{ contains an exact nontrivial parity mode }+1
\text{ on every admissible cell.}
}
\tag{657.26}
\]

Consequently the signed arithmetic main contains the explicit parity submain
\[
\boxed{
\mathcal M_{2}
=
\sum_{\rm legal\ cells}W\mathcal V(A,B,C),
}
\tag{657.27}
\]
with the exact physical `W` retained. The odd-prime modes modify this; they do not create the first obstruction.

This also proves that principal centering cannot itself be the compensation: it already removed the distinct uniform `(1,1)` mode.

---

## 8. Audit of the proposed cancellation mechanisms

### 8.1 Möbius structure — NO

On the prime-residual pair the physical product is exactly `+1`, by (657.20). There is no Mertens-type outer sign in this component.

### 8.2 Character/root-number orthogonality — NO

The normalized root-number factor cancels against its conjugate, (657.21). Character orthogonality produces the incidence; it does not attach a negative weight to the small-prime singular modes.

### 8.3 Material / swap symmetry — NO automatic identity

Under exchange `1<->2`,
\[
(A,B,C)\mapsto(B,A,-C).
\]
The singular series satisfies exactly
\[
\boxed{\mathfrak S(A,B,C)=\mathfrak S(B,A,-C),}
\tag{657.28}
\]
because it depends only on prime divisors of `ABC`. The matching archimedean volume is exchanged symmetrically, while the physical coefficient becomes the conjugate:
\[
W_{21}=\overline{W_{12}}.
\]
Therefore a paired contribution is of the form
\[
2\Re(W_{12})\,(\mathfrak S-1)\mathcal V,
\]
not an antisymmetric cancellation.

Similarly `k->-k` sends `C->-C`, but
\[
c_d(-C)=c_d(C)
\]
and `S` is even in `C`. The exact material symmetry is Hermitian/even, not odd.

No certified property of `c_h` says that the resulting weighted sum of real parts is zero. The project certifies decay/variation, not a zero-mean identity against the divisor/Ramanujan modes.

### 8.4 Prime-n averaging — NO small-mode oscillation

Write `C=cn` with bounded nonzero `c` and prime `n~P`. For any fixed/small `d<n` with `(d,n)=1`,
\[
(cn,d)=(c,d),
\]
so
\[
\boxed{c_d(cn)=c_d(c).}
\tag{657.29}
\]
The dominant small-prime Ramanujan modes are coherent as `n` varies. Averaging the internal prime `n` does not automatically cancel them.

### 8.5 Recombination with the existing principal term — NO

The uniform principal term has already been used in (657.22) to subtract the `(s,d)=(1,1)` mode. There is no second copy of that term available to remove the parity/odd arithmetic modes.

### 8.6 Recombination with zero-shift compensation — NO exact support identity

Route293's zero-shift proportional/diagonal compensation is supported on `k=0`. The affine singular-series main here belongs to bounded **nonzero** `k`. The two bookkeeping terms have disjoint shift support. G657 finds no exact cross-shift identity equating them with opposite sign.

### Conclusion of the mechanism audit

\[
\boxed{
\text{No listed physical symmetry supplies an algebraic cancellation of the affine arithmetic main.}
}
\tag{657.30}
\]
This does **not** prove that the complete signed sum is large. The actual material/smooth weights might admit a future nontrivial cancellation theorem. What is ruled out is a *free* cancellation from the presently certified sign/symmetry identities.

---

## 9. The exact arithmetic main that must be carried

Let `omega` index the exact legal physical nonzero-shift cells after all Route293 gcd/one-count/smooth restrictions, and write
\[
A_\omega=a_2r_1,\quad B_\omega=a_1r_2,\quad C_\omega=(k/e)n.
\]
Let `W_omega` denote the exact outer material coefficient when separated, and `V_omega` the matching archimedean prime-pair volume. If separation is not exact, interpret `W_omega V_omega` as the single joint weighted volume (657.17); no tensor loss is needed.

The arithmetic main is
\[
\boxed{
\mathcal M_{\rm arith}
:=
\sum_{\omega}
W_\omega
\bigl(\mathfrak S(A_\omega,B_\omega,C_\omega)-1\bigr)
\mathcal V_\omega.
}
\tag{657.31}
\]
Equivalently, using (657.25),
\[
\boxed{
\mathcal M_{\rm arith}
=
\sum_{\omega}W_\omega\mathcal V_\omega
\sum_{\substack{s\mid \operatorname{rad}(A_\omega B_\omega),\ d\ge1\\(d,A_\omega B_\omega)=1\\(s,d)\ne(1,1)}}
\frac{\mu^2(s)}{\phi(s)}
\frac{\mu^2(d)c_d(C_\omega)}{\phi(d)^2}.
}
\tag{657.32}
\]

This term has three legitimate treatments only:

1. **prove signed cancellation**
   \[
   |\mathcal M_{\rm arith}|
   \ll Q_0P L^{-4-\delta};
   \]
2. **identify an exact opposite physical component** and prove coefficient-by-coefficient recombination;
3. **subtract it as an arithmetic projector before positivity and restore/evaluate it separately**.

G657 finds neither (1) nor (2). Therefore (657.31) must remain explicit if route (3) is used.

---

## 10. Singular-series-centered covariance theorem sufficient for the extra log

Let `I_omega` denote the exact weighted affine prime-pair incidence on cell `omega`, with the physical one-count/material/root coefficient retained. A sufficient Stage-B theorem is:

> **U1 singular-series-centered affine-E2 covariance theorem.**  For some fixed `delta>0`, uniformly on every fixed compact normalized Route293 prime-residual equality cell and fixed adversarial Goldbach target `N`, after exact principal/uniform centering and exact `k=0` proportional/diagonal compensation,
> \[
> \boxed{
> \left|
> \sum_{\omega}
> W_\omega
> \left(
> \mathcal I_\omega
> -\mathfrak S(A_\omega,B_\omega,C_\omega)\mathcal V_\omega
> \right)
> \right|
> \ll Q_0P L^{-4-\delta}.
> }
> \tag{657.33}
> \]
> The theorem must retain the exact physical material weights, root-number normalization before its exact cancellation/reassembly, prime-residual restrictions, one-count/gcd masks, bounded nonzero shifts, and fixed target.

To close the Route293 raw target one additionally needs Stage A:
\[
\boxed{
|\mathcal M_{\rm arith}|
\ll Q_0P L^{-4-\delta}
}
\tag{657.34}
\]
or an exact physical compensation identity of equal strength.

Then
\[
\sum_\omega W_\omega(\mathcal I_\omega-\mathcal V_\omega)
=\mathcal M_{\rm arith}
+\sum_\omega W_\omega(\mathcal I_\omega-\mathfrak S_\omega\mathcal V_\omega)
\]
has the required extra fixed logarithm.

G657 proves neither (657.33) nor (657.34). It proves that the arithmetic-main term may not be omitted and that none of the listed algebraic sign mechanisms removes it automatically.

---

## 11. Exact checker

`outputs/G657/checker.py` verifies diagnostically:

- 120 exact local root-factor cases;
- finite Euler-product identities for the singular-series formula;
- swap/sign symmetry `S(A,B,C)=S(B,A,-C)`;
- the rational `33/32` lower-gap ledger;
- the exact parity residual mode `+1` after uniform centering;
- `c_d(-C)=c_d(C)` and `c_d(cn)=c_d(c)` for small squarefree `d` and large prime `n`;
- prime-residual Möbius pair `(-1)(-1)=+1`;
- normalized Gauss/root-number unit modulus on sample prime conductors.

Current output:

```text
local root-factor checks: 120
finite singular-series Euler identities and swap symmetry: PASS
uniform 33/32 lower-gap ledger: PASS
exact parity residual mode +1 after uniform centering: PASS
Ramanujan C->-C symmetry and prime-n coherence: PASS
prime-residual Mobius pair is constant +1: PASS
normalized Gauss/root-number phase cancels in same-character energy: PASS
```

Finite computations are diagnostic only; the exact claims above have elementary proofs in this RESULT.

---

## 12. Provenance and comparison discipline

G657's theorem assumption is only hostile-certified Route293. To unpack the already-certified physical normalization, the task also inspected its pre-Route293 provenance (Route253/262 and G550/G562/G575/G584/G628) for exact coefficient identities, not as additional unproved analytic inputs.

The singular-series/root-count derivation, parity mode, Möbius sign audit, root-number cancellation, and symmetry audit were completed independently before opening the later one-child G646 / candidate Route307 notes. Post-derivation comparison agrees with their obstruction formula but G657 adds the explicit **physical-sign audit** requested here:

- residual Möbius is constant on the prime-residual component;
- root-number phases cancel in the same-character energy;
- material/swap/shift symmetry is Hermitian/even, not antisymmetric;
- the parity arithmetic submain survives the uniform principal subtraction;
- no retained zero-shift/principal term has the correct support to compensate it.

No external literature theorem is used positively in G657. The core results are exact algebra/local-density identities; the statement that an actual affine prime-pair count equals `S V` is deliberately left **open/conditional**.

---

## Final classification

| Item | G657 status |
|---|---|
| affine local root counts | **PROVED LEMMA** |
| singular-series Euler product | **PROVED local-density identity** |
| uniform `S>33/32` gap | **PROVED LEMMA** |
| actual affine prime-pair asymptotic `I~S V` | **OPEN / not imported** |
| prime-residual Möbius cancellation | **NO; pair sign is +1** |
| normalized root-number cancellation of arithmetic main | **NO; phase cancels with conjugate** |
| `1<->2` or `k<->-k` automatic cancellation | **NO; Hermitian/even symmetry** |
| prime-`n` averaging cancels small Ramanujan modes | **NO; low modes are coherent** |
| principal centering compensates singular series | **NO; it removes only uniform mode** |
| zero-shift compensation compensates nonzero affine main | **NO exact support identity** |
| exact arithmetic main to carry | **(657.31)/(657.32)** |
| signed Stage-A cancellation of that main | **OPEN** |
| singular-series-centered covariance (657.33) | **OPEN** |
| U1 equality | **OPEN** |
| Goldbach | **OPEN** |
