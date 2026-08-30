# G342 TRACE — hostile audit of the `g=1` matched rough atom

Date: 2026-08-30

Task: independently attack the hardest Route137 atom
\[
T_\ell(N):=
\sum_u \mu(u)\mu(u+\ell)
1_{P^-(u(u+\ell))>R}
\Lambda(N-u)\Lambda(N-u-\ell),
\tag{G342.1}
\]
averaged over polylogarithmic `ell`, with the even Goldbach target `N` fixed and adversarial.

**Independence rule observed:** I did **not** read `outputs/G341/RESULT.md` or `outputs/G341/TRACE.md`.

**Global status:** Goldbach remains OPEN.

---

## 1. Inputs read independently

Project/protocol:

- `00_RESEARCH_PROTOCOL.md`.
- `tasks/G342.md`.
- `synthesis/PARENT_ROUTE_109_nonboundary_Mobius_selector.md`.
- `synthesis/PARENT_ROUTE_131_matched_moving_shift_H3_target.md`.
- `synthesis/PARENT_ROUTE_134_matched_shift_is_short_interval_energy_guardrail.md`.
- `synthesis/PARENT_ROUTE_136_wave3_live_obstruction_map.md`.
- `synthesis/PARENT_ROUTE_137_matched_shift_common_gcd_truncation.md`.
- `outputs/G331/RESULT.md`, used only as a route audit/source pointer, not as a substitute for primary-source reading.

The Route109/137 cutoff is
\[
R=\exp((\log\log(3N))^3)=N^{o(1)},
\tag{G342.2}
\]
and Route131 asks for a fixed-power polylogarithmic shift window
\[
H=(\log N)^K<R
\tag{G342.3}
\]
for fixed `K` and all sufficiently large `N`.

Primary sources checked directly:

1. K. Matomäki, M. Radziwiłł, T. Tao, averaged Hardy--Littlewood correlations, local primary TeX
   `outputs/G112/sources/mrt_hl/correlations-repaired.tex`, SHA-256
   `7EFBBBD39225B962AD0168682EFC71023C346E12F05445BF17648B39BFA8229B`.
   Exact statement checked: Theorem `unav-corr` (published/preprint Theorem 1.3), especially parts (i) and (iv).
2. K. Matomäki, M. Radziwiłł, T. Tao, *An averaged form of Chowla's conjecture*, local primary TeX
   `outputs/G112/sources/mrt_chowla/Chowla.tex`, SHA-256
   `B2149E24446E3DC653BB646B25D44E2C7C955FD8B3BA1A9B720FA9166CA95C6E`.
   Exact statement checked: Theorem `main` / Theorem 1.1.
3. J. D. Lichtman, *Averages of the Möbius function on shifted primes*, local primary TeX
   `outputs/G112/sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`, SHA-256
   `034E3F3A69D4A0F9C15F8746C13992C9AA55AB5EA379680ED892573E778CB526`.
   Exact statements checked: Theorems `thm:main`, `thm:Chowktuple`, and `thm:mainChowla`, plus the definition of its typical-factorization set.
4. J. D. Lichtman and J. Teräväinen, *On the Hardy--Littlewood--Chowla conjecture on average*, local primary TeX
   `outputs/G112/sources/lichtman_teravainen/main.tex`, SHA-256
   `923DE10F3BF55D463A0E5F99FDC561E93557F20FA2E7A84A1ECF6954D017EECE`.
   Exact statements checked: Theorem `thm_hybrid` (published Theorem 1.2), Theorem `thm:multsums`, and Proposition `thm:fourier`.

A current web search on 2026-08-30 found no later direct theorem matching the reflected fixed-`N` geometry. I also checked the current finite-complexity/Gowers-uniformity direction at the interface level; the G342 four forms contain exact affine dependencies and therefore are not a generic finite-complexity linear-forms system.

---

## 2. Normalize the atom

Define the Route082/109 rough Möbius coefficient
\[
a_R(n):=\mu(n)1_{P^-(n)>R},
\tag{G342.4}
\]
with `P^-(1)=+infinity`. Then
\[
T_\ell(N)=\sum_u a_R(u)a_R(u+\ell)
\Lambda(N-u)\Lambda(N-u-\ell).
\tag{G342.5}
\]
All functions are extended by zero outside the positive range when convenient.

For fixed `N`, define
\[
F_N(u):=a_R(u)\Lambda(N-u).
\tag{G342.6}
\]
Then the hard atom is exactly the autocorrelation
\[
\boxed{T_\ell(N)=\sum_u F_N(u)F_N(u+\ell).}
\tag{G342.7}
\]
This is the same matched short-shift energy identified abstractly in Route134.

**Status:** `proved_lemma` (coefficientwise identity).

---

## 3. Roughness plus `ell<R`: exact parity and coprimality

Assume a term in (G342.5) is live, so
\[
P^-(u)>R,\qquad P^-(u+\ell)>R,\qquad 0<\ell<R.
\tag{G342.8}
\]

### 3.1 Odd shifts vanish identically

Once `R>2`, both positive integers `u` and `u+ell` are odd (including the harmless value `1`). Hence their difference is even. Therefore
\[
\boxed{T_\ell(N)=0\quad\text{for every odd }\ell<R.}
\tag{G342.9}
\]
This is stronger than a parity saving on the prime side: there is literally no rough support for odd `ell`.

Thus the hard shift family may be restricted exactly to
\[
2\mid\ell.
\tag{G342.10}
\]
This removes one half of the shifts, but only a constant factor; it does not supply the logarithmic saving needed by Route131.

**Status:** `proved_lemma`.

### 3.2 Exact rough-side pairwise coprimality

If a prime `q` divides both `u` and `u+ell`, then `q|ell`. Roughness gives `q>R`, while `q<=ell<R`, impossible. Hence
\[
(u,u+\ell)=1.
\]
Since
\[
(u,\ell)=(u,u+\ell),\qquad
(u+\ell,\ell)=(u,u+\ell),
\]
we obtain
\[
\boxed{(u,u+\ell)=(u,\ell)=(u+\ell,\ell)=1.}
\tag{G342.11}
\]
Consequently, because the two rough arguments are squarefree on the support of the Möbius weights,
\[
\mu(u)\mu(u+\ell)=\mu(u(u+\ell)).
\tag{G342.12}
\]
The latter is an identity on the live support, not a new multiplicative function of the variable `u`.

**Status:** `proved_lemma`.

---

## 4. Exact local sieve structure

For each prime `p<=R`, roughness says
\[
u:=u\pmod p\notin\{0,-\ell\}.
\]
The number of forbidden residue classes is exactly
\[
\boxed{
\nu_p(\ell)=
\begin{cases}
1,&p\mid\ell,\\
2,&p\nmid\ell.
\end{cases}}
\tag{G342.13}
\]
For even `ell`, the `p=2` factor is the one-class restriction to odd `u`.

The corresponding exact formal local-density product is
\[
V_R(\ell):=
\prod_{p\le R}\left(1-\frac{\nu_p(\ell)}p\right)
=
\frac12
\prod_{3\le p\le R}\left(1-\frac2p\right)
\prod_{\substack{3\le p\mid\ell\\p\le R}}
\frac{p-1}{p-2}.
\tag{G342.14}
\]
By Mertens-type product estimates, the first product has dimension-two scale
\[
\asymp (\log R)^{-2}.
\tag{G342.15}
\]
Here
\[
(\log R)^{-2}=(\log\log(3N))^{-6}.
\tag{G342.16}
\]
Thus support-level sifting provides only powers of `loglog N`, not the fixed power of `log N` required by Route131. More importantly, a positive upper-bound sieve discards the signs in (G342.12), exactly the parity cancellation that the task forbids us to throw away.

So roughness does create a very clean dimension-two sieve structure, but **support sparsity alone is quantitatively far too weak**.

**Status:** exact residue/product structure `proved_lemma`; the statement about ordinary upper-bound-sieve scale is `literature/standard sieve consequence` and is not used as a proof of cancellation.

---

## 5. Prime-side gcd layer: not exactly reduced, but explicitly negligible

The rough-side coprimality does **not** imply
\[
(N-u,\ell)=1.
\]
There is an exact live counterexample:
\[
R=7,\quad\ell=6,\quad u=11,\quad N=20.
\tag{G342.17}
\]
Then `11` and `17` are `7`-rough, while
\[
N-u=9,\qquad N-u-\ell=3,
\]
so both von Mangoldt weights are nonzero and
\[
(9,6)=(3,6)=3.
\]

However, every such nonreduced prime-side term is forced into a tiny same-prime-power layer.

Put
\[
n=N-u.
\]
Suppose
\[
\Lambda(n)\Lambda(n-\ell)\ne0,\qquad (n,\ell)>1.
\tag{G342.18}
\]
Choose a prime `q|(n,ell)`. Since `Lambda(n) !=0`, `n` is a power of its unique prime base, hence `n=q^a`. Also `q|(n-ell)` and `Lambda(n-ell)!=0`, so
\[
n-\ell=q^b
\]
for the **same** prime `q`. Therefore
\[
\ell=q^a-q^b=q^b(q^{a-b}-1).
\tag{G342.19}
\]
Since `q` does not divide `q^{a-b}-1`, necessarily
\[
\boxed{b=v_q(\ell),\qquad q^{a-b}=1+\ell/q^b.}
\tag{G342.20}
\]
Thus for each prime `q|ell` there is at most one possible pair `(a,b)`, hence at most one value of `n`, and
\[
\#\{n:\text{(G342.18) holds}\}\le\omega(\ell).
\tag{G342.21}
\]
Each such term has absolute weight at most `(log N)^2`. Consequently the entire nonreduced prime-side layer obeys
\[
|E_\ell(N)|\ll \omega(\ell)(\log N)^2,
\tag{G342.22}
\]
and, for `H=polylog(N)`,
\[
\sum_{\ell\le H}|E_\ell(N)|
\ll H(\log N)^2\log\log(2H).
\tag{G342.23}
\]
Against the Route131 target `NH/(log N)^{2+2delta}`, (G342.23) is negligible by an arbitrary fixed logarithmic margin because `N` dominates every fixed power of `log N`.

Therefore after deleting an explicit negligible prime-power packet, one may also impose
\[
\boxed{(N-u,\ell)=(N-u-\ell,\ell)=1.}
\tag{G342.24}
\]

This is a genuine positive structural reduction, but it still does not decouple the matched shift.

**Status:** `proved_lemma`.

---

## 6. The surviving core after all exact gcd cleanups

Up to the negligible packet (G342.23), the G342 atom may be restricted to even shifts satisfying simultaneously
\[
\begin{gathered}
2\mid\ell,\qquad 0<\ell<H<R,\\
P^-(u(u+\ell))>R,\\
(u(u+\ell),\ell)=1,\\
((N-u)(N-u-\ell),\ell)=1.
\end{gathered}
\tag{G342.25}
\]
The four active affine forms are
\[
L_1=u,\quad L_2=u+\ell,\quad
L_3=N-u,\quad L_4=N-u-\ell.
\tag{G342.26}
\]
They satisfy the exact reflection relations
\[
L_1+L_3=N,\qquad L_2+L_4=N.
\tag{G342.27}
\]
Their homogeneous slopes in `u` are `+1,+1,-1,-1`. Under any affine change of the one summation variable, two slopes remain opposite to the other two. Therefore a theorem formulated only for same-slope translates `n+h_i`, `n+a_j` cannot be matched by a reparametrization.

This fixed-target reflection is the core obstruction, not a leftover gcd defect.

---

## 7. Primary theorem-interface audit

Let `L=log N` and `H=L^K`, with `K` fixed. The desired Route131 scale is approximately
\[
\sum_{\ell<H}|T_\ell(N)|
\ll \frac{NH}{L^{2+2\delta}}
\tag{G342.28}
\]
for some fixed `delta>0`, uniformly in the adversarial even target `N`.

### 7.1 MRT averaged prime pairs — wrong shift length

MRT Theorem 1.3(i) requires
\[
X^{8/33+\varepsilon}\le H\le X^{1-\varepsilon}
\]
and gives the Hardy--Littlewood asymptotic for `Lambda(n)Lambda(n+h)` for all but `O(H log^{-A}X)` shifts in that power-sized interval.

Our legal matched average satisfies
\[
H<R=N^{o(1)},
\]
in particular `H` is polylogarithmic in the Route131 implementation. This is far below `X^{8/33+eps}`. Enlarging the shift range to the MRT regime would leave the Route137 `ell<R` exact-gcd geometry and is not a legal restoration.

Moreover MRT part (i) treats the unweighted prime-pair correlation. It does not allow the simultaneously moving coefficient
\[
a_R(u)a_R(u+\ell)
\]
as an arbitrary attached weight.

**Verdict:** no interface.

### 7.2 MRT averaged Goldbach — secretly averages `N`

MRT Theorem 1.3(iv) gives
\[
\sum_n\Lambda(n)\Lambda(N-n)
=\mathfrak S(N)N+O(X\log^{-A}X)
\]
for all but `O(H log^{-A}X)` integers `N` in a short interval `[X,X+H]`.

G342 requires one fixed adversarial even `N`. There is no permission to discard an exceptional target, so part (iv) is not a fixed-`N` theorem interface.

**Verdict:** no interface; wrong averaging variable.

### 7.3 MRT averaged Chowla — correct shift average, missing prime reflection and too weak quantitatively

MRT Theorem 1.1 averages pure Liouville/Möbius correlations over shifts. For `k=2`, its quantitative saving is governed by
\[
\frac{\log\log H}{\log H}+\frac1{\log^{1/3000}X}.
\tag{G342.29}
\]
For `H=L^K`, the first term is of order
\[
\frac{\log\log\log N}{\log\log N},
\tag{G342.30}
\]
not a fixed negative power of `L`. It also has no two-von-Mangoldt reflected partner.

**Verdict:** no interface.

### 7.4 Lichtman 2020 — fixed prime tuple / typical-support mismatch

Lichtman's Theorem `thm:Chowktuple` averages Möbius shifts while the prime tuple `a_i` is fixed. Hence it does not permit the **same** `ell` to move a Möbius factor and a von Mangoldt factor simultaneously.

The technical Theorem `thm:mainChowla` allows a fixed weight `G(n)` and obtains an arbitrary-log error on a typical-factorization part, but its `G` must be independent of the averaged shifts. In the G342 orientation `n=u`, placing `a_R(u+ell)` in the averaged Möbius slot leaves
\[
G_\ell(u)=a_R(u)\Lambda(N-u)\Lambda(N-u-\ell),
\]
which depends on `ell` and is therefore not a legal fixed `G`.

There is an additional sharp support mismatch. For
\[
H=(\log X)^K,
\]
Lichtman's first typical prime interval is
\[
[P_1,Q_1]=[(\log X)^{33A},(\log X)^{K-4A}].
\tag{G342.31}
\]
But
\[
R=\exp((\log\log X)^3)
=(\log X)^{(\log\log X)^2}.
\tag{G342.32}
\]
For every fixed `K,A`, eventually `R>Q_1`. Hence an `R`-rough number has no prime factor in `[P_1,Q_1]`: the G342 support lies in the **atypical complement** whose contribution is the uncancelled first term in Lichtman's technical theorem.

So the older theorem containing arbitrary logarithmic Fourier savings is structurally strongest exactly away from the present `R`-rough atom.

**Verdict:** no interface.

### 7.5 Lichtman--Teräväinen 2022 Theorem 1.2 — shift range now fits, geometry and saving do not

This is the strongest directly relevant later theorem. It permits
\[
H\ge(\log X)^{\ell_\Lambda+\varepsilon},
\]
where `ell_Lambda` is the number of von Mangoldt factors. For two prime factors, a Route131 window `H=L^K` with `K>2+eps` is large enough.

However the theorem has the exact form
\[
\sum_{h_1\le H}
\left|
\sum_{n\le X}
\prod_{i=1}^{k}\mu(n+h_i)
\prod_{j=1}^{\ell_\Lambda}\Lambda(n+a_j)
\right|,
\tag{G342.33}
\]
where `h_2,...,h_k,a_1,...,a_ellLambda` are **fixed and distinct positive integers**. Only `h_1` is averaged.

G342 violates this interface in three independent ways:

1. the same `ell` moves both the rough Möbius pair and the prime pair;
2. the prime factors are reflected `Lambda(N-u)` and `Lambda(N-u-ell)`, not same-slope translates `Lambda(u+a_j)`;
3. any attempt to encode the reflection by a shift of size `~N` would violate the theorem's fixed-shift hypothesis; no fixed-adversarial-`N` uniformity for growing intercepts is stated.

There is also a quantitative mismatch even if one gifts away the geometry. Theorem 1.2(i) gives
\[
\ll HX\frac{\log\log H}{\log H}.
\tag{G342.34}
\]
For polylogarithmic `H`, this is only an inverse power of `loglog N` up to iterated logs, vastly larger than the Route131 target `HX/L^{2+2delta}`. The nearly-power-saving exceptional-set form in part (ii) has the same fundamental `delta\gtrsim (loglog H)/(log H)` scale.

**Verdict:** no interface despite the improved polylogarithmic shift range.

### 7.6 Lichtman--Teräväinen generic Fourier Proposition — exact form, circular hypothesis

Their Proposition `thm:fourier` controls
\[
\sum_{h\le H}\left|\sum_n f(n+h)g(n)\right|
\]
provided one function satisfies a short-interval Fourier hypothesis `H_2` and the other a moment hypothesis `H_1`.

By (G342.7), one can set
\[
f=g=F_N,
\]
so the proposition formally has exactly the right autocorrelation form. But then the needed `H_2` hypothesis is a short-interval Fourier-energy estimate for
\[
F_N(n)=a_R(n)\Lambda(N-n).
\]
Expanding that energy produces the same matched autocorrelations (with Fejér/endpoint weights), exactly as Route134 warns. Existing Fourier cancellation for `a_R` alone does not survive multiplication by the reflected prime weight `Lambda(N-n)` at polylogarithmic short-interval scale.

Thus the generic proposition is a useful reformulation of the missing theorem, not a proof of it.

**Verdict:** circular / no new input.

---

## 8. Factor-family and averaging ledger

| Source/interface | Averaged family already inside theorem | Fixed data | G342 mismatch |
|---|---|---|---|
| MRT HL Thm 1.3(i) | all `h` in interval of length `H` | ordinary `Lambda Lambda` coefficients | requires `H>=X^(8/33+eps)`; no moving rough-Möbius weight |
| MRT HL Thm 1.3(iv) | target integers `N` in `[X,X+H]` | Goldbach convolution | G342 target `N` is adversarial fixed |
| MRT Chowla Thm 1.1 | all Möbius/Liouville shift tuples | no prime-pair factor | missing `Lambda Lambda`; saving at polylog `H` only iterated-log scale |
| Lichtman 2020 | Möbius shift family(s) | prime tuple or auxiliary `G` fixed | matched prime shift would make `G` shift-dependent; R-rough support is atypical |
| Lichtman--Teräväinen 2022 Thm 1.2 | one Möbius shift `h_1` | all other Möbius and prime shifts fixed | same `ell` also moves prime pair; opposite slopes; no growing-`N` intercept uniformity; saving too weak |
| LT generic Fourier proposition | all `h<=H` | arbitrary `f,g` satisfying H1/H2 | with `f=g=F_N`, H2 is the original matched energy |

There is no hidden polynomial factor-family restoration in the statements above: where a theorem sums the shift family, that family is already included. The failure is instead the identity of the averaged variable, the legal shift length, coefficient dependence, fixed-target uniformity, or quantitative normalization.

---

## 9. Finite checker

I wrote and ran `outputs/G342/checker.py`. It checks only the exact elementary identities, not any infinite analytic estimate.

Observed output:

```text
rough live tuples checked: 1223
classified nonreduced prime-power terms: 87
prime-side gcd counterexample: {'R': 7, 'ell': 6, 'u': 11, 'N': 20, 'Pminus_u': 11, 'Pminus_u_plus_ell': 17, 'N_minus_u': 9, 'N_minus_u_minus_ell': 3, 'gcd_1': 3, 'gcd_2': 3}
local sieve residue identity: OK
autocorrelation identity and odd-shift vanishing: OK
```

The checker also verifies for `ell<100` in a finite range that the nonreduced `Lambda(n)Lambda(n-ell)` layer has at most `omega(ell)` values, in agreement with (G342.20)--(G342.21).

**Status:** `finite_verified` evidence for the stated elementary identities.

---

## 10. Sharp no-go and minimal missing theorem

The hostile audit does **not** leave the atom unchanged: it produces the exact reductions

1. all odd `ell` vanish;
2. the rough pair and `ell` are pairwise coprime;
3. the local sieve dimension is explicit;
4. after an aggregate `O(H L^2 loglog H)` same-prime-power packet, the reflected prime pair is also reduced modulo `ell`.

But after those improvements, the surviving object is still the matched reflected four-form correlation
\[
\sum_{\substack{\ell<H\\2\mid\ell}}
\left|
\sum_u a_R(u)a_R(u+\ell)
\Lambda(N-u)\Lambda(N-u-\ell)
\right|,
\tag{G342.35}
\]
with **the same** `ell` moving both sides and `N` fixed adversarially.

No audited published average-Chowla/prime-pair theorem supplies the Route131-scale saving for (G342.35).

A genuinely sufficient new theorem would need, at minimum, a uniform fixed-target estimate of the form
\[
\boxed{
\sum_{\substack{1\le\ell<H\\2\mid\ell}}
\left|
\sum_u f_R(u)f_R(u+\ell)
\Lambda(N-u)\Lambda(N-u-\ell)
\right|
\ll
\frac{NH}{(\log N)^{2+\eta}}
}
\tag{G342.36}
\]
for some fixed `eta>0`, `H=(log N)^K<R`, and the specific rough Möbius coefficient
\[
f_R(n)=\mu(n)1_{P^-(n)>R},
\]
uniformly for every admissible even `N`. It must average the **matched** shift inside the theorem, retain both Möbius signs, and not average away the Goldbach target.

This is strictly more specialized than a general HLC conjecture, but it is not supplied by the current theorem interfaces checked above.

---

## 11. Classification

- Odd-shift vanishing (G342.9): **PROVED**.
- Rough-side pairwise coprimality (G342.11): **PROVED**.
- Exact local forbidden-residue count (G342.13): **PROVED**.
- Prime-side nonreduced classification (G342.19)--(G342.24): **PROVED** and **finite-checked**.
- Prime-side coprimality before deleting prime powers: **FALSE**, explicit counterexample (G342.17).
- Sieve support alone reaches Route131 logarithmic scale: **NO**.
- MRT prime-pair theorem applies at polylog `ell<R`: **NO**.
- MRT Goldbach average is uniform for fixed adversarial `N`: **NO**; it averages `N`.
- Lichtman / Lichtman--Teräväinen HLC theorems allow the same moving `ell` in both a Möbius and reflected prime slot: **NO**.
- LT generic Fourier proposition closes the atom from known hypotheses: **NO**; its needed `H_2` input is the matched energy itself.
- Positive published theorem interface closing (G342.35): **NONE FOUND / NO-GO CERTIFICATE**.
- Goldbach conjecture: **OPEN**.
