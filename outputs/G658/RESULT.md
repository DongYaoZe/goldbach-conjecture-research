# G658 RESULT — positivity-only deletion of the prescribed-window J=8 U1 equality component

Date: 2026-08-31
Durable child: `goldbach-g658-260831`

## Verdict

\[
\boxed{\textbf{PASS — THE FULL PRESCRIBED-WINDOW }J=8\textbf{ CENTRAL EQUALITY COMPONENT IS }o(N/\log N)\textbf{ BY POSITIVITY ALONE}.}
\]

No zero-shift compensation, literal-diagonal subtraction, proportional projector, or reuse of Möbius/kappa/root-number signs is needed.

On the hostile-certified exact-equality packet, let the physical residual family consist of **exactly eight primes in fixed prescribed positive-power windows**, with deterministic one-count. Then the complete component, including

- every bounded nonzero equality shift;
- the **entire** proportional `k=0` Gram;
- the literal diagonal;
- every admissible one-window and higher swap face;
- every cross-window matching/permutation face allowed by overlapping prescribed windows;
- all certified `a,m` dyads, Route125 lift, smooth/material/frequency/gcd restoration under `B_eq=6`,

obeys

\[
\boxed{
|\mathcal U^{\rm eq}_{J=8}|
\ll
N(\log N)^{-3/2+o(1)}
+N^{1-c}
=o\!\left(\frac N{\log N}\right)
}
\tag{658.1}
\]

for the maintained strict U1 equality range, with `c>0` denoting the inherited fixed-power margin on already-certified companion terms.

The binding term is the **literal proportional diagonal**, not a nonzero shift and not an off-diagonal swap face.

The exact positivity-ledger boundary is

\[
\boxed{J=7.}
\]

Indeed the same argument gives only

\[
\boxed{
|\mathcal U^{\rm eq}_{J=7}|
\ll N(\log N)^{-1+o(1)},
}
\tag{658.2}
\]

so `J=7` is exactly critical and does **not** yield the required little-oh from positivity alone. Thus the smallest integer certified by this positivity-only architecture is

\[
\boxed{J_{\min}^{\rm positivity}=8.}
\tag{658.3}
\]

This is a theorem for the deterministic prescribed-window component only. It is **not** a theorem for unrestricted `Omega(r)=8`, not a whole U1 equality closure, and not a proof of Goldbach.

---

## 1. Exact equality geometry

Write

\[
L=\log N,
\qquad
Q_0=N^{1/2},
\qquad
P=N^\beta,
\qquad
H=N^{\beta-1/2},
\]

and at exact U1 equality

\[
\boxed{
R=H^2,
\qquad
RG=Q_0,
\qquad
HRG=P.
}
\tag{658.4}
\]

The hostile-certified joint character-energy incidence is

\[
h_1r_2p_2-h_2r_1p_1=kn,
\tag{658.5}
\]

with `n~P` prime and `k=O(1)` on the actual compact packet.

For nonzero `k`, Route291 supplies the certified two-prime/residual-density estimate used in Section 5.

For `k=0`, G658 independently rederives the complete proportional support before using any zero-shift estimate.

---

## 2. Independent proof of the complete proportional zero-shift parameterization

At `k=0`,

\[
h_1r_2p_2=h_2r_1p_1.
\tag{658.6}
\]

The giant primes have size `p_i~G`, whereas

\[
|h_i|r_j\ll HR.
\]

Throughout

\[
\frac9{16}<\beta<\frac7{12},
\]

one has

\[
\frac G{HR}=N^{3-5\beta},
\qquad
3-5\beta>\frac1{12}.
\tag{658.7}
\]

Hence `G>>HR` by a fixed power. If `p_1!=p_2`, primality in (658.6) forces `p_1|h_1r_2`, impossible for sufficiently large `N`. Therefore

\[
\boxed{p_1=p_2=p.}
\tag{658.8}
\]

Now put

\[
s=(r_1,r_2),
\qquad
r_1=as,
\qquad
r_2=bs,
\qquad
(a,b)=1.
\]

Equation (658.6) becomes

\[
h_1b=h_2a.
\]

Coprimality gives the exact parameterization

\[
\boxed{
h_1=\sigma ad,
\qquad
h_2=\sigma bd,
}
\tag{658.9}
\]

with one common sign `sigma` and one positive common multiplier `d`.
The compact material support therefore implies

\[
\boxed{d\max(a,b)\ll H,}
\tag{658.10}
\]

and every nonliteral ratio face necessarily satisfies

\[
\boxed{\max(a,b)\ll H.}
\tag{658.11}
\]

Thus the complete zero shift is exactly the proportional family; no additional zero-shift geometry is hidden.

**Classification:** `proved_lemma`, independently from the Route253/291 statement.

---

## 3. Prescribed-window residual model and deterministic one-count

Fix `J` prescribed positive-power prime windows. A residual in the component has a deterministic one-count representation

\[
r=\prod_{j=1}^J t_j,
\qquad
 t_j\in I_j\text{ prime},
\qquad
|I_j|\asymp X_j=N^{\theta_j+o(1)},
\quad \theta_j>0,
\tag{658.12}
\]

with

\[
\prod_jX_j\asymp R.
\]

The deterministic convention is essential: a residual integer is counted once even if overlapping windows would otherwise permit several slot labelings.

Vaughan's Selberg-sieve/Brun--Titchmarsh upper bound gives, on every fixed positive-power window,

\[
\#\{p\in I_j:p\text{ prime}\}
\ll \frac{X_j}{L}.
\tag{658.13}
\]

Therefore the one-copy absolute residual mass is

\[
\boxed{
W_{\mathcal R_J}\ll_J R L^{-J+o(1)}.
}
\tag{658.14}
\]

This is the prescribed-window one-count theorem from Route291, here checked against the primary upper-sieve source.

Repeated-prime coincidences inside one residual, if two prescribed windows overlap, lie on lower-dimensional positive-power diagonals. They lose a fixed power of `N` relative to the generic window volume and are therefore harmless for the fixed-log ledger. They do not create a worse proportional Gram.

This remains distinct from unrestricted `Omega(r)=J`; no such unrestricted claim is made.

---

## 4. Complete proportional Gram bounded positively

Consider two residuals `r_1,r_2` in the prescribed family. Work on a squarefree main stratum; lower-dimensional repeated-prime strata are fixed-power smaller as noted above.

Let

\[
c=\#\{\text{common actual prime factors of }r_1,r_2\},
\qquad
j_*:=J-c.
\tag{658.15}
\]

Then:

- the gcd `s=(r_1,r_2)` contains the `c` common primes;
- the reduced quotient `a=r_1/s` contains `j_*` unmatched primes;
- the reduced quotient `b=r_2/s` contains `j_*` unmatched primes;
- the union of the two residual prime sets contains exactly
  \[
  c+2j_*=J+j_*
  \]
  distinct prime variables.

The statement uses **actual common prime values**, not slot labels. Hence it automatically includes cross-window matches when prescribed windows overlap.

### 4.1 Swap and permutation faces

If a common prime occupies different labeled windows in the two deterministic representations, record that common value by a partial matching between the two slot sets. For fixed `J`, the number of possible partial matchings/permutations is `O_J(1)`.

A pure permutation that represents the same residual integer does not create a second physical state because deterministic one-count selects one representation. It lies on the literal residual diagonal `r_1=r_2`.

Thus every genuine off-diagonal swap/permutation face has

\[
\boxed{j_*\ge1.}
\tag{658.16}
\]

### 4.2 Pair one-count mass

Let

\[
A=\max(a,b).
\]

Since both residuals lie on the same compact `R`-dyad, `a` and `b` are comparable at power scale. For any fixed overlap/matching pattern, the product of the scales of all distinct prime variables is

\[
\asymp \frac{R^2}{s}\asymp RA.
\tag{658.17}
\]

There are `J+j_*` distinct prime variables, so repeated application of (658.13) gives the absolute pair mass

\[
\boxed{
\mathcal C_{J,j_*}(A)
\ll_J
RA\,L^{-J-j_*+o(1)}.
}
\tag{658.18}
\]

No sign is used.

### 4.3 Frequency and giant-prime restoration inside the zero face

By (658.10), a surviving proportional face has at most

\[
O\!\left(\frac HA+1\right)
\]

choices for the common frequency multiplier. Since support itself forces `A<<H`, this is

\[
O(H/A).
\]

The common giant prime contributes

\[
\ll \frac GL.
\]

Hence every overlap class with `j_*` unmatched primes per residual obeys

\[
\begin{aligned}
\mathcal I_{n,0}^{J,j_*}
&\ll
\frac GL\,
\frac HA\,
RA\,L^{-J-j_*+o(1)}\\
&=
GHR\,L^{-J-j_*-1+o(1)}\\
&=
\boxed{
P L^{-J-j_*-1+o(1)}.
}
\end{aligned}
\tag{658.19}
\]

using `GHR=P`.

This is a **pure positive support bound**.

### 4.4 Literal diagonal

The literal residual diagonal has

\[
r_1=r_2,
\qquad
s=r_1=r_2,
\qquad
a=b=1,
\qquad
j_*=0.
\]

Then (658.19) is

\[
\boxed{
\mathcal I_{n,0}^{J,\rm diag}
\ll
P L^{-J-1+o(1)}.
}
\tag{658.20}
\]

This is the largest zero-shift logarithmic scale.

### 4.5 All nonliteral faces

Every genuine swap/permutation face has `j_*>=1`, so

\[
\boxed{
\mathcal I_{n,0}^{J,\rm off}
\ll
P L^{-J-2+o(1)}.
}
\tag{658.21}
\]

for the largest possible off-diagonal face, with still stronger powers of `L^{-1}` when more unmatched prime factors occur.

Summing all `O_J(1)` overlap/matching patterns therefore yields the **complete** zero-shift Gram bound

\[
\boxed{
\mathcal I_{n,0}^{J,\rm all}
\ll
P L^{-J-1+o(1)}.
}
\tag{658.22}
\]

No proportional centering, diagonal compensation, or sign cancellation has been used.

**Classification:** `proved_lemma` from exact proportional support + primary one-dimensional upper sieve.

---

## 5. Nonzero equality shifts

Route291 hostile-certifies that for exactly `J` prescribed-window residual primes and every fixed bounded `k!=0`,

\[
\boxed{
\mathcal I_{n,k}^{J,\ne0}
\ll
P L^{-2J-2+o(1)}.
}
\tag{658.23}
\]

The `L^{-2}` is the dimension-two giant-prime sieve gain; the `L^{-2J}` is the two-copy prescribed residual density.

The actual central equality packet has `k=O(1)`, so the positive sum over all nonzero shifts costs no fixed logarithmic exponent in Route301's concrete normalization.

Once the support estimate is taken, all physical Möbius/kappa/root-number signs are discarded and never invoked again.

**Classification:** hostile-certified project theorem + primary-source sieve audit.

---

## 6. Complete physical restoration with B_eq=6

Route301 hostile-certifies the conservative complete-central equality energy restoration budget

\[
\boxed{B_{eq}=6.}
\tag{658.24}
\]

It excludes the explicit Route291 sieve/residual-density factors and already covers, in the concrete maintained implementation,

- one Route125 lift logarithm linearly;
- the two global `a,m` arithmetic dyad families;
- hard-prime reassembly at natural scale;
- two-dimensional Abel/Stieltjes restoration of quotient shares;
- smooth/material/frequency restoration;
- bounded equality shifts;
- binding gcd/numerator layers.

No zero-shift projector cost is present because G658 uses no projector at all.

After restoring the natural `Q_0` energy family, (658.22)--(658.23) give

\[
\boxed{
\mathcal E_{J,0}^{\rm full}
\ll
Q_0P L^{-J-1+6+o(1)}
=
Q_0P L^{5-J+o(1)},
}
\tag{658.25}
\]

and

\[
\boxed{
\mathcal E_{J,\ne0}^{\rm full}
\ll
Q_0P L^{-2J-2+6+o(1)}
=
Q_0P L^{4-2J+o(1)}.
}
\tag{658.26}
\]

For every fixed `J>=1`, the complete positive zero shift is the larger of these two bounds.

The maintained equality energy-to-linear relation is

\[
|\mathcal U_J^{\rm eq}|
\ll
\frac{Q_0}{\sqrt H}\,
(\mathcal E_J^{\rm full})^{1/2},
\tag{658.27}
\]

with exact power identity

\[
\boxed{
\frac{Q_0}{\sqrt H}(Q_0P)^{1/2}=N.
}
\tag{658.28}
\]

Therefore

\[
\boxed{
|\mathcal U_J^{\rm eq}|
\ll
N L^{(5-J)/2+o(1)}
}
\tag{658.29}
\]

up to the previously certified fixed-power-negligible companion pieces.

---

## 7. J=8 closes the full prescribed-window equality component

Insert `J=8` into (658.25):

\[
\mathcal E_{8,0}^{\rm full}
\ll
Q_0P L^{-3+o(1)}.
\tag{658.30}
\]

Thus

\[
\boxed{
|\mathcal U_{8,0}^{\rm eq}|
\ll
N L^{-3/2+o(1)}.
}
\tag{658.31}
\]

The largest nonliteral one-swap/permutation face has one extra logarithm:

\[
\mathcal E_{8,0}^{\rm one\ swap}
\ll Q_0P L^{-4+o(1)},
\]

hence

\[
|\mathcal U_{8,0}^{\rm one\ swap}|
\ll N L^{-2+o(1)}.
\tag{658.32}
\]

The nonzero shifts are much smaller:

\[
\mathcal E_{8,\ne0}^{\rm full}
\ll Q_0P L^{-12+o(1)},
\]

so

\[
|\mathcal U_{8,\ne0}^{\rm eq}|
\ll N L^{-6+o(1)}.
\tag{658.33}
\]

Hence the literal diagonal is binding, and the complete prescribed-window component satisfies

\[
\boxed{
|\mathcal U_8^{\rm eq}|
\ll N L^{-3/2+o(1)}
=o(N/L).
}
\tag{658.34}
\]

This is the requested end-to-end positivity-only deletion.

**Classification:** `proved component theorem` from hostile-certified Routes291/301 plus the independently proved complete-zero-Gram lemma.

---

## 8. Exact J=7 boundary

For `J=7`, the complete positive zero-shift energy is

\[
\mathcal E_{7,0}^{\rm full}
\ll
Q_0P L^{-2+o(1)}.
\tag{658.35}
\]

Therefore

\[
\boxed{
|\mathcal U_{7,0}^{\rm eq}|
\ll
N L^{-1+o(1)}.
}
\tag{658.36}
\]

The nonzero part is far smaller:

\[
|\mathcal U_{7,\ne0}^{\rm eq}|
\ll
N L^{-5+o(1)}.
\tag{658.37}
\]

Thus `J=7` is exactly the **positivity-only ledger boundary**: the complete literal diagonal consumes all available fixed logarithmic margin. The bound `N L^{-1+o(1)}` is not `o(N/L)` and cannot be promoted by treating the `L^{o(1)}` factor as a saving.

Therefore

\[
\boxed{
J_{\min}^{\rm positivity}=8,
\qquad
J=7\text{ boundary.}
}
\tag{658.38}
\]

This is a sufficiency/boundary statement for the current certified positive architecture, not a lower-bound theorem saying no different argument could ever handle `J=7`.

---

## 9. Sign / positivity audit

Every contribution used for (658.22), (658.25), and (658.26) is bounded by absolute support or nonnegative energy.

In particular:

- no residual Möbius sign is used on the literal diagonal;
- no `mu(a)mu(b)` cancellation is invoked on off-diagonal ratio faces;
- no kappa/root-number oscillation is reused after the energy norm;
- no cancellation is claimed between distinct swap/permutation patterns;
- no cancellation is claimed between `k=0` and `k!=0`;
- no target average is introduced;
- no proportional projector or compensation identity is used.

The result is therefore genuinely **positivity only** after the inherited exact algebraic reductions.

---

## 10. Primary-source provenance

Positive external input checked directly:

**Robert C. Vaughan, Math 571 Chapter 4: The Selberg Sieve, 13 January 2025.**

Cached primary text:

`outputs/G597/sources/vaughan_selberg_sieve.txt`

SHA-256:

`b418ecb3c0908e2cd0f69e096177b7dab2af75403fcf0a03fe9cd72bdfae87cd`.

Directly checked:

- Theorem 1 (Selberg): general nonnegative upper sieve;
- the prime/arithmetic-progression upper-sieve / Brun--Titchmarsh estimate, giving `X/log X` on a modulus-one positive-power window;
- the twin-prime/dimension-two calculation giving the `X/(log X)^2` upper-sieve scale.

The actual arbitrary-slope two-linear-form admissibility/root count in the nonzero U1 equality geometry is inherited only through hostile-certified Route291 and is not inferred from the unit-slope twin-prime example.

The `B_eq=6` restoration is used as the hostile-certified project theorem Route301, not re-created from unrelated external estimates.

No withdrawn/corrected source is used positively.

---

## 11. Diagnostic exact check

A transient exact Python ledger check verified for `J=1,...,10`:

\[
\text{nonzero linear exponent}=2-J,
\]

\[
\text{literal-zero linear exponent}=\frac{5-J}{2},
\]

\[
\text{one-swap zero exponent}=\frac{4-J}{2},
\]

as well as the overlap identity

\[
c+2(J-c)=J+(J-c).
\]

In particular:

- `J=8`: literal zero `-3/2`, one-swap `-2`, nonzero `-6`;
- `J=7`: literal zero `-1`, one-swap `-3/2`, nonzero `-5`.

The checker returned `CHECK=PASS`. It is diagnostic only.

---

## 12. Classification

| Claim | G658 status |
|---|---|
| Routes291/301 | hostile-certified project inputs |
| exact `k=0` implication `p1=p2` | **proved_lemma independently** |
| exact gcd/proportional parameterization | **proved_lemma independently** |
| prescribed-window one-count `L^-J` | **literature + proved counting** |
| all cross-window swap/permutation patterns reducible to actual gcd overlap skeleton | **proved_lemma** |
| literal diagonal raw scale `P L^(-J-1+o(1))` | **proved positive bound** |
| genuine off-diagonal ratio face raw scale at most `P L^(-J-2+o(1))` | **proved positive bound** |
| complete proportional Gram raw scale `P L^(-J-1+o(1))` | **proved positive bound** |
| nonzero shifts `P L^(-2J-2+o(1))` | hostile-certified Route291 |
| full equality restoration `B_eq=6` | hostile-certified Route301 |
| complete prescribed `J=8` equality component | **PROVED: `N L^-3/2+o(1)=o(N/L)`** |
| `J=7` | **exact positivity-ledger boundary `N L^-1+o(1)`; not sufficient** |
| zero-shift projector/compensation used | **NO** |
| unrestricted `Omega(r)=8` | **NOT COVERED** |
| whole U1 equality | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Hostile-ready component theorem

> **Theorem G658.** Fix the maintained exact central U1 equality packet and a deterministic residual family whose members consist of exactly eight primes in fixed prescribed positive-power windows, with deterministic one-count. Assume the hostile-certified Route291 local equality incidence/sieve hierarchy and the hostile-certified Route301 complete-central restoration budget `B_eq=6`. Then, with no zero-shift projector or compensation and using positivity only after the exact algebraic reductions, the entire central equality component satisfies
> \[
> |\mathcal U_8^{\rm eq}|
> \ll N(\log N)^{-3/2+o(1)}+N^{1-c}
> =o(N/\log N).
> \]
> The complete proportional zero shift, including the literal diagonal and every swap/permutation ratio face, is included positively. The same ledger at `J=7` gives only `N(\log N)^{-1+o(1)}`, so `J=7` is the exact boundary of this positivity-only architecture.

This theorem is component-local and does not apply to unrestricted eight-almost-prime residuals.

## Goldbach

G658 closes one deterministic prescribed-window `J=8` U1 equality component by a strictly positive argument. Other residual anatomies and other U1 components are not thereby deleted.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
