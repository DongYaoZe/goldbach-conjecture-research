# G515 PROVISIONAL — blind reconstruction of aggregate h-Poisson on the G475 M2 energy

Date: 2026-08-31
Blindness status: **written before reading G493, Route218, or Route220**.

## Verdict

Starting only from G475, the aggregate smooth-`h` Poisson step is **legal** on the primitive balanced-M2 packet, and it gives a real improvement over treating the material frequencies independently. It does **not** close M2.

The exact short dual has length
\[
K\asymp \frac pH=\frac PH=L,
\qquad
L:=\frac QP=\frac PH=N^{(1-\beta)/2},
\]
and the Poisson congruence is
\[
\boxed{p\mid Nr-kd(d+qr)}.
\]
For nonzero
\[
F:=Nr-kd(d+qr),
\]
the prime `p~P` must divide a fixed nonzero integer of size `N^{1+o(1)}L`, so its weighted multiplicity is only `N^{o(1)}`. This saves one complete prime family, but the remaining `(q,d,r,k)` family leaves the aggregate off-diagonal energy larger than diagonal size by
\[
\boxed{\frac LH=N^{1-3\beta/2}}.
\]
After the final Cauchy step this becomes an unavoidable present bound
\[
\boxed{\sqrt H=N^{(\beta-1/2)/2}}
\]
above the Route125 closure scale.

The integer resonance `F=0` is not the obstruction: it forces a large fixed-target gcd `(d,N)\gg P` and is power-smaller than the diagonal energy.

Therefore blind G515 reproduces the claimed **`L/H` energy excess and final `sqrt(H)` miss** rather than refuting them. Goldbach remains OPEN.

## 1. Starting packet from G475 only

G475 supplies the primitive balanced-M2 scales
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
For distinct primes `p,q~P`, the hard reciprocal packet is
\[
S_{p,q}(-Nh)
=\sum_{d\asymp Q}^{(d,pq)=1}
\mu(d)w(d)e_{pq}(-Nh\bar d),
\]
with the original Route125 material-frequency prefactor `H^{-1}` outside the complete `h` family.

G475's residue-class energy before the second prime completion is
\[
|S_{p,q}(-Nh)|^2\le p\,\mathcal V_{p,q,h},
\]
where, writing `d_2=d+qr`,
\[
\mathcal V_{p,q,h}
=\sum_{|r|\ll L}\sum_{d\asymp Q}
\mu(d)\mu(d+qr)W_{p,q,r,d}(h)
 e_p\!\left(-Nh r\overline{d(d+qr)}\right).
\]
The `r=0` term is diagonal and has size `Q N^{o(1)}` per `(p,q,h)`.

## 2. Why Poisson in h is legal

There are two possible hidden obstructions: primitive numerator support and the archimedean reciprocity factor. Neither blocks the step.

First, on the primitive G475 layer `(Nh,pq)=1`. Since
\[
H<P
\]
throughout the M2 strip and material frequencies are nonzero with `|h|\ll H`, no such `h` can be divisible by `p` or `q`. Hence primitive numerator support is constant across the `h` interval once `(N,pq)=1` is fixed. There is no rough `1_{(h,pq)=1}` coefficient to spoil Poisson.

Second, the additive-reciprocity correction in the energy contributes an ordinary real phase of the form
\[
e\!\left(\frac{Nhr}{p\,d(d+qr)}\right).
\]
Its `h`-frequency is
\[
\ll \frac{NL}{PN}=\frac LP=\frac1H.
\]
Thus after scaling `h=Hx`, it and all inherited Route125 smooth weights have uniformly bounded derivatives. It can be absorbed into a smooth amplitude `\Psi_{p,q,d,r}(h/H)`.

Therefore the arithmetic `p`-phase may be Poisson-summed in `h` without freezing a rough coefficient.

## 3. Exact h-Poisson dual and divisor condition

Put
\[
D=d(d+qr).
\]
With Fourier convention absorbed into notation, Poisson modulo `p` gives
\[
\sum_h \Psi(h/H)e_p(-Nr\bar D\,h)
=
H\sum_{\substack{k\in\mathbb Z\\kD\equiv Nr\pmod p}}
\widehat\Psi\!\left(\frac{Hk}{p}\right).
\]
Hence the exact arithmetic condition is
\[
\boxed{p\mid F},
\qquad
\boxed{F:=Nr-kd(d+qr)}.
\]
Rapid decay of `\widehat\Psi` restricts, with an arbitrary fixed power-saving tail, to
\[
|k|\ll \frac pH N^\varepsilon
\asymp L N^\varepsilon.
\]
Thus the promised short dual is genuinely
\[
\boxed{K=p/H\asymp L}.
\]
The Poisson main factor is exactly `H`; there is no extra `1/p` loss after the residue sum enforces the congruence.

On the primitive off-diagonal layer `r\ne0`, `|r|<p`, `(N,p)=1`, and `|k|<p` on the short dual. Hence `k=0` cannot satisfy the congruence. The live dual is nonzero.

## 4. F=0 resonance

Suppose the integer itself vanishes:
\[
Nr=k d(d+qr).
\]
Then `d|Nr`. Put
\[
g=(d,N).
\]
Since `d/g` is coprime to `N/g`,
\[
\boxed{d/g\mid r}.
\]
Because `d\asymp Q` and `|r|\ll L`, this forces
\[
\boxed{g\gg Q/L=P}.
\]
So `F=0` can occur only on a large fixed-target gcd layer. In particular it is impossible when `(d,N)=1`.

The number of possible `d\asymp Q` on these layers is
\[
\ll \sum_{g\mid N,\ g\gg P}\frac Qg
\ll L\,\tau(N)
=N^{o(1)}L.
\]
For fixed `(d,r,k)`, the equality determines at most one integer
\[
q=\frac{Nr-kd^2}{kdr},
\]
so at most one admissible prime `q~P`. The prime `p~P` is unrestricted because every prime divides `F=0`.

After the Poisson factor `H`, the total resonance energy is therefore bounded by
\[
\mathcal E_{F=0}
\ll H\cdot P\cdot L\cdot L\cdot L\,N^{o(1)}
=HPL^3N^{o(1)}.
\]
The aggregate diagonal energy is
\[
\mathcal E_{\rm diag}\asymp P^2HQ.
\]
Using `Q=PL` and `P=LH`,
\[
\frac{\mathcal E_{F=0}}{\mathcal E_{\rm diag}}
\ll \frac{L^2}{P^2}N^{o(1)}
=H^{-2}N^{o(1)}.
\]
Thus the exact resonance is power-small and cannot explain the failure to close.

## 5. F!=0 divisor count

For the short dual and physical support,
\[
|F|\ll NLN^\varepsilon.
\]
If `F\ne0`, the weighted number of primes `p\asymp P` dividing `F` satisfies
\[
\sum_{p\asymp P\atop p\mid F}\log p
\ll \log|F|
\ll \log N=N^{o(1)}.
\]
Thus the congruence removes the full `p` family up to logarithms.

The remaining independent family sizes are:

- `q~P`: size `P` at logarithmic prime weight;
- `d~Q`: size `Q`;
- `r`: size `L`;
- short dual `k`: size `L`;
- Poisson factor: `H`.

Therefore
\[
\boxed{
\mathcal E_{F\ne0}
\ll HPQL^2N^{o(1)}.
}
\]
Against the diagonal aggregate
\[
\mathcal E_{\rm diag}\asymp P^2HQ,
\]
we get exactly
\[
\boxed{
\frac{\mathcal E_{F\ne0}}{\mathcal E_{\rm diag}}
\ll \frac{L^2}{P}N^{o(1)}
=\frac LH N^{o(1)}.
}
\]
Since
\[
\frac LH=N^{1-3\beta/2},
\]
this is a positive power throughout the whole M2 strip, from exponent `1/7` at `beta=4/7` down to `1/8` at `beta=7/12`.

Equivalently, one may sum over `p` freely and use the congruence, which is linear and nondegenerate in `q mod p`, to leave only `O(1)` possible `q` in its dyadic interval. This gives the same one-prime-family saving, not a second independent saving.

## 6. Final Cauchy and the sqrt(H) miss

Let
\[
\mathcal E:=\sum_{p,q}\sum_h\mathcal V_{p,q,h}.
\]
The complete `(p,q,h)` family has size `P^2H`. Since
\[
|S_{p,q}(-Nh)|^2\le p\mathcal V_{p,q,h},
\]
global Cauchy gives
\[
\sum_{p,q,h}|S_{p,q}(-Nh)|
\ll
(P^2H)^{1/2}(P\mathcal E)^{1/2}N^{o(1)}.
\]
Insert the dominant `F\ne0` bound
\[
\mathcal E\ll P^2HQ\frac LH N^{o(1)}
=P^2QLN^{o(1)}.
\]
Then
\[
\sum_{p,q,h}|S_{p,q}(-Nh)|
\ll P^3Q^{1/2}N^{o(1)}.
\]
Since `P^2=QH`,
\[
P^3Q^{1/2}=Q^2H^{3/2}.
\]
But the unnormalized Route125 target is `Q^2H`. Therefore the blind aggregate h-Poisson argument misses by exactly
\[
\boxed{H^{1/2}}.
\]
Restoring the original Route125 prefactor `H^{-1}` gives
\[
\boxed{Q^2H^{1/2}=N\sqrt H},
\]
still a factor `sqrt(H)` above the `N^{1-o(1)}` closure scale.

The miss exponent is
\[
\frac{\beta-1/2}{2}\in\left(\frac1{28},\frac1{24}\right).
\]

## 7. Prefactor and smooth-tail audit

1. **Original Poisson prefactor:** exactly one `H^{-1}` remains outside the material-frequency packet. It is restored only at the end.
2. **h-Poisson factor:** the new Poisson step contributes `H`, not `H/p`; the complete residue sum supplies the compensating factor `p` when the congruence is imposed.
3. **Prime weights:** logarithmic prime weights replace counting `P/log P` by `P` at power scale; for `F\ne0`, divisor support costs only `log|F|=N^{o(1)}`.
4. **Archimedean reciprocity phase:** its derivative is `O(H^{-1})` in `h`, so it remains in the smooth Poisson amplitude with uniform scaled derivatives.
5. **Dual tail:** for every `A`, `|k|>L N^\varepsilon` contributes `O_A(N^{-A})` after choosing enough integrations by parts. The total physical family has only polynomial size, so the tail is negligible to arbitrary power.
6. **Zero material frequency:** this is not part of the nonzero smooth material packet and remains a separately handled principal component, as in the G475/Route125 setup.
7. **Component scope:** this analysis is only the primitive balanced-M2 G475 packet. It does not silently attach nonprimitive numerator descent, other M2 residual cells, H5, or Goldbach.

## 8. Exact finite guardrail

`outputs/G515/checker.py`, written independently before opening the blinded materials, verifies:

- `P^2=QH`, `L=Q/P=P/H` and the exact exponent algebra;
- the `L/H` energy excess;
- the final `sqrt(H)` miss before and after the Route125 `H^{-1}` prefactor;
- in 706,574 finite modular instances, the equivalence between the short-dual residue condition and `p | Nr-kd(d+qr)`;
- in finite exact `F=0` instances, the resonance implication `d/gcd(d,N) | r` and hence the large-gcd constraint.

All assertions pass.

## Provisional classification

- legality of smooth-`h` Poisson before second completion: **proved_lemma on the primitive G475 packet**;
- short dual `K=p/H=L`: **proved_lemma**;
- exact condition `p | Nr-kd(d+qr)`: **proved_lemma / finite_verified**;
- `F=0` large-`(d,N)` resonance classification: **proved_lemma**;
- `F!=0` prime-divisor family count: **proved_lemma**;
- aggregate energy excess `L/H`: **proved exponent ledger**;
- final miss `sqrt(H)`: **proved exponent ledger**;
- this argument closes M2: **NO**;
- Goldbach: **OPEN**.
