# G959 RESULT — independent interval certificate for the G901 scalar gain

Date: 2026-09-01
Durable child: `goldbach-g959-260901`
Fixed target convention: one arbitrary adversarial sufficiently large even integer `N`
Goldbach status: **OPEN**

## Executive verdict

**PASS for the requested independent scalar / interval certificate.**

G959 independently reconstructs and outward-interval certifies all three numerical ingredients requested in `tasks/G959.md` without trusting G901 floating diagnostics:

1. the hostile-certified old Route417 coefficient at
   \[
   a=1.7510548=\frac{4377637}{2500000};
   \]
2. the explicit `8 x 8` two-prime correction core used by provisional G901;
3. the final positive coefficient margin below Runbo Li's published `1.9728` lower constant.

The independent results are

\[
\boxed{
K_{417}(1.7510548)-1.9728
\in
[9.1399180113839732413,\,9.1399180412859041058]\times10^{-6}.
}
\tag{959.1}
\]

For the same exact 64 retained rectangles,

\[
\boxed{
E_{2,\mathrm{core}}
\in
[9.7914805870159032554,\,9.7914887716898295501]\times10^{-6}.
}
\tag{959.2}
\]

Thus G901's required lower bound is independently confirmed with room. In particular,

\[
E_{2,\mathrm{core}}>9.7912592109\times10^{-6},
\tag{959.3}
\]

which already gives

\[
\boxed{
1.9728-K_{\mathrm{candidate}}(1.7510548)
>6.51341169614\times10^{-7}>0.
}
\tag{959.4}
\]

Using nearly the full independently certified lower endpoint of the **same** 64 rectangles gives the sharper safe scalar margin

\[
\boxed{
1.9728-K_{\mathrm{candidate}}(1.7510548)
>6.51562545729\times10^{-7}.
}
\tag{959.5}
\]

G959 also answers the requested optimization question. With no larger polytope, no extra Buchstab layer, and no G901 whole-triangle floating estimate, the same 64 rectangles alone give a constant-core crossing satisfying

\[
\boxed{
1.7510547286309<a_{\mathrm{core}}<1.7510547286310.
}
\tag{959.6}
\]

Therefore the explicit point

\[
\boxed{a=1.751054728631}
\tag{959.7}
\]

is safely below the `1.9728` scalar coefficient threshold, **conditional on the candidate G901 source/sign attachment of this scalar correction**. This improves the advertised `1.7510548` point by exactly

\[
\boxed{
1.7510548-1.751054728631
=7.1369\times10^{-8}.
}
\tag{959.8}
\]

The root bracket in (959.6) has width `10^-13`, so (959.7) is the certificate-level optimum of this fixed explicit core at `10^-13` resolution in `a`.

This child does **not** promote Proposition `(1+1.751054728631)`. The current G901 RESULT is unfrozen/provisional, and G959 deliberately does not certify the Lichtman two-prime source geometry, Q1/Q2/Q3 facet assignments, physical one-count, full nested Buchstab sign chronology, or the end-to-end fixed-`N` implication. Those are the independent tasks of G958/G960.

---

## 1. Provenance and claim boundary

### 1.1 Project inputs

G959 read:

- hostile-certified Route417 synthesis, SHA-256
  `557a90ecd99faf02f3a0fb20d11babed9d74206da97b1c0f3e519436901a9389`;
- candidate Route418 synthesis, SHA-256
  `7696be77ab9397beec9e688a5e9daf5083bc5788adb3a83375fe7a4df2dbe7fc`;
- frozen/hash-valid G896 RESULT, SHA-256
  `fab2e49c0e5f92512c08ffe985307e6fe06dbc92c6a1fba01645dc9d5e9a4dcf`;
- current G901 RESULT, SHA-256
  `3226480e5412589ee2bb5623fed8d0f000991e19207ad97185e66d3dc5403264`.

The current `outputs/G901/RESULT.md` is not read-only and has no matching `RESULT.sha256`. It is therefore treated as **provisional planning/candidate evidence only**. G959 uses it only to identify the explicit candidate scalar functional and retained rectangle core that the task asks to audit.

### 1.2 Primary published sources used positively

For the linear-sieve function, G959 read the primary published text of Kaisa Matomäki and Sebastian Zuniga-Alterman, *Weighted sieves with switching*, local text SHA-256

`17a05ccb05624c8e81461c5a172cf12f3616c35c2c692ef7f54dd6c8a13cc407`.

The publication record is current: *Mathematical Proceedings of the Cambridge Philosophical Society* **179** (2025), 351–372, DOI `10.1017/S0305004125000258`. A current check on 2026-09-01 surfaced no correction or withdrawal affecting the linear-sieve formulas used here.

For the comparison constant, G959 read Runbo Li's primary published PDF, SHA-256

`1c0b3b34e42f55f6dde4612def89316bf11c9555eefeac1a27827e12d3292e15`.

Theorem 1.1 states for sufficiently large even fixed `N`

\[
D_{1,2}(N)\ge
1.9728\,C(N)\frac{N}{(\log N)^2}.
\tag{959.9}
\]

The official *Mathematical Reports* PDF remains current on 2026-09-01: **28(78)** (2026), nos. 1–2, 39–61, DOI `10.59277/mrar.2026.28.78.1.2.39`. No correction/retraction affecting (959.9) was surfaced.

G959 uses (959.9) only as the published scalar comparison constant. The final representation implication is not re-audited in this child.

---

## 2. Independent Route417 scalar reconstruction

The frozen Route417/G896 coefficient can be written

\[
K_{417}(a)=4\bigl(2-a-\log(a-1)\bigr)-E(a).
\tag{959.10}
\]

G959 does not import G856/G901 numerical code. It independently reimplements G896's exact reversal of `E(a)` into six smooth one-dimensional integrals.

Put

\[
U=\frac1a,
\qquad
b=2U-1,
\qquad
d=2-a,
\qquad
C=-\log(a-1),
\qquad
C_3=C+d.
\tag{959.11}
\]

In the present neighborhood,

\[
\frac19<b<\frac{25}{128},
\qquad
\frac29<d<\frac13.
\tag{959.12}
\]

Write

\[
E(a)=E_+(a)-E_-(a).
\tag{959.13}
\]

The positive part is

\[
\begin{aligned}
E_+(a)=&
8\int_{1/9}^{b}
\frac{\log((1-3s)/(2s))\log((1+s)/(1-s))}
{s(1-s)}\,ds\\
&+8C\int_b^{25/128}
\frac{\log((1-3s)/(2s))}{s(1-s)}\,ds\\
&+256C\int_{25/128}^{19/96}
\frac{\log((57-224s)/(64s))}{s(57-160s)}\,ds.
\end{aligned}
\tag{959.14}
\]

For

\[
g(s)=\frac{\log((1-2s)/s)}{s(1-s)},
\tag{959.15}
\]

the negative part is

\[
\begin{aligned}
E_-(a)=&
4\int_{1/5}^{2/9}g(s)
\left(\log\frac{9s-1}{1-s}-2+10s\right)ds\\
&+4\int_{2/9}^{d}g(s)
\left(s-\log(1-s)\right)ds\\
&+4C_3\int_d^{1/3}g(s)\,ds.
\end{aligned}
\tag{959.16}
\]

Every integrand is smooth on the closed intervals used at the certified points. Equations (959.10)–(959.16) are the exact scalar object interval-evaluated by G959.

**Classification:** proved project algebra from frozen G896, independently reimplemented numerically here.

---

## 3. Outward interval method

The load-bearing verifier is

`outputs/G959/interval_certificate.py`

with SHA-256

`31670b1f943300a6131ea18e6e7ff49f480e8611b335f51dd35e13b8525ac171`.

The method uses:

- exact Python `Fraction` endpoints and midpoints;
- `mpmath.iv` outward interval arithmetic at 90 decimal digits;
- SymPy-generated fourth derivatives;
- validated Simpson on every exact panel.

For a panel of width `w`, the code encloses the Simpson remainder by

\[
\boxed{
|R|\le
\frac{w^5}{2880}
\sup_{x\in I}|f^{(4)}(x)|.
}
\tag{959.17}
\]

The fourth derivative is interval-evaluated on the entire exact rational panel hull. Every logarithm and arithmetic operation entering a proof bound is interval-valued. Ordinary floating values are used only for harmless printing / sign conversion after the interval endpoint is already separated from zero.

No G901 floating quadrature value is used as an input.

The first attempted run under the Workbuddy Python environment failed because `mpmath` was absent. No numerical conclusion was produced. The existing Anaconda environment (`D:\Program Files\anaconda\python.exe`) with `mpmath 1.3.0` and `SymPy 1.14.0` was used thereafter. No dependency installation was performed.

---

## 4. Primary linear-sieve function and monotonicity

The published linear-sieve equations are

\[
(sF(s))'=f(s-1),\qquad s>3,
\tag{959.18}
\]

\[
(sf(s))'=F(s-1),\qquad s>2,
\tag{959.19}
\]

with

\[
f(s)=\frac{2e^\gamma}{s}\log(s-1),
\qquad 2\le s\le4.
\tag{959.20}
\]

Normalize

\[
\phi(s)=\frac{f(s)}{2e^\gamma},
\qquad
\Phi(s)=\frac{F(s)}{2e^\gamma}.
\tag{959.21}
\]

Since `3 Phi(3)=1`, integration of (959.18) gives for `3<=u<=5`

\[
\boxed{
\Phi(u)=
\frac{1+\displaystyle\int_2^{u-1}\frac{\log(t-1)}t\,dt}{u}.
}
\tag{959.22}
\]

G959 independently interval-certifies the monotonicity needed for the rectangle lower bounds. If

\[
J(u)=\int_2^{u-1}\frac{\log(t-1)}t\,dt,
\]

then the numerator of `Phi'(u)` is

\[
u\frac{\log(u-2)}{u-1}-(1+J(u)).
\tag{959.23}
\]

The verifier partitions `[4,5]` into 256 exact rational intervals. On every interval it upper-bounds the first term on the whole interval and lower-bounds `J` by validated integration from the left endpoint. Every numerator upper bound is strictly negative; the worst reported upper value is approximately

\[
-0.0304111257073076989692<0.
\tag{959.24}
\]

Therefore

\[
\boxed{\Phi'(u)<0\quad(4\le u\le5).}
\tag{959.25}
\]

**Classification:** finite_verified from the primary published DDE.

---

## 5. Exact retained two-prime core

The scalar core identified in provisional G901 lies inside

\[
\mathcal T=
\left\{(s,v):
\frac19\le s\le\frac{147}{1280},
\quad
\frac{1-s}{11}\le v\le\frac{25}{128}-s
\right\}.
\tag{959.26}
\]

On this triangle,

\[
\vartheta(s)=\frac{1+s}{2},
\qquad
\vartheta(s+v)=\frac{1+s+v}{2},
\]

so the candidate two-prime scalar integrand uses

\[
u_0(s,v)=\frac{1-s-2v}{2v},
\qquad
u_1(s,v)=u_0+\frac12.
\tag{959.27}
\]

The full candidate saving is

\[
4\int
\log\frac{1+s}{1-s}
\frac{\Phi(u_0)-\Phi(u_1)}{s v^2}
\,dv\,ds,
\tag{959.28}
\]

but G959 certifies only the explicit retained 64-rectangle subregion, exactly as requested.

Split the `s` range into eight equal rational strips. In each nonempty strip `[s_-,s_+]`, inscribe

\[
\frac{1-s_-}{11}\le v\le\frac{25}{128}-s_+,
\tag{959.29}
\]

and split that interval into eight equal rational rectangles.

On every retained rectangle, `u_0` decreases in both `s` and `v`. Also

\[
4<u_0\le\frac92,
\qquad
u_1\le5.
\tag{959.30}
\]

Using (959.25),

\[
\Phi(u_0)-\Phi(u_0+1/2)
\ge
\Phi(u_{\max})-\Phi(u_{\min}+1/2).
\tag{959.31}
\]

Likewise, the remaining positive factors are bounded in the correct lower direction at rectangle endpoints:

\[
\log\frac{1+s}{1-s}
\ge
\log\frac{1+s_-}{1-s_-},
\tag{959.32}
\]

\[
\frac1s\ge\frac1{s_+},
\qquad
\frac1{v^2}\ge\frac1{v_+^2}.
\tag{959.33}
\]

The exact retained area is

\[
\boxed{
\operatorname{area}(\mathcal R_{64})
=\frac{168259}{31142707200}.
}
\tag{959.34}
\]

This exact rational identity is independently reconstructed and asserted by the verifier.

**Classification:** exact rectangle arithmetic + finite_verified interval evaluation of the scalar functional. Source legality of the rectangles is not asserted by G959.

---

## 6. Independent correction certificate

The outward result for the 64-rectangle sum is

\[
\boxed{
E_{2,\mathrm{core}}
\in
[9.7914805870159032553928296731,\,
 9.7914887716898295500708292544]
\times10^{-6}.
}
\tag{959.35}
\]

This is stronger than the numerical lower bound used in provisional G901. In particular,

\[
\boxed{
E_{2,\mathrm{core}}>9.7912592109\times10^{-6}.
}
\tag{959.36}
\]

The safe rational lower bound in (959.36) is intentionally truncated below the certified interval endpoint. It is sufficient for an independent duplicate of the advertised `a=1.7510548` margin.

For later optimization G959 also fixes

\[
\boxed{
S_{\mathrm{tight}}
=\frac{97914805870159}{10^{19}}
=9.7914805870159\times10^{-6},
}
\tag{959.37}
\]

which is still strictly below the lower endpoint in (959.35).

---

## 7. Independent old coefficient at `a=1.7510548`

At

\[
a=\frac{4377637}{2500000}=1.7510548,
\tag{959.38}
\]

the six-integral outward computation gives

\[
K_{417}(a)
\in
[1.9728091399180113839732413293,
 1.9728091399180412859041058136].
\tag{959.39}
\]

Thus

\[
\boxed{
K_{417}(a)-1.9728
\in
[9.1399180113839732413293448733,\,
 9.1399180412859041058135936355]
\times10^{-6}.
}
\tag{959.40}
\]

So the old hostile-certified Route417 coefficient does indeed miss the `1.9728` comparison at this point, but only by about `9.14e-6`.

This result was obtained independently of G901's coefficient diagnostics.

**Classification:** finite_verified.

---

## 8. Independent positive margin

First reproduce only the strength actually needed by G901. Let

\[
S_{901}
=\frac{97912592109}{10^{16}}
=9.7912592109\times10^{-6}.
\tag{959.41}
\]

By (959.35), `E_core>S_901`. Subtracting the interval (959.40) gives

\[
S_{901}-(K_{417}(a)-1.9728)
\in
[6.5134116961409589419,\,
 6.5134119951602675867]
\times10^{-7}.
\tag{959.42}
\]

Hence

\[
\boxed{
S_{901}-(K_{417}(a)-1.9728)
>6.51341169614\times10^{-7}>0.
}
\tag{959.43}
\]

This independently confirms the sign and scale of provisional G901's reported positive margin.

Using the actual core interval rather than the weaker truncated number gives

\[
E_{2,\mathrm{core}}-(K_{417}(a)-1.9728)
\in
[6.5156254572999914958,\,
 6.5157076030585630874]
\times10^{-7}.
\tag{959.44}
\]

Therefore the same explicit core certifies the sharper scalar statement

\[
\boxed{
E_{2,\mathrm{core}}-(K_{417}(a)-1.9728)
>6.51562545729\times10^{-7}.
}
\tag{959.45}
\]

Subject to the provisional G901 arithmetic/source attachment of the scalar saving, (959.45) is exactly the desired strict coefficient inequality

\[
K_{\mathrm{candidate}}(1.7510548)<1.9728.
\tag{959.46}
\]

---

## 9. Exact endpoint/support checks

At the target point (959.38), exact rational arithmetic gives

\[
\frac{29}{50}-\frac1a
=\frac{1951473}{218881850}>0,
\tag{959.47}
\]

and

\[
\frac2a-1-\frac{147}{1280}
=\frac{153112001}{5603375360}>0.
\tag{959.48}
\]

Thus the old Route417 `L` integration stays strictly inside the repaired source wall and the outer `L` break lies above the complete retained two-prime core. No open endpoint is used by this scalar computation.

---

## 10. Largest safely certified improvement from the same core

The task specifically asks how far the **same explicit core** can be pushed. G959 does not enlarge (959.34); it simply uses the stronger certified rational lower bound (959.37).

Define the constant-core scalar upper coefficient

\[
K_{\mathrm{core}}^{\mathrm{up}}(a)
:=K_{417}(a)-S_{\mathrm{tight}}.
\tag{959.49}
\]

The old Route417 coefficient is strictly decreasing on the legal neighborhood. Indeed, in its unreversed representation

\[
K_{417}(a)
=
\int_{\tau(a)}^{1/2}
\frac{4/(1-\rho)-\Delta(1-\rho)}
{\rho(1-\rho)}\,d\rho,
\tag{959.50}
\]

and the repaired correction satisfies

\[
0\le\Delta(L)
\le\frac{75\log3}{19}
<\frac{200}{29}
<\frac4L
\quad
\left(\frac12\le L<\frac{29}{50}\right).
\tag{959.51}
\]

Thus the integrand is positive while `tau(a)=(a-1)/a` increases strictly. Consequently `K_417(a)` and (959.49) decrease strictly.

The independent tight-root checker

`outputs/G959/refine_root.py`

has SHA-256

`6b50ad7d8899363aac2172a95c109a5021296e09757cb9b391a24bd3777074fb`.

At

\[
a_-=1.7510547286309,
\tag{959.52}
\]

it certifies

\[
K_{417}(a_-)-1.9728-S_{\mathrm{tight}}
\in
[6.0036576637314155750,\,
 6.3026755287427630135]\times10^{-13}>0.
\tag{959.53}
\]

At

\[
a_+=1.7510547286310,
\tag{959.54}
\]

it certifies

\[
K_{417}(a_+)-1.9728-S_{\mathrm{tight}}
\in
[-3.1258284025291967047,\,
 -2.8268105375158264998]\times10^{-13}<0.
\tag{959.55}
\]

Strict monotonicity therefore gives the unique constant-core crossing

\[
\boxed{
1.7510547286309<a_{\mathrm{core}}<1.7510547286310.
}
\tag{959.56}
\]

The explicit point

\[
\boxed{a=1.751054728631}
\tag{959.57}
\]

is therefore safely on the favorable side of the scalar comparison.

The exact improvement relative to G901's advertised point is

\[
\boxed{
1.7510548-1.751054728631
=\frac{71369}{10^{12}}
=7.1369\times10^{-8}.
}
\tag{959.58}
\]

Relative to the hostile-certified old Route417 root bracket lower endpoint `1.7510558011`, (959.57) is lower by

\[
1.072469\times10^{-6}.
\tag{959.59}
\]

At the favorable endpoint (959.57), support is still strict:

\[
\frac{29}{50}-\frac1a
=\frac{780587130299}{87552736431550}>0,
\tag{959.60}
\]

\[
\frac2a-1-\frac{147}{1280}
=\frac{61244902243563}{2241350052647680}>0.
\tag{959.61}
\]

**Interpretation of “largest safely certified.”** Equation (959.56) localizes the crossing generated by the same fixed 64 rectangles to width `10^-13` in `a`. Thus (959.57) is the smallest explicit decimal point presently certified favorable by this fixed-core lower bound at `10^-13` resolution. G959 does not claim that the full source-legal two-prime region, a finer rectangle use, or a third Buchstab layer cannot improve further.

---

## 11. Sign and one-count discipline

This task is deliberately downstream of the source-geometry construction. Its load-bearing object is a nonnegative explicit scalar correction.

At the scalar level the chronology is:

1. start with the hostile-certified old bad-semiprime coefficient `K_417`;
2. provisionally attach the G901 nested-Buchstab improvement as a **single positive saving** `E_2`;
3. subtract that saving once:
   \[
   K_{\mathrm{candidate}}\le K_{417}-E_2.
   \]

G959 never reuses a Möbius, root-number, or physical Buchstab sign after an absolute-value/norm step. It also introduces no new combinatorial representation and therefore no numerical one-count multiplicity by itself.

However, whether the candidate `E_2` is source-legally attached with exactly this sign and one-count is **not** promoted here. The current G901 artifact is provisional; G958 is the hostile source/interface audit, and G960 is the independent end-to-end fixed-`N` gate.

No target average occurs anywhere in G959.

---

## 12. Reproducibility artifacts

Persisted under the child-owned directory:

- `interval_certificate.py`
  - SHA-256 `31670b1f943300a6131ea18e6e7ff49f480e8611b335f51dd35e13b8525ac171`;
- `interval_certificate.txt`
  - SHA-256 `116da8d3f55768b3be1b16903256f8a6159bca411769f01c6a4b08ae4d8c9f8c`;
- `refine_root.py`
  - SHA-256 `6b50ad7d8899363aac2172a95c109a5021296e09757cb9b391a24bd3777074fb`;
- `refine_root.txt`
  - SHA-256 `3be0e86c6985dc183469d6b640980cbf87bc5e2b5e7b01481b6bed0ea6ca482f`.

The main verifier ends with

`G959_INTERVAL_CERTIFICATE=PASS`.

The tight-root refinement ends with

`G959_TIGHT_ROOT_BRACKET=PASS`.

The computation is an interval proof for explicit real integrals. It is not a finite Goldbach search and does not prove an asymptotic theorem by computation alone.

---

## 13. Claim-status ledger

| Statement | Status |
|---|---|
| Exact six-integral Route417 scalar used in G959 | proved project algebra from frozen G896; independently reimplemented |
| Primary formula (959.22) for normalized upper linear-sieve function | literature, primary published source |
| `Phi'(u)<0` on `[4,5]` | finite_verified interval proof |
| Exact 64-rectangle retained area (959.34) | exact arithmetic |
| Core interval (959.35) | finite_verified |
| Old coefficient interval (959.40) at `a=1.7510548` | finite_verified |
| Positive duplicated G901-safe margin (959.43) | finite_verified |
| Sharpened same-core margin (959.45) | finite_verified |
| Tight same-core crossing bracket (959.56) | finite_verified + proved monotonicity |
| Explicit scalar-safe point `a=1.751054728631` | finite_verified for coefficient comparison, conditional on candidate G901 attachment |
| Source legality / Q1-Q2-Q3 two-prime polytope | **not certified by G959; G958 gate** |
| Full nested physical sign and one-count interface | **not certified by G959; G958 gate** |
| Deweighting / survivor / singular-series / fixed-N representation implication | **not certified by G959; G960 gate** |
| Proposition `(1+1.7510548)` or `(1+1.751054728631)` promotion | **not promoted by G959 alone** |
| Binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

The numerical part of G901 survives an independent outward-arithmetic duplicate and is slightly stronger than G901 reported.

At `a=1.7510548`, G959 independently proves

\[
K_{417}(a)-1.9728<9.139918041286\times10^{-6}
\]

while the same explicit 64-rectangle two-prime core satisfies

\[
E_{2,\mathrm{core}}>9.7914805870159\times10^{-6}.
\]

Hence the scalar comparison has a safe margin exceeding

\[
\boxed{6.51562545729\times10^{-7}}.
\]

The same core alone can be pushed to

\[
\boxed{a=1.751054728631},
\]

with the associated constant-core crossing bracketed by

\[
1.7510547286309<a_{\mathrm{core}}<1.7510547286310.
\]

So G901's floating diagnostics are **not** the weak link in the candidate. The remaining promotion burden is genuinely arithmetic/source-theoretic: hostile validation of the two-prime transfer/sign/one-count geometry and then the independent end-to-end fixed-`N` gate.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
