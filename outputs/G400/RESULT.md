# G400 RESULT — blind hostile duplicate passes G395 and proves the symmetric T0 extension to beta<9/16

Date: 2026-08-30
Durable child: `goldbach-g400-260830`

## Verdict

**POSITIVE BLIND HOSTILE DUPLICATE.** G395's random-permutation first-crossing mechanism is correct on the requested primitive squarefree Route162 T0 ultra-smooth core. The exact selector probability, separation after fixing `s=omega(d)`, kappa factorization, coefficient norms, gcd restoration, composite-outer legality in Fouvry--Shparlinski Lemma 2.4, G381 bounded-variation/Abel weight transfer, complete q/frequency restoration, and fixed adversarial-N primitivity all survive hostile rederivation.

Moreover G400 independently proves the maximal-range optimization that Route165 listed only as a target:

\[
\boxed{
\frac{10}{19}<\beta<\frac9{16}
}
\]

for the **T0 ultra-smooth primitive squarefree shape itself**, using the symmetric first-crossing threshold

\[
\boxed{Y=N^{3/4-\beta}}
\]

and switching between the two asymmetric branches of Fouvry--Shparlinski Lemma 2.4 according to which of the two first-crossing factors is shorter.

The uniform root exponent is

\[
\boxed{
\mathcal T_{T0}(N)\ll N^{\beta+7/16+o(1)}.
}
\]

Hence the requested first post-BC strip

\[
\boxed{10/19<\beta<15/28}
\]

is independently certified with fixed power margin. Since Route162 says T0 is the only primitive-squarefree no-good survivor there, G395 has passed the required independent hostile duplication and is eligible for parent promotion on that strip.

Above `15/28`, removing T0 does **not** delete the other Route162 one-medium/upper/M1/M2 survivor shapes. This is not a whole-H5 theorem. Goldbach remains **OPEN**.

---

## 1. Blindness certificate

Before reading any G395 or Route165 material, G400 read only the allowed pre-G395 infrastructure: Routes153/156/158/162, G381/G386/G387, and primary Fouvry--Shparlinski 2011.

A complete blind provisional verdict was then written and frozen read-only.

Frozen `PROVISIONAL.md` SHA-256:

`6356e1c856f4d499ffcc18663d91f0c158c65894049b20d971e1da324c506f0d`

Only after that freeze were `outputs/G395/RESULT.md`, `outputs/G395/TRACE.md`, and Route165 opened for comparison.

The blind provisional already contained both conclusions ultimately retained here:

1. G395's requested `10/19<beta<15/28` T0 deletion is valid;
2. the same exact selector reaches T0 through `beta<9/16`.

---

## 2. Exact random-permutation first-crossing identity

Let squarefree

\[
u=\prod_{i=1}^k p_i,
\qquad k=\omega(u).
\]

Choose a uniformly random permutation of its prime factors, multiply successively, and stop when the running product first exceeds a fixed threshold `Y`. Let the first-crossing prefix be `d` and put `e=u/d`.

For a fixed divisor `d|u`, put

\[
s=\omega(d)
\]
and define

\[
\boxed{
c_Y(d)=\#\{p\mid d:d/p\le Y<d\}.
}
\]

The number of prime permutations whose first-crossing prefix is exactly `d` is

\[
c_Y(d)(s-1)!(k-s)!.
\]

Therefore

\[
\boxed{
\lambda_Y(d,e)
=
\frac{c_Y(d)}{s\binom{k}{s}}.
}
\]

Since every permutation has exactly one first crossing,

\[
\boxed{
\sum_{de=u\atop(d,e)=1}\lambda_Y(d,e)=1.
}
\]

This is an exact deterministic rational partition of unity; randomness is only the derivation device.

An independent exhaustive checker matched the formula to literal permutation frequencies for 3697 small threshold cases and verified exact partition and kappa reconstruction.

---

## 3. The selector separates after fixing s

Writing `k=s+omega(e)`,

\[
\boxed{
\lambda_Y(d,e)
=
\underbrace{\frac{c_Y(d)}s}_{d\text{-only}}
\underbrace{\binom{s+\omega(e)}s^{-1}}_{e\text{-only once }s\text{ is fixed}}.
}
\]

On squarefree support `(d,e)=1` and

\[
\kappa(u)=\kappa(d)\kappa(e).
\]

Thus

\[
\boxed{
\kappa(u)
=
\sum_{s\ge1}
\sum_{de=u\atop(d,e)=1}
A_{Y,s}(d)B_s(e),
}
\]
with

\[
A_{Y,s}(d)
=
\mu^2(d)\kappa(d)1_{\omega(d)=s}\frac{c_Y(d)}s,
\]

\[
B_s(e)
=
\mu^2(e)\kappa(e)
\binom{s+\omega(e)}s^{-1}.
\]

The ultra-smooth prime-support restrictions are one-variable restrictions and may be inserted separately.

Moreover

\[
|A_{Y,s}(d)|\le\tau(d)=N^{o(1)},
\qquad
|B_s(e)|\le\tau(e)=N^{o(1)},
\]
and only `O(log N)` values of `s` occur.

This exactly removes the coupled selector obstruction from G386/G387.

---

## 4. Primary Fouvry--Shparlinski interface

Primary source independently audited before the blind freeze:

Étienne Fouvry and Igor E. Shparlinski,
*On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285--314.

Primary PDF SHA-256:

`dff49b00d5e506a73ecfeab2fd4ab3ccfdc8ed6f5774c939538ebfedae707cff`.

### Lemma 2.3, printed p.294

\[
\sum_{q\sim Q}J_K(q)
\ll(K^2Q+K^4)K^\varepsilon.
\]

### Lemma 2.4, printed p.295

For `(a,q)=1`, `L,M<=q`, variable row cutoffs `1<=M_ell<=M`, and one fixed complex inner sequence `beta_m`, the source bounds

\[
S(a,q,\beta,L,M,(M_\ell))
=
\sum_{\ell\le L\atop(\ell,q)=1}
\left|
\sum_{m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\bar\ell\bar m)
\right|
\]
by the minimum of its three Cayley-energy branches.

### Corollary 2.6, printed pp.295--296

From the third branch:

\[
\boxed{
\sum_{q\sim Q}\max_{(a,q)=1}S
\ll
\|\beta\|_\infty Q^\varepsilon
\left(Q^{5/4}L^{1/2}M^{3/4}+QLM^{3/4}\right).
}
\]

Applying the same Lemma-2.3/Hölder step to the second branch gives

\[
\boxed{
Q^{5/4}L^{3/4}M^{1/2}+QL^{3/4}M.
}
\]

The source outer variable `ell` is an arbitrary integer, not a prime. Hence a composite first-crossing factor is literally legal. Its `N^{o(1)}` outer coefficient is removed after the inner signed absolute value.

---

## 5. Exact Route125 weight remains legal

G381's hostile-certified bounded-variation/Abel interface applies without change.

For fixed `(q,d,j)`, keep the exact Route125 post-Poisson smooth/log amplitude as a bounded-variation function of the inner variable `e`. Abel summation reduces it to a maximal partial sum

\[
\left|
\sum_{e\le M_d}B_s(e)e_q(K\overline{de})
\right|,
\]

where `M_d` is precisely the outer-dependent cutoff allowed by primary Lemma 2.4.

The arithmetic sequence `B_s(e)` is fixed for the theorem call and independent of outer d, q, j, and the adversarial target N apart from global fixed cell parameters. Thus no hidden re-coupling occurs.

---

## 6. Coprimality restoration

The exact decomposition has `(d,e)=1`. Use

\[
1_{(d,e)=1}=\sum_{c\mid d,e}\mu(c).
\]

On a fixed c-layer, write `d=c\ell`, `e=cm`. Because the reciprocal variables are invertible modulo q, `(c,q)=1`, and

\[
e_q(K\overline d\,\overline e)
=e_q(K\bar c^2\bar\ell\bar m).
\]

The fixed factor `\bar c^2` is absorbed into the primitive numerator. The one-variable coefficient restrictions remain separated after fixing c and s.

Corollary 2.6 gains `c^{-5/4}` in its first term and `c^{-7/4}` in its second, so the full c-family is absolutely summable. No polynomial family loss is hidden here.

---

## 7. Symmetric first-crossing geometry

For Route162 T0 put

\[
\sigma=3\beta-\frac32,
\qquad
\boxed{\theta=\frac34-\beta},
\qquad
Y=N^\theta.
\]

Since every prime factor of u is at most `N^{sigma+o(1)}`, first crossing gives

\[
N^{\theta-o(1)}<d\le N^{\theta+\sigma+o(1)}.
\]

Using

\[
\beta-(\theta+\sigma)=\theta,
\]
we get the same bounds for `e=u/d`:

\[
\boxed{
N^{\theta-o(1)}<d,e\le N^{\theta+\sigma+o(1)}.
}
\]

Write

\[
D=N^\delta,
\qquad E=N^{\beta-\delta}.
\]

Then

\[
\boxed{
\theta\le\delta\le\beta-\theta.
}
\]

The interval is symmetric around `beta/2`.

---

## 8. Full q-average exponent and the 9/16 frontier

At `Q=N^{1/2}`, the published third branch has exponents

\[
E_{3,1}=\frac58+\frac34\beta-\frac14\delta,
\qquad
E_{3,2}=\frac12+\frac34\beta+\frac14\delta.
\]

The second-branch companion has

\[
E_{2,1}=\frac58+\frac12\beta+\frac14\delta,
\qquad
E_{2,2}=\frac12+\beta-\frac14\delta.
\]

For `delta<=beta/2`, use the third branch. Since `delta>=theta`,

\[
E_{3,1}\le\beta+\frac7{16},
\qquad
E_{3,2}\le\frac12+\frac78\beta<\beta+\frac7{16}.
\]

For `delta>=beta/2`, use the second branch. Since

\[
\delta\le\beta-\theta=2\beta-\frac34,
\]

\[
E_{2,1}\le\beta+\frac7{16},
\qquad
E_{2,2}\le\frac12+\frac78\beta<\beta+\frac7{16}.
\]

Therefore

\[
\boxed{
\mathcal T_{T0}(N)
\ll N^{\beta+7/16+o(1)}.
}
\]

The exact strict frontier is

\[
\boxed{\beta<9/16}.
\]

Benchmarks:

\[
\beta=10/19:\quad E_{max}=293/304,
\]

\[
\beta=15/28:\quad E_{max}=109/112,
\]

\[
\beta=9/16:\quad E_{max}=1.
\]

Thus the raw fixed-power margin is

\[
\boxed{9/16-\beta}.
\]

Equivalently, the first-crossing length interval lies inside the continuous direct-FS good union with equal geometric margins

\[
\boxed{9/4-4\beta},
\]
which is positive precisely for `beta<9/16`.

---

## 9. Frequencies, q-family, and fixed-N primitivity

The Route125 material frequency length is

\[
H\asymp N^{\beta-1/2}.
\]

The Poisson prefactor is `H^{-1}` at power scale, so the material j-family costs no positive power. The high-frequency tail is arbitrary-power small by smooth Fourier decay, exactly as in G381.

For fixed j let the phase numerator be `K_j`. Put

\[
h=(K_j,q),\qquad q=hq',\qquad K_j=hK'_j.
\]

Then

\[
(K'_j,q')=1,
\qquad
\boxed{e_q(K_j\overline{de})=e_{q'}(K'_j\overline{de}).}
\]

For each j, exact h-values divide K_j, hence only `N^{o(1)}` layers occur. On legal layers `D,E<=q'`, the q-average theorem at scale `Q/h` gains negative powers of h and therefore does not worsen the root bound.

Route156's certified large-descent complement satisfies

\[
T_{bad}\ll M\max(D,E)N^{o(1)}.
\]

Here

\[
\max(D,E)\le N^{2\beta-3/4+o(1)},
\]
so

\[
\boxed{
T_{bad}\ll N^{3\beta-3/4+o(1)},
}
\]
which is power-saving for every `beta<7/12`, in particular throughout `beta<9/16`.

Thus nonprimitive numerator descent, complete q/frequency family restoration, and the fixed adversarial target N are all legal. No target average is introduced.

The zero mode is not deleted sectorwise here; it remains governed by the separately certified complete Route135 zero-mode theorem.

---

## 10. Post-freeze adversarial comparison with G395

After `PROVISIONAL.md` was frozen, G395 was read.

G395 independently has exactly the same probability formula

\[
\lambda_Y(d,e)=
\frac{c_Y(d)}{s\binom{s+\omega(e)}s},
\]
and the same separated coefficient identity, coefficient norms, gcd expansion, composite outer-variable argument, and G381 BV/Abel transfer.

No discrepancy was found in the stated G395 first-strip mechanism.

G395 uses a different threshold chosen so that the **third FS branch alone** controls every selected factor and proves the range `10/19<beta<15/28`.

G400's blind symmetric threshold uses both asymmetric branches and therefore reaches `beta<9/16` for T0.

Hence the G395 candidate survives its required independent blind hostile duplicate.

---

## 11. Post-freeze comparison with Route165

Route165, read only after the blind freeze, explicitly lists the symmetric threshold

\[
T=3/4-\beta
\]
and the conjectural T0 extension `beta<9/16` as its highest-value immediate optimization target, marked **not yet proved**.

G400 independently derived that same threshold before seeing Route165 and supplies the missing proof, including the exact exponent `beta+7/16`, complete gcd/frequency restoration, and Route156 descent check.

Thus G400 does more than duplicate G395: it proves Route165's stated maximal-range T0 optimization target.

---

## 12. Promotion consequence and scope

### Eligible for parent promotion

On the primitive squarefree nonzero root, the random-permutation first-crossing T0 deletion is now independently duplicated and can be promoted for

\[
\boxed{10/19<\beta<15/28}.
\]

Because Route162 says T0 is the only primitive-squarefree no-good survivor in that first post-BC strip, this removes the last such u-fiber there, modulo the usual fixed theorem-boundary collars.

### Stronger T0-only theorem

G400 additionally proves

\[
\boxed{10/19<\beta<9/16}
\]
for T0 itself.

Above `15/28`, however, Route162 contains other survivor shapes; their presence prevents interpreting the T0 extension as a whole-H5 deletion.

No new claim is made about:

- non-T0 one-medium/upper/M1/M2 shapes;
- squareparts beyond separately certified routes;
- sectorwise principal/zero terms;
- full H5;
- Goldbach.

Goldbach remains **OPEN**.

---

## 13. Classification

| Statement | G400 verdict |
|---|---|
| exact random first-crossing probability | **proved lemma** |
| exact partition of unity | **proved lemma** |
| selector separation after fixing `omega(d)` | **proved lemma** |
| exact separated kappa identity | **proved lemma** |
| coefficient norms | **subpower, proved** |
| FS Lemmas 2.3--2.4 / Cor.2.6 | **primary-source literature, checked** |
| composite selected d legal in FS | **YES, primary interface** |
| G381 exact Route125 BV/Abel transfer | **legal** |
| `(d,e)=1` restoration | **absolutely summable, proved** |
| full T0 q-average exponent | **`beta+7/16`, proved** |
| T0 range | **`beta<9/16`, fixed-margin theorem** |
| fixed-N/nonprimitive numerator descent | **legal via Route156 + G400 exponent check** |
| G395 `10/19<beta<15/28` candidate | **PASSES blind hostile duplication** |
| Route165 symmetric-threshold target | **PROVED by G400** |
| whole H5 through `9/16` | **NO** |
| Goldbach | **OPEN** |

---

## 14. Provenance

Pre-freeze source hashes and the exact post-freeze comparison hashes are preserved in `TRACE.md`.

Blind provisional SHA-256:

`6356e1c856f4d499ffcc18663d91f0c158c65894049b20d971e1da324c506f0d`

G395 RESULT SHA-256 used only after freeze:

`b51a3733cf3378deb25146d4c83c887c5a719a577f6caeecb18919fe4ebfb719`

Route165 SHA-256 used only after freeze:

`daf49a971590105b38a3770ee0ffbb9db52217554a250c0ecbc41f956b747f91`

**Goldbach remains OPEN.**
