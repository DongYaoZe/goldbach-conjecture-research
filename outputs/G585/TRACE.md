# G585 TRACE — Direct M1 near-full-conductor high-R centered semiprime covariance attack

Date: 2026-08-31
Durable child: `goldbach-g585-260831`
Logical session: `s_80cfeb100d38b130ff6b38da`

## Protocol / scope

Task: attack the true M1 top collar where the determinant quotient is near maximal, the inducing cofactor is subpower, and the determinant gcd is subpower. Preserve fixed adversarial even target `N`, physical Möbius/kappa signs, exact one-count structure, zero/principal components, and do not infer cancellation after a positive norm has erased signs.

Write scope: only `outputs/G585`.
No Lean/lake. No push.

The task is explicitly **not blind**. Route244 is certified. Route245/G564 is a candidate input and was read, but none of its candidate conclusions are used as certified facts below unless rederived inside G585.

## Inputs read

Required:
- `00_RESEARCH_PROTOCOL.md`
- Route244
- Route245 candidate
- G563
- G564
- G545
- G560

Additional ancestry read to reconstruct the exact pre-Cauchy packet:
- G531
- G549
- G514

No external literature theorem is used positively in the new G585 claims. The new claims are exact CRT/character/Fourier algebra, affine-grid algebra, and consequences of hostile-certified project reductions. Thus the task rule requiring direct primary-source reading for every theorem used positively does not trigger a new external theorem audit here.

## 1. Certified geometric starting point

Route244 gives the determinant surface

\[
ab-qr=N,
\qquad
A:=Q/K,
\qquad
a\asymp A,
\qquad b\asymp QK,
\qquad q\asymp Q,
\qquad |r|\asymp R,
\]

with physical count

\[
\mathfrak D_R\ll HQRN^{o(1)}.
\]

Hence every fixed-power lower quotient `R<=QK^{-rho}` is already subcritical. Only

\[
R=QK^{-o(1)}
\]

can remain fixed-power critical.

For determinant gcd

\[
e=(a,r),
\]

Route244/G560 gives `e|N`. Writing `a=e a_0`, `r=e r_0`, the exact grid has

\[
q_j=q_0+a_0j,
\qquad
r_k=c_0+a_0k,
\]

with j-length

\[
J_e\asymp Ke
\]

and k-length

\[
K_R\asymp RK/Q.
\]

The determinant entry is

\[
b_{j,k}=B_0+q_0k+c_0j+a_0jk=B_j+q_jk.
\]

At the true top `R=QK^{-o(1)}`, `K_R=K^{1-o(1)}`. Route244 already certifies that every fixed-power `e>=K^eta` is subcritical by `1/e`, so only `e=K^{o(1)}` is live.

## 2. Reconstruct the near-full primitive-character contribution before Cauchy

On the unit-numerator packet the exact linear primitive-conductor projection is the G531/G545 coordinate. For squarefree physical modulus

\[
q=dS,
\qquad (d,S)=1,
\]

and primitive `psi mod d`, let `chi_{psi,S}` be the character induced to q. The physical pre-Cauchy contribution is

\[
\mathcal D_{d,\psi}^{nr}
=
\mu(d)\tau_d(\psi)\overline{\psi(N)}
\sum_{S: dS\asymp Q}^{sf}
\frac{\psi(S)}{\phi(dS)}
P_\psi^{(S)}T_{1,\psi}^{(S)}
\mathcal C_{dS,\psi}^{nr},
\]

with every inducing-cofactor coprimality mask retained. Near-full conductor means

\[
S=q/d=K^{o(1)},
\qquad d=QK^{-o(1)}.
\]

No positive character energy has yet been taken.

The exact induced Gauss identity needed here is short enough to derive directly:

\[
\tau_{dS}(\chi_{\psi,S})
=\mu(S)\psi(S)\tau_d(\psi),
\]

so the physical outer sign cancels the inducing-cofactor Möbius factor:

\[
\mu(dS)\tau_{dS}(\chi_{\psi,S})
=\mu(d)\psi(S)\tau_d(\psi).
\]

This is an exact algebraic identity, not a literature import in G585.

## 3. Independent rederivation of the determinant-top conductor partition

To decide whether near-full primitive characters retain useful root-number oscillation after the h/Fourier transform, define for fixed squarefree `q=dS`

\[
F_{q,d}(x;u)
:=
\frac{\mu(q)}{\phi(q)}
\sum_{\psi\bmod d}^{*}
\tau_q(\chi_{\psi,S})
\overline{\chi_{\psi,S}(Nx)}
\chi_{\psi,S}(u).
\]

Use the periodic Fourier convention

\[
\widehat F_{q,d}(\ell;u)
:=
\sum_{x\bmod q}F_{q,d}(x;u)e_q(-\ell x).
\]

A direct CRT calculation gives

\[
\boxed{
\widehat F_{q,d}(\ell;u)
=
\mu(d)\frac{d\,c_S(\ell)}{\phi(q)}
\Pi_d(u\ell\bar N),
}
\tag{T585.1}
\]

where

\[
\Pi_d(C):=\sum_{\psi\bmod d}^{*}\psi(C).
\]

The task-owned checker independently enumerates primitive characters and verifies (T585.1) on 44,136 finite cases over odd squarefree composite moduli; maximum numerical error is about `1.1e-12`.

On the determinant top face

\[
q\mid u\ell-N,
\]

one has `u ell bar N == 1 (mod q)`. Since `(uN,q)=1`, also `(ell,q)=1`, so

\[
c_S(\ell)=\mu(S),
\qquad
\Pi_d(1)=\phi^*(d).
\]

Therefore a conductor d contributes the scalar

\[
\boxed{
\widehat F^{top}_{q,d}
=
\mu(q)\frac{d\phi^*(d)}{\phi(q)}.
}
\tag{T585.2}
\]

The primitive root number has disappeared completely on the top face.

For squarefree q,

\[
\sum_{d\mid q}d\phi^*(d)=\phi(q)^2,
\]

because at one prime p

\[
1+p(p-2)=(p-1)^2.
\]

Thus after factoring out the full top-face coefficient, the conductor states form the exact positive partition

\[
\boxed{
w_q(d)=\frac{d\phi^*(d)}{\phi(q)^2},
\qquad
w_q(d)\ge0,
\qquad
\sum_{d\mid q}w_q(d)=1.
}
\tag{T585.3}
\]

If `S=q/d`, then

\[
w_q(d)
=
\frac{d\phi^*(d)}{\phi(d)^2}\frac1{\phi(S)^2}
\le
\frac1{\phi(S)^2}
\ll S^{-2}N^{o(1)}.
\tag{T585.4}
\]

This independently rederives the core Route245/G564 top-face algebra rather than assuming its candidate status.

## 4. New independently proved triple R/S/e envelope

The conductor partition (T585.3) is pointwise on each physical determinant-top tuple and is nonnegative after the common physical sign is factored. Therefore any additional physical selector, including the exact determinant gcd `e=(a,r)`, may be imposed before summing the conductor weights.

Route244 hostile-certifies the physical e-layer bound

\[
\mathfrak D_{R,e}\ll \frac{HQR}{e}N^{o(1)}.
\]

Multiplying the pointwise conductor selector and using (T585.4) gives

\[
\boxed{
\mathfrak D^{top}_{R,S,e}
\ll
\frac{HQR}{e}S^{-2}N^{o(1)}.
}
\tag{T585.5}
\]

This is a G585 proved lemma on the principal determinant-top packet, conditional only on the hostile-certified Route244 physical count and the exact G585 conductor algebra.

Write

\[
R=QK^{-\sigma},
\qquad
S=K^\rho,
\qquad
 e=K^\eta.
\]

Then relative to the critical `Q^2H` scale,

\[
\boxed{
\frac{\mathfrak D^{top}_{R,S,e}}{Q^2H}
\ll
K^{-(\sigma+2\rho+\eta)}N^{o(1)}.
}
\tag{T585.6}
\]

Hence every fixed-power cell with

\[
\sigma+2\rho+\eta>0
\]

is deleted automatically.

The only fixed-power-critical top survivor is indeed simultaneously

\[
\boxed{
R=QK^{-o(1)},
\qquad
S=K^{o(1)},
\qquad
 e=K^{o(1)}.
}
\tag{T585.7}
\]

This supplies an independent derivation of the Route245 parent candidate corollary on the principal top face.

## 5. Top-face unit lemma: (a,q)=1 exactly

On the principal determinant top face, the physical reciprocal variable is

\[
u=pt_1t_2,
\]

with `(u,q)=1`, and the maintained root has `(N,q)=1`. The top-face congruence is

\[
q\mid u\ell-N.
\]

Therefore `(ell,q)=1`. Since `t_2|u`, also `(t_2,q)=1`. With

\[
a=\ell t_2,
\]

one obtains the exact fact

\[
\boxed{(a,q)=1.}
\tag{T585.8}
\]

On a determinant gcd e-layer, `a=e a_0`, so `(a_0,q)=1` as well.

This unit fact is crucial for testing whether a near-full primitive conductor can repeat across the affine j-direction.

## 6. New no-repeat lemma: same near-full conductor cannot occur at two j-points

On the gcd-e affine chain

\[
q_j=q_0+a_0j,
\qquad
J_e\asymp Ke.
\]

Suppose the same primitive conductor d divides both `q_{j_1}` and `q_{j_2}`. Then

\[
d\mid a_0(j_1-j_2).
\]

By (T585.8), `(a_0,d)=1`, so

\[
\boxed{d\mid(j_1-j_2).}
\tag{T585.9}
\]

In the true near-full collar

\[
d=q/S\asymp QK^{-o(1)},
\qquad e=K^{o(1)}.
\]

Across strict M1, `K<=N^{1/12+o(1)}` while `Q=N^{1/2}`. Hence

\[
\frac{d}{Ke}
\gg
N^{5/12-o(1)}.
\tag{T585.10}
\]

Thus for all large N,

\[
0<|j_1-j_2|<Ke<d
\]

is incompatible with (T585.9). Therefore

\[
\boxed{
\text{a fixed near-full primitive conductor }d\text{ occurs at at most one }j
\text{ in each critical affine row.}
}
\tag{T585.11}
\]

Consequently the **same-character/same-conductor off-diagonal in j is exactly empty** in the true top collar.

This is not a probabilistic scarcity statement. It is a deterministic divisibility statement.

## 7. New k-invariance lemma: primitive characters see no k-oscillation

The affine grid has

\[
b_{j,k}=B_j+q_jk.
\]

For any conductor `d|q_j`,

\[
b_{j,k}\equiv B_j\pmod d.
\]

Therefore every primitive character `psi mod d` satisfies

\[
\boxed{
\psi(b_{j,k})=\psi(B_j)
\quad\text{for all physical }k,
}
\tag{T585.12}
\]

whenever the value is nonzero. In fact the inducing-cofactor mask is constant too, because `S|q_j` implies

\[
b_{j,k}\equiv B_j\pmod S.
\]

Hence the full induced character `chi_{psi,S}(b_{j,k})` is constant along k.

This means primitive-character/root-number oscillation is **blind to the entire k-direction** of the `K x K` affine grid.

Combined with (T585.11):

- along j: the same near-full conductor/character never repeats off-diagonal;
- along k: each character is constant.

Ordinary same-character orthogonality therefore cannot couple the two-dimensional affine geometry.

## 8. Prime-modulus full-conductor hostile witness

For prime physical modulus `q=p`, the only nonprincipal characters are primitive and

\[
\frac{\mu(p)}{p-1}
\sum_{\psi\ne\psi_0}
\tau_p(\psi)\overline{\psi(A)}\psi(B)
=
-e_p(A\bar B)-\frac1{p-1}.
\tag{T585.13}
\]

The checker verifies this directly over many primes/unit pairs with error below `2e-14`.

Also

\[
w_p(p)=\frac{p(p-2)}{(p-1)^2}
=1-\frac1{(p-1)^2}.
\tag{T585.14}
\]

Thus the prime/full-conductor top face carries asymptotically all the top-face conductor mass. There is no hidden global `S^{-2}` saving on the true `S=1` witness, and summing the full primitive family linearly simply reassembles the original reciprocal phase plus a tiny principal correction.

Therefore a purported proof based only on “many primitive characters/root numbers should cancel” cannot explain the prime-modulus witness. Any successful character-side theorem must use a genuinely joint cross-modulus / coefficient correlation before this exact reassembly.

## 9. Test high-order moments and same-character correlations

The two exact lemmas above sharply constrain what a high-order character moment could accomplish.

For fixed j and primitive `psi mod d|q_j`, the semiprime entry is evaluated on

\[
b_{j,k}=B_j+q_jk.
\]

Because `psi(b_{j,k})` is constant in k, any high-order moment in the k-family has exactly the same k-oscillation as the unweighted semiprime count. The character supplies only a unit scalar. No `K^{-delta}` can come from character cancellation in k.

Across distinct j, the same near-full conductor d does not recur, so there is no ordinary character orthogonality relation between `psi_{j_1}` and `psi_{j_2}` to exploit. Any cross-j character theorem would necessarily be a **cross-modulus root-number/additive theorem**, not a same-character moment.

If one instead sums all primitive characters at fixed q first, (T585.2)--(T585.3) reduce them to a scalar positive conductor weight on the top face. That route again leaves exactly the original affine semiprime covariance.

Thus the three obvious character architectures are exhausted structurally:

1. sum primitive characters linearly -> exact reciprocal/top-face reassembly;
2. use same-character orthogonality across j -> off-diagonal support is empty;
3. use character oscillation across k -> character is constant.

The remaining possible character mechanism is genuinely cross-modulus and is not ruled out.

## 10. Open the centered semiprime coefficient only on the legal unit packet

G563 separately deletes the target-forced nonunit `(q,b)>1` layer by a fixed power. On the remaining unit packet write

\[
\beta_K(b)=\lambda_K+\beta_K^\circ(b)
\]

as an exact identity, with no assumed smallness of `beta_K^circ`.

The hard covariance is therefore still the centered affine mean square, now with the near-full conductor selector merely a scalar weight on q:

\[
\mathcal M_{near}
=
\sum_{a,c,k}
\left|
\sum_j
\mu(q_j)\Omega_{near}(q_j)
\beta_K^\circ(b_{j,k})W
\right|^2,
\]

where

\[
\Omega_{near}(q)
:=
\sum_{d|q,\ q/d=K^{o(1)}}w_q(d),
\qquad 0\le\Omega_{near}(q)\le1.
\]

On prime q, `Omega_near(q)=1+O(Q^{-2})` for the full conductor slice.

Therefore the near-full conductor restriction does not supply an automatic fixed power. It only removes already-easy inducing cofactors.

The inherited weak sufficient theorem remains: for some fixed `delta>0`,

\[
\boxed{
\mathcal M_{near}
\ll
ARK^{2-\delta}N^{o(1)}.
}
\tag{T585.15}
\]

One outer Cauchy then yields the required physical `K^{-delta/2}` deletion.

## 11. Semiprime-overlap structural check

G563 proves on every compact strict M1 cell that both physical prime factors in `beta_K` exceed `K^2` by a fixed positive N-power. This gives another exact cleanup on the unit packet.

At fixed j, if a physical prime p divided both `b_{j,k_1}` and `b_{j,k_2}` with `k_1!=k_2`, then

\[
p\mid q_j(k_1-k_2).
\]

The unit packet has `p\nmid q_j`, while `p>K^2>|k_1-k_2|`, impossible. Thus distinct k-points in one row have disjoint physical prime support.

At fixed k and `j_1!=j_2`, if p divides both entries, the gcd-e determinant identity gives

\[
p\mid (N/e)(j_1-j_2).
\]

Since `p>K^2N^eta` while `e=K^{o(1)}` and `|j_1-j_2|<Ke`, p cannot divide the internal difference or e for large N. Hence p is target-forced: `p|N`.

This removes a tempting shared-prime diagonal mechanism from the generic centered covariance. It does **not** prove cancellation of the generic disjoint-prime covariance.

## 12. What is and is not proved

### Proved in G585

- exact induced-conductor Fourier coefficient (T585.1);
- exact positive determinant-top conductor partition (T585.3);
- `S^{-2}` conductor envelope (T585.4);
- triple `R/S/e` top-face envelope (T585.5)--(T585.6) on the principal top packet;
- exact top-face unit relation `(a,q)=1`;
- near-full same-conductor j-off-diagonal is empty;
- induced primitive character is constant along k;
- prime/full-conductor family reassembles the physical reciprocal phase and has conductor weight `1+o(1)`;
- generic same-row semiprime prime-support collision is impossible on the unit packet; same-column overlap is target-forced.

### Not proved

- any fixed `K^{-delta}` gain on the true simultaneous top collar `R=QK^{-o(1)}, S=e=K^{o(1)}`;
- any cross-modulus root-number cancellation theorem;
- the centered semiprime covariance bound (T585.15);
- whole M1 deletion;
- binary Goldbach.

## 13. Exact checker

`outputs/G585/checker.py` verifies:

- direct induced-character Fourier formula over 44,136 cases;
- squarefree positive conductor partition and `S^-2` envelope;
- prime full-conductor reassembly;
- top-face `(a,q)=1` implication;
- abstract near-full conductor no-repeat lemma;
- k-invariance modulo every conductor divisor;
- determinant/four-corner identities;
- scale `d >> Ke` with limiting exponent margin `5/12`;
- triple envelope exponent `sigma+2rho+eta`.

Latest run before final freeze:

```text
PASS exact induced-conductor Fourier coefficient; cases 44136 maxerr 1.0631335282271054e-12
PASS squarefree top-face conductor partition + S^-2 envelope; 151 moduli
PASS prime full-conductor primitive Gauss reassembly; maxerr 1.985724740697905e-14
PASS top-face (a,q)=1 and near-full conductor no-repeat; 798132 60372
PASS k-invariance modulo every conductor divisor + determinant identities; 1504 rows
PASS near-full d >> K e exponent ledger; limiting margin 5/12
PASS triple top-face envelope exponent: sigma + 2 rho + eta
ALL G585 CHECKS PASS
```

Finite checks validate algebra only; they are not evidence for Goldbach.

## 14. Final research verdict before freeze

G585 obtains a **positive structural certification plus an exact orthogonality no-go**, but not the requested fixed-power closure on the true top collar.

The conductor/determinant/gcd coordinates are now jointly controlled at fixed-power level:

\[
\boxed{
\mathfrak D^{top}_{R,S,e}
\ll
\frac{HQR}{e}S^{-2}N^{o(1)}.
}
\]

Hence only `R=QK^-o`, `S=K^o`, `e=K^o` survives. On that survivor, ordinary primitive-character orthogonality cannot exploit the KxK grid because the same conductor never repeats across j and each character is constant across k. The prime/full-conductor witness shows the full primitive family carries essentially the original physical top mass.

The next theorem must therefore be genuinely new in one of two equivalent directions:

1. a **cross-modulus primitive-root-number / additive covariance theorem** retaining the semiprime coefficient before reassembly; or
2. the **centered semiprime affine mean-square theorem** (T585.15).

Any fixed power over `ARK^2` is sufficient, but G585 does not prove it.

**M1 OPEN. Goldbach OPEN.**

## 15. Exact project-input hashes recorded before freeze

- `tasks/G585.md`: `d369fa1150ccc2cc58fc1a0f1b42b04c7a55d087d4e1658088e32b94b07e2b31`
- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- Route244: `02bccfc0d6d082e06c55a4e7ad0debe6159d787e2c27cc91bc4f44001c4fe6d1`
- Route245 candidate: `efa01759b660c2db5f58745af2fb721a1486f77f3077564822be535d707fc0ca`
- G563 RESULT: `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`
- G564 RESULT: `8d28c64a94d0cac1706fcc5f007234a261d00749b9e266ed588964cafdccedab`
- G545 RESULT: `a22376b081aae2756c8645cad946b909deb9a2564def6fa4586683de0c318197`
- G560 RESULT: `0328c4ce3030c1b6d6717d94553ca39a7745d7c96142e6fef66da15bb93194e9`
- G531 RESULT: `9bd24833172934f394e5147c90f504b86b517baec71332ea3088e487eee21497`
- G549 RESULT: `4f2038a59bc0c364cac8f5d8ac2af47ff9cc9d3b3f44a5e0b0d83ff6092a4db3`
- G514 RESULT: `3aae7cb86f0c85bcd28249205529c1bdaa50a2babacdade41e0d89230d279bb6`

## 16. Freeze / final validation record

- frozen RESULT SHA-256: `d5665d91b1d41a0e74a533b1b2ad445d16563226f4e64f02f97fc08c02256e09`
- `RESULT.md` read-only: PASS
- post-freeze `checker.py`: PASS
- checker direct conductor-Fourier cases: 44,136
- secret scan: no findings
- owned files: exactly `checker.py`, `RESULT.md`, `RESULT.sha256`, `TRACE.md`
- path/reparse violations: 0
- scoped `git status -- outputs/G585`: four untracked task-owned files only
- scoped `git diff --check -- outputs/G585`: no diagnostics
- no Lean/lake; no push
