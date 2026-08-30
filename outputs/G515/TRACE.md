# G515 TRACE — blind hostile duplicate of aggregate h-Poisson M2 reduction

Date: 2026-08-31
Durable child: `goldbach-g515-260830`
Logical session: `s_b879417e4ac0eba8ad6ebcc6`

## 0. Blindness discipline

Task G515 required a genuine blind reconstruction of the G493/Route218 material-frequency Poisson reduction.

Before the provisional freeze I did **not** read:

- `outputs/G493/RESULT.md` or TRACE;
- `synthesis/PARENT_ROUTE_218_*`;
- `synthesis/PARENT_ROUTE_220_*`.

The independent proof base before release was only:

- `00_RESEARCH_PROTOCOL.md`;
- `outputs/G475/RESULT.md` and `outputs/G475/TRACE.md`.

I independently derived the h-Poisson legality, short dual, exact divisor condition, resonance/no-resonance split, aggregate family count, Route125 prefactor ledger, and final closure deficit. I wrote these conclusions to `outputs/G515/PROVISIONAL.md`, reran the independent checker, and froze `PROVISIONAL.md` read-only **before** opening the blinded materials.

Frozen provisional SHA-256:

`947e2287dfab27922df0ea3d6d73f049beb66d5f02cfea265f2e1ab82dc74c84`.

Only after that freeze did I read G493 RESULT and Routes218/220.

## 1. G475 starting geometry

On the primitive balanced-M2 face,

\[
Q=N^{1/2},\qquad
P=N^{\beta/2},\qquad
H=N^{\beta-1/2},\qquad
\frac47<\beta<\frac7{12},
\]

with

\[
P^2=QH,
\qquad
L:=\frac QP=\frac PH=N^{(1-\beta)/2}.
\]

For distinct primes `p,q~P`, G475's reciprocal packet after additive reciprocity is

\[
S_{p,q}(-Nh)=
\sum_{d\asymp Q}^{(d,pq)=1}
\mu(d)w(d)e_{pq}(-Nh\bar d),
\]
with one original Route125 material-frequency prefactor `H^{-1}` outside the full nonzero smooth h-family.

Grouping `d mod q` and using Cauchy gives

\[
|S_{p,q}(-Nh)|^2\le p\,\mathcal V_{p,q,h}.
\]

For the off-diagonal write

\[
d_2=d+qr,
\qquad 0<|r|\ll L.
\]
Then, up to inherited smooth amplitudes,

\[
\mathcal V^{off}_{p,q,h}
=
\sum_{r,d}
\mu(d)\mu(d+qr)W
 e_p\!\left(-Nhr\overline{d(d+qr)}\right).
\]

The diagonal `r=0` has size `Q N^{o(1)}` for each `(p,q,h)`, so the aggregate diagonal scale is

\[
\boxed{\mathfrak D=P^2HQ\,N^{o(1)}}.
\]

## 2. Legality of Poisson in the material frequency h

Two points had to be checked rather than assumed.

### 2.1 Primitive numerator support does not roughen h

On the primitive G475 layer `(Nh,pq)=1`. Since

\[
H<P
\]
throughout the strip and `h` is a nonzero material frequency with `|h|\ll H`, no material h can be divisible by either `p` or `q`. Hence on a fixed primitive `(p,q)` layer the condition is simply `(N,pq)=1`; it is constant in h.

Thus no rough coprimality indicator in h obstructs Poisson.

### 2.2 The real reciprocity correction is H-smooth

For an off-diagonal pair `d,d+qr`, the archimedean reciprocity correction contributes a phase of the form

\[
e\!\left(\frac{Nhr}{p\,d(d+qr)}\right).
\]

Since `d(d+qr)\asymp N`, `p\asymp P`, and `|r|\ll L`, its h-frequency is

\[
\ll\frac{NL}{PN}=\frac LP=\frac1H.
\]

After scaling `h=Hx`, this factor has uniformly bounded derivatives of every fixed order. Therefore it is legitimately absorbed into the separated Route125 smooth h-amplitude.

Conclusion: **Poisson in the smooth material frequency h is source-algebraically legal before the second completion.**

## 3. Exact Poisson formula and short dual

Put

\[
D=d(d+qr).
\]

For a smooth amplitude `Psi(h/H)`, ordinary Poisson modulo p gives

\[
\sum_{h\in\mathbb Z}\Psi(h/H)e_p(-Nr\bar D\,h)
=
H\sum_{\substack{k\in\mathbb Z\\kD\equiv Nr\pmod p}}
\widehat\Psi(Hk/p).
\]

Hence the exact incidence is

\[
\boxed{p\mid F},
\qquad
\boxed{F:=Nr-kd(d+qr)}.
\]

Rapid Fourier decay restricts to

\[
|k|\ll \frac pH N^\varepsilon
=L N^\varepsilon
\]
with arbitrary-power tail after complete family restoration. Thus the dual is genuinely short:

\[
\boxed{K=p/H\asymp L}.
\]

The new Poisson factor is **H**, not `H/p`: the residue-class sum supplies the factor p when it enforces the congruence.

On the primitive off-diagonal, `|r|,|k|<p` up to the harmless `N^epsilon` truncation and `(N,p)=1`; the strict zero-dual `k=0` condition implies `p|Nr`, hence is absent except for the separately small fixed-target prime-divisor layers. It is never the main obstruction.

## 4. Independent F=0 resonance lemma

Before reading G493 I observed a simple consequence not needed for the main `L/H` ledger.

If the integer resonance holds,

\[
Nr=k d(d+qr),
\]
then necessarily

\[
d\mid Nr.
\]
Put

\[
g_d=(d,N).
\]
Because `gcd(d/g_d,N/g_d)=1`,

\[
\boxed{d/g_d\mid r}.
\]

Since `d\asymp Q` and `|r|\ll L`,

\[
\boxed{g_d\gg Q/L=P}.
\]

So the resonance is impossible on `(d,N)=1`, and in general lives only on large fixed-target-gcd d-layers.

The number of possible d in these layers is bounded by

\[
\sum_{g\mid N,\ g\gg P}\frac Qg
\ll \frac QP\tau(N)
=L N^{o(1)}.
\]

This blind lemma was finite-checked in `checker.py` before the comparison fence was lifted.

## 5. Post-blind comparison: G493 resonance parametrization

After the provisional freeze, G493 gives a complementary exact parametrization. Write

\[
g_1=(|k|,|r|),\qquad
k=g_1k_0,\qquad r=g_1r_0,
\qquad (k_0,r_0)=1.
\]

From `F=0`, G493 derives

\[
\boxed{k_0\mid N},
\qquad
\boxed{|r_0|\mid d^2},
\]

and then

\[
g_1=
\frac{Nr_0-k_0d^2}{k_0dq r_0},
\]
so g1 is uniquely determined by `(q,d,k0,r0)`.

I added these exact implications to the G515 checker after the blindness release; all finite resonance cases still pass.

### 5.1 Combined resonance refinement

The two exact descriptions combine cleanly.

- Independent G515: resonance d-values are restricted to only `L N^{o(1)}` possibilities by the large `(d,N)` condition.
- G493: for each `(q,d)`, there are only `N^{o(1)}` divisor choices `(k0,r0)` and at most one g1.

Therefore the number of `(q,d,k,r)` resonant quadruples is at most

\[
P\cdot L\,N^{o(1)}=Q N^{o(1)}.
\]

Restoring the unrestricted prime p-family and the h-Poisson factor H gives the strengthened bound

\[
\boxed{
\mathfrak E_{F=0}\ll HPQ\,N^{o(1)}.
}
\]

Compared with

\[
\mathfrak D=P^2HQ,
\]
this is a factor

\[
\boxed{P^{-1}N^{o(1)}}
\]
below diagonal scale.

Thus G493's published statement “F=0 is diagonal-sized” is safe but not sharp on this primitive G475 packet; the resonance is actually power-smaller after combining the exact fixed-target gcd consequence with its coprime `(k,r)` parametrization.

This refinement does not change the live obstruction, which is F!=0.

## 6. Nonresonant divisor incidence

For

\[
F\ne0,
\]
we have on the physical/short-dual support

\[
|F|\ll NLN^{o(1)}.
\]

For fixed `(q,d,r,k)`, the weighted number of primes `p\asymp P` dividing F is

\[
\sum_{p\asymp P,\ p\mid F}\log p
\ll \log|F|
=N^{o(1)}.
\]

The remaining families have power sizes

\[
q:P,\qquad d:Q,\qquad r:L,\qquad k:L,
\]
with Poisson amplitude H. Therefore

\[
\boxed{
\mathfrak E_{F\ne0}
\ll P Q H L^2N^{o(1)}.
}
\]

Divide by the diagonal aggregate:

\[
\frac{P Q H L^2}{P^2HQ}
=\frac{L^2}{P}
=\boxed{\frac LH}.
\]

Thus

\[
\boxed{
\mathfrak E_{F\ne0}
\ll \mathfrak D\frac LH N^{o(1)}.
}
\]

Since

\[
\frac LH=N^{1-3\beta/2},
\]
the energy remains above diagonal by exponent `1/7` at the lower M2 collar and `1/8` at the upper collar.

An equivalent count fixes p and uses the congruence as a nondegenerate linear condition on q modulo p; because q and p have comparable length, this again removes exactly one prime family, not two.

## 7. Exact outer-Cauchy ledger and the sqrt(H) miss

Let

\[
\mathfrak E=\sum_{p,q,h}\mathcal V_{p,q,h}.
\]

The complete outer family has size `P^2H`, and

\[
|S_{p,q}(-Nh)|^2\le p\mathcal V_{p,q,h}.
\]

Hence

\[
\sum_{p,q,h}|S_{p,q}(-Nh)|
\ll
(P^2H)^{1/2}(P\mathfrak E)^{1/2}N^{o(1)}.
\]

Using the dominant nonresonant incidence bound,

\[
\mathfrak E\ll P^2HQ\frac LH N^{o(1)}=P^2QLN^{o(1)},
\]
we obtain

\[
\sum_{p,q,h}|S_{p,q}(-Nh)|
\ll P^3Q^{1/2}N^{o(1)}.
\]

Since `P^2=QH`,

\[
P^3Q^{1/2}=Q^2H^{3/2}.
\]

The unnormalized Route125 target is `Q^2H`, so the exact present miss is

\[
\boxed{H^{1/2}}.
\]

Restoring the one original Route125 prefactor `H^{-1}` yields

\[
\boxed{Q^2H^{1/2}=N\sqrt H},
\]
still `sqrt(H)` above the critical N-scale.

The miss exponent is

\[
\boxed{\frac{\beta-1/2}{2}\in(1/28,1/24)}.
\]

This exactly matches the post-blind G493 and Route218/220 ledgers.

## 8. Minimal remaining gain

G493 expresses the outer-Cauchy reserve as

\[
m=\frac{3-5\beta}{4}.
\]

If aggregate energy is diagonal times `N^delta`, the final ratio is

\[
N^{-m+\delta/2+o(1)}.
\]

The absolute incidence bound has

\[
\delta_{inc}=1-\frac{3\beta}{2}.
\]

The gap to the closing condition is

\[
\delta_{inc}-2m
=\beta-\frac12
=\log_NH.
\]

Therefore the exact next theorem target is an extra

\[
\boxed{H N^\eta}
\]
energy saving, for any fixed eta on a compact M2 strip:

\[
\boxed{
\mathfrak E_{F\ne0}
\ll
PQL^2N^{-\eta}.
}
\]

Square-root cancellation in either remaining length-L arithmetic direction is stronger than needed. Replacing `L^2` by `L^{3/2}` gives energy excess `sqrt(L)/H=N^m` and final saving `N^{-m/2}`, with worst endpoint room `N^{-1/96}`.

## 9. Route125 prefactor and smooth-tail audit

1. There is exactly one inherited material-frequency prefactor `H^{-1}`. It is not altered by the new h-Poisson algebra and is restored only after the unnormalized family estimate.
2. The h-Poisson transformation contributes H, not H/p.
3. The archimedean reciprocity factor is H-smooth and causes no polynomial derivative loss.
4. The short dual has length p/H=L; for every A, the tail beyond `L N^epsilon` is `O_A(N^{-A})` after choosing sufficient Fourier decay, even after every polynomial-size physical family is restored.
5. Prime logarithmic weights are absorbed at power scale; after `p|F!=0`, their total divisor weight is only `O(log|F|)`.
6. The zero material mode remains a separately handled principal component and is not introduced into the nonzero smooth packet by the Poisson step.
7. All statements here are component-level statements for the primitive balanced G475 M2 face. No nonprimitive lift, whole-M2, H5, or Goldbach conclusion is silently attached.

## 10. Blind comparison verdict

### Exact agreement with G493 / Routes218 and 220

The frozen blind reconstruction independently reproduces:

- legality of h-Poisson before the second completion;
- dual length `K=L`;
- exact condition `p|Nr-kd(d+qr)`;
- harmless exact resonance;
- nonresonant energy `P Q H L^2`;
- excess `L/H` above diagonal;
- final `sqrt(H)` miss;
- need for an additional H-sized energy cancellation;
- no M2 deletion and Goldbach OPEN.

### Additional hostile refinement

The blind lemma

\[
d/\gcd(d,N)\mid r
\]
was not used in G493's stated resonance count. Combining it with G493's exact `(k0,r0)` parametrization improves the F=0 aggregate from merely diagonal-sized to

\[
HPQ N^{o(1)}=\mathfrak D\,P^{-1}N^{o(1)}.
\]

This strengthens, rather than undermines, the parent-safe conclusion: **only F!=0 remains quantitatively relevant.**

## 11. Reproducibility and hashes

Independent checker after final post-blind augmentation verifies:

- 901 exact rational beta cells;
- 706,574 modular instances of `kD=Nr (mod p)` iff `p|Nr-kD`;
- 1,557 exact finite F=0 resonances, including both `d/gcd(d,N)|r` and the post-blind `k0|N`, `r0|d^2` parametrization.

All assertions pass.

Source hashes:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- task G515: `829b53e9d4b44199214e0ff64873994c320b56a6d7d9dac0e23aebc4e735cad8`
- G475 RESULT: `69a75bcb5f68dcb2d60341e48f0996422f7e606283cf97341d5aefe8faabef62`
- frozen blind PROVISIONAL: `947e2287dfab27922df0ea3d6d73f049beb66d5f02cfea265f2e1ab82dc74c84`
- G493 RESULT opened only post-freeze: `190070563f96a7a44c7508088fe54b576e0339bfdae746d64ec697e37aeefa20`
- Route218 opened only post-freeze: `2d7124e02209cf6ef2af2fe83d549b0efa7401f293310083c1a2066fcf942096`
- Route220 opened only post-freeze: `ed113e081716b1f7a9725cdc702c779fd4bee79837868144c10f5cd9716e514b`

No Lean/lake. No push. All G515 writes are confined to `outputs/G515`.
