# G692 RESULT — H4 N-to-R synchronization resolved by explicit scale normalization; direct Guo-shift attachment is impossible on the macroscopic face

Date: 2026-08-31  
Durable child: `goldbach-g692-260831`  
Logical session: `s_9785b8ccd1f5db6e79f215a0`

## Verdict

**REPAIR / POSITIVE CLOSURE OF THE AUXILIARY LANDAU–PAGE CONDUCTOR WINDOW, NOT OF H4. Goldbach remains OPEN.**

G692 traces the full H4 ancestry of Guo/KMT's super-parameter `R` and separates two questions that had been conflated.

1. **No earlier H4 normalization forces a quantitative Goldbach-`N` / Guo-`R` relation.** G676 was correct on this point. Guo's `R` first entered H4 through the Route219/G520 comparison with growing-shift Liouville theorems and was then retained as the scale attached to the possible KMT/Landau–Page exceptional conductor `q0`. No certified step ever identified Guo's ambient `x`, its KMT bases, or its permitted shifts with the physical Goldbach scales.
2. **A literal identification of the macroscopic H4 target `C` with Guo's shift `h` is in fact impossible in the source ranges.** The physical ancestry gives
   \[
   \boxed{\frac{N}{Q_\partial}\le C\le N,\qquad
   \log Q_\partial=O_A((\log\log N)^4),}
   \]
   hence `log C=(1+o(1))log N`. If `C<=H_R=e^{R^rho}`, then `R^rho >= (1-o(1))log N`. Guo simultaneously forces every KMT base in that outer family to satisfy `log X' >= (1/2)R^gamma`, with `gamma>rho`. Hence
   \[
   \log X'\gg (\log N)^{\gamma/\rho}\gg_A \log N
   \]
   for every fixed `A`, while every physical H4 summation/base scale is at most polynomial in `N`. Thus the macroscopic `d=1` H4 target cannot be a literal Guo growing shift in a source-legal physical theorem call.
3. **The auxiliary exceptional-conductor bookkeeping can nevertheless be closed noncircularly.** Use Guo's own explicit optimized parameter family with `eta=1/2`:
   \[
   \boxed{
   \beta=5,\quad \rho=\frac52,\quad \gamma=\frac{15}4,
   \quad a=\frac1{2000},\quad
   \kappa:=\gamma-200a=\frac{73}{20}.}
   \]
   For each fixed adversarial Goldbach target `N`, set
   \[
   \boxed{R_N:=(\log N)^{1/5},\qquad x:=N.}
   \]
   Then Guo's defining relation `log x=R^beta` holds exactly. All of Guo's own KMT calls remain inside the source's stated shift/base ranges; the physical H4 target `C` is **not** inserted as one of those shifts.
4. Let `q0(N)` be Guo/KMT's possible primitive real exceptional conductor at this explicit source scale. Then
   \[
   q_0\le \mathcal Q_N
   :=e^{R_N^\rho}R_N^2.
   \]
   The physical H4 mask ledger gives every auxiliary real twist conductor as
   \[
   \operatorname{cond}(\chi\psi_d)=q_0d,
   \qquad d\mid D_+,
   \qquad D_+\le Q_\partial.
   \]
   Define the **explicit, q0-independent** enlarged cutoff
   \[
   \boxed{T_N:=\mathcal Q_N Q_\partial.}
   \]
   Then every auxiliary conductor is `<=T_N`, and
   \[
   \boxed{R_N^{-\kappa}\log T_N\to0.}
   \]
   Consequently the inherited Guo/KMT zero strip lies inside a single Landau–Page uniqueness window all the way to `T_N`. There is therefore **at most one global primitive real exceptional direction** among the original KMT characters and every H4 auxiliary twist. If Guo's original exceptional `chi` exists, it occupies that unique slot and every distinct auxiliary quadratic twist is nonexceptional there. If Guo's original slot is empty, the enlarged window may still contain at most one auxiliary exceptional character; the redesigned H4 interface must retain that one character explicitly rather than declare the enlarged window empty.

Therefore the Route317/337 **auxiliary Landau–Page conductor-window gap is closed after replacing the unspecified Guo super-parameter by the explicit convention `R=R_N` and using one global exceptional label at cutoff `T_N`**. No new zero-free theorem is required.

This does **not** prove the H4 exceptional main small. Route337's other live issues remain: localized extraction on short `v` ranges, explicit finite exceptional mains, and the underlying fixed-target H4 correlation. Goldbach remains **OPEN**.

---

## 1. Where Guo's R actually entered H4

The relevant ancestry is now explicit.

### 1.1 Physical H4 before Guo

The hostile-certified H4 normalization reaches

\[
Ek+Bun=C,
\qquad BXY\asymp C,
\]
with fixed adversarial target and subpower selector variables. G479 records the exact physical target normalization

\[
\boxed{C=\frac{N}{gFH}.}
\tag{1.1}
\]

The Route118/127 selector ancestry gives the retained actual physical modulus

\[
q_{\rm orig}=FHBu
\tag{1.2}
\]
and, after the derivative high-modulus deletion,

\[
\boxed{q_{\rm orig}\le Q_\partial,\qquad
Q_\partial
=\mathscr R_{\rm phys}
\exp(C_A\log(2\mathscr R_{\rm phys})\log\log N),}
\tag{1.3}
\]
where

\[
\mathscr R_{\rm phys}=\exp((\log\log(3N))^3).
\tag{1.4}
\]
Thus

\[
\boxed{\log Q_\partial=O_A((\log\log N)^4).}
\tag{1.5}
\]

There is no Guo super-parameter in these identities.

### 1.2 G520: first Guo comparison

G520 imported Guo v3 as a possible theorem for the H4 sparse target-divisor family `h=C/d`. It already stated the crucial qualifier:

> if a selected H4 target lies inside Guo's permitted shift window, one may test Guo's exceptional arithmetic; if it lies outside, the theorem does not attach.

G520 did **not** prove `C<=H_R`, did not identify Guo's `x` with Goldbach `N`, and concluded that the growing-shift theorem itself does not estimate the reflected squarefree H4 component.

### 1.3 G538: q0 becomes an arithmetic label

G538 then used the possible Guo/KMT conductor `q0` to classify the divisor targets arithmetically through

\[
r_d=\frac{q_0}{(q_0,C/d)}.
\]

This was an exact divisibility diagnostic. G538 again explicitly said that the arithmetic-good branch is **not** a direct H4 theorem attachment because the reflection/weight/component interfaces remain mismatched.

### 1.4 G610 / Route279: q0 enters the H4 pole algebra

The exceptional character was next treated as an inherited primitive real character `chi` of conductor `q0`, with possible simple real zero `beta0`. The H4 primitive projector and reflection were analyzed algebraically, producing the exact exceptional pole and the coherent branch `q0/(q0,c) in {1,2}`.

At this stage `q0` functions as an exceptional-character label in H4 Mellin/Fourier algebra. No Guo growing-shift estimate is being applied to the physical `C`.

### 1.5 G639 -> G660 -> G676

G639 found that restoring `(M,g)=1` creates auxiliary twists outside the old unspecified Guo conductor ceiling. G660 proved exactly

\[
\operatorname{cond}(\chi\psi_d)=q_0d,
\qquad d\mid D_+,
\]
where

\[
D_+
=\prod_{\substack{p\mid g,\ p\text{ odd}\\p\nmid acq_0}}p.
\]
G676 then sharpened the physical size to

\[
\boxed{\log D_{\max}\ll_A(\log\log N)^4}
\tag{1.6}
\]
but correctly observed that an **unspecified independent** Guo `R` gives no comparison with (1.6).

Thus the ancestry contains no hidden N-to-R identification. The gap was introduced by leaving Guo's outer scale unspecified after using its exceptional conductor as an H4 arithmetic label.

**Classification:** exact project-ancestry audit.

---

## 2. Stronger physical fact: the heavy H4 target is macroscopic

G676 gives

\[
D_+\le g\le Bu\le q_{\rm orig}.
\tag{2.1}
\]
Since (1.2) says `q_orig=FHBu`,

\[
gFH\le Bu\,FH=q_{\rm orig}\le Q_\partial.
\tag{2.2}
\]
Insert this into (1.1):

\[
\boxed{
\frac{N}{Q_\partial}\le C\le N.}
\tag{2.3}
\]

By (1.5),

\[
\boxed{
\log C=\log N+O_A((\log\log N)^4)
=(1+o(1))\log N.}
\tag{2.4}
\]

So the `d=1` target is not merely “possibly macroscopic”: on every retained H4 row it is `N^{1-o(1)}`.

No analytic theorem or sign cancellation is used here.

**Classification:** `proved_lemma` from exact project identities.

---

## 3. Hostile no-go: C cannot be a literal Guo shift in a physical H4 call

Guo v3 fixes

\[
a>0,\qquad 0<\rho<\gamma<\beta,
\qquad \rho<\gamma-200a,
\]
and defines

\[
H_R=\lfloor e^{R^\rho}\rfloor.
\tag{3.1}
\]
Its progression-Fourier theorem only accepts

\[
1\le h\le H_R.
\tag{3.2}
\]

Suppose a literal H4 application sets the heavy selected shift

\[
h=C.
\]
Then by (2.4) and (3.2),

\[
R^\rho\ge\log C=(1-o(1))\log N.
\tag{3.3}
\]

But Guo's global KMT family simultaneously satisfies, for every sufficiently large `R`,

\[
\boxed{
\log X'\ge\frac12R^\gamma.}
\tag{3.4}
\]
Therefore

\[
\log X'
\gg
(\log N)^{\gamma/\rho}.
\tag{3.5}
\]
Since `gamma/rho>1`, for every fixed `A>0`,

\[
(\log N)^{\gamma/\rho}>A\log N
\]
eventually, and hence

\[
X'>N^A.
\tag{3.6}
\]

Every actual H4 variable in the positive equation

\[
Ek+Bun=C\le N
\]
is at most polynomial in `N`; in particular the natural Liouville/Möbius bases are `<=N^{O(1)}`. Thus no mapping of the physical H4 correlation to Guo's KMT base can satisfy both (3.2) and (3.4) once the physical macroscopic target is used as `h`.

So the old conditional phrase “if `C` lies in Guo's permitted shift range” can now be sharpened on the retained macroscopic H4 packet:

\[
\boxed{
\text{the literal }h=C\text{ Guo growing-shift theorem interface is asymptotically impossible.}}
\tag{3.7}
\]

This is not a contradiction of Guo. It proves that the H4 use of `q0` must be an exceptional-character bookkeeping interface, not a hidden application of Guo's fixed-shift correlation theorem.

**Classification:** `proved theorem-interface no-go`.

---

## 4. Source-legal explicit synchronization

Guo's primary Section 10 supplies, for every fixed `0<eta<1`,

\[
\beta=5,
\qquad
\rho=5\eta,
\qquad
\gamma=\frac52(1+\eta),
\qquad
 a=\frac{1-\eta}{1000}.
\tag{4.1}
\]
It verifies all super-parameter conditions and in particular

\[
\gamma-200a-\rho
=\frac{23}{10}(1-\eta)>0.
\tag{4.2}
\]

Take the completely explicit choice

\[
\boxed{\eta=\frac12.}
\]
Then

\[
\boxed{
\beta=5,
\quad \rho=\frac52,
\quad \gamma=\frac{15}{4},
\quad a=\frac1{2000},
\quad \kappa=\gamma-200a=\frac{73}{20}.}
\tag{4.3}
\]

For each physical Goldbach target `N`, define

\[
\boxed{R_N=(\log N)^{1/5},\qquad x=N.}
\tag{4.4}
\]
Then Guo's source identity is exact:

\[
\log x=R_N^\beta.
\tag{4.5}
\]

The source's own scales become

\[
H_{R_N}=\exp((\log N)^{1/2}+o(1)),
\tag{4.6}
\]

\[
\frac12(\log N)^{3/4}
\le \log X'\le2\log N
\tag{4.7}
\]
for the KMT bases in Guo's outer family, up to the source's harmless endpoint terms.

Thus **every call made inside Guo's proof remains exactly in its published/project-audited parameter regime**. We do not force the physical H4 target into (4.6); by Section 3 it should not be put there.

The construction (4.4) depends only on `N` and fixed source constants. It does not depend on `q0`, `D_+`, an exceptional zero, or any H4 row. There is therefore no circularity.

**Classification:** `proved explicit synchronization convention`, source-legal by Guo's primary parameter construction.

---

## 5. The G676 synchronization inequality now holds

From (4.3)--(4.4),

\[
R_N^\kappa=(\log N)^{73/100}.
\tag{5.1}
\]
Hence

\[
\boxed{
\frac{(\log\log N)^4}{R_N^\kappa}
=
\frac{(\log\log N)^4}{(\log N)^{73/100}}
\longrightarrow0.}
\tag{5.2}
\]

Combining with G676's physical conductor bound (1.6) gives

\[
\boxed{R_N^{-\kappa}\log D_{\max}\to0.}
\tag{5.3}
\]

Thus the exact synchronization requested by Route337 is obtained after fixing the previously unspecified source parameter.

This uses no target averaging and no sign.

**Classification:** `proved_lemma`.

---

## 6. Noncircular enlarged Landau–Page cutoff

Guo's primary global-conductor lemma gives

\[
q_0\le\mathcal Q_N,
\qquad
\mathcal Q_N:=e^{R_N^\rho}R_N^2.
\tag{6.1}
\]

The physical mask ledger gives

\[
d\mid D_+,\qquad D_+\le Q_\partial.
\tag{6.2}
\]

Instead of defining a cutoff using the unknown `q0D_max`, define the explicit function

\[
\boxed{T_N:=\mathcal Q_N Q_\partial.}
\tag{6.3}
\]

This depends only on the fixed target and the already-chosen requested logarithmic precision `A`. For the inherited exceptional character, G660 gives exactly

\[
\boxed{\operatorname{cond}(\chi\psi_d)=q_0d\le T_N.}
\tag{6.4}
\]

More generally, every primitive character `xi` occurring in Guo/KMT's source family has conductor `f<=Q_N`, while a mask character has conductor dividing some `d|D_+<=Q_partial`. Hence, without any coprimality assumption,

\[
\operatorname{cond}(\xi\psi_d)
\le \operatorname{lcm}(f,d)
\le fd
\le T_N.
\tag{6.4a}
\]

Thus `T_N` contains not only the exact `q0d` branch but every real character direction that can be generated from the source-family characters by the physical gcd mask.

Moreover

\[
\begin{aligned}
R_N^{-\kappa}\log T_N
&\le
R_N^{-\kappa}
\bigl(R_N^\rho+2\log R_N+\log Q_\partial\bigr)\\
&\ll
R_N^{\rho-\kappa}
+R_N^{-\kappa}\log R_N
+R_N^{-\kappa}(\log\log N)^4.
\end{aligned}
\tag{6.5}
\]

Here

\[
R_N^{\rho-\kappa}
=(\log N)^{-23/100},
\tag{6.6}
\]
and the other two terms also tend to zero. Therefore

\[
\boxed{R_N^{-\kappa}\log T_N\to0.}
\tag{6.7}
\]

This is stronger and cleaner than the earlier `T_aux=q0D_max` formulation because the cutoff is explicit before any exceptional conductor is selected.

**Classification:** `proved_lemma`.

---

## 7. Landau–Page closes the auxiliary exceptional-direction gap

The directly inspected Landau–Page form in Ford--Maynard--Tao, Lemma 2.1, says that for primitive characters of conductor at most `Q`, any zero not separated from `1` by a constant multiple of

\[
\frac1{\log(Q(1+|t|))}
\]
must be a real zero of one unique quadratic character.

Guo's possible KMT main comes from a real zero in the strip

\[
\theta>1-C R_N^{-\kappa}.
\tag{7.1}
\]

By (6.7), for sufficiently large `N`, this strip is narrower than the Landau–Page exceptional window at conductor cutoff `T_N`. Hence among **all** primitive real characters of conductor `<=T_N`, at most one can have a zero in (7.1).

If Guo/KMT's original exceptional character `chi` exists, its conductor `q0<=Q_N<=T_N` and its surviving main is associated to such a zero. It therefore occupies the unique Landau–Page direction. For every distinct auxiliary real twist produced by the H4 mask,

\[
\chi_d=\chi\psi_d,
\qquad d>1,
\]
G660 gives primitive conductor `q0d<=T_N`; uniqueness now forces `chi_d` to be nonexceptional in (7.1).

If Guo's original exceptional slot is empty, Landau--Page at `T_N` still allows at most one primitive real character in (7.1). Such a character, if an auxiliary twist actually realizes it, was outside the old Guo/KMT cutoff and must be retained as the **single enlarged-window exceptional direction** rather than silently discarded.

Accordingly define `chi_N^*` to be that unique primitive real character at cutoff `T_N`, if it exists. Then

\[
\boxed{
\text{after full H4 mask restoration there is at most one near-1 real exceptional direction }\chi_N^*.}
\tag{7.2}
\]

When Guo's original `chi` exists, `chi_N^*=chi`; otherwise `chi_N^*` is either absent or is the one possible newly exposed auxiliary direction. The exact H4 pole algebra is character-local and must keep this direction explicit in the latter case.

This closes **Route303/317's first conductor-range/source gap**: the issue is no longer uncontrolled proliferation or an unbounded conductor family, only the already-expected single explicit exceptional direction.

**Classification:** `literature-dependent proved application` of the directly inspected Landau–Page theorem plus Guo's primary global-conductor lemma and the exact G660 conductor ledger.

---

## 8. What has and has not been repaired

### Now closed

- the ambiguity between physical `N` and unspecified Guo `R`;
- the Route317 question whether auxiliary `q0d` twists can escape every common uniqueness window;
- the need for the hypothetical new theorem `LP_aux(R,N)`: ordinary Landau--Page at the explicit cutoff `T_N` suffices;
- the source-range concern for the bookkeeping interface: Guo's own calls use `x=N`, `R=R_N` and stay inside its own ranges, while physical H4 targets are not falsely inserted as Guo shifts;
- the exceptional-label ambiguity: use one global `chi_N^*` at cutoff `T_N`; it agrees with Guo's `chi` when the latter exists, and otherwise retains the at-most-one newly exposed auxiliary direction.

### Still open

- the actual coherent exceptional-main size;
- uniform localized extraction of the third pole when `v` can be short;
- finite short-row exceptional mains isolated after Route337;
- long-`V` exceptional extraction/recombination;
- the generic fixed-target H4 correlation beyond the exceptional bookkeeping;
- the Goldbach conjecture.

No Möbius, `kappa`, or root-number sign was spent to prove the conductor result. No positive norm was used.

---

## 9. Primary-source ledger

### Guo v3

Jizhou Guo, *Quantitative Logarithmic Chowla Correlations over Growing Shift Ranges*, arXiv:2608.23500v3, project-preserved source archive SHA-256

`9dbf542383507343814acda2b4dccb19d81cf6ea77f58c54a5767e807f843eb3`.

Directly inspected under `outputs/G692/sources/guo/`:

- `sections/08_progression_fourier.tex`: super-parameter region, `H_R=e^{R^rho}`, `Omega=R^2`, local base/shift ranges;
- `sections/09_exceptional_modulus.tex`: `log x=R^beta`, global KMT base band, `q0<=e^{R^rho}R^2`, zero strip and Landau–Page comparison;
- `sections/10_superpolylog_transfer.tex`: explicit optimized parameter family (4.1).

No withdrawn/corrected theorem is used positively.

### KMT

Klurman--Mangerel--Teräväinen, *Multiplicative functions in short arithmetic progressions*:

- `outputs/G692/sources/kmt/mainthms.tex`, SHA-256
  `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`;
- `outputs/G692/sources/kmt/linnik.tex`, SHA-256
  `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`.

The Möbius corollary explicitly retains/excludes multiples of one possible exceptional modulus using Landau–Page/Siegel-zero machinery.

### Landau–Page

Kevin Ford, James Maynard, Terence Tao, *Chains of large gaps between primes*, Lemma 2.1 (Landau–Page theorem), preserved text SHA-256

`91cb1390b7c85026c973d27bf1ca890029e0c9d3b94ea05565f6295069398803`.

Directly inspected statement: for primitive conductor at most `Q`, zeros either have the standard `1/log(Q(1+|t|))` separation or there is one unique real quadratic exceptional direction.

---

## 10. Project-source ledger

Key certified inputs:

- Route118 selector compression: `39d2753d51674a508fdf45cc87417fda1809d127184a74589e9663020730401f`;
- Route127 derivative cutoff: `82f91b3cd33bb7124ffc5dd26d953fa45b71b61fce7af0d5e12d474db5c8ac0f`;
- G295: `f782990cc2737d41c8caf3034ba816de6b9e6fa4610528f9d52f75da00f74e29`;
- G328 hostile audit: `716ed1d7aed01a688d78aff416cd78d2ce0534d0250d027f36023a95b2c56529`;
- G479 physical H4 normalization: `96e5f918f8f480d4fa88e4c18dab027cde96dbcf802deab954dfeb25db924294`;
- G520 first Guo/H4 comparison: `a10895459c505e1628f9c495fe7ae2811cd5f67e15930e9219da7063cadc88eb`;
- G538 one-conductor arithmetic: `e45f211084aec9c89436de93130122a0d847e8b8221bfd1ca3e7043f18367bf6`;
- Route303: `10796c83044e52dfa91f70e966692242e80f1bd3a3306e3f4c3c44257bed0ec5`;
- G610 repaired exceptional pole channel: `bc52ebc223a2edcd82aa35c2a2e1fa352235fe2d37342b2ac566cae41a5c7fc8`;
- G639 source/localizer audit: `2d967f9c1525249f91a332a61623f86a2a1e130af9a3a6d101c5e69f82809012`;
- G660 exact auxiliary conductor ledger: `d40a14fdc9e50ee7a18eaed5d1a9f85286b8dc67a0194860afc109f49fb0528d`;
- Route317: `402e7a1d85d78b09a54335a0984621649bf519318ac39885de81608b7b419c81`;
- G676: `98775c672bf80c04a8bde8805c387c5357d3788cde61b69da88b71cc5b7fbb3b`;
- Route337: `343eddb2bb3ae17d45630de703c380bb3ee6cbb9d1bde48decb6cd435d414881`.

---

## 11. Exact diagnostic

`outputs/G692/checker.py` verifies the exact rational exponents for `eta=1/2`:

\[
\rho/\beta=1/2,
\quad
\gamma/\beta=3/4,
\quad
\kappa/\beta=73/100,
\quad
(\kappa-\rho)/\beta=23/100,
\quad
\gamma/\rho=3/2.
\]

It also numerically diagnoses the asymptotic monotonicity of

\[
(\log\log N)^4(\log N)^{-73/100},
\qquad
(\log N)^{-23/100},
\]
and the direct-shift base conflict. It returned `PASS`.

The finite/numerical part is diagnostic only; all asymptotic statements above are proved symbolically.

---

## Final classification

| Claim | G692 status |
|---|---|
| certified ancestry already forces N-to-R relation | **NO** |
| physical `log Dmax << (loglog N)^4` | **inherited proved** |
| physical H4 `C>=N/Q_partial=N^{1-o(1)}` | **proved lemma** |
| literal macroscopic `h=C` Guo theorem attachment | **source-range impossible** |
| explicit Guo choice `eta=1/2` | **primary-source literature fact** |
| `R_N=(log N)^(1/5)`, `x=N` is source-legal | **proved construction** |
| `(loglog N)^4=o(R_N^kappa)` | **proved** |
| explicit cutoff `T_N=Q_N Q_partial` contains every auxiliary twist | **proved** |
| `R_N^-kappa log T_N ->0` | **proved** |
| one LP window contains all original + auxiliary real twists | **literature-dependent proved application** |
| at most one global exceptional label `chi_N^*` after restoration | **literature-dependent proved application** |
| `chi_N^*=chi_Guo` when Guo's original exceptional character exists | **proved by LP uniqueness** |
| no exceptional direction exists when Guo's original slot is empty | **NOT claimed; at most one enlarged-window direction may remain explicit** |
| Route317/337 auxiliary-conductor synchronization gap | **CLOSED / REPAIRED** |
| localized exceptional third-pole/main estimate | **OPEN** |
| whole H4 | **OPEN** |
| Goldbach | **OPEN** |

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
