# G772 RESULT — explicit logarithmic Vaughan–Irving audit at the exact beta=4/7 endpoint

Date: 2026-09-01  
Durable child: `goldbach-g772-260901`  
Logical session: `s_8c6415388a5c9128fc932dd0`

## Verdict

Within the **candidate G721 architecture**, the exact endpoint

\[
\boxed{\beta=4/7}
\]

is **not logarithmically critical** after the prescribed-seven-window one-count density is kept visible and Irving's source proof is replayed without a black-box `N^epsilon`.

A legal logarithmic Vaughan choice

\[
\boxed{U=V=(\log N)^{14/5}}
\]

gives the following restored endpoint ledgers:

\[
\boxed{\text{Type I}\ \ll N(\log N)^{-6/5+o(1)},}
\]

and for the only power-critical lower edge of Type II,

\[
\boxed{\text{Type II edge}\ \ll N(\log N)^{-6/5+o(1)}.}
\]

All other Type-II cells have more saving; proper giant-prime powers and the principal-centering term remain fixed-power negligible.

Therefore the source-level endpoint audit yields

\[
\boxed{
|\mathcal U^{\rm eq}_{J=7,\,\beta=4/7}(N)|
\ll N(\log N)^{-6/5+o(1)}+N^{1-c}
=o(N/\log N).
}
\tag{772.1}
\]

**Classification.** Equation (772.1) is a **candidate endpoint deletion conditional on the G721 packet/interface being sound**. G721 is still only a single-child candidate, and the new weighted source-level Irving replay in this note has not yet received an independent hostile audit. It therefore extends Route370 only at candidate level; it is not hostile-certified and does not prove Goldbach.

The important adversarial distinction is:

- if Irving's printed lemma is used as a black box with `(aQ)^epsilon`, the exact endpoint is **not** proved;
- if one replays the proof at the endpoint, retains the prescribed-J=7 sparse one-count mass, and expands the divisor/gcd losses explicitly, the endpoint has a genuine fixed negative logarithmic margin.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Inputs and exact endpoint scales

G721 was treated exactly as requested: **candidate only**, not as certified evidence. Its frozen `RESULT.md` nevertheless provides the architecture to audit, and its stored hash matches the file on disk.

Frozen/hash-checked project inputs used positively are:

- Route291: prescribed-seven-window weighted one-count mass
  \[
  W_{\mathcal R_7}\ll R(\log N)^{-7+o(1)};
  \]
- Route301: conservative complete linear restoration budget
  \[
  B_{\rm lin,eq}\le 3,
  \]
  with no additional fixed logarithmic exponent from the concrete smooth/material/frequency/gcd restoration;
- G673 / Route335: exact hard-prime principal-centered reciprocal kernel
  \[
  K_n(x)=e_n(-Nx)+\frac1{n-1},
  \]
  and the fact that root-number reassembly itself gives no free logarithmic gain.

At

\[
\beta=\frac47,
\]

put

\[
L=\log N,
\qquad
P=N^{4/7},
\qquad
H=N^{1/14},
\]

\[
R=H^2=N^{1/7},
\qquad
G=N^{5/14},
\qquad
RG=N^{1/2}.
\tag{772.2}
\]

The physical hard modulus is a prime

\[
n\asymp P,
\]

the deterministic residual is

\[
r=t_1\cdots t_7\asymp R,
\]

with one-count in seven fixed positive-power prime windows, and the unique giant-prime variable lies at scale `G`.

The G721 Type-I power exponent is

\[
\frac{3\beta}{2}+\lambda,
\qquad
\lambda=2\beta-1,
\]

hence exactly

\[
\frac{3}{2}\cdot\frac47+\frac17=1.
\tag{772.3}
\]

Thus every endpoint conclusion must come from a literal logarithmic ledger.

---

## 2. Primary sources read directly

### 2.1 Irving

Primary source:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, cached at

`outputs/G483/sources/irving-src/kloost_paper2.tex`,

SHA-256

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

The source was read at proof level, not only through the displayed lemmas. Relevant facts are:

1. fixed-numerator Type II:
   \[
   \sum_{q\sim Q}|W_{a,q}|
   \ll_\epsilon
   \left(1+\frac{a}{LMQ}\right)^{1/2}
   \left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\epsilon;
   \]
2. Type I:
   \[
   \sum_{q\sim Q}|W_{a,q}|
   \ll_\epsilon (LM+Q^{3/2}L)(aQ)^\epsilon;
   \]
3. in the proof, the `epsilon` comes from explicit divisor/gcd bookkeeping: the short incomplete-Kloosterman completion, the estimate
   \[
   \sum_{h\le H}(h,m)\le H\tau(m),
   \]
   and a crude factorisation of the numerator `a`;
4. Irving's Vaughan reduction says Type I need only be kept for the small synthetic factor `<=U`, because the overlap may be promoted to Type II.

The printed `(aQ)^epsilon` is **inadmissible as a black box at beta=4/7**: for every fixed positive `epsilon`, it dominates every fixed negative power of `log N`. G772 therefore replays the proof only on the log-critical edge instead of invoking that factor.

### 2.2 Fouvry–Shparlinski

Primary source:

É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, cached at

`outputs/G687/fs2011.txt`,

SHA-256

`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Two source-level facts are used:

1. Lemma 2.1 gives an explicit incomplete Kloosterman–Ramanujan bound with the divisor factors and the single completion factor `log(2q)` displayed rather than hidden in `q^epsilon`;
2. their Vaughan calculation in §3.3 treats a Type-II coefficient satisfying
   \[
   |\beta_m|\le \tau(m)
   \]
   and explicitly obtains, after Cauchy and
   \[
   \sum_{m\sim M}\tau(m)^2\ll M L^3,
   \]
   a worst displayed Vaughan/divisor/partial-summation loss of order `L^{5/2}` in the analogous `W_4` amplitude.

G772 does **not** import their final theorem as a black box. Their proof is used as primary-source confirmation that the exact divisor-weight losses appearing in the Vaughan pieces are fixed powers of `L`, not an unavoidable `N^epsilon`.

---

## 3. Logarithmic Vaughan parameter

Choose

\[
\boxed{U=V=L^{14/5}.}
\tag{772.4}
\]

For large `N`, this satisfies

\[
1<U=V<G^{1/3},
\]

so it is a legal Vaughan parameter.

Why a logarithmic rather than fixed-power parameter is necessary is important. If `U=N^eta` with fixed `eta>0`, the endpoint Type-I term is

\[
N^{1+\eta},
\]

and no finite prescribed-prime logarithm can repair it. Conversely, taking `U` logarithmic preserves the power exponent one and converts the synthetic-factor tradeoff into an explicit log ledger.

The exact Vaughan decomposition used in the primary sources has four standard pieces. On the original giant-prime dyadic box `p~G`:

- the very short `W_1` piece is absent from the `G` box or fixed-power negligible;
- after the standard overlap promotion, the genuine Type-I pieces have a small synthetic factor `d<=U`;
- genuine Type-II pieces have both synthetic factors `>U`.

The factor `1/log G` needed to recover the prime indicator from the `Lambda`-weighted expression is kept explicit throughout.

---

## 4. Type I at beta=4/7

### 4.1 Direct prime-hard-modulus estimate removes Irving's black-box epsilon

For a Type-I piece, group

\[
\ell=rd,
\qquad d\le U.
\]

At the endpoint,

\[
\ell\ll R U=N^{1/7}L^{14/5}<P,
\qquad
m\asymp G/d<P.
\]

Hence for every active hard prime `n~P`, both theorem-facing variables are automatically coprime to `n`.

The numerator is `a=Nh`. Since `h` has scale `H=N^{1/14}` up to the already-audited smooth material localisation and `P=N^{4/7}`, an active hard prime cannot divide `h`. If `n|N`, G673's exact identity makes the nonprincipal centered reciprocal component zero. Therefore the active Type-I family has `(a,n)=1` without Irving's numerator-factorisation loss.

Apply the explicit incomplete Kloosterman bound from Fouvry–Shparlinski Lemma 2.1 for a **prime** modulus. Its oscillatory remainder is

\[
\ll n^{1/2}\log n.
\]

Summing over hard primes `n~P` costs

\[
\#\{n\sim P:n\text{ prime}\}\ll P/\log P,
\]

so the completion logarithm cancels the hard-prime counting logarithm:

\[
\sum_{n\sim P\atop n\ {\rm prime}}
 n^{1/2}\log n
\ll P^{3/2}.
\tag{772.5}
\]

Thus the critical Type-I `Q^{3/2}L` term has **zero net fixed source logarithm** once the physical hard-prime family is retained instead of enlarged to all integers.

### 4.2 Prescribed-seven-window one-count is an l1 gain

Do not replace the sparse residual coefficient by a coefficient-blind interval of length `R`. Route291 gives the weighted one-count mass

\[
\sum_{r\in\mathcal R_7}|a_r|
\ll R L^{-7+o(1)}.
\tag{772.6}
\]

After grouping `ell=rd`, deterministic one-count gives directly

\[
\sum_\ell |A_\ell|
\le
\sum_{r\in\mathcal R_7}|a_r|
\sum_{d\le U}|c_d|.
\tag{772.7}
\]

For the worst Type-I Vaughan piece, the small-factor coefficient has total mass

\[
\sum_{d\le U}|c_d|\ll U L^{o(1)}.
\tag{772.8}
\]

The `W_3` long-variable logarithm has size `asymp log G` and is exactly cancelled by the external `1/log G` prime-projector recovery. The `W_2` logarithm is only `O(log U)=L^{o(1)}` and therefore is strictly better by an additional `L^{-1+o(1)}` after the same recovery.

Hence the worst raw endpoint Type-I scale is

\[
P^{3/2}\cdot R\cdot U\cdot L^{-7+o(1)}.
\]

Using `P^{3/2}R=N` from (772.3),

\[
\text{Type I}_{\rm raw}
\ll N\,U\,L^{-7+o(1)}.
\tag{772.9}
\]

### 4.3 Restoration

Route301's conservative linear restoration contributes at most

\[
L^3.
\]

Its certified accounting already places the concrete smooth/material/frequency/gcd restoration at zero additional fixed log exponent. Since `d<=L^{14/5}`, the extra partition needed for the Type-I small factor has only `O(log log N)=L^{o(1)}` cells.

Substituting `U=L^{14/5}` into (772.9),

\[
\boxed{
\text{Type I}_{\rm restored}
\ll
N L^{-7+14/5+3+o(1)}
=
N L^{-6/5+o(1)}.
}
\tag{772.10}
\]

This is already strictly `o(N/L)`.

---

## 5. Type II after making U logarithmic

A logarithmic `U` means one must also re-audit the lower Type-II edge; it is not legitimate to keep G721's fixed-power Type-II statement unchanged.

Let the smaller synthetic Vaughan factor be

\[
s,
\qquad U\le s\le G^{1/2},
\]

and put

\[
\ell=rs.
\]

Write

\[
s=N^\delta,
\qquad
\theta=\lambda+\delta.
\]

At `beta=4/7`, Irving's two fixed-numerator power exponents are

\[
E_1(\theta)=\beta+\frac14+\frac\theta2,
\qquad
E_2(\theta)=\frac\beta2+\frac34-\frac\theta4.
\]

Exactly,

\[
1-E_1(\theta)=\frac{\nu-\theta}{2},
\qquad
1-E_2(\theta)=\frac\delta4.
\tag{772.11}
\]

Since

\[
\lambda=1/7,
\qquad
\nu=5/14,
\qquad
\delta\le\nu/2,
\]

the first branch has a uniform fixed-power margin

\[
1-E_1\ge\frac1{56}.
\tag{772.12}
\]

Only the second branch can approach the power boundary. Its exact saving is

\[
N^{-\delta/4}=s^{-1/4}.
\tag{772.13}
\]

At the bottom `s=U=L^{14/5}`, this is

\[
\boxed{s^{-1/4}=L^{-7/10}.}
\tag{772.14}
\]

---

## 6. Removing Irving's Type-II epsilon on the edge

### 6.1 Why the printed theorem is insufficient

At (772.14), a black-box factor `(aP)^epsilon` would swamp `L^{-7/10}`. Therefore the displayed Irving lemma alone cannot certify the endpoint.

### 6.2 Weighted source replay

The source proof is replayed only in the log-critical edge region. Three structural facts make its hidden divisor factors explicit:

1. the prescribed residual is squarefree with exactly seven prime factors, so
   \[
   \tau(r)=2^7;
   \]
2. in the edge region `s<=L^B` for fixed `B`,
   \[
   \tau(rs)=L^{o(1)};
   \]
3. the Vaughan coefficient satisfies the primary-source bound
   \[
   |\beta_m|\le\tau(m),
   \]
   and the classical fixed-moment estimates used explicitly by Fouvry–Shparlinski give
   \[
   \sum_{m\sim M}\tau(m)^2\ll M L^3,
   \qquad
   \sum_{m\sim M}\tau(m^2)\ll M L^2.
   \tag{772.15}
   \]

In Irving's `W_1(l)^2` proof, the factors hidden inside `Q^epsilon` can be kept numerical on the critical second branch.

- The diagonal term uses
  \[
  \sum_{m\sim M}|\beta_m|^2\ll M L^3.
  \]
  It is smaller than the off-diagonal completion branch below.
- For the off-diagonal completion put `c=ell m_1m_2` and `b=a(m_1-m_2)`. Fouvry–Shparlinski Lemma 2.1 displays the completion cost as `tau(c)`, a gcd-divisor factor and one `log c`. Since `tau(ell)=L^{o(1)}`, the product of `|beta_{m_i}|<=tau(m_i)` with `tau(c)` is bounded by
  \[
  L^{o(1)}\tau(m_1)^2\tau(m_2)^2.
  \]
  Summing the two variables with (772.15) costs `L^{6+o(1)}` inside `W_1(ell)^2`; the single completion logarithm makes this `L^{7+o(1)}`. The gcd-divisor factor adds no further fixed exponent: writing `m_i=g a_i` with `(a_1,a_2)=1` makes the common-gcd divisor series absolutely convergent after the `M^2/g^2` pair count, while divisors coming from `ell=rs` contribute `L^{o(1)}` because `r` has exactly seven positive-power prime factors and `s` is polylogarithmic in the collar.
- Irving removes possible common factors with the fixed numerator by writing `a=uvc`, `ell=u k`, `m=v j`. On the critical second branch the theorem term scales as
  \[
  Q^{1/2}(\ell/u)^{5/4}(M/v)^{3/2},
  \]
  so summing the factorisation layers costs at most
  \[
  \sum_{u\mid a}u^{-5/4}\sum_{v\mid a}v^{-3/2}
  \le\zeta(5/4)\zeta(3/2),
  \]
  a uniform constant. Thus Irving's crude `O(a^epsilon)` factor is unnecessary on the log-critical branch. The companion branch already has the fixed `N^{-1/56}` margin and may retain a fixed source epsilon.

Taking the square root of the `L^{7+o(1)}` off-diagonal budget gives the conservative amplitude-level loss

\[
\boxed{L^{7/2+o(1)}}.
\tag{772.16}
\]

This is one full logarithm more conservative than the explicit `L^{5/2}` Vaughan/divisor loss displayed in Fouvry–Shparlinski's analogous `W_4` calculation, because G772 also keeps the full completion logarithm and the theorem-facing `tau(c)` cost. No `N^epsilon` remains in the critical second branch.

For `s` above a fixed polylogarithmic threshold, the factor `s^{-1/4}` absorbs the remaining `s^{o(1)}` divisor growth; for `s>=N^{eta_0}` with any fixed `eta_0>0`, one may return to G721's ordinary fixed-power use of Irving with a fixed source epsilon. Thus (772.16) is needed only in the genuine logarithmic collar.

### 6.3 Sparse one-count in Type II

The same deterministic one-count used in Type I remains before positivity. Replaying Irving with the outer coefficient in `l1`, instead of filling the whole `ell` interval coefficient-blindly, contributes the ratio

\[
L^{-7+o(1)}
\tag{772.17}
\]

from the prescribed residual. Vaughan's `Lambda` coefficient is normalized by the external `1/log G`, so it contributes no positive fixed log exponent; if the smaller factor carries the divisor coefficient, its edge-range first moment is only `L^{o(1)}` beyond its interval length.

Combining (772.14), (772.16), (772.17) and Route301's `L^3` restoration gives the worst lower-edge branch

\[
\boxed{
\text{Type II}_{\rm edge,restored}
\ll
N
L^{-7}
L^3
L^{7/2}
L^{-7/10+o(1)}
=
N L^{-6/5+o(1)}.
}
\tag{772.18}
\]

This is again strictly `o(N/L)`.

The other Type-II branch has the fixed `N^{-1/56}` margin from (772.12), so any finite fixed log losses are harmless.

---

## 7. Dyadic, Abel/Mellin and one-count entropy

The log-critical accounting is:

| source | fixed log exponent |
|---|---:|
| prescribed `J=7` one-count residual | `-7` |
| Route301 conservative full linear restoration | `+3` |
| Type-I small-factor mass `U=L^{14/5}` | `+14/5` |
| worst Type-I `log m` versus `1/log G` recovery | `0` |
| prime hard-modulus completion log versus prime count | `0` |
| Type-I extra partition for `d<=U` | `o(1)` |
| Type-II source divisor/completion replay | `<= +7/2+o(1)` |
| Type-II lower-edge `s^{-1/4}`, `s>=U` | `-7/10` |
| concrete smooth/material/frequency/gcd restoration beyond Route301 | `0` fixed exponent |

For Type II, one does **not** pay a full `+1` from summing every dyadic scale at the logarithmic edge. Split the synthetic-factor range into:

1. `U<=s<=L^B`: only `O(log log N)=L^{o(1)}` dyadic cells;
2. `s>L^B`: the explicit `s^{-1/4}` saving absorbs the scale entropy after `B` is chosen fixed and large;
3. fixed-power `s>=N^{eta_0}`: G721's original fixed-power argument applies.

The already-certified Route301 implementation uses two-dimensional Abel/Stieltjes restoration for the global arithmetic scales and assigns no extra fixed exponent to the smooth/Mellin/material/frequency/gcd localizers. G772 therefore does not silently add a new `L^C` for those operations.

---

## 8. Centering, proper prime powers, and exceptional hard primes

### 8.1 Principal centering

The exact kernel is

\[
K_n(x)=e_n(-Nx)+\frac1{n-1}.
\]

The `1/(n-1)` term loses a full hard-modulus factor and remains at most

\[
N^{1/2}L^{O(1)},
\]

so it is fixed-power negligible relative to `N/L` at the endpoint. No root-number sign is reused after this separation.

### 8.2 Proper powers from Lambda

The giant-prime `Lambda/log` replacement introduces proper prime powers. G721's exact power exponent is

\[
\beta+\lambda+\frac\nu2.
\]

At `beta=4/7`,

\[
\boxed{
\frac47+\frac17+\frac{5}{28}=\frac{25}{28}<1.
}
\tag{772.19}
\]

Thus these are fixed-power negligible.

### 8.3 Hard primes dividing the target

If a hard prime `n~P` divides `N`, G673's exact Gauss/root-number identity makes the nonprincipal reciprocal component zero. Since `n>P^{0}` is much larger than `h`, an active `n` cannot divide `h`. These exceptional primes therefore create no hidden endpoint logarithm.

---

## 9. Final endpoint ledger

With the balanced choice `U=L^{14/5}`:

### Type I

\[
-7_{\rm residual}
+3_{\rm restoration}
+\frac{14}{5}_{U}
=
-\frac65.
\tag{772.20}
\]

### Type II lower edge

\[
-7_{\rm residual}
+3_{\rm restoration}
+\frac72_{\rm explicit\ source}
-\frac7{10}_{U^{-1/4}}
=
-\frac65.
\tag{772.21}
\]

Both are below `-1`. Consequently

\[
|\mathcal U^{\rm eq}_{J=7,\beta=4/7}(N)|
\ll
N L^{-6/5+o(1)}
+N^{1-c}L^{O(1)},
\]

which proves the candidate endpoint estimate (772.1) inside the G721 architecture.

`outputs/G772/CHECKER.py` verifies all rational power identities and the two final log exponents; `CHECKER.txt` ends with

`ALL_G772_LEDGER_CHECKS_PASSED`.

---

## 10. Effect on Route370

G721's candidate survivor was

\[
4/7\le\beta<7/12.
\]

G772 removes the **single exact boundary line** `beta=4/7` at candidate level. The surviving open interval for this architecture is therefore

\[
\boxed{
4/7<\beta<7/12.
}
\tag{772.22}
\]

No extension to any fixed `beta>4/7` follows from logarithms, because G721's Type-I excess there is

\[
N^{(7\beta-4)/2},
\]

a genuine positive power.

The natural next attack remains exactly the one assigned to the stronger-Type-I / second-decomposition successors: improve the Type-I power exponent, not merely its logarithms.

---

## 11. Claim-status ledger

| Item | G772 status |
|---|---|
| G721 full component theorem below `4/7` | **candidate input only** |
| Route291 `J=7` prescribed-window one-count `R L^{-7+o(1)}` | **hostile-certified input** |
| Route301 `B_lin,eq<=3` and zero extra fixed smooth/gcd exponent | **hostile-certified input** |
| G673 exact centered reciprocal kernel | **frozen exact/project input** |
| Irving Type-I/II proof structure | **primary literature, read directly** |
| Fouvry–Shparlinski explicit incomplete-Kloosterman/Vaughan log bookkeeping | **primary literature, read directly** |
| black-box Irving `(aQ)^epsilon` proves endpoint | **NO** |
| `U=V=L^{14/5}` is Vaughan-admissible | **proved** |
| exact Type-I power endpoint `P^{3/2}R=N` | **proved** |
| Type-I restored log exponent `-6/5` | **proved ledger within G721 packet** |
| Type-II first branch fixed-power margin `1/56` | **proved** |
| Type-II lower-edge gain `U^{-1/4}=L^{-7/10}` | **proved** |
| explicit edge Irving/Vaughan divisor-completion budget `<=L^{7/2+o(1)}` | **new proof-level lemma; requires independent hostile audit** |
| Type-II restored edge log exponent `-6/5` | **proved from preceding ledger** |
| exact `beta=4/7` prescribed-J=7 deletion | **candidate breakthrough / conditional on G721 architecture** |
| `4/7<beta<7/12` | **OPEN** |
| unrestricted `Omega(r)=7` | **NOT covered** |
| whole U1 equality | **OPEN** |
| Goldbach conjecture | **OPEN** |

---

## 12. Primary/frozen provenance

Hash-validated files used in this audit:

- `outputs/G721/RESULT.md` — `921b216b9b0b68bca7a15799c535db3a338041b9f7cdac729deb9d73d75d80f4`;
- Irving primary source `outputs/G483/sources/irving-src/kloost_paper2.tex` — `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`;
- Fouvry–Shparlinski primary text `outputs/G687/fs2011.txt` — `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`;
- Route291 — `d6eba859159655b9aef5df38c9c175a18a751f3367aa1fc9422dc906f17a18e2`;
- Route301 — `a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38`;
- G673 `RESULT.md` — `d6d3512db4b8eee38a91c421b6ba19d92fbe327687a1edaf0e4a7bfefaac376e`.

No withdrawn/corrected theorem is used positively. No target average is introduced. No Lean/lake command was used. No push was performed. All G772 writes are under `outputs/G772/`.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
