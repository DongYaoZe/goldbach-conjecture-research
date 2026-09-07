# G957 RESULT — strict-blind hostile duplicate of the second-Buchstab theorem

## Verdict

**PASS.** After a strict-blind reconstruction followed by a post-PROVISIONAL comparison, the two-exposed-prime Buchstab mechanism is independently validated. In particular, the repaired project chain supports the fixed exponent

\[
a_0=1.7510548,
\]

with a strictly positive coefficient margin. Thus, within the already frozen/repaired project inputs, every sufficiently large fixed even target \(N\) has a representation

\[
N=p+rq,
\]

where \(p,q\) are prime, \(r=1\) or prime, and

\[
r\le q^{a_0-1}.
\]

Consequently the same conclusion holds for every fixed real \(a>a_0\). This is an almost-prime Goldbach-type proposition, **not** the binary Goldbach conjecture; Goldbach remains open.

The strongest independent scalar certificate obtained here does **not** use G901's or G856's numerical evaluation of the old coefficient. Instead it combines the Route417 crossing bracket with the elementary bound \(B(L)\le 4/L\), giving an old-excess upper bound below \(9.337033\times 10^{-6}\). An independent guarded Decimal certificate gives a second-Buchstab saving above \(9.7913717\times10^{-6}\), leaving a positive margin above \(4.54339\times10^{-7}\).

## 1. Strict-blind chronology

Before PROVISIONAL, I read only the task-permitted material: `00_RESEARCH_PROTOCOL.md`, Route417, repaired G851–G854, and primary/current Lichtman / linear-sieve / Runbo Li material. I did **not** read G901, G898, Route418, Route425, or derivatives, and did not broad-search forbidden output/synthesis areas.

The blind phase independently recovered:

1. For a bad semiprime \(rq\) with \(r\asymp x^\rho\), \(q\asymp x^L\), \(\rho+L=1\), the violation \(r>q^{a-1}\) is equivalent to \(L<1/a\). The orientation \(r\le q\) gives \(L\ge1/2\). Hence the physical bad range is
   \[
   \frac12\le L<\frac1a.
   \]
2. The repaired first exposed-prime band is
   \[
   \sigma(L)<s<\frac{19}{96},\qquad \sigma(L)=\max\left\{\frac19,2L-1\right\}.
   \]
   At \(s=19/96\), \(\vartheta(s)=3s\), so the lower-sieve parameter hits \(2\) and the lower sieve vanishes.
3. The nested Buchstab signs are forced. For the first-exposed residual,
   \[
   S(\mathcal A_\ell,\ell)=S(\mathcal A_\ell,y)-\sum_{y\le p<\ell}S(\mathcal A_{\ell p},p).
   \]
   To lower-bound this first layer, the first term must use a lower sieve while the positive two-prime tail must use an upper sieve. Since the outer bad-count formula subtracts the first layer, the net chronology is “negative lower main term + positive refill.” A valid improvement can therefore only come by decreasing that positive refill with a stronger legal level after the second prime is exposed. No Möbius/HB sign may be revived after absolute discrepancy has erased it.
4. Therefore merely repeating the one-prime lower sieve cannot produce the desired gain. A genuine second-Buchstab gain requires a legal multi-atom distribution theorem for the composite exposed modulus.

This was frozen as PROVISIONAL before any forbidden comparison.

## 2. Post-PROVISIONAL source comparison and exact two-prime geometry

After PROVISIONAL, G901/G898/Route418/Route425 were opened for comparison. Their proposed favorable triangle is

\[
\mathcal T=\left\{(s,v):\frac19\le s\le\frac{147}{1280},\quad
\frac{1-s}{11}\le v\le\frac{25}{128}-s\right\}.
\]

Put \(t=s+v\). On this triangle \(t\le25/128\), and the repaired Lichtman anatomy gives

\[
\vartheta(s)=\frac{1+s}{2},\qquad
\vartheta(t)=\frac{1+t}{2}.
\]

The old and improved normalized upper-sieve parameters are therefore

\[
u_0=\frac{\vartheta(s)-s-v}{v}=\frac{1-s-2v}{2v},
\]

\[
u_1=\frac{\vartheta(s+v)-s-v}{v}=\frac{1-s-v}{2v}=u_0+\frac12.
\]

The triangle walls imply

\[
4<u_0<u_1\le5.
\]

The exact wall identities/checks include

\[
\frac{1-147/1280}{11}=\frac{25}{128}-\frac{147}{1280},
\]

and \(1/9>25/256\), hence \(v<s\) throughout the interior. The physical ordering is consequently \(p<\ell\), and any residual sieve prime is below \(p\). Thus \(\ell\) and \(p\) are recovered uniquely as the largest and second-largest exposed prime factors; there is no permutation multiplicity.

## 3. Legality of the stronger distribution level

The load-bearing primary input is Lichtman's Proposition 5.2 in `primesAPGold2.tex`. Its \(q_2\)-coefficient is only required to be 1-bounded; it is not required to be prime-supported. Therefore the ordered product

\[
q_2=\ell p
\]

is admissible as a single composite atom on the triangle.

For a medium Heath–Brown variable of exponent \(\nu\), take exponents schematically as

\[
Q_1:x^{\nu-2\varepsilon},\qquad Q_2:x^{t},\qquad
Q_3:x^{\vartheta(t)-t-\nu+2\varepsilon}.
\]

Substituting into the four inequalities of the proposition yields exactly the three branches

\[
\vartheta(t)<\frac{1+t}{2},
\]

\[
\vartheta(t)<1-\frac{\kappa+3t}{2}=\frac{57}{64}-\frac{3t}{2}
\quad(\kappa=7/32),
\]

and

\[
\vartheta(t)<\frac{1-(3/2-2\kappa)t}{1+\kappa}
=\frac{32-34t}{39}.
\]

Hence the stronger level is precisely the repaired

\[
\vartheta(t)=\min\left\{\frac{1+t}{2},\frac{32-34t}{39},\frac{57}{64}-\frac{3t}{2}\right\}.
\]

The no-medium fallback is also safe on the triangle because

\[
\vartheta(t)\le\vartheta(25/128)=\frac{153}{256}<\frac23,
\]

with reserve \(53/768\). Moreover

\[
\vartheta(t)-t=\frac{1-t}{2}\ge\frac{103}{256}>\frac13.
\]

All second-prime terms remain controllable at the old level before replacing the favorable subfamily: \(\vartheta(s)-s>2v\) follows from \(\vartheta(s)>3s\) and \(v<s\). Thus there is no illegal positive-tail deletion.

## 4. Sieve-function saving

Normalize the linear-sieve functions by

\[
\Phi(u)=\frac{F(u)}{2e^\gamma},\qquad
\phi(u)=\frac{f(u)}{2e^\gamma}.
\]

The primary Lichtman source records the standard formulas

\[
F(u)=\frac{2e^\gamma}{u}\quad(1\le u\le3),
\qquad
f(u)=\frac{2e^\gamma\log(u-1)}u\quad(2\le u\le4),
\]

and, for the required range,

\[
\Phi(u)=\frac1u\left(1+\int_2^{u-1}\frac{\log(x-1)}x\,dx\right),\qquad 3\le u\le5.
\]

On \([4,5]\), \(\Phi\) is decreasing. Since \(u_1=u_0+1/2\), every favorable cell gives a strictly positive refill reduction

\[
\Phi(u_0)-\Phi(u_1)>0.
\]

For fixed first exponent \(s\), the incremental first-layer saving is

\[
J_2(s)=\int \frac{\Phi(u_0)-\Phi(u_1)}{s v^2}\,dv.
\]

At \(a_0=1.7510548\), \(b=2/a_0-1>147/1280\), so the available \(L\)-integration is the full one over this triangle and contributes

\[
\int_{1/2}^{(1+s)/2}\frac{dL}{L(1-L)}
=\log\frac{1+s}{1-s}.
\]

Therefore the triangle saving is

\[
E_2=4\int\log\frac{1+s}{1-s}
\int\frac{\Phi(u_0)-\Phi(u_1)}{s v^2}\,dv\,ds.
\]

## 5. Independent finite certificate

`outputs/G957/verify_g957.py` is an independent implementation using only the Python standard library (`Decimal` + exact `Fraction`). It does not reuse G901's SymPy/mpmath interval code.

It uses the same exact rational safe triangle but computes an 8×8 inscribed rectangle core with 70-digit Decimal arithmetic. The integral

\[
\int_2^{u-1}\frac{\log(x-1)}x\,dx
\]

is evaluated by composite Simpson with 128 panels. A direct fourth-derivative formula gives the crude uniform bound \(|g^{(4)}|<13\) on \([2,4]\), and the corresponding Simpson remainder is included. In addition, a deliberately much larger global numerical guard \(10^{-10}\) is subtracted from the final saving.

The executed output is

```text
second_buchstab_core_lower_guarded = 0.000009791371719879848736841148387205841990178335641190927597962066035522673
used_rectangle_area = 0.000005402837939535327230639730639730639730639730639730639730639730639730640
minimum_Phi_difference_lower = 0.0012920581993416948389887114485877938069039408524654145820868653514570
```

Hence

\[
E_{2,\mathrm{core}}>9.7913717198798\times10^{-6}.
\]

## 6. Independent old-excess upper bound — no G901/G856 numerical K(a)

Route417 already certifies a unique old crossing

\[
1.7510558011<a_*<1.7510558012,
\]

with \(K(a_*)=1.9728\). For \(a_0=1.7510548<a_*\),

\[
K(a_0)-1.9728
=\int_{1/a_*}^{1/a_0}\frac{B(L)}{L(1-L)}\,dL.
\]

The repaired local coefficient is

\[
B(L)=\frac4L-\Delta(L),
\]

and \(\Delta(L)\ge0\) on the legal first-Buchstab layer, so \(B(L)\le4/L\). Since our tiny \(L\)-interval lies below \(2/3\),

\[
\frac4{L^2(1-L)}
\]

is decreasing in \(L\). Using only the upper endpoint \(a_*<1.7510558012\) gives the exact rational bound

\[
K(a_0)-1.9728
<\frac{47966810228419895783527}{5137265100621506875000000000}
=9.337032309782274\ldots\times10^{-6}.
\]

Combining with the guarded second-Buchstab core gives

\[
E_{2,\mathrm{core}}-[K(a_0)-1.9728]
>4.5433941009757\times10^{-7}>0.
\]

This is the decisive independent hostile check. It avoids importing the G901/G856 old-coefficient numerical interval altogether.

## 7. Fixed-target conclusion

Runbo Li's published 2026 Theorem 1.1 states, for every sufficiently large fixed even integer \(N\),

\[
D_{1,2}(N)\ge1.9728\,\frac{C(N)N}{(\log N)^2}.
\]

The repaired Route417 coefficient at \(a_0\), after the legal second-Buchstab refill reduction above, is strictly less than \(1.9728\). The gap is fixed and positive, so the asymptotic remainder is absorbed for sufficiently large fixed \(N\). No target averaging is used.

Thus the requested endpoint \(a_0=1.7510548\) itself is certified by a positive margin. Monotonicity of the representation condition then immediately gives every \(a>a_0\).

## 8. Hostile checks / failure modes explicitly ruled out

- **No sign recycling:** the second exposure only reduces a positive upper-sieved refill; it does not manufacture a new negative term.
- **No target averaging:** all distribution and Li lower-bound interfaces are used for one fixed sufficiently large even \(N\).
- **No unordered factor multiplicity:** \(p<\ell\) and residual sieve primes are below \(p\), so \(q_2=\ell p\) has a unique ordered physical factorization.
- **No prime-support assumption on \(q_2\):** Lichtman's proposition only requires a 1-bounded coefficient on \(q_2\).
- **No partial positive-tail deletion:** the old level controls the whole second-prime tail; the stronger level merely improves a certified favorable subfamily.
- **No dependence on the exact G901 old coefficient value:** the decisive comparison uses only Route417's crossing bracket plus \(B(L)\le4/L\).
- **Endpoint is not a zero crossing:** the margin at exactly \(1.7510548\) is strictly positive.

## 9. Source provenance

Primary/current source checks used positively:

- Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Math. Reports 28(78) (2026), Theorem 1.1. Local published PDF SHA-256: `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.
- Jared Duker Lichtman, arXiv:2309.08522 source, especially Proposition 5.2 and the standard sieve-function formulas around source line 1738. Local source archive SHA-256: `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

Project inputs:

- Route417 SHA-256: `557a90ecd99faf02f3a0fb20d11babed9d74206da97b1c0f3e519436901a9389`.
- G851: `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`.
- G852: `49fd19b1f440c062e8239f8f30c8db5648803964e20fdd7d9d4c50d386ca388e`.
- G853: `c1ffd8fb0f53fc5f4ac61a6d4743e43f290818d8eb5fe663373861804a1e181e`.
- G854: `2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345`.

Post-PROVISIONAL comparison only:

- G901: `3226480e5412589ee2bb5623fed8d0f000991e19207ad97185e66d3dc5403264`.
- G898: `546fbf0a2df6a923f5fe2b15730cb07b28fab182964ea2b38229c25f2d1d87d0`.
- Route418: `7696be77ab9397beec9e688a5e9daf5083bc5788adb3a83375fe7a4df2dbe7fc`.
- Route425: `63c06e6a5718c11852a1aed2e3cc7d362a3eb57728e51e1205f3bf034984bcce`.

No correction or withdrawal affecting the positively used Li/Lichtman interfaces was found in the current-source status audit performed during this task.

## 10. Recommendation

G957 supplies the requested independent hostile duplicate. **Recommend promoting the Route418 second-Buchstab claim at \(a=1.7510548\) from candidate status to the next parent-level certified theorem**, subject only to the normal parent integrator's scope/hash acceptance. The mathematical duplication itself passes.
