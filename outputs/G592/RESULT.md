# G592 RESULT — blind duplicate of the Route242 residual-gcd-one refinement

Date: 2026-08-31  
Durable child: `goldbach-g592-260831`

## Verdict

**PASS / independent blind duplicate of the repaired Route242 residual-gcd-one refinement. No whole-route closure. Goldbach remains OPEN.**

G592 froze an independent provisional result before reading `outputs/G574/RESULT.md` or `TRACE.md`. The frozen provisional SHA-256 is

`2d0a9d6382bd91ee776c88707f60b9b652b8dd61422eea4d0f93915a03b1d97e`.

The blind calculation proves the central repaired statement.

On the hostile-certified Route242 prescribed-macroscopic-`J` residual component,
\[
r=t_1\cdots t_J,
\qquad
t_j\asymp N^{\sigma_j}L^{O(1)},
\qquad
\sigma_j\ge\sigma_*>0,
\]
with fixed `J` and deterministic one-count support, every off-diagonal prime pair satisfying
\[
(p_1-p_2,r)>1
\]
is fixed-power sparse. Hence, after separately deleting the already power-small diagonal and numerator-gcd layers, the genuinely hard fixed-`r` reciprocal Gram core may impose
\[
\boxed{(p_1-p_2,r)=1.}
\]

G592 also independently certifies the very-close-prime deletion
\[
0<|p_1-p_2|\le G(\log N)^{-B}
\]
with arbitrary prescribed logarithmic saving for sufficiently large fixed `B` on Route242.

The same conclusion is **not** promoted to arbitrary squarefree residuals: without prescribed macroscopic prime factors, a nontrivial residual gcd can be supported on small or merely polylogarithmic divisors, and the divisor-union method does not supply a uniform negative power of `log N`.

After unblinding, G574 agrees with the blind result on the repaired Route242 theorem, the close-prime deletion, the numerator-layer guardrails, and the failure of the arbitrary-squarefree polylog-gcd argument. This discharges the requested duplicate gate for the Route242-specific refinement.

---

## 1. Exact Route242 geometry

Work pointwise in one fixed adversarial even target `N`, on a compact strict beta-cell
\[
K_\beta\Subset(9/16,7/12),
\qquad L=\log N.
\]
Put
\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta,
\]
\[
R=N^\lambda Z,
\qquad
G=N^\nu Z^{-1},
\qquad
1\le Z\le L^C.
\]
The Route242 one-count transition modulus is `q=pr`, where the unique giant prime has `p~G` and the prescribed residual has
\[
\boxed{r=t_1\cdots t_J}
\tag{1.1}
\]
with fixed `J` primes in fixed-positive-power windows
\[
t_j\asymp X_j=N^{\sigma_j}z_j,
\qquad
\sigma_j\ge\sigma_*>0,
\qquad
\prod_jX_j\asymp R.
\tag{1.2}
\]
The polylogarithmic factors `z_j` are absorbed in the prescribed `Z` shell.

A crucial scale fact is
\[
\boxed{
\nu-\lambda=\frac52-4\beta\ge\frac16
}
\tag{1.3}
\]
at the closed hostile endpoints, and strictly larger on a compact interior cell. Hence
\[
R/G\le N^{-1/6+o(1)}.
\tag{1.4}
\]
In particular every selected prime `t_j<=r~R` is below the giant-prime interval by a fixed power. This keeps every Brun--Titchmarsh application uniformly away from its endpoint.

---

## 2. Exact residual-gcd combinatorics

For distinct giant primes `p_1,p_2~G`, squarefreeness and (1.1) give the literal equivalence
\[
\boxed{
(p_1-p_2,r)>1
\iff
\exists j\in\{1,\dots,J\}: t_j\mid p_1-p_2.
}
\tag{2.1}
\]
No divisor expansion and no `N^{o(1)}` estimate is needed.

Because `t_j<<G` by a fixed power, `p_i` cannot equal `t_j` for large `N`; therefore the residue class `p_1 mod t_j` is reduced.

This elementary factorization identity is the structural reason Route242 is radically easier than an arbitrary squarefree residual.

---

## 3. Brun--Titchmarsh gives a fixed-power pair-density gain

G592 directly inspected Montgomery--Vaughan, *The large sieve*, Mathematika 20 (1973), Theorem 2. In the notation of that paper, for `y>k` and `(l,k)=1`,
\[
\pi(x+y;k,l)-\pi(x;k,l)
<
\frac{2y}{\phi(k)\log(y/k)}.
\tag{3.1}
\]

Fix one selected prime `t_j`. For each `p_1~G`, apply (3.1) on the dyadic `p_2` interval with modulus `t_j`. By (1.4),
\[
\log(G/t_j)\asymp L.
\]
Thus
\[
\#\{p_2\asymp G:p_2\equiv p_1\pmod{t_j}\}
\ll
\frac{G}{\phi(t_j)L}.
\tag{3.2}
\]
Also the `k=1` case of the same theorem gives
\[
\#\{p_1\asymp G:p_1\text{ prime}\}\ll G/L.
\tag{3.3}
\]
Consequently
\[
\#\{p_1,p_2\asymp G:p_1\equiv p_2\pmod{t_j}\}
\ll
\frac{G^2}{\phi(t_j)L^2}.
\tag{3.4}
\]
Since `t_j` is prime in a fixed-positive-power window,
\[
\phi(t_j)^{-1}
=N^{-\sigma_j+o(1)}.
\]
Unioning over the fixed `J` slots and using (2.1),
\[
\boxed{
\#\{p_1\ne p_2\asymp G:(p_1-p_2,r)>1\}
\ll_J
G^2L^{-2}N^{-\sigma_*+o(1)}.
}
\tag{3.5}
\]
This is a genuine fixed-power sparsity statement, pointwise in the fixed target and fixed residual.

---

## 4. The Fouvry--Shparlinski factor does not spend the gain back

The directly inspected Fouvry--Shparlinski Lemma 2.1 bounds the short reciprocal sum by a Ramanujan/gcd term plus the square-root term
\[
\boxed{
\tau(c)\tau((b,c))\log(2c)c^{1/2}.
}
\tag{4.1}
\]
In the fixed-`r` Gram off-diagonal,
\[
c=rp_1p_2,
\qquad
b=A(p_1-p_2),
\qquad
A=Nh.
\tag{4.2}
\]

On Route242, `r` has exactly `J` selected prime factors. Hence
\[
\tau(r)=2^J
\]
and every residual gcd divisor has at most `2^J` divisors. These are constants in `N`, not `N^{o(1)}` losses.

The ordinary off-diagonal pair family has cardinality `G^2L^{-2}`. Replacing it by (3.5) therefore improves the square-root part of the pre-root Gram aggregate by
\[
N^{-\sigma_*+o(1)}.
\tag{4.3}
\]
Irving's fixed-`r` Cauchy takes one final square root of this aggregate. Thus on the logarithmically critical branch the bad residual-gcd family gains
\[
\boxed{N^{-\sigma_*/2+o(1)}}
\tag{4.4}
\]
relative to the Route242 critical envelope.

Equivalently, if `C_0` denotes the same fixed restored logarithmic exponent used by Route242, the critical bad-gcd subfamily satisfies schematically
\[
\mathcal T_{J,\,\mathrm{gcd}>1}(Z)
\ll
NZ^{-1/4}L^{C_0-J}N^{-\sigma_*/2+o(1)}
+N^{1-c_\beta}.
\tag{4.5}
\]
In particular it is fixed-power negligible. The precise value of the final positive power is immaterial; no fixed logarithmic restoration cost can cancel (4.4).

---

## 5. Uniformity through numerator-gcd/source layers

The task asks that the reduction survive all source/numerator layers rather than only a primitive shortcut.

G592 directly inspected Irving Lemma 3.2. To remove coefficient support coprimality with the fixed numerator, Irving writes
\[
(l,A)=u,\qquad l=uk,\qquad A=ub,
\]
then
\[
(m,b)=v,\qquad m=vj,\qquad b=cv.
\tag{5.1}
\]
On the critical second branch, replacing lengths `L_I` and `M_I` by `L_I/u` and `M_I/v` changes the size by the exact factor
\[
\boxed{u^{-5/4}v^{-3/2}.}
\tag{5.2}
\]

Under the Route242 map, Irving's first reciprocal variable is the residual `r` and the second is the giant prime.

### 5.1 A selected residual prime divides the material numerator

If
\[
u=(r,A)>1,
\]
then because `r=t_1\cdots t_J`, the integer `u` contains at least one selected prime. Hence
\[
u\ge N^{\sigma_*+o(1)}
\]
and (5.2) already supplies a fixed-power gain
\[
u^{-5/4}\le N^{-5\sigma_*/4+o(1)}.
\tag{5.3}
\]
Thus every critical numerator-gcd branch containing a selected residual prime is power-small before any claim about `(p_1-p_2,r)` is needed.

### 5.2 Primitive residual numerator layer

If `u=1`, all selected primes remain in the residual and the pair-density theorem (3.5) applies verbatim. Therefore a bad residual gcd is again fixed-power negligible.

### 5.3 A giant prime divides the numerator

If the giant prime satisfies `p|A`, then because `p~G=N^{\nu+o(1)}` is a fixed positive power and `|A|=N^{O(1)}` on the material range,
\[
\#\{p\asymp G:p\mid A\}
\le
\frac{\log|A|}{\log G}
=O_{K_\beta}(1).
\tag{5.4}
\]
This replaces a `G/L` prime family by `O(1)` choices and is fixed-power smaller.

### 5.4 Noncritical source branch

Irving's first branch is already uniformly below exponent one in the hostile-certified Route242 ledger. Its weaker `u,v` divisor powers can therefore be absorbed into the inherited fixed-power margin; the only fixed-log-sensitive branch is the second branch treated above.

Hence no numerator/source layer revives a critical nontrivial residual-gcd pair family. This is pointwise in the adversarial target; no target average is used.

The zero/principal mode is not re-proved sectorwise here: G592 concerns the separated nonzero material-frequency Gram packet and leaves the inherited global zero-mode treatment untouched.

---

## 6. The diagonal is separate and fixed-power harmless

The condition `(p_1-p_2,r)>1` is automatic when `p_1=p_2`, so the diagonal must not be hidden inside the off-diagonal gcd deletion.

Its restored exponent is
\[
E_{\rm diag}
=\lambda+\beta+\frac\nu2
=2\beta-\frac14.
\tag{6.1}
\]
Across the hostile endpoints,
\[
E_{\rm diag}(9/16)=7/8,
\qquad
E_{\rm diag}(7/12)=11/12.
\]
Thus
\[
\boxed{E_{\rm diag}<1}
\tag{6.2}
\]
uniformly on every compact strict cell. The diagonal is independently fixed-power negligible.

Combining (3.5), Section 5, and (6.2), the hard off-diagonal core may impose
\[
\boxed{p_1\ne p_2,\qquad (p_1-p_2,r)=1.}
\tag{6.3}
\]
After the fixed-power numerator layers are also removed, one may sharpen this to
\[
\boxed{(A,rp_1p_2)=1.}
\tag{6.4}
\]
so the Fouvry--Shparlinski gcd factor is literally `1` on the corrected primitive hard core.

---

## 7. Independent close-prime arbitrary-log deletion

Fix an arbitrary constant `B>0` and let
\[
\Delta=GL^{-B}.
\]
For each prime `p_1~G`, apply Montgomery--Vaughan Theorem 2 with modulus `1` to an interval of length `O(\Delta)`. Since `B` is fixed,
\[
\log\Delta\asymp L.
\]
Therefore
\[
\#\{p_2\asymp G:0<|p_2-p_1|\le\Delta\}
\ll_B
\frac{G}{L^{B+1}}.
\tag{7.1}
\]
Multiplying by the `O(G/L)` choices for `p_1`,
\[
\boxed{
\#\{p_1,p_2\asymp G:0<|p_1-p_2|\le GL^{-B}\}
\ll_B G^2L^{-B-2}.
}
\tag{7.2}
\]

On the fixed-`J` Route242 residual, the Fouvry--Shparlinski divisor factors are `O_J(1)`. Thus (7.2) gives an extra `L^{-B}` before Irving's final square root and `L^{-B/2}` afterward. For every requested fixed logarithmic accuracy, choose fixed `B` larger than twice the fixed source/restoration budget. Hence
\[
\boxed{
0<|p_1-p_2|\le G L^{-B}
}
\]
is arbitrary-logarithmically negligible on Route242.

No numerical value of the required `B` is invented because the full source logarithmic ledger remains symbolic.

---

## 8. Why arbitrary squarefree residuals are different

The Route242 proof uses one feature that arbitrary squarefree `r` does not have:
\[
\boxed{\min_{p\mid r}p\ge N^{\sigma_*+o(1)}}
\]
on the prescribed component.

For an arbitrary squarefree residual, `(p_1-p_2,r)>1` may be witnessed by a fixed small prime or a merely polylogarithmic divisor. Brun--Titchmarsh then provides only the factor `1/phi(d)`, which may be constant or only polylogarithmic rather than a fixed power.

Likewise, the positive divisor-union estimate
\[
\sum_{\substack{d\mid r\\d\ge D}}\frac1{\phi(d)}
\]
with `D=L^B` cannot safely use a generic `tau(r)=N^{o(1)}` and then reinterpret the result as `L^{-B+o(1)}`. The implication
\[
N^{o(1)}=L^{o(1)}
\]
is false.

Thus G592 proves no arbitrary-squarefree polylog-gcd theorem. The general `L^B` threshold remains open under that architecture; a fixed-power threshold `D=N^\delta` is safe because `D^{-1}N^{o(1)}=N^{-\delta+o(1)}`.

After unblinding, G574 gives a stronger primorial-type example showing that the positive divisor tail itself can be as large as a negative power of `log log N`, reinforcing this guardrail. G592 treats that as post-unblind corroboration, not part of the blind derivation.

---

## 9. Corrected theorem-facing hard Gram core

Choose fixed `B` large enough for the requested logarithmic accuracy. On the hostile-certified Route242 prescribed-macroscopic-`J` component, after the independent deletions above, the unresolved reciprocal Gram core may be restricted to
\[
\boxed{
\begin{gathered}
p_1\ne p_2,\\
|p_1-p_2|>G/L^B,\\
(p_1-p_2,r)=1,\\
(A,rp_1p_2)=1.
\end{gathered}
}
\tag{9.1}
\]

The remaining analytic request is still genuine prime-indexed reciprocal-vector quasi-orthogonality: after charging the fixed source logs, an extra
\[
L^{-2-2\eta}
\]
before Irving's final square root would close the fixed-`r` logarithmic obstruction. G592 does **not** prove that estimate.

Therefore this refinement simplifies the theorem interface but does not close the Route242 transition nucleus.

---

## 10. Blind comparison with G574

The G592 provisional was frozen before G574 was opened. Post-freeze comparison gives substantive agreement.

| Item | Blind G592 | G574 | Verdict |
|---|---|---|---|
| `R<G` with fixed-power room | independently derived | `R/G<=N^{-1/6+o(1)}` | **PASS** |
| nontrivial gcd forces one selected `t_j|p_1-p_2` | independently derived | same | **PASS** |
| BT pair count | `G^2 L^-2 N^-sigma_*+o(1)` | same with `rho_*` | **PASS** |
| fixed-J divisor factors | `O_J(1)` | same | **PASS** |
| all Route242 nontrivial residual gcd pairs power-small | yes | yes | **PASS** |
| hard core may impose gcd one | yes | yes | **PASS** |
| selected residual prime divides numerator | direct `u^-5/4` power gain | inherited Route242 fixed-power safe | **compatible / PASS** |
| giant prime divides numerator | `O(1)` giant primes | same | **PASS** |
| close-prime count | `G^2 L^-B-2` | same | **PASS** |
| close-prime arbitrary-log deletion on Route242 | yes | yes | **PASS** |
| arbitrary-squarefree `L^B` gcd deletion | explicitly rejected | G561 proof refuted; theorem open | **PASS** |
| whole U1/Goldbach | open | open | **PASS** |

The blind duplicate therefore confirms the repaired G574 Route242 statement rather than G561's unrestricted polylog-gcd claim.

---

## 11. Primary-source provenance

Primary sources were inspected directly and copied into `outputs/G592/sources/`.

1. H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119--134, Theorem 2.  
   `montgomery_vaughan_large_sieve.pdf` SHA-256  
   `720058876b871e8d1fef22acb285550a227ae9e3b1bedaa042f6d62f3299e8b9`.
2. A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, Lemma 3.2 proof.  
   `irving1301.6372.txt` SHA-256  
   `2a11e879ce470b9119a0cd1a50ce0c65e758f7d09853d261287d2139c3d10100`.
3. E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Lemma 2.1.  
   `fouvry_shparlinski_2011.txt` SHA-256  
   `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Project inputs used before unblinding include Route242, G550/G556, G527/G528, and the G561/Route246 predecessor formulation. No G574 RESULT/TRACE was read until after `PROVISIONAL.md` was hashed and marked read-only.

---

## 12. Reproducibility and classification

`outputs/G592/checker.py` exactly checks:

- `lambda>0` and `lambda<nu` on rational hostile endpoint/interior tests;
- for squarefree products of selected primes, `gcd(delta,r)>1` iff one selected prime divides `delta`;
- if `(r,A)>1`, the numerator gcd contains one selected residual prime.

Its final run reports

```text
ALL G592 EXACT CHECKS PASSED
gcd-factorization checks: 4000
endpoint exponent checks: lambda < nu throughout tested closure endpoints
```

These finite checks are diagnostic only.

| Claim | G592 classification |
|---|---|
| prescribed-J residual gcd factorization | **proved_lemma** |
| Montgomery--Vaughan BT input | **literature / primary-source checked** |
| Route242 bad-gcd pair count (3.5) | **proved component lemma** |
| fixed-power deletion of all nontrivial residual-gcd off-diagonal pairs | **proved component theorem** |
| numerator/source uniformity | **proved from primary Irving decomposition + hostile-certified Route242 margins** |
| close-prime count (7.2) | **proved component lemma** |
| Route242 close-prime arbitrary-log deletion | **proved component theorem** |
| arbitrary-squarefree `L^B` high-gcd deletion | **not proved / must not be promoted** |
| corrected hard core (9.1) | **proved reduction** |
| extra Gram `L^{-2-2eta}` quasi-orthogonality | **OPEN** |
| whole Route242/U1 transition nucleus | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The Route242 prescribed-macroscopic-`J` structure turns the residual-gcd issue from a delicate divisor-tail question into a finite union of prime congruence conditions. Each nontrivial residual gcd forces congruence modulo a selected fixed-positive-power prime, producing a true fixed-power Brun--Titchmarsh density loss. After numerator and diagonal cleanup, the hard Gram core is genuinely residual-gcd one.

This is a useful hostile-duplicated simplification of the remaining theorem target, not a Goldbach proof.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
