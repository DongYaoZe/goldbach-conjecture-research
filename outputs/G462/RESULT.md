# G462 RESULT — near-primitive M2 joint Gauss moment: exact root-number reassembly and first obstruction

Date: 2026-08-30  
Durable child: `goldbach-g462-260830`  
Logical session: `s_f39d3df9066aaad1dff4dcc2`

## Classification

**Status:** `proved structural no-go / sharpened theorem target`. No fixed positive power gain was found for the Route194 near-primitive M2 joint Gauss moment. The strongest new statement is an exact primitive-character Gauss orthogonality formula showing that the linear root-number/Gauss phase reassembles the original reciprocal additive kernel before any Cauchy step. Thus root-number orthogonality is not an independent cancellation source: its top divisor term is literally the hard M2 packet.

A second source-facing audit shows that the most natural successor transformations also stop short:

1. on prime conductors the modulus Möbius sign is constant (`mu(r)=-1`), so no gain can be attributed solely to `mu(r)`;
2. additive reciprocity converts the packet to a **balanced-semiprime-modulus Möbius inverse sum** with lengths `Q*H=U`; current arbitrary-composite multiplicative-coefficient Kloosterman bounds give only logarithmic savings there, while Korolev's fixed-power theorem requires a **prime** modulus;
3. feeding the complete `h` family into Bettin--Chandee Theorem 1 is legal but still loses a fixed power throughout `4/7<beta<7/12`;
4. current Kuznetsov/complete-Kloosterman results do not attach without completing a physical variable and introducing a full dual-frequency family, at which point the known Cauchy/Parseval energy returns the critical wall.

Therefore G462 certifies no M2 deletion. The first exact obstruction is the top-divisor term in primitive Gauss orthogonality, and the minimal stronger target is a genuinely new fixed-target semiprime-modulus Möbius inverse bilinear/trilinear theorem (equivalently, the Route194 near-primitive joint Gauss theorem) with any fixed positive power saving.

**Goldbach remains OPEN.**

---

## 1. Certified Route194 starting point

On the residual-free balanced-semiprime M2 anatomy,

\[
\frac47<\beta<\frac7{12},\qquad
Q=N^{1/2},\qquad
H=N^{\beta-1/2},\qquad
P_1P_2=:U=N^\beta=QH.
\tag{1.1}
\]

Route194, after the G446/G448 conductor repair, reduces every fixed-power conductor drop and leaves only

\[
r=QN^{-o(1)},\qquad s=q/r=N^{o(1)},
\tag{1.2}
\]
with the primitive slice `s=1` indispensable.

For `s=1`, the exact theorem-facing moment is

\[
\boxed{
\mathfrak G_{\rm prim}
=
\sum_{r\sim Q}^{sf}\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi},
}
\tag{1.3}
\]
where, for one separated Route125 localizer,

\[
H_\chi=\sum_{h\sim H}a_h\overline{\chi(h)},
\qquad
P_{i,\chi}=\sum_{p_i\sim P_i}b_i(p_i)\chi(p_i).
\tag{1.4}
\]

The original Poisson normalization is `H^{-1}`. Ordinary conductor-aware Cauchy plus the primitive multiplicative large sieve gives only

\[
\mathfrak G_{\rm prim}\ll Q^2H N^{o(1)},
\tag{1.5}
\]
so a theorem

\[
\mathfrak G_{\rm prim}\ll Q^2H N^{-\eta}
\tag{1.6}
\]
for any fixed `eta>0` would delete M2. G462 asks whether the Gauss/root-number phase itself exposes such a gain before separate Cauchy.

No nonexistent lift sign `mu(s)` is used: on the primitive numerator layer exact conductor factorization gives

\[
\mu(q)\tau_q(\chi)=
\mu(r)\chi^*(s)\tau_r(\chi^*)\times(\text{target phase}),
\tag{1.7}
\]
so the lift Möbius sign cancels exactly, as certified by Routes194/G446/G448.

---

## 2. New exact lemma: primitive Gauss orthogonality

Let `r` be squarefree and let `(ab,r)=1`. Define

\[
K_r(a,b):=
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\chi(a)\overline{\chi(b)},
\qquad
\tau_r(\chi)=\sum_{x\bmod r}\chi(x)e_r(x).
\tag{2.1}
\]

### Lemma 2.1 — exact divisor formula

For squarefree `r`,

\[
\boxed{
K_r(a,b)
=
\sum_{d\mid r}\phi(d)
 e_d\!\left(b\bar a\,\overline{r/d}\right),
}
\tag{2.2}
\]
where every inverse in the `d`-term is taken modulo `d`, and the `d=1` phase is interpreted as 1.

Equivalently, writing `t=r/d`,

\[
\boxed{
\frac{K_r(a,b)}{\phi(r)}
=e_r(b\bar a)
+
\sum_{\substack{t\mid r\\t>1}}
\frac1{\phi(t)}
 e_{r/t}\!\left(b\bar a\,\bar t\right).
}
\tag{2.3}
\]

**Proof.** Primitive-character orthogonality gives, for a unit `y mod r`,

\[
\sum_{\chi\bmod r}^{*}\chi(y)
=
\sum_{\substack{d\mid r\\y\equiv1\pmod d}}
\mu(r/d)\phi(d).
\tag{2.4}
\]

Open the Gauss sum in (2.1) and put `c=b\bar a mod r`. The condition in (2.4) is `x\equiv c (mod d)`. Write `r=dt`. Since `r` is squarefree, `(d,t)=1`. CRT gives

\[
\sum_{\substack{x\bmod r\;*\\x\equiv c\pmod d}}e_r(x)
=
 e_d(c\bar t)
 \sum_{y\bmod t}^{*}e_t(y\bar d)
=
 e_d(c\bar t)\mu(t).
\tag{2.5}
\]

The coefficient from (2.4) is another `mu(t)phi(d)`. Because `t` is squarefree, `mu(t)^2=1`, yielding (2.2). Equation (2.3) follows from `phi(r)=phi(d)phi(t)`. ∎

This identity was finite-checked by `CHECKER.py` on 444 unit pairs over prime and squarefree-composite conductors.

### Corollary 2.2 — prime conductor

For a prime `p`, every nonprincipal character is primitive and (2.3) becomes

\[
\boxed{
\frac1{p-1}
\sum_{\chi\ne\chi_0}
\tau_p(\chi)\chi(a)\overline{\chi(b)}
=
e_p(b\bar a)+\frac1{p-1}.
}
\tag{2.6}
\]

Thus a normalized linear average of primitive root numbers is not an extra random phase. It is exactly the reciprocal additive character, up to the principal-removal correction.

---

## 3. Exact reassembly of the primitive M2 moment

In (1.3), put

\[
u=p_1p_2.
\]

The character factor is

\[
\tau_r(\chi)\chi(u)\overline{\chi(Nh)}.
\]

Applying (2.3) with `a=u`, `b=Nh` gives

\[
\frac1{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\chi(u)\overline{\chi(Nh)}
=
\boxed{e_r(Nh\bar u)}
+
\sum_{\substack{t\mid r\\t>1}}
\frac1{\phi(t)}
 e_{r/t}(Nh\bar u\bar t).
\tag{3.1}
\]

The boxed `t=1` term is exactly the physical Route190/Route194 reciprocal phase. Therefore dual character orthogonality sends the primitive Gauss moment back to the original signed reciprocal packet:

\[
\boxed{
\sum_{r\sim Q}^{sf}\mu(r)
\sum_{h\sim H}\sum_{p_1,p_2}
W\,e_r(Nh\overline{p_1p_2})
}
\tag{3.2}
\]
plus the explicit lower-modulus primitive-projector terms in (3.1).

For prime `r`, the correction is simply `1/(r-1)`. Its full physical contribution is power-small: before the `H^{-1}` Poisson factor it is at most

\[
\ll QH^2 N^{o(1)},
\tag{3.3}
\]
and after `H^{-1}` it is `QH=N^{\beta+o(1)}`. Hence the prime-conductor root-number reassembly is, at the M2 fixed-power scale, literally the original reciprocal packet.

`CHECKER.py` independently verifies five toy prime-conductor joint moments with arbitrary coefficient arrays and finds

\[
\frac1{p-1}\sum_{\chi\ne\chi_0}
\tau_p(\chi)\overline{\chi(N)}H_\chi U_\chi
=
\sum_{h,u}a_hb_u e_p(Nh\bar u)
+
\frac{(\sum_h a_h)(\sum_u b_u)}{p-1}.
\tag{3.4}
\]

### First exact obstruction

Equation (3.1) is the first exact obstruction requested by G462:

> **The top divisor `d=r` (equivalently `t=1`) in primitive Gauss orthogonality is exactly the original reciprocal M2 kernel.**

There is no root-number orthogonality gain to harvest without simultaneously proving new cancellation in the physical `r,h,p_1,p_2` packet itself.

The smaller-divisor terms do not remove this obstruction. Polynomial `t` corresponds to a lower modulus and is easier at fixed-power level; subpower `t` can remain near-critical, but the `t=1` main term is present regardless.

---

## 4. Why the modulus Möbius sign is not a standalone gain

The surviving conductor sign in Route194 is `mu(r)`. It is genuine, unlike the cancelled lift sign `mu(s)`. But it cannot be treated as a free random sign.

Restrict the near-primitive family to prime conductors `r~Q`. Then

\[
\mu(r)=-1
\tag{4.1}
\]
identically. The prime-modulus family has cardinality `Q/log Q`, only logarithmically thinner than the full dyadic modulus family, and its ordinary character/prime-polynomial energies remain at the same fixed **N-power** scales certified in G450.

This does not prove that the prime-modulus signed physical sum is large; the reciprocal phase may still cancel. It proves the narrower hostile statement:

\[
\boxed{
\text{any successful power saving cannot be explained solely by oscillation of }\mu(r).
}
\tag{4.2}
\]

A proof must exploit the reciprocal/Gauss/prime-frequency phase jointly.

---

## 5. Additive reciprocity exposes the minimal new arithmetic theorem

On the primitive numerator layer `(r,Nh)=1`, and with `(r,u)=1`, additive reciprocity gives

\[
\boxed{
 e_r(Nh\bar u)
=e\!\left(\frac{Nh}{ru}\right)
 e_u(-Nh\bar r).
}
\tag{5.1}
\]

On the balanced M2 geometry

\[
r\asymp Q,\qquad h\asymp H,\qquad
u=p_1p_2=:u\asymp U=QH.
\tag{5.2}
\]

Since `N~Q^2`, the Archimedean phase in (5.1) has bounded smooth variation:

\[
\frac{Nh}{ru}\asymp1.
\tag{5.3}
\]

The hard arithmetic object is therefore the semiprime-modulus inverse sum

\[
\boxed{
\sum_{u=p_1p_2\asymp U}c_u
\sum_{h\asymp H}a_h
\sum_{r\asymp Q}\mu(r)b_r
e_u(-Nh\bar r),
\qquad QH=U.
}
\tag{5.4}
\]

This is a useful new theorem-facing coordinate: the inverse variable has length `Q`, the extra additive parameter has length `H`, and their product is **exactly the modulus scale `U`**. Thus ordinary bilinear completion is again at a critical product, not in a long overdetermined range.

---

## 6. Primary-source audit: multiplicative coefficients in incomplete Kloosterman sums

### 6.1 Korolev — arbitrary composite modulus gives no fixed power here

M. A. Korolev, *On Kloosterman sums with multiplicative coefficients*, Izv. Math. 82 (2018), 647--661, arXiv:1610.09171. The locally cached primary TeX was read directly.

For

\[
S_q(x;f)=\sum_{n\le x}^{'}f(n)e_q(an^*+bn),
\]
Korolev Theorem 3 states, for arbitrary sufficiently large `q`,

\[
\sqrt q(\log q)^{1+2\gamma}\le x\le q,
\qquad
\tau(q)\le(\log q)^{\gamma/4},
\]
that

\[
|S_q(x;f)|
\le281x\frac{\log\log\log q}{\gamma\log\log q}.
\tag{6.1}
\]

Apply the scale comparison from (5.4):

\[
q=u\asymp U=N^\beta,\qquad x=Q=N^{1/2}.
\tag{6.2}
\]

Because `beta<1`, `Q` is far longer than `sqrt(U)` and the size hypothesis is satisfied; because `u=p_1p_2` is squarefree semiprime, `tau(u)=4`. Korolev also requires the inverse numerator to be coprime to `u`. Here `p_i\asymp P>H`, so `p_i\nmid h`; the only exceptional case is `p_i\mid N`. A fixed adversarial `N` has only `O(1)` prime divisors in the dyadic `P`-range. Freezing one such `p_i` reduces the two-prime family from length `U=P^2` to length `P`, giving after the `H^{-1}` restoration the trivial power scale `QP=N^{1/2+\beta/2+o(1)}<N^{19/24+o(1)}`. Thus these noncoprime numerator layers are fixed-power harmless, and on the remaining generic layer Korolev's hypotheses are legal. But (6.1) saves only iterated logarithms, not `N^{-eta}`.

Korolev Theorem 5 is much stronger for `f=mu`:

\[
\sum_{n\le x}\mu(n)e_q(an^*+bn)
\ll_\varepsilon xq^{-c\varepsilon^4},
\qquad q^{1/2+\varepsilon}\le x\le q,
\tag{6.3}
\]
**but it assumes that `q` is prime**. In (5.4), the modulus is the balanced semiprime `u=p_1p_2`, so Theorem 5 does not attach.

CRT factorization of the semiprime modulus does not reduce (5.4) to two legal copies of (6.3): treating one prime modulus leaves the other inverse phase as a nonmultiplicative oscillatory coefficient in `r`, outside Korolev's theorem.

Thus the natural source-facing fixed-power Möbius-Kloosterman theorem misses G462 precisely at the **composite balanced-semiprime modulus**.

### 6.2 Gong--Jia — explicit arbitrary-modulus theorem also only log-saves

Gong--Jia, *Kloosterman Sums with Multiplicative Coefficients*, arXiv:1401.4556, prove for arbitrary modulus an estimate containing the term

\[
\frac{x}{\sqrt{\log\log(6x)}}.
\tag{6.4}
\]

At (6.2) this cannot deliver a fixed positive N-power after the full `h,u` restoration. It therefore does not close Route194.

---

## 7. Full `h` average in Bettin--Chandee: legal but still above critical

A potential loophole is to use the reciprocity form (5.4) as one single Bettin--Chandee trilinear sum rather than freezing `h`.

Bettin--Chandee Theorem 1 bounds

\[
\sum_{a,m,n}\nu_a\alpha_m\beta_n
 e\!\left(\vartheta\frac{a\bar m}{n}\right)
\tag{7.1}
\]
by

\[
\|\alpha\|\|\beta\|\|\nu\|
\left(1+\frac{|\vartheta|A}{MN}\right)^{1/2}
\left((AMN)^{7/20}(M+N)^{1/4}
+(AMN)^{3/8}(AN+AM)^{1/8}\right)N^{o(1)}.
\tag{7.2}
\]

Use the literal G462 map

\[
A=H,\qquad M=Q,\qquad N=U=QH,\qquad \vartheta=-N_{\rm Goldbach}.
\tag{7.3}
\]

The numerator factor is harmless because

\[
\frac{|\vartheta|A}{MN}
\asymp\frac{NH}{QU}
=\frac{N}{Q^2}\asymp1.
\tag{7.4}
\]

At fixed-power level the coefficient norm product is

\[
\|\alpha\|\|\beta\|\|\nu\|
\asymp(Q U H)^{1/2}=U.
\tag{7.5}
\]

Since `AMN=HQU=U^2` and `M+N~U`, the first BC term has N-exponent

\[
\boxed{E_{BC,1}=\frac{39\beta}{20}.}
\tag{7.6}
\]

The second has

\[
\boxed{E_{BC,2}=2\beta-\frac1{16}.}
\tag{7.7}
\]

The required physical pre-Poisson critical scale is

\[
Q^2H=N^{\beta+1/2}.
\tag{7.8}
\]

Therefore the BC excesses are exactly

\[
\boxed{
E_{BC,1}-(\beta+1/2)=\frac{19\beta-10}{20}>0,
}
\tag{7.9}
\]

\[
\boxed{
E_{BC,2}-(\beta+1/2)=\beta-\frac9{16}>0.
}
\tag{7.10}
\]

Both are strictly positive for every `4/7<beta<7/12`. The first term is the worse one. Hence even the **complete joint `h` trilinear average** in Bettin--Chandee is weaker than the Route194 critical wall.

`CHECKER.py` verifies these rational exponent identities at the endpoints and an interior point.

---

## 8. Root-number powers, hyper-Kloosterman sums, and why squaring is not free

For primitive `chi`, the normalized root number

\[
\epsilon_\chi=\tau_r(\chi)/\sqrt r
\]
has modulus one. Higher powers of Gauss sums can indeed produce complete hyper-Kloosterman sums after character orthogonality; this is a standard finite-harmonic phenomenon, and recent root-number/Voronoi identities exploit it in automorphic settings.

But G462 contains only **one linear Gauss factor**. Creating `tau(chi)^2` by Cauchy or by pairing the moment with its conjugate also creates the positive energy

\[
|H_\chi P_{1,\chi}P_{2,\chi}|^2,
\tag{8.1}
\]
whose exact diagonal scales are already fixed-power saturated by G450. Thus Deligne/complete-hyper-Kloosterman cancellation obtained only after squaring does not automatically improve the original linear moment.

Kwan--Leung, *Character sum, reciprocity, and Voronoi formula*, Bull. Lond. Math. Soc. 57 (2025), proves a sophisticated four-variable character-sum reciprocity and uses repeated Petersson/Poisson/Voronoi operations in a genuine automorphic framework. Their root-number factors are glued to modular-form Fourier coefficients and trace formulae; the theorem is not a black-box estimate for

\[
\epsilon_\chi H_\chi P_{1,\chi}P_{2,\chi}
\]
averaged over the varying conductors `r~Q`. The necessary automorphic coefficient/trace structure is absent from (1.3). Hence this literature suggests a mechanism, not a source-legal attachment.

---

## 9. Kuznetsov / modern complete-Kloosterman interface remains mismatched

G423 independently audited the current complete-Kloosterman literature through 2026-08-30, including Pascadi, Milićević--Qin--Wu, Blomer--Pascadi, Kerr--Shparlinski--Wu--Xi, Bettin--Chandee, Wright, Irving and related prime-variable results.

The strong 2025--26 theorems control kernels such as

\[
S(am,n;c)
=\sum_{x\bmod c}^{*}e_c(amx+n\bar x)
\tag{9.1}
\]
inside bilinear forms. The G462 main term is instead the **incomplete reciprocal coefficient**

\[
e_r(Nh\bar u)
\quad\text{or, after reciprocity,}\quad
e_u(-Nh\bar r).
\tag{9.2}
\]

To create (9.1), one must complete a physical variable. That introduces a full dual-frequency family. Existing project source audits show that applying Cauchy/Parseval at this interface restores the same critical Fourier energy rather than a fixed positive power gain.

So there is currently no literal Kuznetsov substitution that transforms (1.3) into an already-proved complete-Kloosterman bilinear theorem while keeping fixed `N` and the complete `r,h,p_1,p_2` family.

---

## 10. Prime Dirichlet polynomial correlations

G450 proves that separate moments of `H_chi`, either prime polynomial, and legal same-box semiprime cells are fixed-power saturated. G462 does not find a contradiction to the possibility of a **joint anti-correlation** between

\[
\epsilon_\chi\overline{\chi(N)}H_\chi
\quad\text{and}\quad
P_{1,\chi}P_{2,\chi}.
\tag{10.1}
\]

For genuinely separated prime boxes, such a mixed theorem is not ruled out by the diagonal lower bounds for each separate factor. But proving it would itself be the new theorem Route194 asks for. No primary source audited here states a varying-modulus, fixed-adversarial-target theorem with a fixed positive power saving for this exact joint profile.

Thus prime-polynomial correlation remains a plausible **new theorem direction**, not a completed estimate.

---

## 11. Minimal stronger theorem after G462

The character formulation remains clean:

### Target A — near-primitive joint Gauss theorem

For some fixed `eta>0`, uniformly on compact M2 beta strips,

\[
\boxed{
\sum_{r\sim Q}^{sf}\frac{\mu(r)}{\phi(r)}
\sum_{\chi\bmod r}^{*}
\tau_r(\chi)\overline{\chi(N)}
H_\chi P_{1,\chi}P_{2,\chi}
\ll Q^2H N^{-\eta}.
}
\tag{11.1}
\]

### Target B — reciprocity-equivalent semiprime-modulus theorem

A more arithmetic formulation would control the exact fixed-target family

\[
\boxed{
\sum_{u=p_1p_2\asymp U}c_u
\sum_{h\asymp H}a_h
\sum_{r\asymp Q}\mu(r)b_r
 e_u(-Nh\bar r)
\ll Q^2H N^{-\eta},
\qquad U=QH,
}
\tag{11.2}
\]
with the legal Route125 smooth localizers and coprimality restrictions restored.

This is substantially more specialized than a generic Kloosterman theorem: the modulus `u` is a balanced product of two primes, the inverse coefficient is Möbius, the short additive family has exactly complementary length `H=U/Q`, and the target `N` is fixed adversarially.

Korolev Theorem 5 shows that fixed-power Möbius cancellation of this type is plausible for a **prime modulus**, but the balanced-semiprime modulus in (11.2) is precisely the missing interface.

Any fixed positive `eta` in either (11.1) or (11.2), after restoring the `H^{-1}` Poisson factor, gives

\[
N^{1-\eta+o(1)}=o(N/\log N)
\]
and deletes the residual-free M2 core.

---

## 12. Reusable verdict table

| Candidate mechanism | G462 verdict |
|---|---|
| Exact conductor decomposition / use `mu(s)` | already certified; `mu(s)` cancels and is unavailable |
| Linear root-number / epsilon-factor orthogonality | **no free gain**; exact top-divisor term is the original reciprocal kernel |
| Dual primitive-character orthogonality | **exact reassembly**, equation (3.1) |
| Average only with `mu(r)` | insufficient as standalone explanation; prime conductor slice has constant sign |
| Restrict to prime conductors | still fixed-power critical under standard methods; root-number average exactly returns reciprocal phase |
| Additive reciprocity | useful coordinate change; gives semiprime-modulus Möbius inverse family at `QH=U` |
| Korolev arbitrary-composite theorem | only logarithmic/iterated-log saving in this range |
| Korolev fixed-power Möbius theorem | requires prime modulus; G462 modulus is balanced semiprime |
| Bettin--Chandee with full `h` family | legal but fixed-power worse than Route194 throughout M2 |
| Squaring root numbers to get complete/hyper-Kloosterman sums | reintroduces diagonal-saturated positive moment |
| Existing Kuznetsov / complete-Kloosterman theorems | wrong kernel without a completion that restores critical dual energy |
| Mixed prime-polynomial/root-number correlation | **open; plausible new theorem direction** |
| Fixed positive power gain for full near-primitive M2 | **not obtained** |
| Goldbach conjecture | **OPEN** |

---

## 13. Source provenance

Project/source hashes used directly:

- `tasks/G462.md`: `988576B8C75E68C40A1C3A4427F9F0ECA02B7E15593350C2AE4C1935EA8AF7CE`
- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- Route190: `92BC30A96972EC5575F51A46C63479C87DCF5A3E2738A8C2659B30981AA28707`
- Route194: `E7565D430C0B32FFCAEC57A0212BA554D604C8E875AC080107AF9B6567B54A58`
- G418 RESULT: `7005A9EF592FDC99CE9FDF66388498F87F67A97E8681432FA82E60AB6B1F6B07`
- G446 RESULT: `1DCD32763ACB578102130560F25877883C01E732D75287D6F0878B678EDB0AD9`
- G448 RESULT: `339B6DB84BCFA3E115449BE68B82DEA7755DF177019DE0573C0016B218339D0C`
- G450 RESULT: `84A0760370FDABE80361F65775894B81FE0A09B94597C1F298C842CAFEA6E548`
- G423 RESULT: `099F6F12308C336C95DB228A759ABC4CFEA50F972912959D115297BECE32925C`
- Korolev primary TeX cache: `7FEC569881822E0EFC731E2875301E2553E3BF1D7E426C04BEB841D78F17A9E5`
- Bettin--Chandee primary transcription: `62F31CDB3D1B0F7585CD5A63CFCE7ABBAD8C0F6542F78D9DD55121F26B02557E`

Current external source check also included Kwan--Leung, *Character sum, reciprocity, and Voronoi formula*, BLMS 57 (2025), 3797--3823, DOI `10.1112/blms.70218`.

No withdrawn Dong--Robles--Zeindler theorem was used.

---

## Bottom line

G462 does not cross the Route194 wall. It does, however, isolate a sharper obstruction than “the separate moments are saturated”:

\[
\boxed{
\text{the linear primitive Gauss/root-number transform is an exact Fourier reparametrization of the original reciprocal M2 kernel.}
}
\]

For prime conductors this statement is especially transparent:

\[
\frac1{p-1}\sum_{\chi\ne\chi_0}
\tau_p(\chi)\chi(u)\overline{\chi(Nh)}
=
e_p(Nh\bar u)+\frac1{p-1}.
\]

So no power saving can come merely from calling the Gauss factor a root number and averaging it. The missing input must control the same arithmetic correlation in a genuinely stronger way — most naturally the balanced-semiprime-modulus Möbius inverse family (11.2), or an equivalent joint large-values/spectral theorem which keeps `r,h,p_1,p_2` coupled.

**No M2 deletion is proved. Binary Goldbach remains OPEN.**
