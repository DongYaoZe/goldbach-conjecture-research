# G659 RESULT — direct H4 growing-coefficient two-Mobius affine correlation attack

Date: 2026-08-31
Durable child: `goldbach-g659-260831`

## Verdict

**PARTIAL POSITIVE STRUCTURAL DELETION + SHARP CURRENT-THEOREM NO-GO / NEW AVERAGED GROWING-AFFINE TWO-MOBIUS TARGET. No whole-H4 closure. Goldbach remains OPEN.**

Work on hostile-certified Routes287/302 and Route308's unconditional survivor `de=Y^o(1)`. For one fixed `(d,e)` state,
\[
E_t=E_*+at,\qquad n_t=n_*-kt,\qquad kE_t+an_t=c_2,
\]
with fibre length `T\asymp Y/(dK)` and `k\asymp K/e`. Tau-Plancherel gives
\[
\mu(E_t)\mu(E_{t+r})\mu(n_t)\mu(n_{t+r}),
\qquad
E_tn_{t+r}-E_{t+r}n_t=-c_2r.
\]
The natural mean-square scale is
\[
\boxed{\mathfrak S_{d,e}=Y^2/(d^2eK)=(K/e)T^2.}
\]

G659 proves two absolute/incidence deletions **before any positive norm spends the four Mobius signs**:

1. `0<|r|<=T(log N)^(-B)` is arbitrary-log negligible;
2. all layers with `(E_t,E_{t+r})>(log N)^B` or `(n_t,n_{t+r})>(log N)^B` are arbitrary-log negligible.

Thus the hard core may impose
\[
\boxed{|r|\ge TL^{-B},\qquad (E,E'),(n,n')\le L^B,\quad L=\log N,}
\]
with `E'=E+ar`, `n'=n-kr` and every inherited target/squarefree/localizer selector retained. No audited current theorem supplies arbitrary-log cancellation on this cleaned macroscopic-determinant family.

## 1. Exact inherited normalization

Route287 gives the descended equation `kE+an=c_2` and only the power-large target-gcd deletion `de>=Y^eta` unconditionally. Its stronger `d/e` Type-I gate is conditional because the exact Mobius sequence carries `(n,c)=1`; G659 does not use it. Route302 removes the integrated `h_tau(1)` face. Route308 leaves the linked Type-II mean square above. The diagonal has only `(K/e)T=Y/(de)` terms, while the unsaved off-diagonal volume is `(K/e)T^2`. No target average is introduced.

**Classification:** hostile-certified inherited packet + exact algebra.

## 2. Exact growing-affine two-point reparametrization

Fix `E=E_t`, `r!=0`, and put `E'=E+ar`. Because `(a,E)=1`,
\[
k\equiv\kappa(E):=c_2\overline E\pmod a.
\]
Write `k=\kappa+aj` and define
\[
q_E=(c_2-\kappa E)/a,\qquad q_{E'}=(c_2-\kappa E')/a.
\]
Then exactly
\[
\boxed{n=q_E-Ej,\qquad n'=q_{E'}-E'j,\qquad E'q_E-Eq_{E'}=c_2r.}
\]
Thus the two inner signs are
\[
\boxed{\mu(q_E-Ej)\mu(q_{E'}-E'j)}
\]
with genuinely growing slopes. The `j` interval has length `J_0\asymp K/(ae)`. The physical E-family has `\asymp aT` endpoints and the r-family `\asymp T` shifts, so
\[
(aT)T J_0\asymp(aT)T\frac{K}{ae}=\boxed{(K/e)T^2}.
\]
The reparametrization preserves the exact natural power scale.

A temporary finite diagnostic sampled 2,016 populated squarefree configurations and checked these affine/determinant identities and the gcd divisibilities below. It is diagnostic only.

**Classification:** `proved_lemma`.


## 3. New deletion A — small determinant

For `0<R<=T`, the number of off-diagonal `(k,t,r)` tuples with `0<|r|<=R` is
\[
\ll (K/e)TR
\]
up to the fixed legal logarithmic one-count budget. Relative to `(K/e)T^2`, this is `R/T`. Hence for every requested `A`, taking fixed `B=B(A)` sufficiently large gives
\[
\boxed{\mathfrak M_{d,e}(0<|r|\le TL^{-B})\ll_A\mathfrak S_{d,e}L^{-A}.}
\]
Equivalently the determinant band `0<|c_2r|<=|c_2|TL^(-B)` is arbitrary-log negligible. No Mobius sign is spent.

**Classification:** `proved_lemma`.

## 4. New deletion B — large same-side gcds

From `(a,E)=1` and `E'=E+ar`, if `g=(E,E')` then `g|ar` and `(g,a)=1`; therefore
\[
\boxed{(E,E')\mid r.}
\]
The inherited unit selectors and `kE+an=c_2` also give `(k,n)=1`; since `n'=n-kr`,
\[
\boxed{(n,n')\mid r.}
\]
For any `g>=G`, `g|r` leaves `O(T/g)` shifts and `g|E_t` leaves one `t` residue modulo `g` because `(a,g)=1`. Summing over `g>=G`,
\[
\#\{(k,t,r):(E_t,E_{t+r})\ge G\}
\ll \frac Ke\left(\frac{T^2}{G}+T\log(2T)\right)L^{O(1)}.
\]
The `n` pair has the same bound, using `(k,g)=1`. Since the maintained hard fibre T is macroscopic, the `T log T` term is diagonal-scale and fixed-power/log negligible. Choosing `G=L^B` with sufficiently large fixed B yields
\[
\boxed{(E,E')>L^B\ \text{or}\ (n,n')>L^B\Longrightarrow O_A(\mathfrak S_{d,e}L^{-A}).}
\]
The surviving off-diagonal is primitive-like in both same-side pairs. Again no Mobius sign is spent.

**Classification:** `proved_lemma`.

## 5. Exact pair compression is only a reformulation

The selectors imply `(E,n)=(E',n')=1`. On squarefree support,
\[
\mu(E)\mu(n)=\mu(En),\qquad \mu(E')\mu(n')=\mu(E'n').
\]
So the four-sign factor is also `mu(En)mu(E'n')`. But
\[
En=E(c_2-kE)/a
\]
is a reducible quadratic/product of affine forms; no audited polynomial-Mobius theorem gives the needed fixed-target arbitrary-log estimate. Pairing instead as
\[
F_k(t)=\mu(E_*+at)\mu(n_*-kt)
\]
turns the packet into an autocorrelation of `F_k`, but `F_k` is not multiplicative. Thus pair compression does not make standard two-point multiplicative-function theorems applicable.

**Classification:** exact reformulation / no-go.


## 6. Current-theorem interface audit

### Matomaki--Radziwill--Tao

*An averaged form of Chowla's conjecture*, arXiv:1503.05121v3, Theorem 1.6 permits affine coefficients bounded by a parameter `A`, but the printed estimate carries an explicit `A^2` loss and averages independent additive shifts over a box. Here A must be at least the macroscopic `E,E'`; that polynomial loss destroys the desired logarithmic gain. The physical r also drives two linked shifts `(ar,-kr)`, not an independent shift box.

**No legal attachment.**

### Tao--Teravainen 2026

*Quantitative correlations and some problems on prime factors of consecutive integers*, arXiv:2512.01739v2, Theorem 3.1 and its affine Liouville consequence give natural-average cancellation outside an exceptional set of scales with affine data only polylogarithmic in the displayed affine consequence. G659 has macroscopic slopes and a fixed adversarial Goldbach scale; it cannot assume the scale is nonexceptional. The displayed affine corollary is also Liouville-specific.

**No legal attachment.**

### Guo 2026 v3

*Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, arXiv:2608.23500v3, has strong logarithmic/harmonic growing-**shift** results and moment estimates. G659 needs ordinary physical weights and growing **slopes**. Pair compression destroys multiplicativity; keeping one Mobius factor distinguished makes the remaining three-factor sequence depend on the same varying r.

**Wrong literal geometry.**

### Almost-all-modulus progression variance

For fixed E, the inner sequence is one selected progression modulo E. Klurman--Mangerel--Teravainen, *Multiplicative functions in short arithmetic progressions*, arXiv:1909.12280, Theorem 1.5 controls an L2 sum over all reduced residue classes for almost all moduli. Extracting the one physical residue by positivity gives only roughly
\[
\sqrt{\varepsilon\phi(E)}\,x/E\asymp \sqrt\varepsilon\,x/\sqrt E,
\]
whereas one class trivially has size `x/E`. For macroscopic E this is worse, not better. Averaging the prescribed residue over E does not recover the lost `sqrt(E)` from the printed theorem.

**AP/dispersion near miss only.**

### Pretentiousness, entropy decrement, determinant averaging

Mobius nonpretentiousness does not itself provide a uniform growing-coefficient correlation bound; available theorems still impose explicit coefficient/shift/scale hypotheses. Logarithmic Elliott/entropy-decrement results for fixed coefficients do not print the required macroscopic-slope ordinary-weight uniformity. After the small-r deletion the determinant `Delta=c_2r` varies over a long family, but no audited theorem has error dependence on the growing forms/determinant mild enough to sum the exact physical family. The Fourier-overlap kernel is not an independent oscillatory transform in r.

**No source-legal arbitrary-log saving identified.**

## 7. Why determinant/E averaging has not yet produced a black-box theorem

After the deletion in Sections 3--4, the determinant
\[
\Delta=c_2r
\]
runs over a long macroscopic family, but the family is not free. The same `r` simultaneously determines
\[
E'=E+ar,\qquad n'=n-kr,
\]
and the Fourier-overlap/localizer weight is inherited from the two physical endpoints. Thus averaging in `r` is an average over a one-dimensional linked determinant line, not an independent average over two shifts or two intercepts.

The exact physical volume in the `(E,r,j)` coordinates is
\[
\#E\cdot\#r\cdot\#j\asymp (aT)\,T\,\frac{K}{ae}
=\frac KeT^2=\mathfrak S_{d,e}.
\]
Consequently a theorem may use the full `E,r` average without paying any additional fixed-power family factor, but there is also no latent density gain: all three variables together already account for the whole natural mean-square scale.

A dispersion/Cauchy step in `E` that first replaces the endpoint sign `mu(E)mu(E')` by absolute values is therefore not free. The resulting second moment is again at the full physical volume unless a new arithmetic covariance estimate is inserted. Likewise the KMT residue-class variance is an `L^2` statement over all residues; selecting the one prescribed physical residue costs a square root of the residue-family size and is not a saving for macroscopic `E`.

Pretentious distance is useful in the printed MRT/TT theorems only together with their coefficient/shift hypotheses. It does not by itself imply uniform ordinary-weight cancellation for the pair of forms with slopes `E,E'`. Entropy-decrement/logarithmic-correlation theorems have the same literal mismatch: the available printed statements concern fixed/small affine data or harmonic averages, while here the slopes are physical and growing and the target scale is fixed adversarially.

**Classification:** source-level/method no-go; no impossibility theorem is claimed.

## 8. Shortest successor theorem

There are two useful levels of theorem target.

### 8.1 Weakest literal signed physical aggregate

For one exact hard `(d,e)` state, let `Omega_{d,e}` denote the cleaned off-diagonal family satisfying all inherited squarefree, target-coprime, endpoint, one-count, Fourier-overlap and localizer selectors, together with
\[
|r|\ge TL^{-B},\qquad (E,E'),(n,n')\le L^B,
\]
where
\[
E'=E+ar,
\qquad
E'q_E-Eq_{E'}=c_2r.
\]
Let `V_{E,r}(j)` denote the **actual physical** smooth/Fourier-overlap coefficient after the exact change `k=kappa(E)+aj`; it is not replaced by a generic bounded sequence unless that replacement is separately justified.

The weakest direct theorem needed by this route is the signed aggregate
\[
\boxed{
\begin{aligned}
\mathcal A_{d,e}:={}&
\sum_{(E,r)\in\Omega_{d,e}}
\mu(E)\mu(E')
\sum_{j\in I_{E,r}}
\mu(q_E-Ej)\mu(q_{E'}-E'j)V_{E,r}(j),\\
&\hspace{5em}
\mathcal A_{d,e}
\ll_A \mathfrak S_{d,e}L^{-A}.
\end{aligned}}
\tag{659.1}
\]
The theorem must be uniform on Route287's unconditional nested survivor `de=Y^{o(1)}` and retain the exact target-sieve selectors. Restoring `(d,e)` then costs only fixed logarithms through the inherited reciprocal state ledger.

This statement is strictly weaker than proving a pointwise two-point Chowla estimate for each `(E,r)`: it permits cancellation from the physical endpoint signs and across the determinant family.

### 8.2 Stronger modular `L^1` averaged two-point theorem

A cleaner black-box theorem, stronger than (659.1) but easier to state independently, is
\[
\boxed{
\sum_{(E,r)\in\Omega_{d,e}}
\left|
\sum_{j\in I_{E,r}}
\mu(q_E-Ej)\mu(q_{E'}-E'j)V_{E,r}(j)
\right|
\ll_A \mathfrak S_{d,e}L^{-A}.
}
\tag{659.2}
\]
This spends the outer endpoint signs by triangle inequality, so it cannot later claim cancellation from them. It would nevertheless close the row immediately and is a concise reusable **growing-coefficient two-Mobius affine average theorem**.

Neither (659.1) nor (659.2) requires generic four-point Chowla. Both ask only for logarithmic cancellation on one highly structured physical family with determinant `c_2r` and with the small-determinant/large-same-side-gcd subfamilies already removed.

**Status:** OPEN.

## 9. Primary-source / provenance ledger

Project inputs read independently:

```text
dccb9b6be0a7a388bc705dc5f7a994d015877acdf9842264e341b52304e6aab5  Route287
de9160f8ab8fc9f9a622afbbfa88154ec71ffa5af5daa20e6b7ff6095f89a17d  Route302
8ead1d883b3b8ddd7129231cf0c19282ce5e20d2ad7034127d469ce603852530  Route308
0ebdfd066249c817a8a0d604bc82edad2061eb19c4256133d3fcf8f1aa2a1b7b  G647 RESULT
```

Cached primary sources inspected directly for theorem-interface claims:

```text
277c0a95020947f6a588d70af2b857ed32a2111c48a82060ede55948f5391930  MRT arXiv:1503.05121 source
d626f155f9ba59f7db84ce44380270f8f4bba8437c5a355fe7cbb0e5906337f7  Tao--Teravainen arXiv:2512.01739v2 source
9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3  Guo arXiv:2608.23500v3 source
fd7f866a7a9feb16a2341fbb62b66e1272cae6401a3b8aad963cfecc026cc7b6  KMT arXiv:1909.12280 source
```

(The leading space before the Tao--Teravainen digest above is typographical only; the digest is `d626f155f9ba59f7db84ce44380270f8f4bba8437c5a355fe7cbb0e5906337f7`.)

Direct source checks used in the audit:

- MRT, Theorem labelled `elliott-thm`, assumes `a_j<=A`, `b_j<=AX` and has an explicit `A^2` factor while averaging independent additive shifts.
- Tao--Teravainen 2026, Theorem `thm:correlation`, has `W,b,h_1,h_2=O(mathcal L^c)` and excludes a set of scales of small logarithmic density; its displayed affine Liouville consequence has polylogarithmic affine data.
- Guo v3 states logarithmically/harmonically weighted growing-shift theorems, including stretched-logarithmic ranges and long-window moments; these are not ordinary-weight growing-slope estimates.
- KMT proves residue-class variance through a character/Parseval `L^2` sum. The source itself displays the sum over all reduced residue classes, which is the reason extracting one prescribed class loses the square-root residue factor.

No external theorem is used positively to prove Sections 2--4; those are elementary exact/incidence arguments on the hostile-certified packet. No withdrawn/corrected theorem is used positively.

## 10. Final classification

| Claim | G659 status |
|---|---|
| Route287 unconditional hard domain `de=Y^o(1)` | **hostile-certified input** |
| Route302 integrated `h_tau(1)` deletion | **hostile-certified input** |
| Route308 linked four-Mobius target | **parent-checked structural input** |
| unique residue `k=kappa+aj` | **proved algebra / inherited and rechecked** |
| two-Mobius forms `q_E-Ej`, `q_E'-E'j` | **proved_lemma** |
| determinant `E'q_E-Eq_E'=c_2r` | **proved_lemma** |
| physical `(E,r,j)` volume equals `(K/e)T^2` | **proved_lemma** |
| small nonzero determinant band | **arbitrary-log negligible by counting** |
| `(E,E')|r` | **proved_lemma** |
| `(n,n')|r` | **proved_lemma** |
| large same-side gcd layers | **arbitrary-log negligible by incidence** |
| pair compression to `mu(En)mu(E'n')` | **exact but analytically non-closing** |
| generic E-dispersion/BDH closes packet | **NO identified legal attachment** |
| MRT averaged Elliott closes packet | **NO; macroscopic `A^2` + wrong shift family** |
| Tao--Teravainen 2026 closes packet | **NO; small affine data + exceptional scales** |
| Guo v3 closes packet | **NO; harmonic growing shifts, not ordinary growing slopes** |
| KMT residue variance closes packet | **NO; one prescribed residue loses `sqrt(phi(E))`** |
| determinant averaging alone gives saving | **NO current theorem identified** |
| signed aggregate theorem (659.1) | **OPEN / weakest literal successor** |
| `L^1` averaged two-point theorem (659.2) | **OPEN / stronger reusable successor** |
| whole H4 | **OPEN** |
| binary Goldbach | **OPEN** |

## Bottom line

G659 does **not** prove the required H4 aggregate saving. It does, however, shrink the Route308 theorem target without spending any surviving Mobius sign: both a logarithmically thin determinant neighborhood and all logarithmically large same-side gcd layers can be deleted by exact incidence counting. The remaining packet is a macroscopic-determinant, primitive-like growing-slope two-Mobius family whose complete `(E,r,j)` volume is exactly the natural H4 mean-square scale.

The shortest honest missing input is therefore not a generic fixed-coefficient Chowla theorem and not another positive large-sieve norm. It is the signed physical aggregate (659.1), or more strongly the modular `L^1` averaged growing-affine two-Mobius theorem (659.2), with the exact Fourier-overlap kernel and fixed adversarial target retained.

**H4 remains OPEN. Goldbach remains OPEN.**
