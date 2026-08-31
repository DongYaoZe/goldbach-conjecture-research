# G660 RESULT — exact H4 auxiliary-conductor ledger

Date: 2026-08-31
Durable child: `goldbach-g660-260831`

## Verdict

\[
\boxed{\textbf{REPAIR / SOURCE GAP SHARPLY ISOLATED, NOT CLOSED}}
\]

For the coherent Route303 H4 row
\[
M=c-an,\qquad g=(Bu,C),\qquad(a,c)=1,
\]
with inherited primitive real exceptional character `chi` of conductor `q0`, G660 completely classifies the primitive conductors introduced by restoring the exact `(M,g)=1` mask.

Put
\[
\mathcal Q_R=e^{R^\rho}R^2,\qquad \kappa=\gamma-200a,
\]
and define
\[
\boxed{D_+(g,a,c;q_0)=\prod_{\substack{p\mid g\\p\text{ odd}\\p\nmid acq_0}}p.}
\tag{660.1}
\]
Every auxiliary twist has exact primitive conductor
\[
\boxed{\operatorname{cond}(\chi\psi_d)=q_0d,\qquad d\mid D_+.}
\tag{660.2}
\]
Only the quadratic choices of `psi_d` can be new Landau--Page exceptional real directions. Hence the existing Guo/KMT uniqueness theorem covers exactly
\[
\boxed{q_0d\le\mathcal Q_R,}
\tag{660.3}
\]
and the source-uncontrolled products are precisely
\[
\boxed{d\mid D_+,\qquad d>\mathcal Q_R/q_0.}
\tag{660.4}
\]

The inherited H4 bound `D_+<=g<=Bu=N^{o(1)}` does **not** imply (660.3) and does not compare `log D_+` to the Guo super-parameter `R`. Thus the statement “the original chi pole is the only near-1 exceptional direction after full exact mask restoration” is **not yet source-certified**.

If
\[
D_{\max}(R)=\sup_{\text{physical coherent H4 rows}}D_+(g,a,c;q_0),
\]
then the existing Landau--Page architecture extends to all mask twists once one proves
\[
\boxed{R^{-\kappa}\log D_{\max}(R)\to0.}
\tag{660.5}
\]
Equivalently, without (660.5), the minimal enlarged-window theorem needed is uniqueness of a primitive real character with a zero in the inherited strip
\[
\theta>1-C R^{-\kappa}
\]
through the exact cutoff
\[
\boxed{T_{\rm aux}=q_0D_{\max}(R).}
\tag{660.6}
\]

**H4 and Goldbach remain OPEN.**

---

## 1. Exact prime-by-prime mask classification

Write
\[
1_{(M,g)=1}=\prod_{p\mid g}1_{p\nmid M}.
\]
Because `(a,c)=1`, every `p|g` has exactly one of the following forms.

1. **`p|a`.** Then `p\nmid c` and `M\equiv c\ne0 (mod p)`. The mask is automatic; no character is created.
2. **`p|c`.** Then `p\nmid a` and `p|M iff p|n`. The factor is the principal local character `1_{p\nmid n}`. It can enlarge a displayed ambient modulus but leaves the primitive conductor equal to `q0`.
3. **`p\nmid ac`.** For odd `p`, with `r_p=ca^{-1} mod p`,
   \[
   p\mid M\iff n\equiv r_p\pmod p,
   \]
   and exactly
   \[
   1_{n\equiv r_p(p)}=\frac1{p-1}\sum_{\psi\bmod p}\overline{\psi(r_p)}\psi(n).
   \tag{660.7}
   \]
   Every nonprincipal `psi mod p` is primitive of conductor `p`.

Route303's coherent exceptional branch has
\[
q_0/(q_0,c)\in\{1,2\}.
\]
Thus every odd prime factor of `q0` divides `c`. Therefore every odd dangerous prime `p\nmid ac` is automatically coprime to `q0`, and a nonprincipal local twist has exact conductor `q0p`.

If `p=2` is dangerous, then `a,c` are odd and the mask forces `n` even. Coherence then forces `q0` odd; writing `n=2n'` gives only the constant `chi(2)` and does not enlarge the conductor. There is no nonprincipal character modulo `2`.

So **genuine conductor enlargement comes only from odd dangerous primes**.

**Classification: proved lemma.**

---

## 2. Full product conductor and real directions

In a complete product-expansion term, let `d` be the product of dangerous odd primes where a nonprincipal local character is selected. Then `d|D_+`, `(d,q0)=1`, and the product `psi_d` is primitive modulo `d`. Primitivity for coprime conductor products yields (660.2) as an exact equality.

The inherited `chi` is real. For an odd prime, the only nonprincipal real character is quadratic. Hence `chi psi_d` is real iff every selected nonprincipal local character is quadratic. Consequently each squarefree `d|D_+` supplies at most one potential new exceptional direction,
\[
\chi_d=\chi\left(\frac{\cdot}{d}\right),
\qquad \operatorname{cond}(\chi_d)=q_0d.
\tag{660.8}
\]
All other auxiliary twists are complex and are not Siegel/Landau--Page exceptional real characters.

The number of conductor products is at most `tau(g)=N^{o(1)}`. This is a family ledger only; no sign cancellation is claimed.

**Classification: proved lemma.**

---

## 3. Source-certified safe sector

Primary/source manuscripts read directly:

- Guo exceptional-modulus source `outputs/G610/sources/guo_exceptional_modulus.tex`, SHA-256 `698796585d87045f8316172c642cb84a9a64a307955113e28cfed85300cdead2`;
- KMT Linnik source, SHA-256 `39c229b951dbd2f4757ea78d6164e0685271bce75ac703633f4633d89c52131a`;
- KMT main theorem source, SHA-256 `48ae4146428eb2b6bcb2c9334fc1744dde4eb3635893857683980bcb011debd6`.

Guo's Global exceptional conductor lemma works with primitive conductors at most
\[
\mathcal Q_R=e^{R^\rho}R^2
\]
and the KMT bad-zero strip
\[
\theta>1-C R^{-\kappa},\qquad \kappa=\gamma-200a.
\]
Its Landau--Page inclusion is explicitly justified by
\[
R^{-\kappa}\log\mathcal Q_R\to0.
\tag{660.9}
\]
Therefore every auxiliary real twist with `q0d<=Q_R` lies in the same source-certified uniqueness window. Since the inherited `chi` already occupies the possible exceptional direction, every distinct `chi_d`, `d>1`, in that range is zero-free in the inherited bad-zero strip.

### G660.A — safe-window uniqueness

> On every coherent Route303 row, after exact restoration of `(M,g)=1`, the original `chi` is the only possible near-1 real exceptional direction among auxiliary twists whose primitive conductor is at most `Q_R`; equivalently, among `d|D_+` satisfying `d<=Q_R/q0`.

**Classification: literature-dependent proved application.**

---

## 4. Exact escaping family

The only potential exceptional twists not covered by G660.A are the quadratic products
\[
d\mid D_+,
\qquad d>\mathcal Q_R/q_0,
\]
whose primitive conductor is exactly `q0d>Q_R`.

Current H4 anatomy gives only
\[
D_+\le g\le Bu=N^{o(1)}.
\]
This does not imply `q0D_+<=Q_R`: the source permits `q0` anywhere up to `Q_R`, so even one dangerous odd prime may move the full twist outside the cutoff. Nor does `N^{o(1)}` imply the required comparison with the independent Guo parameter `R`.

This is a source-interface no-go, not a counterexample to Guo/KMT and not a claim that a second exceptional zero exists.

**Classification: OPEN.**

---

## 5. Minimal repair and exact physical structure

Let `T_aux=q0D_max`. To keep the same bad-zero strip inside one Landau--Page window at this larger cutoff, it is sufficient that
\[
R^{-\kappa}\log T_{\rm aux}\to0.
\]
The `q0` part is already controlled by (660.9), so the genuinely new condition is exactly (660.5).

If future H4 bookkeeping proves (660.5), the standard Landau--Page architecture suffices and no new exceptional-zero theorem is needed. Otherwise the minimal new theorem is uniqueness through cutoff `T_aux` in the unchanged strip.

The exact `B/u/q0` anatomy does not presently yield this. For `p|D_+`, the prime divides both `Bu` and `C` but neither `a=Bu/g` nor `c=C/g`; it is an exact one-copy common prime absorbed into squarefree `g`. On `r_g=1`, `q0D_+|C`; on `r_g=2`, `q0D_+|2C`. These are target-scale divisibilities, not bounds by `Q_R`.

---

## 6. Exact diagnostic and final classification

A Local Shell Python diagnostic checked the local congruence trichotomy on **128,205** squarefree-g prime fibers with no failure and verified sample safe/escape conductor ledgers. This is finite diagnostic evidence only.

| Item | G660 verdict |
|---|---|
| mask prime trichotomy | **PASS / proved** |
| odd dangerous primes coprime to `q0` | **PASS / proved** |
| dangerous prime `2` creates no new conductor | **PASS / proved** |
| exact full twist conductor `q0d` | **PASS / proved** |
| only quadratic d-products can be new exceptional directions | **PASS / proved** |
| original `chi` unique for `q0d<=Q_R` | **PASS / source-certified** |
| every physical `d` lies in old window | **NOT PROVED** |
| `g<=N^{o(1)}` implies the needed R-window relation | **NO** |
| escaping quadratic products | **OPEN** |
| minimal size repair | `R^{-kappa} log D_max ->0` |
| Route303 first source gap | **EXACTLY NARROWED, NOT CLOSED** |
| H4 / Goldbach | **OPEN / OPEN** |

The first attempted Local Shell `file_write` for this RESULT encountered a transient transport 502 and created no file; this successful write is the only `RESULT.md` creation.
