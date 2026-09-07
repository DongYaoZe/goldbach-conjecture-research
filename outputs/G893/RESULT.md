# G893 RESULT — strict-blind reconstruction of the refined Bado support extension

Date: 2026-09-01  
Target: one adversarial sufficiently large fixed even integer `N` throughout.  
Task mode: **STRICT BLIND before PROVISIONAL**.  
Verdict: **PASS — the repaired-chain refined correction is source-legal on `1/2 < L < 29/50`, and its first crossing with Runbo Li's `1.9728` coefficient is rigorously bracketed by `1.7510558011 < a_* < 1.7510558012`.**  
Goldbach status: **OPEN**.

## 1. Strict-blind fence

This child did **not** read `G856`, `Route408`, or any identified derivative of either before fixing its theorem, support endpoint, coefficient reconstruction, and numerical certificate.

The positive project inputs are all pre-G856 and frozen/hash-valid. In particular, the repaired Proposition `4.5^R` chain from G850/G851 and its standalone repair modules G852--G854 are used exactly as theorem inputs; G798/G801--G807 are used only for pre-existing source/interface facts and comparison diagnostics.

The result below was reconstructed independently from:

1. the hostile-certified repaired Proposition `4.5^R` range;
2. the original Bado local coefficient formulas as already source-audited/transcribed in pre-G856 Bado-axis outputs, together with a fresh current-status check of the August-2026 author preprint;
3. the preserved primary Lichtman source for the distribution theorems;
4. Runbo Li's published fixed-target `1.9728` theorem;
5. a task-owned rigorous interval-arithmetic checker.

No target averaging is introduced.

---

## 2. Inputs that are actually certified

The hostile-certified repaired Proposition `4.5^R` is valid, on compact subranges, for

\[
\frac{21}{50}<\rho<\frac12,
\qquad
\max\{1/9,1-2\rho\}<s<\frac{19}{96},
\tag{2.1}
\]

with anatomy-dependent total modulus level

\[
\ell d\le x^{\vartheta(s)-\eta},
\qquad
\vartheta(s)=
\min\left\{
\frac{1+s}{2},
\frac{32-34s}{39},
\frac{57}{64}-\frac{3s}{2}
\right\}.
\tag{2.2}
\]

G850 constructs this repaired theorem and G851 independently hostilely reconstructs it. G852 closes the two-Heath--Brown-log interface, G853 closes the small-`nu` Type-II endpoint, and G854 closes the AP-specific prime-power deweighting and terminal-survivor cleanup. All are frozen/hash-valid at the G893 gate.

Put

\[
L:=1-\rho.
\tag{2.3}
\]

Thus the **theorem-level** consequence of (2.1) is

\[
\boxed{\frac12<L<\frac{29}{50}.}
\tag{2.4}
\]

This range, rather than an unproved larger algebraic envelope, is the support G893 is permitted to use positively.

---

## 3. Bado's original local correction formula (pre-G856 source-audited transcription)

The pre-G856 source-audited transcription of the current author full text defines

\[
\sigma(L):=\max\left\{\frac19,2L-1\right\},
\tag{3.1}
\]

and

\[
h(u):=
\begin{cases}
0,&u\le2,\\[2mm]
\dfrac{\log(u-1)}u,&2<u\le4.
\end{cases}
\tag{3.2}
\]

The printed local correction is

\[
\Delta(L)
:=4\int_{\sigma(L)}^{19/96}
\frac{
 h(\vartheta(s)/s-1)-h(L/s-1)
}{s^2}\,ds,
\tag{3.3}
\]

with an empty integral interpreted as zero. The local bad-pair coefficient is

\[
\boxed{\frac4L-\Delta(L).}
\tag{3.4}
\]

The manuscript only states Proposition 5.3 with the extra numerical cap

\[
L\le\frac{125}{221},
\tag{3.5}
\]

because that is all its hand theorem at `a=221/125` needs. G893 asks whether (3.5) is a true source wall or merely an application cutoff.

It is only an application cutoff.

---

## 4. Exact support extension: `125/221` to `29/50`

### Theorem G893.1 — maximal support inherited from repaired Proposition `4.5^R`

On every compact subinterval

\[
\boxed{\frac12<L<\frac{29}{50},}
\tag{4.1}
\]

Bado's Proposition-5.3 local argument remains source-legal after replacing the printed Proposition 4.5 by the hostile-certified repaired Proposition `4.5^R`. Hence (3.3)--(3.4) hold uniformly there with the same physical sign and the same `o(1)` error structure.

The endpoint `29/50` is maximal **for the currently hostile-certified theorem input**: it is exactly `1-21/50`. No larger `L` is promoted by G893.

### Proof

Fix `1/2<L<29/50` and

\[
\sigma(L)<s<\frac{19}{96}.
\]

First, the favorable interval is nonempty. Indeed

\[
2L-1<\frac4{25}<\frac{19}{96}.
\]

The only nontrivial printed use of the old cap `L<=125/221` is to ensure that the restored anatomy level is larger than the baseline level and that the arguments of `h` stay inside its certified range.

#### 4.1 `vartheta(s)>L`

If

\[
s\le\frac{25}{128},
\]

then the active anatomy branch is

\[
\vartheta(s)=\frac{1+s}{2}.
\]

Since `s>2L-1`,

\[
\frac{1+s}{2}>L.
\tag{4.2}
\]

If

\[
\frac{25}{128}\le s<\frac{19}{96},
\]

then, on this short decreasing branch,

\[
\vartheta(s)\ge\vartheta(19/96)=\frac{19}{32}.
\]

But

\[
\frac{19}{32}-\frac{29}{50}=\frac{11}{800}>0,
\]

so again

\[
\vartheta(s)>L.
\tag{4.3}
\]

Thus the enhanced lower-sieve level genuinely improves the baseline level throughout the entire favorable `s` interval.

#### 4.2 `vartheta(s)>3s`

This is the same source inequality already used in the repaired chain. Branchwise it holds for `s<19/96`; the third branch reaches equality at the excluded endpoint. No new `L`-dependence is introduced.

#### 4.3 Both sieve parameters are at most `4`

For

\[
u_0=L/s-1,
\qquad
u_1=\vartheta(s)/s-1,
\]

the source proof already gives `u_1<=4` for `s>=1/9`.

For `u_0`, if `L<=5/9`, then `sigma(L)=1/9`, so

\[
u_0<9L-1\le4.
\]

If `L>5/9`, then `sigma(L)=2L-1`. At the lower endpoint,

\[
\frac{L}{2L-1}-1=\frac{1-L}{2L-1},
\]

which equals `4` at `L=5/9` and strictly decreases afterwards. Hence `u_0<4` on the open integration interval.

Therefore the same linear-sieve identity

\[
f(u)=2e^\gamma h(u)
\]

is legal for both baseline and restored parameters.

#### 4.4 Sign chronology

The physical one-step Buchstab identity is still

\[
\text{initial term}-\sum_{\ell}\text{positive exposed layers}.
\]

The repaired Proposition `4.5^R` enlarges the admissible lower-sieve level on the exposed layers. This increases a positive lower bound which is already preceded by the outer Buchstab minus sign. Hence the improvement is subtracted and the coefficient is exactly

\[
\frac4L-\Delta(L),
\]

not `4/L+Delta(L)`. No Heath--Brown, Möbius, root-number, or `kappa` sign is reused after an absolute discrepancy norm has erased it.

This proves the extension.

### Why `29/50` is the maximal certified endpoint

The hostile-certified repaired Proposition `4.5^R` is presently a theorem only for `rho>21/50`. Therefore `L<29/50` is the largest support G893 may promote without proving and hostilely re-auditing a new wider version of Proposition `4.5^R`.

There is a larger **algebraic/source-fit ceiling** in the pre-G856 notes: the ordinary transfer reaches `rho>103/256` and the anatomy function has maximum `153/256`. G893 does **not** promote this to local-correction support. It would require a new full-range certification of every repaired one-Buchstab interface, not just principal exponent algebra.

Thus

\[
\boxed{L_{\rm certified}=29/50,}
\qquad
\boxed{153/256\text{ is unpromoted here}.}
\tag{4.4}
\]

**Classification:** `proved_lemma` relative to the hostile-certified repaired Proposition `4.5^R` and its primary theorem inputs.

---

## 5. Re-integrated bad-semiprime coefficient

Let

\[
\tau(a)=\frac{a-1}{a},
\qquad A:=\frac1a.
\]

For every fixed

\[
a>\frac{50}{29},
\tag{5.1}
\]

one has `A<29/50`, so the entire bad-semiprime integration interval is contained in the newly certified correction support. The repaired coefficient is therefore

\[
\boxed{
K_R(a)
=4\bigl(2-a-\log(a-1)\bigr)
-E(a),
}
\tag{5.2}
\]

where

\[
\boxed{
E(a)=\int_{1/2}^{1/a}
\frac{\Delta(L)}{L(1-L)}\,dL.
}
\tag{5.3}
\]

This is no longer a numerical extrapolation for the crossing below `1.768`: the interval up to `1/a` lies strictly inside (4.1).

The physical one-count is unchanged. `r<=q` canonically orients the semiprime complement, the repaired deweighting removes analytic proper prime powers without touching physical prime-square complements, and all endpoint/survivor corrections remain `o(C(N)N/log^2N)` or `O(1)` as in G854.

---

## 6. Exact six-piece reduction in the crossing corridor

The root occurs in the corridor

\[
\frac59<A<\frac{29}{50}.
\tag{6.1}
\]

Put

\[
s_0:=2A-1,
\qquad
x_0:=2-a,
\qquad
C:=\log\frac{A}{1-A}=-\log(a-1),
\]

and

\[
g(x):=\frac{\log((1-2x)/x)}{x(1-x)}.
\]

Reversing the `(L,s)` integrals and, for the baseline subtraction, using `x=s/L`, gives

\[
E(a)=E_+(a)-E_-(a),
\tag{6.2}
\]

with

\[
\begin{aligned}
E_+(a)=&
\int_{1/9}^{s_0}
8\frac{\log((1-3s)/(2s))\log((1+s)/(1-s))}{s(1-s)}\,ds\\
&+C\int_{s_0}^{25/128}
8\frac{\log((1-3s)/(2s))}{s(1-s)}\,ds\\
&+C\int_{25/128}^{19/96}
256\frac{\log((57-224s)/(64s))}{s(57-160s)}\,ds,
\end{aligned}
\tag{6.3}
\]

and

\[
\begin{aligned}
E_-(a)=&
\int_{1/5}^{2/9}
4g(x)\left(\log\frac{9x-1}{1-x}-2+10x\right)\,dx\\
&+\int_{2/9}^{x_0}
4g(x)\left(x-\log(1-x)\right)\,dx\\
&+(C+x_0)\int_{x_0}^{1/3}4g(x)\,dx.
\end{aligned}
\tag{6.4}
\]

The final constant `C+x_0` is important. In the first version of the G893 checker it was accidentally entered as `C` alone. The resulting failed sign assertion exposed the error. The code was corrected **before** any result was promoted. At `a=221/125`, this constant becomes exactly

\[
\log(125/96)+29/125,
\]

which is the independently derived fixed-support constant in the frozen G807 certificate.

Equations (6.3)--(6.4) are exact algebra, not quadrature heuristics.

---

## 7. Rigorous interval certificate for the first crossing

`outputs/G893/CHECKER.py` evaluates (6.3)--(6.4) with:

- exact rational breakpoints;
- `mpmath` interval arithmetic at 80 decimal digits;
- symbolic fourth derivatives from SymPy;
- panelwise Simpson enclosures with the rigorous fourth-derivative remainder;
- 512 panels per smooth piece;
- outward widening of each exact rational derivative panel before interval evaluation.

The two rational endpoints are

\[
a_-:=1.7510558011,
\qquad
a_+:=1.7510558012.
\]

The checker proves

\[
\frac1{a_-}=0.571084027917\ldots<0.58=\frac{29}{50},
\]

and likewise for `a_+`, so both points are strictly inside theorem support.

It obtains

\[
E(a_-)
\in
[0.1680781055301053816\ldots,
 0.1680781055301148213\ldots],
\]

and

\[
K_R(a_-)-1.9728
\in
[3.958227887\times10^{-10},
 3.958322284\times10^{-10}],
\tag{7.1}
\]

which is strictly positive.

At the upper endpoint,

\[
E(a_+)
\in
[0.1680781055104692117\ldots,
 0.1680781055104786513\ldots],
\]

and

\[
K_R(a_+)-1.9728
\in
[-5.171246382\times10^{-10},
 -5.171151985\times10^{-10}],
\tag{7.2}
\]

which is strictly negative.

Thus a crossing lies inside this `10^{-10}`-wide bracket.

---

## 8. Why this is the first and unique crossing

A sign change at two points is not enough by itself; monotonicity is required.

On `2<u<=4`,

\[
h(u)=\frac{\log(u-1)}u
\]

is increasing. Moreover

\[
h(u)\le h(4)=\frac{\log3}{4}<\frac5{18}.
\]

The last inequality follows, for example, from the positive exponential series proving `e^(10/9)>3`.

Since `h>=0`, (3.3) gives uniformly on the certified strip

\[
\Delta(L)
<4\cdot\frac5{18}
\int_{1/9}^{19/96}\frac{ds}{s^2}
=\frac{250}{57}.
\tag{8.1}
\]

But for `L<29/50`,

\[
\frac4L>\frac{200}{29}.
\]

Therefore

\[
\boxed{
\frac4L-\Delta(L)
>
\frac{200}{29}-\frac{250}{57}
=\frac{4150}{1653}>0.
}
\tag{8.2}
\]

Hence the integrand defining `K_R(a)` is strictly positive. As

\[
\tau'(a)=\frac1{a^2}>0,
\]

raising `a` raises the lower integration endpoint and strictly decreases the bad-count coefficient. Thus `K_R(a)` is strictly decreasing throughout the full-support regime `a>50/29`.

Combining monotonicity with (7.1)--(7.2) proves the unique first crossing

\[
\boxed{
1.7510558011<a_*<1.7510558012.
}
\tag{8.3}
\]

The Bado preprint records only an exploratory optimized threshold near `1.7510558`; G893 does **not** use that decimal to obtain (8.3). The rigorous bracket is independently reconstructed.

**Classification:** exact algebra + `finite_verified` rigorous interval integration + proved monotonicity.

---

## 9. Comparison with Runbo Li and theorem consequence

Runbo Li's published fixed-target theorem states

\[
D_{1,2}(N)
\ge
\frac{1233}{625}
C(N)\frac{N}{(\log N)^2},
\qquad
\frac{1233}{625}=1.9728.
\tag{9.1}
\]

G854/G855 supply the repaired one-count, deweighting, endpoint and terminal-survivor bridge. Therefore, for every fixed

\[
a>a_*,
\tag{9.2}
\]

one has `K_R(a)<1.9728`, and the repaired-chain scalar comparison gives a good representation for every sufficiently large even fixed target.

Thus the project may promote the following consequence:

> **Repaired-chain Proposition `(1+a)`:** for every fixed `a>a_*`, where `a_*` satisfies (8.3), every sufficiently large even `N` has a representation
> \[
> N=p+rq,
> \qquad p,q\in\mathbb P,
> \qquad r=1\text{ or }r\in\mathbb P,
> \qquad r\le q^{a-1}.
> \]

A theorem-friendly rational point is, for example, `a=219/125=1.752`, which lies safely above the certified root.

This improves the internally repaired `1.768` endpoint. It remains far weaker than binary Goldbach (`a=1`).

---

## 10. Source/status audit

### Idriss Olivier Bado

*Restricted almost-prime representations in the binary Goldbach problem*, author-uploaded ResearchGate preprint, uploaded 19 Aug 2026.

A fresh 2026-09-01 current-status lookup again located the ResearchGate-indexed August-2026 item as a full-text preprint. The load-bearing `sigma(L)`, `h(u)`, `Delta(L)`, Proposition-5.3 and global-coefficient formulas used here come from pre-G856 source-audited project transcriptions, not from silently treating the current web preprint as an established theorem. No corrected/withdrawn replacement surfaced in the targeted status check.

Bado is **not** used as an established theorem. Its local formulas are audit targets; theorem legality comes from the repaired project chain and primary Lichtman inputs.

### Jared Duker Lichtman

*Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier*, arXiv:2309.08522.

Primary source used locally:

`outputs/G806/sources/lichtman_2309.08522/src/primesAPGold2.tex`

SHA-256:

`8567ad5b272d8e2fbad07db6bccacd6629905f3934d3a5ac03c39fb61abf270e`.

The primary statement of the three-factor convolution estimate, its growing-residue supremum, the divisor-function fallback and the anatomy function were already directly audited in the repaired chain. A fresh 2026-09-01 status lookup located the same arXiv record and no withdrawal/correction affecting these interfaces.

### Runbo Li

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, *Mathematical Reports* 28(78), nos. 1--2 (2026), 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

Primary published PDF:

`outputs/G806/sources/li_2026_published.pdf`

SHA-256:

`bb1acc7e2720360337ffd3e93c56aa4c76289dbe542cc29f72ec8eb6845e8a0e`.

The official journal PDF and current publication metadata state the fixed-target `1.9728` theorem. No correction/retraction affecting the theorem surfaced in the targeted current-status check.

No withdrawn/corrected theorem is used positively.

---

## 11. Provenance and frozen dependency hashes

Selected load-bearing frozen RESULT hashes:

```text
e4cba68cab215c864cf55637cce992abc1ff921121762d80f58bf4ed299442fd  outputs/G798/RESULT.md
38352019420c6c5837286a8692ed228de181c33de5bbaf64e1865f80e622b289  outputs/G801/RESULT.md
e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1  outputs/G802/RESULT.md
1888019c85b1d582687239af7a9aaf6effe1367ab404ffbdcf9739a5d76511f8  outputs/G803/RESULT.md
961494ec8a3c6c659faea692997337030ea95862ea06f08e11f0b8a5b8085dfd  outputs/G807/RESULT.md
0d6ed2dfd8fe9c4889eb60778fdb1ea609b0f417217f789bbe5a2a9da00d23cf  outputs/G806/RESULT.md
ba9606f246a6fddb3dcbb7c2294fcf26db0c0c611f80196c2697caac76fae97c  outputs/G850/RESULT.md
3a12773e7c60147f621f204856dac0af206bc7e659e10b2edef8c54a5d9ea988  outputs/G851/RESULT.md
49fd19b1f440c062e8239f8f30c8db5648803964e20fdd7d9d4c50d386ca388e  outputs/G852/RESULT.md
c1ffd8fb0f53fc5f4ac61a6d4743e43f290818d8eb5fe663373861804a1e181e  outputs/G853/RESULT.md
2211f8c093f1e4d1f1ca2dee1a93b5b80e9c5a3cb50441aa41d07d5e46984345  outputs/G854/RESULT.md
57156d42c5f68d70481eac6ead89021f2fedba90b2f261d4d090981b1d57be9a  outputs/G855/RESULT.md
```

Every listed RESULT was read-only and its sidecar matched at the G893 gate.

---

## 12. Claim-status ledger

| claim | G893 status |
|---|---|
| STRICT BLIND relative to G856/Route408 | **PASS** |
| printed `L<=125/221` is a true theorem wall | **REFUTED** |
| correction support extends to every compact `L<29/50` using repaired Prop. `4.5^R` | **proved_lemma** |
| `29/50` is maximal for the currently hostile-certified Prop. `4.5^R` input | **proved_lemma** |
| `153/256` can be used as correction support now | **NO — unpromoted algebraic/source-fit ceiling** |
| physical one-count preserved | **PASS via G854/G855 + exact orientation** |
| Möbius/HB/root-number sign reused after positivity | **NO** |
| exact re-integrated coefficient (5.2)--(5.3) | **proved algebraically** |
| six-piece crossing reduction | **proved algebraically** |
| rigorous crossing bracket | **finite_verified interval certificate** |
| local coefficient positive on certified strip | **proved_lemma**, margin `>4150/1653` |
| crossing is first/unique in full-support regime | **proved_lemma** |
| repaired-chain `(1+a)` for every fixed `a>a_*` | **proved from stated repaired/literature inputs** |
| Bado preprint correct verbatim | **NO / remains REPAIR as written** |
| binary Goldbach | **OPEN** |

---

## Final conclusion

The support restriction that blocked G807's lower optimization was not the actual repaired-theorem boundary. The old number

\[
\frac{125}{221}=0.565610\ldots
\]

was only the endpoint needed by the hand theorem `a=221/125`. Starting strictly blindly from the hostile-certified repaired Proposition `4.5^R` and the original local coefficient formulas, G893 proves the genuine theorem-level extension

\[
\boxed{\frac12<L<\frac{29}{50}.}
\]

This contains the entire bad-semiprime interval at the optimized crossing. Re-integrating the full correction and certifying the six smooth pieces with interval arithmetic gives

\[
\boxed{1.7510558011<a_*<1.7510558012.}
\]

The local coefficient is uniformly positive on the certified strip, so this is the unique first crossing. Consequently the internally repaired chain supports Proposition `(1+a)` for every fixed `a>a_*`, including the convenient rational value `a=1.752`, for all sufficiently large even `N`.

This is a genuine strengthening of the repaired almost-prime representation theorem. It is **not** binary Goldbach.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
