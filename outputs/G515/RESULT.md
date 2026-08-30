# G515 RESULT — blind hostile duplicate of G493 aggregate h-Poisson M2 reduction

## Verdict

**PASS, with one favorable resonance refinement. Goldbach remains OPEN.**

Before reading G493, Route218, or Route220, G515 independently reconstructed the G475 aggregate material-frequency argument and froze `PROVISIONAL.md` read-only. The blind derivation reproduces the central G493 reduction exactly:

\[
Q=N^{1/2},\qquad
P=N^{\beta/2},\qquad
H=N^{\beta-1/2},\qquad
L=Q/P=P/H,
\qquad \frac47<\beta<\frac7{12}.
\]

Poisson summation in the **smooth material frequency h** is legal before the second completion. It creates a short dual

\[
\boxed{|k|\ll (p/H)N^{o(1)}=L N^{o(1)}}
\]

and the exact prime-divisor incidence

\[
\boxed{p\mid Nr-kd(d+qr)}.
\]

For the nonresonant integer

\[
F:=Nr-kd(d+qr)\ne0,
\]
absolute divisor switching removes one full prime family and gives aggregate energy

\[
\boxed{
\mathfrak E_{F\ne0}\ll P Q H L^2N^{o(1)}
=\mathfrak D\frac LH N^{o(1)},
}
\]

where

\[
\mathfrak D=P^2HQ
\]

is the diagonal aggregate. Thus the remaining energy excess is exactly

\[
\boxed{L/H=N^{1-3\beta/2}}.
\]

After the exact G475 outer Cauchy ledger, this becomes the final physical miss

\[
\boxed{H^{1/2}=N^{(\beta-1/2)/2}},
\]

with exponent between `1/28` and `1/24`. Restoring the original Route125 `H^{-1}` prefactor leaves

\[
N\sqrt H,
\]

not a closing estimate.

So G515 independently **reproduces rather than refutes** the G493/Route218 conclusion. The next theorem still needs an additional `H N^eta` energy cancellation. A square-root saving in one remaining length-L arithmetic direction is stronger than necessary and would give worst final room `N^{-1/96}` near `beta=7/12`.

## Blindness certificate

Before the provisional freeze, G515 read only:

- `00_RESEARCH_PROTOCOL.md`;
- G475 RESULT/TRACE.

It did not read G493, Route218, or Route220.

The independent conclusions were written to

`outputs/G515/PROVISIONAL.md`

and frozen read-only with SHA-256

`947e2287dfab27922df0ea3d6d73f049beb66d5f02cfea265f2e1ab82dc74c84`.

Only then were the blinded comparison materials opened.

## h-Poisson legality audit

The key legality checks both pass.

### Primitive support is constant in h

On the primitive G475 layer `(Nh,pq)=1`. Since `H<P` and material frequencies are nonzero with `|h|\ll H`, no such h is divisible by `p` or `q`. Once `(N,pq)=1` is fixed, there is no rough h-coprimality coefficient.

### Reciprocity correction is H-smooth

For an off-diagonal pair `d,d+qr`, the real reciprocity correction has h-frequency

\[
\ll \frac{N|r|}{p\,d(d+qr)}
\ll\frac LP=\frac1H.
\]

Thus after scaling h by H it has bounded derivatives and is a legal part of the smooth Route125 amplitude.

Consequently ordinary Poisson summation in h is valid without Fourier-transforming the Möbius coefficient in d.

## Exact dual formula

Put

\[
D=d(d+qr).
\]

On a separated smooth packet,

\[
\sum_h\Psi(h/H)e_p(-Nr\bar D\,h)
=
H\sum_{\substack{k\in\mathbb Z\\kD\equiv Nr\pmod p}}
\widehat\Psi(Hk/p).
\]

Hence

\[
\boxed{p\mid F},
\qquad
F=Nr-kD=Nr-kd(d+qr).
\]

Rapid decay gives

\[
|k|\ll (p/H)N^\varepsilon=L N^\varepsilon
\]

with arbitrary-power tails after complete family restoration.

The transform contributes `H`, not `H/p`; the residue sum supplies the compensating factor p when it enforces the congruence.

## F=0 resonance audit

The exact resonance is harmless. G515 independently found the useful implication

\[
Nr=kd(d+qr)
\Longrightarrow
\boxed{\frac d{(d,N)}\mid r}.
\]

Since `d\asymp Q` and `|r|\ll L`, this forces

\[
\boxed{(d,N)\gg Q/L=P}.
\]

Thus F=0 is impossible on `(d,N)=1` and is confined to large fixed-target gcd layers.

After the blindness release, G493 supplied the complementary exact parametrization

\[
k=gk_0,\qquad r=gr_0,\qquad (k_0,r_0)=1,
\]

with

\[
\boxed{k_0\mid N},
\qquad
\boxed{|r_0|\mid d^2},
\]

and g uniquely determined by `(q,d,k_0,r_0)`.

Combining the two exact descriptions sharpens G493's coarse diagonal-sized resonance estimate. The large-gcd condition leaves only

\[
L N^{o(1)}
\]

possible d-values. For each `(q,d)`, the divisor choices `(k_0,r_0)` are `N^{o(1)}` and g is unique. Therefore the resonant `(q,d,k,r)` family has size

\[
Q N^{o(1)}.
\]

Restoring the unrestricted p-family and h-Poisson factor gives

\[
\boxed{
\mathfrak E_{F=0}\ll HPQ N^{o(1)}
=\mathfrak D\,P^{-1}N^{o(1)}.
}
\]

So the exact resonance is in fact **power-smaller than diagonal** on the primitive G475 packet. This strengthens but does not change G493's main conclusion: F!=0 is the only live quantitative obstruction.

## F!=0 incidence count

For the short dual,

\[
|F|\ll NLN^{o(1)}.
\]

For fixed `(q,d,r,k)`, the weighted number of primes `p\asymp P` dividing nonzero F is only

\[
\sum_{p\mid F,\,p\asymp P}\log p
\ll\log|F|=N^{o(1)}.
\]

The remaining families have sizes

\[
q:P,\qquad d:Q,\qquad r:L,\qquad k:L,
\]

and h-Poisson contributes H. Hence

\[
\boxed{
\mathfrak E_{F\ne0}\ll P Q H L^2N^{o(1)}.
}
\]

Since

\[
\mathfrak D=P^2HQ,
\qquad P=HL,
\]

we get

\[
\boxed{
\mathfrak E_{F\ne0}/\mathfrak D
\ll L/H.
}
\]

Equivalently, one may leave p free and use the incidence as a nondegenerate linear condition on q modulo p; this again removes only one prime family. There is no hidden second P-saving.

## Outer Cauchy and final miss

From G475,

\[
|S_{p,q}(-Nh)|^2\le p\mathcal V_{p,q,h}.
\]

Global Cauchy over the `P^2H` outer family gives

\[
\sum_{p,q,h}|S_{p,q}(-Nh)|
\ll
(P^2H)^{1/2}(P\mathfrak E)^{1/2}N^{o(1)}.
\]

Insert

\[
\mathfrak E\ll P Q H L^2N^{o(1)}.
\]

Then

\[
\sum_{p,q,h}|S_{p,q}(-Nh)|
\ll P^3Q^{1/2}N^{o(1)}
=Q^2H^{3/2}N^{o(1)}.
\]

The unnormalized Route125 target is `Q^2H`, so the precise miss is

\[
\boxed{\sqrt H}.
\]

After the original and only Route125 frequency prefactor `H^{-1}`,

\[
\boxed{Q^2\sqrt H=N\sqrt H}.
\]

Thus no accidental prefactor has been dropped: the argument is genuinely short by exactly a further `H^{1/2}` at the final level.

## Minimal new theorem target

Write

\[
m=\frac{3-5\beta}{4}.
\]

If the aggregate energy is diagonal times `N^delta`, G475's outer Cauchy gives final ratio

\[
N^{-m+\delta/2+o(1)}.
\]

The absolute incidence count has

\[
\delta_{inc}=1-\frac{3\beta}{2}.
\]

The exact gap to closure is

\[
\delta_{inc}-2m
=eta-\frac12
=\log_NH.
\]

Therefore a sufficient next estimate is

\[
\boxed{
\mathfrak E_{F\ne0}
\ll
PQL^2N^{-\eta}
}
\]

for some fixed `eta>0` on a compact M2 strip—equivalently an additional

\[
\boxed{H N^\eta}
\]

saving over the current incidence bound.

A stronger square-root saving in one L-direction,

\[
P Q H L^{3/2}N^{o(1)},
\]

gives final saving `N^{-m/2}` and worst endpoint room `N^{-1/96}`.

## Smooth tails and component scope

- The dual tail `|k|>LN^epsilon` is arbitrary-power negligible by smooth Fourier decay.
- The real reciprocity phase has no positive derivative loss after h/H scaling.
- Prime logarithmic weights cost only `N^{o(1)}` and the F!=0 p-divisor weight is `O(log|F|)`.
- Zero material frequency is a separate principal component and is not part of this smooth nonzero packet.
- This is only the primitive balanced G475 M2 component. It does not attach nonprimitive small lifts, whole M2, H5, or Goldbach.

## Blind comparison with G493 / Routes218 / 220

**Exact independent agreement:**

1. h-Poisson is legal;
2. dual length is `L`;
3. incidence is `p|Nr-kd(d+qr)`;
4. F=0 is harmless;
5. F!=0 energy is `P Q H L^2`;
6. energy excess is `L/H`;
7. final miss is `sqrt(H)`;
8. an additional H-sized energy gain is sufficient;
9. no current closure of primitive M2 is obtained.

**Additional G515 refinement:** combining the blind large-`(d,N)` resonance lemma with G493's coprime `(k,r)` parametrization improves the F=0 bound from merely diagonal-sized to `P^{-1}` times diagonal.

This refinement is local to the resonance and does not improve the F!=0 wall.

## Reproducibility

`outputs/G515/checker.py` verifies:

- 901 rational beta cells and every scale identity;
- exact `L/H` and `sqrt(H)` exponent ledgers;
- 706,574 finite modular instances of
  \[
  kD\equiv Nr\pmod p
  \iff
  p\mid Nr-kD;
  \]
- 1,557 exact F=0 cases, including
  \[
  d/(d,N)\mid r,
  \qquad k_0\mid N,
  \qquad r_0\mid d^2.
  \]

All assertions pass.

Source hashes and the complete blindness chronology are preserved in `TRACE.md`.

## Goldbach

**OPEN.** G515 hostile-certifies the G493 aggregate h-Poisson reduction and slightly sharpens its exact-resonance ledger. It does not prove the additional H-sized cancellation, primitive M2 deletion, H5, or binary Goldbach.
