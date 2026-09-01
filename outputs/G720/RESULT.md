# G720 RESULT — strict-blind Fouvry–Shparlinski attack on prescribed U1 J=7

Date: 2026-08-31  
Durable child: `goldbach-g720-260831`  
Logical session: `s_17bdaff68d74a7b48d885e0c`

## Verdict

\[
\boxed{\textbf{EXACT PRE-POSITIVE FS2011 REATTACHMENT, BUT NO J=7 CLOSURE.}}
\]

G720 finds a genuine structural simplification that was worth testing hostilely: on the original U1 equality packet, before the positive character norm is opened, the physical reciprocal phase and the accompanying Archimedean phase combine **exactly** by additive reciprocity into the prime-reciprocal phase treated by Fouvry–Shparlinski 2011.

However, after restoring the actual hard-prime, prescribed-seven-window residual, giant-prime, slope/material and principal-centering families, the strongest source-legal FS2011 estimates remain **fixed-power supercritical** relative to the physical `N/log N` target throughout the maintained strict equality strip

\[
\frac9{16}<\beta<\frac7{12}.
\]

The best ready-made FS2011 average-modulus theorem leaves an absolute power excess

\[
\boxed{
N^{\,5\beta/6-11/24}
}
\]

above `N`, whose limiting exponent ranges from

\[
\boxed{\frac1{96}\quad\text{to}\quad\frac1{36}.}
\]

Thus no fixed logarithmic saving, including the one logarithm needed by the hostile-certified `J=7` frontier, can bridge the gap.

The result is therefore a **proved exact attachment + source-level no-go for this FS2011 black-box route**, not an impossibility theorem for all future sparse-modulus reciprocal-prime estimates. A future theorem that simultaneously exploits the seven-prime sparse factorization of the varying modulus and the hard-prime reciprocal oscillation could still improve this frontier.

`J=7` U1 equality remains **OPEN**. Goldbach remains **OPEN**.

---

## 1. Strict-blind status

The task required that `outputs/G687` not be read before a provisional result was frozen.

G720 independently derived the phase identity, source mapping, all exponent comparisons and the provisional verdict, wrote `PROVISIONAL.md`, then froze it read-only with SHA-256

`3EC4CD572052622547F208F26A841070544AA749E808CA550BA2D87A79AF4B1A`.

Only after that freeze was `outputs/G687` opened.

One procedural blemish is recorded rather than hidden: before the freeze, a broad project text search surfaced one **parent-frontier metadata sentence** saying that unfinished G687 had attempted an FS2011 reattachment and appeared to find local fixed-power savings. No `outputs/G687` file, formula, checker, exponent or verdict was read. The literal task fence was preserved, and the detailed derivation below was independent.

Post-freeze, G687 was found to be unfinished: it contains only `checker.py` and a copy of the FS2011 text, no `RESULT.md` or `TRACE.md`. Its checker independently verifies the same reciprocity identity and the same absolute FS3.3 exponent wall. This agreement is comparison evidence only; G687 is not used as certified mathematical input.

---

## 2. Hostile-certified U1 J=7 linear packet

Fix one adversarial even target `N`. On the hostile-certified strict U1 equality strip put

\[
Q_0=N^{1/2},\qquad
P=N^\beta,\qquad
H=P/Q_0,
\]

and

\[
R=H^2=N^{2\beta-1},
\qquad
G=Q_0/R=N^{3/2-2\beta}.
\]

Then exactly

\[
\boxed{R=H^2,\qquad RG=Q_0,\qquad HRG=P.}
\tag{2.1}
\]

For one prescribed residual component with exactly seven primes in fixed positive-power windows and deterministic one-count, G562's hostile-certified pre-triangle packet has the form

\[
\frac1H
\sum_{0<|h|\ll H}c_h
\sum_{n\asymp P}\eta_n
\sum_{r\asymp R}\mu(r)
\sum_{p\asymp G}^{p\ \mathrm{prime}}
\Gamma_{n,h}(r,p)
 e_n(-Nh\overline{rp})
 e\!\left(\frac{Nh}{rpn}\right),
\tag{2.2}
\]

up to the already-audited smooth/gcd localizers.

Here:

- `n\asymp P` is the hard prime modulus/family;
- `r\asymp R` is the squarefree prescribed-seven-window residual;
- `p\asymp G` is the giant prime;
- the physical Möbius/`kappa`/root-number and one-count data stay inside the actual joint coefficient until the step where G720 explicitly discards them by absolute values;
- the normalized material coefficient satisfies the inherited bounded-total-variation/Poisson-moment normalization;
- the equality hard `n` family can be reassembled to a genuine von Mangoldt family with **zero fixed-log cost** at its natural power scale; the complementary Type-I piece is fixed-power negligible.

Hostile-certified Route301/G635 gives the conservative complete **linear** restoration budget

\[
\boxed{B_{\rm lin,eq}\le3.}
\tag{2.3}
\]

outside the explicit residual/prime density factors.

Hostile-certified Route335 says generic prescribed-window `J=7` currently sits exactly at

\[
N(\log N)^{-1+o(1)},
\]

so any genuine additional fixed negative logarithmic power in the fully restored signed linear packet would suffice.

G720 asks whether FS2011 supplies it before positivity.

---

## 3. Exact additive reciprocity: the FS prime-reciprocal phase is already present

Set

\[
d=rp\asymp RG=Q_0.
\]

Since `n\asymp P` and `P>Q_0` by a fixed power on the strict strip, `n>d`; on the physical prime support `(n,d)=1` automatically.

Choose inverses `\bar d` modulo `n` and `\bar n` modulo `d`. The standard additive inverse reciprocity identity is

\[
\frac{\bar d}{n}+\frac{\bar n}{d}
\equiv
\frac1{dn}\pmod1.
\tag{3.1}
\]

Multiply by `Nh`. Then

\[
-\frac{Nh\bar d}{n}+\frac{Nh}{dn}
\equiv
\frac{Nh\bar n}{d}\pmod1.
\]

Therefore the **two physical factors in (2.2) collapse exactly**:

\[
\boxed{
 e_n(-Nh\bar d)
 e\!\left(\frac{Nh}{dn}\right)
 =e_d(Nh\bar n).
}
\tag{3.2}
\]

No Taylor expansion, completion, Cauchy inequality or error term occurs in (3.2). In particular, the Archimedean phase is not an extra amplitude to be controlled; it is exactly the reciprocity correction required to move the inverse from modulus `n` to modulus `d`.

Thus the original pre-positive packet contains, literally, a Fouvry–Shparlinski prime-reciprocal sum in the hard prime variable `n`:

\[
\sum_{n\asymp P}\Lambda(n)e_d(Nh\bar n).
\tag{3.3}
\]

This is G720's main positive structural lemma.

**Classification:** `proved_lemma / exact`.

---

## 4. Primary Fouvry–Shparlinski 2011 interface

Primary source read directly:

É. Fouvry and I. E. Shparlinski, **On a ternary quadratic form over primes**, *Acta Arithmetica* **150.3** (2011), 285–314, DOI `10.4064/aa150-3-5`.

They study

\[
S_q(a;x)
:=
\sum_{x<p\le2x\atop (p,q)=1}
 e_q(a\bar p).
\tag{4.1}
\]

The exact source results used here are:

### Theorem 3.1 — pointwise prime reciprocal sum

For every fixed `\varepsilon>0`, uniformly for `(a,q)=1` and

\[
x^{3/4}\le q\le x^{4/3},
\]

\[
\boxed{
S_q(a;x)
\ll_\varepsilon
\left(x^{15/16}+q^{1/4}x^{2/3}\right)q^\varepsilon.
}
\tag{4.2}
\]

### Theorem 3.2 — medium denominator bound

Uniformly in `q,x`,

\[
S_q(a;x)
\ll
\tau(q)^{1/2}q^{-1/2}xL^2
+
\tau(q)q^{1/4}x^{4/5}L^{3/2}.
\tag{4.3}
\]

### Theorem 3.3 — average over moduli

Uniformly for `x\le Q^{3/2}`,

\[
\boxed{
\sum_{q\asymp Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
\left(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6}\right)Q^\varepsilon.
}
\tag{4.4}
\]

The source proves (4.2) through Vaughan's identity and its double reciprocal exponential-sum machinery: Lemma 2.4 and Corollary 2.5. The averaged version (4.4) replaces the pointwise Cayley input by the averaged Corollary 2.6. Thus Theorems 3.1 and 3.3 are the source's ready-made prime-preserving forms of the strongest relevant bilinear estimates.

For G720 put

\[
x=P=N^\beta,\qquad q=d\asymp Q_0=N^{1/2}.
\]

The source ranges hold on the **entire** strict maintained strip:

\[
P^{3/4}<Q_0<P^{4/3},
\qquad
P<Q_0^{3/2}.
\tag{4.5}
\]

Indeed `3\beta/4<1/2`, `4\beta/3>1/2`, and `\beta<3/4` there.

**Classification:** `literature`, checked directly in the primary text.

---

## 5. Coprimality and nonprimitive numerator faces

The FS numerator is

\[
a=Nh,
\]

so its clean theorem face requires

\[
(Nh,d)=1.
\]

G720 checks rather than assumes this.

Let the seven prescribed residual-prime windows have fixed positive-power sizes

\[
X_j=N^{\theta_j},\qquad \theta_j>0.
\]

### 5.1 A prescribed residual prime divides `N`

In a fixed window only `O_{\theta_j}(1)` prime divisors of the fixed integer `N` can occur, versus the generic prime count `\asymp X_j/L`. Replacing one independent window prime by a divisor of `N` therefore loses a fixed power `X_j^{-1+o(1)}`.

### 5.2 A prescribed residual prime divides `h`

For one window,

\[
\sum_{\ell\asymp X_j\atop \ell\ \mathrm{prime}}
\#\{0<|h|\ll H:\ell\mid h\}
\ll
\frac{H}{L},
\]

whereas the independent `(h,\ell)` volume is `\asymp HX_j/L`. Again there is a fixed-power loss `X_j^{-1}`. If `X_j>H`, this layer is empty.

### 5.3 The giant prime divides `Nh`

On the strict strip

\[
\frac GH=N^{2-3\beta}\ge N^{1/4+o(1)},
\]

so `p>H` by a fixed power. Therefore `p\mid Nh` implies `p\mid N`. There are only `O_\beta(1)` such giant primes, versus the generic `G/L` family: fixed-power sparse.

A union over the fixed seven windows plus the giant prime remains fixed-power negligible.

Hence all `(Nh,d)>1` faces are removable before applying FS, without using or later reusing any Möbius/`kappa` sign.

Likewise the exceptional hard prime `n\mid N` has only `O_\beta(1)` possibilities; in Route335's nonprincipal reciprocal kernel its nonprincipal component is actually zero. It is harmless.

**Classification:** `proved counting / fixed-power component deletion`.

---

## 6. Pointwise FS3.1 with the actual J=7 sparse modulus density retained

The FS theorem is applied only after the hostile-certified equality hard-`n` Vaughan reassembly and the inherited normalized cell splitting. Thus the theorem-facing hard family is `Lambda(n)` with the remaining smooth endpoint/localizer dependence restored by the already-certified Abel/Stieltjes ledger; G720 does **not** pretend that FS controls an arbitrary coefficient `eta_n Gamma_{n,h}`. Partial summation then converts (4.2) to the von Mangoldt-weighted hard-prime sum at the cost of one factor `L`:

\[
\sum_{n\asymp P}\Lambda(n)e_d(Nh\bar n)
\ll
L\left(P^{15/16}+Q_0^{1/4}P^{2/3}\right)N^{o(1)}.
\tag{6.1}
\]

Throughout `\beta>9/16`,

\[
\frac{15\beta}{16}
>
\frac18+\frac{2\beta}{3},
\]

so the first source term dominates:

\[
\boxed{
(6.1)\ll P^{15/16}L\,N^{o(1)}.
}
\tag{6.2}
\]

The physical prescribed-seven-window residual has one-count mass

\[
W_{\mathcal R_7}\ll R L^{-7+o(1)},
\tag{6.3}
\]

and the giant prime contributes

\[
\ll G/L.
\tag{6.4}
\]

The normalized material factor `(1/H)\sum_h c_h` has bounded total mass in the inherited equality normalization. G720 now discards the outer physical signs by absolute values; none is invoked later.

Using `RG=Q_0`, (6.2)--(6.4) give the normalized pre-restoration bound

\[
\boxed{
\mathcal T_{7}^{\rm FS,pt}
\ll
Q_0P^{15/16}L^{-7+o(1)}.
}
\tag{6.5}
\]

Restore the complete hostile-certified linear cost `L^3` from (2.3):

\[
\boxed{
\mathcal T_{7}^{\rm FS,pt,full}
\ll
Q_0P^{15/16}L^{-4+o(1)}
=N^{1/2+15\beta/16}L^{-4+o(1)}.
}
\tag{6.6}
\]

Relative to the target `N/L`, this is

\[
N^{15\beta/16-1/2}L^{-3+o(1)}.
\tag{6.7}
\]

The power exponent is strictly positive everywhere:

\[
\boxed{
\frac7{256}
<
\frac{15\beta}{16}-\frac12
<
\frac3{64},
}
\tag{6.8}
\]

with the rational numbers being the limiting endpoint values.

Thus even after retaining **all seven residual density logarithms and the giant-prime logarithm**, pointwise FS3.1 is fixed-power too large. No fixed logarithm can repair it.

**Classification:** `proved source application + negative exponent ledger`.

---

## 7. Average-modulus FS3.3: stronger in powers, still supercritical

The exact reciprocal modulus is the varying physical product

\[
d=rp\asymp Q_0.
\]

After the physical Möbius/one-count signs are discarded, bounded representation allows the sparse physical `d` family to be enlarged to all `d\asymp Q_0`. Applying (4.4) for each material `h`, and then using the normalized `(1/H)\sum_h`, yields after von Mangoldt partial summation

\[
\mathcal T_{7}^{\rm FS,av}
\ll
L\left(
Q_0^{13/10}P^{3/5}
+
Q_0^{13/12}P^{5/6}
\right)N^{o(1)}.
\tag{7.1}
\]

This step deliberately sacrifices the sparse J=7 and giant-prime density logarithms in exchange for the source's modulus-average power gain. It does **not** silently count them again later.

After the same complete linear restoration budget,

\[
\boxed{
\mathcal T_{7}^{\rm FS,av,full}
\ll
L^{4+o(1)}\left(
Q_0^{13/10}P^{3/5}
+
Q_0^{13/12}P^{5/6}
\right).
}
\tag{7.2}
\]

On `9/16<\beta<7/12`, the second source term is the larger one. Its N-exponent is

\[
\frac{13}{24}+rac{5\beta}{6}
=
1+\left(rac{5\beta}{6}-rac{11}{24}
ight).
\tag{7.3}
\]

The excess over the physical N power satisfies

\[
\boxed{
\frac1{96}
<
rac{5\beta}{6}-rac{11}{24}
<
rac1{36}.
}
\tag{7.4}
\]

So the strongest ready-made average FS theorem is substantially closer than the pointwise theorem but remains fixed-power above `N` throughout the maintained strip.

There is a useful way to phrase why this does not contradict the genuine FS saving. Relative to the natural unoscillated two-family scale `Q_0P`, the second term of (7.1) saves

\[
N^{-\left(\beta/6-1/24\right)+o(1)},
\]

and

\[
\frac{5}{96}\le \frac\beta6-rac1{24}\le\frac1{18}.
\]

That is a real fixed-power saving. But `Q_0P=N^{1/2+\beta}` is itself too far above the physical `N` scale; after the saving, the residual absolute exponent is exactly (7.3), still larger than 1.

Even **optimistically** gifting the average theorem all eight physical prime-density logarithms that were lost when the modulus set was enlarged cannot defeat the positive N-power in (7.4). Hence the conclusion is insensitive to fixed logarithmic bookkeeping.

**Classification:** `proved safe source application + negative exponent ledger`.

---

## 8. Why the other FS2011 bilinear/incomplete estimates do not improve (7.4)

### 8.1 Theorem 3.2

At `q=Q_0`, `x=P`, the second term in (4.3), divided by the natural hard-prime scale `P`, has N-exponent

\[
\frac18-rac\beta5.
\]

On the whole maintained strip this is still positive, with limiting range

\[
\frac1{120}\le \frac18-rac\beta5\le\frac1{80}.
\]

Thus Theorem 3.2 is not a hard-prime saving here.

### 8.2 Corollary 2.5 / Lemma 2.4

Corollary 2.5(a)'s `15/16` bilinear power is exactly the pointwise input reassembled by Theorem 3.1. Using it directly does not create an additional independent saving after the hard prime is rebuilt with Vaughan's identity.

### 8.3 Corollary 2.6

Corollary 2.6 is the averaged double-exponential input reassembled by Theorem 3.3. Its direct statement permits one arbitrary coefficient sequence `\beta_m` and a dense second variable; it is not a theorem for an arbitrary sparse coefficient supported simultaneously on a seven-prime residual product **and** a giant prime while retaining the prime hard variable. Treating the physical sparse factorization as if it were an additional free multiplicative saving on top of Theorem 3.3 would double-count structure not present in the source hypotheses.

Therefore Theorems 3.1 and 3.3 are the strongest source-safe prime-preserving FS2011 black boxes found for (3.3). No stronger FS2011 exponent attaches directly to the complete physical packet.

This is a source-interface no-go, not a theorem that future sparse-modulus generalizations cannot do better.

---

## 9. Exact principal centering

Route335's exact nonprincipal hard-prime kernel is

\[
K_n(\rho)
=e_n(-N\rho)+\frac1{n-1}.
\tag{9.1}
\]

For `\rho=h/d`, the reciprocal exponential part of (9.1), together with the physical Archimedean phase, is exactly the FS term by (3.2).

It remains to restore the principal correction rather than forget it. Absolutely,

\[
\begin{aligned}
&\frac1H
\sum_h
\sum_{r\in\mathcal R_7}
\sum_{p\asymp G}^{p\ prime}
\sum_{n\asymp P}
\frac{\Lambda(n)}{n-1}
\\
&\qquad\ll
(RL^{-7+o(1)})(G/L)\cdot O(1)
\\
&\qquad=
\boxed{Q_0L^{-8+o(1)}}.
\end{aligned}
\tag{9.2}
\]

Here

\[
\sum_{n\asymp P}\frac{\Lambda(n)}{n-1}\ll1
\]

on a fixed dyadic interval.

After the complete `L^3` linear restoration,

\[
Q_0L^{-5+o(1)}
=o(N/L)
\]

by a fixed power of `N`.

Thus principal centering is fully restorable and is **not** the obstruction to FS. No affine singular-series main is introduced because G720 never opens the second-copy nonzero-shift incidence; it remains on the original signed linear reciprocal packet.

**Classification:** `proved absolute deletion`.

---

## 10. Signs, one-count and slope bookkeeping

G720 never uses a sign after a positive norm erases it, because no positive character norm is opened in the FS attack.

The bookkeeping order is:

1. Keep the physical `\mu(r)`, `\kappa`, root-number-derived and one-count weights in the exact packet (2.2).
2. Use the exact phase identity (3.2), which does not alter any coefficient.
3. On the pointwise route, apply FS only to the hard prime `n`, uniformly in the exact physical numerator/modulus `(Nh,d)`, then take absolute values in the outer `(h,r,p)` family. Any outer sign is discarded **once** and never reused.
4. On the average route, first take absolute values of the bounded-representation `d`-weights and enlarge the sparse physical modulus set to all `d\asymp Q_0`; no residual density is claimed after that enlargement.
5. Restore the principal kernel separately by (9.2).

The rational slope is not lost: it is exactly

\[
\rho=\frac{h}{rp}=\frac hd,
\]

and after reciprocity it appears as numerator `Nh` against modulus `d`. No extra ratio-dyad or slope-family logarithm is introduced.

The prescribed-seven-window one-count is used only through its certified mass `RL^{-7+o(1)}` on the pointwise branch. The average branch intentionally gives it up.

---

## 11. Post-freeze comparison with unfinished G687

After `PROVISIONAL.md` was frozen, G720 opened `outputs/G687`.

G687 had no frozen/result artifact: only

- `checker.py`, SHA-256 `1401A1F4BE3F61704354CA82A9F17B0C57C3E2C7FEB96035C1A1DF0D6E6E4A89`;
- the same FS2011 text.

Its checker independently tests 47,294 finite reciprocity cases and obtains the same identity (3.2). It also computes:

- the real FS3.3 relative saving versus `Q_0P`;
- the absolute second-branch exponent `97/96` at `\beta=9/16` and `37/36` at `\beta=7/12`;
- hence the same `N^{1/96}` to `N^{1/36}` supercritical absolute gap.

This convergence strengthens confidence in G720's arithmetic but does not promote G687 to certified evidence. G720's final verdict was already fixed in the blind provisional.

---

## 12. Diagnostic checker

`outputs/G720/checker.py` verifies exact rational exponent arithmetic for the full maintained strip:

- pointwise FS3.1 first branch dominates;
- pointwise absolute excess ranges `7/256` to `3/64`;
- average FS3.3 second branch dominates;
- average absolute excess ranges `1/96` to `1/36`;
- Theorem 3.2's second term stays supertrivial;
- all FS source range inequalities hold.

The checker reports

```text
G720 exponent checks: PASS
```

The computation is diagnostic only. The exact reciprocity identity is proved algebraically, and the analytic bounds are imported from the primary source with their hypotheses checked.

---

## 13. Claim classification

| Claim | G720 status |
|---|---|
| strict blind fence before provisional | **PASS**, with disclosed indirect parent-metadata blemish |
| equality packet/scales `R=H^2`, `RG=Q0`, `HRG=P` | **hostile-certified project input** |
| prescribed `J=7` density `RL^-7+o(1)` | **hostile-certified project input** |
| full linear restoration `B_lin,eq<=3` | **hostile-certified project input** |
| additive reciprocity collapse (3.2) | **proved_lemma / exact** |
| FS2011 Thms 3.1/3.2/3.3 and Cor.2.5/2.6 | **literature, primary source directly read** |
| FS source range on whole strict beta strip | **proved arithmetic** |
| `(Nh,d)>1` prescribed-window faces | **fixed-power negligible / proved counting** |
| pointwise FS with actual J=7 density | **proved bound; fixed-power supercritical** |
| average FS3.3 after sparse-modulus enlargement | **proved bound; fixed-power supercritical** |
| principal correction | **fixed-power negligible** |
| FS gives some fixed-power saving relative to natural `Q0P` | **YES** |
| that saving reaches physical `N/log N` | **NO** |
| any fixed logarithm can repair current FS2011 exponent gap | **NO** |
| prescribed U1 `J=7` deleted | **NO / OPEN** |
| whole U1 equality | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 14. Exact successor theorem

G720 narrows what an FS-style successor must improve.

A sufficient theorem would retain the exact reciprocity coordinate

\[
e_d(Nh\bar n),
\qquad d=rp\asymp Q_0,\quad n\asymp P,
\]

but exploit the fact that `d` is not an arbitrary modulus: it is a bounded-representation product of

- a deterministic seven-prescribed-window squarefree residual `r`, and
- one giant prime `p`.

It must gain enough beyond FS3.3 to overcome the worst remaining absolute power gap. In particular, a theorem whose total varying-modulus hard-prime contribution is

\[
\ll N^{1-\delta}
\]

for any fixed `\delta>0` on this physical sparse-modulus family would annihilate all fixed-log restoration costs and close this prescribed J=7 component. More minimally, a theorem returning to the fully normalized parent scale and producing any fixed `L^{-\sigma}`, `\sigma>0`, after all power losses are already neutralized would meet Route335's successor interface.

FS2011 itself does not supply that theorem.

---

## 15. Provenance / source hashes

Frozen/project inputs used:

- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G720.md`: `AF7A54B75C932321D503AD6E8179641080A7E69325BB0A25C33E5FFC29F07809`
- `tasks/G720_PROMPT.txt`: `5005F1B934BE9E14C37F5DB39E5738E568E351B713403757E3FBA3A1B1DE1AF3`
- Route253: `43E2A30FB44228AFF8979AFF6E4CC87E8F4A06928D5AA394546B524BB478C089`
- Route291: `D6EBA859159655B9AEF5DF38C9C175A18A751F3367AA1FC9422DC906F17A18E2`
- Route301: `A4AB7BBFC7D9932FCCB6975177AC4D176247EC023B1A7C6227792CC0123EBF38`
- Route314: `CB41895DD3BE4549C0EE1ACC1EBDF2FF5C67E368BB0FA39675F8B4D8B4478729`
- Route315: `73D4847AE3A323CFBE8817DF592141ECB0AAA50471918BB4343CD3ADF4BA9141`
- Route335: `23FBB678664406A11E56480769496C16910031E36268B59924E23C53CFF0AE25`
- Route342: `A7C16BCE35D6D4105D7A165FC2A2B7A4A879748606B9CCCE4D67625A2A6EA30D`
- G562 RESULT: `EB0855136AD881C54C71AA38F0AE4196523D912F14328A26C37E96C38496DFEE`
- G635 RESULT: `CE31E12307500C74DE6A9A9EFEC3D9E9FF699711B186B336A9ABEBEB2673A621`
- G651 RESULT: `9AA973414919D341A48699F92FF1AC49F3BD0125A8A9A2D32FC828A1FF42A13E`
- G658 RESULT: `7D04D9E1B0CB1CCC6042CDB63691427E1B94F5F3939D9E4DF8212000AE683744`
- G673 RESULT: `D6D3512DB4B8EEE38A91C421B6BA19D92FBE327687A1EDAF0E4A7BFEFAAC376E`
- G675 RESULT: `F7BE6679F26C30E67CAE3050CD31B1640A625BF53191B52F4D72D73BC7B4BAF9`

Primary FS2011 copies preserved under G720:

- PDF: `DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`
- extracted text: `EE518550A217E35647E0A74E8B1DCC57ACA96C1B70573013E2D4626E420F9BF6`

No withdrawn/corrected theorem was used positively. No target averaging was used: FS3.3 averages the **internal modulus family `d` at one fixed adversarial N**, which is permitted and is not an average over Goldbach targets.

No Lean/lake command was used. No push was performed.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
