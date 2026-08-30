# G346 — Wave3 hostile integrator: exact post-zero-mode phase diagram

Date: 2026-08-30
Status: **proved integrator from hostile-certified and exact-proved parent inputs / exact negative live-map certificate. Goldbach OPEN.**

## Verdict

After the hostile-certified Route125 zero-mode deletion, the phase diagram changes in one important positive way but still does not close the master problem.

The exact live map is:

1. **H5 / Route125 log-lift reciprocal family.** Route125 off-zero plus Route128 zero mode now gives a complete transformed smooth-box theorem throughout the strict Bettin--Chandee region. The first live wall is therefore the **nonzero-frequency BC boundary/exterior**, not a zero mode. At `A=N^alpha`, `M=N^beta`, `alpha>=1/2`, the first wall is
   \[
   14\min(\alpha,\beta)+19\max(\alpha,\beta)=17,
   \]
   with first root cell
   \[
   \boxed{(\alpha,\beta)=\left(\frac12,\frac{10}{19}\right).}
   \]

2. **H4 / derivative Type-II.** Route127 removes the complete actual-modulus BV range
   \[
   d/(d,q)\le \sqrt{N/q}L^{-B},
   \]
   and the derivative has no `q=1` atom. But every live derivative `q` is `N^{o(1)}`, so the gcd gain is only subpower/logarithmic in exponent space. The first robust survivor is the coprime `(d,q)=1` square-root Type-II sector. The exact missing derivative target remains
   \[
   \boxed{\mathcal T_\partial(N)=o(N).}
   \]

3. **H3 / matched moving shift.** Route137 genuinely truncates the common selector gcd to
   \[
   g\le L^{O(1)}
   \]
   with arbitrary-log loss, but Route134 shows that generic signed differencing is exactly short-interval energy of the original fixed-`N` prime-selector sequence. The first surviving atom is `g=a=b=1`, namely a same-shift rough-Chowla/prime-pair correlation. No current certified theorem controls it at the required fixed-target scale.

4. **Ordinary giant-boundary sector.** Route115's Baker exterior is unchanged:
   \[
   \boxed{
   \frac{17}{33}<S\le T<\frac9{17},\qquad
   T+\frac{11}{12}S\ge1.
   }
   \]
   Its first diagonal wall is `S=T=12/23`; the top diagonal has exact exponent excess `1/68`.

There is exactly one new certified overlap that covers a new region:

\[
\boxed{\text{Route125 off-zero} + \text{Route128 zero mode}
\Longrightarrow \text{Route135 complete strict-BC smooth boxes}.}
\]

No certified switching between H5, H4, H3, and the ordinary Baker exterior closes an additional region. Route124 is not counted, and withdrawn Dong--Robles--Zeindler v1 is unusable.

---

## 1. Inputs and status gate

Certified inputs used as theorem-level facts:

- Route115 — hostile-certified ordinary Baker deletion, including its zero mode;
- Route117 — hostile-corrected endpoint deletion, used only to prevent endpoint double counting;
- Route118 — hostile-certified selector compression/high-q tail/actual-modulus Type-I collar;
- Route121 — hostile-certified selector support and localization atom guardrail;
- Route125 — **off-zero hostile-certified** by independent G273/G301 derivations;
- Route127 — derivative actual-modulus Type-I deletion hostile-certified by G295/G327/G328;
- Route128 — Route125 zero-mode deletion hostile-certified by G302/G323/G324/G325/G326;
- Route131/134 — matched-shift exact reduction and exact short-interval-energy guardrail;
- Route135 — hostile-certified complete strict-BC lifted smooth-box theorem;
- Route137 — proved structural common-gcd truncation.

Route136 was read only as the current parent checklist; all numerical boundaries below were recomputed.

Route124 contributes **no credit** here: its endpoint polygon lies inside the already certified Route117 endpoint deletion at fixed-power scale.

Route132 is a source guardrail: the current arXiv record for Dong--Robles--Zeindler `arXiv:2601.00292` is withdrawn and says a missed factor `L^2` changes `L^5` to `L^7`, so the advertised improvement no longer follows. No DRZ exponent is used.

Fixed even `N` remains adversarial throughout.

---

## 2. H5 after zero-mode deletion: exact complete region

A Route125 lifted smooth box is
\[
\mathcal S_{A,B,M,F}(N)
=-\sum_{ab+mf=N}\mu(a)(\mu*\mu)(m)
\frac{\log b\,\log f}{\log(mf)}W,
\tag{346.1}
\]
with central/macroscopic additive shares and
\[
A\ge N^{1/2}L^{-B_0}.
\]
Write
\[
A=N^\alpha,\qquad M=N^\beta.
\]

The hostile-certified nonzero-frequency exponents are
\[
E_1
=\frac7{10}(\alpha+\beta)
+\frac14\max(\alpha,\beta)+\frac3{20},
\tag{346.2}
\]
\[
E_2
=\frac78(\alpha+\beta)
+\frac18\max(\alpha,\beta).
\tag{346.3}
\]

Route128 now gives
\[
Z^{(0)}(N)\ll_J NL^{-J}
\tag{346.4}
\]
for every fixed `J` in the same central/macroscopic smooth-box geometry. Therefore the zero frequency is **not live**.

For `alpha+beta<1-delta`, the material nonzero frequencies are rapidly negligible by smooth Poisson decay, so those fixed-margin lifted boxes are also complete once (346.4) is included.

For the central region `alpha+beta>=1`, put
\[
m=\min(\alpha,\beta),\qquad M_0=\max(\alpha,\beta).
\]
Then exactly
\[
E_1-1=\frac{14m+19M_0-17}{20},
\tag{346.5}
\]
\[
E_2-1=\frac{7m+8M_0-8}{8}.
\tag{346.6}
\]
In this central domain, `E_1<1` implies `E_2<1`. Hence the complete certified central region is
\[
\boxed{14m+19M_0<17}
\tag{346.7}
\]
with fixed positive margin.

### Exact first H5 frontier

The boundary
\[
14m+19M_0=17
\tag{346.8}
\]
has the following first points in the inherited half-plane `alpha>=1/2`:

\[
\boxed{
\left(\frac12,\frac{10}{19}\right),
\quad
\left(\frac{17}{33},\frac{17}{33}\right),
\quad
\left(\frac35,\frac25\right).
}
\tag{346.9}
\]

At the square-root cell,
\[
E_1\left(\frac12,\frac12\right)=\frac{39}{40},
\tag{346.10}
\]
so
\[
\boxed{A\asymp M\asymp N^{1/2}}
\]
is now a **fully deleted transformed box**, not merely an off-zero success.

At `alpha=1/2`, complete H5 coverage reaches
\[
\boxed{\beta<\frac{10}{19}}
\tag{346.11}
\]
with fixed margin.

---

## 3. H5 exterior: exact theorem deficits, including the second BC term

The first BC term is the only exponent-fatal term immediately beyond (346.8), but the second term also crosses the target deeper in the exterior.

The second boundary is
\[
\boxed{7m+8M_0=8.}
\tag{346.12}
\]
At `alpha=1/2`, this occurs at
\[
\boxed{\beta=\frac9{16}}.
\tag{346.13}
\]
Therefore the root ray has the exact three regimes
\[
\begin{array}{c|c}
\beta<10/19 & \text{complete Route135 box}\\
10/19\le\beta<9/16 & E_1\ge1,\ E_2<1\\
\beta\ge9/16 & E_1\ge1,\ E_2\ge1.
\end{array}
\tag{346.14}
\]

For a fixed exterior cell define the two exact exponent deficits
\[
\Delta_1(\alpha,\beta)
:=\max\!\left(0,\frac{14m+19M_0-17}{20}\right),
\tag{346.15}
\]
\[
\Delta_2(\alpha,\beta)
:=\max\!\left(0,\frac{7m+8M_0-8}{8}\right).
\tag{346.16}
\]
Because the Bettin--Chandee estimate is a sum of two terms, every term with `Delta_j>0` must be repaired or replaced. Continuing the same exponent architecture, term `j` needs a relative gain stronger than
\[
\boxed{N^{-\Delta_j}}
\tag{346.17}
\]
with some margin to yield a fixed power saving after all `N^{o(1)}` gcd/dyadic/frequency restoration.

On `Delta_j=0` there is no fixed-power deficit; the exact endpoint need is simply a bound at the theorem-facing scale
\[
\boxed{o(N/\log N).}
\tag{346.18}
\]
Thus an endpoint estimate `O(NL^{-1-eta})` would suffice without any new fixed-power exponent.

### Dominant-term switching is not coverage

The two BC exponents are equal exactly when
\[
\boxed{7m+2M_0=6.}
\tag{346.19}
\]
This switch lies far inside the already-unsolved exterior. It starts on the diagonal at
\[
(\alpha,\beta)=\left(\frac23,\frac23\right),
\qquad E_1=E_2=\frac54,
\tag{346.20}
\]
and reaches `(m,M_0)=(4/7,1)`.

So (346.19) is useful for deciding which term is numerically worse, but it does **not** cover any new box. Moreover, once both (346.15) and (346.16) are positive, improving only the larger term is insufficient: the other term must also be brought below the target.

---

## 4. H4 derivative Type-II: exact live structural gap

Route127 studies
\[
\mathcal B_1(N)
=\sum_{q<N}c_R(q)(\log q)
\sum_{dk+qm=N}\mu(d)\mu(m)\log k.
\tag{346.21}
\]
Because
\[
\log1=0,
\qquad c_R(q)=0\quad(2\le q\le R),
\]
every live derivative slope satisfies
\[
q>R.
\tag{346.22}
\]
After the derivative high-q tail deletion,
\[
q\le Q_\partial=N^{o(1)}.
\tag{346.23}
\]

For fixed `(q,d)`, with
\[
g=(d,q),\qquad a=d/g,
\]
the actual Möbius progression modulus is
\[
a=d/(d,q).
\]
The all-residue maximal Möbius BV theorem deletes
\[
\boxed{
\frac{d}{(d,q)}\le\sqrt{N/q}\,L^{-B}.
}
\tag{346.24}
\]

Thus the exact survivor is
\[
\boxed{
\mathcal T_\partial(N)
=
\sum_{R<q\le Q_\partial}c_R(q)\log q
\sum_{\substack{dk+qm=N\\d/(d,q)>\sqrt{N/q}L^{-B}}}
\mu(d)\mu(m)\log k.
}
\tag{346.25}
\]

### Why this is not a new fixed-power box

Let `d=N^delta`. Since
\[
(d,q)\le q=N^{o(1)},
\]
we have
\[
\log_N\!\left(\frac{d}{(d,q)}\right)=\delta+o(1).
\tag{346.26}
\]
Therefore Route127's gcd-sensitive gain is real but subpower: at fixed-power resolution the first survivor is still
\[
\boxed{\delta=\frac12}
\tag{346.27}
\]
from above.

The extremal layer `(d,q)=q` can reach approximately
\[
d\le \sqrt{Nq}
\]
up to logarithms, but this is only an `N^{o(1)}` enlargement and is populated only when the solvability condition permits it (in particular the extremal `g=q` layer requires `q|N`). It cannot be painted as a positive-width exponent-sector deletion.

### First derivative atom / minimum missing theorem

The first robust survivor is the coprime sector
\[
\boxed{(d,q)=1}
\tag{346.28}
\]
with `d` just above the square-root actual-modulus collar. A diagnostic `k=2` slice for a live q is
\[
 c_R(q)(\log q)(\log2)
\sum_{\substack{d>\sqrt{N/q}L^{-B}\\(d,q)=1\\2d\equiv N\,(q)}}
\mu(d)\mu\!\left(\frac{N-2d}{q}\right),
\tag{346.29}
\]
with the inherited positivity/support conditions.

Unlike Route121's q=1 atom, there is no single universal q atom here. The derivative must be attacked as the one exact signed q-aggregate.

For the first-order derivative architecture, the exact missing target is
\[
\boxed{\mathcal T_\partial(N)=o(N).}
\tag{346.30}
\]
A bound `O(NL^{-eta})` for some fixed `eta>0` on the full signed survivor would suffice. Ordinary q/k localization is not a substitute for such an aggregate theorem.

---

## 5. H3 matched family after `g<=polylog` truncation

The matched autocorrelation is
\[
C_h(N)
=\sum_y\nu_R(y)\nu_R(y+h)
\Lambda(N-y)\Lambda(N-y-h).
\tag{346.31}
\]
Route134 identifies this exactly as the ordinary autocorrelation of
\[
f_N(n)=\Lambda(n)\nu_R(N-n)
\]
and proves the Fejer identity
\[
\sum_{|h|<H}\left(1-\frac{|h|}{H}\right)C_h(N)
=\frac1H\sum_x
\left|\sum_{x<n\le x+H}f_N(n)\right|^2.
\tag{346.32}
\]
Hence generic signed differencing is not an independent arithmetic average.

Route137 opens the selector only after `h` exists. With
\[
s=ga,\qquad t=gb,\qquad h=g\ell,
\]
one has exactly
\[
g\mid h,
\qquad bv-au=\ell,
\tag{346.33}
\]
with the squarefree/pairwise-coprime restrictions stated in Route137.

For
\[
H=L^K,\qquad G=L^{A+3},
\]
Route137 proves
\[
\boxed{
\sum_{1\le h<H}|C_h^{g>G}(N)|
\ll_A \frac{NH}{L^A}.
}
\tag{346.34}
\]
Thus the live family may be restricted to
\[
\boxed{g\le L^{A+3}.}
\tag{346.35}
\]

The exact recombined remainder is
\[
C_h^{\le G}(N)
=
\sum_{\substack{g\mid h\\g\le G}}
\sum_{ga,gb\le R}^{*}
\mu(a)\mu(b)
T_{g,a,b,h/g}(N).
\tag{346.36}
\]
The signs in the `a,b` family are part of the object; they must not be discarded by cellwise absolute values before a theorem permits it.

### First matched atom

At
\[
\boxed{g=a=b=1}
\tag{346.37}
\]
one obtains
\[
\boxed{
\sum_u\mu(u)\mu(u+\ell)
1_{P^-(u(u+\ell))>R}
\Lambda(N-u)\Lambda(N-u-\ell).
}
\tag{346.38}
\]
The same shift `ell` moves both the rough-Möbius pair and the prime pair while `N` stays fixed.

This is not controlled by a theorem that averages only prime shifts, only Möbius shifts, or the Goldbach target.

### Minimum missing theorem in the current H3 architecture

For some fixed `delta>0` and suitable polylogarithmic `H=L^K`, Route131's existing van-der-Corput closure would follow from
\[
\boxed{
\sum_{1\le h<H}|C_h^{\le G}(N)|
\ll
\frac{NH}{L^{2+2\delta}}
}
\tag{346.39}
\]
uniformly for every sufficiently large fixed even `N`, after choosing the exponent in (346.34) larger than `2+2delta`.

The Fejer alternative (346.32) is exactly a short-interval `L^2` energy theorem for `f_N`; it is a legitimate target but not an automatic simplification.

All of `g,a,b,h` are `N^{o(1)}` in this architecture, so H3 has no positive-width fixed-power exponent region. Route137's gain is structural, not a power-polygon deletion.

---

## 6. Ordinary Baker exterior remains unchanged

Let
\[
S=\min(t_1,t_2),\qquad T=\max(t_1,t_2).
\]
Route115 completely deletes, including the zero mode,
\[
\frac{17}{33}<S\le T<\frac9{17},
\qquad
T+\frac{11}{12}S<1.
\tag{346.40}
\]
Therefore the live ordinary exterior is exactly
\[
\boxed{
\frac{17}{33}<S\le T<\frac9{17},
\qquad
T+\frac{11}{12}S\ge1.
}
\tag{346.41}
\]

The first frontier points are
\[
\boxed{S=T=\frac{12}{23}}
\tag{346.42}
\]
on the diagonal and, on the lower corridor closure,
\[
\boxed{(S,T)=\left(\frac{17}{33},\frac{19}{36}\right).}
\tag{346.43}
\]
At the top diagonal
\[
S=T=\frac9{17},
\]
the binding Baker exponent is
\[
T+\frac{11}{12}S=\frac{69}{68},
\tag{346.44}
\]
so the exact power excess is
\[
\boxed{\frac1{68}.}
\tag{346.45}
\]

For a fixed exterior cell define
\[
\Delta_B(S,T)
=T+\frac{11}{12}S-1.
\tag{346.46}
\]
Within the Route115 corridor Baker's second term is binding. Continuing that architecture, the nonzero family needs a relative gain stronger than
\[
\boxed{N^{-\Delta_B}}
\tag{346.47}
\]
with margin whenever `Delta_B>0`. On the boundary `Delta_B=0`, an `o(N/L)` endpoint estimate suffices.

The Route115 zero mode is already `o(N/L)` and is not reopened by G346.

---

## 7. Overlap and switching ledger

### Genuine new coverage

The only certified combination in this wave that genuinely turns formerly incomplete transformed boxes into complete ones is
\[
\boxed{
\text{Route125 nonzero theorem}
+\text{Route128 zero-mode theorem}
=\text{Route135 complete strict-BC theorem}.}
\tag{346.48}
\]
This covers the square-root lifted box and the whole fixed-margin region (346.7), plus the rapid-decay fixed-margin side `alpha+beta<1` in the same smooth-box geometry.

### Things that must not be double-counted

- **Route127 does not fill H5 exterior.** It is a derivative theorem interface; its `q=N^{o(1)}` gcd wedge is not an H5 fixed-power cell deletion.
- **Route137 does not fill H5 or H4.** It is a structural refinement after matched differencing.
- **BC E1/E2 switching does not fill a cell.** It changes the dominant failed term only.
- **Route124 is excluded.** Its literal endpoint polygon is already covered by Route117 endpoint removal at fixed-power scale.
- **DRZ v1 is excluded.** The current arXiv submission is withdrawn and its advertised improvement is invalid.
- **No target averaging.** None of the listed routes may replace the prescribed even `N` by an almost-all-`N` conclusion.

Thus no presently certified route switch bridges the first H5 wall `(1/2,10/19)`, the derivative coprime Type-II survivor, the matched `g=a=b=1` atom, or the ordinary Baker frontier.

---

## 8. Primary-source theorem ledger

### 8.1 Bettin--Chandee — H5

Sandro Bettin and Vorrapan Chandee, *Trilinear forms with Kloosterman fractions*, primary arXiv source 1502.00769, **Theorem 1**, preprint p.2 (source lines 200--206). Primary archive SHA-256:

`2755e3fdbf4f5e12e5ec1763fb3fcfff2bfc5d5874657e8a105fce8bc49cbb22`.

The theorem treats
\[
\sum_{\substack{a\sim A,m\sim M,n\sim N\\(m,n)=1}}
\alpha_m\beta_n\nu_a
 e\!\left(\vartheta\frac{a\bar m}{n}\right),
\]
where all three coefficient sequences are arbitrary complex dyadic coefficients and `vartheta != 0`, with the `L^2`-norm estimate recorded in Route125.

Averaging variables: the three trilinear dyadic variables.  
Coprimality: `(m,n)=1`.  
Fixed target: not averaged; Route125's Poisson transformation retains the fixed target in the phase numerator before theorem application.  
Family restoration: G273/G301 certify the gcd coefficient `(mu*mu)(g m_0)` must remain intact; all gcd/dyadic/amplitude families cost only the stated `N^{o(1)}` factors.

### 8.2 Murty--Vatwani / Siebert--Wolke — H4 and zero-mode infrastructure

Murty--Vatwani, *A remark on a conjecture of Chowla*, J. Ramanujan Math. Soc. 33 (2018), **Proposition 3**, printed p.115, citing Siebert--Wolke Corollary 1. Primary extracted SHA-256:

`3fcda2c3e936d66ae4280565d9fc0783b6a41a21f2a721dfc15c872fe28acf61`.

For each fixed `A>0` there is `B=B(A)` such that
\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y\atop n\equiv a\,(q)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\tag{346.49}
\]

Residues: all residue classes, including nonprimitive.  
Endpoint: maximal in `y`.  
Averaging variable: modulus `q`.  
Fixed target: enters only by choosing a residue, so the all-residue maximum is uniform enough for the fixed adversarial `N`.  
Route127 family ledger: actual modulus `d/(d,q)`, gcd multiplicity paid through the selector `tau(q)` reciprocal bounds, high-q derivative tail pays one extra `log q` and remains arbitrary-log negligible.

### 8.3 Baker — ordinary exterior

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), **Theorem 2**, printed p.352; interval form equation (3.1), printed p.362. Primary extracted SHA-256:

`a5a1b4b338a9645dc2b15bd02b1c9b914f7657fa737376d13ba3b0fb5fcbf8f6`.

For the prime reciprocal sum `S_q(a;x)`,
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll
\left(Q^{11/10}x^{4/5}+Qx^{11/12}\right)Q^\varepsilon,
\quad Q^{1/2}\le x\le2Q.
\tag{346.50}
\]

Moduli: full integer dyadic family; restricting to the parent prime/cofactor family causes no restoration loss in this absolute outer average.  
Numerator: primitive; Route115's two-orientation repair handles small nonprimitive gcd cancellation before application.  
Prime coefficient: unweighted prime indicator, with shortened-interval version in the proof; smooth weights follow by partial summation.  
Fixed target: not averaged; it remains in the numerator chosen separately for each modulus/frequency.  
Zero mode: Baker does not estimate it, but Route115 independently closes it at `o(N/L)`.

---

## 9. Reusable post-zero-mode statement

### Lemma G346.A — exact live phase after Route128

Assume the hostile-certified parent inputs listed in Section 1.

1. Every central/macroscopic Route125 lifted smooth box a fixed positive distance inside
   \[
   E_1<1,\qquad E_2<1
   \]
   is `o(N/log N)` as a complete box; in the central region this is exactly (346.7). The zero mode is not a live obstruction.

2. The first H5 wall in the root line `alpha=1/2` is `beta=10/19`; the second BC term does not itself hit exponent one until `beta=9/16`.

3. Route127 changes derivative geometry only at logarithmic/subpower resolution. At fixed-power scale its survivor still begins at exponent `1/2`; the first robust sector is `(d,q)=1` and the aggregate target is (346.30).

4. Route137 removes `g>polylog` from the matched family with arbitrary-log loss, but leaves the atom (346.38). The sufficient recombined target is (346.39).

5. The ordinary Baker live set is exactly (346.41), with top-diagonal deficit `1/68`.

**Status: proved_lemma from hostile-certified/exact-proved parent inputs plus exact algebra/rational recomputation.**

### Lemma G346.B — no-double-count statement

The only certified overlap among these mechanisms that adds complete coverage is Route125+Route128=Route135. Route127, Route137, BC term switching, Route124, and withdrawn DRZ do not provide additional certified coverage of the H5 exterior.

**Status: proved integrator consequence.**

An exact rational checker is preserved as `outputs/G346/phase_checker.py`; its run exits 0 with `checks=PASS`.

---

## Goldbach

**OPEN.** The first post-zero-mode live obstructions are now sharply separated: the Route125 nonzero BC exterior, the derivative coprime Type-II aggregate, the matched `g=a=b=1` same-shift atom/polylog family, and the ordinary Baker exterior. None is closed by the currently certified routes.
