# G559 RESULT — hostile audit of G551 fixed-small-m M2 Poisson localization

Date: 2026-08-31

## Verdict

**REPAIR/PASS.** G551's central h-Poisson normalization and critical divisor-incidence count are correct, but three parent-facing statements require repair:

1. the live dual-frequency set is not literally one dyadic band `k\asymp Q/H`; the proved localization is only
   \[
   \boxed{k=(Q/H)N^{o(1)}}
   \]
   or, at requested logarithmic accuracy, a polylogarithmic near-top collar;
2. the principal character does **not** vanish identically after character detection, because the principal character includes `1_{(k,d')=1}`; it is nevertheless power-small by an exact Möbius/Poisson argument;
3. the exact resonance is actually **absent for every admissible fixed `m0>1`** on the primitive-numerator layer, not merely power-small or special to `m0=3,N=2^j`.

In addition, G551's Dong--Robles--Zeindler 2026 theorem comparison must be removed: arXiv:2601.00292's advertised improved bilinear estimate is invalidated by the authors' recorded missing-`L^2` correction, exactly as already guarded by Parent Route132.

These repairs do **not** produce a fixed-small-`m` deletion. The hostile `m0=3,N=2^j` face remains live. M2 and Goldbach remain OPEN.

---

## 1. Exact gcd-layer Poisson ledger — PASS

For fixed admissible squarefree `m0>1`, G551 studies

\[
\mathfrak C_{m_0}
=
\sum_{d\asymp D}^{sf}\mu(d)
\sum_{h\asymp H}
\sum_{u=p_1p_2\asymp U}
W_{d,h}(u)
 e_d\!\left(Nh\overline{m_0u}\right),
\qquad D=Q/m_0,
\]

with

\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2},\qquad
U=P^2=QH,
\qquad 4/7<\beta<7/12.
\]

On the retained primitive-numerator support,

\[
(Nh,dm_0)=1,\qquad (m_0u,d)=1.
\]

Expand

\[
1_{(h,d)=1}=\sum_{c\mid(h,d)}\mu(c),
\]

then write

\[
d=cd',\qquad h=ct.
\]

Since `d` is squarefree,

\[
(c,d')=1,\qquad
\mu(d)\mu(c)=\boxed{\mu(d')}.
\]

The reciprocal phase descends exactly:

\[
e_{cd'}\!\left(Nct\overline{m_0u}\right)
=e_{d'}\!\left(Nt\overline{m_0u}\right).
\]

The `t` length is

\[
T_c=H/c,
\]

and the modulus length is

\[
d'\asymp D/c.
\]

Poisson therefore contributes the exact amplitude

\[
\boxed{H/c}
\]

and a dual scale

\[
\boxed{
K=\frac{d'}{T_c}
=\frac{D}{H}
\asymp\frac QH,
}
\]

independent of `c`.

The dual congruence is

\[
k\equiv \pm N\overline{m_0u}\pmod{d'},
\]

equivalently

\[
\boxed{d'\mid N\mp m_0ku.}
\]

The sign depends only on Fourier convention and is irrelevant to the ledger.

Thus G551's central Poisson transform survives hostile audit.

---

## 2. Zero frequency — PASS, stronger exact statement

Because `c|h` and `h\asymp H`, one has `c\ll H`. Hence

\[
d'\asymp D/c\gg D/H=K\to\infty,
\]

so the `d'=1` residue does not occur in the actual M2 support.

If `k=0`, the dual congruence forces

\[
d'\mid N.
\]

But `(N,d')=1`. Therefore

\[
\boxed{k=0\text{ is exactly absent on every admissible gcd layer}.}
\]

This is cleaner than G551's “critical d'>1 zero mode absent; deep d'=1 lower-dimensional” wording.

---

## 3. Exact resonance — REPAIR to exact absence

G551 treats

\[
N-m_0ku=0
\]

as power-smaller and notes exact emptiness for `m0=3,N=2^j`.

However primitive-numerator support already gives

\[
(N,m_0)=1.
\]

The resonance equality would force `m0|N`. Hence

\[
\boxed{N\mp m_0ku=0\text{ is impossible for every admissible fixed }m_0>1.}
\]

So the hostile `m0=3,N=2^j` example is not exceptional in this respect; it simply makes the contradiction visually immediate.

---

## 4. The `U/d'+1` count — PASS

For a soluble nonzero tuple,

\[
(k,d')=1,
\]

because `k` is congruent to the unit `\pm N\overline{m_0u}` modulo `d'`. Thus fixing `(d',k)` places `u` in one reduced residue class:

\[
u\equiv \pm N(m_0k)^{-1}\pmod{d'}.
\]

After enlarging the semiprime support to all integers,

\[
\#\{u\asymp U:u\equiv b\pmod{d'}\}
\ll U/d'+1.
\]

Since

\[
U=QH,\qquad d'\asymp D/c=Q/(m_0c),
\]

this is

\[
\boxed{U/d'+1\ll_{m_0}cH+1.}
\]

No fixed-power family count is missing.

---

## 5. Restoration of `H/c` and all gcd layers — PASS

For `|k|\le K_0`, one `c` value contributes at most

\[
\frac Hc\cdot\frac Dc\cdot K_0\cdot(cH+1)
\]

up to fixed-`m0` and polylogarithmic factors.

At

\[
K_0=K=D/H,
\]

the main term is

\[
O_{m_0}(D^2H/c),
\]

while the `+1` term is

\[
O(D^2/c^2),
\]

which is power-smaller than the target because `H` is a fixed positive power throughout compact M2 strips.

Summing the actual `c` values gives only the harmonic loss

\[
\sum_{c\ll H}c^{-1}\ll\log N.
\]

Therefore G551's critical absolute bound

\[
\boxed{
\mathfrak C_{m_0}
\ll_{m_0}Q^2H(\log N)^{O(1)}
}
\]

is correct.

However a future theorem may not silently prove only the `c=1` layer and declare all gcd descendants restored. Every dyadic `c` scale can remain critical under absolute counting. The theorem statement must explicitly include the full `c` family or prove a separate reduction.

---

## 6. Frequency localization — main repair

Keeping `K_0` symbolic gives

\[
\boxed{
\mathfrak C_{m_0}(|k|\le K_0)
\ll
Q^2H\frac{K_0}{K}(\log N)^C.
}
\]

This genuinely proves:

\[
K_0\le KN^{-\eta}
\quad\Longrightarrow\quad
\text{fixed-power negligible}.
\]

It also proves, for any requested `A`, that choosing `B>A+C` makes

\[
K_0\le K(\log N)^{-B}
\]

arbitrary-log negligible.

But it does **not** imply that all surviving frequencies satisfy a constant-ratio dyadic condition `k\asymp K`. Mesoscopic scales such as

\[
K/(\log N)^B
\quad\text{or}\quad
K e^{-\sqrt{\log N}}
\]

remain in the live collar unless separately treated.

Smooth Fourier decay supplies an upper truncation

\[
|k|\le K(\log N)^{C(A)}
\]

at arbitrary-log cost. Thus the corrected localization is

\[
\boxed{|k|=K N^{o(1)}}
\]

or, for requested logarithmic accuracy,

\[
\boxed{
K(\log N)^{-B(A)}
\lesssim |k|
\lesssim K(\log N)^{C(A)}.
}
\]

Hence G551 and Parent Route239 should replace

\[
k\asymp Q/H
\]

by a **near-top subpower/polylogarithmic collar** formulation.

The positive reduction survives; its width was overstated.

---

## 7. Principal character — G551 proof fails, conclusion remains harmless

After multiplicative detection, the principal character is

\[
\chi_0(k)=1_{(k,d')=1}.
\]

Therefore its Fourier sum is

\[
S_0(d')=
\sum_{(k,d')=1}\widehat V(k/K),
\]

not the unrestricted mean `\sum_k\widehat V(k/K)`.

So G551's assertion that the principal contribution vanishes by complete Poisson inversion is **not valid as written**.

Möbius inversion repairs it:

\[
S_0(d')
=
\sum_{r|d'}\mu(r)
\sum_j\widehat V(rj/K).
\]

A second Poisson inversion gives

\[
\sum_j\widehat V(rj/K)
=
\frac Kr\sum_nV(nK/r).
\]

Because `V` is supported on a dyadic interval away from zero, the inner sum vanishes unless `r\gg K`; for contributing divisors, its cardinality is `O(r/K)`, cancelling the prefactor. Consequently

\[
\boxed{S_0(d')\ll \tau(d')N^{o(1)}.}
\]

Restoring the modulus, semiprime, Poisson-amplitude, and `c` families gives a principal contribution bounded by

\[
\boxed{QH^2N^{o(1)}}.
\]

Relative to `Q^2H`, the ratio is

\[
H/Q=N^{\beta-1},
\]

which is a large fixed power saving throughout M2.

Thus:

\[
\boxed{
\text{principal mode is power-small, but not identically zero.}
}
\]

This is a proof repair, not a new obstruction.

---

## 8. Character interpretation `KP^2\sim D^2` — PASS only on main layer

For `c=1`,

\[
K=D/H,\qquad P^2=QH,
\]

so

\[
\boxed{KP^2=DQ=m_0D^2\asymp_{m_0}D^2.}
\]

Thus G551's main-layer conductor-square interpretation is correct.

For general `c`, the actual character modulus is

\[
d'\asymp D/c,
\]

while `K` and `P` are unchanged. Therefore

\[
\boxed{KP^2=m_0c^2(d')^2.}
\]

So `KP^2\asymp D^2` is not a statement about each gcd descendant separately. G551's qualitative warning that `c>1` layers must be restored jointly is correct; a corrected successor theorem should make this explicit.

The schematic factorization into `K_\chi P_{1,\chi}P_{2,\chi}` also requires the smooth post-Poisson weights to have been legally tensor-separated. The length identity itself is unconditional.

---

## 9. Mandatory hostile face `m0=3, N=2^j`

This face survives all repaired bookkeeping.

For

\[
m_0=3,\qquad N=2^j,
\]

one has `(N,3)=1`. On the prime-conductor slice `d=p\asymp D`:

- `\mu(d)=-1` is constant;
- `p\gg H`, so the gcd expansion only has `c=1`;
- the zero frequency is absent;
- the exact resonance is absent;
- the surviving incidence is
  \[
  \boxed{p\mid2^j\mp3kp_1p_2}
  \]
  with
  \[
  k=K N^{o(1)},\qquad K=Q/H.
  \]

Thus no hidden random modulus sign, zero mode, or resonance removes the hostile fixed-small-`m` face.

---

## 10. Current theorem comparison: DRZ line must be withdrawn

G551 Section 6.4 uses the advertised improved Dong--Robles--Zeindler bilinear Kloosterman-fraction estimate from arXiv:2601.00292 to compute a hypothetical deficit.

That theorem is not a valid current input. Parent Route132 already records the source correction: the authors missed an `L^2` factor in equation (2.53), changing `L^5` to `L^7`; the remaining argument no longer yields the claimed improved bound. Current arXiv/ADS metadata independently records the same erratum.

Therefore the G551 DRZ comparison is **withdrawn/unusable** and must not appear in a valid theorem ledger.

This does not damage the G551 no-deletion conclusion: removing an invalid candidate theorem only leaves fewer available inputs.

The other current-theorem comparisons are unnecessary for validating the core Poisson localization and are not promoted by G559.

---

## 11. Corrected successor theorem

The exact remaining object is not merely a main-layer `k\asymp K` sum. For each requested `A`, after the proved low-frequency count and smooth upper truncation, a sufficient theorem must control the full collar

\[
K(\log N)^{-B(A)}
\lesssim |k|
\lesssim
K(\log N)^{C(A)}
\]

uniformly over

\[
c\ll H,\qquad d'\asymp D/c.
\]

One literal sufficient form is

\[
\boxed{
\begin{aligned}
&\sum_{c\ll H}\frac Hc
\sum_{d'\asymp D/c}^{sf}\mu(d')
\sum_{p_1,p_2\asymp P}
\sum_{\substack{k\text{ in near-top collar}\\
d'\mid N\mp m_0kp_1p_2}}
\alpha_{c,d',k,p_1,p_2}\\
&\hspace{8em}\ll_{A,m_0}Q^2H(\log N)^{-A},
\end{aligned}
}
\]

with the exact inherited coprimalities and Route125 smooth norms.

A same-character `K\times P\times P` covariance theorem on the `c=1` layer is a useful shadow, but by itself it does not discharge every gcd descendant.

---

## 12. Classification

| G551 claim | G559 hostile verdict |
|---|---|
| fixed-small proper-projector starting coordinate | **PASS** |
| gcd sign ledger | **PASS; exact coefficient is `mu(d')`** |
| Poisson amplitude `H/c` | **PASS** |
| dual scale `K=D/H` independent of c | **PASS** |
| divisor incidence | **PASS, up to harmless sign convention** |
| zero dual mode | **PASS, stronger exact absence** |
| exact resonance is merely power-small | **REPAIR: exactly absent** |
| `U/d'+1` count | **PASS** |
| restoration of all c layers | **PASS for absolute count** |
| lower-frequency factor `K0/K` | **PASS** |
| only literal `k~K` remains | **REPAIR: `k=K N^{o(1)}` / polylog collar** |
| principal character vanishes | **FAIL as stated; repaired to power-small** |
| main-layer `KP^2~D^2` | **PASS** |
| all c layers individually conductor-square | **NO** |
| DRZ 2601.00292 improved theorem usable | **NO / withdrawn** |
| fixed `m0=3` deleted | **NO / OPEN** |
| primitive `m=1` M2 | **OPEN** |
| Goldbach | **OPEN** |

## Bottom line

G551's main algebraic contribution is real: fixed-small proper-projector M2 can be transformed by a legally normalized h-Poisson step into a signed divisor/semiprime incidence with dual scale `K=Q/H`, and all frequencies separated from `K` by a fixed power are negligible by counting.

The hostile audit changes the precise endpoint statement:

\[
\boxed{
\text{live fixed-small-m obstruction}
=
\text{near-top }k=(Q/H)N^{o(1)}\text{ collar},
}
\]

not a proved single dyadic `k\asymp Q/H` block. Zero and resonance are exactly absent; the principal character is nonzero but power-small. The full gcd-layer family remains part of the live theorem target.

Therefore G551 is **REPAIR/PASS**, not FAIL. It gives a genuine narrowing but no fixed-small-`m` deletion.

**Goldbach remains OPEN.**
