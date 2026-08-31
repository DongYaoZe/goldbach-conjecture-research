# G551 TRACE — direct fixed-small proper-projector M2 attack

Date: 2026-08-31
Logical session: `s_7f10855e870fab6b5e00eddd`
Task: `tasks/G551.md`

## 0. Protocol / infrastructure

G551 obeyed the task-specific repair fence:

- no Git command;
- no Python command;
- no Python LWS CLI;
- no Lean/lake;
- no push;
- all project writes confined to `outputs/G551/`.

Because the task explicitly forbids the Python LWS CLI, the historical `lws child-bind-session` / `lws child-complete` registry commands are not used. The native Local Shell MCP logical Goal session is used instead. Registry completion, if still required by the parent harness, is deferred and must not be falsely reported as performed.

## 1. Starting algebra

Hostile-certified G535/G517 gives the exact nonprimitive-lift reassembly

\[
\text{all }s>1\text{ conductor lifts}
=-\text{ proper primitive-projector correction}.
\]

For squarefree physical modulus `q=dm`, the proper-projector coordinate is

\[
\mathfrak C_{\rm proper}
=
\sum_{\substack{dm\asymp Q\\m>1}}^{sf}
\frac{\mu(d)\mu(m)}{\phi(m)}
\sum_{h\asymp H}
\sum_{u=p_1p_2\asymp U}
W_{dm,h}(u)
 e_d\!\left(Nh\overline{mu}\right).
\]

The physical `m=1` face is absent from this nonprimitive target. Fix one admissible squarefree `m=m0>1`. Since `m0` is a literal constant,

\[
D:=Q/m_0\asymp Q,
\qquad
\frac{\mu(m_0)}{\phi(m_0)}\asymp_{m_0}1.
\]

Balanced residual-free M2 scales are

\[
Q=N^{1/2},\qquad
H=N^{\beta-1/2},\qquad
P=N^{\beta/2},\qquad
U=P^2=N^\beta=QH,
\qquad 4/7<\beta<7/12.
\]

The fixed component is therefore

\[
\mathfrak C_{m_0}
:=
\sum_{d\asymp D}^{sf}\mu(d)
\sum_{h\asymp H}
\sum_{p_1,p_2\asymp P}
W_{d,h}(p_1,p_2)
 e_d\!\left(Nh\overline{m_0p_1p_2}\right),
\]

up to the fixed coefficient and exact inherited local conditions. The desired theorem-facing deletion is

\[
\mathfrak C_{m_0}\ll_A Q^2H(\log N)^{-A}.
\]

Fixed `m0` alone changes no `N` exponent. Any theorem that previously missed by a fixed positive power cannot cross the wall merely because `Q` became `Q/m0`.

## 2. Mandatory hostile `m0=3`, `N=2^j` test

G535/G517 already proves on `q=3p`, `s=3`, `p>3` prime that the exact selected lift kernel is

\[
-\frac12 e_p(B\overline{3A})-\frac1{2(p-1)}.
\]

Its coefficient magnitude tends to `1/2`. The induced conductor-`p` subspace has rank density tending to `1/2`.

For `N=2^j`, `3` is admissible and no target gcd removes this component. On the prime-conductor slice `d=p`, moreover

\[
\mu(d)=-1
\]

is constant. Therefore:

- `1/phi(3)` is not an asymptotic smallness mechanism;
- low projector rank is false;
- cancellation cannot be justified merely by treating `mu(d)` as a random modulus sign.

This is not a lower bound for the full physical sum: the reciprocal phases may still cancel jointly.

## 3. Direct h-Poisson at fixed m0

This is the main new G551 reduction.

On the retained primitive-numerator layer one has `(Nh,dm0)=1`. In particular `(N,d)=1`; the phase also requires `(m0u,d)=1`.

The condition `(h,d)=1` must be retained. Expand it exactly:

\[
1_{(h,d)=1}=\sum_{c\mid(h,d)}\mu(c).
\]

For a fixed gcd divisor `c`, write

\[
d=cd',\qquad h=ct.
\]

Because the numerator has the same factor `c`, the reciprocal phase descends exactly:

\[
e_{cd'}\!\left(Nct\overline{m_0u}\right)
=e_{d'}\!\left(Nt\overline{m_0u}\right).
\]

The transformed `t` interval has length `H/c`, while

\[
d'\asymp D/c.
\]

Ordinary Poisson summation in the smooth Route125 material-frequency localizer gives

\[
\sum_t W_c(t/(H/c))e_{d'}(At)
=\frac{H}{c}
\sum_{k\equiv A\ (d')}
\widehat W_c\!\left(\frac{(H/c)k}{d'}\right).
\]

Hence the effective dual length is

\[
\boxed{
K:=\frac{d'}{H/c}=\frac{D}{H}\asymp\frac QH,
}
\]

independent of `c`. The congruence is

\[
k\equiv N\overline{m_0u}\pmod{d'},
\]

equivalently

\[
\boxed{
d'\mid N-m_0ku.}
\tag{G551.1}
\]

This retains both prime factors `u=p1 p2`; no semiprime compression theorem has yet been used.

### 3.1 Zero dual frequency

For `k=0`, (G551.1) gives `d'|N`. On the primitive-numerator component `(N,d')=1`, so this is impossible for `d'>1`. The tiny/deep `d'=1` residue is lower-dimensional and below the theorem-facing scale.

Thus there is no fixed-target zero-frequency main term in the critical fixed-m component.

### 3.2 Exact resonance

The divisor-switching resonance is

\[
F:=N-m_0ku=0.
\]

For fixed `m0`, this forces `u|N/m0` and determines `k=N/(m0u)`. Thus there are at most `tau(N)` admissible `(k,u)` pairs before the semiprime/localizer restrictions. Restoring `d` and the Poisson amplitude gives only

\[
O_{m_0}(QH N^{o(1)}),
\]

a factor `Q^{-1+o(1)}` below `Q^2H`.

For the mandatory hostile family `m0=3`, `N=2^j`, the resonance is exactly empty because `3` does not divide `N`.

### 3.3 Nonresonant absolute count is exactly critical

Fix one gcd layer `c` and a dual truncation `|k|\le K_0\le K`. For each `(d',k)`, the divisibility condition places `u` in one reduced residue class modulo `d'`:

\[
u\equiv N(m_0k)^{-1}\pmod{d'}.
\]

Ignoring semiprime support only enlarges the set, so

\[
\#\{u\asymp U:u\equiv b\pmod{d'}\}
\ll U/d'+1
\ll cH+1,
\]

because `U=QH` and `d'~D/c~Q/(m0 c)`.

The family count is therefore

\[
\frac Hc
\cdot \frac Dc
\cdot K_0
\cdot (cH+1).
\]

With `K=D/H`, the main part at `K_0=K` is

\[
\asymp \frac{D^2H}{c}
\asymp_{m_0}\frac{Q^2H}{c},
\]

and the `+1` term is `O(D^2/c^2)`, power-smaller than `Q^2H` because `H` is a positive power on every compact M2 strip. Summing the legal gcd layers costs only divisor/polylogarithmic factors.

Thus

\[
\boxed{
\mathfrak C_{m_0}\ll_{m_0}Q^2H(\log N)^{O(1)}.
}
\tag{G551.2}
\]

This is critical, not a deletion.

More importantly, the same count gives the local-frequency estimate

\[
\boxed{
\mathfrak C_{m_0}(|k|\le K_0)
\ll_{m_0}
Q^2H\frac{K_0}{K}(\log N)^{O(1)}.
}
\tag{G551.3}
\]

Therefore any range

\[
K_0\le K N^{-\eta}
\]

is already fixed-power negligible. The only genuinely critical dual-frequency region is

\[
\boxed{k\asymp K=Q/H.}
\tag{G551.4}
\]

This is a new positive localization of the fixed-m problem.

## 4. Character detection after h-Poisson

Detect (G551.1) multiplicatively. Schematically the nonprincipal character coordinate is

\[
\frac Hc
\sum_{d'\sim D/c}\frac{\mu(d')}{\phi(d')}
\sum_{\chi\bmod d'}^{\chi\ne\chi_0}
\overline{\chi(N)}
K_\chi P_{1,\chi}P_{2,\chi},
\]

where

\[
K_\chi=\sum_{k\asymp K}\alpha_k\chi(k),
\qquad
P_{i,\chi}=\sum_{p_i\asymp P}\beta_i(p_i)\chi(p_i).
\]

The exact product-length identity is

\[
KP^2
=\frac DH\cdot QH
=DQ
\asymp m_0D^2.
\tag{G551.5}
\]

Since `m0` is fixed, the coefficient product has exactly conductor-square length. The generic multiplicative large-sieve/Cauchy ledger is therefore critical. Fully separating the three character polynomials gives no fixed power.

### Principal character

The full Poisson `k` coefficient has zero mean on the dyadic material-frequency packet. Writing `a=(H/c)/d'=H/D=1/K`, Poisson inversion gives

\[
\sum_{k\in\mathbb Z}\widehat W(ak)
=a^{-1}\sum_{n\in\mathbb Z}W(n/a).
\]

Since `W` is supported on a dyadic interval away from zero and `1/a=K` is much larger than that fixed support, the right side is zero for the exact idealized smooth packet; with the standard finite dual truncation the omitted tails are arbitrary-power small. Thus the principal character is not the critical obstruction.

The surviving difficulty is genuinely nonprincipal same-character covariance at the conductor-square product scale.

## 5. Full divisor completion is not a free Möbius cancellation

After h-Poisson one might try to complete

\[
\sum_{d'\mid N-m_0ku}\mu(d').
\]

For the full divisor lattice this is `0` unless `|N-m0ku|=1`. But the physical proper-projector packet contains only a dyadic shell `d'~D/c`, together with squarefree/gcd/localizer restrictions. Completing the missing divisors introduces complementary divisors

\[
e=(N-m_0ku)/d'
\]

of the same polynomial scale (`~Q` in the critical region), so no power-small completion face is obtained. The exact Möbius identity only moves the critical mass to a complementary shell. No whole fixed-m deletion follows.

## 6. Current theorem audits

### 6.1 Direct Fouvry--Shparlinski / Baker

The fixed multiplier `m0` changes only constants. The hostile-certified balanced residual-free two-prime FS ledger remains

\[
E_{semi}=1+\frac{7\beta-4}{8}.
\]

Hence the direct FS theorem misses by

\[
\boxed{N^{(7\beta-4)/8}}
\]

through every strict M2 interior point (approaching `N^{1/96}` at the hostile upper endpoint). Baker/FS prime-specific variants likewise retain the same `N` exponents after a fixed cofactor.

### 6.2 Bettin--Chandee

The inherited BC exponents remain

\[
E_{BC,1}=\frac12+\frac{19}{20}\beta,
\qquad
E_{BC,2}=\frac7{16}+\beta,
\]

both above `1` throughout M2. A fixed `m0` changes no exponent and cannot cross this wall.

### 6.3 Wright 2026 fixed-factor theorem

Wright's Theorem `BCimprovement` explicitly permits a built-in complementary factor `R` in the denominator. Map

\[
M\asymp Q,\quad N_1\asymp U=QH,\quad A\asymp H,
\quad R=m_0=O(1),\quad |\vartheta|\asymp N=Q^2.
\]

The coefficient norm product is `~QH`; `(AMN_1)^{1/2}~QH`; the phase-amplitude factor is constant. On the M2 range the dominant bracket term is `Q^{-1/20+o(1)}`. Thus

\[
\boxed{
\mathcal B_{Wright}
\ll Q^2H^2 Q^{-1/20+o(1)}.
}
\]

Relative to the desired `Q^2H` scale this misses by

\[
\boxed{H Q^{-1/20}=Q^{2\beta-21/20}}.
\]

The exponent is positive throughout M2 (from `13/140` at `beta=4/7` to `7/60` at `beta=7/12`). The special `R`-dependence is useful only when `R` itself grows; at fixed `m0` it is a constant and supplies no new `N` power.

### 6.4 Dong--Robles--Zeindler 2026 bilinear theorem

Compress `u=p1p2` only for the theorem audit and freeze `h`. Use their combined bilinear Kloosterman-fraction theorem with

\[
M\asymp Q,\qquad N_1\asymp U=QH,\qquad b=m_0,\qquad a=Nh\asymp Q^2H.
\]

The L2 norm product is `~Q sqrt(H)`. The theorem gives per `h`

\[
Q^{23/12}H^{5/6+o(1)}.
\]

Restoring `H` material frequencies absolutely gives

\[
Q^{23/12}H^{11/6+o(1)}.
\]

Relative to `Q^2H`, the miss is

\[
\boxed{Q^{-1/12}H^{5/6}}
=Q^{-1/12+(5/6)(2\beta-1)},
\]

which is a positive power throughout M2 (`Q^{1/28}` at `beta=4/7`, `Q^{1/18}` at `beta=7/12`). Hence the new balanced bilinear `1/12` saving does not pay for restoration of the full `h` family. A new h-averaged version would be needed.

### 6.5 Current 2025--26 complete Kloosterman technology

Additive reciprocity gives schematically

\[
e_d(Nh\overline{m_0u})
=e_{m_0u}(-Nh\bar d)\times \text{smooth phase}.
\]

The complete modulus has size

\[
c=m_0u\asymp U=QH.
\]

Completing the `d` interval of length `D~Q/m0` gives dual frequency length

\[
c/D\asymp m_0^2H\asymp H.
\]

Thus the natural complete-Kloosterman family is `H x H`, whereas `H=c^{1-1/(2\beta)+o(1)}` has exponent only about `1/8--1/7` relative to `c`, far below the square-root complete ranges where the strongest Blomer--Pascadi 2026 (`c^{-1/32}` at the square-root critical range) and Pascadi 2025 composite/semiprime (`c^{-1/12}` in the balanced semiprime example) savings attach.

Worse, completing the full `mu(d)` sequence creates the nonseparable full Fourier coefficient array already isolated in Route204/G537. Vaughan-before-completion does expose genuine complete-Kloosterman gains on Type-I pieces, but the rough Type-II corridor survives. No current audited complete-Kloosterman theorem controls the whole fixed-m packet.

## 7. Unequal semiprime splitting

A fixed proper quotient does not eliminate the balanced cell

\[
p_1\asymp p_2\asymp P.
\]

Therefore any theorem that only wins after forcing one prime into a favorable unequal range proves at most a component. The mandatory balanced residual-free cell remains and carries the FS deficit above. Compressing `u` loses the factorization; retaining both primes preserves the structure but leads to the conductor-square character covariance (G551.5).

No whole fixed-m deletion follows from currently audited unequal-splitting theorems.

## 8. Exact weakest fixed-m successor theorem

G551 localizes the live fixed-m problem to the top dual-frequency band (G551.4). A sufficient theorem, preserving the signed modulus family and both primes, is the following.

Let

\[
K=D/H,\qquad D=Q/m_0,\qquad P^2=QH.
\]

For every fixed `A>0`, prove uniformly for fixed admissible squarefree `m0>1` and fixed adversarial even `N` that

\[
\boxed{
\begin{aligned}
\mathcal I_{m_0}(N):={}&
\sum_{k\asymp K}
\sum_{p_1,p_2\asymp P}
\alpha_{k,p_1,p_2}
\sum_{\substack{d\asymp D\\d\mid N-m_0kp_1p_2}}^{sf}
\mu(d)\,W_{d,k,p_1,p_2}\\
&\ll_{A,m_0} Q^2(\log N)^{-A}.
\end{aligned}}
\tag{G551.6}
\]

Here the exact inherited gcd/localizer conditions and the finite gcd layers from Section 3 are retained. The weights have the Route125 bounded-variation/smooth norms.

Multiplication by the outer Poisson amplitude `H` then gives

\[
\mathfrak C_{m_0}\ll_A Q^2H(\log N)^{-A}.
\]

Any fixed-power version

\[
\mathcal I_{m_0}(N)\ll Q^{2-\eta}
\]

is stronger than necessary and also deletes this component.

Equivalent character form: prove a fixed power or arbitrary-log saving in the nonprincipal joint `K x P x P` same-character moment with `KP^2~D^2`, while preserving the outer `mu(d)` weighting. This is a product-sensitive conductor-square covariance theorem, not an ordinary separate-moment large sieve.

The theorem for one or finitely many fixed `m0` values does **not** delete primitive `m=1` M2.

## 9. Source/provenance ledger

Local hashes:

- `tasks/G551.md`: `a984afa278cc556b7f79c88d7631cfa421a1759feaa35d51c8b92bca47a299ba`;
- G535 RESULT: `2f10f721935c34274b86dc8959599b6ece4854da56f048fc72caf29bdc05eff8`;
- G517 RESULT: `7bd1deff406d08178a7c05e2ca2e05e0e2c15a023b3a2aa07bc14636200dc331`;
- Route234: `64ae8bd059f1db1c45c4201f7bf74b02d9d90dd29c1a4d66e75ba32dce522ca7`;
- G493 RESULT: `190070563f96a7a44c7508088fe54b576e0339bfdae746d64ec697e37aeefa20`;
- G537 RESULT: `ec91c1aa00df19d89bb9bdafa767b660e1517b9710c354b2da78618cb88314c3`;
- Wright 2026 cached TeX: `c6a06c2815985f94bb9eafdac9cd02242aced193cf3dd6fa7073bd679db28d7f`;
- Dong--Robles--Zeindler 2026 cached source archive: `614cfbc06261ce6ee27d40aa3090ec8ad9b03e4a36438e83c1d7af98795843a8`;
- Pascadi 2025 cached source archive: `22386753c9e4f43ddaa49b2e43cc97e33dbc4f5bf923a63600ca545bc54ec503`.

Primary/current theorem references inspected in source or via current arXiv metadata:

- Thomas Wright, arXiv:2604.25177, fixed complementary-factor improvement of Bettin--Chandee;
- Anji Dong, Nicolas Robles, Dirk Zeindler, arXiv:2601.00292, bilinear forms with Kloosterman fractions;
- Valentin Blomer and Alexandru Pascadi, arXiv:2607.24311, bilinear forms with complete Kloosterman sums;
- Alexandru Pascadi, arXiv:2511.08445, non-abelian amplification for composite-modulus complete Kloosterman forms;
- inherited Fouvry--Shparlinski / Baker / Bettin--Chandee theorem audits from the hostile-certified project ancestry.

## 10. Research verdict before final result

No current audited theorem produces arbitrary-log or fixed-power deletion of a whole fixed small proper quotient, including `m0=3`.

The positive G551 contribution is instead the legal h-Poisson localization:

\[
\boxed{
\text{fixed-}m\text{ proper projector}
\longrightarrow
\text{top-}k\text{ signed divisor/semiprime incidence},
\quad k\asymp Q/H,
}
\]

with lower dual frequencies already power-small and zero/resonant/principal modes harmless.

The remaining direct-FS power deficit on the balanced semiprime cell is `N^{(7 beta-4)/8}`; more modern fixed-factor/bilinear theorems tested above still miss after the full material-frequency family is restored.

Goldbach remains OPEN.

## Final artifact / deferred-registry record

- RESULT frozen read-only at: 2026-08-31T12:52:50+08:00
- RESULT SHA-256: c90cceecc084ad4452212da6e273d0e92993efdebff8d84606eeff9de6352b22
- Post-freeze digest match: PASS.
- Owned artifact set: TRACE.md, RESULT.md, RESULT.sha256 only.
- Secret scan on outputs/G551/*: PASS, no findings.
- No Git, Python, Python LWS CLI, Lean/lake, or push was used.
- Per 	asks/G551.md, Python-LWS durable registry bind/completion is deliberately deferred while that infrastructure is under repair. Native Local Shell MCP Goal session s_7f10855e870fab6b5e00eddd is the completed work record; parent/harness may reconcile registry bookkeeping later without altering the frozen RESULT.
