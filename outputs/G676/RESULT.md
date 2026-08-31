# G676 RESULT — the physical auxiliary conductor is poly-(log log N) on the logarithmic scale, but the Guo–KMT R bridge is not certified

Date: 2026-08-31  
Durable child: `goldbach-g676-260831`  
Logical session: `s_45b1f9a3a8452152845a71f0`

**Classification:** `negative_certificate` for the unconditional Route317 bridge; `proved_lemma` for the sharp physical conductor bound; `conditional_positive` for any explicit N–R synchronization; `open/new_theorem_target` for the enlarged uniqueness window without such synchronization.

## Verdict

Route317 asks whether the exact H4 mask conductors

\[
\operatorname{cond}(\chi\psi_d)=q_0d,
\qquad d\mid D_+(g,a,c;q_0),
\]

can all be put into the **same** Landau–Page uniqueness window as Guo/KMT's inherited possible exceptional character `chi` of conductor `q0`.  The missing comparison is

\[
\boxed{R^{-\kappa}\log D_{\max}(R)\to0,}
\tag{1}
\]

where Guo's bad-zero width is `R^{-kappa}` and

\[
\kappa=\gamma-200a,\qquad \rho<\kappa,
\qquad q_0\le \mathcal Q_R:=e^{R^\rho}R^2.
\tag{2}
\]

The G676 audit finds two different facts which must not be conflated.

### Physical H4 fact — positive and quantitative

The physical selector ancestry gives

\[
\boxed{
D_+\le g\le Bu\le q_{\rm orig}\le Q_\partial,
}
\tag{3}
\]

and the retained derivative cutoff is

\[
Q_\partial
=\mathscr R_{\rm phys}
\exp\!\bigl(C_A\log(2\mathscr R_{\rm phys})\log\log N\bigr),
\qquad
\mathscr R_{\rm phys}
=\exp\!\bigl((\log\log(3N))^3\bigr).
\tag{4}
\]

Therefore

\[
\boxed{
\log D_{\max}\ll_A(\log\log N)^4.
}
\tag{5}
\]

This is much stronger than the shorthand `D_+\le N^{o(1)}` and is the correct physical result to promote.

### Guo–KMT bridge — not certified

The hostile-certified H4 ancestry does **not** contain a relation tying the physical Goldbach scale `N` to Guo's super-parameter `R`.  In particular, no certified statement supplies

\[
(\log\log N)^4=o(R^\kappa),
\tag{6}
\]

or even any weaker lower bound on `R` in terms of `log log N` sufficient for (1).

Guo's primary source defines its own ambient parameter by a super-parameter region, with `log x=R^beta`, KMT bases `X'` lying between exponential powers of `R`, and a shift range `h\le e^{R^rho}`.  The project uses the resulting `q0` as an **exceptional-conductor arithmetic label** in H4.  G520 itself explicitly warns that an H4 target `C/d` is a Guo shift only *if it lies in the permitted shift window*.  Route303/317 do not certify such a theorem attachment for the macroscopic H4 target, nor do they identify Guo's `x` with the Goldbach `N`.

Consequently the implication

\[
N^{o(1)}\quad\Longrightarrow\quad R^{o(1)}
\]

is invalid here.  The desired bridge (1) is **not derivable from the current certified inputs**.

This is a repair to Route317's hoped-for promotion, not a contradiction of Guo/KMT.

---

## 1. Exact physical conductor ledger

Route317's mask is

\[
D_+(g,a,c;q_0)
=\prod_{\substack{p\mid g,\ p\ {m odd}\\p\nmid acq_0}}p.
\tag{7}
\]

Hence `D_+|rad(g)` and in particular

\[
D_+\le g.
\tag{8}
\]

The normalized H4 coordinate is

\[
q=Bu=ga,
\qquad C=gc,
\qquad (a,c)=1,
\qquad g=(Bu,C),
\tag{9}
\]

so

\[
g\le Bu.
\tag{10}
\]

The earlier physical selector identities are exact:

\[
A=FA_0,
\qquad v=HJu,
\qquad B=A_0J,
\tag{11}
\]

and therefore the original exposed selector modulus is

\[
\boxed{q_{\rm orig}=Av=FHB u.}
\tag{12}
\]

Since `F,H>=1`,

\[
Bu\le q_{\rm orig}.
\tag{13}
\]

The derivative high-modulus deletion retains only

\[
q_{\rm orig}\le Q_\partial
\tag{14}
\]

with `Q_partial` given by (4).  Taking logarithms,

\[
\begin{aligned}
\log Q_\partial
&=(\log\log(3N))^3
 +C_A\bigl((\log\log(3N))^3+O(1)\bigr)\log\log N\\
&=O_A((\log\log N)^4).
\end{aligned}
\tag{15}
\]

Combining (8), (10), (13), (14), (15) proves (5).

**Claim classification:** `proved_lemma` from exact project identities and a certified cutoff.  No external theorem is used in this step.

---

## 2. Exact Guo super-parameter ledger

Guo v3 Section 9 gives a common KMT family with

\[
0<\rho<\gamma<\beta,
\qquad a>0,
\qquad \kappa:=\gamma-200a,
\qquad \rho<\kappa,
\tag{16}
\]

and possible global exceptional conductor

\[
\boxed{q_0\le\mathcal Q_R=e^{R^\rho}R^2.}
\tag{17}
\]

The bad real-zero window is contained in

\[
\boxed{\theta>1-C R^{-\kappa}.}
\tag{18}
\]

Guo's source then checks

\[
R^{-\kappa}\log\mathcal Q_R
\ll R^{\rho-\kappa}+R^{-\kappa}\log R
\to0,
\tag{19}
\]

which places **all of Guo's own KMT conductors** inside one Landau–Page uniqueness window.

The same section also proves, ineffectively, that if the exceptional conductor exists then

\[
q_0\gg_A R^A
\quad\text{for every fixed }A>0.
\tag{20}
\]

Neither (17) nor (20) bounds the unrelated physical factor `D_+` in terms of `R`.

For Guo's optimized fixed-`eta` family one may take

\[
\beta=5,
\qquad \rho=5\eta,
\qquad \gamma=\frac52(1+\eta),
\qquad a=\frac{1-\eta}{1000},
\tag{21}
\]

so

\[
\kappa
=\gamma-200a
=\rho+\frac{23}{10}(1-\eta)
>\rho.
\tag{22}
\]

The exact numerical choices are not needed for the negative result; only `rho<kappa` matters.

**Claim classification:** `literature_fact`, directly checked in Guo v3 primary source.

---

## 3. Why the tempting C <= H_R argument is not legal

Guo's exceptional shift set is defined only for shifts in its permitted range

\[
1\le h\le H_R=e^{R^\rho}.
\tag{23}
\]

G520's source audit correctly states the H4 comparison conditionally:

> *in any attempted application for which the selected d=1 target h=C lies inside Guo's permitted shift window*.

It also explicitly says that if `C` lies outside the permitted shift window, the theorem does not attach.

Therefore one may not infer

\[
C\le e^{R^\rho}
\tag{24}
\]

merely because later H4 ledgers use `q0/(q0,C)` as an arithmetic diagnostic.  The latter is an exact divisibility classification once a possible `q0` is named; it is not a proof that the macroscopic physical target is one of Guo's admissible shifts.

This distinction is also forced by Guo's own KMT base range: its KMT bases have logarithm at least `~R^gamma`, with `gamma>rho`.  Treating an arbitrary macroscopic H4 target simultaneously as a Guo shift and as an unrelated physical base without an explicit attachment would mix two different theorem parameters.

**Claim classification:** `theorem_interface_guardrail`.

---

## 4. Explicit scale pattern showing that the bridge is not forced

The following is a **ledger-admissible scale pattern**, conditional only on the possible Guo exceptional conductor existing at the chosen `R`.  It is not a claim that Siegel zeros actually exist.

Fix a sequence `R_j->infinity` and fixed Guo exponents `rho<kappa`.  If a Guo exceptional conductor occurs, denote it by `q0_j`; it satisfies (17), (20).

Choose an even physical Goldbach scale `N_j` with

\[
\log\log N_j\sim R_j^{\kappa/2},
\tag{25}
\]

and, because `N` is adversarial and enormous relative to `q0_j`, choose it divisible by the finite arithmetic factors required below.  Then

\[
(\log\log N_j)^4\sim R_j^{2\kappa}.
\tag{26}
\]

Choose an odd squarefree integer `g_j`, coprime to `q0_j`, whose prime factors avoid the future reduced target and such that

\[
\log g_j\sim c_A(\log\log N_j)^4
\tag{27}
\]

for a sufficiently small fixed `c_A>0`.  Because the physical cutoff has

\[
\log Q_\partial\asymp_A(\log\log N_j)^4
\]

up to fixed constants, `c_A` may be chosen so that `g_j<=Q_partial`.

Now take the simplest normalized H4 sizes

\[
B=1,
\qquad u=g_j,
\qquad q=Bu=g_j,
\qquad a=1,
\tag{28}
\]

and choose a macroscopic fixed target `C_j=g_jc_j`, with `c_j` a multiple of `q0_j` and `(c_j,g_j)=1`.  One may take `C_j` of order `N_j` (or any fixed macroscopic power below it) and the `n`-scale `Y` comparable to `c_j`, so the standard heavy-H4 relation

\[
BXY\asymp C,
\qquad X\asymp u=g_j=N_j^{o(1)},
\qquad Y\text{ macroscopic}
\tag{29}
\]

holds.  With `C=gc`,

\[
g=(Bu,C)=g_j,
\qquad (a,c)=1,
\qquad \frac{q_0}{(q_0,c)}=1,
\tag{30}
\]

so this lies on the strongest coherent `r_g=1` exceptional arithmetic branch.

Taking the fixed selector cofactors `F,H,A0,J` equal to `1` (or any bounded values) gives `q_orig` of the same size as `g_j`, hence respects the retained physical cutoff.  Since every odd prime of `g_j` was chosen outside `acq0`,

\[
\boxed{D_+=g_j.}
\tag{31}
\]

Therefore

\[
R_j^{-\kappa}\log D_+
\asymp c_A R_j^{-\kappa}R_j^{2\kappa}
=c_A R_j^\kappa\to\infty.
\tag{32}
\]

Thus the certified scale constraints do not even force boundedness of `R^{-kappa} log D_+`, let alone convergence to zero.

The point of this construction is logical: the current ledger permits `N` to grow independently of Guo's `R`.  Once that missing synchronization is absent, (5) cannot imply (1).

**Claim classification:** `explicit admissible scale no-go`.  It is conditional on the *possibility* of an exceptional `q0`; if no exceptional character exists, the entire H4 exceptional branch is vacuous.

---

## 5. What would make the bridge hold immediately

The failure is only a scale-synchronization failure.  The physical conductor itself is small enough.

A sufficient condition is

\[
\boxed{(\log\log N)^4=o(R^\kappa).}
\tag{33}
\]

Then (5) gives the desired bridge (1).

In particular, if a future theorem attachment explicitly identifies Guo's ambient `x` with a fixed-power physical Goldbach scale,

\[
\log x\asymp\log N,
\qquad \log x=R^\beta,
\tag{34}
\]

then

\[
\log\log N=\beta\log R+O(1),
\]

and hence

\[
\log D_{\max}\ll_A(\log R)^4=o(R^\kappa).
\tag{35}
\]

So the hoped Route317 bridge would become completely routine once an actual H4-to-Guo scale attachment of type (34) is proved.

**Claim classification:** `conditional_positive`.

---

## 6. Exact enlarged-window theorem needed without synchronization

Let

\[
T_{\rm aux}:=q_0D_{\max}.
\tag{36}
\]

Route317 proves that every quadratic auxiliary mask twist has primitive conductor `q0 d` with `d|D_+`, so every such conductor is `<=T_aux`.

If (1) held, then by (17) and `rho<kappa`,

\[
\begin{aligned}
R^{-\kappa}\log T_{\rm aux}
&\le R^{-\kappa}\log q_0
 +R^{-\kappa}\log D_{\max}\\
&\ll R^{\rho-\kappa}
 +R^{-\kappa}\log R
 +o(1)
\to0.
\end{aligned}
\tag{37}
\]

Standard Landau–Page uniqueness would then show that the inherited bad-zero strip (18) contains at most one primitive real character among **all** conductors `<=T_aux`.  Since the original `chi` already occupies that direction when it exists, every genuinely distinct auxiliary real primitive `chi psi_d` would be nonexceptional.

Because (1) is not currently certified, the minimal new theorem is exactly:

> **Auxiliary Landau–Page window theorem `LP_aux(R,N)`.**  Uniformly over the physical H4 tensors, among primitive real characters of conductor at most
> \[
> T_{\rm aux}=q_0D_{\max}(N),
> \]
> there is at most one character whose `L`-function has a real zero in
> \[
> \Re s>1-C R^{-\kappa};
> \]
> if the inherited Guo/KMT exceptional character exists, it is that unique character.

This is precisely the theorem needed to justify Route317's complete quadratic mask ledger.  Standard Landau–Page proves `LP_aux` under (37), but not from the presently certified H4 scales alone.

An equivalent, and much weaker-looking, project repair is simply to prove the synchronization (33); no genuinely stronger zero-free theorem would then be needed.

**Claim classification:** `minimal open theorem target`.

---

## 7. Consequences for Route303 / Route317

The safe promotion is:

1. **Keep Route303's hostile guardrail.**  The fully coherent H4 exceptional branch remains `r_g in {1,2}` and its complete coprimality mask may create auxiliary quadratic character directions.
2. **Promote the sharper physical bound**
   \[
   \log D_{\max}\ll_A(\log\log N)^4.
   \]
3. **Do not promote** the unconditional claim that every auxiliary `q0d` belongs to one Guo/KMT uniqueness window.
4. **Do not claim** `q0d<=Q_R`.  Even after a successful bridge, the correct statement is that all `q0d` fit one **enlarged Landau–Page window** with cutoff `T_aux`, not necessarily Guo's literal original conductor ceiling `Q_R`.
5. To finish the arithmetic bookkeeping, prove either the scale synchronization (33)/(34) or `LP_aux(R,N)` directly.
6. This repairs only the exceptional-conductor bookkeeping.  It does not supply cancellation for Route303's coherent outer exceptional main, so it cannot close H4 or Goldbach by itself.

---

## 8. Fixed-target / sign / one-count audit

- `N` remains fixed and adversarial in every H4 statement; no target average is introduced.
- The derivation of (5) is a deterministic size ledger and spends no Möbius, `kappa`, or root-number sign.
- The failure family uses no cancellation and does not reuse a sign after a norm.
- The exact auxiliary mask formula of Route317 is retained; no positive norm replaces the signed mask expansion.
- The possible original exceptional direction is not deleted or principal-centered away.
- No assertion is made that an exceptional `q0` actually exists.
- No whole-route estimate follows.

---

## 9. Claim classification table

| Claim | G676 status |
|---|---|
| `D_+ <= g <= Bu <= q_orig` | **exact / proved** |
| `q_orig = F H B u` | **exact physical ancestry** |
| retained `q_orig <= Q_partial` | **certified project cutoff** |
| `log D_max <<_A (log log N)^4` | **proved lemma** |
| Guo `q0 <= e^{R^rho}R^2` | **primary-source fact** |
| Guo bad-zero width `R^{-kappa}`, `kappa=gamma-200a`, `rho<kappa` | **primary-source fact** |
| Guo's own KMT calls share one LP conductor | **primary-source proved fact** |
| current H4 ancestry proves `log x ~ log N` for Guo's `x` | **NO** |
| current H4 ancestry proves `C <= e^{R^rho}` | **NO** |
| `N^{o(1)}` may be replaced by `R^{o(1)}` | **NO** |
| `R^{-kappa} log D_max -> 0` from current certified scales | **REFUTED as a deduction** |
| a ledger-admissible coherent pattern can violate the bridge | **yes, Section 4** |
| synchronization `(log log N)^4=o(R^kappa)` suffices | **proved conditional** |
| `log x~log N`, `log x=R^beta` suffices | **proved conditional** |
| all auxiliary twists are already `<=Q_R` | **NO** |
| all auxiliary twists share one enlarged LP window unconditionally | **OPEN** |
| minimal missing statement | **`LP_aux(R,N)` or scale synchronization** |
| H4 exceptional coherent main controlled | **NO** |
| Goldbach conjecture | **OPEN** |

---

## 10. Source ledger

Project inputs:

- `00_RESEARCH_PROTOCOL.md` — SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`.
- `tasks/G676.md` — `95fc20a647765b09d1e99a2a166eb84f056f70ca8204b72a0fdd8b826d219118`.
- Route118 — `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`.
- Route127 — `82f91b3cd33bb7124ffc5dd26d953fa45b71b61fce7af0d5e12d474db5c8ac0f`.
- Route303 — `10796c83044e52dfa91f70e966692242e80f1bd3a3306e3f4c3c44257bed0ec5`.
- Route317 — `402e7a1d85d78b09a54335a0984621649bf519318ac39885de81608b7b419c81`.
- G295 RESULT — `f782990cc2737d41c8caf3034ba816de6b9e6fa4610528f9d52f75da00f74e29`.
- G328 RESULT — `716ed1d7aed01a688d78aff416cd78d2ce0534d0250d027f36023a95b2c56529`.
- G408 RESULT — `b8a79a54a48cdae4f14ccc912ab6090d83ed59f719346d9ee74e7c7c2afa6710`.
- G434 RESULT — `ce3a4dc25928e3df13c0c4476ded9897cd37f285b48e60475bb8fe5d646d3184`.
- G520 RESULT — `a10895459c505e1628f9c495fe7ae2811cd5f67e15930e9219da7063cadc88eb`.
- G538 RESULT — `e45f211084aec9c89436de93130122a0d847e8b8221bfd1ca3e7043f18367bf6`.
- G610 RESULT — `bc52ebc223a2edcd82aa35c2a2e1fa352235fe2d37342b2ac566cae41a5c7fc8`.
- G639 RESULT — `2d967f9c1525249f91a332a61623f86a2a1e130af9a3a6d101c5e69f82809012`.
- G660 RESULT — `d40a14fdc9e50ee7a18eaed5d1a9f85286b8dc67a0194860afc109f49fb0528d`.

Primary sources read directly:

- Jizhou Guo, *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, arXiv:2608.23500v3, source archive SHA-256 `9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3`; Sections 9–10 audited directly.
- O. Klurman, A. P. Mangerel, J. Teräväinen, *Multiplicative functions in short arithmetic progressions*, primary `linnik.tex` SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`; `mainthms.tex` SHA-256 `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

No withdrawn/corrected theorem is used positively.

---

## Bottom line

G676 resolves the Route317 bridge question negatively at the current certification level:

\[
\boxed{
\log D_{\max}\ll_A(\log\log N)^4
\quad\text{is proved, but}\quad
R^{-\kappa}\log D_{\max}\to0
\quad\text{is not forced without an N--R synchronization.}
}
\]

The obstruction is not that the H4 mask conductor is too large; it is that two independently introduced asymptotic scales were never legally identified.  A single scale-synchronization lemma would repair the bookkeeping and recover the desired enlarged Landau–Page uniqueness window.  Until then the auxiliary real twists cannot all be declared nonexceptional from Guo/KMT ancestry alone.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
