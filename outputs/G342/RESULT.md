# G342 RESULT — exact gcd/parity cleanup, then a sharp matched-reflection no-go

**Classification:** `proved_lemma + partial_positive_reduction + theorem_interface_negative`.

**Goldbach status:** OPEN.

For the hardest Route137 atom
\[
T_\ell(N)=
\sum_u \mu(u)\mu(u+\ell)
1_{P^-(u(u+\ell))>R}
\Lambda(N-u)\Lambda(N-u-\ell),
\qquad
R=\exp((\log\log(3N))^3),
\tag{1}
\]
with fixed adversarial even `N` and `0<ell<H<R`, the hostile audit finds real exact structure but **no published theorem interface that supplies the Route131 saving**.

I did not read the prohibited independent duplicate `G341 RESULT/TRACE`.

---

## 1. Exact positive reductions

### 1.1 Every odd shift vanishes

For `R>2`, a positive `R`-rough integer is odd. Hence if both `u` and `u+ell` are `R`-rough, their difference is even. Therefore
\[
\boxed{T_\ell(N)=0\qquad(\ell\text{ odd}).}
\tag{2}
\]
The hard average may be restricted exactly to even `ell`. This is a constant-factor reduction, not the required logarithmic saving.

### 1.2 Roughness forces full coprimality with the short shift

Because any common prime divisor of `u` and `u+ell` divides `ell`, while every prime divisor of either rough number exceeds `R>ell`,
\[
\boxed{(u,u+\ell)=(u,\ell)=(u+\ell,\ell)=1.}
\tag{3}
\]
On the live squarefree support,
\[
\mu(u)\mu(u+\ell)=\mu(u(u+\ell)).
\tag{4}
\]

For every prime `p<=R`, the allowed residue `u mod p` excludes exactly
\[
\{0,-\ell\}\pmod p,
\]
so the number of forbidden classes is
\[
\boxed{
\nu_p(\ell)=
\begin{cases}
1,&p\mid\ell,\\
2,&p\nmid\ell.
\end{cases}}
\tag{5}
\]
Thus the exact local sieve product is
\[
V_R(\ell)=
\frac12\prod_{3\le p\le R}\left(1-\frac2p\right)
\prod_{\substack{3\le p\mid\ell\\p\le R}}
\frac{p-1}{p-2}.
\tag{6}
\]
Its generic dimension-two scale is `(log R)^-2=(loglog N)^-6`, only an iterated-log saving. Positive sieve sparsity therefore cannot reach a fixed negative power of `log N`, and taking absolute values would discard the Möbius signs needed to cross the parity barrier.

### 1.3 The prime-side gcd defect is an explicit negligible prime-power packet

Roughness does **not** literally imply `(N-u,ell)=1`. A live counterexample is
\[
R=7,\quad \ell=6,\quad u=11,\quad N=20,
\]
for which `u=11,u+ell=17` are rough but
\[
N-u=9,\quad N-u-\ell=3,\quad (9,6)=(3,6)=3,
\]
and both von Mangoldt weights are nonzero.

However this is the only kind of defect. Put `n=N-u`. If
\[
\Lambda(n)\Lambda(n-\ell)\ne0,\qquad(n,\ell)>1,
\]
then for some prime `q|ell`
\[
n=q^a,\qquad n-\ell=q^b
\]
with the same prime `q`, and necessarily
\[
\boxed{b=v_q(\ell),\qquad q^{a-b}=1+\ell/q^b.}
\tag{7}
\]
Hence there is at most one such `n` for each prime `q|ell`, so at most `omega(ell)` nonreduced terms. Their contribution obeys
\[
|E_\ell(N)|\ll \omega(\ell)(\log N)^2,
\tag{8}
\]
and for polylogarithmic `H`
\[
\sum_{\ell\le H}|E_\ell(N)|
\ll H(\log N)^2\log\log(2H)
=o\!\left(\frac{NH}{(\log N)^A}\right)
\tag{9}
\]
for every fixed `A` after adjusting the comparison by the factor `N`.

Therefore, up to an explicitly negligible packet, one may impose in addition
\[
\boxed{(N-u,\ell)=(N-u-\ell,\ell)=1.}
\tag{10}
\]

---

## 2. What survives after all gcd cleanup

Define
\[
a_R(n)=\mu(n)1_{P^-(n)>R},
\qquad
F_N(n)=a_R(n)\Lambda(N-n).
\tag{11}
\]
Then
\[
\boxed{T_\ell(N)=\sum_u F_N(u)F_N(u+\ell).}
\tag{12}
\]
So the residual is exactly the short-shift autocorrelation of the reflected fixed-target sequence `F_N`.

The four affine forms are
\[
u,\quad u+\ell,\quad N-u,\quad N-u-\ell,
\tag{13}
\]
with exact relations
\[
\boxed{u+(N-u)=N,\qquad (u+\ell)+(N-u-\ell)=N.}
\tag{14}
\]
Their slopes are `+1,+1,-1,-1`; no affine reparametrization turns them into a family of same-slope translates. The obstruction is therefore no longer a gcd issue: it is the **matched reflected fixed-`N` geometry**.

---

## 3. Published theorem interfaces: all fail for a precise reason

### MRT averaged prime pairs

Matomäki--Radziwiłł--Tao Theorem 1.3(i) controls
\[
\sum\Lambda(n)\Lambda(n+h)
\]
for almost all shifts only when
\[
H\ge X^{8/33+\varepsilon}.
\]
G342 has `H<R=N^{o(1)}` and in Route131 `H=(log N)^K`. The theorem also has no arbitrary simultaneously moving rough-Möbius coefficient. **No match.**

Their Theorem 1.3(iv) gives a Goldbach asymptotic only for almost all target integers `N` in an interval. G342 requires one fixed adversarial `N`. **Wrong averaging variable.**

### MRT averaged Chowla

MRT Theorem 1.1 averages Möbius/Liouville shifts, but has no reflected `Lambda Lambda` partner. For `H=(log N)^K` its displayed saving is only of iterated-log size, not the fixed `log N` power required by Route131. **No match.**

### Lichtman 2020

Lichtman's higher Hardy--Littlewood--Chowla theorem averages Möbius shifts while the prime tuple is fixed. The technical theorem with arbitrary-log Fourier saving permits a fixed auxiliary `G(n)`, but in G342 the natural partner
\[
a_R(u)\Lambda(N-u)\Lambda(N-u-\ell)
\]
depends on the same averaged `ell`, so it is not a legal fixed `G`.

There is also an exact support mismatch. For `H=(log X)^K`, Lichtman's first typical-factor interval ends at
\[
Q_1=(\log X)^{K-4A},
\]
whereas
\[
R=(\log X)^{(\log\log X)^2}>Q_1
\]
eventually. Thus the `R`-rough G342 support lies entirely in the theorem's **atypical complement**, not in the part receiving arbitrary-log Fourier cancellation. **No match.**

### Lichtman--Teräväinen 2022, Theorem 1.2

This is the closest published polylogarithmic theorem. With two von Mangoldt factors it allows
\[
H\ge(\log X)^{2+\varepsilon},
\]
so the shift-length threshold itself can fit Route131.

But its exact correlation has the form
\[
\prod_i\mu(n+h_i)\prod_j\Lambda(n+a_j),
\]
where only one Möbius shift is averaged and all other Möbius and prime shifts are **fixed distinct positive integers**. G342 fails this interface because:

1. the same `ell` moves both the Möbius pair and the prime pair;
2. the two prime factors are reflected `Lambda(N-u)` and `Lambda(N-u-ell)`, not same-slope translates;
3. no uniformity is stated for a growing intercept of size `N` replacing a fixed shift;
4. even gifting away the geometry, the theorem gives total saving
   \[
   \frac{\log\log H}{\log H},
   \]
   which for polylogarithmic `H` is only iterated-log strength, far weaker than `1/(log N)^{2+eta}`.

**No match.**

### Lichtman--Teräväinen generic Fourier proposition

Their general correlation proposition formally applies to an autocorrelation `sum f(n+h)g(n)` if one factor satisfies a short-interval Fourier `H_2` hypothesis. Taking `f=g=F_N` makes its algebra exactly (12), but the required `H_2` estimate is a short-interval Fourier-energy bound for
\[
F_N(n)=a_R(n)\Lambda(N-n).
\]
Expanding that energy reconstructs the same matched correlations, as in Route134. Thus this is a **circular reformulation**, not a new input.

---

## 4. Sharp no-go certificate

After the exact parity, rough-side gcd and negligible prime-power reductions, the surviving target is
\[
\sum_{\substack{1\le\ell<H\\2\mid\ell}}
\left|
\sum_u a_R(u)a_R(u+\ell)
\Lambda(N-u)\Lambda(N-u-\ell)
\right|,
\tag{15}
\]
with the **same** short shift moving both sides and `N` fixed adversarially.

No audited current average-Chowla/prime-pair theorem gives the Route131 scale
\[
\boxed{
\ll \frac{NH}{(\log N)^{2+\eta}}
}
\tag{16}
\]
for any fixed `eta>0` in this geometry.

A genuinely sufficient new theorem would have to control (15) directly (or an equivalent signed formulation), uniformly for every admissible even `N`, with `H=(log N)^K<R`, preserving the two rough Möbius signs and averaging the matched shift **inside** the theorem. It may not replace fixed `N` by an almost-all-`N` statement.

Thus G342 gives a **sharp theorem-interface no-go**, together with nontrivial exact simplifications of the residual atom.

---

## 5. Verification/provenance

Primary sources independently checked:

- MRT averaged Hardy--Littlewood source, Theorem 1.3: SHA-256 `7EFBBBD39225B962AD0168682EFC71023C346E12F05445BF17648B39BFA8229B`.
- MRT averaged Chowla source, Theorem 1.1: SHA-256 `B2149E24446E3DC653BB646B25D44E2C7C955FD8B3BA1A9B720FA9166CA95C6E`.
- Lichtman shifted-primes/HLC source: SHA-256 `034E3F3A69D4A0F9C15F8746C13992C9AA55AB5EA379680ED892573E778CB526`.
- Lichtman--Teräväinen HLC-on-average source, published Theorem 1.2: SHA-256 `923DE10F3BF55D463A0E5F99FDC561E93557F20FA2E7A84A1ECF6954D017EECE`.

`outputs/G342/checker.py` finite-checks the elementary reductions. It verified 1223 live rough tuples for parity/coprimality, 87 finite nonreduced prime-power terms, the explicit `(R,ell,u,N)=(7,6,11,20)` counterexample, the local residue formula, and the autocorrelation identity.

Final claim statuses:

- odd `ell` atom vanishes: **PROVED**;
- rough-side gcd structure: **PROVED**;
- local sieve residue count: **PROVED**;
- prime-side nonreduced layer `<=omega(ell)`: **PROVED / finite-checked**;
- prime-side coprimality without removing prime powers: **FALSE**;
- known average-Chowla/prime-pair theorem closes the residual: **NO**;
- fixed-target Goldbach closure: **NO / OPEN**.
