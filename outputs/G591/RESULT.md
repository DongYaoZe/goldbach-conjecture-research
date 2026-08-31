# G591 RESULT — hostile source/sieve audit of G584's two-prime support bound

Date: 2026-08-31
Durable child: `goldbach-g591-260831`
Logical session: `s_73dc1dcb8c12f007e5ca87da`

## Verdict

\[
\boxed{\textbf{PASS WITH A SOURCE REPAIR AND AN IMPORTANT SCOPE RESTRICTION}}
\]

G584's main **local** sieve conclusion survives hostile audit: on a fixed compact equality cell, for a fixed prime `n~P`, fixed nonzero bounded shift `k`, and the normalized material-frequency range `|h_i|\ll H`, the coefficient-blind nonzero-shift incidence satisfies

\[
\boxed{
\mathcal I_{n,k}^{\ne0}
\ll
\frac{P}{(\log N)^2}(\log\log N)^{O(1)}.
}
\tag{0.1}
\]

No Möbius, `k`, root-number, or prime-pair signed cancellation is used in (0.1).

However, two repairs are necessary.

1. **Primary-source repair.** Vaughan's Example 5 is only the unit-slope binary-Goldbach model. It does not by itself state the required theorem for the arbitrary coprime linear forms
   \[
   L_1(t)=u+bt,\qquad L_2(t)=v+at.
   \]
   The legal source chain is Vaughan's general **Theorem 1 (Selberg)** plus his twin-prime/dimension-two calculation, after independently checking the local root count for the actual forms. That check passes.
2. **Scope repair.** The naked `P/(log N)^2` is a **raw per-cell support bound**, not a numerically certified bound for the completely restored Route125 packet. If one enlarges the material range to `|h|\le H(log N)^{B_h}` and restores a polylogarithmic shift range absolutely, fixed powers of `log N` re-enter. G557 has already proved that the complete `B_freq`, smooth/separation, dyadic, coefficient, and outer-gcd budgets are not numerically frozen. Thus one may say that the sieve contributes a genuine **two-log local support gain**, but one may not state a naked globally restored `P/L^2` bound without charging those pre-existing fixed-log costs.

The sieve itself is not the obstruction. Determinant primes, slope primes, short/tiny physical intersections, fixed prime `n`, and bounded/polylogarithmic `k` all admit clean repairs.

Goldbach remains **OPEN**.

---

## 1. Equality geometry and the nonzero-shift reduction

Write

\[
L:=\log N,
\qquad
Q_0=N^{1/2},
\qquad
P=N^\beta,
\qquad
H=N^{\beta-1/2},
\]
\[
R=N^{2\beta-1}=H^2,
\qquad
G=N^{3/2-2\beta},
\qquad
HRG=P,
\tag{1.1}
\]
with

\[
\frac9{16}<\beta<\frac7{12}
\]
on a fixed compact strict substrip.

G562/G584's exact centered character incidence is

\[
h_2r_1p_1-h_1r_2p_2=kn,
\tag{1.2}
\]
where

- `n~P` is prime;
- `p_i~G` are giant primes;
- `r_i~R` are squarefree physical residuals;
- `k\ne0` on the centered nonzero-shift family.

Put

\[
A=h_2r_1,\qquad B=h_1r_2,
\qquad g=(A,B).
\]
As G584 proves, `g|k`. On a bounded or polylogarithmic material enlargement, `g<n`, so the prime factor `n` cannot divide `g`.

There is one small point worth making explicit: on any nonzero-shift physical solution, both `h_1` and `h_2` are nonzero. If, for example, `h_1=0`, then

\[
h_2r_1p_1=kn.
\]
But `n` is larger by a fixed power than `|h_2|r_1` and than `p_1`, while `|k|` is bounded/polylogarithmic, so the prime `n` divides neither factor on the left. This is impossible for large `N`.

Write

\[
A=ga,\qquad B=gb,
\qquad (a,b)=1,
\qquad c=k/g.
\]
Then

\[
\boxed{a p_1-b p_2=cn.}
\tag{1.3}
\]

**Classification:** inherited/proved exact geometry, with the `h_i\ne0` cleanup proved here.

---

## 2. A necessary local-admissibility cleanup: `(ab,c)=1` on nonempty support

G584 treated primes dividing the slopes as an exceptional local set. A hostile audit has to exclude the genuinely degenerate possibility that a local prime divides both a slope and the determinant factor `c`.

Suppose a prime `ell` divides `a` and `c`. Since `(a,b)=1`, `ell` does not divide `b`. Reducing (1.3) modulo `ell` gives

\[
-bp_2\equiv0\pmod\ell,
\]
so `ell|p_2`. But `ell|c|k` is bounded/polylogarithmic while `p_2~G` is a fixed power of `N`. Hence this is impossible for large `N`. The same argument with `a,b` exchanged gives

\[
\boxed{(ab,c)=1}
\tag{2.1}
\]
on every nonempty giant-prime support packet.

This is exactly what is needed to prevent a sieve prime from making one linear form identically zero modulo that prime.

At `ell=2`, if the two forms cover both residue classes, then every integer `t` makes one form even. Since the physical giant primes are eventually larger than `2`, that packet is empty. Thus a nonempty physical packet is locally admissible at `2` as well.

**Classification:** `proved_lemma`.

---

## 3. Exact local root count for the two linear forms

Given one integer solution `(u,v)` of (1.3), all integer solutions are

\[
p_1=L_1(t)=u+bt,
\qquad
p_2=L_2(t)=v+at.
\tag{3.1}
\]

The determinant is

\[
\boxed{a u-b v=cn.}
\tag{3.2}
\]

For a prime `ell`, let

\[
\rho(\ell)
:=\#\{t\bmod\ell:L_1(t)L_2(t)\equiv0\pmod\ell\}.
\]

On a nonempty physical packet, the exact cases are:

1. if `ell` does not divide `abcn`, both slopes are invertible and the two roots are distinct, so
   \[
   \rho(\ell)=2;
   \]
2. if `ell|cn` but `ell` does not divide `ab`, the two roots coincide by (3.2), so
   \[
   \rho(\ell)=1;
   \]
3. if `ell|a` or `ell|b`, then by (2.1) `ell` does not divide `c`; also `ell\ne n` because `|a|,|b|<n`. One form has no root and the other has one root, so
   \[
   \rho(\ell)=1.
   \]

Thus, for all sieve primes below `n`,

\[
\boxed{
\rho(\ell)=2\quad\text{unless }\ell|abc,
\qquad
\rho(\ell)=1\quad\text{when }\ell|abc,
}
\tag{3.3}
\]
apart from the already-discarded locally impossible `ell=2` case.

The determinant prime `n` itself has `rho(n)=1`, but the sieve level used below is a fixed power much smaller than `n`, so `n` never enters the small-prime singular factor.

`outputs/G591/checker.py` verifies (3.3) on 74,196 finite exact local configurations. This computation is diagnostic only; the proof is the preceding congruence argument.

**Classification:** `proved_lemma`.

---

## 4. Primary-source audit: what Vaughan actually proves

Primary source read directly:

Robert C. Vaughan, *Math 571 Chapter 4: The Selberg Sieve*, 13 January 2025.

Cached primary PDF SHA-256:

`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

The relevant source chain is:

- **Theorem 1 (Selberg), printed page 101:** if
  \[
  A_d=f(d)X+R_d,
  \qquad 0\le f(p)<1,
  \]
  then
  \[
  S(A,P)
  \le
  \frac{X}{\sum_{m\in\mathcal D}g(m)}
  +
  \sum_{d,e\in\mathcal D}\lambda_d\lambda_eR_{[d,e]},
  \qquad |\lambda_d|\le1.
  \tag{4.1}
  \]
- **Twin-prime calculation, pp. 128--151:** for a genuine two-root sieve the Selberg denominator has order `(log D)^2`, while the remainder is bounded by a `(D log D)^2` term; the source chooses `D=x^{1/2}(log x)^{-3}` and obtains the classical `x/(log x)^2` upper-bound scale.
- **Goldbach Example 5 / final Goldbach display, pp. 47 and 161:** confirms the familiar local rule `rho(p)=1` at determinant primes and `rho(p)=2` generically in the unit-slope model.

The hostile point is that **Example 5 alone is not enough** for G584's arbitrary slopes. What makes the extension legal is Theorem 1 plus the independently checked root count (3.3), followed by the same dimension-two denominator analysis.

This is a source-interface repair, not a new sieve theorem.

---

## 5. The parameter interval is never too short

For (3.1), select whichever giant-prime coordinate has slope

\[
M:=\max(|a|,|b|).
\]
The preimage under that coordinate of its physical dyadic interval `p_i~G` is an interval `I_t` with length

\[
T_0\asymp\frac{G}{M}.
\tag{5.1}
\]

Since `r_i~R`,

\[
M\asymp\frac{R\max(|h_1|,|h_2|)}g,
\]
so

\[
\boxed{
T_0\asymp
\frac{Gg}{R\max(|h_1|,|h_2|)}.
}
\tag{5.2}
\]

This is stronger and safer than using the possibly tiny **intersection** of the two physical prime intervals. The actual prime-pair solutions lie inside `I_t`; dropping the second dyadic condition only enlarges the set and is legitimate for an upper bound.

On the normalized material range `|h_i|\ll H`,

\[
T_0\gg\frac{G}{RH}=N^{3-5\beta}.
\tag{5.3}
\]

At the hostile upper endpoint this exponent tends to `1/12`. Even on a fixed polylogarithmic enlargement

\[
|h_i|\le H L^{B_h},
\]
one has

\[
\boxed{
T_0\gg N^{3-5\beta}L^{-B_h}=N^{1/12+o(1)}
}
\tag{5.4}
\]
near the top. Thus the sieve interval is always a fixed-power interval.

Consequently a tiny or one-point **physical intersection** is not an obstruction: sieve the larger one-coordinate containing interval instead.

**Classification:** `proved_lemma`.

---

## 6. Selberg application and the varying singular factor

On `I_t`, define the nonnegative sieve sequence through the product

\[
F(t)=L_1(t)L_2(t).
\]
For squarefree `d`, elementary residue counting gives

\[
A_d
=
\frac{\rho(d)}dT_0+R_d,
\qquad
|R_d|\le\rho(d),
\tag{6.1}
\]
with `rho` multiplicative by CRT.

Choose a Selberg level `D` that is a fixed positive power below `T_0^{1/2}`; for example one may take a slightly smaller version of Vaughan's twin-prime choice. Then

\[
\sum_{d,e\le D}|R_{[d,e]}|
\ll (D\log D)^{O(1)}
=o\!\left(\frac{T_0}{(\log T_0)^2}\right)
\tag{6.2}
\]
with ample fixed-power room.

By (3.3), relative to the generic dimension-two denominator only primes dividing

\[
E:=2abc
\]
are exceptional. The associated upper-bound singular factor is bounded by

\[
\mathfrak S_E
\ll
\prod_{\substack{\ell|abc\\\ell>2}}
\frac{\ell-1}{\ell-2}
\ll
(\log\log N)^{O(1)}.
\tag{6.3}
\]

The last estimate is uniform because `a,b` have polynomial size and `c` is bounded/polylogarithmic; the product of `1+O(1/ell)` over the distinct prime divisors of such an integer is at most an iterated-log power.

Therefore, uniformly in every nonempty local packet,

\[
\boxed{
\#\{t\in I_t:L_1(t),L_2(t)\text{ both prime}\}
\ll
\frac{T_0}{L^2}(\log\log N)^{O(1)}.
}
\tag{6.4}
\]

Here `log T_0\asymp log N` on every fixed beta substrip, including the polylogarithmically enlarged material range.

No signed cancellation enters (6.4).

**Classification:** `literature-dependent` Selberg upper-bound sieve + `proved_lemma` local verification.

---

## 7. Hostile h/r/g summation: bounded k

For fixed nonzero `k`, exact support has `g|k`. G584's argument is sufficient when `k=O(1)`, because then `g=O(1)`. A slightly sharper summation is useful because it also handles polylogarithmic `k`.

For fixed `g`, dropping the condition that the gcd is **exactly** `g` and keeping only divisibility gives

\[
g\mid h_2r_1,
\qquad
g\mid h_1r_2.
\]
For fixed `h`, since `R\gg g`,

\[
\#\{r\asymp R:g\mid hr\}
\ll
\frac{R(g,h)}g.
\tag{7.1}
\]

Also

\[
\sum_{h_1,h_2\le H}
\frac{(g,h_1)(g,h_2)}{\max(h_1,h_2)}
\ll H\tau(g)^2.
\tag{7.2}
\]

A proof follows by ordering `h_2\le h_1` and using

\[
\sum_{h\le x}(g,h)\le x\tau(g).
\]
The finite checker verifies a slightly stronger numerical majorant for `g<=40`, but (7.2) is proved symbolically.

Insert (5.2), (6.4), and (7.1)--(7.2). The contribution of gcd state `g` is

\[
\ll
\frac{GHR}{L^2}
\frac{\tau(g)^2}{g}
(\log\log N)^{O(1)}.
\]
Since `GHR=P`, summing `g|k` gives

\[
\boxed{
\mathcal I_{n,k}^{\ne0}
\ll
\frac{P}{L^2}
(\log\log N)^{O(1)}
\sum_{g|k}\frac{\tau(g)^2}{g}.
}
\tag{7.3}
\]

For fixed bounded `k`, the divisor sum is a constant, proving (0.1).

This derivation is completely positive. The physical factor `mu(r_1)mu(r_2)` is ignored only after passing to an upper support count; no later cancellation is inferred from it.

---

## 8. Polylogarithmic k is not a sieve failure

If

\[
1\le |k|\le L^{B_k},
\]
then

\[
\sum_{g|k}\frac{\tau(g)^2}{g}
\le
\prod_{\ell|k}
\left(\sum_{j\ge0}\frac{(j+1)^2}{\ell^j}\right)
\ll
\prod_{\ell|k}\left(1+\frac{C}{\ell}\right).
\tag{8.1}
\]

Hence the per-shift gcd restoration is only an iterated-log factor:

\[
\boxed{
\sum_{g|k}\frac{\tau(g)^2}{g}
\ll (\log\log(3|k|))^{O(1)}.
}
\tag{8.2}
\]

So **uniformity in one polylogarithmic k is harmless**.

What is not harmless is summing a whole polylogarithmic shift family by positivity. If there are `K` allowed nonzero shifts, then support counting alone costs a factor `K`. No Selberg upper-bound theorem supplies cancellation among different `k`.

This distinction is essential for the complete Route125 packet.

---

## 9. Why the complete restored packet is not literally P/L^2

G584's displayed bound is correct on its normalized bounded-shift cell. It is not, by itself, a post-restoration theorem for every localizer used upstream.

Suppose the material truncation is enlarged to

\[
|h|\le H U,
\qquad U\le L^{B_h}.
\]
Repeating the positive support sum gives, per fixed `k`, the raw scale

\[
\boxed{
\mathcal I_{n,k}(U)
\ll
\frac{P U}{L^2}
(\log\log N)^{O(1)}
\sum_{g|k}\frac{\tau(g)^2}{g}.
}
\tag{9.1}
\]

If the allowed shift range also has cardinality `K`, then an absolute union costs another factor `K`:

\[
\boxed{
\sum_{0<|k|\le K}\mathcal I_{n,k}(U)
\ll
\frac{P U K}{L^2}
L^{o(1)}.
}
\tag{9.2}
\]

This does **not** say that the actual weighted Route125 packet pays `UK`: the smooth Poisson coefficients may decay strongly in the tails, and a legal weighted restoration can be much better than support cardinality. It says only that the naked coefficient-blind statement `P/L^2` does not automatically survive a polylogarithmic support enlargement.

This is exactly consistent with G557. The promoted project normalization has finite but numerically unfrozen exponents

\[
B_\eta,\ B_{\rm sep},\ B_{\rm dyad},\ B_{\rm freq},\ B_{\rm gcd}.
\]
In particular the standard enlarged material range `|h|\le H L^B` is known to admit a fixed-polylogarithmic Abel/separation restoration, but the exponent `B` and resulting `B_freq` are not numerically frozen.

Therefore the parent-safe formulation is:

> **G591 audited sieve contribution.** On every normalized bounded material/shift cell, the nonzero-shift two-prime support carries a genuine dimension-two factor `L^{-2}`, up to iterated-log local factors. When the complete Route125 packet is restored, charge this `-2` against the same explicit/symbolic fixed-log ledger used elsewhere. Do not replace the fully restored bound by a naked `P/L^2` unless those restoration exponents have been frozen and shown not to consume it.

This is a scope correction, not a refutation of the sieve gain.

---

## 10. Prime n and fixed adversarial target

The G591 audit preserves one fixed even Goldbach target `N` throughout.

No target average is used in the sieve argument. For each fixed prime

\[
n\asymp P,
\]
the determinant is `cn`. Since the chosen sieve level is much smaller than `n`, the factor `n` does not enlarge the small-prime singular product. Also

\[
|a|,|b|,|c|<n
\]
by fixed power/polylog margins, so `n` cannot divide any slope or `c`.

Thus the Selberg constant is uniform in the prime `n~P` and in the fixed target `N`, subject only to the already-described local factor coming from `abc`.

Prime powers in the reassembled `n` variable are not promoted by this task; G591 audits exactly the G584 prime-`n` packet. Any upstream prime-power subtraction/restoration remains an inherited separate ledger item.

---

## 11. Sign discipline

The physical squarefree residual sign satisfies, after the bounded common divisor is removed,

\[
\mu(r_1)\mu(r_2)=\mu(u_1u_2)
\]
as in G584. This is useful structure for a future signed theorem.

But the Selberg estimate (6.4) is a positive support bound. Once it is invoked, G591 makes **no** claim of cancellation from

- `mu(r_1)mu(r_2)`;
- the root-number/Gauss phase;
- the sign of `k`;
- summing different `k`;
- summing local exceptional-prime states.

Any additional `L^{-delta}` beyond the sieve scale must come from a genuinely signed/oscillatory theorem applied before positivity.

---

## 12. Classification

| item | G591 verdict |
|---|---|
| G584 gcd collapse `g|k` | **PASS / exact** |
| nonzero shift forces `p1!=p2` | **PASS / exact** |
| `h_i=0` on nonzero physical support | **impossible; proved here** |
| arbitrary two-linear-form parameterization | **PASS** |
| local degeneracy `ell|slope` and `ell|c` | **empty physical support; repaired explicitly** |
| local root count | **2 generically, 1 at `ell|abc`; proved** |
| determinant prime `n` | **above sieve level; harmless** |
| possible tiny intersection of the two dyadic prime intervals | **harmless after enlarging to one-coordinate t interval** |
| shortest containing t interval | **fixed power `N^(3-5beta)/polylog`** |
| Selberg dimension-two scale | **PASS from Vaughan Theorem 1 + twin-prime calculation** |
| citation to Vaughan Example 5 alone | **insufficient as stated; source repair required** |
| singular factor | **at most `(log log N)^{O(1)}`** |
| bounded k | **`P/L^2` local support bound PASS** |
| one polylogarithmic k | **PASS with only iterated-log gcd factor** |
| union over polylog many k by positivity | **costs its cardinality; no free cancellation** |
| full `|h|<=H L^B` coefficient-blind support | **pays an additional fixed-log support factor** |
| naked `P/L^2` after all Route125 restorations | **NOT CERTIFIED** |
| dimension-two `L^-2` as a local ledger gain | **CERTIFIED** |
| extra signed `L^-delta` over the sieve scale | **OPEN** |
| whole equality nucleus | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 13. Provenance

Project/source hashes:

- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G591.md`: `c5ed722784ee52e8ce40431f179f77334e6cb92f99abee06f2b6b2821e539a3b`;
- G584 RESULT: `90593ea070cb4295c16f359d6e54232490a39136c8a8d76b98a634c5203c3a44`;
- G584 TRACE: `a9e334b398a6c1ff2bf84078d6609e9a80b23579e0a7e1b132dd145e8175a4db`;
- G562 RESULT: `eb0855136ad881c54c71aa38f0ae4196523d912f14328a26c37e96c38496dfee`;
- G550 RESULT: `f30c153f3f415b25da5eae0d28d3d073a5004c6164664f7fb74dc2c80585549e`;
- G557 RESULT: `609b082f485500efec97a84043afe0b09bbcb31d14c401f9174e3be84ba889c0`;
- Route242: `c2063d5eed69fd6595eead5ac313016dd6c14d42186bf8ca9682569e00f220dd`;
- Vaughan Selberg-sieve PDF: `8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

`outputs/G591/checker.py` final output:

`CHECK=PASS local_root_checks=74196 harmonic_gcd_majorants=120`

The checker is diagnostic only.

No Lean/lake was run. No push was performed.

## Goldbach

\[
\boxed{\textbf{OPEN}.}
\]
