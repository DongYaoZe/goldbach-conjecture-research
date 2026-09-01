# G869 RESULT — Parseval M2 log audit: all non-top divisor shells become log-small, but the polylog top collar remains exactly critical

Date: 2026-09-01  
Durable child: `goldbach-g869-260901`  
Logical session: `s_cf70567fc6fb01b677bec27e`

## Executive verdict

\[
\boxed{\textbf{PARTIAL POSITIVE / SHARP NO-CLOSURE: G825 CAN BE REFINED TO LOCALIZE THE MISSING LOG TO A POLYLOG TOP COLLAR.}}
\]

Starting from the frozen G825 one-sided-Cauchy + complete-Parseval repair, one can retain the exact complementary-divisor factor

\[
v:=r/d
\]

instead of replacing `d` everywhere by `r`.  With prime-indicator normalization, the G825 large-divisor bound becomes

\[
\boxed{
|S_d|
\ll
\frac{P\sqrt{Hd}}{\log P}\,L^{O(1)}
=
\frac{P^2}{\log P}\frac{1}{\sqrt{s v}}\,L^{O(1)},
}
\tag{0.1}
\]

because

\[
r\asymp Q/s,\qquad d=r/v,\qquad P^2=QH.
\]

After the exact G790 shell coefficient `1/phi(v)`, the descended shell carries

\[
\boxed{
\frac{1}{\phi(v)\sqrt v}
}
\tag{0.2}

in addition to the harmless `s^{-1/2}`.  Since

\[
\sum_{v\ge V}\frac1{\phi(v)\sqrt v}
\ll V^{-1/2}(\log\log(3V))^{O(1)},
\tag{0.3}
\]

the part with

\[
v=r/d\ge (\log N)^A
\]

can be made smaller than `Q^2 (log N)^{-B}` for any prescribed fixed `B` after choosing `A` large enough, even after the fixed tensor/localizer restoration budget.  The complementary G825 range `d\le C_*HP` is already fixed-power small.  Therefore the entire unresolved Parseval architecture may be reduced to

\[
\boxed{
 d>C_*HP,\qquad v=r/d\le L^A,
}
\tag{0.4}

that is, a **polylogarithmic near-top divisor collar** `d=r/L^{O(1)}`.

On this collar the intrinsic logarithmic ledger is exact and unfavorable:

1. the two prime `L^2` norms give only one prime-density factor
   \[
   (P/\log P)^{1/2}(P/\log P)^{1/2}=P/\log P;
   \]
2. frozen G418 records the physical Route125 logarithmic lift
   \[
   \frac{\log b\,\log f}{\log(mf)}\asymp \log N;
   \]
3. because `log P\asymp log N`, these two factors cancel to constant scale.

Thus the clean G825 top-collar output is intrinsically

\[
\boxed{Q^2L^{0+o(1)},}
\tag{0.5}

not `Q^2L^{-delta}`.

G869 then tests the requested possible hidden sources of one more logarithm.

- **Input/reduced-frequency mean centering:** no.  On the near-top collar the G825 Parseval frequency vector has support size at most `HP`, while `d=Q/L^{O(1)}`.  Since
  \[
  HP/d\ll Q^{3\beta-2}L^{O(1)}\le Q^{-1/4+o(1)},
  \]
  projecting away a uniform mean can remove only a power-small *fraction* of its `L^2` energy.  The centered energy is still `(1-o(1))` of the original Parseval energy.  In particular, removing the additive zero frequency cannot manufacture a negative logarithm.
- **Semiprime reduced-residue centering:** frozen G828 gives an exact Ramanujan-baseline subtraction and shows that the baseline is power-small, but the centered remainder is the genuinely open fixed-modulus semiprime variance.  Centering is therefore a legal simplification, not an estimate for the remainder.
- **Ordinary additive large sieve / complete orthogonality:** no.  G825 already uses the complete additive Parseval bound.  Frozen G827 shows the standard coefficient-blind orthogonality/large-sieve refinements do not create the missing gain.  Any improvement must use the arithmetic structure of the inverse-prime sampling set, not merely spacing.
- **A second already-certified physical sign:** none is available on the literal `v=1`, `d=r` shell before final conductor restoration.  The outer `mu(r)` is still live and may be retained, but exploiting it requires a new signed cross-level theorem; taking the final triangle spends it.  Root-number/kappa signs already have their certified chronology and cannot be reused.

The missing theorem can now be stated quantitatively.  For a near-top shell define

\[
T_d(a)=\sum_{h,p_1}a_hb_1(p_1)e_d(a h\overline{p_1}),
\qquad
E_d=\sum_{h,p_1}|a_hb_1(p_1)|^2,
\]

and the physical prime-inverse sampled second moment

\[
\mathcal M_d(C)
:=
\sum_{p_2\asymp P}^{prime}
|T_d(C\overline{p_2})|^2.
\tag{0.6}
\]

G825 uses only

\[
\mathcal M_d(C)\le dE_d.
\tag{0.7}
\]

Ignoring the already-declared fixed tensor restoration exponent, **any** uniform improvement

\[
\boxed{
\mathcal M_d(C)
\ll dE_d\,L^{-2\delta}
}
\tag{0.8}
\]

would, after the one `p_2` Cauchy, improve the pre-lift shell from `P^2/L` to `P^2/L^{1+\delta}` and hence leave `P^2L^{-\delta}` after the physical Route125 log-lift.  With a fixed full-restoration cost `L^{C_{rest}}`, the sufficient form is (0.8) with `delta` replaced by `C_{rest}+delta`.

Alternatively one may avoid (0.8) level by level and prove a signed cross-level estimate while keeping `mu(r)` outside the G825 positive norm.  This is the same structural alternative identified from a different coordinate in frozen G828.

No current frozen theorem supplies either estimate.  Therefore

\[
\boxed{\textbf{ONE NEGATIVE LOG IS NOT YET EXTRACTED ON THE FULL M2 PACKET.}}
\]

What G869 does prove is that the logarithmic obstruction is no longer spread over the whole divisor family: it is concentrated on the polylog near-top collar, with a precise `L^{-2\delta}` sampled-moment successor target.

\[
\boxed{\textbf{M2 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Dependency gate and chronology

The task explicitly warned that G824 and G830 were unfinished at dispatch.

At the G869 dependency gate:

- `outputs/G824/RESULT.md` is now read-only and its SHA-256
  `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`
  matches `RESULT.sha256`.  G824 is therefore frozen/hash-valid and may be used as project evidence.
- `outputs/G830/RESULT.md` is **not** read-only and has no matching `RESULT.sha256`.  G830 remains provisional and is **not used positively** anywhere in G869.  The existence of a separately frozen blind snapshot does not promote the unfinished RESULT into frozen final evidence.

The principal frozen inputs actually used for the proof are:

- G825: `a25ffc0d1a14c0b7fc6f1fde9b1b1ad6478fdcded7b4d0eae7f0790112fa2775`;
- G418: `7005a9ef592fdc99ce9fdf66388498f87f67a97e8681432fa82e60ab6b1f6b07`;
- G794: `b4c59c72043e4c53a00ab5a11b73aa8f2f8f4966c7ec33a67287b71ebb47ef45`;
- G827: `433a1303600478faf044d41cd06d8f35ffac3330dd8d0fd2631689fef72e2002`;
- G828: `b0d6fe8a3d7028510e50b5d7b4147b1ea2d889d74777ba45e14bcc0328d6dba9`;
- G844: `1cdc60f71bf29d5738e612eb835fc4e650d6fc8597fd3c936c143f633eec4f94`.

G824 is useful contextual evidence that the older direct joint Kloosterman route did not close the literal top collar, but no external theorem from G824 is needed positively in the new G869 proof.

No unfinished sibling is used positively.

---

## 2. Frozen G825 starting point

Use G825 notation

\[
P=Q^\beta,
\qquad
H=Q^{2\beta-1},
\qquad
P^2=QH,
\qquad
\frac47<\beta<\frac7{12}.
\tag{2.1}
\]

For the near-primitive conductor family

\[
r\asymp Q/s,
\qquad s\le L^B,
\tag{2.2}
\]

G790/G825 decompose the coherently contracted kernel over divisors `d|r` with exact coefficient

\[
\frac1{\phi(r/d)}.
\tag{2.3}
\]

For

\[
d>C_*HP,
\tag{2.4}
\]

G825 proves the frequency map

\[
(h,p_1)\mapsto h\overline{p_1}\pmod d
\tag{2.5}
\]

is injective and that the prime inverse samples are distinct.  One Cauchy in `p_2` followed by complete additive Parseval gives

\[
|S_d|
\le
\sqrt d\,\|a\|_2\|b_1\|_2\|b_2\|_2.
\tag{2.6}
\]

For prime-indicator normalization,

\[
\|b_i\|_2^2\ll \frac P{\log P}L^{O(1)},
\qquad
\|a\|_2^2\ll H L^{O(1)},
\tag{2.7}
\]

so

\[
\boxed{
|S_d|
\ll
\frac{P\sqrt{Hd}}{\log P}L^{O(1)}.
}
\tag{2.8}
\]

G825 used `sqrt(d)<=sqrt(r)` and then restored the divisor coefficient mass.  That is sufficient for the full `H` power repair, but it hides useful decay in the complementary divisor `v=r/d`.

---

## 3. New refined complementary-divisor decay

Put

\[
v:=r/d.
\tag{3.1}
\]

Then

\[
d=\frac rv\asymp\frac{Q}{s v}.
\tag{3.2}
\]

Substituting into (2.8) and using `P^2=QH`,

\[
P\sqrt{Hd}
\asymp
P\sqrt{\frac{HQ}{sv}}
=
\boxed{\frac{P^2}{\sqrt{sv}}}.
\tag{3.3}
\]

After the exact shell coefficient `1/phi(v)`, one large-divisor descendant therefore contributes

\[
\boxed{
\ll
\frac{P^2}{\log P}\,
\frac1{\sqrt s}\,
\frac1{\phi(v)\sqrt v}
L^{O(1)}.
}
\tag{3.4}
\]

This is strictly sharper than replacing every `sqrt d` by `sqrt r` before the divisor sum.

### Lemma G869.A — complementary-divisor tail

For `V>=2`,

\[
\boxed{
\sum_{v\ge V}\frac1{\phi(v)\sqrt v}
\ll
V^{-1/2}(\log\log(3V))^{O(1)}.
}
\tag{3.5}
\]

#### Proof

The standard elementary bound

\[
\frac v{\phi(v)}\ll\log\log(3v)
\]

gives

\[
\frac1{\phi(v)\sqrt v}
\ll
\frac{\log\log(3v)}{v^{3/2}}.
\]

Summation/integration from `V` to infinity proves (3.5).  Restricting the sum to squarefree divisors of a fixed `r` only makes it smaller.

No external analytic theorem is needed.

### Global restoration of the tail

For each fixed `s`, there are at most `O(Q/s)` conductors `r\asymp Q/s`.  Restoring them positively and retaining (3.4) gives, before the physical Route125 macroscopic log-lift,

\[
\begin{aligned}
\mathcal B_{v\ge V}^{large}
&\ll
H^{-1}
\sum_{s\le L^B}\frac1{\phi(s)}
\frac Qs
\frac{P^2}{\log P}\frac1{\sqrt s}
V^{-1/2}L^{O(1)}\\
&\ll
\frac{Q^2}{\log P}
V^{-1/2}L^{O(1)},
\end{aligned}
\tag{3.6}
\]

because

\[
H^{-1}QP^2=Q^2
\]

and

\[
\sum_s\frac1{s^{3/2}\phi(s)}<\infty.
\]

Frozen G418 identifies one macroscopic physical factor `asymp log N`, and `log P\asymp log N`.  Hence after restoring that factor,

\[
\boxed{
\mathcal B_{v\ge V}^{large}
\ll
Q^2V^{-1/2}L^{O(1)}.
}
\tag{3.7}
\]

Therefore, for every prescribed `A_0`, choosing

\[
V=L^{A}
\]

with `A` larger than twice the complete fixed logarithmic restoration budget gives

\[
\boxed{
\mathcal B_{v\ge L^A}^{large}
\ll Q^2L^{-A_0}.
}
\tag{3.8}
\]

This is a new log-strength reduction obtained entirely inside the certified G825 architecture.

The other side of the G825 split,

\[
d\le C_*HP,
\]

is already fixed-power small by G825 (825.27)--(825.30).  Combining the two leaves only (0.4).

**Classification:** proved refinement of the frozen G825 shell ledger.

---

## 4. The one prime-density logarithm is exactly spent

On the remaining collar `v,s<=L^{O(1)}`, equations (2.6)--(2.7) give, before fixed restoration logs,

\[
|S_d|
\ll
\frac{P^2}{\log P}L^{O(1)}.
\tag{4.1}
\]

The source of this negative logarithm is exactly the two prime `L^2` densities:

\[
\sqrt{\#\{p_1\sim P\}}
\sqrt{\#\{p_2\sim P\}}
\asymp
\frac P{\log P}.
\tag{4.2}
\]

There is not a second full `1/log P`: each prime is inside an `L^2` norm and therefore contributes only a square root of its counting density.

Frozen G418 already audited the macroscopic Route125 lift and records

\[
\boxed{
\frac{\log b\,\log f}{\log(mf)}\asymp\log N.
}
\tag{4.3}
\]

Since

\[
\log P=\frac\beta2\log N,
\]

we have

\[
\frac{\log N}{\log P}=\frac2\beta=O(1).
\tag{4.4}
\]

Therefore the intrinsic prime-density gain in (4.1) is completely spent by (4.3).  Any remaining tensor/endpoint bookkeeping can only worsen the logarithmic ledger unless a new negative factor is found.

This is the exact Parseval analogue of G418's earlier “no hidden logarithmic closure” observation, now after the full G825 `H`-power repair.

**Classification:** exact frozen-log ledger + elementary scale identity.

---

## 5. Why reduced-frequency mean centering cannot supply the missing log

The G825 Parseval polynomial is

\[
T_d(a)=\sum_{h,p_1}c_{h,p_1}
 e_d(a h\overline{p_1}),
\qquad
c_{h,p_1}=a_hb_1(p_1).
\tag{5.1}
\]

On the large-divisor collar the frequency map is injective, so write the coefficient vector as `c_z` on its occupied residues `z mod d`.

Let

\[
K:=|\operatorname{supp}c|.
\]

Even without using prime density,

\[
K\le HP.
\tag{5.2}
\]

For `s,v<=L^{O(1)}`,

\[
d\asymp Q/L^{O(1)}.
\tag{5.3}
\]

Hence

\[
\boxed{
\frac K{\phi(d)}
\ll
\frac{HP}{Q}L^{O(1)}
=Q^{3\beta-2}L^{O(1)}
\le Q^{-1/4+o(1)}.
}
\tag{5.4}
\]

The last exponent is uniform because

\[
3\beta-2\in(-2/7,-1/4).
\tag{5.5}
\]

Now subtract the uniform reduced-residue mean

\[
\bar c=\frac1{\phi(d)}\sum_z^*c_z.
\]

Orthogonal projection gives

\[
\|c-\bar c\|_2^2
=
\|c\|_2^2-
\frac{|\sum c_z|^2}{\phi(d)}.
\tag{5.6}
\]

By Cauchy,

\[
|\sum c_z|^2\le K\|c\|_2^2,
\]

so

\[
\boxed{
\|c-\bar c\|_2^2
\ge
\left(1-Q^{-1/4+o(1)}\right)\|c\|_2^2.
}
\tag{5.7}
\]

Thus this rank-one centering removes at most a power-small fraction of the energy.  It cannot create even `L^{-delta}` multiplicative compression.

The same calculation applies to deleting the additive zero mode from complete Parseval:

\[
\sum_{a\ne0}|T_d(a)|^2
=d\|c\|_2^2-|T_d(0)|^2
\ge
\left(1-Q^{-1/4+o(1)}\right)d\|c\|_2^2.
\tag{5.8}
\]

So “reduced-frequency mean zero” is not the missing logarithm in the G825 coordinate.

**Classification:** new proved no-gain lemma.

---

## 6. Semiprime centering is useful but leaves a theorem, not a free log

Frozen G828 uses a different and valuable centering.  It groups the two-prime coefficient by reduced product residues

\[
F_d(r)=\sum_{p_1p_2\equiv r\,(d)}b_1(p_1)b_2(p_2)
\]

and removes its exact uniform unit-group baseline.  The baseline becomes a Ramanujan term and is power-small in the physical packet.

But the centered energy is

\[
V_d
=
\sum_{r}^{*}
\left|F_d(r)-\frac{T_d}{\phi(d)}\right|^2
=
\frac1{\phi(d)}
\sum_{\chi\ne\chi_0}|P_1(\chi)P_2(\chi)|^2.
\tag{6.1}
\]

No exact identity forces `V_d` below its ambient scale.  G828 explicitly leaves the diagonal-scale fixed-modulus semiprime variance as open.

Therefore G869 may legitimately carry the baseline away, but may not count its removal as a bound for the centered remainder.

This agrees with the exact operator warning of frozen G844: removing one principal direction does not create a generic spectral gap on the whole centered subspace.

**Classification:** frozen exact centering + open remainder; no new positive external theorem.

---

## 7. Exact sampled-second-moment target for one negative log

Define

\[
\mathcal M_d(C)
=
\sum_{p_2\asymp P}^{prime}
|T_d(C\overline{p_2})|^2.
\tag{7.1}
\]

G825 uses positivity of the sample terms and complete Parseval:

\[
\boxed{
\mathcal M_d(C)
\le
\sum_{a\bmod d}|T_d(a)|^2
=dE_d,
}
\tag{7.2}
\]

where

\[
E_d=\sum_{h,p_1}|a_hb_1(p_1)|^2.
\tag{7.3}
\]

On the literal top shell `d\asymp Q`, prime density gives

\[
\|b_2\|_2^2\ll P/L,
\qquad
E_d\ll HP/L.
\tag{7.4}
\]

Since `dH=P^2`, (7.2) yields

\[
dE_d\ll P^3/L.
\tag{7.5}
\]

One `p_2` Cauchy then gives

\[
|S_d|^2
\ll
(P/L)(P^3/L)
=P^4/L^2,
\]

that is

\[
|S_d|\ll P^2/L.
\tag{7.6}
\]

Now suppose instead that for some fixed `delta>0`

\[
\boxed{
\mathcal M_d(C)
\ll
 dE_d L^{-2\delta}
}
\tag{7.7}
\]

uniformly on the physical near-top collar.  Then

\[
|S_d|
\ll P^2L^{-1-\delta}.
\tag{7.8}
\]

Restoring the single physical factor `asymp L` leaves

\[
\boxed{P^2L^{-\delta}.}
\tag{7.9}
\]

After conductor/lift restoration this is the requested `Q^2L^{-delta}` scale, modulo the declared fixed tensor budget.  If that budget is `L^{C_rest}`, it suffices to prove (7.7) with `delta` there replaced by `C_rest+delta`.

This is a much weaker requirement than G828's diagonal-strength semiprime variance, which would yield a fixed-power gain.  G869 therefore sharpens the immediate target:

> **Near-top prime-inverse restriction theorem.**  Prove any fixed negative logarithm beyond complete Parseval for the physical sampling of `T_d` at the inverse primes `C overline(p_2)`, uniformly for fixed adversarial `N`, `d=r/L^{O(1)}`, and the actual separated physical coefficients, before the final positive conductor restoration.

Standard additive large-sieve spacing alone gives only (7.2).  Frozen G827's tests of complete orthogonality/additive large sieve and standard reciprocal-energy moments do not yield the required extra factor.

**Classification:** proved sufficient criterion; theorem itself OPEN.

---

## 8. The alternative surviving signed resource: cross-level `mu(r)`

G825's fixed-`r` Parseval argument does **not** use the outer physical sign `mu(r)`.  Thus on the near-top collar one may retain

\[
\sum_{r\asymp Q/s}\mu(r)E_{r,s}
\tag{8.1}
\]

linearly until the final conductor restoration.

However, one cannot obtain cancellation by applying a scalar Mertens estimate to `mu(r)`: the coefficient `E_{r,s}` changes arithmetically with the modulus through inverse residues, divisor descendants, localizers and one-count data.  It is not a fixed smooth function of `r` whose variation can be discarded.

Taking

\[
\sum_r|E_{r,s}|
\]

spends `mu(r)` and returns exactly the G825 critical ledger.  Therefore an actual use of this sign requires a theorem of the form

\[
\boxed{
H^{-1}\sum_s\frac1{\phi(s)}
\sum_{r\asymp Q/s}\mu(r)
E_{r,s}^{top}
\ll
Q^2L^{-\delta}
}
\tag{8.2}
\]

with the full moving modulus-dependent physical packet retained before positivity.

This is precisely a **signed cross-level** theorem.  Frozen G828 reaches the same alternative through its level-`d` spectral coordinate and calls for a signed cross-level relative-trace substitute if the per-level centered variance is unavailable.

No frozen theorem proves (8.2).  No Möbius/kappa/root-number sign already erased by an earlier norm is reused in G869.

**Classification:** legal remaining sign identified; required estimate OPEN.

---

## 9. Why G824/G830 do not change the verdict

G824 is now frozen and may be compared safely.  Its direct Bettin--Chandee/Wright audit predates the full G825 Parseval `H` repair and leaves a fixed-power top-collar excess in that architecture.  G869 does not need to import any of those external inequalities positively.  The G825 route is already stronger for the present purpose because it reaches critical power scale.

G830 remains non-frozen at the G869 dependency gate.  No statement from it is used positively or to alter the conclusion.

---

## 10. Status table

| item | G869 verdict |
|---|---|
| G825 full `H` power repair | **frozen input / retained** |
| keep exact `sqrt d` rather than replace by `sqrt r` | **NEW useful refinement** |
| shell weight in `v=r/d` | **`1/(phi(v)sqrt(v))`** |
| `v>=L^A` large-divisor tail | **arbitrary-log small for large fixed `A`** |
| `d<=C_*HP` shell | **already fixed-power small by G825** |
| remaining divisor geometry | **`d=r/L^{O(1)}` polylog top collar** |
| two prime `L2` densities | **one total `1/log P`** |
| physical Route125 macroscopic log lift | **consumes that one log** |
| input/reduced-frequency mean centering | **NO LOG; removes at most `Q^{-1/4+o(1)}` fraction of energy** |
| deleting additive zero Parseval mode | **NO LOG; same obstruction** |
| G828 Ramanujan/semiprime baseline | **power-small baseline, centered variance still OPEN** |
| ordinary additive large sieve after G825 | **critical Parseval scale only** |
| extra prime-inverse sampled-moment `L^{-2delta}` | **SUFFICIENT, OPEN** |
| outer `mu(r)` still available before final triangle | **YES** |
| certified cross-level `mu(r)` log saving | **NO / OPEN theorem** |
| G824 at dependency gate | **frozen/hash-valid** |
| G830 at dependency gate | **NOT frozen; not used positively** |
| full `Q^2L^{-delta}` M2 estimate | **NOT PROVED** |
| M2 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Diagnostics

`outputs/G869/checker.py` verifies diagnostically:

- the centering-density exponent
  \[
  3\beta-2\in[-2/7,-1/4];
  \]
- `log N/log P=2/beta=O(1)` on the M2 strip, so one prime-density logarithm is canceled at constant scale by the physical macroscopic log lift;
- numerical dyadic sums of `1/(phi(v)sqrt(v))` have the predicted `V^{-1/2}` decay after multiplication by `sqrt(V)`.

Recorded output:

```text
G869_DIAGNOSTICS_PASS
centering_exponent_range=[-2/7,-1/4] (power-small fraction)
prime_density_times_physical_log_lift=constant_scale
dyadic_v_tail V=100: sum=0.114425, sqrt(V)*sum=1.14425
dyadic_v_tail V=1000: sum=0.0360232, sqrt(V)*sum=1.13915
dyadic_v_tail V=10000: sum=0.0113858, sqrt(V)*sum=1.13858
dyadic_v_tail V=100000: sum=0.00360038, sqrt(V)*sum=1.13854
```

Finite computations are diagnostic only.  The promoted claims are the algebraic/exponent arguments above.

---

## 12. Parent-facing conclusion

G825 crossed the material `H` wall but left the complete divisor family at critical logarithmic scale.  G869 sharpens that conclusion substantially.

Do **not** throw away the `sqrt(d/r)=v^{-1/2}` gain when restoring the exact G790 divisor coefficient.  With `v=r/d`, the G825 prime-normalized shell is weighted by

\[
1/(\phi(v)\sqrt v),
\]

whose tail is summable with `V^{-1/2}` decay.  Consequently every large-divisor shell with `v>=L^A` can be deleted with arbitrary logarithmic strength, while G825 already deletes `d<=HP` by a fixed power.  The only remaining Parseval log problem is the polylog near-top collar `d=r/L^{O(1)}`.

On that collar, the two prime `L^2` densities supply exactly one `1/log P`, and frozen G418's physical macroscopic Route125 log factor consumes it.  Uniform/reduced-frequency centering cannot help because the occupied `(h,p_1)` frequency set has density at most `Q^{-1/4+o(1)}` inside the complete residue space, so removing its rank-one mean changes the Parseval energy by only a power-small fraction.  The exact semiprime baseline can also be removed, but its centered variance is a genuine theorem target, not a free gain.

Thus the next theorem is now very small and very explicit: prove any fixed `L^{-2delta}` improvement over complete Parseval for the inverse-prime sampled second moment (7.7), with enough extra logarithms to pay the fixed tensor budget, **or** keep the unspent outer `mu(r)` through the near-top level family and prove a signed cross-level estimate before triangle/Cauchy destroys it.

That one extra logarithm has not yet been proved.  **M2 and binary Goldbach remain OPEN.**
