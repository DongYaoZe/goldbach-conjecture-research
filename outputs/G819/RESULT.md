# G819 RESULT - U1 Stage-A continuous-shell replacement and low-projective reduction

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g819-260901`  
Logical session: `s_1401bcfc40a4c48ab7e544e1`

## Verdict

\[
\boxed{\textbf{NEW EXACT STAGE-A CONTINUOUS-SHELL REPLACEMENT + LOW-PROJECTIVE REDUCTION; NO FIXED-LOG CLOSURE.}}
\]

G819 applies the successful on-shell philosophy of frozen G776 to the still-open Stage-A fixed-quotient constant projection isolated by frozen G688/G706/G722,

\[
X_c=\sum_{\omega:c_\omega=c}W_\omega\mathcal V_\omega,
\qquad 0\ne c=O(1),
\tag{0.1}
\]

whose required estimate is

\[
|X_c|\ll Q_0P(\log N)^{-4-\delta}
\tag{0.2}
\]

for some fixed `delta>0` at one fixed adversarial even target `N`.

The Stage-B shell-replacement lemma cannot literally be copied: Stage B still contains an exact integer incidence, whereas Stage A is already the affine archimedean main obtained after the giant-prime pair has been replaced by a weighted volume. Nevertheless there is an exact **continuous-shell analogue** which is strong enough to remove the discontinuous Bezout parameterization and expose the true projective structure of Stage A.

For one legal cell put

\[
A=a_2r_1,\qquad B=a_1r_2,\qquad C=cn,
\qquad Ap_1-Bp_2=C,
\tag{0.3}
\]

and write the affine line as

\[
p_1=u+Bt,\qquad p_2=v+At,\qquad Au-Bv=C.
\tag{0.4}
\]

If `Phi(p1,p2)` is any smooth extension of the exact physical line weight, then

\[
\boxed{
\int \Phi(u+Bt,v+At)\,dt
=
\iint \Phi(p_1,p_2)\,\delta(Ap_1-Bp_2-C)\,dp_1dp_2.
}
\tag{0.5}
\]

Consequently, if two theorem-facing weights agree on the real affine shell `Ap1-Bp2=C`, their Stage-A volumes are **exactly equal**. This is the Stage-A shell-replacement lemma. It does not use an integer Fourier projector and therefore does not recreate the Stage-B prime incidence; it only replaces the weight on each already-legal Stage-A cell.

On the U1 equality scales

\[
Q_0=N^{1/2},\qquad P=N^\beta,\qquad H=P/Q_0,
\qquad R=H^2,\qquad G=Q_0/R,
\tag{0.6}
\]

one has

\[
HRG=P.
\tag{0.7}
\]

Write

\[
a_i=Hx_i,\qquad r_i=Rs_i,\qquad p_i=Gy_i,\qquad n=Pz.
\tag{0.8}
\]

Then the physical fixed-quotient shell becomes the scale-free compact relation

\[
\boxed{x_2s_1y_1-x_1s_2y_2=cz.}
\tag{0.9}
\]

On every fixed strict normalized cell the relevant coordinates stay in fixed compact sets away from zero. Solving for `y2`,

\[
y_2=\frac{x_2s_1y_1-cz}{x_1s_2},
\tag{0.10}
\]

shows that the normalized Stage-A shell kernel is an ordinary compact smooth function of the outer variables `(x2,s1;x1,s2;z)` after the already-certified smooth/local decomposition. Its normalized derivatives have fixed-polylogarithmic size. Therefore the elementary tensor Fourier lemma used in G418/G776 gives, for every fixed `M`,

\[
\boxed{
K_c(x_2,s_1;x_1,s_2;z)
=
\sum_{\rho\le (\log N)^{C_M}}
U_\rho(x_2,s_1)V_\rho(x_1,s_2)T_\rho(z)
+O((\log N)^{-M}),
}
\tag{0.11}
\]

with fixed-polylogarithmic total projective seminorm mass. The frozen G706/G776 reciprocal-phase collapse is fully compatible with this representation: on the shell the modular reciprocal pair has already disappeared and the surviving factor

\[
e\!\left(-\frac{Nk}{q_1q_2}\right)
\tag{0.12}
\]

is merely another smooth compact-shell factor. It creates no hard-prime arithmetic frequency.

G819 also checks that the exact primitive-material and local support conditions do not invalidate this projective reduction:

- the physical notation is retained as `k=(h_2q_1-h_1q_2)/n`, `e=(h_1,h_2)`, `h_i=e a_i`, `c=k/e`; this avoids the notation collision in the task wording;
- the exact primitive projector `(a_1,a_2)=1` is
  \[
  1_{(a_1,a_2)=1}=\sum_{d\mid a_1,\ d\mid a_2}\mu(d),
  \tag{0.13}
  \]
  and because the certified material coefficients satisfy the pointwise core bound `|c_h|\ll1`, positive restoration of this projector has normalized projective mass
  \[
  \sum_{d\ge1}d^{-2}<\infty;
  \tag{0.14}
  \]
- cross-divisibility between a material slope `a_i\asymp H` and the opposite residual prime `r_j\asymp H^2` is impossible on a strict cell;
- the residual equality `r_1=r_2`, which is excluded by `(A,B)=1`, is lower-dimensional by one whole residual family and is fixed-power negligible under the inherited absolute envelope;
- divisibility by the bounded integer `c`, parity, numerator-gcd descendants, deterministic one-count membership and the fixed local state are one-side or finite-state projectors; `n\asymp P` cannot divide the nonzero slopes because `A,B<P` by a fixed power.

Thus, modulo the already-certified fixed-power exceptional cleanup and an arbitrary-log smooth tail, `X_c` admits a genuine Stage-A projective representation of the schematic form

\[
\boxed{
X_c
=
\sum_{d\ge1}\mu(d)
\sum_{\rho\le L^{C_M}}
\mathcal A_{\rho,d}\,\mathcal B_{\rho,d}\,\mathcal N_\rho
+O(Q_0P L^{-M}),
}
\tag{0.15}
\]

where `L=log N`,

\[
\mathcal A_{\rho,d}
=
\sum_{\substack{a_2,r_1\\d\mid a_2}}
\overline{c_{ea_2}}\,\mu(r_1)\,U_{\rho,d}(a_2,r_1),
\tag{0.16}
\]

\[
\mathcal B_{\rho,d}
=
\sum_{\substack{a_1,r_2\\d\mid a_1}}
c_{ea_1}\,\mu(r_2)\,V_{\rho,d}(a_1,r_2),
\tag{0.17}
\]

and

\[
\mathcal N_\rho
=
\sum_{n\asymp P}^{\rm physical\ prime}T_\rho(n)
\tag{0.18}
\]

with the exact hard-prime/local coefficient convention of the maintained packet. Formula (0.15) is a theorem-interface schematic: all fixed smooth/local tensor coordinates may be folded into `rho`, while exact arithmetic projectors are retained as displayed rather than silently factorized. Its point is that **no polynomial projective-rank obstruction remains in the archimedean shell itself**.

This is a real structural advance, but it does **not** prove (0.2). The decisive difference from G776 is now explicit. Stage B retained the integer ternary incidence

\[
Ap_1-Bp_2=cn
\]

and after low-rank replacement G724 could place the hard-prime exponential sum on minor arcs and obtain arbitrary fixed logarithmic saving. Stage A has already integrated the giant-prime incidence into the continuous volume (0.5). After (0.11), there is no independent circle variable and no hard-prime minor-arc sum left to exploit. The hard-prime dependence is a smooth principal family, coherent with the low affine arithmetic modes exactly as G688/G722 observed.

Moreover the projective expansion contains a coherent low-frequency channel. The `m=0` term of the exact Taylor expansion of (0.12) is `1`, and the zero smooth tensor modes are not algebraically forced to vanish. On the prime-residual component

\[
\mu(r_1)\mu(r_2)=+1,
\tag{0.19}
\]

so there is no residual Mertens sign in the pair. Frozen G583/G688/G706 certify for the actual physical material family only

\[
|c_h|\ll(1+|h|/H)^{-12},
\qquad
H^{-1}\sum_h|c_h|(1+|h|/H)^3\ll1,
\tag{0.20}
\]

and **no zero-mean or multiplicative-orthogonality identity** for the relevant `c_h` against these slow projective modes. Reverse Poisson reconstructs the original fixed-target equation rather than supplying a negative logarithm.

There is therefore a sharp no-go statement for the present method:

> The Stage-A shell kernel and all smooth hard-prime dependence can be reduced to fixed-polylogarithmic projective mass, but the currently certified coefficient envelope alone cannot make the one-side forms (0.16)-(0.17) smaller than their natural size. A model coefficient family supported on the physical nonzero material core with `c_h=1` satisfies the pointwise decay/core and normalized `L^1` bounds used in this reduction, yet its zero-mode side sums are coherent. Hence no proof using only those envelope bounds plus positive restoration of (0.15) can yield a fixed `L^{-delta}`.

This is a **method obstruction**, not a lower bound for the actual physical `X_c`: the true `c_h` may possess additional cancellation not yet certified.

Accordingly G819 narrows the missing Stage-A theorem substantially. One no longer needs a new theorem to handle the affine volume as a high-rank five-variable kernel. It is enough to prove a signed low-frequency covariance for the actual material-residual side forms before positivity. A useful successor can be stated as follows.

> **Stage-A projective material covariance target.** For every bounded nonzero physical `c`, every bounded `e|k`, every fixed compact strict U1 equality cell, and every separated projective mode produced by (0.11)-(0.14), prove a fixed logarithmic saving for the coherent product sum (0.15), uniformly in the smooth hard-prime factor, while retaining the actual `c_h`, residual-prime support, one-count masks and fixed target. Equivalently, prove enough cancellation in the low-frequency material-residual forms (0.16)-(0.17), jointly if necessary, so that after the absolutely summable primitive-gcd restoration and fixed-polylog tensor restoration one obtains (0.2).

A theorem uniform for arbitrary bounded `c_h` cannot do this, because the coherent envelope witness above saturates the zero mode. The theorem must use a **specific arithmetic/Poisson property of the actual physical material coefficient** or a new cross-state identity tying the two side forms together. This is sharper than G722's generic “fixed-quotient projective covariance theorem”: G819 proves that the archimedean/projective kernel itself is not the remaining high-rank obstruction.

No fixed negative logarithm is proved. Stage A remains open; whole U1 equality remains open; binary Goldbach remains open.

\[
\boxed{\textbf{Stage-A kernel low-rank: YES. Stage-A fixed-log cancellation: OPEN. Goldbach: OPEN.}}
\]

---

## 1. Exact continuous-shell replacement lemma

Let `A,B>0`, `C` real, and choose one solution `(u,v)` of

\[
Au-Bv=C.
\tag{1.1}
\]

All points on the affine line are

\[
(p_1,p_2)=(u+Bt,v+At).
\tag{1.2}
\]

For compactly supported continuous `Phi`, integrate first in `p_2`:

\[
\begin{aligned}
\iint \Phi(p_1,p_2)\delta(Ap_1-Bp_2-C)\,dp_1dp_2
&=\frac1B\int \Phi\!\left(p_1,\frac{Ap_1-C}{B}\right)dp_1.
\end{aligned}
\tag{1.3}
\]

Put `p_1=u+Bt`, so `dp_1=Bdt` and `(Ap_1-C)/B=v+At`. This proves (0.5).

### Corollary - Stage-A shell replacement

If `Phi=Phi#` whenever `Ap1-Bp2=C`, then their delta integrals are identical. Therefore any physical Stage-A line weight may be replaced by a theorem-facing smooth extension that agrees on the shell.

This statement is exact. Unlike G776.A, it is not an integer-count identity: it cannot modify which outer discrete states are physically legal and cannot be used to insert spurious `(a_1,a_2,r_1,r_2,n)` states. All discrete projectors remain outside and are treated separately below.

---

## 2. Scale-free shell and smoothness

From the hostile-certified equality geometry,

\[
H=N^{\beta-1/2},\qquad R=H^2,
\qquad G=N^{3/2-2\beta},
\tag{2.1}
\]

so

\[
HRG=P.
\tag{2.2}
\]

After `h_i=e a_i`, the affine equation is

\[
a_2r_1p_1-a_1r_2p_2=cn.
\tag{2.3}
\]

Normalize by (0.8). Dividing (2.3) by `P=HRG` gives (0.9) exactly.

Let `F` be one already-separated fixed smooth/local physical amplitude after the exact shell replacement. Its normalized derivatives are bounded by `L^{O(1)}` by the same elementary compact-box mechanism frozen in G418/G776, while material tails beyond the standard polylog enlargement are arbitrary-log small by G583/G528.

The normalized shell integral is, up to the deterministic scale factor `G^2/P=G/(HR)`,

\[
K_c(x_2,s_1;x_1,s_2;z)
=
\iint F(\mathbf x,y_1,y_2)
\delta(x_2s_1y_1-x_1s_2y_2-cz)\,dy_1dy_2.
\tag{2.4}
\]

On a strict cell `|x_1s_2|\asymp1`, hence

\[
K_c
=
\frac1{|x_1s_2|}
\int
F\!\left(
\mathbf x,
 y_1,
 \frac{x_2s_1y_1-cz}{x_1s_2}
\right)dy_1.
\tag{2.5}
\]

All normalized derivatives of (2.5) are again `L^{O(1)}`. Importantly, this representation depends smoothly on `A,B,C` and never chooses a discontinuous modular inverse or Bezout basepoint `(u,v)`.

Applying ordinary compact-box tensor Fourier expansion and repeated integration by parts gives (0.11), with arbitrary fixed-log tail after choosing the truncation order. No external analytic number-theory theorem is used here.

---

## 3. Reciprocal phase after Stage-A shell replacement

Frozen G706 proves on every live physical determinant shell

\[
e_n(-Nh_1\bar q_1)\overline{e_n(-Nh_2\bar q_2)}=1
\tag{3.1}
\]

and

\[
e\!\left(\frac{Nh_1}{q_1n}\right)
\overline{e\!\left(\frac{Nh_2}{q_2n}\right)}
=
e\!\left(-\frac{Nk}{q_1q_2}\right).
\tag{3.2}
\]

G819 does not extend the modular inverse phase to noninteger points of the Stage-A volume. The chronology is instead:

1. use the already-certified physical reassembly/phase collapse on the exact integer shell;
2. form the matching Stage-A archimedean model with that legally reassembled shell weight;
3. apply the continuous-shell replacement lemma only to this already-reassembled weight.

Thus no modular inverse is invented on the real line.

The surviving factor (3.2) is smooth in the normalized variables. G776's explicit expansion

\[
e(-kx_1x_2)
=
\sum_{m\le C_M\log L}
\frac{(-2\pi i k)^m}{m!}x_1^mx_2^m
+O(L^{-M})
\tag{3.3}
\]

has bounded projective coefficient mass for the actual bounded `k`. It therefore contributes only fixed-polylog projective complexity to (0.11), and its `m=0` term exhibits the surviving coherent no-phase channel.

---

## 4. Exact arithmetic projectors outside the smooth shell

The main danger in transporting G776 is to tensorize the smooth shell and silently enlarge the discrete physical state set. G819 keeps the projectors explicitly.

### 4.1 Primitive material gcd

For `h_i=e a_i`, exact gcd descent requires `(a_1,a_2)=1`. Use (0.13).

On the physical core `|c_h|\ll1`. For a one-side material range of length `O(H)`, the absolute mass of the `d`-divisible subfamily is `O(H/d+1)`. After the original material normalization, the two-side positive restoration satisfies schematically

\[
\sum_{d\le H}
O(d^{-1})O(d^{-1})
\ll \sum_{d\ge1}d^{-2}<\infty,
\tag{4.1}
\]

with the finitely many endpoint `+1` terms absorbed by the standard compact-cell/tail ledger. Thus the exact primitive projector has bounded normalized projective mass; no cancellation in the projector Möbius sign is claimed.

### 4.2 Residual cross-gcd

Since `r_i\asymp R=H^2` while `|a_i|\ll HL^B`, a residual prime cannot divide the opposite nonzero material slope for large `N`. With `(a_1,a_2)=1`, the only prime-residual cross-gcd possibility is `r_1=r_2`. Excluding this diagonal removes one residual family. Its crude absolute mass is smaller by a fixed power `R^{-1+o(1)}` than the two-residual ambient envelope, so it belongs to fixed-power exceptional cleanup rather than to the logarithmic frontier.

### 4.3 Bounded local factors

`(AB,cn)=1` reduces, away from the automatic hard-prime coprimality, to finitely many one-side restrictions at primes dividing bounded `c`. Parity is a finite local state. The already-fixed numerator-gcd descendants and deterministic one-count membership are retained on their physical sides exactly. None creates polynomial projective mass.

These observations justify passing from the smooth kernel decomposition (0.11) to the theorem-interface form (0.15) without pretending that the physical state set was originally Cartesian.

---

## 5. Why Stage B closes after low rank but Stage A does not

This is the main conceptual output of G819.

For Stage B, G776 leaves the exact integer relation

\[
Ap_1-Bp_2=cn
\tag{5.1}
\]

in the theorem. G724 represents it by a circle integral. After projective separation, the hard-prime factor remains an independent exponential sum

\[
E_t(\alpha)=\sum_{n\asymp P}t_n\Lambda(n)e(cn\alpha),
\tag{5.2}
\]

and on minor arcs it has arbitrary fixed-log cancellation. That is the analytic engine which turns low rank into a Stage-B theorem.

For Stage A, (5.1) has already been replaced by the archimedean shell volume. Equation (0.5) evaluates the constraint continuously. Tensorizing (2.5) leaves only smooth outer sums such as (0.16)-(0.18). There is no analogue of (5.2) carrying a nonzero circle frequency.

Equivalently: G819 can make the Stage-A kernel low-rank, but there is no **centered operator** left to act on that low-rank kernel. The low-frequency principal channel is part of `X_c` itself.

This is why “apply G776 to Stage A” is only half correct. The shell replacement survives; the minor-arc source of the logarithm does not.

---

## 6. Coherent-mode obstruction from the actual certified coefficient data

The current physical material facts are the decay/moment bounds (0.20). No frozen input supplies

\[
\sum_h c_h=0,
\tag{6.1}
\]

nor a uniform statement of the form

\[
\sum_h c_h f(h/H)\ll H L^{-\delta}
\tag{6.2}
\]

for every slow projective mode `f` produced above, nor a multiplicative orthogonality estimate coupling `c_h` to the residual-prime family.

The difference matters. The envelope

\[
c_h^{\rm model}=1
\quad\text{on one fixed nonzero material core},
\tag{6.3}
\]

with a smooth bounded cutoff at its edges, obeys the same type of pointwise core bound and normalized `L^1` mass as (0.20). Against the constant tensor mode its one-side sum has natural size. Therefore (0.20) alone cannot imply (6.2).

This model is not asserted to equal the physical `c_h`; it is only a hostile witness that any argument which forgets the specific Poisson arithmetic of the actual coefficient and retains only its certified envelope cannot produce a negative logarithm.

Frozen G688/G706 already found that reversing Poisson gives back the original fixed-target equation. G819's low-projective representation explains the same fact from the opposite direction: the continuous-shell transform removes kernel complexity but leaves the coefficient covariance untouched.

---

## 7. Sharpened successor target

A genuinely useful next theorem need not attack a five-variable arbitrary kernel. G819 reduces the target to a low-frequency signed coefficient problem.

For each bounded physical `(e,c)` and every projective mode `rho` arising from the exact shell kernel, define the two physical side forms (schematically)

\[
A_{\rho,d}
=
H^{-1}R^{-1}
\sum_{\substack{a_2,r_1\\d\mid a_2}}
\overline{c_{ea_2}}\mu(r_1)U_{\rho,d}(a_2/H,r_1/R),
\tag{7.1}
\]

\[
B_{\rho,d}
=
H^{-1}R^{-1}
\sum_{\substack{a_1,r_2\\d\mid a_1}}
c_{ea_1}\mu(r_2)V_{\rho,d}(a_1/H,r_2/R),
\tag{7.2}
\]

with all exact one-count and local masks folded into the displayed one-side coefficients. Let `N_rho` denote the normalized physical hard-prime smooth sum.

A sufficient new input is a theorem giving, after summing the absolutely restorable `d,rho` family,

\[
\sum_{d,\rho}\mu(d)A_{\rho,d}B_{\rho,d}N_\rho
\ll L^{-\delta}
\tag{7.3}
\]

relative to the natural Stage-A normalization, at fixed adversarial `N`.

The theorem may exploit joint cancellation between the two sides; G819 does not require separate bounds for every `A_{rho,d}` and `B_{rho,d}`. What it may **not** do is replace the actual `c_h` by arbitrary bounded coefficients, because the constant-mode witness makes such uniformity false at the desired strength.

Possible useful languages include a coefficient-specific Poisson covariance theorem, a cross-material/residual trace identity, or a direct unsplit Stage-A/Stage-B theorem of the type already isolated by G725. G819 proves none of these.

---

## 8. Diagnostics

`outputs/G819/checker.py` verifies diagnostically:

- 88,209 exact affine-line shell identities `A p1-B p2=C` under the parameterization `(u+Bt,v+At)`;
- 384 exact rational normalized-shell scaling identities using `P=HRG`;
- 3,600 exact primitive-gcd Möbius projector identities;
- bounded normalized positive mass of the gcd projector in sample ranges;
- the one-dimensional residual-diagonal toy ratio `1/R` inside a two-residual box.

Current output:

```text
PASS affine-line shell identity: 88209 exact cases
PASS normalized shell scaling: 384 exact cases
PASS primitive gcd Mobius projector: 3600 exact cases
PASS gcd-projector normalized positive mass < 1.7 on tested ranges
PASS residual-diagonal toy dimension ratio = 1/R
ALL G819 EXACT/STRUCTURAL DIAGNOSTICS PASS
```

Finite computations are diagnostic only. The promoted shell, projector and smoothness statements are proved algebraically above.

---

## 9. Claim ledger

| Item | G819 status |
|---|---|
| G722 fixed-quotient Stage-A target `X_c` | **frozen/hash-valid input** |
| G706 reciprocal phase collapse | **frozen/hash-valid input** |
| G776 Stage-B integer shell replacement / low-rank philosophy | **frozen/hash-valid input** |
| Stage-A continuous delta-shell representation (0.5) | **NEW PROVED exact lemma** |
| Stage-A on-shell weight replacement | **NEW PROVED exact corollary** |
| normalized shell `x2 s1 y1-x1 s2 y2=cz` | **NEW PROVED exact scaling identity** |
| smooth normalized Stage-A kernel | **NEW PROVED reduction on fixed strict cells** |
| fixed-polylog tensor/projective decomposition (0.11) | **NEW PROVED elementary consequence** |
| primitive material gcd projector with bounded positive projective restoration | **NEW PROVED reduction using certified pointwise `c_h` bound** |
| residual equality `r1=r2` | **fixed-power lower-dimensional cleanup** |
| all physical discrete support may be discarded after shell replacement | **NO** |
| modular inverse phase may be extended to real Stage-A variables | **NO; chronology explicitly forbids this** |
| Stage-A hard-prime dependence contains Stage-B-style minor-arc oscillation | **NO** |
| certified zero mean of actual `c_h` | **NO** |
| decay/weighted-L1 envelope alone implies fixed-log cancellation | **NO; coherent model witness** |
| Stage-A kernel itself has a polynomial projective-rank obstruction | **NO; removed by G819** |
| Stage-A `X_c` fixed-log bound | **OPEN** |
| whole Stage A | **OPEN** |
| U1 equality | **OPEN** |
| Goldbach | **OPEN** |

---

## 10. Provenance

All project inputs materially used below were re-hashed before writing G819 and matched their frozen sidecars where present.

```text
8565336F7A16C3EE297CB1F9CA8B66B4EA33D5E6740E71581F58F063CEA5C91D  tasks/G819.md
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
13124926D45D12829DEAA27641EB6CCCC7D74237BF2D97366FF72D5576D827D9  outputs/G776/RESULT.md
DD974FD7DD98B652CE62769D7A4B104FEBECECCB9EE7AC1EA096161FA2BE0AC7  outputs/G722/RESULT.md
B0BFA0D3D3ACD0F5D95F2DB67884E7FFFC25268BCCFC69C1589A6D49AF879611  outputs/G706/RESULT.md
D5B99E33021FB619E1BD0D9C734793FBCCF8EE471CC3AFB2E74D548ED3600AAA  outputs/G671/RESULT.md
5B9CF7AAA42903E550531C00D2E99EF80BA033515E0F629F509CDC56A33287F0  outputs/G688/RESULT.md
7005A9EF592FDC99CE9FDF66388498F87F67A97E8681432FA82E60AB6B1F6B07  outputs/G418/RESULT.md
A078C748D909975763d8f56591C95529BC509B263B61ACB506E20E97B6D315AF  outputs/G528/RESULT.md
6C99D57D7EEB1EB3A689A5EB508E13EA616ACD435F92117D6C034875C983DE1B  outputs/G583/RESULT.md
CE31E12307500C74DE6A9A9EFEC3D9E9FF699711B186B336A9ABEBEB2673A621  outputs/G635/RESULT.md
132B9AAAEFBF54D56394CE8C4535BD6912C7F000425E67A32D99E51560DB8222  outputs/G819/checker.py
```

No unfinished sibling result was used. At the time of the audit, G812/G813/G814 had no `RESULT.md`; hence no provisional claim from them entered G819.

No new external literature theorem is used positively in G819. The new results are exact algebra/coarea and elementary smooth tensorization on frozen project geometry. No Lean/lake. No push. Fixed adversarial `N` throughout.

---

## Bottom line

The Stage-B shell-replacement idea **does** have a rigorous Stage-A counterpart:

\[
\boxed{\text{affine line volume} = \text{continuous delta-shell integral},}
\]

and after normalization the entire Stage-A archimedean shell kernel has only fixed-polylogarithmic projective complexity. This eliminates one plausible source of difficulty: the missing logarithm is not hidden in a high-rank affine-volume kernel or in a hard-prime reciprocal phase.

What survives is more concentrated and more arithmetic: a coherent low-frequency covariance of the actual material coefficients across the two physical slope/residual sides. No certified zero-mean identity for those coefficients is available, and the Stage-B minor-arc mechanism disappears once the integer prime incidence has been replaced by its Stage-A volume.

\[
\boxed{\textbf{G819 sharpens the obstruction but does not close it. Goldbach remains OPEN.}}
\]
