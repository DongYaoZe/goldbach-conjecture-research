# G97 RESULT — Route059 fixed-power infrastructure survives in the strict range 0<eta<1/2

Date: 2026-08-29
Durable child: `goldbach-g97-260829`
Logical session: `s_d9856aef158cf6a3014933ca`

## Executive verdict

**Route059 Sections 1–7 survive this hostile source-level audit for every fixed**
[
oxed{0<eta<	frac12,qquad alpha=N^eta,}
]
**provided every analytic bound is written with constants and thresholds depending on (eta), and Route011 is understood in its G44-corrected coprimality-aware form.**

The five requested conclusions are:

1. **[proved_lemma from classical BV + Huang–Li coefficient lemmas]**
   [
   S_1(N^eta)=mathfrak S(N)N+
   O_{A,eta}!left(rac N{log^A N}ight).
   ]
2. **[proved_lemma]**
   [
   M_	riangle(N;N^eta)
   =-mathfrak S(N)C_mu(N)+
   O_{A,eta}!left(rac N{log^A N}ight).
   ]
3. **[proved_lemma, using the repaired Route011 argument]** For a suitable fixed (R=R(A)),
   [
   Hgesqrt Nlog^R N
   Longrightarrow
   mathcal E_{	riangle,H}(N;N^eta)
   =O_{A,eta}!left(rac N{log^A N}ight).
   ]
   The fact that (K=N^{1-eta+o(1)}) is large introduces no per-block loss.
4. **[proved exact algebraically]** Every squarefree composite (m) with
   (P^-(m)>alpha) has exactly zero physical high-divisor coefficient.
5. **[proved bookkeeping]** Prime complements, proper prime powers, and nonprimitive gcd sectors behave exactly as Route059 states after the qualifications below.

The range is strict and method-sharp. At (eta=0), (alpha=1) and (S_1(1)=0), so the first claim is false. At (eta=	frac12), the required truncated moduli reach (sqrt N) times positive powers of (log N), beyond classical BV. For (eta>	frac12), the same obstruction is stronger. This endpoint statement concerns provability from the stipulated inputs; it does not assert that the (S_1) asymptotic itself is false for (etage	frac12).

A fixed polylogarithmic (alpha) is **not** sufficient for the complete infrastructure: it violates the source hypothesis (log Nlllog R) at the coefficient cutoffs, does not yield arbitrary logarithmic decay from the available zero-free-region remainder, and leaves the global nonprimitive (k)-error with only a fixed logarithmic saving.

Goldbach remains open.

## 1. Source-level S1 proof

Let
[
alpha=N^eta,qquad B=(log N)^{A+4},
]
with the internal saving exponent enlarged whenever harmless log slack is needed. Expanding
[
mu^2(N-n)=sum_{b^2mid N-n}mu(b)
]
turns the low-divisor term into prime progressions with modulus
[
q=[b^2,d],qquad dlealpha.
]

Huang–Li's Section 3.1 calculation gives:

- the (b>B) tail is
  [
  ll rac{N(log N)^4}{B};
  ]
- after using the one-shared-prime support for each fixed ((b,d)), the sector
  ((bd,N)>1) is
  [
  ll alpha B(log N)^2;
  ]
- for (ble B),
  [
  qlealpha B^2
  =N^eta(log N)^{2A+8}.
  ]

For every fixed (eta<1/2) and every fixed requested BV loss exponent (eta),
[
N^eta(log N)^{2A+8}
le rac{sqrt N}{(log N)^eta}
]
once (N) exceeds a threshold depending on (A,eta,eta). Standard maximal Bombieri–Vinogradov therefore supplies any prescribed logarithmic saving. Grouping the pairs ((b,d)) by (q=[b^2,d]), with multiplicity at most (	au_3(q)), and repeating Huang–Li's Cauchy step gives
[
E_1(alpha)=O_{A,eta}(N/log^A N).
]

The AP main term is exactly Huang–Li Lemma 3:
[
sum_{dle N^eta}mu(d)log(1/d)
sum_{substack{ble B\(bd,N)=1}}
rac{mu(b)}{arphi([b^2,d])}
=
mathfrak S(N)+O_{A,eta}(log^{-A}N).
]
Its proof invokes Lemma 2 at (R=N^eta), where
(log R=etalog N), so the source condition
(log Nlllog R) holds for fixed positive (eta).

Large-(b), noncoprime, and integer-endpoint errors are all
(O_{A,eta}(N/log^A N)). Hence
[
oxed{
S_1(N^eta)=mathfrak S(N)N+
O_{A,eta}(N/log^A N).
}
]

This is not uniform on the whole open interval (0<eta<1/2). It can be made uniform only after keeping (eta) in a compact subinterval
(eta_0leetale	frac12-eta_0).

## 2. Triangular mean

With (m=N-n), define
[
x_m=leftlceilrac malphaightceil-1
]
and
[
J_N(m)=
sum_{substack{kle x_m\(k,N)=1}}
rac{mu(k)}{arphi(k)}lograc{k}{m}.
]
The exact swapped mean is
[
M_	riangle=
sum_{alpha<m<N}Lambda(N-m)mu(m)J_N(m).
]

Choose any fixed (0<delta<1-eta). If (x_mge N^delta), Huang–Li Lemma 1 is applicable uniformly, since
(log Nledelta^{-1}log x_m), and gives
[
J_N(m)
=-mathfrak S(N)
+O_{eta,delta}!left(
log N,e^{-c_{eta,delta}sqrt{log N}}
ight).
]

If (x_m<N^delta), then
[
mlealpha(x_m+1)ll N^{eta+delta}.
]
The elementary estimate
(sum_{kle x}1/arphi(k)lllog(2x)) yields
(J_N(m)lllog^2N). Since (eta+delta<1), this small range, and the omitted range (mlealpha) in (C_mu(N)), are power-negligible even after von Mangoldt and singular-series factors.

Therefore, for every fixed (A),
[
oxed{
M_	riangle(N;N^eta)
=-mathfrak S(N)C_mu(N)
+O_{A,eta}(N/log^A N).
}
]
This particular mean calculation works for the wider fixed-power range
(0<eta<1); the joint infrastructure is narrowed to
(eta<1/2) by the S1/BV step.

## 3. The repaired high-k block is unaffected by large K

Let
[
I_H=[H,2H)cap[2,K),qquad K=(N-1)/alpha.
]
For one fixed block with
[
Hgesqrt N(log N)^{R(A)},
]
put (D=N/H).

The block mean is a difference of two Huang–Li Lemma-1 initial sums. Both nonempty cutoffs are comparable to (H), so their common
(-mathfrak S(N)) constants cancel, including in a partial top block.

For the physical block, writing (m=dk), expanding (mu^2(dk)), and putting
[
b=gc,qquad g=(b,d),qquad k=gc^2ell
]
gives the exact modulus
[
q=dgc^2=[d,b^2]
]
and the exact prime interval
[
max(0,N-2dH)<nle N-dH,qquad nequiv Npmod q.
]
After truncating (g,c) at suitable fixed log powers,
[
qle DGC^2.
]
Taking (R(A)) large enough puts every such modulus inside maximal BV. The (	au_3(q)) multiplicity and Cauchy estimate are performed for this one block; no sum over the full (K=N^{1-eta}) range occurs.

The G44 coprimality repair is indispensable. Once ((q,N)>1) has been removed, the AP main term retains
[
(d,N)=1,qquad(c,N)=1.
]
Its correct partial sums are
[
U_N(R)=mathcal A(N)
sum_{substack{dle R\(d,N)=1}}
mu(d)h(d)log d
]
and
[
V_N(R)=mathcal A(N)
sum_{substack{dle R\(d,N)=1}}
rac{mu(d)h(d)log d}{d}.
]
The zero-free-region argument gives
[
U_N(R)ll_eta R e^{-c_etasqrt{log R}},
]
while Huang–Li Lemma 2 gives
[
V_N(R)
=-mathfrak S(N)+O_eta(e^{-c_etasqrt{log R}}).
]
The two (-mathfrak S(N)) constants cancel between the endpoints in the physical interval formula.

For (alpha=N^eta), every nonempty endpoint among
(alpha,D/2,D) is at least a constant multiple of (N^eta), so all coefficient estimates are used only where
(log Rasymp_etalog N). The large-(g), large-(c), noncoprime, and endpoint errors are respectively polylog-truncation or power-negligible errors.

Consequently,
[
oxed{
Hgesqrt N(log N)^{R(A)}
Longrightarrow
mathcal E_{	riangle,H}(N;N^eta)
=O_{A,eta}(N/log^A N).
}
]
If (Hge K), the block is empty. Thus enlarging (K) to
(N^{1-eta}) merely adds more high blocks; it does not weaken the uniform estimate for any one qualifying block.

## 4. Exact rough-composite annihilation

For (m>1), set
[
W_{m low,alpha}(m)
=-sum_{substack{dmid m\dlealpha}}mu(d)log d,
qquad
W_{m high,alpha}(m)
=-sum_{substack{dmid m\d>alpha}}mu(d)log d.
]
The strict low/high split is exhaustive, so
[
W_{m low,alpha}(m)+W_{m high,alpha}(m)
=-sum_{dmid m}mu(d)log d
=Lambda(m).
]

If (m) is squarefree composite and (P^-(m)>alpha), the only divisor
(dlealpha) is (d=1), and its logarithm is zero. Hence
[
W_{m low,alpha}(m)=0.
]
Since (Lambda(m)=0),
[
oxed{
P^-(m)>alpha,quad m {m squarefree composite}
Longrightarrow
W_{m high,alpha}(m)=0.
}
]

This zero is exact before any averaging or absolute values. It is a zero of the **physical** high coefficient, not of a separately centered sector. Re-centering this family would introduce a restricted shifted prime–Möbius mean not controlled by the algebra.

## 5. Prime, prime-power, and gcd bookkeeping

The exact exceptions are:

- **Prime complement (m=p).** The complete divisor coefficient is
  (Lambda(p)=log p), so it is not annihilated. On a Goldbach counterexample, if (Lambda(N-p)
e0), then (N-p) must be a proper prime power; otherwise (N=p+q) is already a Goldbach representation. Hence this counterexample contribution is power-negligible.
- **Proper prime-power complement (m=p^a), (age2).** The raw complete divisor coefficient is (log p), not zero. It disappears from (S_1+S_2) because (mu^2(m)=0). The error in replacing the reflected von Mangoldt weight by its squarefree part is (O(sqrt N,operatorname{polylog}N)).
- **Global nonprimitive complementary modulus.** If (kmid N-n), ((k,N)>1), and (Lambda(n)
e0), then (n) is a power of the unique common prime dividing (N). The standard crude bound is
  [
  O(K,operatorname{polylog}N)
  =O(N^{1-eta}operatorname{polylog}N),
  ]
  which is (O_{A,eta}(N/log^A N)) exactly because (eta>0) is fixed.
- **S1 noncoprime pairs.** The corresponding bound is
  (O(N^etaoperatorname{polylog}N)).
- **One high-H block.** Its nonprimitive contribution is
  (O(Doperatorname{polylog}N)le O(sqrt Noperatorname{polylog}N)).

Raw low/high cancellation for a squarefree composite does not require
((m,N)=1). However, if one first deletes ((k,N)>1) and only then excises a composite family, the deleted nonprimitive error must be restored. This is the G91 ordering qualification.

Thus, on a counterexample, the non-negligible physical high support is indeed localized to squarefree composite complements with
[
P^-(m)le N^eta,
]
up to the stated prime-power/gcd errors. This is support localization, not a contradiction and not a centered-sector theorem.

## 6. Exact admissible eta range

For the complete G97 package using only classical BV and the cited coefficient lemmas:
[
oxed{0<eta<	frac12.}
]

Why each boundary is strict:

- At (eta=0), (alpha=1), and the only low divisor is (d=1), with coefficient (log1=0). Thus
  [
  S_1(1)=0,
  ]
  so the claimed (S_1) main term is outright false. Also
  (Kasymp N), so the cited global gcd bound is not negligible.
- At (eta=	frac12), arbitrary-log control of the (b>B) tail forces a polylogarithmic (B), while
  [
  qlealpha B^2
  =sqrt N,(log N)^{	ext{positive power}},
  ]
  outside classical BV.
- For (eta>	frac12), this BV mismatch is larger.

No estimate here is uniform as (eta	o0^+) or
(eta	o(1/2)^-). The notation must be (O_{A,eta}), unless (eta) is declared fixed in the ambient setup.

## 7. Why fixed polylogarithmic alpha is not enough

Let (alpha=(log N)^C) with one fixed (C).

The exact physical rough-composite zero remains true, and the S1 progression moduli are BV-small. But the analytic completion fails at three separate places:

1. Huang–Li Lemmas 1–2 require
   (log Nlllog R). At (R=alpha),
   [
   log R=Cloglog N=o(log N),
   ]
   so the stated lemmas cannot be invoked.
2. Even pretending their remainder retained the form
   (e^{-csqrt{log R}}), at (R=(log N)^C) it becomes
   (e^{-csqrt{loglog N}}), which is larger than
   (log^{-A}N) for every fixed (A>0). It cannot support the arbitrary-log (S_1) main-term completion or the corrected Route011 endpoint cancellation.
3. The global nonprimitive bound has
   [
   K=N/alpha=N/(log N)^C,
   ]
   hence only a fixed logarithmic saving. A single fixed (C) cannot give
   (O_A(N/log^A N)) for every (A).

Therefore the current method genuinely needs a fixed positive power cutoff. A polylogarithmic cutoff may be useful for the exact support lemma, but it is not a proved replacement for Route059's full analytic package.

## Final classification

| Claim | G97 status |
|---|---|
| (S_1(N^eta)=mathfrak S(N)N+O_{A,eta}(N/log^A N)) | **proved** for fixed (0<eta<1/2) |
| Triangular mean (=-mathfrak S(N)C_mu(N)+O_{A,eta}(N/log^A N)) | **proved** |
| Repaired Route011 high-(k) block remains BV-small | **proved**, per block, with G44 coprimality repair |
| Rough squarefree composite has zero physical high coefficient | **proved exact** |
| Prime/prime-power/gcd bookkeeping | **proved with explicit exceptions/order** |
| Uniformity throughout (0<eta<1/2) | **refuted**; constants depend on (eta) |
| Fixed polylogarithmic (alpha) supports the same package | **not justified / refuted for the cited method** |
| Existing Route033 automatically treats the small complement factor | **still false: wrong variable side** |
| Goldbach conjecture | **open** |

No Lean/lake command was run. No push was performed. All G97-created files are under `outputs/G97`.
