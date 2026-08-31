# G579 TRACE — direct M1 joint (R,S,e) survivor reduction and analytic attack

Date: 2026-08-31  
Durable child: `goldbach-g579-260831`  
Logical session: `s_06590d831fe967cb33e34de5`

## 0. Task, status discipline, and source base

Task: test whether the determinant-top primitive-conductor partition from G564/Route245 and the hostile-certified determinant gcd decomposition from Route244 commute one-count-wise, derive the correct joint `(R,S,e)` mass if legal, locate the genuinely critical collar, and test whether near-full conductor itself creates a new character/root-number cancellation mechanism before the affine `j/k` mean square.

Important task status:

- Route244 is certified input.
- G564 / Route245 are candidate input, not silently promoted.
- G563 is candidate analytic context.
- No blindness fence applies.
- Fixed adversarial even target `N` is preserved throughout.
- No target average is introduced.
- No Lean/lake; no push.
- All writes are under `outputs/G579`.

The task prompt, not the older 260830 template, gives the exact durable id `goldbach-g579-260831`. The first attempted 260830 bind failed as an unknown child; the exact prompt id bound successfully.

Project hashes used are recorded in section 12.

No external literature theorem is used positively in the new G579 result. The positive content is exact algebra, positive finite conductor partition identities, certified Route244 counting, and exact character orthogonality/reassembly. Thus the task requirement to read primary sources for positively used external theorems is vacuous here.

---

## 1. Certified determinant/gcd geometry

Use the strict M1 notation

\[
Q=N^{1/2},\qquad A=Q/K,
\]

and the determinant top coordinate

\[
\boxed{ab-qr=N},
\qquad a\asymp A,\quad b\asymp QK,\quad q\asymp Q,\quad |r|\asymp R.
\]

Route244/G560 certify the exact gcd fibre

\[
e=(a,r),\qquad e\mid N.
\]

Writing

\[
a=ea_0,\qquad r=er_0,\qquad N=eN_0,
\qquad (a_0,r_0)=1,
\]

gives

\[
\boxed{a_0b-qr_0=N_0}.
\]

The exact affine rectangle has

\[
J_e\asymp Ke,
\qquad K_R\asymp RK/Q,
\]

and outer-state count

\[
\asymp AR/e^2.
\]

Therefore the physical point mass is

\[
\boxed{QR/e},
\]

and after the inherited material-frequency prefactor the deterministic component scale is

\[
\boxed{HQR/e}.
\]

The completely trivial affine second moment is independent of e:

\[
\boxed{
(AR/e^2)(Ke)^2=ARK^2.
}
\]

This is certified input, but the identities were also rechecked in `checker.py`.

---

## 2. Candidate top-face conductor partition rederived locally

On the maintained M1 root one has

\[
\boxed{(N,q)=1}.
\]

For the principal numerator-gcd layer `g=(h,q)=1`, the descended modulus is the physical squarefree modulus `q` itself. Let `d|q` be the true primitive conductor and put

\[
\boxed{S=q/d}.
\]

G564 proposes the determinant-top conductor weights

\[
\boxed{
w_q(d)=\frac{d\phi^*(d)}{\phi(q)^2}.
}
\]

G579 independently rederived the only two facts needed for the joint counting step.

For squarefree q,

\[
\sum_{d|q}d\phi^*(d)=\phi(q)^2
\]

because locally at a prime p

\[
1+p(p-2)=(p-1)^2.
\]

Hence

\[
\boxed{w_q(d)\ge0,\qquad \sum_{d|q}w_q(d)=1.}
\]

Also, since q=dS and `(d,S)=1`,

\[
w_q(d)
=
\frac{d\phi^*(d)}{\phi(d)^2}\frac1{\phi(S)^2}
\le \frac1{\phi(S)^2}
\ll S^{-2}N^{o(1)}.
\]

The exact strong inequality `w_q(d)<=1/phi(S)^2` and the partition identity were checked for 1,018 squarefree conductor states by `checker.py`.

This independently validates the positive finite partition used by the combined estimate. It does not by itself re-audit every preceding Fourier-normalization step of G564, so the project-level status remains candidate until the parent/hostile chain promotes G564.

---

## 3. Why the e and S decompositions commute one-count-wise

The key arithmetic fact is stronger than mere formal independence.

Route244 gives

\[
e\mid N,
\]

while the maintained M1 root gives

\[
(N,q)=1.
\]

Therefore

\[
\boxed{(e,q)=1.}
\]

Consequently for every conductor divisor `d|q` and cofactor `S=q/d`,

\[
\boxed{(e,d)=(e,S)=1.}
\]

Thus:

- the e-descent modifies `(a,r,N)` to `(a_0,r_0,N_0)` and leaves q unchanged;
- the conductor partition modifies only the representation `q=dS` and leaves `(a,r,e)` unchanged;
- no new gcd mask is generated at their intersection;
- the fixed-target divisor condition `e|N` remains exact;
- every physical determinant tuple has one exact e and total conductor weight one.

This was finite-checked on 68,504 determinant/conductor states, including the implication `e|N`, automatic coprimality `(e,q)=1`, and exact conductor-weight reassembly.

Hence the two positive decompositions genuinely commute on the principal determinant top face.

---

## 4. Dyadic S multiplicity and the exact joint envelope

For a dyadic inducing-cofactor scale `S0`, define

\[
W_{S_0}(q)
:=
\sum_{d|q\atop q/d\asymp S_0}w_q(d).
\]

There is no polynomial divisor multiplicity. Indeed

\[
0\le W_{S_0}(q)
\ll S_0^{-2}\tau(q)N^{o(1)}
= S_0^{-2}N^{o(1)}.
\]

The `tau(q)` factor is only `N^{o(1)}`. No physical tuple is replicated with coefficient one; the conductor states form a positive weighted partition.

Multiplying this scalar bound into the certified fixed-e Route244 point count gives

\[
\boxed{
\mathfrak D^{top}_{R,S,e}
\ll
\frac{HQR}{eS^2}N^{o(1)}.
}
\tag{579.1}
\]

This is the requested joint one-count envelope on the principal numerator-gcd top face.

It is not obtained by multiplying two unrelated upper bounds. It follows pointwise from the exact e label and the scalar positive conductor weight on each physical determinant tuple.

---

## 5. Exact critical collar

Normalize against the critical physical scale `Q^2H`.

Write

\[
R=QK^{-\sigma},
\qquad S=K^\rho,
\qquad e=K^\eta.
\]

Then (579.1) gives

\[
\boxed{
\frac{\mathfrak D^{top}_{R,S,e}}{Q^2H}
\ll
K^{-(\sigma+2\rho+\eta)}N^{o(1)}.
}
\tag{579.2}
\]

Therefore every fixed-power cell with

\[
\boxed{\sigma+2\rho+\eta>0}
\]

is deterministic-subcritical.

The only fixed-power-critical principal top collar is

\[
\boxed{
R=QK^{-o(1)},
\qquad S=K^{o(1)},
\qquad e=K^{o(1)}.
}
\tag{579.3}
\]

This independently reproduces the Route245 candidate corollary and sharpens the logic: the coefficient of rho is exactly 2 because the conductor weight is `S^{-2}`, while the gcd fibre contributes exactly `e^{-1}`.

The prime/full-conductor/e=1/R~Q family remains a hostile witness: no deterministic factor is then available.

---

## 6. Nonunit numerator layers: algebra commutes, scale does not copy verbatim

The maintained root has `(N,q)=1`, so the only numerator nonunit issue is `(h,q)>1`.

On an exact numerator-gcd layer write

\[
g=(h,q),\qquad q=gm,\qquad h=gh_0.
\]

G564's simultaneous transform then attaches the primitive conductor to the descended modulus m, not to q. Thus the correct cofactor is

\[
\boxed{S=m/d=q/(gd),}
\]

not `q/d`.

The determinant is also descended:

\[
\boxed{ab-mr=N},
\]

with possible quotient range `|r|<<Qg` rather than `|r|<<Q`.

The e-decomposition remains algebraically transverse because `e|N` and `(N,q)=1` still imply

\[
(e,g)=(e,m)=1.
\]

However the principal Route244 scale must not be copied unchanged: the affine q/m-chain length becomes approximately

\[
Ke/g
\]

when that quantity is long, and the determinant quotient range itself changes with g. Hence the correct full nonunit bookkeeping is at least four-dimensional `(g,R,S,e)`.

G579 therefore does **not** claim (579.1) verbatim for all `g>1`. Those layers remain under the exact G514/G545 numerator-gcd critical stitching unless a separate descended determinant count is promoted.

This is a scope guardrail, not an incompatibility of the decompositions themselves.

---

## 7. Affine geometry on the true joint survivor

Return to the principal top face and a fixed small-e critical layer. Divide by e as above. Resolving the two affine coordinates gives

\[
q_j=q_0+j a_0,
\qquad r_{0,k}=c_0+k a_0,
\]

with

\[
J_e\asymp Ke,
\qquad K_R\asymp RK/Q.
\]

The long entry is

\[
\boxed{
b_{j,k}=B_0+q_0k+c_0j+a_0jk.
}
\]

The exact shifted determinant is

\[
\boxed{
q_{j_1}b_{j_2,k}-q_{j_2}b_{j_1,k}
=(N/e)(j_1-j_2).
}
\]

On the critical collar (579.3),

\[
J_e=K^{1+o(1)},
\qquad K_R=K^{1-o(1)}.
\]

The conductor on a near-full state is

\[
d=q/S=QK^{-o(1)}.
\]

Since `K<=H` and throughout strict M1

\[
H=N^{\beta-1/2}<N^{1/12}=Q^{1/6},
\]

one has

\[
\boxed{
J_eK_R\le K^{2+o(1)}\le Q^{1/3+o(1)}\ll d.
}
\tag{579.4}
\]

In fact `d/(J_eK_R)>=N^{1/3-o(1)}` at the hostile top endpoint. Each individual affine side is much shorter still.

Thus the physical KxK box occupies far less than one complete primitive-conductor residue space.

---

## 8. Full conductor does not create automatic character orthogonality

This is the main analytic attack result.

### 8.1 Root-number multiplication is unitary

For primitive `psi mod d`,

\[
|\tau_d(\psi)|=\sqrt d.
\]

Therefore multiplication by

\[
\tau_d(\psi)/\sqrt d
\]

is a diagonal unitary operation on the primitive-character coefficient vector. A positive L2 norm cannot become smaller merely because the conductor is full.

If one sums all primitive characters first, one simply returns to the physical reciprocal/Ramanujan packet; if one squares first, the root-number factor has modulus one and supplies no norm gain by itself.

### 8.2 Prime-modulus hard guardrail

For an odd prime p and units A,B, the complete nonprincipal/full-conductor character packet satisfies exactly

\[
\boxed{
-\frac1{p-1}
\sum_{\psi\ne\psi_0}
\tau_p(\psi)\overline{\psi(A)}\psi(B)
=
-e_p(A\bar B)-\frac1{p-1}.
}
\tag{579.5}
\]

This was independently checked for 296 `(p,A,B)` states. The correction is power-small and the physical reciprocal phase survives with coefficient one.

Hence no proof can obtain the missing K-power merely by saying that the full primitive root numbers are orthogonal. The prime/full-conductor face is an exact counterexample to that mechanism.

This does not prove the prime subfamily is large; it proves only that root-number reassembly itself is not a saving theorem.

### 8.3 Cross-j character groups do not line up

On the affine grid, changing j changes `q_j`, hence in the near-full conductor sector also changes the primitive conductor `d_j=q_j/S_j`.

The characters therefore live on different groups. There is no single character family over which the physical j-sum can use ordinary orthogonality.

Opening the j-square creates pairs of primitive characters on `d_1,d_2`; CRT can combine them only at product conductor roughly `d_1d_2`, while the physical determinant relation remains

\[
q_1b_2-q_2b_1=(N/e)h.
\]

Separate positive Cauchy/orthogonality then reconstructs the same positive product energy that Route236/514 already identified as critical. It does not yield a new K-power.

### 8.4 The physical box is too short for complete conductor orthogonality

Equation (579.4) gives a quantitative reason. Even the full two-dimensional affine box has cardinality `K^{2+o(1)}` while one primitive conductor has size `QK^{-o(1)}`. Completing either affine direction to the conductor would insert a polynomial factor much larger than the desired K-gain.

Thus near-full conductor is useful as a structural localization, not as an automatic orthogonality source.

---

## 9. Correct weighted affine mean-square target

For one dyadic principal joint cell, define

\[
W_S(q):=
\sum_{d|q\atop q/d\asymp S}w_q(d),
\qquad 0\le W_S(q)\ll S^{-2}N^{o(1)}.
\]

On an e-fibre, the natural conductor-selected affine mean square is schematically

\[
\boxed{
\mathcal M_{R,S,e}
:=
\sum_{a_0,c_0}
\sum_{k\asymp K_R}
\left|
\sum_{j\asymp Ke}
\mu(q_j)W_S(q_j)\beta_K(b_{j,k})W
\right|^2.
}
\tag{579.6}
\]

The outer-state count is `AR/e^2`; the inner length is `Ke`. Therefore

\[
\boxed{
\mathcal M_{R,S,e}^{triv}
\ll ARK^2S^{-4}N^{o(1)},
}
\tag{579.7}
\]

independent of e at fixed powers. The diagonal is only

\[
\ll (ARK/e)S^{-4}N^{o(1)}.
\]

Exactly as in Route244, random/diagonal scale is much stronger than necessary. It is sufficient to prove for any fixed `delta>0`

\[
\boxed{
\mathcal M_{R,S,e}
\ll ARK^{2-\delta}S^{-4}N^{o(1)}.
}
\tag{579.8}
\]

One outer Cauchy then gives

\[
\boxed{
\mathfrak D^{top}_{R,S,e}
\ll
\frac{HQR}{eS^2}K^{-\delta/2}N^{o(1)}.
}
\tag{579.9}
\]

Thus the new conductor coordinate does not change the analytic strength needed on the critical collar: any fixed K-power saving over the actual conductor-weighted affine trivial moment still suffices.

The theorem must retain the q-dependent conductor selector `W_S(q_j)`, the physical `mu(q_j)` sign, the true semiprime coefficient `beta_K`, fixed N, and the exact e-descended determinant. Replacing these by independent positive norms destroys the remaining structure.

---

## 10. Relation to G563's centered covariance

G563 already separates

\[
\beta_K=\lambda_K+\beta_K^\circ.
\]

G579's conclusion does not invalidate that split; it sharpens the surviving coordinate.

The next useful theorem may be stated on the centered packet

\[
\sum_{a_0,c_0,k}
\left|
\sum_j
\mu(q_j)W_S(q_j)\beta_K^\circ(b_{j,k})
\right|^2
\ll ARK^{2-\delta}S^{-4}N^{o(1)},
\]

plus the corresponding scalar weighted Möbius progression estimate.

But the actually weakest theorem can be linear/sign-sensitive and need not pass through this positive square. The important negative conclusion is that full-conductor root-number orthogonality does not supply the gain for free before that stage.

No low-conductor artifact has been reintroduced: on (579.3),

\[
d=QK^{-o(1)}
\]

lies a fixed positive power above Route236's

\[
D_{lin}=(Q/H)^{2/3}.
\]

The checker verifies the exponent separation across strict M1 samples.

---

## 11. Classification

- exact e/S algebraic transversality on `(N,q)=1`: **proved_lemma**;
- positive conductor partition identity and `S^{-2}` pointwise envelope: **proved_lemma as finite/multiplicative algebra**, while the full G564 physical Fourier transform remains project-candidate ancestry;
- joint principal envelope `HQR/(eS^2)`: **proved conditional on the G564 determinant-top component formula / strong candidate for parent promotion after the G564 audit gate**;
- critical collar `(R/Q)/(eS^2)=K^{-o(1)}`: **proved exponent ledger**;
- same formula copied verbatim to nonunit numerator g>1: **NOT CLAIMED / scope mismatch**;
- root-number/full-conductor automatic K-power gain: **refuted as a mechanism**;
- prime full-conductor reassembly identity: **proved_lemma / finite-verified**;
- conductor-weighted affine mean-square (579.8): **open theorem target**;
- M1: **OPEN**;
- binary Goldbach: **OPEN**.

---

## 12. Hash ledger

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- G579 task: `f0442dda1aa6a8291095da05f4c5c793285656fbd447a9ba34fc93b3b10c6261`
- G579 prompt: `fbe330cf5bf0db585cbbb9f4ebef8a6301dbb2062f4ab71418e446ac80341442`
- Route236: `323a04585bef8bf9891e0c295c712b2242c2bdf425124d9e5831aa6ab2c3de65`
- Route238: `f3115e779eb6b582dbe49cf7d201c880fa4447b4c8beacc4a2e2d487d10c9fda`
- Route244: `02bccfc0d6d082e06c55a4e7ad0debe6159d787e2c27cc91bc4f44001c4fe6d1`
- Route245 candidate: `efa01759b660c2db5f58745af2fb721a1486f77f3077564822be535d707fc0ca`
- G514 RESULT: `3aae7cb86f0c85bcd28249205529c1bdaa50a2babacdade41e0d89230d279bb6`
- G545 RESULT: `a22376b081aae2756c8645cad946b909deb9a2564def6fa4586683de0c318197`
- G560 RESULT: `0328c4ce3030c1b6d6717d94553ca39a7745d7c96142e6fef66da15bb93194e9`
- G563 RESULT: `584a9b3e454e69f7d3defa759b10c93ee956bcba56c5f4dc1d016ca558a6bd36`
- G564 RESULT: `8d28c64a94d0cac1706fcc5f007234a261d00749b9e266ed588964cafdccedab`
- initial checker hash: `dc3fbe1c15bf000ba8c19da16960d1a473eca93eca82c99ab3d823226ea48097`

`checker.py` output:

```text
conductor partition/envelope cases: 1018
joint e/S determinant-coordinate checks: 68504
prime full-conductor root-number identities: 296
ALL ASSERTIONS PASSED
```

The finite computation validates identities/bookkeeping only; it is not evidence for the missing infinite analytic mean-square theorem.
