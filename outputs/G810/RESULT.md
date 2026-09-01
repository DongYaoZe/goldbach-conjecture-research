# G810 RESULT — Li–Liu `G8` `Sieve-WF` mismatch is real; a legal endpoint `Sieve-WF` repair preserves the `0.0004` constant

Date: 2026-09-01  
Durable logical session: `s_06d9613e1470cda34c6ff116`  
Task: G810 — Li–Liu `G8` `Sieve-WF` hypothesis mismatch and repair audit

## Verdict

**REPAIR.**

G760's reported source-level mismatch is genuine. In the current Li–Liu v2 proof, Section 5.3 reduces `G8` to

\[
G_8\le S(\mathscr B;\mathscr P(N),N^{1/2})+O(N^{1/2})
\tag{0.1}
\]

and then invokes the paper's well-factorable upper linear-sieve Lemma 2.5 (`Sieve-WF`) with

\[
Q=\frac{\sqrt N}{\log^B N}.
\tag{0.2}
\]

But Lemma 2.5 explicitly requires

\[
2\le z\le Q^{1/2}.
\tag{0.3}
\]

If it is applied directly to (0.1), then `z=N^{1/2}`, while

\[
Q^{1/2}=\frac{N^{1/4}}{\log^{B/2}N},
\]

so the displayed hypothesis fails by a power of `N`. Moreover the formal parameter `s=log Q/log z` is `<1`, outside the paper's displayed upper-sieve range `s>=1`. **The printed invocation is invalid as written.**

However, the defect has a clean source-internal repair that is even simpler than replacing the lemma by a standard sieve. Put

\[
z_0:=Q^{1/2}=\frac{N^{1/4}}{\log^{B/2}N}.
\tag{0.4}
\]

Since `z_0<N^{1/2}`, monotonicity of the sifting function gives

\[
S(\mathscr B;\mathscr P(N),N^{1/2})
\le
S(\mathscr B;\mathscr P(N),z_0).
\tag{0.5}
\]

Now apply **the same Lemma 2.5** to the right side, with the same `Q` and with `z=z_0=Q^{1/2}`. Its hypothesis is satisfied at equality and

\[
s=\frac{\log Q}{\log z_0}=2,
\qquad
F(2)=e^\gamma.
\tag{0.6}
\]

Using Li–Liu's own Goldbach sieve normalization

\[
V(z)=2C(N)\frac{e^{-\gamma}}{\log z}(1+O(1/\log z)),
\]

we obtain

\[
XV(z_0)F(2)
=
\frac{4C(N)X}{\log Q}(1+o(1))
=
\frac{8C(N)X}{\log N}(1+o(1)).
\tag{0.7}
\]

Thus the legal endpoint application has **the same limiting leading coefficient** as the paper's displayed `G8` estimate. The same level-`Q` weighted Bombieri–Vinogradov remainder input applies, because `Q` is unchanged. Consequently

\[
G_8\le0.60962(1+o(1))C(N)\frac{N}{\log^2N},
\tag{0.8}
\]

with the same limiting `g8` constant.

The paper's final `4D_{1,1.9}` ledger is `0.00172`, whereas the advertised theorem constant `D>0.0004 C(N)N/log^2N` requires only `4D>0.0016 C(N)N/log^2N`. The repaired `G8` coefficient differs only by `o(1)`, so the fixed `0.00012` headroom remains positive for sufficiently large `N`. Therefore this defect **does not force any loss of the published `0.0004` constant**.

Accordingly:

- printed `G8` application of Lemma 2.5: **FAIL as written**;
- repaired `G8` upper-bound interface: **PASS**;
- source proof interface under audit: **REPAIR**;
- entire Li–Liu paper: **not globally certified by G810**;
- binary Goldbach conjecture: **OPEN**.

---

## 1. Current primary-source status

Primary source inspected directly:

- Jiamin Li and Jianya Liu, *Theorem `(1+1.9)` on the Goldbach Conjecture*, arXiv:2606.05224v2.
- Current arXiv submission history checked on 2026-09-01: v1 submitted 2026-06-01; v2 submitted 2026-08-08; arXiv identifies v2 as the current version and lists no v3.
- Current arXiv HTML still contains the `G8` invocation audited here.
- Preserved primary TeX: `outputs/G745/sources/li_liu_src/1+1.9v2.tex`.
- Rechecked source SHA-256: `819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

The current arXiv page states Theorem 1.1 as

\[
D_{1,1.9}(N)>0.0004\,C(N)\frac{N}{\log^2N}
\]

for every sufficiently large even `N`. No correction or withdrawal superseding v2 was found in the current-source check.

G810 positively uses only statements explicitly present in this current primary source: the sifting-function definition, Lemma 2.2's formula for `F(s)`, Lemma 2.5, the weighted level-`1/2` mean-value input used by the authors in `G8`, the `V(z)` normalization, and the source's PNT evaluation of `X`. No new external theorem is needed for the repair.

---

## 2. Exact reconstruction of the mismatch

Li–Liu Lemma 2.5 states the well-factorable linear sieve under

\[
0<\eta<1/8,
\qquad L=\exp(8\eta^{-3}),
\qquad 2\le z\le Q^{1/2},
\tag{2.1}
\]

with upper bound

\[
S(\mathscr A,\mathscr P,z)
\le
XV(z)\left(F\left(\frac{\log Q}{\log z}\right)+E\right)
+
\sum_{1\le l\le L}\sum_{q\mid P(z)}\lambda_l^+(q)r(\mathscr A,q),
\tag{2.2}
\]

where

\[
E\ll\eta+\eta^{-8}e^K(\log Q)^{-1/3}.
\tag{2.3}
\]

Lemma 2.2 gives

\[
F(s)=\frac{2e^\gamma}{s},
\qquad 1\le s\le3.
\tag{2.4}
\]

Section 5.3 defines

\[
G_8=
\sum_{\substack{N^{3/11}\le p_1\le p_2\le(N/p_1)^{1/2}\\(p_1p_2,N)=1}}
S(\mathscr A_{p_1p_2};\mathscr P(Np_1),p_2)
\]

and after switching writes

\[
G_8\le S(\mathscr B;\mathscr P(N),N^{1/2})+O(N^{1/2}).
\tag{2.5}
\]

It then says Lemma 2.5 is applied with

\[
Q=\frac{\sqrt N}{\log^B N}.
\tag{2.6}
\]

A literal application to (2.5) would have

\[
z=N^{1/2}>Q^{1/2}=\frac{N^{1/4}}{\log^{B/2}N}.
\tag{2.7}
\]

The failure is not merely logarithmic. Also

\[
\frac{\log Q}{\log z}
=1-\frac{2B\log\log N}{\log N}<1,
\tag{2.8}
\]

outside (2.4).

Therefore the exact G760 warning is confirmed.

---

## 3. The legal endpoint repair

The repair uses only monotonicity plus the same lemma.

For any sifting sequence and `z_2>=z_1`,

\[
S(\mathscr B;\mathscr P,z_2)
\le S(\mathscr B;\mathscr P,z_1),
\tag{3.1}
\]

because increasing the sifting threshold can only remove elements.

Keep the source's level

\[
Q=\frac{\sqrt N}{\log^B N}
\]

and define

\[
z_0=Q^{1/2}.
\tag{3.2}
\]

Then (2.5) implies

\[
G_8
\le
S(\mathscr B;\mathscr P(N),z_0)+O(N^{1/2}).
\tag{3.3}
\]

Now Lemma 2.5 applies legally, because `z_0=Q^{1/2}` is exactly its allowed endpoint. Taking the paper's `eta=epsilon`, all its other displayed parameter conditions are unchanged.

The sieve parameter is

\[
s=\frac{\log Q}{\log z_0}=2,
\tag{3.4}
\]

so Lemma 2.2 gives

\[
F(2)=e^\gamma.
\tag{3.5}
\]

This is the entire structural repair. No stronger distribution range is introduced.

### Why the leading constant is unchanged

The cancellation is exact at the level of the first-order sieve formula. Li–Liu prove

\[
V(z)
=
2C(N)\frac{e^{-\gamma}}{\log z}
\left(1+O(1/\log z)\right).
\tag{3.6}
\]

Since `log z_0=(1/2)log Q`,

\[
\begin{aligned}
V(z_0)F(2)
&=
2C(N)\frac{e^{-\gamma}}{\frac12\log Q}
\,e^\gamma
\left(1+O(1/\log N)\right)\\
&=
\frac{4C(N)}{\log Q}
\left(1+O(1/\log N)\right).
\end{aligned}
\tag{3.7}
\]

Furthermore

\[
\log Q
=
\frac12\log N-B\log\log N,
\]

so

\[
\frac4{\log Q}
=
\frac8{\log N}\rho_B(N),
\qquad
\rho_B(N)
:=
\left(1-\frac{2B\log\log N}{\log N}\right)^{-1}
=1+o(1).
\tag{3.8}
\]

Thus the repaired main term is

\[
XV(z_0)F(2)
=
\frac{8C(N)X}{\log N}(1+o(1)),
\tag{3.9}
\]

which is precisely the source's intended leading coefficient.

There is a useful general reason for this. In the range `1<=s<=3`,

\[
F(s)=2e^\gamma/s.
\]

Writing `z=Q^{1/s}`, the factor `1/log z=s/log Q` cancels the `1/s` in `F(s)`. Hence the dimension-one upper-sieve first-order main term is constant throughout this initial `F` branch. Choosing the legal endpoint `s=2` therefore costs no fixed constant.

---

## 4. Remainder terms stay within the same level-`Q` input

The repair leaves `Q` unchanged. This is critical: all arithmetic-progression errors continue to live at exactly the same level the source already estimates.

For a rigorous reconstruction, regard the switched object as a finite sequence with multiplicity indexed by admissible pairs `(m,p)`, with

\[
\mathscr M
=
\{m=p_1p_2:
N^{3/11}\le p_1\le p_2\le(N/p_1)^{1/2},
\ (p_1p_2,N)=1\}
\]

and

\[
L_m:=\operatorname{Li}(N/m)-\operatorname{Li}(\varepsilon N/m),
\qquad
X:=\sum_{m\in\mathscr M}L_m.
\tag{4.1}
\]

For squarefree `q` supported on the sifting primes and coprime to `N`, the divisibility condition `q|N-mp` becomes a prime progression when `(q,m)=1`; when `(q,m)>1` its expected main term must be removed. Thus the remainder has the same two pieces as Li–Liu's displayed `R1,R2`:

1. a weighted prime-progression error;
2. a non-coprime `(q,m)>1` correction.

The source's weighted Bombieri–Vinogradov theorem at

\[
q\le Q=\sqrt N/\log^B N
\]

controls the first piece. The lower endpoint `epsilon N/m` simply contributes a second maximal endpoint and changes only an absolute constant. Taking the characteristic function of `M` as the weight gives, for any required fixed logarithmic power after choosing `B`,

\[
R_1^*\ll_A \frac{N}{\log^A N}.
\tag{4.2}
\]

For the second piece, every prime factor of `m in M` is at least `N^{3/11}`. The source's own argument therefore gives

\[
R_2\ll N^{8/11}\log^2N.
\tag{4.3}
\]

Lemma 2.5 has a finite sum over `1<=l<=L`, with `L=exp(8epsilon^{-3})`. For fixed `epsilon`, `L` is fixed with respect to `N`; one can take the weighted-BV logarithmic saving `A` large enough (and then its associated fixed `B`) so that

\[
L(R_1^*+R_2)=o(N/\log^2N).
\tag{4.4}
\]

This is compatible with the paper's very large lower bound on `N` in terms of `epsilon`.

The analytic error from Lemma 2.5 is still

\[
E\ll
\varepsilon+\varepsilon^{-8}e^K(\log Q)^{-1/3},
\tag{4.5}
\]

exactly as before, because `Q` and `eta` have not changed.

Hence the repair introduces no new remainder theorem and no new modulus range.

---

## 5. `g8<=0.60962` survives

The PNT evaluation of `X` in Section 5.3 is independent of the illegal `z` choice:

\[
X
=
\left(1-\varepsilon+O(1/\log N)\right)
\frac{N}{\log N}
\int_2^{8/3}\frac{\log(t-1)}t\,dt.
\tag{5.1}
\]

Combining (3.9), (4.4), and (5.1),

\[
G_8
\le
\left(
8\int_2^{8/3}\frac{\log(t-1)}t\,dt
\right)
(1+o(1))
C(N)\frac{N}{\log^2N}.
\tag{5.2}
\]

The source numerically bounds

\[
g_8
:=8\int_2^{8/3}\frac{\log(t-1)}t\,dt
\le0.60962.
\tag{5.3}
\]

Therefore the repaired statement is

\[
\boxed{
G_8\le0.60962(1+o(1))C(N)\frac{N}{\log^2N}.}
\tag{5.4}
\]

No fixed deterioration of the `0.60962` coefficient occurs.

---

## 6. The final `0.0004` theorem constant survives

Li–Liu's final constant ledger is

\[
59.17103-59.16931=0.00172
\tag{6.1}
\]

on the `4D_{1,1.9}` scale.

The theorem only requires

\[
4D_{1,1.9}(N)
>
0.0016\,C(N)\frac{N}{\log^2N}.
\tag{6.2}
\]

Thus the limiting numerical reserve is

\[
0.00172-0.0016=0.00012.
\tag{6.3}
\]

The repaired `G8` estimate changes its main coefficient only by the factor

\[
\rho_B(N)=1+o(1)
\]

plus the already-allowed sieve errors. Schematically the repaired final coefficient is

\[
0.00172-2g_8(\rho_B(N)-1)+o(1),
\tag{6.4}
\]

which tends to `0.00172`. Hence it is eventually greater than `0.0016`.

As a finite diagnostic only, if the whole `0.00012` reserve were spent solely on relative inflation of `G8`, one would require

\[
\rho_B(N)-1
<
\frac{0.00012}{2(0.60962)}
\approx9.8422\times10^{-5}.
\tag{6.5}
\]

Since `rho_B(N)-1 ->0`, this eventually holds. The proof is the symbolic limiting argument, not this decimal threshold.

`outputs/G810/repair_check.py` and `repair_check.txt` independently reproduce the source ledger and this diagnostic reserve.

---

## 7. What about the standard upper-sieve lemma?

The task specifically asked whether a standard upper linear sieve could repair the bad `Sieve-WF` invocation. Li–Liu do state such a lemma as Lemma 2.3, with

\[
S(\mathscr A,\mathscr P,z)
\le
XV(z)\{F(s)+O(\log^{-1/3}D)\}+R_D,
\qquad s=\frac{\log D}{\log z}.
\]

A naive repair would lower the sifting threshold and take `D=z`, so `s=1`. At the level of the formal main term this also reproduces the same limiting coefficient.

However, Lemma 2.3 carries the additional explicit Mertens-type hypothesis (2.7). Because the Goldbach sifting set is `P(N)={p>2:(p,N)=1}`, verifying that extra hypothesis uniformly in the moving target `N` requires its own bookkeeping for primes dividing `N`. G810 does **not** need to make that route load-bearing, because the endpoint repair in Sections 3–6 uses Lemma 2.5 itself and therefore remains entirely within the assumptions the source already checked for the unconditional Goldbach proof.

So the strongest conclusion is better than “another standard sieve probably fixes it”:

\[
\boxed{\text{the same well-factorable sieve fixes it after one monotonicity step.}}
\]

No external replacement theorem is required.

---

## 8. Nearby `G8` wording that should also be repaired

These observations arose in the independent hostile reconstruction. They are secondary to the requested `z,Q` issue but should not be silently propagated.

### 8.1 The switched `B` is not literally a set of primes

Section 5.3 defines values

\[
b=N-mp
\]

with `m in M` and `p` prime. This definition does not imply that `b` is prime, although the following prose says all `b in B` are prime.

The proof only needs the one-sided statement that every original `G8` configuration with prime Goldbach variable maps into the enlarged switched sequence. Composite switched values are allowed; the upper sieve is precisely meant to remove them.

For clean sieve bookkeeping `B` should be treated as a sequence with multiplicity indexed by `(m,p)`, not as a set that silently collapses duplicate values.

### 8.2 Literal quotient-is-prime reasoning has negligible degenerate cases

The source argues that after extracting `p_1p_2`, any composite residual quotient has a prime factor below `p_2` and is removed by the sieve. Since the sifting set is `P(Np_1)`, a small residual factor can escape if it equals `p_1` or divides `N`.

These exceptions are negligible and can be added explicitly.

- If the small factor is `p_1`, then `p_1^2p_2 | N-p_0`. With `p_1>=N^{3/11}`, trivial progression counting gives
  \[
  \sum_{p_1,p_2}\left(\frac{N}{p_1^2p_2}+1\right)
  =O(N^{8/11}\log^{O(1)}N+N^{2/3})
  =o(N/\log^2N).
  \]
- If a prime `q|N` also divides `N-p_0`, then `q|p_0`; as `p_0` is prime, `q=p_0`. Thus the Goldbach prime is forced to be a prime divisor of `N`, and the remaining factor choices contribute only divisor-function multiplicity `N^{o(1)}`.
- Residual quotient `1` is impossible for large `N`: `N-p_0>=epsilon N`, whereas in this region `p_1p_2<=N^{2/3}`.

So the prime-residual switching statement is valid after an explicit `o(N/log^2N)` exceptional term, even though the source prose states an exact identity more strongly than its printed argument supports.

### 8.3 Section 8 contains a non-load-bearing typo

The later explanatory remarks define `M` with both `m=p_1p_2` and `m>=epsilon N`. But the same `G8` range has `m<=N^{2/3}`, so this is impossible for fixed `epsilon` and sufficiently large `N`. Section 5.3 uses the correct `M` without that lower bound. This is an expository typo in Section 8, not part of the load-bearing calculation.

These local items reinforce the classification **REPAIR rather than PASS** for the printed `G8` interface.

---

## 9. PASS / REPAIR / FAIL table

| item | verdict | reason |
|---|---|---|
| G760 claim that the printed `G8` `Sieve-WF` hypotheses fail | **PASS / verified** | `z=N^{1/2}` but Lemma 2.5 permits only `z<=Q^{1/2}=N^{1/4}/log^{B/2}N` |
| Printed direct application of Lemma 2.5 | **FAIL as written** | explicit hypothesis violation; formal `s<1` |
| Monotonicity step to `z_0=Q^{1/2}` | **PASS** | upper-bound direction is correct |
| Lemma 2.5 at `z_0=Q^{1/2}` | **PASS** | legal endpoint, `s=2`, `F(2)=e^gamma` |
| Remainder interface after repair | **PASS** | same level `Q`; same weighted-BV and non-coprime error estimates |
| Limiting `g8<=0.60962` after repair | **PASS** | `V(Q^{1/2})F(2)=4C(N)/log Q=(8+o(1))C(N)/log N` |
| Published `0.0004` constant survives this defect | **PASS asymptotically** | repaired final coefficient tends to `0.00172>0.0016` on the `4D` scale |
| Standard Lemma 2.3 needed | **NO** | same-Lemma-2.5 endpoint repair is cleaner and avoids its extra hypothesis |
| Printed `G8` proof interface overall | **REPAIR** | invalid direct citation plus minor switching bookkeeping wording require explicit edits |
| Entire Li–Liu v2 theorem certified by G810 | **NO** | G810 audits this `G8` interface, not every `G_i` and every cited theorem |
| Binary Goldbach conjecture | **OPEN** | Li–Liu's `(1+1.9)` theorem does not isolate the binary-prime branch |

---

## 10. Parent-facing reusable conclusion

The G760 caveat can be resolved sharply:

\[
\boxed{
\begin{gathered}
\text{Li--Liu v2 applies `Sieve-WF` illegally to }S(\mathscr B,N^{1/2})\text{ with }Q=\sqrt N/\log^B N.\\
\text{Set }z_0=Q^{1/2}.\text{ Then }S(\mathscr B,N^{1/2})\le S(\mathscr B,z_0),\\
\text{and the same `Sieve-WF` lemma is legal at }z_0=Q^{1/2},\ s=2.\\
V(z_0)F(2)=\frac{4C(N)}{\log Q}=\frac{8C(N)}{\log N}(1+o(1)),\\
\text{so the same }g_8\le0.60962\text{ and the final }0.0004\text{ theorem constant survive.}
\end{gathered}}
\]

Thus this particular source defect is **locally repairable** and should not by itself be used to reject the `(1+1.9)` theorem. Equally, the printed argument should not be promoted to PASS without inserting the monotonicity/endpoint repair and cleaning the nearby switching bookkeeping.

G810 does not certify the remainder of Li–Liu v2 and does not provide branch separation toward binary Goldbach.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
