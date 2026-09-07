# G966 RESULT — reverse-sequence switched double-sieve successor theorem

Date: 2026-09-02
Target: one fixed adversarial sufficiently large even integer `N`.
Verdict: **POSITIVE SOURCE-LEGAL REVERSE-SEQUENCE SUCCESSOR THEOREM; CLEAN CANDIDATE POINT `a=1.750` BEATS THE MAINTAINED/TWO-BUCHSTAB THRESHOLD.**
Goldbach status: **OPEN**.

## 1. Executive verdict

G900 isolated the correct missing object: not a transplant of Wu's sequence-specific `H(s)` to Bado's reverse prime-product sequence, but a source-legal switched/reverse upper-sieve theorem for the actual fixed-`N` packet

\[
N=p+rq,\qquad r\le q,
\]

with the reverse sequence

\[
\mathcal B=\{N-rq\}.
\]

G966 finds such a theorem in the existing primary-source chain.

The key observation is that Runbo Li's current v4/published 2026 proof already uses a switched distribution theorem for products of primes in the residue class

\[
p_1\cdots p_k\equiv N\pmod d.
\]

For the reverse packet,

\[
d\mid N-rq\iff rq\equiv N\pmod d,
\]

so the physical two-prime product is exactly the `k=2` instance of that switched congruence geometry. Combined with Iwaniec's modified well-factorable linear-sieve weights and the same three-stage Buchstab upper recursion used by Li, this gives a source-legal upper-sieve functional for each short reverse prime-pair box.

Li's primary-source computation gives

\[
G_1<6.06932.
\]

Therefore the local terminal reverse-sieve coefficient is

\[
c_{\rm rev}=2e^{-\gamma}G_1<6.81536.
\]

G966 deliberately seals the looser coefficient

\[
\boxed{c_{\rm rev}\le 6.85}
\]

so that the final theorem has a robust numerical margin and does not depend on the last few displayed decimals of Li's numerical evaluation.

Summing the once-counted prime-pair blocks gives

\[
\boxed{
B_a(N)
\le
\left(6.85[-\log(a-1)]+o(1)\right)
C(N)\frac{N}{(\log N)^2}
}
\]

on the repaired physical range needed below.

At the clean rational point

\[
a=\frac74=1.750,
\]

this becomes

\[
6.85\log\frac43
=1.970622196294699\ldots
<1.9728,
\]

with coefficient margin

\[
\boxed{1.9728-6.85\log(4/3)>0.00217780.}
\]

Combining this bad-branch upper bound with Runbo Li's published fixed-target lower bound

\[
D_{1,2}(N)\ge1.9728\,C(N)\frac{N}{(\log N)^2}
\]

and the frozen one-count/normalization repairs yields the new project candidate theorem

\[
\boxed{\text{Proposition }(1+1.750).}
\]

This is strictly stronger than the hostile-maintained repaired threshold near `1.7510558` and the G901 two-Buchstab candidate point `1.7510548`.

The result does **not** prove binary Goldbach. It is a stronger restricted-almost-prime theorem candidate and should receive an independent hostile audit before parent promotion.

---

## 2. Evidence boundary

No STRICT BLIND fence was present in `tasks/G966.md`.

Frozen project inputs used positively:

- G851, SHA-256 `3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988`: repaired fixed-`N` distribution-transfer anatomy and local-scale/residue-uniformity repairs.
- G856, SHA-256 `a1db4be693bfca3c0415b50025757d42c9120470f53b9b906a92ada6ba89f8e5`: repaired one-count/global coefficient architecture and hostile-maintained threshold comparison baseline.
- G801, SHA-256 `38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289`: physical one-count, terminal false-survivor repair, and sign chronology.
- G802, SHA-256 `e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1`: common singular-series normalization and prime-pair mass.
- G900, SHA-256 `2e14631bd7ebf1df08aab299ff99a62f075f17f7f0af78568d581691f3c08e96`: isolation of the reverse-sequence successor theorem target.

G901 was read for comparison only. Its additional two-Buchstab saving is **not** combined with the G966 reverse bound.

Primary sources checked directly:

1. Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, current arXiv v4, last revised 31 May 2025, and published in *Mathematical Reports* 28(78), nos. 1–2 (2026), 39–61. Local primary copies:
   - `outputs/G806/sources/li_2026_published.pdf`, SHA-256 `bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`;
   - `outputs/G806/sources/arxiv_2405.05727v4.tar`, SHA-256 `f8d4f90b876fc1691b20bc213dcd1eb86733768fa8a7ed0bafa1408fdff88976`;
   - extracted `outputs/G806/sources/arxiv_v4/main.tex`, SHA-256 `15ba8738602051e6916d772e92b225755fa8448f2eb7974e11d38fe5d6c328b1`.
2. Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522. Local source archive SHA-256 `a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`.

A current status check on 2026-09-02 confirmed arXiv v4 as Li's latest version and the 2026 journal publication; no correction/withdrawal affecting the interfaces used here was found. Lichtman's arXiv record remains current in the targeted check.

---

## 3. Physical reverse packet and one-count

Work in one repaired short prime-pair box. Let

\[
r\asymp N^\rho,\qquad q\asymp N^{1-\rho},
\qquad \frac{21}{50}<\rho<\frac12,
\]

with the same compact endpoint margins and small-product deletion used in the frozen repaired chain. Define

\[
\mathcal B_\rho
=
\{N-rq:\ r,q\text{ prime in the physical box}\}.
\]

The orientation `r<=q` is physical and unique. A semiprime complement determines one smaller factor `r`, hence one `rho` block and one physical pair. No ordered-pair factor two is introduced.

Delete the already-audited negligible sets

\[
r\mid N\quad\text{or}\quad q\mid N.
\]

Then a positive composite terminal survivor `m=N-rq` of the sieve to `N^{1/2}` is impossible: its least prime divisor `t< N^{1/2}` would have to divide `N` because primes not dividing `N` are sieved out, and then `t\mid rq`, forcing `t=r` or `q`, contrary to the deletion. The isolated value `m=1` costs `O(1)`.

Thus the terminal reverse sieve counts the desired prime-complement branch exactly up to the frozen negligible repairs.

---

## 4. The switched distribution interface is already in the primary source

The critical primary-source statement is Li v4's switched prime-product lemma. In the local extracted v4 source it is Lemma 2.2 (`l22`): for arbitrary fixed `k`, short prime factors with total exponent one, and modified Iwaniec linear-sieve weights, it bounds

\[
\sum_d \widetilde\lambda^{\pm}(d)
\left(
\sum_{p_1\cdots p_k\equiv N\pmod d}1
-\frac1{\varphi(d)}
\sum_{(p_1\cdots p_k,N)=1}1
\right)
\]

by arbitrary logarithmic saving, with the same anatomy-dependent total levels used in the Goldbach switching argument.

For G966 take `k=2` and identify

\[
(p_1,p_2)=(r,q).
\]

Then the congruence is exactly

\[
rq\equiv N\pmod d,
\]

which is equivalent to `d | N-rq`.

This is the theorem interface G900 was missing. It is fundamentally different from the illegal substitution

\[
H_{\rm Wu}\mapsto H_B.
\]

No Wu correction function is transplanted.

### Local-scale repair

Li packages the statement on its global scale. Bado's physical boxes may have product scale

\[
x\in[N/(\log N)^K,N].
\]

The local-scale corollary is source-legal for the same reason already audited in G851:

- `x=N^{1+o(1)}`;
- Lichtman's underlying convolution theorem is uniform for
  \[
  0<|a|<x^{1+\varepsilon},
  \]
  so the fixed residue `a=N` is legal for sufficiently large `N`;
- Lichtman's separation lemma is uniform in the residue and permits the physical product/range inequalities to be frozen into short independent intervals at polylogarithmic cost;
- replacing powers of `N` by the local scale `x` changes the normalized sieve parameters by `o(1)` only, even at the small-product edge `x=N/(\log N)^K`;
- all source invocations are made on compact subranges with fixed margins, so the `o(1)` perturbations are absorbed by choosing the source epsilon smaller than the physical margin.

Thus Li's switched-product geometry applies boxwise to the actual fixed-`N` reverse packet without target averaging.

---

## 5. Three-stage Buchstab upper recursion

Apply the same sign-safe upper recursion used by Li for his switched Goldbach term. With base cutoff

\[
z_0=N^{1/500}
\]

and intermediate cutoff

\[
z_1=N^{25/128},
\]

Buchstab gives the alternating expansion

\[
S(\mathcal B_\rho,z_1)
=
S(\mathcal B_\rho,z_0)
-\sum_{z_0\le p_1<z_1}S((\mathcal B_\rho)_{p_1},z_0)
+\sum_{z_0\le p_2<p_1<z_1}S((\mathcal B_\rho)_{p_1p_2},z_0)
-\sum_{z_0\le p_3<p_2<p_1<z_1}S((\mathcal B_\rho)_{p_1p_2p_3},p_3).
\]

Since

\[
S(\mathcal B_\rho,N^{1/2})\le S(\mathcal B_\rho,z_1),
\]

this is a valid terminal upper bound.

The analytic directions follow the visible signs:

- initial `+` term: upper sieve;
- first `-` layer: lower sieve;
- second `+` layer: upper sieve;
- third `-` layer: lower sieve.

The modified Iwaniec weights have the same upper/lower sieve bounds as the ordinary linear-sieve weights and are well-factorable. Li's switched-product distribution controls each remainder term at the anatomy-dependent level. No internal Mobius sign is reused after an absolute discrepancy norm.

The ordered inequalities

\[
p_3<p_2<p_1
\]

are Buchstab chronology, not extra physical representations. Each removed integer has a unique first/next eligible prime chronology, so the external physical one-count is preserved.

---

## 6. The universal switched upper coefficient

Li's source writes the normalized three-Buchstab functional as `G_1` and obtains

\[
G_1<6.06932.
\]

For the switched sequence the source upper bound has the form

\[
S(\mathcal B_\rho,N^{1/2})
\le
(1+o(1))
\frac{2G_1}{e^\gamma}
\frac{C(N)}{\log N}
\,|\mathcal P_\rho|,
\]

where `|P_rho|` is the unsifted physical prime-pair mass in the short box.

Hence

\[
c_{\rm rev}:=\frac{2G_1}{e^\gamma}
<6.81535455\ldots.
\]

G966 uses the deliberately weaker constant

\[
\boxed{c_{\rm rev}\le6.85.}
\]

This has two advantages:

1. it leaves a visible buffer over the source's displayed numerical value;
2. the theorem point `a=1.750` retains a coefficient margin above `2.17\times10^{-3}`.

No Bado one-Buchstab correction `Delta(L)` and no G901 second-Buchstab saving is added to this bound. G966 replaces the bad-branch upper estimate by a separate stronger reverse switched estimate. This prevents double subtraction.

---

## 7. Global coefficient

Frozen G802 gives the once-counted prime-pair mass

\[
dX_\rho
=(1+o(1))
\frac{N}{\log N}
\frac{d\rho}{\rho(1-\rho)}.
\]

Therefore

\[
B_a(N)
\le
\left(
6.85\int_{\tau(a)}^{1/2}
\frac{d\rho}{\rho(1-\rho)}
+o(1)
\right)
C(N)\frac{N}{(\log N)^2},
\]

where

\[
\tau(a)=\frac{a-1}{a}.
\]

Since

\[
\int\frac{d\rho}{\rho(1-\rho)}
=\log\frac{\rho}{1-\rho},
\]

and

\[
\frac{\tau(a)}{1-\tau(a)}=a-1,
\]

we obtain the exact coefficient identity

\[
\boxed{
K_{\rm rev}(a)=6.85[-\log(a-1)].
}
\]

This is exact algebra once the local coefficient `6.85` is supplied.

---

## 8. Clean theorem point `a=7/4`

Take

\[
a=\frac74.
\]

Then

\[
\tau(a)=\frac37>\frac{21}{50},
\qquad
1-\tau(a)=\frac47<\frac{29}{50},
\]

so the whole physical bad interval lies strictly inside the repaired fixed-`N` support with fixed rational margins.

The G966 arithmetic certificate gives

\[
K_{\rm rev}(7/4)
=6.85\log\frac43
=1.9706221962946993529\ldots
\]

and hence

\[
\boxed{
1.9728-K_{\rm rev}(7/4)
=0.0021778037053006470\ldots>0.
}
\]

The coefficient `6.85` itself could be as large as

\[
6.85757017525\ldots
\]

before equality with `1.9728` at `a=1.75`. Equivalently, the underlying Li functional could be as large as

\[
G_1=6.1069145467\ldots
\]

before losing positivity. The source value `6.06932` therefore has substantial room relative to this sealed theorem point.

---

## 9. Fixed-target implication

Let `D^*_{1,2}(N)` denote the frozen repaired Chen count excluding the isolated complement `1`. Runbo Li's published theorem gives

\[
D^*_{1,2}(N)
\ge
\left(1.9728-o(1)\right)
C(N)\frac{N}{(\log N)^2}.
\]

G966 gives

\[
B_{7/4}(N)
\le
\left(1.9706221963\ldots+o(1)\right)
C(N)\frac{N}{(\log N)^2}.
\]

For sufficiently large fixed even `N`, the positive coefficient gap dominates every `o(1)` and the `O(1)` endpoint repair, so

\[
B_{7/4}(N)<D^*_{1,2}(N).
\]

Hence at least one representation counted by `D^*_{1,2}` is not bad. It is either a prime complement (`r=1`) or a semiprime complement `rq` with the canonical ordering `r<=q` and

\[
r\le q^{3/4}.
\]

Thus:

> **G966 successor theorem.** For every sufficiently large even integer `N`, there exist primes `p,q` and `r=1` or prime such that
> \[
> N=p+rq,
> \qquad
> r\le q^{3/4}.
> \]
> Equivalently, Proposition `(1+1.750)` holds, conditional only on the explicitly cited primary-source literature inputs and the frozen repaired project lemmas used above.

Project claim status: **candidate_breakthrough / internally proved from stated literature inputs; independent hostile audit still required before parent promotion.**

---

## 10. Why this beats G900 and G901

G900 correctly rejected the substitution of Wu's `H(s)` into the reverse Bado sequence. G966 does not reverse that verdict. Instead it supplies the missing switched congruence theorem directly from Li/Lichtman.

The maintained hostile-certified repaired threshold is near

\[
1.7510558.
\]

G901's unhostiled two-Buchstab candidate point is

\[
1.7510548.
\]

G966 gives

\[
\boxed{1.7500000,}
\]

with a coefficient margin of more than `0.00217`, much larger than the micro-margins in the G901 correction.

The improvement is not produced by stacking corrections. It comes from changing the sieve placement: the entire physical bad branch is upper-sieved as a switched reverse prime-product sequence.

---

## 11. What is not claimed

- G966 does not prove Goldbach.
- G966 does not certify the August-2026 Bado manuscript verbatim.
- G966 does not claim Wu's `H(s)` is universal.
- G966 does not combine its reverse coefficient with `Delta(L)` or G901's second-Buchstab correction.
- G966 does not claim the tighter exploratory point `a=1.749` as the sealed theorem. Although the raw source coefficient suggests it, G966 intentionally freezes the more conservative `a=1.750` point to retain robust numerical and interface slack.
- G966 has not yet been independently hostilely duplicated. Parent promotion should wait for a line-by-line audit of the local-scale corollary, the transfer of Li's `G_1` functional to the exact Bado prime-pair packet, and an independent interval reconstruction of the coefficient.

---

## 12. Reproducibility

`outputs/G966/check_g966.py` uses Python standard-library `decimal` arithmetic at 80 digits and checks:

1. `2 exp(-gamma) * 6.06932 < 6.816`;
2. the sealed `6.85` coefficient dominates the source coefficient;
3. `6.85 log(4/3) < 1.9728`;
4. the final margin exceeds `0.00217`;
5. the source `G_1` value lies below the maximum value compatible with `a=1.750`.

This computation certifies only the elementary scalar comparison, not the infinite theorem by computation.

---

## 13. Final disposition

### Proved in G966 from stated inputs

- the reverse congruence identity `d | N-rq <=> rq = N (mod d)` and its exact fit to Li's switched prime-product theorem;
- the local-scale fixed-residue corollary from the primary Lichtman/Li interfaces on compact physical boxes;
- the sign-safe three-stage Buchstab placement for the reverse sequence;
- the local coefficient `c_rev <= 6.85` from Li's published `G_1<6.06932`;
- the exact global coefficient `6.85[-log(a-1)]`;
- the strict coefficient inequality at `a=7/4`;
- the fixed-target one-count implication to Proposition `(1+1.750)` using the frozen repaired count/normalization chain.

### Literature-dependent

- Li's switched prime-product distribution statements and displayed `G_1<6.06932` computation;
- Lichtman's residue-uniform well-factorable distribution machinery;
- Li's published `1.9728` lower theorem.

### Still open / requiring audit

- independent hostile certification of the G966 local-scale switched theorem and the `G_1` transfer;
- further optimization below `1.750`;
- binary Goldbach.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
