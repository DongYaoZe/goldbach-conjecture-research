# G682 RESULT — strict-blind PASS for exact U1 affine arithmetic centering

Date: 2026-08-31  
Durable child: `goldbach-g682-260831`

## Verdict

\[
\boxed{
\textbf{STRICT-BLIND DUPLICATE PASS + RAMANUJAN-TRUNCATION REFINEMENT.}
}
\]

G682 independently reconstructed the exact U1 nonzero-`k` affine singular-series arithmetic-centering formula **before** reading G674, Route336, Route341, or their derivatives. The blind provisional was frozen read-only with SHA-256

`9c7ef8422373b80dbc72a06aa937c2a4ea1f474a151502bb14ea2fe503d5ef18`.

Post-freeze comparison shows that the blind formula agrees with G674/Route336 on the complete Stage-A bookkeeping. Therefore Route336's core candidate passes the requested independent replay.

G682 also adds an independent truncation refinement: when the character modulus prime `n` is correctly included among the already-conditioned local primes, the complete slope-divisor factor can be kept exact while **only the Ramanujan coordinate is truncated**, giving an `O(D^{-1+\varepsilon})` tail rather than the `log N/(z log z)` exceptional-prime term that appears when all Euler primes are truncated simultaneously.

This is an exact normalization advance only. It does **not** prove the signed arithmetic main small, does **not** give the missing U1 logarithm, and does not close Goldbach.

**Goldbach remains OPEN.**

---

## 1. Exact live affine cell and physical coefficient

On the hostile-certified prime-residual U1 equality packet,

\[
q_i=r_ip_i,
\qquad r_i\asymp R\text{ prime},
\qquad p_i\asymp G\text{ prime},
\]

and for bounded `k\ne0`, exact gcd descent gives

\[
\boxed{
Ap_1-Bp_2=C,
\qquad(A,B)=1,
\qquad(AB,C)=1,
\qquad C=(k/e)n,
}
\tag{1}
\]

with `n\asymp P` prime and `2|ABC` on populated cells.

The exact hostile-safe joint coefficient is inherited as

\[
a_n(h,r,p)=c_h\mu(r)w_n(h,r,p),
\]

so one energy pair carries

\[
\boxed{
W_{12}
=
 c_{h_1}\overline{c_{h_2}}
 \mu(r_1)\mu(r_2)
 w_n(h_1,r_1,p_1)
 \overline{w_n(h_2,r_2,p_2)}.
}
\tag{2}
\]

No factorization of `w_n` is assumed. It retains the actual one-count, smooth, gcd/conditioning, target and reciprocity couplings. On prime residuals `mu(r_1)mu(r_2)=+1`; this sign is already spent and is not reused. Normalized root-number/Gauss phases cancel only through the exact conjugate second-moment pairing and are not claimed as a later saving.

Thus every arithmetic main below remains multiplied by the actual signed/complex `W`, never by `+1` or `|W|`.

---

## 2. Conditioned singular series: remove each already-used local prime exactly once

For one cell `omega`, let `E_omega` be the finite set of already-conditioned **odd** primes. Under the maintained principal `n`-unit normalization, take

\[
\boxed{n\in E_\omega.}
\tag{3}
\]

Any other odd local prime already explicitly charged by the cell joins the same set. Parity `2` is retained in the Route316 flat-principal singular series.

Define

\[
\sigma_\ell(A,B,C)
=
\begin{cases}
\ell/(\ell-1),&\ell\mid ABC,\\
\ell(\ell-2)/(\ell-1)^2,&\ell\nmid ABC,
\end{cases}
\]

and

\[
\boxed{
\mathfrak S_E(A,B,C)
:=\prod_{\ell\notin E_\omega}\sigma_\ell(A,B,C).
}
\tag{4}
\]

The matching uniform/archimedean principal model `V_{E,omega}` must use the **same** conditioned set. Removing a prime from `S_E` while retaining its density elsewhere would be double counting in reverse.

A residual prime `r_i` is not automatically removed merely because it is an outer prime variable: its role as a slope prime changes the conditional distribution of the giant-prime forms and is a distinct local effect unless explicitly preconditioned.

---

## 3. Exact no-double-counting divisor/Ramanujan ledger

Let

\[
m:=\operatorname{rad}(|AB|),
\qquad
P_E:=\prod_{\ell\in E_\omega}\ell,
\]

and

\[
m_E:=
\prod_{\substack{\ell\mid m\\\ell\notin E_\omega}}\ell.
\]

Then exactly

\[
\boxed{
\mathfrak S_E(A,B,C)
=
\frac{m_E}{\phi(m_E)}
\sum_{\substack{d\ge1\\(d,mP_E)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
}
\tag{5}
\]

Since `m_E` is squarefree,

\[
\frac{m_E}{\phi(m_E)}
=
\sum_{s\mid m_E}\frac{\mu^2(s)}{\phi(s)},
\]

hence

\[
\boxed{
\mathfrak S_E-1
=
\sum_{\substack{s\mid m_E,\ d\ge1\\(d,mP_E)=1\\(s,d)\ne(1,1)}}
\frac{\mu^2(s)\mu^2(d)c_d(C)}
{\phi(s)\phi(d)^2}.
}
\tag{6}
\]

This ledger is exactly disjoint:

- `s` contains only unconditioned slope primes;
- `d` contains no slope prime and no already-conditioned prime;
- the unique `(s,d)=(1,1)` term is the single flat uniform principal mode.

Thus (6) is an exact arithmetic correction with no local prime counted twice.

A finite diagnostic check independently verified the finite Euler/product version of (5) on several examples.

---

## 4. Exact arithmetic principal term after uniform centering

Let `I_omega` be the exact weighted affine two-giant-prime incidence on cell `omega`. Let `V_{E,omega}` be the matching flat uniform principal model in precisely the same conditioned normalization.

Then, identically,

\[
I_\omega-V_{E,\omega}
=
(\mathfrak S_{E,\omega}-1)V_{E,\omega}
+
(I_\omega-\mathfrak S_{E,\omega}V_{E,\omega}).
\]

Multiplying by the exact physical coefficient and summing gives

\[
\boxed{
\sum_\omega W_\omega(I_\omega-V_{E,\omega})
=
\mathcal M_{\rm arith}^{E}
+
\mathcal R_{\rm SS}^{E},
}
\tag{7}
\]

with

\[
\boxed{
\mathcal M_{\rm arith}^{E}
:=
\sum_\omega
W_\omega
(\mathfrak S_{E,\omega}-1)V_{E,\omega},
}
\tag{8}
\]

and

\[
\boxed{
\mathcal R_{\rm SS}^{E}
:=
\sum_\omega
W_\omega
(I_\omega-
\mathfrak S_{E,\omega}V_{E,\omega}).
}
\tag{9}
\]

If the physical weight does not tensor from the archimedean volume, `W V_E` is interpreted as the corresponding single joint signed weighted volume; no artificial Cauchy/tensorization is inserted.

Equation (7) is the requested exact decomposition into a **signed arithmetic main** and a **singular-series-centered remainder**. It is purely algebraic: no Hardy--Littlewood asymptotic is assumed.

Using (6), the arithmetic main has the explicit mode expansion

\[
\boxed{
\mathcal M_{\rm arith}^{E}
=
\sum_\omega W_\omega V_{E,\omega}
\sum_{\substack{s\mid m_{E,\omega},\ d\ge1\\(d,m_\omega P_{E,\omega})=1\\(s,d)\ne(1,1)}}
\frac{\mu^2(s)\mu^2(d)c_d(C_\omega)}
{\phi(s)\phi(d)^2}.
}
\tag{10}
\]

**Crucial:** G682 does not prove (8) small. The coefficient-blind pointwise positivity of the singular series cannot be promoted to a positive lower bound for the signed/complex physical sum.

---

## 5. New Ramanujan-coordinate truncation

Because `n\in E_omega`, every allowed `d` in (5) is coprime to `n`. Since

\[
C=cn,\qquad c=k/e=O(1),
\]

we have the exact identity

\[
\boxed{c_d(C)=c_d(c)}
\tag{11}
\]

for every allowed d.

Keep the slope-divisor factor `m_E/phi(m_E)` **exact** and truncate only the d-sum:

\[
\mathfrak S_E^{(\le D)}
:=
\frac{m_E}{\phi(m_E)}
\sum_{\substack{d\le D\\(d,mP_E)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}.
\]

For squarefree d, write

\[
g=(d,\operatorname{rad}(c)),\qquad d=gv,\qquad(v,c)=1.
\]

Then

\[
|c_d(c)|=\phi(g),
\qquad
\frac{\mu^2(d)|c_d(c)|}{\phi(d)^2}
=
\frac1{\phi(g)\phi(v)^2}.
\]

Using `v/phi(v)<=tau(v)` on squarefree v and `tau(v)\ll_\varepsilon v^\varepsilon`, one obtains

\[
\boxed{
\sum_{\substack{d>D\\(d,mP_E)=1}}
\frac{\mu^2(d)c_d(C)}{\phi(d)^2}
\ll_{\varepsilon,k}D^{-1+\varepsilon}.
}
\tag{12}
\]

Therefore

\[
\boxed{
\mathfrak S_E
=
\mathfrak S_E^{(\le D)}
+O_{\varepsilon,k}\!\left(
\frac{m_E}{\phi(m_E)}D^{-1+\varepsilon}
\right).
}
\tag{13}
\]

and the signed arithmetic main satisfies

\[
\boxed{
|\mathcal M_{\rm arith}^{E}-
\mathcal M_{\rm arith}^{E,(\le D)}|
\ll_{\varepsilon,k}
D^{-1+\varepsilon}
\sum_\omega
|W_\omega|V_{E,\omega}
\frac{m_{E,\omega}}{\phi(m_{E,\omega})}.
}
\tag{14}
\]

Thus `D=(log N)^B` gives arbitrary prescribed fixed-log accuracy in the **Ramanujan coordinate**, subject to the explicit absolute-mass factor in (14). This does not imply cancellation of the retained low modes.

### Relation to G674's Euler cutoff

G674 independently proves an all-prime Euler cutoff with relative tail

\[
O\!\left(\frac{\log N}{z\log z}+\frac1z\right).
\]

G682's (13) is not a contradiction. It never truncates exceptional slope primes: those are retained exactly inside `m_E/phi(m_E)`. It truncates only the disjoint Ramanujan coordinate, and after the large character prime n is conditioned the remaining argument `c=k/e` is bounded. This is why the d-tail is much cleaner.

---

## 6. Ordered Euler ledger after comparison

Post-freeze comparison also confirms the equivalent exact telescoping representation. Order unconditioned primes `ell_1,ell_2,...` and let

\[
S_0=1,\qquad S_j=\prod_{i\le j}\sigma_{\ell_i}.
\]

Then

\[
\boxed{
\mathfrak S_E-1
=
\sum_{j\ge1}S_{j-1}(\sigma_{\ell_j}-1).
}
\tag{15}
\]

The factor `S_{j-1}` is essential: `sum (sigma_ell-1)` alone misses cross-products and is not an exact compensation.

Equation (15), the divisor/Ramanujan ledger (6), and finite CRT projectors are **alternative representations of the same main**. They must not be added together.

---

## 7. Blind comparison verdict

After the provisional freeze, G682 opened G674/Route336/Route341.

### Exact agreement

The blind derivation independently matches G674 on:

- physical coefficient retention;
- already-conditioned odd-prime set E, including the character modulus when appropriate;
- conditioned singular series;
- divisor/Ramanujan expansion;
- unique uniform `(1,1)` mode;
- signed arithmetic main `(S_E-1)V_E`;
- singular-series-centered remainder `I-S_EV_E`;
- requirement to restore/cancel the arithmetic main before claiming deletion;
- separation from the `k=0` geometric diagonal compensation;
- prohibition on recovering Möbius/root-number signs after positivity.

Therefore:

\[
\boxed{\textbf{Route336 independent replay gate: PASS.}}
\]

G682's Ramanujan-only truncation (12)--(14) is an additional compatible refinement.

---

## 8. What remains open

The exact Stage-A bookkeeping does not prove Stage-A cancellation. In particular, no theorem here establishes

\[
|\mathcal M_{\rm arith}^{E}|
\ll Q_0P(\log N)^{-4-\delta}
\]

for any fixed `delta>0`.

After exact arithmetic centering, the inherited strongest general analytic scale is still

\[
\mathcal R_{\rm SS}^{E}
\ll Q_0P(\log N)^{-4}(\log\log N)^{O(1)}
\]

with the existing normalized-cell/restoration guardrails. The desired Stage-B theorem

\[
|\mathcal R_{\rm SS}^{E}|
\ll Q_0P(\log N)^{-4-\delta}
\]

remains open.

Route335 supplies no algebraic free logarithm: root-number reassembly is exact (`sigma=0`) and the literal-diagonal compensation cannot be reused on the nonzero-k family.

## Classification

| Item | G682 status |
|---|---|
| strict blind fence and frozen provisional | **PASS** |
| exact physical coefficient chronology | **inherited exact / retained** |
| conditioned singular series | **proved exact normalization** |
| no-double-counting divisor/Ramanujan formula | **proved exact identity** |
| arithmetic-main + SS-centered remainder decomposition | **proved exact identity** |
| Ramanujan-coordinate tail `D^{-1+eps}` | **new proved refinement** |
| ordered Euler ladder | **proved exact identity / comparison-confirmed** |
| Route336 core candidate | **STRICT-BLIND DUPLICATE PASS** |
| arithmetic-main smallness | **OPEN** |
| Stage-B extra fixed logarithm | **OPEN** |
| U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

## Bottom line

The correct nonzero-k U1 arithmetic centering is not “subtract the principal mode and hope the rest is fluctuation.” It is the exact signed identity

\[
\boxed{
\sum W(I-V_E)
=
\sum W(S_E-1)V_E
+
\sum W(I-S_EV_E),
}
\]

with every already-conditioned odd local prime removed once and only once from `S_E` and `V_E`, and with the full physical signed/complex coefficient retained before positivity.

G682 independently certifies that bookkeeping and sharpens its analytic implementation by showing that, after conditioning the character modulus, the Ramanujan coordinate alone has an `O(D^{-1+\varepsilon})` tail while the slope-divisor coordinate may be kept exact.

No whole U1 deletion follows. **Goldbach remains OPEN.**
