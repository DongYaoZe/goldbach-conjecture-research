# G496 TRACE — blind hostile audit of M1 centered covariance

Date: 2026-08-30
Durable child: `goldbach-g496-260830`
Logical session: `s_a3a95c8e19b8efe65c3cf592`

## 0. Blindness / scope discipline

Before freezing `PROVISIONAL.md`, G496 did **not** read `outputs/G461/*` or Route207. Starting input was Route197; Route125 and Route162 were read only to recover the exact normalization/scales explicitly referenced by Route197. No Lean/lake command was run. No push was performed. All project writes are confined to `outputs/G496/`.

Fixed adversarial even target `N` is retained throughout.

## 1. Certified starting scales

Route197 gives the hostile primitive-squarefree M1 fiber

\[
u=p t_1t_2,\qquad \kappa(u)=-8,
\]

with Route125 material frequency

\[
Q=N^{1/2},\qquad M=PT_1T_2,\qquad H=M/Q.
\]

Put

\[
X:=PT_1,\qquad K:=X/Q=H/T_2,\qquad Y:=HT_2.
\]

Hence the exact scale identities are

\[
X=QK,\qquad H=KT_2,\qquad M=QH.
\]

On the hostile face used by Route197, with `tau=log_N P`, `m_-=2-3 beta`, and the upper tiny factor at `sigma_1=3 beta-3/2-epsilon`,

\[
\log_NK=\tau-m_- -\varepsilon.
\]

The limiting top exponent is `1/12`, so `sqrt(K)<N^(1/24)` on strict cells. Route197 also hostile-certifies the fixed-margin inequality

\[
Y=HT_2<q\asymp Q.
\]

A local exact-rational checker independently verified these scale identities and also `K^2<T_1` on the strict M1 strip.

## 2. Exact nonresonant residue map

For each squarefree `q~Q` in the Möbius family, Route197 gives the primitive reciprocal phase in the form

\[
e_q(A_q h\overline{p t_1t_2})
=e_q(A_q(h\bar t_2)\overline{pt_1}),
\]

with `(A_q,q)=1` after the certified nonprimitive descent.

For the nonresonant packet, if

\[
h\bar t_2\equiv h'\bar t_2'\pmod q,
\]

then `Y<q` converts the congruence into

\[
h t_2'=h't_2.
\]

The distinct-prime cross-fiber equality is exactly the deleted resonance `t_2|h`; after removing that packet, the map

\[
(h,t_2)\longmapsto h\bar t_2\pmod q
\]

is injective.

## 3. Exact centered decomposition

After fixed-order tensor separation of the smooth Route125 weights, fix one tensor packet. Write the bounded/product-side coefficient as `a_{p,t1}` and the frequency-side coefficient as `b_{h,t2}`. Polynomial logarithmic weights are restored later.

For reduced residues `r mod q`, define

\[
F_q(r)=\sum_{pt_1\equiv r(q)}a_{p,t_1},
\qquad
A_q=\sum_{(pt_1,q)=1}a_{p,t_1},
\]

and center only the principal reduced-residue component:

\[
F_q^\circ(r)=F_q(r)-\frac{A_q}{\varphi(q)}.
\]

Define the nonresonant phase field

\[
B_q(r)=\sum_{(h,t_2)\in\mathrm{NR}}
 b_{h,t_2}
 e_q\!\left(A_q^{\rm phase}\,h\bar t_2\bar r\right).
\]

(Here `A_q^{phase}` denotes the fixed-target phase numerator and is unrelated to the total mass `A_q` above.) Then the original `q`-packet splits **exactly** as

\[
\sum_{r(q)}^*F_q(r)B_q(r)
=
\sum_r^*F_q^\circ(r)B_q(r)
+
\frac{A_q}{\varphi(q)}\sum_r^*B_q(r).
\tag{3.1}
\]

Thus centering creates a covariance plus a separate principal packet; it is not legitimate to silently discard the second term.

## 4. Principal packet is genuinely lower order

By the Ramanujan-sum identity,

\[
\sum_r^*B_q(r)
=
\sum_{h,t_2}b_{h,t_2}c_q(A_q^{\rm phase}h\bar t_2).
\]

Since `(A_q^{phase}t_2,q)=1` and `q` is squarefree,

\[
|c_q(A_q^{\rm phase}h\bar t_2)|\le (q,h).
\]

Also `|A_q|/\varphi(q)\ll X/Q` at the power scale. Summing `q` first and using

\[
(q,h)=\sum_{d\mid(q,h)}\varphi(d),
\qquad
\sum_{q\asymp Q}(q,h)\ll Q\tau(h)N^{o(1)},
\]

gives

\[
\mathcal P_{nr}
\ll
\frac XQ T_2\sum_{h\le H}\sum_{q\asymp Q}(q,h)N^{o(1)}
\ll XHT_2N^{o(1)}.
\]

Using `X=QK` and `H=KT_2`,

\[
\boxed{\mathcal P_{nr}\ll QH^2N^{o(1)}}.
\]

Relative to the critical pre-Poisson scale `Q^2H`, this is smaller by `H/Q=N^{beta-1+o(1)}`, hence power-negligible throughout M1. The principal term is therefore not the obstruction.

## 5. Frequency-side L2 energy: PASS

Let

\[
\mathcal E_B:=\sum_{q\asymp Q}|\mu(q)|
\sum_{r(q)}^*|B_q(r)|^2.
\]

Expanding the square and substituting `x=bar r` gives Ramanujan kernels. For two pairs `i=(h,t_2)`, `j=(h',t_2')`, their kernel is

\[
c_q\!\left(A_q^{\rm phase}(h\bar t_2-h'\bar t_2')\right).
\]

Because all denominators and `A_q^{phase}` are units modulo `q`, its gcd is controlled by the integer determinant

\[
\Delta_{ij}=h t_2'-h't_2.
\]

Diagonal pairs contribute

\[
\ll Q^2Y N^{o(1)},\qquad Y=HT_2.
\]

For off-diagonal nonresonant pairs, exact injection gives `Delta != 0`, and `|Delta|<q` by `Y<q`. For fixed nonzero `Delta`,

\[
\sum_{q\asymp Q}|c_q(\Delta)|
\le
\sum_{q\asymp Q}(q,\Delta)
\ll Q\tau(\Delta)N^{o(1)}.
\]

There are at most `Y^2 N^{o(1)}` weighted pairs, so

\[
\mathcal E_B
\ll
Q^2Y+QY^2
\ll Q^2Y N^{o(1)},
\]

because `Y/Q` has a fixed-power margin below one on every strict hostile cell. Hence

\[
\boxed{\mathcal E_B\ll Q^2HT_2N^{o(1)}}.
\tag{5.1}
\]

This part of the proposed centered covariance mechanism is valid. A finite checker independently verified the reduced-residue/Ramanujan energy identity on several squarefree moduli and the gcd divisor identity used above.

## 6. Product-side centered L2 energy: exact character formula

Let

\[
\mathcal E_F:=\sum_{q\asymp Q}|\mu(q)|
\sum_{r(q)}^*|F_q^\circ(r)|^2.
\]

Reduced-residue character Parseval gives the exact identity

\[
\boxed{
\mathcal E_F
=
\sum_{q\asymp Q}\frac{|\mu(q)|}{\varphi(q)}
\sum_{\substack{\chi\pmod q\\\chi\ne\chi_0}}
\left|\sum_{p,t_1}a_{p,t_1}\chi(pt_1)\right|^2.
}
\tag{6.1}
\]

Because the middle-prime and tiny-prime dyadic ranges are separated, the integer factorization `n=pt_1` is unique at this scale. Therefore the compressed coefficient sequence `a_n` has

\[
\sum_n|a_n|^2\ll XN^{o(1)}.
\tag{6.2}
\]

The crucial question is whether (6.1) is automatically `<< QX`. It is not.

## 7. High-conductor spectrum: the desired QX bound is valid

Decompose each nonprincipal character modulo squarefree `q` according to its primitive conductor `d|q`. Up to standard local coprimality/inclusion-exclusion factors, summing the `q` multiples of a fixed `d` produces weight

\[
\sum_{q\asymp Q\atop d\mid q}\frac1{\varphi(q)}
\ll \frac{N^{o(1)}}d.
\tag{7.1}
\]

On a dyadic primitive-conductor block `d~D`, the standard multiplicative large sieve gives

\[
\sum_{d\sim D}\sum_{\chi\bmod d}^{*}
\left|\sum_n a_n\chi(n)\right|^2
\ll (D^2+X)XN^{o(1)}.
\]

After the `1/d` weight this is

\[
\ll (D+X/D)XN^{o(1)}.
\]

For

\[
D\ge K=X/Q,
\]

both `D<=Q` and `X/D<=Q`, so summing dyadically yields

\[
\boxed{\mathcal E_F^{d\ge K}\ll QX N^{o(1)}}.
\tag{7.2}
\]

Thus the hoped-for centered variance is genuinely true on the high-conductor part.

## 8. Low induced conductors are the missing packet

The same argument leaves

\[
\boxed{
\mathcal E_{<K}:=
\sum_{d<K}\frac{N^{o(1)}}d
\sum_{\chi\bmod d}^{*}
\left|\sum_{p,t_1}a_{p,t_1}\chi(pt_1)\right|^2.
}
\tag{8.1}
\]

Principal centering modulo `q` removes only `chi_0 mod q`; it does **not** remove nonprincipal characters induced from a smaller conductor `d|q`.

A generic large-sieve treatment of (8.1) gives only

\[
\mathcal E_{<K}\ll X^2N^{o(1)},
\]

at the bottom conductor blocks, i.e. exactly a factor `K` larger than `QX=X^2/K`.

This is not a cosmetic issue. A coefficient-uniform claim that centering alone forces `QX` is false: if a bounded coefficient sequence is concentrated in a fixed nonprincipal character class modulo some `d_0<K`, then every `q` multiple of `d_0` retains the induced character, giving an energy contribution of order `X^2/d_0`, larger than `QX` by `K/d_0`.

For the **actual prime-product coefficient class**, this toy example is not a counterexample. It shows instead that one needs an additional low-conductor semiprime/prime-character variance theorem. Potential exceptional real characters make such a polynomial-conductor claim genuinely nontrivial; it cannot be replaced by ordinary principal centering or by the primitive large sieve.

No such low-conductor theorem is supplied by Route197.

## 9. Cauchy ledger and the exact sqrt(K) recurrence

For the covariance term in (3.1), Cauchy gives

\[
|\mathcal C_{nr}|
\le
\mathcal E_F^{1/2}\mathcal E_B^{1/2}.
\]

If the missing estimate

\[
\mathcal E_{<K}\ll QX N^{o(1)}
\tag{9.1}
\]

were available, then (5.1), (7.2) and `X=QK`, `H=KT_2` would give

\[
(QX)^{1/2}(Q^2HT_2)^{1/2}
=Q^2H,
\]

so the entire positive `sqrt(K)` occupancy loss would indeed disappear.

But with the unconditional generic bound `E_<K << X^2`, the low-conductor part contributes

\[
X\,(Q^2HT_2)^{1/2}
=Q^2H\sqrt K,
\]

because `H=KT_2`. This is exactly the Route197 benchmark defect.

Therefore the algebraic centering does not by itself recover the `sqrt(K)` factor; it merely localizes that factor to the low induced-character spectrum `d<K`.

## 10. Logarithmic-lift budget

Route125's exact physical weight contains

\[
\frac{\log b\,\log f}{\log(mf)}.
\]

On the central macroscopic cells, `log f/log(mf)=O(1)` while `log b=O(log N)`, so the literal logarithmic lift alone costs one power of `L=log N`; smooth tensorization, dyadic partitions and partial summation add only a finite further `L^{O(1)}` budget.

Hence even a critical pre-Poisson bound `Q^2H L^{C_0}` becomes `N L^{C_0}` after restoring the original `H^{-1}` Poisson prefactor. That is **not** `o(N/L)`.

The repaired theorem target must therefore give either:

- arbitrary logarithmic saving strong enough to dominate the fixed lift/tensor budget, e.g. `L^{-A}` for `A>C_0+1`; or
- on a fixed-power `K=N^kappa`, any genuine `K^{-eta}` saving, which dominates every fixed polylogarithm.

This is consistent with Route197's stated sufficient target `S_nr <<_A QM L^{-A}`, since `QM=Q^2H`.

## 11. Blind verdict before reading G461/Route207

**REPAIR.**

What survives:

1. exact principal/covariance decomposition;
2. principal packet is power-negligible;
3. exact nonresonant injection;
4. frequency-side energy `E_B << Q^2HT_2`;
5. product-side high-conductor centered energy `E_F^{d>=K} << QX`;
6. if a low-conductor estimate `E_<K << QX` is supplied, the Cauchy algebra really gives raw `Q^2H`.

What does **not** follow from Route197 + centering alone:

\[
\mathcal E_F\ll QX.
\]

The missing part is precisely the induced nonprincipal conductor range `d<K`. Without a new theorem/projection for it, the best positive bound falls back to `Q^2H sqrt(K)` and no entire occupancy recovery is certified.

Goldbach remains OPEN.

## 12. Post-PROVISIONAL unblinding: G461/Route207 comparison

Blind `PROVISIONAL.md` was frozen read-only before any G461/Route207 read.

Frozen blind SHA-256:

`d649eb97980e09610125fcd6ff1180a5a4e202da411d7fd7d5a6fcd14b25df75`.

Only after that freeze did G496 read:

- `synthesis/PARENT_ROUTE_207_M1_centered_covariance_critical_reduction.md`;
- `outputs/G461/RESULT.md`;
- `outputs/G461/TRACE.md`.

The blind audit agrees with G461 on:

1. the exact M1 scale algebra `X=QK`, `H=KT2`, `Y=HT2`;
2. the nonresonant `(h,t2)` injection;
3. the principal/covariance decomposition;
4. the principal packet being power-negligible;
5. the frequency-side energy `V_B << Q^2 Y N^o(1)`;
6. the formal Cauchy identity showing that **if** `V_A << QX`, then the raw covariance is `Q^2 H`;
7. the critical logarithmic-lift warning.

The hostile disagreement is exactly G461 RESULT/TRACE equation (5.2):

`V_A << (Q + X/Q) ||c||_2^2 N^o(1)`

for the centered distribution over **all nonprincipal characters modulo q**, justified there by “the standard multiplicative large sieve, obtained … after conductor decomposition.”

That conductor decomposition is incomplete. Writing each character modulo squarefree `q` as induced from a primitive character of conductor `d|q`, the `q`-multiplicity contributes weight about `1/d`, not `1/Q`. The primitive large sieve on a dyadic conductor block `d~D` therefore gives

\[
(D+X/D)X N^{o(1)}.
\]

This is `O(QX)` only once `D>=X/Q=K`. For `D<K`, the second term is larger than `QX` and one is left with the packet `E_<K` displayed in the blind audit.

Thus the Montgomery--Vaughan primitive large sieve does not justify G461 (5.2) for the full all-character variance. The cached primary source (H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119--134) was rechecked after unblinding; its cached PDF SHA-256 is

`720058876b871e8d1fef22acb285550a227ae9e3b1bedaa042f6d62f3299e8b9`.

The same paper explicitly groups characters induced from a common primitive character later in the paper; nothing in the large-sieve statement erases those repetitions for free.

A finite stress test makes the logical error concrete. Take a bounded sequence `a_n=chi_3(n)` and sum centered energies over squarefree `q~Q` divisible by `3`. The induced nonprincipal character from conductor `3` alone contributes a growing fraction of, and eventually exceeds, the claimed `(Q+X/Q)||a||_2^2` benchmark as `K=X/Q` grows. This toy sequence is **not** the physical prime-product coefficient; it proves that G461's claimed coefficient-uniform consequence cannot follow from centering + the primitive large sieve alone.

For the actual prime-product coefficient class, the correction is theorem-facing rather than a literal counterexample: one must prove a new low-conductor prime/semiprime character variance estimate, isolate exceptional characters, or project the `d<K` spectrum explicitly before invoking the high-conductor large sieve.

## 13. Final hostile verdict

**REPAIR.**

Route207 should not currently be labeled a proved structural reduction with unconditional `V_A << QX`. Its safe replacement is:

\[
V_A
\ll
QX N^{o(1)}+\mathcal E_{<K},
\]

where

\[
\mathcal E_{<K}
=
\sum_{d<K}\frac{N^{o(1)}}d
\sum_{\chi\bmod d}^{*}
\left|\sum_{p,t_1}a_{p,t_1}\chi(pt_1)\right|^2
\]

(with the exact local coprimality packets restored at `N^{o(1)}` / polylog cost).

Combined with the valid frequency energy,

\[
|\mathcal D_{nr}|
\ll
\big(QX+\mathcal E_{<K}\big)^{1/2}
\big(Q^2HT_2\big)^{1/2}N^{o(1)}.
\]

- If `E_<K << QX`, the desired raw `Q^2H` follows.
- With only generic positive control `E_<K << X^2`, the old `Q^2H sqrt(K)` defect returns exactly.

So G461's new covariance object remains useful, but the full `sqrt(K)` recovery is **not yet certified**. The missing input is now sharply localized to low induced character conductors rather than the whole centered product distribution.

After the original `H^{-1}` Poisson factor, a critical `Q^2H` estimate is still only `N`; the Route125 logarithmic lift and tensor restoration require arbitrary-log saving beyond criticality (or any fixed-power `K^{-eta}` gain on fixed-power cells).

Goldbach remains OPEN.

## 14. Source hashes after unblinding

- Route197: `e081608c12408e1585da2cb3747a5a00d2a938ce5ed324effda0317b2fb971d1`.
- Route207: `286450f0a990335c3619918b4a381062315bf74180612d60df69c137c95fc2be`.
- G461 frozen RESULT: `ee9eb02945c0b8d10572b4890ff6ec0cf2fd51e6a52158c5b4ff3a6346b89e56`.
- G461 TRACE: `aebeba468c2a76edfe51154a9a3d7fcc452f2bf5f9b4c32c8383d6136bd22c2e`.
- Montgomery--Vaughan primary PDF: `720058876b871e8d1fef22acb285550a227ae9e3b1bedaa042f6d62f3299e8b9`.

## 15. Freeze / completion audit

Blind `PROVISIONAL.md` remained read-only and unchanged after unblinding.

- PROVISIONAL SHA-256: `d649eb97980e09610125fcd6ff1180a5a4e202da411d7fd7d5a6fcd14b25df75`.
- Final `RESULT.md` frozen read-only SHA-256: `e7833af41bc74eb4e419738c1ca8ce2cb423037c9ded5b50d8f1ef6297bd6887`.

No edit to either frozen file is permitted after these hashes. Final scope validation follows this TRACE-only append.
