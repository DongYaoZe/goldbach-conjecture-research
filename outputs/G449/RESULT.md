# G449 RESULT — M2 short-frequency-first attack

Date: 2026-08-30  
Durable child: `goldbach-g449-260830`  
Logical session: `s_da159f9df55791fa21113c27`

## Executive verdict

**NO CURRENT FIXED-POWER M2 DELETION, but a positive exact short-frequency dual compression and a sharper theorem target. Goldbach remains OPEN.**

For the unavoidable residual-free balanced M2 cell
\[
\frac47<\beta<\frac7{12},\qquad
Q=N^{1/2},\qquad
P_1P_2=:U=QH=N^\beta,
\qquad H=N^{\beta-1/2},
\]
one separated Route125 nonzero packet has, at power scale,
\[
\mathcal B
=\frac1H\sum_{q\sim Q}^{\rm sf}\mu(q)
 \sum_{h\sim H}
 \sum_{p_1,p_2} W(q,h,p_1,p_2)
 e_q\!\left(Nh\overline{p_1p_2}\right).
\tag{449.1}
\]
The weight can be tensor-separated with only polylogarithmic loss by the already certified Route125 smooth-localizer machinery, so the essential issue is the displayed reciprocal phase.

The main G449 finding is that **Poisson summation in the short material frequency `h` is exact and exposes why shortness alone cannot save a power**.  For one separated smooth frequency weight `w(h/H)`, on the primitive layer `(Nu,q)=1`, `u=p_1p_2`, define
\[
\widehat w(\xi)=\int_{\mathbb R}w(x)e(-x\xi)\,dx.
\]
Then
\[
\boxed{
\frac1H\sum_{h\in\mathbb Z}w(h/H)e_q(Nh\bar u)
=\sum_{\substack{v\in\mathbb Z\\v\equiv N\bar u\pmod q}}
\widehat w(-Hv/q).
}
\tag{449.2}
\]
Hence, after an arbitrary-logarithmic Fourier tail,
\[
|v|\ll V\log^C N,
\qquad
\boxed{V=Q/H=N^{1-\beta}},
\tag{449.3}
\]
and the reciprocal phase has become the exact product congruence
\[
\boxed{uv\equiv N\pmod q.}
\tag{449.4}
\]
The decisive scale identity is
\[
\boxed{UV=(QH)(Q/H)=Q^2=N.}
\tag{449.5}
\]
Thus short-frequency Poisson does not create a missing power: it exchanges the short Fourier family of length `H` for a dual family of length `Q/H`, while the semiprime variable has length `QH`.  The Route125 factor `H^{-1}` is exactly cancelled by the Poisson Jacobian `H`.

Equivalently, for each fixed `q` and effective dual `v`, (449.4) places `u~U` in one residue class modulo `q`; there are `U/q~H` possible integer lifts at power scale.  Therefore
\[
\#q\times\#v\times\#u\text{-lifts}
\asymp Q\cdot(Q/H)\cdot H=Q^2=N.
\tag{449.6}
\]
This is the exact short-frequency conservation law behind the critical wall.

A second exact compression confirms that this is not merely crude counting.  Expanding the product congruence by multiplicative characters gives
\[
\mathbf 1_{uv\equiv N\, (q)}
=\frac1{\varphi(q)}\sum_{\chi\bmod q}\chi(u)\chi(v)\overline{\chi(N)}
\tag{449.7}
\]
on the primitive unit layer.  Put
\[
V_{q,\chi}=\sum_{v}\Psi_q(v)\chi(v),
\qquad
P_{i,\chi}=\sum_{p_i\sim P_i}a_i(p_i)\chi(p_i).
\]
Then the h-Poisson dual packet is
\[
\mathcal D
=\sum_{q\sim Q}^{\rm sf}\frac{\mu(q)}{\varphi(q)}
 \sum_{\chi\bmod q}\overline{\chi(N)}
 V_{q,\chi}P_{1,\chi}P_{2,\chi}.
\tag{449.8}
\]
The standard multiplicative large sieve gives
\[
\sum_{q,\chi}|V_{q,\chi}|^2\ll Q^{2+o(1)}V,
\qquad
\sum_{q,\chi}|P_{1,\chi}P_{2,\chi}|^2\ll Q^{2+o(1)}U,
\tag{449.9}
\]
because `V<Q`, `U=QH<Q^2`, and the ordered two-prime representation multiplicity is `N^{o(1)}`.  Cauchy therefore yields
\[
\boxed{
\mathcal D\ll Q^{-1}(Q\sqrt V)(Q\sqrt U)N^{o(1)}
=Q\sqrt{UV}\,N^{o(1)}
=Q^2N^{o(1)}=N^{1+o(1)}.
}
\tag{449.10}
\]
So preserving `h` first and only then applying the large sieve lands at the same critical exponent as Route190/G418, but in a Fourier-dual coordinate with **no Gauss-sum mystery**.  The critical wall is the scale identity `UV=Q^2`.

The sharp whole-family theorem target is therefore:
\[
\boxed{
\mathcal D\ll Q^2H^{-\theta}N^{o(1)}
}
\tag{449.11}
\]
for any fixed `theta>0` on a compact M2 beta-strip, uniformly in fixed adversarial `N` and the legal Route125 smooth localizers.  Equivalently, before the original `H^{-1}` prefactor,
\[
\boxed{
\sum_{q\sim Q}^{\rm sf}\mu(q)
\sum_{h\sim H}\sum_{p_1,p_2}
W e_q(Nh\overline{p_1p_2})
\ll Q^2H^{1-\theta}N^{o(1)}.
}
\tag{449.12}
\]
Any positive fraction of `H` recovered in this genuinely joint correlation gives
\[
\mathcal B\ll N^{1-\theta(\beta-1/2)+o(1)},
\tag{449.13}
\]
and deletes that M2 strip.

No current primary theorem checked below proves (449.11).

---

## 1. Exact starting normalization and primitive descent

The balanced residual-free cell is not an endpoint artifact.  Route162/G406 gives
\[
u=p_1p_2,\qquad p_1,p_2\asymp N^{\beta/2},\qquad p_1\ne p_2,
\]
for every fixed `4/7<beta<7/12`.  Route125 supplies the exact material-frequency scale
\[
H=U/Q=N^{\beta-1/2}.
\]
Thus
\[
N^{1/14+o(1)}<H<N^{1/12+o(1)}\ll Q.
\]

Route156/G418 already certify exact numerator-gcd descent.  If
\[
d=(Nh,q),\qquad q=dq',
\]
then the phase descends exactly to modulus `q'`; nontrivial `d` layers are power-saving after the certified ledger.  Hence the unique fixed-power worst layer for G449 is the primitive `d=1` layer.  G449 does not spend the short-frequency gain on gcd restoration.

The exceptional outer semiprimes with `(N,u)>1` are also harmless for any later reciprocity/Kloosterman interface: a prime `p_i~N^{beta/2}` dividing fixed `N` has only `N^{o(1)}` choices.  With one prime forced, trivial restoration after `H^{-1}` is at most
\[
QP_iN^{o(1)}=N^{1/2+\beta/2+o(1)}=o(N),
\]
uniformly in the M2 strip.  Thus the hard reciprocity layer may be taken with `(N,u)=1`.

---

## 2. Poisson in `h`: exact short-frequency conservation

For completeness, apply ordinary Poisson summation to
\[
f(x)=w(x/H)e(Nx\bar u/q).
\]
With the Fourier convention above,
\[
\sum_hw(h/H)e(Nh\bar u/q)
=H\sum_{k\in\mathbb Z}
\widehat w\!\left(H(k-N\bar u/q)\right).
\]
Put
\[
v=N\bar u-qk.
\]
Then `v≡N\bar u (mod q)` and (449.2) follows.  Since `w` is smooth compactly supported, for every fixed `A,C`
\[
\widehat w(\xi)\ll_{A,C}(1+|\xi|)^{-A},
\]
so restricting to `|v|<=V log^C N` costs `O_A(N^{-A})` after all polynomially many dyadic/tensor families.

Multiplying `v≡N\bar u` by `u` gives (449.4).  Because the primitive layer has `(N,q)=1`, every surviving `v` is also a unit modulo `q`.

This operation is conceptually close to undoing the earlier Route125 Poisson expansion: the original `H^{-1}` normalization and the new Poisson factor `H` cancel exactly.  Therefore one cannot claim an `H` gain merely because the material frequency interval is short.

A crude count already gives the sharp power wall.  For `u~U=QH`, a fixed unit residue modulo `q~Q` has `asymp H` possible interval representatives.  Summing over `V=Q/H` dual frequencies and `Q` moduli gives (449.6).  Prime/semiprime density only supplies logarithms; the Route125 logarithmic lift has a macroscopic logarithmic weight, so this count cannot safely be promoted to `o(N/log N)`, let alone a fixed-power deletion.

---

## 3. How much of `H` is actually needed?

There are two useful normalizations.

### 3.1 After critical compression

Once one has reached (449.10), **any**
\[
H^{-\theta},\qquad\theta>0,
\]
is enough.  Since
\[
H=N^{\beta-1/2},
\]
the final `N`-saving is
\[
N^{-\theta(\beta-1/2)}.
\]

### 3.2 Relative to the old frequency-by-frequency direct-FS deficit

G406's residual-free balanced semiprime direct-FS exponent is
\[
1+\Delta_{FS}(\beta),
\qquad
\Delta_{FS}(\beta)=\frac{7\beta-4}{8}.
\]
If a refinement of that architecture recovered `H^theta`, then saving requires
\[
\theta(\beta-1/2)>\Delta_{FS}(\beta),
\]
i.e.
\[
\boxed{
\theta>\theta_{FS}(\beta)
:=\frac{7\beta-4}{8(\beta-1/2)}.
}
\tag{449.14}
\]
This threshold increases from `0` at the lower `beta=4/7` collar to
\[
\boxed{\theta_{FS}(7/12)=1/8.}
\]
Therefore an averaged-frequency theorem recovering `H^{1/8+epsilon}` would, in principle, beat the direct-FS deficit uniformly over the entire open M2 strip.  The stronger Route190/G449 compression lowers the needed new gain from that quantitative fraction to **any positive fraction** of `H`.

---

## 4. Additive reciprocity: a sharp fixed-`u` threshold

For `(q,u)=1`, additive reciprocity gives exactly
\[
e_q(Nh\bar u)
=e_u(-Nh\bar q)e\!\left(\frac{Nh}{qu}\right).
\tag{449.15}
\]
The Archimedean factor is benign here because
\[
\frac{NH}{QU}=1.
\]
It is a smooth bounded phase on a dyadic box and may be separated with polylogarithmic loss.

For a fixed semiprime modulus `u~U`, the essential reciprocal bilinear sum is now
\[
T_u=\sum_{q\sim Q}\mu(q)b_q
\sum_{h\sim H}a_he_u(-Nh\bar q),
\qquad QH=U.
\tag{449.16}
\]
Suppose a fixed-`u` theorem gave
\[
T_u\ll U^{1-\sigma+o(1)}.
\tag{449.17}
\]
If the outer semiprime moduli are then restored absolutely, the Route125 packet is
\[
\frac1H\sum_{u\sim U}|T_u|
\ll Q^2H\,U^{-\sigma+o(1)}.
\tag{449.18}
\]
To beat the critical `Q^2`, one needs
\[
H<U^\sigma.
\]
Since
\[
H=U^{a(\beta)},
\qquad
a(\beta)=\frac{\beta-1/2}{\beta}
=1-\frac1{2\beta},
\]
the exact fixed-modulus threshold is
\[
\boxed{\sigma>a(\beta).}
\tag{449.19}
\]
On M2,
\[
\boxed{
1/8<a(\beta)<1/7.
}
\]
Consequently:

- a fixed-`u` reciprocal theorem with `sigma<=1/8` gives **no M2 subregion**;
- a theorem with `sigma>1/8` would give the lower substrip
  \[
  \beta<\frac1{2(1-\sigma)};
  \]
- a uniform `sigma>1/7` would cover the full open M2 strip.

This is substantially stronger than the weakest joint theorem (449.11), because (449.17) throws away all outer semiprime cancellation.

---

## 5. Completion to genuine Kloosterman sums: exact full-dual obstruction

To test current complete-Kloosterman theorems literally, fix `u=c` after reciprocity.  Let
\[
b_q=\mu(q)B(q/Q)
\]
include the legal smooth `q` localizer and define its finite Fourier transform modulo `c`
\[
F_c(n)=\sum_{q\bmod c}b_qe_c(-nq).
\tag{449.20}
\]
Fourier inversion gives the exact completion
\[
\boxed{
T_c=\frac1c\sum_h a_h\sum_{n\bmod c}F_c(n)S(n,Nh;c),
}
\tag{449.21}
\]
where `S` is the classical complete Kloosterman sum.  Parseval gives
\[
\boxed{
\sum_{n\bmod c}|F_c(n)|^2
=c\sum_q|b_q|^2\asymp cQ
}
\tag{449.22}
\]
at power scale.

This is the completion defect: the actual coefficient `mu(q)` is rough, so `F_c` is a **full-modulus, modulus-dependent dual array**.  If `b_q` were a smooth coefficient with no arithmetic sign, its Fourier transform would be effectively supported at dual length `c/Q=H`; but the Möbius factor prevents that support statement.  Uniform Davenport-type additive Möbius bounds give logarithmic pointwise savings, not the fixed power required here, and Parseval still forces total energy `cQ`.

### 5.1 Blomer–Pascadi 2026

Their Theorem 1.1 accepts arbitrary coefficient arrays and arbitrary moduli; in the critical equal-length regime it saves `c^{-1/32}` over the complete-bilinear critical bound.  Padding the short `h` array to length `c` makes (449.21) a literal theorem input.  Using
\[
\|a\|_2\asymp H^{1/2},
\qquad
\|F_c\|_2\asymp(cQ)^{1/2},
\qquad HQ=c,
\]
one gets
\[
\boxed{T_c\ll c^{1-1/32+o(1)}.}
\tag{449.23}
\]
Restoring the semiprime `c~U` family absolutely and the original `H^{-1}` factor gives
\[
\mathcal B\ll Q^2H\,U^{-1/32+o(1)}.
\tag{449.24}
\]
The ratio to the critical `Q^2` is
\[
H U^{-1/32}
=N^{(31/32)\beta-1/2}.
\]
It is still a positive power throughout M2: its exponent is `3/56` at `beta=4/7` and `25/384` at `beta=7/12`.  Thus the literal `c^{-1/32}` theorem gives no M2 deletion.

### 5.2 Pascadi 2026 favorable semiprime modulus

Pascadi's Theorem 1.2/Example 1.3 can save about `c^{-1/12}` for favorable balanced semiprime moduli, but its advertised strong specialization is a square-root-length complete-bilinear phenomenon.  Our completed array `F_c` has full length `c`, so this favorable specialization is **not literally available** for (449.21).

Even if one granted the hypothetical fixed-`c` saving `c^{-1/12}` anyway, (449.18) would leave the ratio
\[
H U^{-1/12}
=N^{11\beta/12-1/2},
\]
whose exponent is `1/42` at `beta=4/7` and `5/144` at `beta=7/12`.  Hence even this over-generous use would not produce a nonempty M2 deletion strip.

Pascadi Corollary 7.9 does allow a short average over moduli divisible by a **fixed common divisor** and allows modulus-dependent arrays only when they are dominated pointwise by fixed envelope sequences.  One may group semiprimes `c=p_1p_2` by a fixed `p_1`, but the full-dual array `F_c(n)` is `c`-dependent and only has the power-scale envelope `|F_c(n)|<=Q`.  The resulting envelope norm loses the completion energy and the corollary is far above the critical Route125 target.  There is no free average over the varying first prime, and no common nontrivial divisor for the entire M2 family.

### 5.3 Milićević–Qin–Wu 2025/26

Their current arbitrary-modulus theorem for normalized complete Kloosterman bilinear forms accepts unequal lengths under explicit conditions.  The specialization with one argument of length `H` and the full dual argument of length `c` is source-legal, but the new theorem's first displayed factor
\[
H^{-1/2}c^{1/6}
\]
is `>1` throughout M2, so the new bound is not power-saving in this orientation.

Their baseline Pólya–Vinogradov estimate supplies a factor `H^{-1/2}`.  However Fourier completion from (449.20) has increased the coefficient energy by exactly `H^{1/2}` relative to the original `QH=c` reciprocal rectangle.  The two factors cancel, returning only the fixed-`c` trivial scale `T_c\ll c^{1+o(1)}`.  Thus there is again no recovered fraction of `H`.

### 5.4 Interface conclusion

The strongest current complete-Kloosterman inputs checked here fail from opposite sides:

1. keeping the actual rough `mu(q)` creates a full-length, `c`-dependent dual array;
2. pretending the dual array were short would place its length near
   \[
   c/Q=H=c^{1/8+o(1)}\text{ to }c^{1/7+o(1)},
   \]
   far shorter than the square-root-type ranges where the strongest complete-bilinear savings operate.

So completion does not turn `H<<Q` into a usable current theorem gain.

---

## 6. Divisor switching: exact balanced shifted-product target

From the h-Poisson congruence (449.4), write
\[
\boxed{p_1p_2v-N=kq.}
\tag{449.25}
\]
Because
\[
(p_1p_2)\,V=UV=N,
\qquad q\asymp Q=N^{1/2},
\]
generic dyadic `k` has size at most `Q` and includes a macroscopic `k~Q` block.  The exact `k=0` piece requires `p_1p_2v=N`; it is supported on divisors of fixed `N` and is power-negligible.  Small-`k` collars can be retained separately; they do not remove the generic balanced block.

Divisor switching itself does not lower the power count.  There are `UV=N` power-scale triples `(p_1,p_2,v)`, and for each shifted integer `p_1p_2v-N` the number of divisors `q~Q` is `N^{o(1)}`.  Thus the switched trivial scale is again
\[
N^{1+o(1)}.
\]

A sufficient switched theorem would be, for some `theta>0`,
\[
\boxed{
\sum_{p_1,p_2,v}W
\sum_{\substack{q\sim Q\\q\mid p_1p_2v-N}}\mu(q)
\ll N H^{-\theta}N^{o(1)}.
}
\tag{449.26}
\]
Equivalently one may keep the balanced equation `p_1p_2v-kq=N` and ask for the same gain without taking the `q` family absolutely.  This is a fixed-target, signed balanced-divisor / semiprime-short-variable correlation theorem; ordinary divisor switching is only the algebraic reformulation, not the needed estimate.

---

## 7. Bilinear `(h,p_1p_2)` viewpoint

At fixed `q`, one may group `u~U` by its residue modulo `q` and regard
\[
\sum_{h\sim H}\sum_{u\sim U}a_hc_u e_q(Nh\bar u)
\]
as a bilinear inverse matrix.  Since `U/q=H`, each residue receives about `H` interval lifts at the power scale.  A fixed-`q` Cauchy/Parseval treatment therefore sees the same `H` multiplicity and does not improve (449.6).  The residual-free semiprime coefficient is not an oscillatory signed coefficient that could cancel these lifts automatically.

Completing this bilinear form in `h` is precisely (449.2); completing in the reciprocal variable creates the full-dual array of Section 5.  Thus the two obvious one-variable completions lead to the two already identified walls.

Factoring the reciprocity modulus `u=p_1p_2` by CRT does not currently help either.  Completing the original `q`-coefficient modulo a prime factor `p_i~N^{beta/2}=Q^beta` asks for strong Möbius/trace cancellation at moduli strictly beyond the classical square-root distribution scale `Q^{1/2}`.  No such theorem was found in the audited current complete-Kloosterman interfaces.

---

## 8. Exact no-go / theorem-target hierarchy

G449 does **not** prove that no future short-frequency theorem can delete M2.  It proves the following sharper current-state statements.

### Proved algebraic/analytic reductions

1. `h`-Poisson gives the exact dual congruence `uv≡N (mod q)` with `V=Q/H` and `UV=Q^2`.
2. Ordinary character large sieve in this dual coordinate gives exactly `Q^2N^{o(1)}`.
3. Additive reciprocity converts the problem to a fixed-semiprime-modulus rectangle of lengths `Q` and `H` with product `U`.
4. Divisor switching converts it to `p_1p_2v-kq=N` without changing the critical volume.
5. Full completion of the rough `mu(q)` coefficient produces a modulus-dependent array of length `U` and energy `UQ`.

### Weakest sufficient new theorem

The most economical whole-family target is (449.11):
\[
\boxed{
\sum_{q\sim Q}^{sf}\frac{\mu(q)}{\phi(q)}
\sum_{\chi\bmod q}\bar\chi(N)V_{q,\chi}P_{1,\chi}P_{2,\chi}
\ll Q^2H^{-\theta}N^{o(1)},\quad \theta>0.
}
\]
This is the h-Poisson dual of Route190's joint Gauss theorem target.  It asks for **any fixed positive fraction of the short material frequency length** beyond separate large-sieve diagonals.

### Stronger fixed-modulus target

If one insists on treating each semiprime modulus `u` independently and restoring `u` absolutely, a theorem of shape
\[
T_u\ll U^{1-\sigma}
\]
must satisfy `sigma>a(beta)`.  Thus one needs more than `1/8` saving for even a nonempty M2 strip and more than `1/7` for the whole open M2 range.

### Direct-FS average-frequency target

Without first reaching the critical character/Poisson compression, an `H^theta` average-frequency gain must satisfy (449.14), with worst requirement `theta>1/8` at the top edge.

These three formulations are consistent: the joint whole-family theorem is the weakest because it keeps every available correlation instead of taking the semiprime-modulus family absolutely.

---

## 9. Primary theorem ledger

The following current primary interfaces were checked at theorem level.

1. **Alexandru Pascadi**, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, GAFA (2026).  Theorem 1.1 gives arbitrary-modulus complete-bilinear saving near square-root lengths; Theorem 1.2/Example 1.3 gives the favorable approximately `c^{-1/12}` balanced-semiprime-modulus saving; Corollary 7.9 gives a modulus average under a fixed common divisor and pointwise fixed-envelope hypotheses.  None is a literal short-`h`, full-dual M2 deletion theorem.
2. **Valentin Blomer and Alexandru Pascadi**, *Bilinear Forms with Kloosterman Sums via Quadratic Characters* (2026).  Theorem 1.1 gives `c^{-1/32}` at the complete critical range with arbitrary coefficients and arbitrary moduli.  This is literal after full completion but quantitatively insufficient by (449.24); the unequal-length theorems do not remove the full-dual obstruction.
3. **Djordje Milićević, Xinhua Qin and Xiaosheng Wu**, *Bilinear forms with Kloosterman sums and moments of twisted L-functions* (2025/26).  The arbitrary-modulus theorem is source-legal for `M=H,N=c`, but its new bound has a non-saving branch there; its Pólya–Vinogradov branch exactly compensates completion energy and produces no M2 power gain.

The literature check is a theorem-interface audit, not an exhaustive novelty claim.

---

## 10. Claim classification

| Claim | G449 status |
|---|---|
| Balanced M2 normalization `U=QH`, `H=N^{beta-1/2}` | **inherited hostile-certified / independently checked** |
| Exact Poisson formula (449.2) | **proved lemma** |
| Dual product congruence `uv≡N (mod q)` | **proved exact** |
| Scale conservation `UV=Q^2=N` | **proved exact** |
| Dual ordinary large-sieve wall `D<<Q^2 N^{o(1)}` | **proved from standard large sieve** |
| Shortness `H<<Q` alone gives fixed-power saving | **refuted** |
| Any joint `H^{-theta}`, `theta>0`, after critical compression deletes a compact M2 strip | **proved conditional implication** |
| Direct-FS frequency averaging needs at most `H^{1/8+epsilon}` uniformly across M2 | **proved exponent calculation** |
| Fixed-`u` theorem with saving `u^{-sigma}` needs `sigma>1/8` for any M2 substrip | **proved threshold** |
| Fixed-`u` theorem with `sigma>1/7` would cover full open M2 | **proved threshold** |
| Blomer–Pascadi `c^{-1/32}` deletes M2 | **no; quantitative no-go** |
| Pascadi favorable `c^{-1/12}` deletes M2 | **no; interface mismatch and even hypothetical exponent is insufficient** |
| MQW unequal-length complete theorem deletes M2 | **no; non-saving branch / completion-energy cancellation** |
| Divisor switching alone saves a power | **no; exact volume remains critical** |
| Current fixed-power M2 deletion found | **NO** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The short material frequency is real, but it is not a spare factor.  Performing the most favorable operation first shows exactly where it goes:
\[
\boxed{
H^{-1}\sum_{h\sim H}\quad\xrightarrow{\text{Poisson in }h}\quad
v\sim Q/H,\qquad U\cdot(Q/H)=Q^2.
}
\]
The usual frequency count cancels the Route125 prefactor because the dual residue class has `U/q=H` physical lifts.  Standard character compression of the resulting product congruence confirms the same `N^1` wall.

Therefore the correct next theorem is not “a better pointwise reciprocal sum” in the abstract.  It is a **joint fixed-target correlation theorem that recovers any positive fraction of `H` while retaining the `mu(q)` modulus sign and the balanced semiprime coefficients**—equivalently (449.11), (449.12), or the switched form (449.26).  Current complete-Kloosterman results lose the shortness either through a full dual coefficient array or through a fixed-modulus saving below the exact `1/8`–`1/7` threshold.

No M2/H5 deletion or Goldbach proof is obtained.
