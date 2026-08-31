# G564 TRACE — simultaneous primitive-conductor / determinant-quotient transform

Date: 2026-08-31
Logical Local Shell session: `s_f1ec6a54c49479c42d01dd07`

## 0. Scope and infrastructure

Task: derive, if possible, one exact M1 transform which retains both the primitive conductor coordinate from Route236 and the determinant quotient/affine coordinate from Route238/G549, without double counting or an illegal post-hoc component intersection.

The task is not blind. Read:
- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G564.md`;
- Parent Route236;
- Parent Route238;
- G514 RESULT;
- G533 RESULT;
- G545 RESULT;
- G549 RESULT.

No Lean/lake. No push. Intentional writes only under `outputs/G564/`.

The requested inherited durable child id was not present in the current LWS registry. An attempted bind of `goldbach-g564-260830` returned `unknown child dispatch`. This is the same infrastructure state already recorded by recent G549. The Local Shell logical session and Goal plan remain durable; the missing child-dispatch record is not fabricated.

## 1. Starting geometry

Use the certified M1 notation
\[
Q=N^{1/2},\qquad H=N^{\beta-1/2},\qquad K\le H,
\]
with
\[
u=pt_1t_2,\qquad t_2\asymp H/K,\qquad pt_1\asymp QK.
\]
Route236 acts before physical reassembly by grouping characters according to their true primitive conductor. Route238/G549 instead first reassemble the physical reciprocal kernel and then use a second Poisson/divisor switch to expose
\[
ab-qr=N.
\]
The apparent problem is therefore that the two coordinates live on opposite sides of an exact Fourier reassembly.

## 2. Exact numerator-gcd descent first

To retain all nonunit numerator layers, do not start by assuming `(h,q)=1`.

For a squarefree physical modulus `q`, let
\[
g=(h,q),\qquad q=gm,\qquad h=gh_0.
\]
On the exact gcd layer,
\[
(g,m)=1,\qquad (h_0,m)=1,
\]
and the phase descends exactly to
\[
 e_m(Nh_0\bar u).
\]
The physical sign is still `mu(q)=mu(g)mu(m)`. The dual Poisson length after this descent is governed by
\[
\frac{H/g}{m}=\frac Hq,
\]
so the physical dual variable still has length `~Q/H`, uniformly in `g`.

This exact-gcd decomposition avoids the noncanonical problem of trying to attach a primitive conductor to the artificial all-residue `g=1` inclusion-exclusion extension used in one version of the G514 proof.

## 3. Primitive-conductor component before Poisson

Write the descended squarefree modulus as
\[
m=ds,
\]
where `d` is the true primitive conductor and `s` the inducing cofactor. Let `psi mod d` be primitive and let `chi_{psi,s}` be its character induced to `m`.

For fixed `u`, define the conductor-`d` component of the exact-gcd kernel by
\[
F_{g;m,d}(x;u)
:=
\frac{\mu(q)}{\phi(m)}
\sum_{\psi\bmod d}^{*}
\tau_m(\chi_{\psi,s})
\overline{\chi_{\psi,s}(Nx)}\chi_{\psi,s}(u).
\]
On the exact gcd layer `x=h_0` is a unit modulo `m`; the inducing-cofactor masks are therefore present exactly rather than silently discarded.

Using the G545-audited induced Gauss identity
\[
\tau_m(\chi_{\psi,s})
=
\mu(s)\psi(s)\tau_d(\psi),
\]
and `mu(q)=mu(g)mu(d)mu(s)`, this becomes
\[
F_{g;m,d}(x;u)
=
\frac{\mu(g)\mu(d)}{\phi(m)}
\sum_{\psi\bmod d}^{*}
\psi(su)\overline{\psi(Nx)}\tau_d(\psi).
\]
Summing over all `d|m` reconstructs the exact physical reciprocal kernel on the exact gcd layer.

## 4. Periodic Fourier transform of one conductor block

Let
\[
\widehat F_{g;m,d}(\ell;u)
:=
\sum_{x\bmod m}F_{g;m,d}(x;u)e_m(-x\ell).
\]
For the induced conjugate character, the generalized Gauss coefficient gives
\[
\sum_{x\bmod m}\overline{\chi_{\psi,s}(x)}e_m(-x\ell)
=
c_s(\ell)\overline{\psi(s)}\psi(-\ell)\tau_d(\bar\psi),
\]
where `c_s` is the Ramanujan sum. Since
\[
\tau_d(\psi)\tau_d(\bar\psi)=\psi(-1)d,
\]
the signs cancel and one obtains the exact formula
\[
\boxed{
\widehat F_{g;m,d}(\ell;u)
=
\mu(g)\mu(d)
\frac{d\,c_s(\ell)}{\phi(m)}
\Pi_d(u\ell\bar N),
}
\tag{564.1}
\]
where
\[
\Pi_d(C):=\sum_{\psi\bmod d}^{*}\psi(C)
\]
is the primitive-character projector, with Dirichlet-character zero convention on nonunits.

For squarefree `d`,
\[
\Pi_d(C)
=
\sum_{e\mid d\atop C\equiv1\pmod e}
\mu(d/e)\phi(e).
\]
Thus (564.1) retains simultaneously:
- the exact numerator gcd `g`;
- descended physical modulus `m=q/g`;
- primitive conductor `d`;
- inducing cofactor `s=m/d`;
- physical dual frequency `ell`.

Smooth Poisson gives
\[
\sum_{h_0}F_{g;m,d}(h_0;u)W(gh_0/H)
=
\frac{H}{gm}
\sum_{\ell}
\widehat W^{\sharp}\!\left(\frac{H\ell}{gm}\right)
\widehat F_{g;m,d}(\ell;u),
\]
so `|ell|~Q/H` independently of the gcd layer.

## 5. Exact conductor-to-Ramanujan reassembly identity

Put
\[
C\equiv u\ell\bar N\pmod m.
\]
Multiplication by the fixed unit `u/N` preserves gcds with every divisor of `m`, hence `c_{m/d}(ell)=c_{m/d}(C)`.

The key identity is
\[
\boxed{
\sum_{d\mid m}
\mu(d)d\,c_{m/d}(C)\Pi_d(C)
=
\mu(m)\phi(m)c_m(C-1).
}
\tag{564.2}
\]
This is multiplicative in `m`. At one prime `p|m` there are two conductor states:

- `p` in the inducing cofactor: contribution `c_p(C)`;
- `p` in the primitive conductor: contribution `-p Pi_p(C)`.

Their sum equals `-(p-1)c_p(C-1)`, which is the local factor of the right side. This proves (564.2) prime by prime.

`checker.py` verifies (564.2) exactly on tens of thousands of squarefree-modulus/residue cases, including nonunit `C`.

After division by `phi(m)`, (564.2) is exactly the finite Fourier transform of the physical exact-gcd unit kernel. Therefore this is a genuine simultaneous transform, not a heuristic comparison between two unrelated decompositions.

## 6. Determinant top face and a positive partition of unity

The determinant top face is
\[
\boxed{m\mid u\ell-N.}
\tag{564.3}
\]
Then `C=1 mod m`. Since `(N,m)=1`, (564.3) also forces `(u\ell,m)=1`; therefore every inducing-cofactor mask is automatically satisfied on this face.

On (564.3),
\[
c_s(\ell)=\mu(s),
\qquad
\Pi_d(1)=\phi^*(d),
\]
where `phi^*(d)` is the number of primitive characters modulo `d` (`phi^*(1)=1`). Hence one conductor slice contributes
\[
\widehat F_{g;m,d}^{top}
=
\mu(q)\frac{d\phi^*(d)}{\phi(m)}.
\]
The total top-face Fourier coefficient is
\[
\mu(q)\phi(m),
\]
because
\[
\boxed{
\sum_{d\mid m}d\phi^*(d)=\phi(m)^2.
}
\tag{564.4}
\]
For squarefree `m`, (564.4) is again local:
\[
1+p(p-2)=(p-1)^2.
\]

Therefore define
\[
\boxed{
w_m(d):=
\frac{d\phi^*(d)}{\phi(m)^2}.
}
\tag{564.5}
\]
Then
\[
\boxed{w_m(d)\ge0,\qquad \sum_{d\mid m}w_m(d)=1.}
\tag{564.6}
\]
This is the missing compatibility statement: **on the determinant top face, primitive conductor and determinant quotient coexist with an exact positive one-count partition.** No cancellation between different conductor blocks is needed to reconstruct that face.

This positivity is special to `C=1`. Off the determinant top face the two local conductor states generally have opposite signs; no analogous positive conductor partition is available there. The new gain must not be promoted to the whole M1 packet.

## 7. Recover the determinant quotient

On (564.3), set
\[
a=\ell t_2,
\qquad
b=pt_1,
\qquad
r=\frac{ab-N}{m}.
\]
Then exactly
\[
\boxed{ab-mr=N.}
\tag{564.7}
\]
The first-row scales remain
\[
a\asymp Q/K,\qquad b\asymp QK.
\]
For the principal numerator layer `g=1`, `m=q~Q` and (564.7) is exactly the Route238/G549 determinant coordinate.

For a nonunit numerator layer `g>1`, `m=q/g~Q/g` and the exact quotient satisfies `|r|<<Qg`; this is the G514 descended determinant rectangle. Thus nonunit numerator layers are retained rather than suppressed.

The dual zero `ell=0` cannot lie on (564.3) for `m>1` because `(N,m)=1`. The separate `r=0` face forces `ab=N` and remains the already-small fixed-target divisor face.

## 8. New automatic inducing-cofactor saving

Let
\[
S:=m/d
\]
be the inducing cofactor. From (564.5), using `phi(m)=phi(d)phi(S)`,
\[
\begin{aligned}
w_m(d)
&=
\frac{d\phi^*(d)}{\phi(d)^2}\frac1{\phi(S)^2}\\
&\le
\frac1{\phi(S)^2}
\ll S^{-2}N^{o(1)}.
\end{aligned}
\tag{564.8}
\]
The number of divisor choices is only `N^{o(1)}`, so on any dyadic inducing-cofactor block `S~S_0`,
\[
\boxed{
\sum_{m/d\asymp S_0}w_m(d)
\ll S_0^{-2}N^{o(1)}.
}
\tag{564.9}
\]

This is a genuine fixed-power deletion on the determinant top face whenever the inducing cofactor is a fixed power.

### Principal `g=1` face combined with Route238 counting

Route238's elementary count gives, at power scale, on `|r|~R`,
\[
\mathfrak D_R\ll HQRN^{o(1)}.
\]
The exact-gcd top-face normalization has an extra harmless factor `phi(q)/q<=1`, and the conductor weight is scalar and nonnegative. Hence
\[
\boxed{
\mathfrak D_{R,S}^{top}
\ll
HQR\,S^{-2}N^{o(1)}.
}
\tag{564.10}
\]
If
\[
R=QK^{-\sigma},
\qquad
S=K^{\rho},
\]
with fixed nonnegative `sigma,rho`, then
\[
\boxed{
\frac{\mathfrak D_{R,S}^{top}}{Q^2H}
\ll
K^{-(\sigma+2\rho)}N^{o(1)}.
}
\tag{564.11}
\]
Thus any fixed positive `sigma+2rho` is subcritical.

The two-coordinate fixed-power-critical survivor is therefore confined to
\[
\boxed{
R=QK^{-o(1)},
\qquad
S=(q/d)=K^{o(1)}.
}
\tag{564.12}
\]
Equivalently,
\[
\boxed{d=qK^{-o(1)}}
\]
on the principal determinant survivor.

This is strictly sharper than merely saying `d>=D_lin` and `R=QK^{-o(1)}` separately.

## 9. Relation to Route236 frontier

Route236's linear-conductor frontier is
\[
D_{lin}=(Q/H)^{2/3}.
\]
On an exact nonunit gcd layer `m=q/g`, material support gives `g<=H N^{o(1)}`, hence
\[
m\gg Q/H\,N^{-o(1)}.
\]
On the determinant survivor (564.12), `d=m/S` with `S=K^{o(1)}`. Therefore
\[
\frac d{D_{lin}}
\gg
\frac{(Q/H)^{1/3}}{K^{o(1)}}.
\]
On every compact fixed-power M1 cell this is a fixed positive power. So the genuinely compatible determinant survivor is automatically in the **near-full/high-conductor** region, far above the old Route236 low-conductor wall.

This explains why directly intersecting Route236's low-`d` deletion with Route238's high-`r` survivor never found a closing region: the determinant top face itself heavily suppresses proper inducing cofactors and leaves almost-full conductor.

## 10. Nonunit numerator and exceptional layers

- Exact numerator gcd `g` is retained from the start. The joint Fourier identity is applied to the descended squarefree modulus `m=q/g`.
- The common physical sign `mu(q)` survives on the determinant top face; the weights `w_m(d)` are nonnegative and sum to one.
- Inducing-cofactor masks `(u,S)=1` are automatic on the top face because `m|u ell-N` and `(N,m)=1`.
- Principal conductor `d=1` is included with weight `1/phi(m)^2`, hence is extremely small on the top face.
- Squarefree physical moduli imply squarefree descended moduli and squarefree primitive conductors. Prime-power conductor layers and conductor `4` are absent here, as in G545.
- If `m` contains `2`, then `phi^*(d)=0` whenever `2|d`; the positive partition automatically assigns the prime `2` to the inducing cofactor, consistent with the absence of a primitive conductor `2` character.
- Off-top Ramanujan/projector faces remain part of the exact transform. Their conductor coefficients are signed and can be critical; (564.8) is **not** asserted for them.

## 11. Hostile prime-modulus guardrail

If the descended modulus `m=p` is prime, the determinant top weights are
\[
w_p(1)=\frac1{(p-1)^2},
\qquad
w_p(p)=\frac{p(p-2)}{(p-1)^2}=1+O(p^{-2}).
\]
Thus essentially all determinant mass lies in the full primitive conductor `d=p`.

So the new transform does not manufacture a false global saving: the prime-modulus/full-conductor/high-`r` family survives almost unchanged. This is consistent with G514's prime-`q` guardrail and with G549's high-quotient obstruction.

## 12. Checker

`outputs/G564/checker.py` verifies exactly:

1. the global identity (564.2) on all residue classes, including nonunits, for many squarefree `m`;
2. positivity and exact normalization of (564.5)--(564.6);
3. the `S^{-2}` envelope;
4. the joint `K^{-(sigma+2rho)}` exponent ledger;
5. the fixed-power separation of the compatible survivor from `D_lin`.

Latest run passes.

## 13. Classification

**PROVED STRUCTURAL REDUCTION / NEW EXACT COMPATIBILITY TRANSFORM.**

The transforms are not genuinely incompatible. They become compatible if the physical packet is first partitioned by exact numerator gcd and the conductor decomposition is carried through the periodic Fourier transform before the determinant top face is selected.

The new theorem does **not** close M1. It sharpens the maintained determinant survivor to a two-coordinate collar:
\[
R=QK^{-o(1)},
\qquad
(q/d)=K^{o(1)},
\]
with all fixed-power proper inducing-cofactor sectors automatically negligible on the determinant top face.

The remaining hard component is therefore the near-full-conductor, high-quotient affine/determinant packet already represented by the hostile prime-modulus/full-conductor case. G549's need for cancellation in the short affine packet remains.

M1 remains OPEN. Binary Goldbach remains OPEN.
