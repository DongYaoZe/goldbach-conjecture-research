# G854 RESULT — prime-power deweighting and terminal sieve-survivor repair for Bado

Date: 2026-09-01  
Target: one fixed adversarial sufficiently large even integer `N` throughout.  
Verdict: **PASS — the two cleanup defects admit a complete application-specific fixed-`N` repair with power savings.**  
Goldbach status: **OPEN**.

## 1. Executive statement

This task closes two local bookkeeping gaps in the Bado bad-semiprime upper-bound architecture that G802/G804/G808 had identified but had not written as a complete lemma.

The first gap is the passage from a `Lambda(u)Lambda(v)` distribution statement to an unweighted prime-prime statement. Bado's Appendix A states this for an arbitrary bounded discrepancy kernel and then counts proper prime powers without restoring the outer modulus sum. That generic statement is false. The repair below uses the **actual arithmetic-progression discrepancy**

\[
\mathcal E_m(u,v;N)
:=\mathbf 1_{uv\equiv N\pmod m}
-\frac{\mathbf 1_{(uv,m)=1}}{\varphi(m)},
\tag{1.1}
\]

with the actual modified linear-sieve modulus weights. For every fixed pair `(u,v)` with `uv!=N`, the congruence part sees only moduli dividing `uv-N`, while the expected part is a reciprocal-`phi` sum. This gives a fixed-pair modulus bound of size `N^{o(1)}` (indeed a fixed polylogarithm for the expected part), so the sparse proper-prime-power support really is negligible. The exceptional equality `uv=N`, where divisor support degenerates because every modulus divides zero, is isolated and is still negligible because all Bado modulus levels are a fixed power below `N`.

The second gap is the terminal identification of

\[
S_\rho(N^{1/2})
\]

with a prime-complement count when the sieve product omits primes dividing `N`. If a positive composite `m=N-rq` survives, its least prime divisor must divide `N`; since it also divides `rq`, it equals `r` or `q`. Thus all false composite survivors lie in the explicit exceptional set `r|N or q|N`, which has power-smaller cardinality. The isolated `N-p=1` endpoint in the imported `D_{1,2}` count and the terminal value `N-rq=1` each cost at most `O(1)`.

Consequently every cleanup contribution in this result is

\[
\boxed{
 o\!\left(C(N)\frac{N}{(\log N)^2}\right).
}
\tag{1.2}
\]

No generic bounded-kernel lemma is used. No target averaging is used. No physical Möbius/sieve sign is recreated after an absolute-value estimate.

This result repairs these cleanup interfaces only. It does not by itself certify all of Bado Proposition 4.5 or the claimed Proposition `(1+1.768)`. Binary Goldbach remains OPEN.

---

## 2. Dependency and source gate

### 2.1 Dispatch-time siblings G824 and G830

The G854 prompt expressly required a chronology gate because G824 and G830 were unfinished when this task was dispatched.

At the G854 dependency gate on 2026-09-01:

- `outputs/G824/RESULT.md` was read-only and its SHA-256 matched `outputs/G824/RESULT.sha256`:
  `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`.
  Thus G824 had become frozen/hash-valid before this gate. It is mathematically irrelevant to G854 and is not used below.
- `outputs/G830/RESULT.md` was not read-only and there was no `outputs/G830/RESULT.sha256`. Hence G830 was **not** frozen/hash-valid at this gate and is not used positively below.

### 2.2 Bado primary source

The target manuscript was checked from the current author-uploaded ResearchGate record:

Idriss Olivier Bado, *Restricted almost-prime representations in the binary Goldbach problem*, August 2026 preprint, DOI `10.13140/RG.2.2.17384.64003`.

The current record still identifies it as a preprint/full-text author upload; no corrected or withdrawn replacement was found in the source-status check. The parts relevant here are the physical definition of `D_{1,2}`, the discrepancy in Proposition 4.5, the terminal sieve product `P_N(z)`, and Appendix A's prime-power deweighting.

### 2.3 Lichtman primary source and actual coefficient class

Primary source read directly from the project archive

`literature/lichtman_2309.08522_source.tar`, SHA-256

`a9ddb5eb9b402aa9b934dfdf5cf8f347bea64dbd2c82b6dd58299ac144a8425f`,

member `primesAPGold2.tex`:

Jared Duker Lichtman, *Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.

The source definition says that a well-factorable sequence of level `Q` is a convolution of two **1-bounded** sequences for every factorization `Q=Q1 Q2`. It also states that Iwaniec's modified linear-sieve weights `\widetilde\lambda^\pm` have the same sieve upper/lower bounds as the original linear-sieve weights and are well-factorable. Thus, for a fixed well-factorable representation,

\[
|\lambda_d|
\le \sum_{ab=d}1
=\tau(d).
\tag{2.1}
\]

Allowing `|lambda_d|<=tau(d)^B` for a fixed `B` below is therefore conservative and covers every task-relevant factor/restoration convention. The primary source also writes the exact discrepancy with the same two terms as (1.1), including the `1/phi(m)` expected term. This is why noncoprime or prime-power pieces cannot be handled by a bare `|E|<=1` argument.

No external analytic theorem is needed for the cleanup bounds themselves after these actual support/weight facts are fixed; the proof below is elementary.

---

## 3. The actual Bado modulus families

Write

\[
L:=\log N.
\]

The cleanup lemma only needs two modulus geometries that occur physically in Bado.

### Family A: ordinary modified-sieve modulus

The modulus is

\[
m=d,
\]

where `d` is squarefree, supported on the physical sieve primes, `(d,N)=1`, and the coefficient satisfies

\[
|\lambda_d|\le \tau(d)^B
\tag{3.1}
\]

for some fixed `B` (in the direct well-factorable representation one may take `B=1`). The ordinary transferred level in the relevant compact `rho`-range is a fixed power below `N`.

### Family B: one exposed Buchstab prime

The modulus is

\[
m=\ell d,
\tag{3.2}
\]

where `ell` is the exposed prime, `ell\nmid N`, the frozen modified lower-sieve weight is supported on squarefree `d` with

\[
(d,\ell N)=1,
\qquad P^+(d)<\ell,
\tag{3.3}
\]

and again `|lambda_d|<=tau(d)^B`. The condition `P^+(d)<ell` is the physical support after the moving-cutoff freezing; in particular `ell` is the unique largest prime factor of `ell d`. Hence

\[
(\ell,d)\longmapsto m=\ell d
\tag{3.4}
\]

is injective on this family.

The anatomy-dependent level satisfies

\[
\ell d\le N^{153/256-c\varepsilon}
\tag{3.5}
\]

on the transferred cells. The ordinary level is also below `N^{153/256+o(1)}` once `rho>103/256` is fixed. Therefore, after fixing the usual positive margins and taking `N` large, both families are contained in a common subcritical level

\[
\boxed{m\le N^\gamma\quad\text{for some fixed }\gamma<1.}
\tag{3.6}
\]

For example `gamma=3/5` is a harmless common envelope because `153/256<3/5`.

This fixed power gap from `1` is used only for the exceptional equality `uv=N`.

---

## 4. Elementary divisor-weight lemmas

We record the small estimates needed to keep the modulus ledger.

### Lemma 4.1: divisor-supported congruence weight

Fix `B>=0`. For every nonzero integer `h` with `|h|<=N^2`,

\[
\sum_{d\mid h}\tau(d)^B
\le \tau(|h|)^{B+1}
=N^{o(1)}.
\tag{4.1}
\]

Indeed `tau(d)<=tau(|h|)` for `d|h`, and there are `tau(|h|)` divisors. The standard elementary divisor bound says that for every fixed `eta>0`,

\[
\tau(n)\ll_\eta n^\eta.
\tag{4.2}
\]

Only this arbitrarily small fixed power form is needed.

For Family B, injectivity (3.4) gives, for `h!=0`,

\[
\sum_{\ell,d:\ \ell d\mid h}|\lambda_d|
\le
\sum_{m\mid h}\tau(m)^B
\le \tau(|h|)^{B+1}
=N^{o(1)}.
\tag{4.3}
\]

Thus exposing `ell` does **not** create an extra family-size factor.

### Lemma 4.2: reciprocal-`phi` weight

For squarefree `d`,

\[
\frac{\tau(d)^B}{\varphi(d)}
=
\prod_{p\mid d}\frac{2^B}{p-1}
\le
\frac{2^{(B+1)\omega(d)}}{d}.
\tag{4.4}
\]

Let

\[
K:=2^{B+1}.
\]

For squarefree `d`, `K^{\omega(d)}<=d_K(d)`, where `d_K` is the `K`-fold divisor function. Hence

\[
\sum_{d\le X}\frac{\tau(d)^B}{\varphi(d)}
\le
\sum_{n\le X}\frac{d_K(n)}n
\le
\left(\sum_{a\le X}\frac1a\right)^K
\ll_B (\log(2X))^K.
\tag{4.5}
\]

This proof is just the `K`-tuple divisor expansion; no prime number theorem or Mertens theorem is needed.

In Family B, `(ell,d)=1`, so

\[
\frac1{\varphi(\ell d)}
=
\frac1{(\ell-1)\varphi(d)}.
\]

Also

\[
\sum_{\ell\le X}\frac1{\ell-1}
\le 2\sum_{2\le n\le X}\frac1n
\ll \log(2X).
\tag{4.6}
\]

Therefore

\[
\sum_{\ell,d:\ \ell d\le X}
\frac{|\lambda_d|}{\varphi(\ell d)}
\ll_B (\log(2X))^{K+1}.
\tag{4.7}
\]

Again no false bounded-kernel estimate is present: (4.5) and (4.7) explicitly retain the expected-term modulus weight.

### Lemma 4.3: raw modulus mass below a subcritical level

For fixed `B`, one also has

\[
\sum_{d\le X}\tau(d)^B
\ll_B X(\log(2X))^{K-1}
\tag{4.8}
\]

after enlarging `tau(d)^B` by a fixed `d_K(d)`. Likewise, by injectivity (3.4),

\[
\sum_{\ell,d:\ \ell d\le X}|\lambda_d|
\ll_B X(\log(2X))^{O_B(1)}.
\tag{4.9}
\]

These deliberately crude estimates are used only when `uv=N` and the congruence support no longer restricts the modulus.

---

## 5. Fixed-pair discrepancy bound with the actual kernel

Define the weighted modulus norm for Family A by

\[
\mathcal M_A(u,v)
:=
\sum_d |\lambda_d|\,|\mathcal E_d(u,v;N)|,
\tag{5.1}
\]

and for Family B by

\[
\mathcal M_B(u,v)
:=
\sum_{\ell,d}|\lambda_d|\,
|\mathcal E_{\ell d}(u,v;N)|.
\tag{5.2}
\]

All physical coprimality and level restrictions are retained in these sums.

### Case 1: `uv!=N`

Put `h=uv-N!=0`. Since

\[
\mathbf 1_{uv\equiv N\pmod m}=\mathbf 1_{m\mid h},
\]

we have pointwise

\[
|\mathcal E_m(u,v;N)|
\le
\mathbf 1_{m\mid h}+\frac1{\varphi(m)}.
\tag{5.3}
\]

For Family A, (4.1) and (4.5) yield, for every fixed `eta>0`,

\[
\mathcal M_A(u,v)
\ll_{B,\eta} N^\eta+L^{O_B(1)}.
\tag{5.4}
\]

For Family B, use the injective largest-prime map in the congruence term and (4.7) for the expected term:

\[
\mathcal M_B(u,v)
\ll_{B,\eta} N^\eta+L^{O_B(1)}.
\tag{5.5}
\]

These are the missing load-bearing bounds. They explain exactly why the proper-prime-power support may be counted sparsely **in the actual Bado discrepancy**, while the same conclusion is false for an arbitrary bounded kernel.

### Case 2: `uv=N`

Here every admissible modulus divides `uv-N=0`, so (4.1)/(4.3) cannot be invoked. Instead, (4.8), (4.9), and the common level (3.6) give

\[
\mathcal M_A(u,v)+\mathcal M_B(u,v)
\ll_B N^\gamma L^{O_B(1)},
\qquad \gamma<1.
\tag{5.6}
\]

The equality case is therefore not hidden inside a divisor-bound slogan; it is paid for with the genuine subcritical modulus level.

---

## 6. Proper-prime-power deweighting lemma

Let

\[
\vartheta_1(n):=\frac{\Lambda(n)}{\log n}
\qquad(n\ge2).
\tag{6.1}
\]

Then

- `vartheta_1(p)=1` for a prime `p`;
- `vartheta_1(p^k)=1/k<=1` for every proper prime power `k>=2`;
- it vanishes off prime powers.

After the two-dimensional Abel/partial-summation step in Bado, replacing `vartheta_1(u)vartheta_1(v)` by `1_P(u)1_P(v)` creates only terms with at least one **proper** prime power. Prime squares in the *physical semiprime complement* `rq` are not being removed here: if `r=q` are genuine primes, both analytic variables are prime and their weights are `1`.

Consider a dyadic box

\[
u\asymp R,\qquad v\asymp Q,
\tag{6.2}
\]

from the Bado transfer. On every retained compact box there is a fixed `c_0>0` with

\[
R,Q\ge N^{c_0},
\qquad RQ\ll N.
\tag{6.3}
\]

(In the actual Bado range the smaller prime exponent is already above `103/256`; much less than this is sufficient here.)

### 6.1 Counting proper prime powers

The number of proper prime powers in `(R,2R]` is `O(R^{1/2})`. Indeed the squares contribute `O(R^{1/2})`; powers `p^k` with `k>=3` contribute at most

\[
O(R^{1/3}\log R)=O(R^{1/2}).
\]

Hence the number of pairs in (6.2) with at least one proper-prime-power coordinate is

\[
\ll R^{1/2}Q+RQ^{1/2}
\ll RQ\,N^{-c_0/2}
\ll N^{1-c_0/2}.
\tag{6.4}
\]

The weights `vartheta_1` are at most `1`.

### 6.2 The nonequality pairs

For `uv!=N`, combine (6.4) with (5.4)/(5.5). Choose the small divisor-bound exponent `eta<c_0/4`. The entire proper-prime-power discrepancy from one dyadic/frozen cell is

\[
\ll
N^{1-c_0/2}
\bigl(N^\eta+L^{O_B(1)}\bigr)
\ll N^{1-c_0/4}L^{O_B(1)}.
\tag{6.5}
\]

Therefore, for every fixed `A`,

\[
N^{1-c_0/4}L^{O_B(1)}
=o\!\left(\frac{N}{L^A}\right).
\tag{6.6}
\]

In particular it is `o(N/L^2)`.

The restoration of the finitely/polylogarithmically many dyadic boxes, short `ell` intervals, Heath--Brown labels, or partial-summation boundary pieces only changes the fixed power of `L`; the power saving in (6.5) absorbs all of them.

### 6.3 The equality `uv=N`

There are at most `tau(N)=N^{o(1)}` factor pairs `(u,v)` with `uv=N`, including the subset where one coordinate is a proper prime power. Apply (5.6): for arbitrary fixed `eta>0`,

\[
\sum_{uv=N}
\vartheta_1(u)\vartheta_1(v)
\bigl(\mathcal M_A(u,v)+\mathcal M_B(u,v)\bigr)
\ll
N^{\gamma+\eta}L^{O_B(1)}.
\tag{6.7}
\]

Since `gamma<1`, choose `eta<(1-gamma)/2`; then

\[
N^{\gamma+\eta}L^{O_B(1)}
=o\!\left(\frac{N}{L^A}\right)
\tag{6.8}
\]

for every fixed `A`.

Thus the equality that invalidates the naive divisor-support argument is itself harmless after a separate, correct estimate.

### 6.4 Deweighting conclusion

Combining (6.5)--(6.8), the `Lambda Lambda`/partial-summation distribution may be replaced by the genuine prime-prime distribution in the Bado boxes with total cleanup error

\[
\boxed{
E_{\rm pp}(N)
=o\!\left(\frac{N}{L^A}\right)
\quad\text{for every fixed }A,
}
\tag{6.9}
\]

once the source theorem is requested with enough logarithmic saving to absorb the fixed restoration entropy.

For G854 only `A=2` is needed.

---

## 7. The `N-p=1` endpoint

Bado writes the imported almost-prime count in the form

\[
D_{1,2}(N)
=\#\{p\in\mathbb P:p<N,\ \Omega(N-p)\le2\}.
\tag{7.1}
\]

With the standard convention `Omega(1)=0`, this includes the exceptional value

\[
N-p=1,
\qquad p=N-1,
\tag{7.2}
\]

if `N-1` is prime. There is at most one such `p`.

Define the cleaned count

\[
D^*_{1,2}(N)
:=\#\{p<N:p\text{ prime},\ 2\le N-p,\ \Omega(N-p)\le2\}.
\tag{7.3}
\]

Then

\[
D^*_{1,2}(N)
\ge D_{1,2}(N)-1.
\tag{7.4}
\]

Thus

\[
E_{1}(N)\le1.
\tag{7.5}
\]

There is a separate terminal-sieve value `N-rq=1`. Under the canonical orientation `r<=q`, the equation `rq=N-1` has at most one prime-prime factorization, so that endpoint also contributes `O(1)`. Neither endpoint can affect a coefficient on the scale `N/L^2`.

---

## 8. Composite terminal survivors when sieve primes dividing N are omitted

After the prime-power deweighting, take genuine primes `r<=q` and put

\[
m:=N-rq>1.
\tag{8.1}
\]

Bado's terminal sieve uses

\[
P_N(z):=\prod_{\substack{p<z\\p\nmid N}}p,
\tag{8.2}
\]

so primes dividing `N` are intentionally omitted.

Suppose `m` is composite and nevertheless survives at `z=N^{1/2}`:

\[
(m,P_N(N^{1/2}))=1.
\tag{8.3}
\]

Let `t=P^-(m)` be the least prime divisor of `m`. Since `m<N`,

\[
t\le\sqrt m<\sqrt N.
\tag{8.4}
\]

If `t\nmid N`, then `t` occurs in the product (8.2), contradicting (8.3). Hence `t|N`. But `t|m=N-rq` as well, so

\[
t\mid rq.
\tag{8.5}
\]

Because `r,q` are primes,

\[
\boxed{t=r\quad\text{or}\quad t=q.}
\tag{8.6}
\]

Therefore every positive composite false survivor is contained in

\[
\boxed{\{r\mid N\}\ \cup\ \{q\mid N\}.}
\tag{8.7}
\]

This is an exact fixed-`N` characterization, not an averaged statement.

### 8.1 Counting `r|N`

On the refined Bado transferred range one has

\[
r\ge N^{21/50+o(1)}.
\tag{8.8}
\]

For each prime divisor `r|N`, positivity `rq<N` gives at most `N/r` possible values of `q`, even after forgetting that `q` must be prime. Also

\[
\omega(N)\le \log_2 N.
\]

Hence

\[
\#\{(r,q):r\mid N\}
\ll L\,N^{29/50+o(1)}.
\tag{8.9}
\]

### 8.2 Counting `q|N`

There are at most `O(L)` prime divisors `q|N`. Since `r<=q` and `rq<N`, necessarily `r<\sqrt N`. Therefore

\[
\#\{(r,q):q\mid N\}
\ll L\,N^{1/2}.
\tag{8.10}
\]

Combining,

\[
E_{\rm surv}(N)
\ll
L N^{29/50+o(1)}+L N^{1/2}
=o\!\left(\frac{N}{L^A}\right)
\tag{8.11}
\]

for every fixed `A`.

The same proof works on any compact transferred range `r>=N^{c}` with fixed `c>0`; the explicit `21/50` merely records the actual Bado architecture.

After removing (8.7), no positive composite terminal survivor remains. Thus the terminal sifted set equals the desired prime-complement count, up to the separately isolated value `N-rq=1`.

---

## 9. Conversion to the Bado main scale C(N) N/log^2 N

Bado's singular factor is

\[
C(N)=
\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2}
\prod_{p>2}\left(1-\frac1{(p-1)^2}\right).
\tag{9.1}
\]

The second product converges to a positive absolute constant because

\[
\sum_{p>2}\frac1{(p-1)^2}<\infty,
\]

and every factor in the first product is larger than `1`. Consequently there is an absolute `c_*>0` such that

\[
C(N)\ge c_*
\tag{9.2}
\]

for every even `N`.

Therefore any estimate `o(N/L^2)` proved above is automatically

\[
o\!\left(C(N)\frac{N}{L^2}\right).
\tag{9.3}
\]

Specifically,

\[
E_{\rm pp}(N)
+E_{uv=N}(N)
+E_{1}(N)
+E_{N-rq=1}(N)
+E_{\rm surv}(N)
=
\boxed{o\!\left(C(N)\frac{N}{L^2}\right)}.
\tag{9.4}
\]

All estimates hold for the fixed adversarial target `N`; no averaging over targets appears.

---

## 10. One-count and sign chronology

The cleanup is inserted without changing the physical sign ledger.

1. **Prime-power removal.** The distribution discrepancy has already reached an absolute error norm when (5.3) is used. Taking absolute values here destroys no sign that is later reused for a favorable main term. The proper-prime-power contribution is deleted as a positive error budget.
2. **`N-p=1`.** This is removed from the imported physical count before comparing the bad subset. It costs at most one representation and introduces no duplicate.
3. **Terminal false survivors.** The set (8.7) is deleted from the positive terminal sifted count before identifying that count with prime complements. It is not subtracted twice in the Buchstab ledger.
4. **Canonical semiprime orientation.** Genuine semiprimes still use `r<=q`, including `r=q`; a prime-square complement is counted exactly once. Proper analytic prime powers from the von-Mangoldt deweighting must not be confused with this physical square case.
5. **No spectral/kappa/root-number sign.** None crosses the theorem interface used in this cleanup. The imported distribution theorem is an absolute discrepancy estimate for bounded coefficient sequences.

Thus G854 makes no new negative main term and recycles no discarded sign.

---

## 11. Complete repaired lemma for downstream use

### Lemma G854 (fixed-target Bado cleanup)

Fix a sufficiently large even integer `N`. Consider any Bado prime-pair dyadic/frozen cell with `R,Q>=N^{c_0}`, `RQ<<N`, and either

- an ordinary modified linear-sieve modulus `m=d`, or
- an exposed-prime modulus `m=ell d` with `P^+(d)<ell`, `(ell d,N)=1`,

where the physical coefficient satisfies `|lambda_d|<=tau(d)^B` for fixed `B`, and the total modulus level is `m<=N^gamma` for some fixed `gamma<1`. Let the discrepancy be exactly (1.1).

Then:

**(i) Proper-prime-power deweighting.** After two-dimensional Abel summation, replacing `Lambda(u)Lambda(v)/(log u log v)` by `1_P(u)1_P(v)` changes the modulus-weighted discrepancy by

\[
o_A(NL^{-A})
\]

for every fixed `A`, after summing the task's fixed-polylogarithmic cell/restoration family. The exceptional equality `uv=N` is included in this statement and is bounded separately by the subcritical modulus level.

**(ii) Almost-prime endpoint.** Replacing Bado's literal `Omega(N-p)<=2` count by the same count with `N-p>=2` loses at most one representation.

**(iii) Terminal sieve.** For genuine primes `r<=q`, every positive composite `N-rq` surviving `P_N(N^{1/2})` satisfies `r|N` or `q|N`. On the Bado transferred range these exceptional pairs contribute

\[
O\bigl(LN^{29/50+o(1)}+LN^{1/2}\bigr)
=o_A(NL^{-A})
\]

for every fixed `A`. The value `N-rq=1` contributes `O(1)`.

Hence all three repairs together are

\[
\boxed{o\!\left(C(N)N/L^2\right)}.
\]

**Proof.** Parts (i), (ii), (iii) are Sections 4--9 above. `square`.

---

## 12. What this closes, and what remains open

### Closed by G854

- the false generic-kernel step in Bado Appendix A is replaced by an application-specific fixed-pair AP-discrepancy proof;
- the outer modulus weight is retained explicitly in both the congruence and expected terms;
- the exposed `ell*d` family is handled without a hidden multiplicity using the unique-largest-prime support;
- the previously dangerous equality `uv=N` is separately bounded rather than smuggled into a divisor-support estimate;
- proper prime powers are removed with a fixed power saving, hence with any required fixed logarithmic saving;
- `N-p=1` and terminal `N-rq=1` are explicitly isolated;
- every composite terminal survivor caused by omitting sieve primes dividing `N` is characterized and power-negligible;
- all cleanup errors are `o(C(N)N/log^2 N)` for the fixed target.

### Not closed here

G854 does not independently prove the full repaired Bado Proposition 4.5, including the small-`nu` Type-II endpoint hierarchy, every Heath--Brown/log-removal interface, moving-cutoff freezing, or the complete numerical bad-count integration. Those are separate Wave35 gates. In particular, the absence of `outputs/G850/RESULT.md`, `outputs/G851/RESULT.md`, and `outputs/G853/RESULT.md` at this task's source gate means G854 does not promote the full `(1+1.768)` chain on its own.

**Final verdict: PASS for the G854 cleanup lemma. Bado's global theorem remains pending end-to-end certification. Binary Goldbach remains OPEN.**
