# G910 RESULT — strict-blind beta=4/7 prescribed-J=7 U1 endpoint deletion by direct physical Type II

Date: 2026-09-01  
Durable child: `goldbach-g910-260901`  
Logical session: `s_18e6615d05ad75fc882cfb5e`

## Verdict

\[
\boxed{\textbf{PROVED ENDPOINT COMPONENT DELETION AT }\beta=4/7.}
\]

For the hostile-certified U1 equality packet at one fixed adversarial sufficiently large even target `N`, restricted to a deterministic residual family consisting of exactly seven primes in seven fixed prescribed positive-power windows, the exact endpoint

\[
\boxed{\beta=\frac47}
\]

satisfies

\[
\boxed{
|\mathcal U^{\rm eq}_{J=7,\,\beta=4/7}(N)|
\ll
N(\log N)^{-4+o(1)}
+N^{1-c}(\log N)^C
=o(N/\log N)
}
\tag{910.1}
\]

for fixed `c>0` and fixed `C` after the certified central restoration.

The decisive optimization is simpler than the expected logarithmic Vaughan balance:

> **At the exact endpoint, do not Vaughan-open the giant prime.**

After the allowed pre-fence G815 equality-specific modulus-separation repair, the original physical pair

\[
(r,p),
\qquad r\asymp R,\quad p\asymp G\text{ prime},
\qquad rp\asymp Q_0,
\]

is itself a legal fixed-numerator Irving Type-II packet. Its first Irving branch has fixed power saving `N^{-3/28}`, while its second branch is exactly power-critical. Replaying that second branch from Irving's proof and Fouvry--Shparlinski Lemma 2.1 with all logs visible gives **zero net theorem-facing fixed logarithmic loss**: the `+1/2` hard-von-Mangoldt weighted-Cauchy norm and `+1/2` completion logarithm are exactly canceled by the `-1` giant-prime pair-density factor. The seven prescribed residual primes then contribute `L^{-7+o(1)}`, and the hostile-certified complete linear restoration costs at most `L^3`, leaving `L^{-4+o(1)}`.

Thus the endpoint is not merely `N/L`-critical. It is strictly deleted on this prescribed-seven-window component.

This theorem does **not** cover unrestricted `Omega(r)=7`, does not delete the whole U1 equality packet, does not assert anything new for fixed `beta>4/7`, and is not a proof of binary Goldbach.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]

---

## 1. Strict-blind fence and status of inputs

G910 obeyed its blind fence literally:

\[
\boxed{\text{G817, G859, Route409, and their derivatives were not read or used.}}
\]

The endpoint derivation was reconstructed from certified equality geometry/restoration inputs, primary Irving/Fouvry--Shparlinski sources, the hostile G747 source/interface audit, and the **allowed earlier G815** equality-specific modulus-separation repair.

G772 was opened only after an independent provisional endpoint-positive mechanism had already been derived; it is comparison-only and is not an input to the proof below.

No target average is introduced. No Lean/lake command was used. No push was performed.

---

## 2. Exact endpoint geometry

Put

\[
L=\log N,
\qquad
Q_0=N^{1/2},
\qquad
P=N^\beta.
\]

At the equality geometry,

\[
H=P/Q_0,
\qquad
R=H^2=N^\lambda,
\qquad
\lambda=2\beta-1,
\]

\[
G=Q_0/R=N^\nu,
\qquad
\nu=\frac32-2\beta,
\qquad
\lambda+\nu=\frac12.
\tag{910.2}
\]

At

\[
\beta=\frac47,
\]

this becomes

\[
\boxed{
P=N^{4/7},
\quad H=N^{1/14},
\quad R=N^{1/7},
\quad G=N^{5/14},
\quad RG=Q_0=N^{1/2}.
}
\tag{910.3}
\]

The hard variable is a prime/von-Mangoldt modulus

\[
n\asymp P,
\]

the deterministic residual is

\[
r=t_1\cdots t_7\asymp R
\]

with each `t_j` prime in a fixed prescribed positive-power window, and the unique physical giant prime is

\[
p\asymp G.
\]

Hostile-certified Route291 gives the weighted one-count mass

\[
\boxed{
\sum_{r\in\mathcal R_7}|a_r|
\ll R L^{-7+o(1)}.
}
\tag{910.4}
\]

Hostile-certified Route301 gives the conservative complete **linear** restoration budget

\[
\boxed{B_{\rm lin,eq}\le3,}
\tag{910.5}
\]

namely one Route125 lift logarithm plus two global arithmetic dyadic families. Its concrete Abel/smooth/material/frequency/gcd implementation has zero additional fixed-log exponent.

---

## 3. Primary source interfaces

### 3.1 Irving

Primary source read directly:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, cached arXiv source

`outputs/G483/sources/irving-src/kloost_paper2.tex`,

SHA-256

`23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`.

For

\[
W_{a,q}
=
\sum_{l\sim L_1}
\sum_{m\sim M_1}
\alpha_l\beta_m
 e_q(a\overline{lm}),
\]

Irving's fixed-numerator Type-II lemma is

\[
\sum_{q\sim Q}|W_{a,q}|
\ll_\varepsilon
\left(1+\frac{a}{L_1M_1Q}\right)^{1/2}
\left(
Q L_1M_1^{1/2}
+Q^{1/2}L_1^{5/4}M_1^{3/2}
\right)(aQ)^\varepsilon.
\tag{910.6}
\]

The printed `N^epsilon` shorthand is **not** used on the power-critical endpoint branch. Its proof is reopened below.

Irving's source Type-I lemma is

\[
\sum_{q\sim Q}|W_{a,q}|
\ll
(L_1M_1+Q^{3/2}L_1)(aQ)^\varepsilon
\tag{910.7}
\]

when the long coefficient is constant, and his prime proof uses Vaughan with `U=V<=x^{1/3}`. These facts are used only to explain why an endpoint Vaughan opening is strategically inferior.

A current arXiv metadata check on 2026-09-01 found arXiv:1301.6372 live; no withdrawal/correction notice surfaced.

### 3.2 Fouvry--Shparlinski

Primary source read directly:

É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, cached text

`outputs/G687/fs2011.txt`,

SHA-256

`ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`.

Their Lemma 2.1 gives an incomplete reciprocal/Kloosterman estimate whose square-root remainder contains explicitly

\[
\boxed{
\tau(c)\tau((b,c))\log(2c)c^{1/2}.
}
\tag{910.8}
\]

The bound is uniform for arbitrary interval endpoints. This is the primary input used to replace Irving's hidden `c^epsilon` on the critical branch.

The current IM PAN publication page for Acta Arithmetica 150 (2011), 285--314, DOI `10.4064/aa150-3-5`, was checked on 2026-09-01; no correction/withdrawal notice surfaced.

---

## 4. Why the endpoint optimization is “no Vaughan opening”

For the original physical factorization use

\[
L_1=R=N^\lambda,
\qquad
M_1=G=N^\nu,
\qquad
L_1M_1=Q_0.
\]

Irving's two power exponents are

\[
E_1
=
\beta+\frac14+\frac\lambda2,
\qquad
E_2
=
\frac\beta2+\frac34-\frac\lambda4.
\tag{910.9}
\]

At `beta=4/7`,

\[
\boxed{
E_1=\frac{25}{28}<1,
\qquad
E_2=1.
}
\tag{910.10}
\]

Thus the physical pair is already exactly on one Type-II endpoint, with the companion branch fixed-power safe.

By contrast, if one Vaughan-opens the giant prime and leaves a Type-I small factor `d<=U`, the dangerous Type-I source term is

\[
P^{3/2}RU.
\tag{910.11}
\]

At the endpoint,

\[
P^{3/2}R=N,
\tag{910.12}
\]

so every fixed `U=N^eta`, `eta>0`, is power-supercritical. A logarithmic `U` converts this to a delicate log tradeoff, but it is unnecessary: after the G815 modulus repair the unopened physical pair already lies in the source-legal Type-II class.

Hence the endpoint optimum is to avoid generating the Type-I branch at all.

---

## 5. Equality-specific modulus separation is legal before the direct Type-II step

G747 correctly observed that Irving does not accept an arbitrary theorem-facing coefficient `gamma_{n,r,p}` depending on its running modulus `n`.

The allowed earlier repair G815 (RESULT SHA-256
`1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099`) returns to the actual one-copy equality packet and proves:

1. deterministic prescribed-window one-count is independent of `n`;
2. `(n,rp)=1` is automatic on the physical scales;
3. for nonzero material `h`, `n|Nh` implies the fixed-target exceptional layer `n|N`;
4. normalized root-number arithmetic has already been exactly reassembled into
   \[
   K_n(x)=e_n(-Nx)+\frac1{n-1};
   \]
5. the hard family is reassembled to genuine prime/von-Mangoldt support;
6. every remaining `n` dependence outside the reciprocal phase is smooth/local and admits exact multidimensional Abel/Stieltjes separation;
7. each Stieltjes atom leaves only an interval factor in `n` and an `n`-independent joint physical pair array, with no approximation error.

Although G815 states its final application after a giant-prime Vaughan split, the separation lemma itself is earlier and simpler on the unopened physical pair: specialize its smooth coordinates to `(n,r,p)` and retain exactly

\[
e_n(-Nh\overline{rp})
\tag{910.13}
\]

as Irving's kernel. The deterministic arithmetic array in `(r,p)` is then independent of the running hard modulus.

The normalized material derivative moment and the concrete G583/G603 Abel ledger give no extra fixed logarithmic exponent beyond (910.5).

This is the exact source-legal interface needed below.

---

## 6. Direct critical Type-II replay with the hard Lambda weight kept honest

Fix one material frequency `h` and one exact Stieltjes/central cell. Suppress only normalized bounded/smooth factors already covered by the Abel restoration. For a fixed residual `r`, write

\[
F_r(n)
=
\sum_{p\asymp G\atop p\ {m prime}}
 b_{r,p}
e_n(-Nh\overline{rp}),
\tag{910.14}
\]

where `b_{r,p}` is the `n`-independent theorem-facing coefficient and has only the fixed-depth normalized `L^{o(1)}` growth permitted by the one-count cell.

The hard family is naturally von Mangoldt weighted. Do **not** replace it by an unweighted prime count and claim a free `1/L`. Instead use weighted Cauchy:

\[
\begin{aligned}
\sum_{n\asymp P\atop n\ {m prime}}
(\log n)|F_r(n)|
&\le
\left(\sum_{n\asymp P\atop n\ {m prime}}\log n\right)^{1/2}
\left(\sum_{n\asymp P\atop n\ {m prime}}(\log n)|F_r(n)|^2\right)^{1/2}\\
&\ll
P^{1/2}L^{1/2}
\left(\sum_{n\asymp P}|F_r(n)|^2\right)^{1/2}.
\end{aligned}
\tag{910.15}
\]

Here Chebyshev gives `sum log n << P` and `log n<=L`. The last sum can retain the required coprimality condition; Fouvry--Shparlinski is formulated for it. Abel/Stieltjes interval restrictions in `n` are harmless because the source estimate is uniform in endpoints.

Thus the honest hard-`Lambda` cost is exactly

\[
\boxed{L^{1/2}}
\tag{910.16}
\]

at amplitude level on the critical replay.

---

## 7. The diagonal and the fixed-power Irving branch

Expanding the unweighted square in (910.15), the literal `p_1=p_2` diagonal gives, after the hard weighted-Cauchy factor and then the residual one-count mass, the power scale

\[
P R G^{1/2}.
\tag{910.17}
\]

At the endpoint its exponent is

\[
\beta+\lambda+\frac\nu2
=
\frac{25}{28}<1.
\tag{910.18}
\]

Hence the diagonal is fixed-power negligible.

The non-square-root/Ramanujan companion in the Irving/Fouvry--Shparlinski proof is exactly the first Type-II branch of (910.10), also `N^{25/28+o(1)}` after the physical scale substitution. Any fixed logarithmic factors there are harmless.

Therefore only the Fouvry--Shparlinski square-root completion branch can bind.

---

## 8. Explicit off-diagonal completion branch

Take distinct giant primes

\[
p_1,p_2\asymp G.
\]

After the same additive-reciprocity step used in Irving's proof, the incomplete hard-modulus sum has completion modulus

\[
\boxed{c=r p_1p_2}
\tag{910.19}
\]

and numerator proportional to

\[
\boxed{b=Nh(p_1-p_2).}
\tag{910.20}
\]

The divisor factors in (910.8) are completely explicit here.

Because the residual consists of exactly seven squarefree prescribed primes,

\[
\tau(r)=2^7.
\tag{910.21}
\]

For `p_1!=p_2`, neither giant prime divides `p_1-p_2`. Also `p_i>|h|` on the maintained material range. Therefore if a giant prime divides `Nh`, it divides the fixed target `N`. Only `O(1)` such giant primes can occur, and that exceptional subfamily is treated separately by a fixed-power/sparse bound. Outside it,

\[
\boxed{
\tau(c)\tau((b,c))=O_J(1).
}
\tag{910.22}
\]

Thus the critical Fouvry--Shparlinski term is literally

\[
\boxed{O_J(c^{1/2}L).}
\tag{910.23}
\]

No `N^epsilon` is used.

The number of giant-prime pairs in the dyadic box is

\[
\ll \frac{G^2}{L^2}.
\tag{910.24}
\]

Since

\[
c^{1/2}\asymp R^{1/2}G,
\]

the critical part of the unweighted second moment for fixed `r` is

\[
\boxed{
\sum_{n\asymp P}|F_r(n)|^2_{\rm crit}
\ll
R^{1/2}G^3L^{-1+o(1)}.
}
\tag{910.25}
\]

Now insert the weighted-hard-modulus factor from (910.15). Inside the square this contributes `PL`. Hence

\[
\sum_{n\ {m hard}}(\log n)|F_r(n)|
\ll
P^{1/2}R^{1/4}G^{3/2}L^{o(1)}
\tag{910.26}
\]

on the critical branch.

The fixed-log mechanism is transparent:

- `+1/2` from the hard `Lambda` weighted Cauchy;
- `+1/2` from the explicit completion `log c` after the square root;
- `-1` from the two giant-prime densities after the square root.

Therefore

\[
\boxed{\text{net theorem-facing critical source log}=0.}
\tag{910.27}
\]

---

## 9. The seven-window residual density gives the whole endpoint gain

Now sum (910.26) over the deterministic residual family using (910.4), not Möbius cancellation:

\[
\begin{aligned}
\sum_{r\in\mathcal R_7}|a_r|
P^{1/2}R^{1/4}G^{3/2}
&\ll
P^{1/2}R^{5/4}G^{3/2}L^{-7+o(1)}.
\end{aligned}
\tag{910.28}
\]

The equality geometry gives the exact identity

\[
\boxed{
\frac\beta2+\frac54\lambda+\frac32\nu=1.
}
\tag{910.29}
\]

Indeed at `beta=4/7`, `lambda=1/7`, `nu=5/14`.

Consequently the raw critical endpoint packet is

\[
\boxed{
\mathcal U^{\rm raw}_{7,4/7}
\ll
N L^{-7+o(1)}.
}
\tag{910.30}
\]

No physical sign has been recycled to obtain this density: it is the positive weighted one-count mass of the prescribed family.

---

## 10. Complete restoration

Apply the hostile-certified Route301 linear restoration budget (910.5):

\[
L^3.
\]

The equality-specific G815/G583/G603 exact Abel/Stieltjes separation, weighted material-frequency restoration and gcd states contribute no additional fixed logarithmic exponent in the concrete normalization. The hard-prime interval atoms are already included in (910.15).

Therefore

\[
\boxed{
N L^{-7+o(1)}\cdot L^3
=N L^{-4+o(1)}.
}
\tag{910.31}
\]

This proves the main term in (910.1).

Equivalently, the exact endpoint log ledger is

\[
\boxed{
-7_{\rm prescribed\ residual}
+\frac12_{\rm hard\ Lambda}
+\frac12_{\rm completion}
-1_{\rm giant\ prime\ pair}
+3_{\rm restoration}
=-4.
}
\tag{910.32}
\]

Since `-4<-1`, the margin is three full logarithmic powers beyond the required `N/L` boundary.

---

## 11. Cleanup and chronology

### 11.1 Principal centering

The exact nonprincipal root-number reassembly is

\[
K_n(x)=e_n(-Nx)+\frac1{n-1}.
\]

The `1/(n-1)` correction loses a full hard-modulus factor and is fixed-power below `N/L` after restoration, exactly as in the hostile G747 audit.

### 11.2 Hard prime powers / exceptional hard divisors

The equality hard family is reassembled to von Mangoldt support. Proper hard prime powers are fixed-power smaller in the certified chronology. If the hard prime `n` divides the fixed target `N`, the nonprincipal centered reciprocal component is zero under the exact character identity; in any event at most one such hard prime lies at `P>N^{1/2}`.

### 11.3 Giant-prime proper powers

None are introduced in G910: the giant prime is **not** replaced by `Lambda` and is not Vaughan-decomposed. This removes an entire cleanup layer present in the candidate G721/G772 architecture.

### 11.4 One-count and signs

The deterministic seven-window one-count is retained exactly. The physical Möbius sign `mu(r)` is retained until Irving's opening triangle over `r`; after that positive step G910 uses only the support mass (910.4) and never claims Möbius cancellation. Root-number phases have already been exactly reassembled and are not reused as signs after positivity.

No target averaging occurs anywhere.

---

## 12. What happened to the requested Vaughan optimization?

The task explicitly asked to optimize Vaughan cutoffs. The strict-blind audit finds that the actual optimum is architectural rather than numerical.

If one insists on opening the giant prime, the endpoint Type-I skeleton is

\[
P^{3/2}RU=NU.
\]

A fixed-power `U` fails; a logarithmic `U` forces a delicate balance against the lower Type-II edge. But after G815 repairs the hard-modulus interface, there is no need to create that small synthetic factor in the first place. The original physical `(r,p)` factorization already sits at the exact Type-II boundary, and its boundary logarithms close with a much larger margin.

Thus G910's optimized endpoint prescription is

\[
\boxed{\text{retain the giant prime intact and apply direct physical Type II.}}
\tag{910.33}
\]

This should replace a logarithmic Vaughan-cutoff argument at `beta=4/7` for the prescribed-seven-window component.

No claim is made here that this observation has already been integrated over other residual anatomies or promoted beyond the task endpoint.

---

## 13. Comparison with G772 after the blind derivation

After the mechanism above was independently found, G772 was opened as candidate comparison evidence. G772 also obtained an endpoint deletion by choosing a logarithmic Vaughan parameter. G910 does not import that result.

In particular, G910 corrects one potentially dangerous normalization shortcut: the equality hard family is naturally von Mangoldt weighted, so one should not simply cancel the Fouvry--Shparlinski completion logarithm against an **unweighted** prime-modulus count. The safe calculation is (910.15), which charges `L^{1/2}` from the hard `Lambda` weight. The giant-prime pair density then supplies the compensating `L^{-1}` after the square root, while the explicit completion costs `L^{1/2}`. The net is still zero, but for a different and theorem-facing legal reason.

---

## 14. Diagnostics

`outputs/G910/CHECKER.py` checks with exact rational arithmetic:

\[
\lambda=1/7,
\qquad \nu=5/14,
\]

\[
E_1=25/28,
\qquad E_2=1,
\]

\[
\frac\beta2+\frac54\lambda+\frac32\nu=1,
\]

\[
\beta+\lambda+\nu/2=25/28,
\]

and the final fixed-log ledger

\[
-7+3+\frac12+\frac12-1=-4.
\]

`CHECKER.txt` ends with

```text
G910_DIAGNOSTICS_PASSED
```

The checker is diagnostic only; Sections 4--10 contain the proof.

---

## 15. Claim classification

| Item | G910 status |
|---|---|
| fixed adversarial target, no target average | **PASS** |
| strict blind fence against G817/G859/Route409 derivatives | **PASS** |
| equality scales at beta=4/7 | **hostile-certified input / exact arithmetic** |
| prescribed-seven-window l1 mass `R L^-7+o(1)` | **hostile-certified Route291 input** |
| full linear restoration `<=L^3` | **hostile-certified Route301 input** |
| exact centered reciprocal kernel | **hostile-certified / exact G673-Route335 input** |
| Irving Type-II proof and modulus-independence requirement | **primary source, directly checked** |
| F-S explicit completion logarithm | **primary source, directly checked** |
| equality-specific hard-`n` modulus separation | **proved earlier by allowed G815; specialized here to unopened `(r,p)`** |
| giant-prime Vaughan decomposition needed at endpoint | **NO** |
| direct physical Type-II `E1=25/28`, `E2=1` | **proved exact ledger** |
| hard `Lambda` amplitude loss `L^(1/2)` | **proved by weighted Cauchy + Chebyshev** |
| F-S divisor/gcd cost on J=7 prime support | **O_J(1) apart from one explicit completion log** |
| giant-prime pair-density amplitude gain `L^-1` | **proved by prime count after second-moment expansion** |
| net critical source fixed log | **0** |
| raw endpoint bound | **`N L^-7+o(1)`** |
| fully restored endpoint bound | **`N L^-4+o(1)` plus fixed-power errors** |
| prescribed J=7 beta=4/7 component is `o(N/L)` | **PROVED COMPONENT THEOREM** |
| unrestricted `Omega(r)=7` | **NOT COVERED** |
| fixed beta>4/7 | **NOT CLAIMED** |
| whole U1 equality | **OPEN** |
| binary Goldbach | **OPEN** |

---

## 16. Provenance

Direct primary/current sources:

- Irving primary TeX — `23b836b587bc53733baa04a97f37615cf9c96ad5095e58e7e00642f9ca2f4c8e`;
- Fouvry--Shparlinski cached primary text — `ee518550a217e35647e0a74e8b1dcc57aca96c1b70573013e2d4626e420f9bf6`;
- current arXiv metadata for Irving checked 2026-09-01, no withdrawal/correction surfaced;
- current IM PAN publication record for Fouvry--Shparlinski checked 2026-09-01, no withdrawal/correction surfaced.

Frozen/project evidence used directly includes:

- protocol — `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- Route253 — `43e2a30fb44228aff8979aff6e4cc87e8f4a06928d5aa394546b524bb478c089`;
- Route291 — `d6eba859159655b9aef5df38c9c175a18a751f3367aa1fc9422dc906f17a18e2`;
- Route301 — `a4ab7bbfc7d9932fccb6975177ac4d176247ec023b1a7c6227792cc0123ebf38`;
- Route315 — `73d4847ae3a323cfbe8817df592141ecb0aaa50471918bb4343cd3adf4ba9141`;
- Route335 — `23fbb678664406a11e56480769496c16910031e36268b59924e23c53cff0ae25`;
- G603 RESULT — `be2f902e0fb0f679a983375b9b856cdf2f73c3e13c788ff52b1b60439ab43044`;
- G673 RESULT — `d6d3512db4b8eee38a91c421b6ba19d92fbe327687a1edaf0e4a7bfefaac376e`;
- G747 RESULT — `aeb72105248476edf0e7797958b521a4145756a0c97fca6692184ef8b71fa371`;
- G815 RESULT — `1f1eefde0135d60fc54cc808a6537a4d8d8335046310532979dcaa3cb2b80099`.

G772 was comparison-only after independent derivation and is not used positively.

No forbidden blind artifact was read. No Lean/lake. No push.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
