# G891 RESULT — M1 low-shell relative-trace theorem

Date: 2026-09-01  
Durable logical session: `s_371035828dab08c87ba32923`

## Verdict

\[
\boxed{\textbf{EXACT REDUCED-RATIONAL ORBIT COMPRESSION + ANOTHER FIXED-POWER TAIL DELETION}}
\]

but

\[
\boxed{\textbf{NO }K^{-\delta}\textbf{ THEOREM FOR THE TRUE SMALL-RATIONAL FOUR-STRUCTURE CORE.}}
\]

G891 continues from the frozen G842 favorable-coprime relative trace

\[
\mathcal T_C(\rho)
=C\sum_{d\mid C}\frac{\mu(d)}d
\sum_{k\in\mathbf Z}
W\!\left(\frac{\rho-kC/d}{R}\right),
\qquad C=c_1c_2,
\tag{0.1}
\]

with the four physical arithmetic structures still outside the trace linearly:

\[
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)\overline{\beta_K^\circ(b_2)}.
\tag{0.2}
\]

G842 already proved that the original divisor shells `d>=Y`, with

\[
Y=K^\eta
\tag{0.3}
\]

for fixed small `eta>0`, are pointwise `K^{-eta+o(1)}` smaller. G891 studies the true survivor

\[
\mathcal T_C^{<Y}(\rho)
:=C\sum_{d\mid C\atop d<Y}\frac{\mu(d)}d
\sum_kW\!\left(\frac{\rho-kC/d}{R}\right).
\tag{0.4}
\]

The main new point is that the geometric centers in different `d`-shells overlap whenever the rational number `k/d` reduces to the same fraction. Therefore the low shell should not be treated as a disjoint `d`-sum. Reindex every center by its unique reduced rational orbit

\[
\frac{k}{d}=\ell+\frac ar,
\qquad
\ell\in\mathbf Z,
\qquad
0\le a<r,
\qquad
(a,r)=1,
\tag{0.5}
\]

with the convention `r=1,a=0`. Put

\[
P:=\operatorname{rad}(C).
\]

Then G891 proves the exact truncated orbit formula

\[
\boxed{
\mathcal T_C^{<Y}(\rho)
=C\sum_{r\mid P\atop r<Y}A_{C,Y}(r)
\sum_{\substack{0\le a<r\\(a,r)=1}}^{\!*}
\sum_{\ell\in\mathbf Z}
W\!\left(
\frac{\rho-C(\ell+a/r)}R
\right),
}
\tag{0.6}
\]

where the starred convention means the single pair `a=0` when `r=1`, and

\[
\boxed{
A_{C,Y}(r)
=
\frac{\mu(r)}r
\sum_{\substack{m\mid P/r\\(m,r)=1\\rm<Y}}
\frac{\mu(m)}m.
}
\tag{0.7}
\]

No positivity is used in deriving (0.6); all shell Möbius signs are combined before an absolute value.

For the complete, untruncated trace the coefficient has the closed form

\[
\boxed{
A_C(r)
=\frac{\mu(r)\varphi(P/r)}P
=\frac{\varphi(P)}P\frac{\mu(r)}{\varphi(r)}.
}
\tag{0.8}
\]

In particular, the **fully reassembled integer/identity orbit** has coefficient

\[
\boxed{
A_C(1)=\frac{\varphi(P)}P,
}
\tag{0.9}
\]

not coefficient `1`. This is an important refinement of looking at the isolated G842 `d=1` term: all divisors whose center has `k=0` overlap on the same integer orbit and must be summed first. However `phi(P)/P` is only a logarithmic/subpower-size arithmetic factor in the worst case, not a uniform fixed `K` power.

The truncated orbit coefficients satisfy uniformly

\[
|A_{C,Y}(r)|
\le \frac{C^{o(1)}}r.
\tag{0.10}
\]

Let

\[
Z=K^\zeta,
\qquad 0<\zeta<\eta.
\tag{0.11}
\]

On a compact strict-M1 cell one has

\[
V:=\frac CR\asymp QK^{o(1)},
\qquad Y\ll V,
\tag{0.12}
\]

and each reduced orbit with `r<Y` contributes only `O(1+r/V)=O(1)` centers in a fixed compact `rho`-window. Therefore

\[
\boxed{
\mathcal T_{C,\,Z\le r<Y}^{<Y}(\rho)
\ll C\,K^{-\zeta+o(1)}
}
\tag{0.13}
\]

uniformly in `rho`. After this pointwise trace gain has been obtained, the four outer structures may be spent by the inherited G736/G842 positive envelope, giving

\[
\boxed{
\mathfrak F_{891}^{Z\le r<Y}
\ll ARK^{2-\zeta+o(1)}.
}
\tag{0.14}
\]

Thus G891 deletes another genuine fixed-power component **inside** the G842 low original shell.

The survivor is now compressed to

\[
\boxed{r<Z=K^\zeta.}
\tag{0.15}
\]

For two distinct reduced fractions `a/r` and `b/s` with `r,s<Z`, Farey separation gives

\[
\left\|\frac ar-\frac bs\right\|_{\mathbf R/\mathbf Z}
\ge \frac1{rs}
>\frac1{Z^2}.
\tag{0.16}
\]

Hence their physical centers are separated by at least

\[
\frac C{Z^2}.
\tag{0.17}
\]

On strict M1, `K=N^kappa` with `kappa<1/12`, so for sufficiently small fixed `zeta`

\[
Z^2=K^{2\zeta}\ll V=C/R.
\tag{0.18}
\]

Consequently

\[
\boxed{
\frac C{Z^2}\gg R,
}
\tag{0.19}
\]

and the compact low-rational windows in (0.6) are pairwise disjoint. This is a sharp structural guardrail: **there is no pointwise cancellation between distinct surviving small reduced-rational orbits.** Any further saving must come from how the physical four-structure measure populates each orbit, not from local overlap of the shell weights.

The identity orbit gives an even stronger obstruction to a purely shell-Möbius theorem. Define

\[
S_C(Y):=A_{C,Y}(1)
=\sum_{d\mid C\atop d<Y}\frac{\mu(d)}d.
\tag{0.20}
\]

If the circle modulus is `Y`-rough,

\[
P^-(C)\ge Y,
\tag{0.21}
\]

then the only divisor `d|C` below `Y` is `d=1`, and therefore

\[
\boxed{S_C(Y)=1.}
\tag{0.22}
\]

Thus the low-shell identity orbit can literally retain its full trace scale. The certified M1 packet contains no inherited hypothesis forcing every circle modulus to possess a prime divisor below `Y`. Hence no uniform estimate

\[
|S_C(Y)|\ll K^{-\delta}
\]

can be obtained from the shell Möbius algebra alone.

This isolates the true residual theorem. With `r<Z`, keep the exact physical coefficient

\[
a_X=
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)
\overline{\beta_K^\circ(b_2)}
\times(\text{exact signed localizer/one-count coefficient})
\tag{0.23}
\]

and prove, for some fixed `delta>0`,

\[
\boxed{
\left|
\sum_X a_X C_X
\sum_{r\mid \operatorname{rad}(C_X)\atop r<Z}
A_{C_X,Y}(r)
\sum_{a\,(r)}^{*}\sum_\ell
W_X\!\left(
\frac{\rho_X-C_X(\ell+a/r)}R
\right)
\right|
\ll ARK^{2-\delta}N^{o(1)}.
}
\tag{0.24}
\]

Any fixed `delta>0` is sufficient for this M1 component, because the inherited critical envelope is `ARK^2N^{o(1)}` and all already-deleted complements have fixed positive `K` powers.

G891 does not prove (0.24). The obstruction is not lack of another elementary Poisson transform: after (0.6), (0.13), and (0.19), the remaining geometry consists of disjoint low rational arcs, with the identity arc carrying a potentially unsuppressed coefficient. The missing theorem must exploit the **two physical Möbius signs and both true centered semiprime structures jointly inside each small orbit before fiberwise positivity**.

This conclusion is consistent with frozen G841: generic bounded-mode scalar Möbius/Fourier power estimates already contain an untwisted coprime-Mertens channel and, under natural uniformity, would imply a fixed zero-free strip for zeta. Therefore the surviving identity/small-orbit core should not be advertised as a routine BDH or large-sieve strengthening. A successful theorem must be profile-specific and genuinely four-structure.

No new external theorem is used positively by G891. The new claims are exact Möbius reindexing, elementary support counting, and Farey separation. No target averaging is used.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]

---

## 1. Dependency and dispatch chronology

The task explicitly warns that G824 and G830 were unfinished at dispatch and must not be used positively unless they become frozen/hash-valid before G891's dependency gate.

At the G891 dependency gate on 2026-09-01:

- G842 was read-only and matched `RESULT.sha256` with SHA-256  
  `549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8`;
- G841, G736, G787, G738, and G710 were likewise frozen/hash-valid and are used only for the maintained M1 packet and obstruction context;
- G824 had by then become read-only with a matching `RESULT.sha256`, but it is an M2 result and is **not used positively** in G891;
- G830 still had no `RESULT.sha256` and its `RESULT.md` was not read-only, so it remained **non-frozen** and is **not used positively**.

No later sibling result is back-propagated into the proof.

---

## 2. Frozen G842 starting point

On the favorable-coprime G736 sector, G842 proves

\[
C=c_1c_2,
\qquad
(\nu,C)=1,
\]

and the nonseparable primitive relative trace

\[
\mathcal T_C(\rho)
=R\sum_{(\nu,C)=1}
\widehat W(R\nu/C)e_C(\nu\rho).
\tag{2.1}
\]

Möbius inversion of the primitive condition and one-dimensional Poisson give (0.1). G842 further proves

\[
\mathcal T_C^{d\ge Y}
\ll C K^{-\eta+o(1)}
\tag{2.2}
\]

for `Y=K^eta`, and after restoring the outer packet

\[
\mathfrak F^{d\ge Y}
\ll ARK^{2-\eta+o(1)}.
\tag{2.3}
\]

G891 never reuses a physical sign after this positive component estimate. It works on the coherent survivor (0.4).

---

## 3. Exact reduced-rational orbit decomposition

Because `mu(d)=0` unless `d` is squarefree, only divisors of `P=rad(C)` matter. For every pair `(d,k)` with `d|P`, reduce `k/d` uniquely modulo integers:

\[
\frac kd=\ell+\frac ar,
\qquad
r\mid d,
\qquad
(a,r)=1.
\tag{3.1}
\]

Write

\[
d=rm,
\qquad
k=m(a+r\ell).
\tag{3.2}
\]

Since `d` is squarefree,

\[
(m,r)=1.
\]

The center becomes

\[
\frac{kC}{d}
=C\left(\ell+\frac ar\right).
\tag{3.3}
\]

For fixed reduced orbit `(r,a,ell)`, summing all original shell weights with the same center gives

\[
\begin{aligned}
\sum_{\substack{m\mid P/r\\(m,r)=1\\rm<Y}}
\frac{\mu(rm)}{rm}
&=
\frac{\mu(r)}r
\sum_{\substack{m\mid P/r\\(m,r)=1\\rm<Y}}
\frac{\mu(m)}m\\
&=A_{C,Y}(r),
\end{aligned}
\tag{3.4}
\]

which proves (0.6)--(0.7).

This reindexing is bijective. No absolute value has been inserted, so it is legal under the task's sign chronology.

**Classification:** `proved_lemma / exact finite reindexing`.

---

## 4. Complete orbit coefficient

Without the truncation `rm<Y`, multiplicativity gives

\[
\begin{aligned}
A_C(r)
&=\frac{\mu(r)}r
\prod_{p\mid P/r}\left(1-\frac1p\right)\\
&=\frac{\mu(r)\varphi(P/r)}P.
\end{aligned}
\tag{4.1}
\]

Since `r` and `P/r` are coprime,

\[
\varphi(P)=\varphi(r)\varphi(P/r),
\]

so

\[
A_C(r)
=\frac{\varphi(P)}P\frac{\mu(r)}{\varphi(r)}.
\tag{4.2}
\]

For `r=1`, this is (0.9).

The distinction matters. G842's displayed `d=1` shell is one term in the original divisor decomposition. After coherent overlap reassembly, the actual integer-center orbit has the combined coefficient (0.9). The reassembly can give logarithmic cancellation, but it cannot supply a uniform power by itself.

**Classification:** `proved_lemma`.

---

## 5. Reduced-denominator tail theorem

From (0.7),

\[
|A_{C,Y}(r)|
\le
\frac1r
\sum_{m\mid P/r}\frac1m
\le
\frac1r\prod_{p\mid P}\left(1+\frac1p\right)
\le \frac{C^{o(1)}}r.
\tag{5.1}
\]

For fixed `r`, compact support of `W` allows at most

\[
O\left(1+\frac{Rr}{C}\right)
=O(1+r/V)
\tag{5.2}
\]

reduced centers in one compact `rho`-window. For `r<Y\ll V`, this is `O(1)`.

The number of squarefree divisors of `C` is `C^{o(1)}`. Thus

\[
\begin{aligned}
\left|
C\sum_{Z\le r<Y}A_{C,Y}(r)(\text{orbit}_r)
\right|
&\ll
C\,C^{o(1)}Z^{-1},
\end{aligned}
\tag{5.3}
\]

which is (0.13). Taking `Z=K^zeta` gives the fixed-power component estimate (0.14).

This gain is obtained before the physical coefficients in (0.2) are put in a positive envelope.

**Classification:** `proved fixed-power component theorem` on the favorable-coprime G842 trace.

---

## 6. Small-orbit separation

For distinct reduced fractions modulo `1`,

\[
\frac ar\ne\frac bs,
\qquad
(a,r)=(b,s)=1,
\]

one has

\[
\left|\frac ar-\frac bs\right|
=\frac{|as-br|}{rs}
\ge\frac1{rs}.
\tag{6.1}
\]

Taking the nearest representatives modulo integers proves (0.16).

The transformed centers are multiplied by `C`, so the separation is at least `C/Z^2`. Because `V=C/R\asymp QK^{o(1)}` and the strict-M1 range has `K=N^kappa`, `kappa<1/12`, choose `zeta>0` small enough that

\[
K^{2\zeta}=o(Q).
\tag{6.2}
\]

Then (0.19) follows. Compact orbit windows cannot overlap.

This is not a lower bound for the full arithmetic packet. It is a no-free-lunch statement for any proposed **pointwise shell-interference** mechanism: after reduced-denominator compression, distinct surviving small rational orbits do not meet on the geometric side.

**Classification:** `proved geometric separation lemma`.

---

## 7. Rough-modulus identity obstruction

Equation (0.20) is simply the reduced-orbit coefficient at `r=1` in the truncated trace.

If every prime divisor of `C` is at least `Y`, then every divisor `d>1` of `C` is at least `Y`. Hence the truncated sum contains only `d=1`, and

\[
S_C(Y)=1.
\tag{7.1}
\]

On such a modulus the low-shell integer orbit is literally the original G842 identity orbit; the shell Möbius transform gives no gain at all.

G891 does not assert a positive density theorem for such circle moduli and does not need one. The exact point is that the maintained favorable-coprime M1 packet has no condition excluding them. Therefore any theorem claiming a uniform `K^{-delta}` solely from the coefficient `S_C(Y)` would require an additional, presently absent arithmetic hypothesis.

**Classification:** `proved exact obstruction`.

---

## 8. The true residual four-structure theorem

After combining

1. G842's original high-`d` deletion `d>=Y`, and
2. G891's reduced-denominator deletion `Z<=r<Y`,

the only favorable-coprime trace survivor is (0.24) with `r<Z`.

The coefficients of the physical packet remain

\[
\mu(q_1)\mu(q_2)
\beta_K^\circ(b_1)
\overline{\beta_K^\circ(b_2)},
\]

with the common one-count variable and all legal localizers. A sufficient theorem is any fixed

\[
\delta>0
\]

in (0.24).

Why existing generic routes do not automatically provide it:

- G736's exact scale ledger proves that separate square-root cancellation in the two semiprime variables, the two row/Möbius variables, plus the full codimension-one common-quotient Poisson gain merely reconstructs the critical scale `ARK^2`.
- G738/G841 show that scalarizing the semiprime profile or passing to a Ramanujan/BDH Gram norm spends the Möbius signs and exposes an untwisted Mertens channel. G841's exact reduction shows that a generic fixed-power raw scalar theorem would already imply a major fixed-power Mertens consequence and, under natural uniformity, a fixed zeta zero-free strip.
- G710 shows that multiplicative/additive detectors become flat once an individual physical support equation is imposed. Hence one cannot recover the needed oscillation by collapsing a small rational orbit to the determinant and then inserting a fresh character.

The remaining target is therefore genuinely pre-positivity and four-structure: it must estimate the physical measure **inside each low rational orbit**.

G891 does not find a current source theorem that accepts this packet. Because G891 imports no new external positive theorem, no new literature theorem number is claimed.

---

## 9. Diagnostics

`outputs/G891/check_g891.py` is stdlib-only and checks:

1. direct low-shell sum equals the reduced-rational orbit reindexing, both untruncated and for several finite cutoffs;
2. the full coefficient formula (0.8);
3. the `Y`-rough identity coefficient is exactly `1`;
4. Farey separation of distinct reduced small rational orbits.

Recorded output:

```text
PASS reduced-rational orbit reindexing 3006
PASS full orbit coefficient formula 796
PASS Y-rough central identity 42
PASS Farey separation 2252
G891 DIAGNOSTIC PASS
```

Finite checks are diagnostic only. The mathematical claims are proved in Sections 3--7.

---

## 10. Claim ledger

| Claim | G891 status |
|---|---|
| G842 favorable-coprime relative trace | **frozen input** |
| original high `d>=K^eta` shell | **frozen fixed-power deletion** |
| exact reduced-rational orbit reindexing | **PROVED** |
| complete orbit coefficient `phi(rad C)/rad C * mu(r)/phi(r)` | **PROVED** |
| isolated `d=1` coefficient equals fully reassembled identity-orbit coefficient | **NO; corrected distinction** |
| reduced denominator `r>=K^zeta` inside low `d` shell | **NEW FIXED-POWER DELETION** |
| small `r<K^zeta` rational windows overlap and cancel pointwise | **NO; pairwise separated** |
| truncated identity coefficient is uniformly `K^-delta` | **NO** |
| `Y`-rough `C` has identity coefficient exactly `1` | **PROVED** |
| generic scalar/BDH route closes identity orbit | **NO / G841 obstruction applies** |
| true small-rational four-structure theorem (0.24) | **OPEN** |
| non-favorable circle sectors | **OPEN upstream** |
| whole low-excess M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 11. Provenance

Frozen/hash-valid positive project inputs checked at dependency gate:

```text
67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3  00_RESEARCH_PROTOCOL.md
d39aa941441733ef0481c38e5679d31db78a9a89ae321dae7b9cae77213e2ddc  tasks/G891.md
549c5af666f99c70e2b2fba846031627a8e630924509f164c4a6bbd667da4bd8  outputs/G842/RESULT.md
2474605b822623300e4341b6fe3b8171071609eebda950b36e024c49780f690b  outputs/G841/RESULT.md
c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8  outputs/G736/RESULT.md
96b7be3f8517327346416b2bf64b454f383365e78da99cd7e8782abcee6a932b  outputs/G787/RESULT.md
21d599ec4cfd706e3fc5e9e79f8f9111f3f0a5c0aaf2ad074b4de365c611b334  outputs/G738/RESULT.md
9fda57dd2033d4921c86d3923e12d2255ce8932a94191eb2b17de00aaa895a4b  outputs/G710/RESULT.md
```

Dispatch-warning chronology:

```text
G824: unfinished at dispatch; later frozen/hash-valid before G891 dependency gate; not used positively.
G830: unfinished at dispatch; at G891 dependency gate RESULT.md was not read-only and RESULT.sha256 was absent; not used positively.
```

No target averaging. No Lean/lake. No push. All G891 writes are under `outputs/G891`.

---

## Parent-facing bottom line

G891 sharpens the G842 residual shell in two steps.

First, the geometric `d`-shell decomposition is over-refined: many pairs `(d,k)` represent the same reduced rational center. Coherent reassembly gives exact coefficients `A_{C,Y}(r)`. This yields a second fixed-power deletion: after G842 removes `d>=K^eta`, G891 removes all reduced denominators `r>=K^zeta` for any fixed `0<zeta<eta`.

Second, the remaining `r<K^zeta` arcs are pairwise separated by much more than the physical width `R`. Therefore there is no pointwise shell-interference mechanism left. The identity arc is especially rigid: its truncated coefficient is `sum_{d|C,d<K^eta} mu(d)/d`, and it equals exactly `1` whenever the circle modulus is `K^eta`-rough. So shell Möbius cancellation cannot uniformly provide the missing power.

The true survivor is now a finite small-rational family of **profile-specific four-structure covariance problems**, one of which is the physical identity/common-quotient orbit. Any fixed `K^{-delta}` on that family would suffice, but current scalar BDH/large-sieve or post-determinant character architectures do not supply it without spending the relevant signs or encountering the G841 Mertens channel.

\[
\boxed{\textbf{M1 remains OPEN. Binary Goldbach remains OPEN.}}
\]
