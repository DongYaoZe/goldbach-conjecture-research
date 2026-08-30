# G417 TRACE — blind hostile duplicate of the later-U1 FS Lemma-2.7 map

Date: 2026-08-30
Durable child: `goldbach-g417-260830`
Logical session: `s_49141782a244838b47769015`

## Independence fence

Before the blind checkpoint I read only the task/protocol and the sources explicitly permitted by `tasks/G417.md`:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G417.md`;
- certified Routes153, 156, 158, 162, 170;
- G381 RESULT/TRACE and its retained primary Fouvry--Shparlinski 2011 source;
- the primary Fouvry--Shparlinski PDF itself, visually checked at printed pp.294--296.

I have **not read `outputs/G405/*`, Route172, or any synthesis derived from G405** as of the blind checkpoint below. No Lean/lake and no push.

Child-owned primary-source page renders:

- `fs2011_p294.png` — definition of the double sum and hypotheses (i)--(ii);
- `fs2011_p295.png` — hypotheses (iii)--(iv), Lemma 2.4 context;
- `fs2011_p296.png` — Lemma 2.7 itself.

Primary source: Étienne Fouvry and Igor E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285--314, DOI `10.4064/aa150-3-5`.

## Primary Lemma 2.7 interface

The paper defines

\[
\mathfrak S(a,q,\boldsymbol\beta,L,M,(M_\ell))
=\sum_{1\le \ell\le L\atop(\ell,q)=1}
\left|\sum_{1\le m\le M_\ell\atop(m,q)=1}
\beta_m e_q(a\overline{\ell m})\right|,
\]

where `(a,q)=1`, `1<=M_l<=M`, and `beta_m` is one fixed finite complex sequence. Lemma 2.7, printed p.296, assumes `L,M<=q` and gives

\[
\boxed{
\mathfrak S
\ll \|\boldsymbol\beta\|_\infty q^\varepsilon
\bigl(LM^{1/2}+q^{1/4}L^{1/2}M\bigr).
}
\]

The variable cutoffs `M_l` are part of the literal source interface, so G381's bounded-variation/Abel reduction applies to Lemma 2.7 just as it does to Lemma 2.4.

## Blind primitive U1-type derivation

At the primitive squarefree Route125 root put

\[
Q=N^{1/2},\qquad u=pr\asymp N^\beta,
\qquad P=N^\tau,\qquad R=N^{\beta-\tau}.
\]

I use “U1-type” in the task's later unified sense. Route162 literally introduces the label U1 only in its high-beta finite-shape list, but on `13/24<beta<4/7` the relevant survivor is already the same one-non-tiny template `u=pr`, with a different allowed interval for `p`.

For a deterministic union `G` of theorem-good prime dyadic cells, Route158's exact selector on squarefree `u` is

\[
\kappa(u)1_{\Omega_G(u)>0}
=-2\sum_{p\mid u,\ p\in G}\frac{\kappa(u/p)}{\Omega_G(u)}.
\]

Writing `u=pr` gives the fixed theorem-facing residual coefficient

\[
\beta_r^{(G)}
=\mu^2(r)\frac{\kappa(r)}{1+\Omega_G(r)},
\]

independent of outer `p`, modulus, frequency and numerator, with sup norm `N^{o(1)}`. The exact Route125 analytic factor is retained, not frozen.

After Poisson summation in `f`, the phase is

\[
e_q(Nj\overline{pr}),
\]

and the exact normalized Fourier weight in `r` has polylogarithmic sup norm plus variation on a dyadic `r` cell. Abel summation reduces it to the source's variable `M_l` cutoffs. The outer prime subset may then be enlarged to all integers only after the inner signed absolute value. The artificial `p|r` diagonal has physical size

\[
Q R N^{o(1)}=N^{1/2+\beta-\tau+o(1)}
\]

and is saving throughout the FS27 raw window below.

On the central/macroscopic Route125 share, `F=N^{1-beta+o(1)}` and material nonzero-frequency length

\[
H=Q/F=N^{\beta-1/2+o(1)}.
\]

The Poisson prefactor is `F/Q=H^{-1}`. Restoring `|j|<=HN^eta` therefore costs only `N^eta`; the farther Fourier tail is arbitrarily small by repeated integration by parts. `j=0` is not a Lemma-2.7 input and is outside this attachment.

For one primitive numerator and one q, Lemma 2.7 with `L=P,M=R` gives

\[
P R^{1/2}+q^{1/4}P^{1/2}R.
\]

Summing `q~Q`, then restoring the material frequencies/prefactor, gives

\[
\boxed{T_1\ll QPR^{1/2}N^{o(1)},\qquad
T_2\ll Q^{5/4}P^{1/2}RN^{o(1)}.}
\]

Their N-exponents are

\[
E_1=\frac12+\frac\beta2+\frac\tau2,
\qquad
E_2=\frac58+\beta-\frac\tau2.
\]

Hence the exact raw fixed-power window is

\[
\boxed{
2\beta-\frac34<\tau<1-\beta.
}
\]

It is nonempty exactly for `beta<7/12`. Source lengths are automatic with fixed margin: the upper inequality gives `P<Q`, and the lower inequality gives

\[
\beta-\tau<\frac34-\beta<\frac12,
\]

so `R<Q`.

The pointwise fixed-power margins are

\[
\Delta_1=\frac{1-\beta-\tau}{2},
\qquad
\Delta_2=\frac{\tau-(2\beta-3/4)}{2}.
\]

## Exact later-U1 intersections

Put

\[
a=3\beta-\frac32,\quad
b=\frac32-2\beta,\quad
d=6\beta-\frac{11}{4},
\]

and denote the FS27 lines by

\[
\ell_{27}=2\beta-\frac34,
\qquad u_{27}=1-\beta.
\]

Useful exact comparisons are

\[
\ell_{27}-b=4\beta-\frac94,
\]

so the lower crossing is `beta=9/16`, and

\[
d-u_{27}=7\beta-\frac{15}{4},
\]

while `d=beta` at `beta=11/20`.

### `13/24<beta<11/20`

Route162 one-non-tiny interval: `b<=tau<=d`. Here

\[
\ell_{27}<b<u_{27}<d.
\]

FS27 deletes the entire lower part down to `b` and leaves only the upper collar

\[
\boxed{u_{27}\le\tau\le d,}
\]

of width

\[
\boxed{7\beta-\frac{15}{4}.}
\]

### `11/20<beta<9/16`

Route162 U1-type interval: `b<=tau<=beta`. Here

\[
\ell_{27}<b<u_{27}<\beta.
\]

The only surviving collar is

\[
\boxed{u_{27}\le\tau\le\beta,}
\]

of width

\[
\boxed{2\beta-1.}
\]

### `9/16<beta<4/7`

Now

\[
b<\ell_{27}<u_{27}<\beta.
\]

The surviving collars are

\[
\boxed{b\le\tau\le\ell_{27}}
\quad\text{and}\quad
\boxed{u_{27}\le\tau\le\beta,}
\]

with widths

\[
\boxed{4\beta-\frac94,\qquad 2\beta-1.}
\]

### `4/7<beta<7/12`

Route162's literal U1 shape has the same prime interval `b<=tau<=beta`. The FS27 intersection is algebraically unchanged:

\[
\boxed{\ell_{27}<\tau<u_{27}},
\]

with the same lower and upper collars and widths as in the previous regime. At `beta=7/12`, `ell_27=u_27=5/12` and the strict FS27 window collapses.

At `beta=9/16`, `ell_27=b`; this is the onset of the lower collar. The `4/7` crossing changes the surrounding Route162 anatomy but not the U1-vs-FS27 interval algebra.

## Weakest extra gain on the failing terms

On the upper collar only `T_1=QPR^{1/2}` fails. Its exponent excess is exactly

\[
\boxed{E_1-1=\frac{\tau-(1-\beta)}2.}
\]

Thus a new factor `N^{-gamma}` must have

\[
\gamma>\frac{\tau-(1-\beta)}2
\]

pointwise for a fixed-power closure. The largest required gain over a whole U1 collar is

- `(7 beta-15/4)/2` for `13/24<beta<11/20`;
- `beta-1/2` for every `11/20<beta<7/12` U1 interval.

On the lower collar only `T_2=Q^(5/4)P^(1/2)R` fails. Its exact excess is

\[
\boxed{E_2-1=\frac{(2\beta-3/4)-\tau}{2}.}
\]

Hence the largest gain required uniformly on the lower collar is

\[
\boxed{2\beta-\frac98}
\]

for `beta>9/16`.

At a theorem equality line the fixed-power excess is zero; obtaining `o(N/log N)` there would still require a genuine logarithmic or other saving not present in bare Lemma 2.7.

## Residual-only upper-collar no-go

Suppose an attempted improvement supplies only a residual power gain `R^{-sigma}`. Since `R=N^(beta-tau)`, the upper collar requires

\[
\sigma(\beta-\tau)>
\frac{\tau-(1-\beta)}2.
\]

For `13/24<beta<11/20` this can in principle be met at each fixed beta by a sufficiently large sigma, but the worst required exponent is

\[
\frac{7\beta-15/4}{2(11/4-5\beta)},
\]

which diverges as `beta->11/20-`.

From `beta>11/20` onward Route162 explicitly permits `r=1`, i.e. `tau=beta`. At this atom `R=1`, so every residual-only power gain equals 1, while `T_1` still exceeds the target by the fixed exponent

\[
\boxed{\beta-\frac12>0.}
\]

Therefore a residual-only gain **cannot uniformly close the later U1 upper collar**. Any uniform closure must gain in the prime/modulus/phase structure or delete the `r=1` atom by a separate mechanism.

## Exact numerator-gcd descent

For each material `j`, let `K_j=Nj` (up to the harmless sign),

\[
d=(K_j,q),\qquad q=dq',\qquad K_j=dK'_j.
\]

Since `(pr,q)=1`, exactly

\[
e_q(K_j\overline{pr})=e_{q'}(K'_j\overline{pr}),
\qquad (K'_j,q')=1.
\]

On good descended layers with `P,R<=q'`, summing Lemma 2.7 over `q'~Q/d` gives

\[
\boxed{
d^{-1}QPR^{1/2}+d^{-5/4}Q^{5/4}P^{1/2}R.}
\]

The exact gcd values are divisors of `K_j`, hence only `N^{o(1)}` many, and the negative powers of d are summable. The analytic weight is still the original `q=dq'` Route125 weight, but G381's Abel lemma permits q-dependent bounded-variation weights, so no illegal replacement of the Poisson prefactor or frequency length occurs.

If `q'<X:=max(P,R)`, do not force Lemma 2.7. The number of q' values on an exact d-layer is at most `X`; trivial summation therefore gives, after material-frequency restoration,

\[
\boxed{T_{\rm bad}\ll PR\max(P,R)N^{o(1)}.}
\]

Its exponent is `beta+max(tau,beta-tau)`. In the raw window,

\[
\beta+\tau<1,
\qquad 2\beta-\tau<\frac34,
\]

so the bad descended layers are power-saving. Thus arbitrary numerator descent does not shrink the raw FS27 window.

## Independent analytic squarepart attachment

This section is derived directly, not by transplanting Route162's primitive-root anatomy.

Because `kappa=mu*mu` has local values

\[
\kappa(p)=-2,\qquad \kappa(p^2)=1,\qquad \kappa(p^e)=0\ (e>=3),
\]

every nonzero squarepart layer has a unique decomposition

\[
\boxed{u=s^2v,\qquad s,v\ \text{squarefree},\quad(s,v)=1,\quad \kappa(u)=\kappa(v).}
\]

Put

\[
S=N^\nu,\qquad v=pr,\qquad
P=N^\tau,\qquad R=N^\rho,
\qquad \rho=\beta-2\nu-\tau,
\]

with `0<=nu<=beta/2`. Work on the reciprocal-invertible layer `(s^2pr,q)=1`.

For each fixed s, the phase is

\[
e_q(K_j\overline{s^2}\,\overline{pr}).
\]

The unit `overline{s^2}` does not change the numerator gcd with q, so the same exact descent applies. The residual sequence may include the fixed-s condition `(r,s)=1`; it is still one legal sequence for each s. The exact Route125 weight with `s^2prf` remains bounded-variation in r. Summing the s-family trivially costs `S=N^{nu+o(1)}`.

Hence the two physical FS27 terms become

\[
\boxed{S Q P R^{1/2},\qquad S Q^{5/4}P^{1/2}R.}
\]

Their exponents are

\[
\boxed{E_{1,\nu}=\frac12+\frac\beta2+\frac\tau2,}
\]

\[
\boxed{E_{2,\nu}=\frac58+\beta-\nu-\frac\tau2.}
\]

Thus the squarepart analytic raw window is

\[
\boxed{
2\beta-2\nu-\frac34<\tau<1-\beta,
}
\]

intersected with the physical prime/residual condition

\[
0<\tau<\beta-2\nu.
\]

Equivalently the positive-power tagged cells lie in

\[
\boxed{
\max\left(0,2\beta-2\nu-\frac34\right)
<\tau<
\min\left(\beta-2\nu,1-\beta\right).
}
\]

Squareparts improve only the lower FS27 line (by `2nu`); the upper line `tau<1-beta` is unchanged.

The source lengths are automatic: `P<Q` follows from the upper line, and the lower line gives

\[
\rho=\beta-2\nu-\tau<\frac34-\beta<\frac12.
\]

The artificial `p|r` diagonal now has size

\[
SQR=N^{1/2+\beta-\nu-\tau+o(1)},
\]

and the raw lower line implies its saving because

\[
2\beta-2\nu-\frac34-(\beta-\nu-\frac12)
=\beta-\nu-\frac14>0
\]

for `nu<=beta/2` and `beta>1/2`.

Bad descended-modulus layers are bounded by

\[
S PR\max(P,R)N^{o(1)},
\]

whose P-side exponent is `<1-nu` from the upper line and whose R-side exponent is `<3/4-nu` from the lower line.

A selector may be applied to theorem-good prime divisors of the **squarefree kernel v**, with residual coefficient

\[
\mu^2(r)1_{(r,s)=1}\frac{\kappa(r)}{1+\Omega_G(r)}.
\]

This gives an analytic whole-v attachment for each fixed squarepart cell. It does **not** prove that squarepart survivors have the primitive Route162 U1 shapes: squared primes contribute `2nu` to the total exponent and are not members of the same squarefree selector. No squarepart survivor classification is claimed here.

## Blind checkpoint classification

Before unblinding G405/Route172:

- primary FS Lemma 2.7 interface: `literature`, visually checked;
- primitive U1 raw window and Route162 intersections: `proved_lemma`;
- whole-u selector/weight/frequency restoration: `proved_lemma` from certified Route158 + G381 interface;
- arbitrary numerator descent without window shrink: `proved_lemma`;
- collar widths and exact extra-gain ledger: `proved_lemma`;
- residual-only uniform upper-collar closure: `refuted`, because `r=1` occurs for `beta>11/20`;
- analytic squarepart FS27 attachment: `proved_lemma` on reciprocal-invertible squarepart cells;
- primitive U1 anatomy reused as squarepart survivor classification: **NO**;
- complete H5 / Goldbach: `open`.

`CHECKER.py` independently verifies the rational interval identities, the pointwise gain formulas, exact phase descent on finite moduli, the kappa squarepart decomposition, and squarepart exponent/source-length/bad-descent inequalities.

Goldbach remains OPEN.

## Provisional freeze ledger

- `PROVISIONAL.md` blind checkpoint: frozen `ReadOnly, Archive` before any G405/Route172 read;
- authoritative SHA-256: `142d3a250cd935b4398e166c4022b1ec263000eb93855e307cf8d88f3990dddc`;
- exact byte length: 18,233;
- SHA-256 independently matched PowerShell `Get-FileHash`, `certutil`, and Python `hashlib`;
- `CHECKER.py` reran PASS immediately before freeze;
- blind fence is now legally lifted for G405/Route172 hostile comparison. `PROVISIONAL.md` will not be edited after this point.

---

## Post-unblinding hostile comparison

After the immutable provisional checkpoint above, I read `outputs/G405/{RESULT,TRACE}.md` and `synthesis/PARENT_ROUTE_172_wave10_live_obstruction_map.md`.

### Agreement with G405

The independently frozen G417 provisional agrees with G405 on every task-critical formula:

- primary Lemma-2.7 bound and literal `L,M<=q` source interface;
- primitive raw window `2 beta-3/4<tau<1-beta`;
- crossovers `11/20`, `9/16`, `4/7`, `7/12` and the same U1 intersections;
- upper-collar widths `7 beta-15/4` then `2 beta-1`;
- lower-collar width `4 beta-9/4` after `9/16`;
- exact failing-term excesses `(tau-(1-beta))/2` and `((2beta-3/4)-tau)/2`;
- whole-U1 selector promotion and exact Route125 bounded-variation/frequency restoration;
- no window loss from arbitrary numerator descent;
- squarepart exponents `E1_nu=1/2+beta/2+tau/2`, `E2_nu=5/8+beta-nu-tau/2` and lower-line shift by `2nu`;
- residual-only upper-collar no-go from the genuine `r=1` atom.

No contradiction or missing theorem family was found.

### Additional sharpenings checked after unblinding

G405 records useful normalized sufficient targets. I did not rely on them in the blind provisional, but independently added exact checks to `CHECKER.py`:

- lower collar: a residual factor `R^{-1/6-epsilon}` is uniformly sufficient up to fixed margins below `beta=7/12`; the limiting normalized ratio is exactly `1/6`;
- upper collar: a prime-side factor `P^{-1/7-epsilon}` is uniformly sufficient; the limiting normalized ratio at `beta=tau=7/12` is exactly `1/7`;
- the corresponding raw N-power deficits tend to `1/24` and `1/12` respectively.

The strengthened checker reruns PASS.

### Hostile squarepart comparison

G405's theorem-level squarepart attachment agrees with the independently frozen G417 derivation. G417 additionally records the exact local coefficient decomposition

`kappa(s^2 v)=kappa(v)` for squarefree coprime `s,v`,

the moving `p|r` diagonal bound `S Q R`, and a direct source-bad descended-modulus bound `S P R max(P,R)`. All are saving in the stated analytic window. These are strengthenings/guardrails, not disagreements.

The primitive Route162 U1 survivor list is still **not** promoted to a squarepart survivor classification. Only the analytic tagged-cell attachment is certified here.

### Route172 comparison

Route172 currently labels G405 a candidate whole-U1 attachment requiring hostile duplication. G417 supplies that blind hostile duplicate and finds the candidate mathematically consistent within its stated scope. Parent promotion may therefore use G417 as the missing independent gate, while retaining all collars and the Goldbach-open guardrail.

## Final pre-RESULT classification

- G405 later-U1 FS Lemma-2.7 map: **hostile-confirmed by G417**;
- normalized next-gain targets `R^-1/6` lower / `P^-1/7` upper: **exactly checked**;
- squarepart analytic attachment: **hostile-confirmed, with explicit no-anatomy-transplant guardrail**;
- complete H5 / Goldbach: **OPEN**.

## Final freeze / validation ledger

Final `RESULT.md` was frozen `ReadOnly, Archive` after the full reread and wording cleanup.

Authoritative RESULT SHA-256:

`02b315ff043973d21e832d1dd621233e639c2724568e0746c20f62c6e996e195`

Exact RESULT byte length: `22,449`.

The digest matched independently under PowerShell `Get-FileHash`, Windows `certutil`, and Python `hashlib`, and remained unchanged when the read-only attribute was applied.

The earlier blind `PROVISIONAL.md` remains frozen `ReadOnly, Archive` at:

`142d3a250cd935b4398e166c4022b1ec263000eb93855e307cf8d88f3990dddc`

Child-owned tree at freeze contains exactly these seven files, all under `outputs/G417`:

- `RESULT.md`;
- `TRACE.md`;
- `PROVISIONAL.md`;
- `CHECKER.py`;
- `fs2011_p294.png`;
- `fs2011_p295.png`;
- `fs2011_p296.png`.

Validation immediately before/at freeze:

- `CHECKER.py`: PASS;
- `git diff --check -- outputs/G417`: clean;
- scoped `git status`: only the seven child-owned untracked files above;
- scoped secret scan `outputs/G417/**`: zero findings;
- blind PROVISIONAL read-only/hash integrity: unchanged;
- no Lean/lake command;
- no push/reset/rebase/clean/destructive workspace operation.

Durable child completion was then accepted by LWS:

- child task: `goldbach-g417-260830`;
- durable task status: `completed`;
- completion ref: `file:outputs/G417/RESULT.md#sha256=02b315ff043973d21e832d1dd621233e639c2724568e0746c20f62c6e996e195`;
- legacy task state: `COMPLETED`.

Frozen `RESULT.md` and `PROVISIONAL.md` were not edited during or after this transition. A final post-completion integrity check follows before the logical session is closed.
