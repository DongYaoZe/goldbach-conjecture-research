# G429 TRACE — M1/M2 post-G418/G419 theorem-target integrator

Date: 2026-08-30
Durable child: `goldbach-g429-260830`
Logical session: `s_9f6ff5bfbda03739fe9dacee`

## 0. Scope, source status, and discipline

Task: integrate certified Route162/G406/G407 with whatever **frozen** conclusions are available from G418/G419/G423; construct exact hostile representative cells for M2 balanced semiprime and M1 middle × tiny × tiny; normalize the tested theorem deficits to the closure threshold; state the weakest genuinely new reciprocal estimates that would close the two shapes; and compare them with Route175 U1 collars and the Route169 T0 wall.

Discipline:

- fixed even Goldbach target `N` remained adversarial;
- no average over `N` was introduced;
- no Lean/lake; no push;
- writes confined to `outputs/G429`;
- no unfinished child result was promoted.

Frozen-source audit at start and again during the run:

- `G406/RESULT.md`: read-only, SHA-256 `fc4b0a0966bc0104923121548bf13712eb06f45ea225c5c7a8115783620f4ccd`; task explicitly treats G406 as certified.
- `G407/RESULT.md`: read-only with matching sidecar, SHA-256 `d2dab4bfe48f6ceb849ae9343f47e07074985bc3668c0f027e3ed6ec991d5506`.
- `G419/RESULT.md`: read-only with matching sidecar, SHA-256 `848855c35743316b7d798ed89da72813144e9eb0230131e71a98c4c9d85bbff7`.
- `G423/RESULT.md`: read-only, SHA-256 `099f6f12308c336c95db228a759abc4cfea50f972912959d115297bece32925c`.
- `G418`: **no `RESULT.md` exists**; only `checker.py` was present. Therefore G418 has no promotable frozen conclusion and is not used for any positive claim.

Primary theorem statements were independently spot-checked in cached primary PDFs, rather than importing only the child summaries: Fouvry–Shparlinski Lemma 2.4 / Corollary 2.6 / Lemma 2.7 / Theorem 3.3; Baker Theorems 1–2; Bettin–Chandee Theorem 1; Irving Theorems 1.1, 1.3 and Lemma 3.1; Bourgain–Garaev reciprocal-product theorems; Shparlinski Lemma 5.3; Wright Theorem 2.1 / Corollary 2.2.

## 1. Certified Route162 geometry to integrate

In the primitive squarefree H5 root, for

\[
\frac47<\beta<\frac7{12},
\]

put

\[
a=3\beta-\frac32,
\quad m_-=2-3\beta,
\quad m_+=4\beta-2,
\quad b=\frac32-2\beta.
\]

Route162 gives the strict ordering

\[
0<a<m_-<m_+<b<\beta.
\]

The two relevant shapes are:

### M1

\[
u=p r,
\qquad m_-<\tau:=\log_Np<m_+,
\]

where `r` is tiny-supported, `P^+(r)\le N^{a+o(1)}`, and

\[
m_-<\rho:=\log_Nr<m_+.
\]

In particular the residual contains at least two tiny primes.

### M2

\[
u=p_1p_2r,
\qquad \tau_i:=\log_Np_i\in(m_-,m_+),
\]

with tiny-supported residual

\[
0\le\rho:=\log_Nr\le\rho_*:=7\beta-4<a.
\]

The residual-free balanced semiprime

\[
\rho=0,
\qquad \tau_1=\tau_2=\beta/2
\]

lies strictly inside M2 for every `4/7<beta<7/12`.

## 2. Why beta0 = 23/40 is the clean common hostile benchmark

Choose

\[
\boxed{\beta_0=\frac{23}{40}}.
\]

Then

\[
a=\frac9{40},\quad
m_-=\frac{11}{40},\quad
m_+=\frac3{10},\quad
b=\frac7{20}.
\]

This is a fixed interior point of the whole M1/M2 strip.

The M2 current direct-FS balanced-semiprime deficit is

\[
\Delta_{M2}^{\rm semi}(\beta)
=\frac{7\beta-4}{8}.
\]

At `beta0`,

\[
\boxed{\Delta_{M2}^{\rm semi}=\frac1{320}}.
\]

For M1, use the G407 hostile construction with `tau=beta/2` and choose

\[
\varepsilon=\frac{m_--a}{4}.
\]

At `beta0`,

\[
\varepsilon=\frac1{80}.
\]

The factor exponents become

\[
\boxed{
\tau=\frac{23}{80},
\qquad
\sigma_1=a-\varepsilon=\frac{17}{80},
\qquad
\sigma_2=\frac3{40}.
}
\]

They satisfy

\[
\sigma_1+\sigma_2=\beta_0-\tau=\frac{23}{80},
\qquad
0<\sigma_2<\sigma_1<a.
\]

The three possible two-block partitions are therefore:

1. `p | t1 t2`: `23/80 | 23/80`, sitting in the middle gap;
2. `t1 | p t2`: `17/80 | 29/80`, just beyond `(a,b)` by `epsilon=1/80`;
3. `t2 | p t1`: `3/40 | 1/2`, hitting the source-length / small-window obstruction.

For Corollary 2.6, the best dominant exponent among these splits is

\[
1+\frac1{320}.
\]

Thus `beta0=23/40` is a useful common benchmark: **both the robust M2 semiprime and this exact M1 three-prime cell miss current two-block FS by exactly `N^(1/320)`**.

More conceptually, for this M1 construction the two nearest FS deficits are

\[
\frac{7\beta-4}{8}
\quad\text{and}\quad
\frac{7-12\beta}{32};
\]

they are equal exactly at `40 beta=23`. So the benchmark is the minimax interior point of those two competing boundary failures.

## 3. Exact M2 hostile cell and theorem deficit ledger

At the common benchmark,

\[
Q=N^{1/2},
\qquad P_1=P_2=P=N^{23/80},
\qquad u=p_1p_2,
\qquad p_1\ne p_2.
\]

The exact reciprocal kernel is

\[
e_q(K\overline{p_1p_2}).
\]

The squarefree pair coefficient is constant-sign:

\[
\kappa(p_1p_2)=4.
\]

So there is no residual or `kappa` sign oscillation to exploit on this robust core.

All exponents below are normalized to the target `N^1`; the displayed number is `E-1`.

### Current direct Fouvry–Shparlinski Lemma 2.4

G406 gives

\[
QP^{7/4}
=N^{1+(7\beta-4)/8}.
\]

At `beta0`:

\[
\boxed{\Delta=1/320}.
\]

This is the best audited source-legal M2 exponent.

### Shparlinski Lemma 5.3 / explicit Bourgain–Garaev fixed-modulus reciprocal product, then restore q

Both give the fixed-modulus scale `P Q^(1/2)` for the two-prime inverse product. Restoring all `q~Q` gives

\[
N^{3/4+\beta/2},
\qquad
\Delta=\frac{2\beta-1}{4}.
\]

At `beta0`:

\[
\boxed{\Delta=3/80}.
\]

### Fouvry–Shparlinski Lemma 2.7

Balanced specialization gives

\[
\Delta=\frac{3(2\beta-1)}8,
\]

hence

\[
\boxed{\Delta=9/160}
\]

at `beta0`.

### Bettin–Chandee product compression

G423's literal semiprime coefficient map gives dominant exponent

\[
E=\frac{17}{40}+\frac{11\beta}{10},
\]

so

\[
\Delta=\frac{44\beta-23}{40}
\]

and at `beta0`

\[
\boxed{\Delta=23/400}.
\]

### Baker Theorem 2 after restoring the second prime

The dominant term has

\[
\Delta=\frac{9(2\beta-1)}{20},
\]

so at `beta0`

\[
\boxed{\Delta=27/400}.
\]

### Fouvry–Shparlinski Theorem 3.3 after restoring the second prime

The dominant balanced specialization has

\[
\Delta=\frac{16\beta-7}{20},
\]

hence

\[
\boxed{\Delta=11/100}
\]

at `beta0`.

### Baker Theorem 1

Even on the favorable primitive-squarefree modulus its explicit individual-modulus saving is only `P^(delta^4/2000)`, `delta<=1/24`. At the benchmark the maximum possible N-exponent saving from that source term is

\[
\frac{23}{80}\cdot\frac{(1/24)^4}{2000}
=\frac{23}{53084160000},
\]

while the complete-family baseline excess is `beta-1/2=3/40`. It is quantitatively irrelevant here.

### Wright 2026 and complete-Kloosterman breakthroughs

- Wright with fixed denominator factor `R=1` returns the BC underlying scale; freezing one prime as a nontrivial fixed factor requires restoring the full other-prime family outside the theorem and loses the gain.
- Recent complete-Kloosterman bilinear theorems have a different kernel. No literal completion theorem carrying the full dual-frequency family and varying physical q-average was found.

Therefore they have **no source-legal M2 exponent** to place below the FS `1/320` benchmark deficit.

## 4. M2 weakest new theorem targets

### Robust balanced-semiprime core

Let

\[
Q=N^{1/2+o(1)},
\qquad
P=N^{\beta/2+o(1)},
\qquad
4/7+\sigma\le\beta\le7/12-\sigma.
\]

A clean per-material-frequency theorem sufficient to close the core is

\[
\boxed{
\left|
\sum_{q\sim Q}c_q
\sum_{p_1,p_2\sim P}
\alpha_{p_1}\beta_{p_2}
1_{(p_1p_2,q)=1}
 e_q(K\overline{p_1p_2})
\right|
\ll QP^{7/4}N^{-\eta},
}
\]

with the actual divisor-bounded/smooth coefficient class and exact fixed-target primitive numerator, where

\[
\boxed{\eta>\frac{7\beta-4}{8}}.
\]

At the common benchmark this asks for only

\[
\boxed{N^{-1/320-\delta}}
\]

beyond current FS. Uniformly up to the top of the strip the largest required extra exponent is

\[
\boxed{1/96}.
\]

Equivalent top-edge gains are `Q^(-1/48-epsilon)` or `P^(-1/28-epsilon)` over `QP^(7/4)`.

A still weaker theorem may keep the complete material-frequency sum jointly and require only the normalized actual Route125 packet to be `O(N^(1-delta))`; it need not be uniform under arbitrary frequency localization.

### Whole M2 polytope

The residual-free semiprime is unavoidable, but not the worst direct-FS corner. G406's lower-lower / maximal-residual corner has deficit

\[
\Delta_{M2}^{\rm whole}=\frac{7\beta-4}{4},
\]

up to `1/48` near `beta=7/12`. A whole-M2 theorem must therefore extend the two-prime estimate uniformly through the very short signed residual family `r<=N^(7beta-4)` and recover up to this larger deficit. Residual-only gain cannot suffice because `r=1` is an interior atom.

## 5. Exact M1 hostile cell and theorem deficit ledger

At `beta0=23/40`, take

\[
Q=N^{1/2},
\qquad
H=N^{\beta-1/2}=N^{3/40},
\]

\[
P=N^{23/80},
\qquad
T_1=N^{17/80},
\qquad
T_2=N^{3/40}.
\]

The squarefree physical coefficient is constant-sign:

\[
\kappa(pt_1t_2)=-8.
\]

So the missing mechanism is again reciprocal-phase / multi-factor cancellation, not sign changes of `kappa`.

### FS Corollary 2.6 / Irving k=2

The three actual split deficits are

\[
1/320,\quad 1/320,\quad 3/80.
\]

Hence

\[
\boxed{\Delta_{\rm best}=1/320}.
\]

Irving `k=2` reproduces the same old FS window exactly.

### Irving higher Cayley moments

G419 proves all `k>=3` saving windows are empty on M1. Even granting an arbitrary **continuous** split, the optimized `k=3` dominant exponent has deficit

\[
\frac{30\beta-17}{36},
\]

hence at the benchmark

\[
\boxed{\Delta=1/144}.
\]

Higher `k` are worse.

### Bourgain–Garaev general-modulus bilinear moment theorem

G419 optimizes over all continuous two-block groupings and moment choices. The missing N-exponent is

\[
\boxed{\Delta_{BG}=\frac{9\beta-5}{12}},
\]

which ranges from `1/84` to `1/48` on the strip. At `beta0`:

\[
\boxed{\Delta=7/480}.
\]

This is an optimistic comparison because it permits a continuous grouping not necessarily realizable by the three physical factors.

### Direct first Cayley-energy branch

The split-independent exponent is

\[
\frac7{16}+\beta,
\]

so at the benchmark

\[
\boxed{\Delta=1/80}.
\]

### FS Lemma 2.7

For the three exact benchmark partitions the deficits are

\[
9/160,\quad3/160,\quad3/80,
\]

so

\[
\boxed{\Delta_{\rm best}=3/160}.
\]

### FS Corollary 2.5

Its normalized deficit is

\[
\frac{15\beta-8}{16},
\]

hence

\[
\boxed{\Delta=5/128}
\]

at `beta0`.

### Bettin–Chandee after product compression

The dominant Route125 exponent has

\[
\Delta=\frac{19\beta-10}{20},
\]

so

\[
\boxed{\Delta=37/800}
\]

at `beta0`.

### Baker Theorem 2 with the third family restored

At `tau=beta/2` the dominant deficit is again

\[
\frac{9(2\beta-1)}{20},
\]

hence

\[
\boxed{\Delta=27/400}.
\]

### Source-inapplicable near-misses

- Irving Theorem 1.1 requires prime length at least `Q^(2/3)`; every M1 middle prime has exponent `<1/3` in N, so it is outside range.
- Irving Theorem 1.3 assumes a fixed numerator; fixing the other physical factors makes the effective numerator vary with q.
- Bourgain–Garaev's genuine multilinear prime-modulus theorem is qualitative in its saving and does not cover the full composite physical q-family with the needed stated exponent.
- Wright fixes a denominator factor; restoring the omitted physical family loses a polynomial factor.
- Shparlinski multi-prime displayed forms do not match the strongly unequal weighted three-factor q-average.

No source-legal exponent below `1` results.

## 6. M1 weakest new theorem targets

Let

\[
M=N^\beta,
\qquad Q=N^{1/2},
\qquad H=M/Q=N^{\beta-1/2},
\]

and let

\[
P=N^\tau,
\quad T_i=N^{\sigma_i},
\quad \tau+\sigma_1+\sigma_2=\beta,
\]

with the exact M1 hostile polytope

\[
m_-\le\tau\le m_+,
\qquad 0<\sigma_i\le a.
\]

A direct theorem strong enough to close the three-factor shape is

\[
\boxed{
\left|
\sum_{q\sim Q}c_q
\sum_{1\le |h|\ll H}c_h
\sum_{p\sim P,t_1\sim T_1,t_2\sim T_2}
 c_{p,t_1,t_2}
 e_q(K_{q,h}\overline{pt_1t_2})
\right|
\ll Q M N^{-\delta}.
}
\]

The trivial unnormalized scale is `Q H M`; so the new theorem need recover essentially **one short-frequency factor**

\[
\boxed{H=N^{\beta-1/2}}
\]

plus a fixed margin. The original Route125 Poisson prefactor `H^{-1}` then gives `N^(1-delta)`.

This theorem must be valid for the actual composite q-family, fixed adversarial N encoded in `K_{q,h}`, smooth Route125 amplitudes, prime-supported physical factors, and exact numerator descent. It need not be stable under localization that destroys the three-factor coupling.

### Equivalent weaker-than-diagonal energy target

After Cauchy only in the smaller tiny factor,

\[
\mathcal E_3
=
\sum_{q\sim Q}\sum_{|h|\ll H}\sum_{t_2\sim T_2}
\left|\sum_{p\sim P,t_1\sim T_1}
 c_{p,t_1}e_q(K_{q,h}\overline{pt_1t_2})\right|^2.
\]

It suffices to prove

\[
\boxed{
\mathcal E_3
\ll N^{1+\beta-\sigma_2-2\delta}.
}
\]

At the benchmark, `sigma2=beta-1/2=3/40`, so the sufficient energy exponent is

\[
\boxed{3/2-2\delta}.
\]

Complete-frequency Parseval gives both leading terms at

\[
N^{63/40+o(1)},
\]

missing the target by exactly

\[
\boxed{N^{3/40}=H=T_2}.
\]

Thus G419's target is substantially weaker than demanding diagonal energy.

## 7. Did G418/G419 delete a nonempty subregion?

### G418

No promotable conclusion. As of both checks during G429, `outputs/G418` contains no `RESULT.md`. The unfinished checker/source work is not integrated.

### G419

No new fixed-power M1 deletion and no weakening of G407's sufficient stronger-cap condition

\[
P^+(r)\le N^\gamma,
\qquad
\gamma<\frac72-6\beta.
\]

G419 sharpens the negative theorem audit and constructs the short-frequency theorem target, but its own classification says the complete M1 shape remains OPEN.

Thus:

\[
\boxed{\text{Neither available G418/G419 result deletes a new nonempty Route162 M1/M2 region.}}
\]

G423 likewise finds no source-legal improvement of the M2 current FS barrier.

The only positive M1 subfamily retained from this chain is G407's already-known stronger tiny-prime cap, not a G419 improvement. G406 gives no positive M2 deletion.

## 8. Interaction with Route169 T0 and Route175 U1

This is especially clean.

### Route169 T0 wall

Route169 deletes T0 only through

\[
\beta<\frac9{16}.
\]

But

\[
\boxed{\frac9{16}<\frac47}.
\]

M1 and M2 do not even appear until `beta>4/7`. Therefore **there is no beta-overlap at all** between the Route169 certified T0 deletion and the M1/M2 strip.

Consequently T0 is already a separate live obstruction everywhere M1/M2 exist. Solving M1 and M2 would not produce a whole-H5 strip unless a genuinely new post-`9/16` T0 multilinear theorem is also supplied.

### Route175 U1 collars

For every M1/M2 beta, Route175 is in its third regime. Put

\[
\ell=2\beta-\frac34,
\qquad h=1-\beta.
\]

It deletes U1 only on

\[
\ell<\tau<h,
\]

and leaves

\[
[b,\ell]\cup[h,\beta].
\]

Meanwhile M1/M2 middle primes satisfy

\[
\tau\in[m_-,m_+],
\]

and

\[
\boxed{m_+<b}
\]

because

\[
b-m_+=\frac72-6\beta>0.
\]

So the U1 collars and M1/M2 middle-prime scales are disjoint whole-u shapes, not overlapping theorem cells.

At the exact benchmark:

\[
M=[11/40,3/10],
\]

while Route175 leaves U1 collars

\[
[7/20,2/5]\cup[17/40,23/40].
\]

There is a strict gap between `3/10` and `7/20`.

Hence M1/M2 reciprocal theorems neither inherit Route175's U1 deletion nor solve its collars. Conversely Route175 does not reduce the M1/M2 theorem targets.

## 9. Integrated obstruction map after G429

Inside the primitive-squarefree high-beta strip `4/7<beta<7/12`, the currently distinct live shapes are:

1. **T0**: all-tiny core; Route169 has already reached its `9/16` wall before this strip begins.
2. **U1**: one upper prime; Route175 deletes only the central U1 window and leaves two collars.
3. **M1**: one middle prime plus at least two tiny factors; current two-block theorems fail, and the next natural target is a joint short-frequency three-factor reciprocal estimate recovering one `H`.
4. **M2**: two middle primes plus very short residual; the unavoidable `r=1` balanced semiprime needs only a modest new two-prime varying-q gain beyond FS, at most `N^(-1/96-epsilon)` on the core, while whole M2 requires up to `1/48` at the worst residual corner.

The four shapes are arithmetically distinct. None of the certified T0/U1 work makes the M1/M2 targets redundant.

## 10. Exact checker

`outputs/G429/checker.py` uses exact rational arithmetic. It verifies:

- all Route162 orderings on 337 rational beta samples in `(4/7,7/12)`;
- the exact `beta0=23/40` M2 balanced-semiprime cell;
- the exact M1 cell `(tau,sigma1,sigma2)=(23/80,17/80,3/40)`;
- all three Corollary-2.6 and Lemma-2.7 split deficits;
- benchmark deficit formulas for FS/Baker/BC/BG/Irving interfaces;
- G419 short-frequency and energy exponents;
- `9/16<4/7`, showing no T0-deletion overlap;
- `m_+<b`, showing U1/M1/M2 scale separation.

Output ends with `ALL ASSERTIONS PASSED`.

## 11. Source hash ledger

Project inputs:

- protocol: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- G429 task: `3f07b5b539673c52579d617a1dbb25595e0b649ae432252c69e215934c187fe3`
- G418 task: `b399015863b4ccf9ee7485b4074b2ce9ecd1213f6f06d441dfeb6353bc395a48`
- Route153: `02dd9b8b361cc7a6b11b870a7dd49bed8679894ae67d02e0a7f67393cfb2a025`
- Route156: `6063f27aadf8689e874076f247881931bfc2f5903516e69e480faec722eda0bb`
- Route162: `f59e827ce58928b8c8f1cd55132967beeeed5d185db73386baaccd4cc1757a5d`
- Route169: `9230d8b02ad4caa438e1e8f2c3755ef0e9ae94aa22fb906b0974434caa7fbad6`
- Route175: `e4ed9acf6b2355444889157f7f4c0232aa3b16080db046014926afd7b5c58303`
- G406 RESULT: `fc4b0a0966bc0104923121548bf13712eb06f45ea225c5c7a8115783620f4ccd`
- G407 RESULT: `d2dab4bfe48f6ceb849ae9343f47e07074985bc3668c0f027e3ed6ec991d5506`
- G419 RESULT: `848855c35743316b7d798ed89da72813144e9eb0230131e71a98c4c9d85bbff7`
- G423 RESULT: `099f6f12308c336c95db228a759abc4cfea50f972912959d115297bece32925c`

Primary cached PDFs independently checked:

- FS 2011: `bf269db43e53bc028382bed61d7295d4e0c4fc475d06b9a51b7250d443afd89d`
- Baker 2012: `2b1b0690e08489b077bb632fef2d6ea777ebe6684dc02efe5d6af9e67127cbda`
- Bettin–Chandee: `439665281e775e8369e222c959f2cad0221aa57dc7d1338efdae1c99029d7f20`
- Irving: `e33ce581863d13081bde2f7da03b3e798c237dca9c553c7710b917c96f8eb810`
- Bourgain–Garaev prime-modulus: `937f881bd7de4bd5937618543a3516ea876232a1ea87e44f89e16d5fe711474d`
- Bourgain–Garaev residue rings: `3746adb39e0a64bdbab19f49596e9623ba943ca505211b95224ed0ca04d8d785`
- Shparlinski short products: `ead3a77cc6080c811b1845f10b0520b06df559788b463161f695db95ff421336`
- Wright 2026: `c2dfe4e9c470d483e1a8fd2929a5124739e9ec97ea403f4debf5f42c1ab31229`

Checker pre-freeze hash at creation: `da0c46c8c16c92f16844e45e9e0be50d805dcc2a3a3da0a20c684fefe5019def`; final hash is validated again at freeze time.

## 12. Classification

- Exact common benchmark cells: **PROVED / FINITE-VERIFIED arithmetic identities**.
- Exponent tables: **PROVED from the cited frozen derivations and independently checked source theorem statements**.
- G418 positive conclusion: **NOT AVAILABLE / NOT PROMOTED**.
- G419 new M1 subregion: **NONE**.
- G423 new M2 source theorem: **NONE FOUND**.
- Two-prime M2 theorem target: **OPEN**.
- Three-factor short-frequency M1 theorem target: **OPEN**.
- Route169/175 interaction: **PROVED disjointness / no-overlap statements**.
- Complete H5: **OPEN**.
- Goldbach: **OPEN**.
