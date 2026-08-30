# G493 TRACE — aggregate shifted two-Mobius dispersion attack on G475 M2 energy

Date: 2026-08-30
Durable child: `goldbach-g493-260830`
Logical session: `s_4a6f4a54e3f74dc3c9e4a108`
Run: `r_7fff55f4fa872455bb8b3906`

## T00 — durable startup and task intake

A NEW Local Shell MCP logical session was started in Goal mode and bound successfully:

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g493-260830 --session-id s_4a6f4a54e3f74dc3c9e4a108
```

Binding output:

```text
goldbach-g493-260830 session=s_4a6f4a54e3f74dc3c9e4a108
```

Task packet `tasks/G493.md` was first read before sibling outputs.  MCP misclassified it as binary because the UTF-8 file contains an embedded NUL in the protocol line.  A read-only byte/encoding probe confirmed UTF-8 BOM and recovered the intended text without modifying the task packet.

Hashes:

- `00_RESEARCH_PROTOCOL.md`: `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `tasks/G493.md`: `2E8A6B582DE3A8CE9E5DA027BBB2E0CE09CDF8D53E7A5E24119684E03F31BB90`

The task explicitly attacks G475, so G475 is a permitted proof base; G493 is not designated an independent duplicate.

No Lean/lake was run.  No push was performed.

---

## T01 — inherited local proof base

Read directly:

- `outputs/G475/RESULT.md`, SHA-256
  `69A75BCB5F68DCB2D60341E48F0996422F7E606283CF97341D5AEFE8FAABEF62`;
- `outputs/G475/TRACE.md`, SHA-256
  `DA5F193E7FA17979F61D7ABA925751E78740ED8B4F6E870EE2CBE59C636A4DF3`;
- `synthesis/PARENT_ROUTE_211_M2_centered_dispersion_targets.md`, SHA-256
  `3A91BA64EF579DEF99A5D87B6F3BCCAF85909379B65E41C117ACFCB200431748`;
- `synthesis/PARENT_ROUTE_210_wave17_live_map.md`, SHA-256
  `BCA58EA99708EF79EA4101BE5F0E812970193CA9E690F298C1CAB92023B00EE8`;
- `synthesis/PARENT_ROUTE_203_wave16_postacceptance_live_map.md`, SHA-256
  `3CB23F034AFE6D55B04FA1E4102D9C0F5C74BC01F54E6A6D365964879528ABA7`;
- `synthesis/PARENT_ROUTE_194_hostile_certified_repaired_M2_conductor_critical.md`, SHA-256
  `E7565D430C0B32FFCAEC57A0212BA554D604C8E875AC080107AF9B6567B54A58`;
- `synthesis/PARENT_ROUTE_201_certified_M2_primitive_divisor_projector.md`, SHA-256
  `D7FF913E9E1E32B2463BE5E775F2EACF7EF09C2A0FD093892D054579A579F404`.

Inherited exact scale:

\[
\frac47<\beta<\frac7{12},\qquad
Q=N^{1/2},\quad P=N^{\beta/2},\quad H=N^{\beta-1/2},\quad P^2=QH,
\]

and

\[
L=Q/P=P/H=N^{(1-\beta)/2}.
\]

G475's exact progression energy has off-diagonal

\[
\sum_{0<|r|\ll L}\sum_{d\asymp Q}
\mu(d)\mu(d+qr)W_r(d)e_p\!\left(-Nhr\overline{d(d+qr)}\right).
\]

The aggregate diagonal scale after restoring `(p,q,h)` is

\[
\mathfrak D=P^2HQ N^{o(1)}.
\]

---

## T02 — aggregate target is weaker than pointwise diagonal energy

Let

\[
\mathfrak E:=\sum_{p,q\sim P}\sum_{h\sim H}\mathcal V_{p,q,h}.
\]

If

\[
\mathfrak E\ll P^2HQ N^\delta,
\]
then G475's outer Cauchy ledger gives final normalized ratio

\[
N^{-m+\delta/2+o(1)},
\qquad
m=\frac{3-5\beta}{4}.
\]

On the M2 strip

\[
m\in(1/48,1/28).
\]

Therefore diagonal energy (`delta=0`) is sufficient but not necessary.  It is enough that

\[
\delta<2m=\frac{3-5\beta}{2}.
\]

At `beta -> 7/12` the aggregate energy may exceed diagonal by almost `N^{1/24}` and still close after the final square root.

This relaxation is important when assessing aggregate theorems.

---

## T03 — material-frequency smoothness and legal transform

Route194 retains the full `h` family together with Route125 smooth localizers. Route125 itself originates from Poisson summation in a smooth variable and supplies rapid smooth Fourier decay.  Thus after the same finite smooth tensor/Mellin separation already used in the ancestry, a material-frequency packet can be written with a factor `W_h(h/H)` with bounded derivatives.

For

\[
D=d(d+qr),\qquad (D,p)=1,
\]
set

\[
c\equiv Nr\bar D\pmod p.
\]

Poisson summation gives

\[
\sum_hW_h(h/H)e_p(-ch)
=H\sum_{k\equiv c\pmod p}\widehat W_h(Hk/p).
\]

Rapid decay restricts to

\[
|k|\ll (p/H)N^\varepsilon=L N^\varepsilon
\]
with arbitrary-power small tail.  The residue relation becomes

\[
kD\equiv Nr\pmod p,
\]
so

\[
p\mid F:=Nr-kd(d+qr).
\]

This was the main new coordinate found in G493.

Crucially, this is **not** second completion in `d`; the signed Mobius coefficient remains untouched.

---

## T04 — exact zero dual frequency

For `r\ne0`, if `k=0` then

\[
p\mid Nr.
\]

Since `|r|<P`, the prime `p~P` cannot divide `r`, hence `p|N`.  Fixed adversarial `N` has only `N^{o(1)}` such dyadic prime divisors.

Family count:

\[
H\times P_q\times L_r\times Q_d\times N^{o(1)}_p
=P^2Q N^{o(1)}
=\mathfrak D/H.
\]

Thus the zero dual-frequency sector is below diagonal scale and was preserved explicitly rather than discarded.

---

## T05 — exact `F=0` resonance algebra

The divisor-switching exception is

\[
Nr=kd(d+qr),\qquad kr\ne0.
\]

Write

\[
g=(|k|,|r|),\qquad k=gk_0,\quad r=gr_0,\quad(k_0,r_0)=1.
\]

Cancel `g`:

\[
r_0N=k_0d(d+qgr_0).
\]

Because `(k_0,r_0)=1`, immediately

\[
k_0\mid N.
\]

Modulo `r_0`,

\[
0\equiv k_0d^2\pmod{r_0},
\]
so

\[
|r_0|\mid d^2.
\]

Finally

\[
g=\frac{Nr_0-k_0d^2}{k_0dq r_0}.
\]

Hence for fixed `(q,d)`:
- `k_0` has only `N^{o(1)}` choices as a divisor of fixed `N`;
- `r_0` has only `N^{o(1)}` choices as a divisor of `d^2`;
- `g` is uniquely determined, with at most one admissible integer value.

Number of `(q,d,k,r)` resonance cells:

\[
\ll P Q N^{o(1)}.
\]

Restoring all `p~P` and the transformed `h` amplitude `H` gives

\[
P^2HQ N^{o(1)}=\mathfrak D N^{o(1)}.
\]

So the exact resonance is diagonal-sized.

Finite guardrail: a dependency-free Python loop checked 335 finite exact `F=0` solutions and verified `k_0|N`, `r_0|d^2`, and the unique formula for `g` in every case.  This is evidence only; the displayed divisibility argument is the proof.

---

## T06 — nonresonant divisor switching

For `F\ne0`, the support gives

\[
|F|\ll NL N^{o(1)},
\]
so `F` is polynomially bounded.  Consequently each fixed quadruple `(q,d,r,k)` has only

\[
N^{o(1)}
\]
prime divisors `p~P`.

Absolute family count:

\[
P_q\,Q_d\,L_r\,L_k\,H
=P Q H L^2.
\]

Therefore

\[
\mathfrak E^{off}_{F\ne0}
\ll P Q H L^2N^{o(1)}.
\]

Relative to the aggregate diagonal,

\[
\frac{P Q H L^2}{P^2HQ}
=\frac{L^2}{P}
=\frac LH.
\]

This is the proved aggregate gain: `h` averaging has removed a full factor `H` from G475's trivial energy excess `L`.

---

## T07 — exact miss and sharpened theorem target

At exponent level

\[
\delta_{inc}=\log_N(L/H)=1-3\beta/2.
\]

The final G475 ratio becomes

\[
N^{-m+\delta_{inc}/2}
=N^{(\beta-1/2)/2}
=\sqrt H.
\]

So the absolute aggregate incidence bound still misses by exactly `sqrt(H)` after the final Cauchy step.

At energy level, closure requires

\[
\delta<2m.
\]
The difference is

\[
\delta_{inc}-2m=\beta-1/2=\log_NH.
\]

Therefore the precise remaining theorem target is an additional factor

\[
H N^\eta
\]
for any fixed `eta>0` on a compact beta strip.

Equivalent sufficient nonresonant estimate:

\[
\mathfrak E^{off}_{F\ne0}
\ll P Q L^2N^{-\eta}.
\]

A stronger square-root residual benchmark saves `L^{1/2}` from the incidence count.  Since

\[
\sqrt L/H=N^m,
\]
this would leave final saving `N^{-m/2}`.  Endpoint checks:

- `beta=4/7`: `m=1/28`, final `N^{-1/56}`;
- `beta=7/12`: `m=1/48`, final `N^{-1/96}`.

The Python exponent checker independently reproduced these exact fractions.

---

## T08 — current literature audit: dispersion

### Harper 2025

Primary/current source checked:
Adam J. Harper, *Simple Barban--Davenport--Halberstam type asymptotics for general sequences*, Journal of the London Mathematical Society 112 (2025), e70293, arXiv:2412.19644.

It proves BDH-type variance asymptotics for a general complex sequence in a large-modulus range under explicit progression/concentration/hereditary-sparsity hypotheses.  This is numerically close to the G493 geometry, but its sequence is fixed independently of the modulus over which variance is averaged.

G475 before expansion has coefficient

\[
a_d^{(q)}=\mu(d)w(d)e_p(-Nh\bar q\bar d),
\]
which depends on `q`; after expansion, that dependence is encoded in `d+qr` and the incidence `p|F`.  Harper's theorem therefore does not supply the desired energy bound without first proving essentially the missing coupled progression estimate.

### Klurman--Mangerel--Teravainen 2023

Primary source checked:
O. Klurman, A. P. Mangerel, J. Teravainen, *Multiplicative functions in short arithmetic progressions*, Proc. London Math. Soc. 127 (2023), arXiv:1909.12280.

Their variance theorem works for a bounded **multiplicative** function, including strong almost-all-modulus statements and strengthened prime-modulus exceptional sets.  The reciprocal trace twist destroys multiplicativity before energy expansion; after expansion the coefficient is the shifted product `mu(d)mu(d+qr)`.  The theorem class does not match.

Verdict for classical/current progression dispersion: **numerically suggestive but no legal attachment**.

---

## T09 — current literature audit: shifted Mobius correlations

### Matomaki--Radziwill--Tao averaged Chowla

Primary source checked:
K. Matomaki, M. Radziwill, T. Tao, *An averaged form of Chowla's conjecture*, Algebra & Number Theory 9 (2015), 2167--2196, arXiv:1503.05121.

For fixed correlation order it proves averaged shifted Liouville/Mobius cancellation for shift range tending to infinity, with quantitative decay roughly `log log H / log H`.

Two mismatches are decisive:
1. G493 needs a fixed-power factor `H=N^{beta-1/2}`, not logarithmic decay;
2. after h-Poisson the correlation carries the non-translation-invariant weight
   `1_{p | Nr-kd(d+qr)}`.

Thus averaged Chowla does not close (or directly parameterize) the transformed incidence.

### Banks--Shparlinski 2026

Primary/current source checked:
W. D. Banks, I. E. Shparlinski, *Multiple sums with the Mobius function*, Quarterly Journal of Mathematics 77 (2026), 109--127, arXiv:2506.08787.

The paper proves nontrivial multi-variable Mobius estimates but states explicitly that the binary versions of its results remain out of reach.  The G493 core is still binary in the two Mobius values and carries an extra rational/divisor incidence.  No theorem there yields the needed `H` power.

Verdict for shifted-convolution technology: **no published fixed-power theorem at the required weighted binary interface**.

---

## T10 — trace functions and Kloosterman/spectral routes

G475 already identified Korolev--Shparlinski 2020 as a close one-Mobius trace-function theorem.  Its coefficient is consecutive `mu(n)` twisted by a bounded-conductor trace function.  G493 has two shifted Mobius values and a varying-prime divisor condition after the useful aggregate transform, so it does not apply.

A current 2026 primary source was also checked:
Valentin Blomer and Alexandru Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (27 July 2026), Theorem 1.1.  Their theorem gives a new fixed-modulus bilinear Kloosterman bound for arbitrary separable coefficient sequences and saves `c^{-1/32}` at square-root length.

This does not directly attach to G493:
- the useful pre-second-completion coordinate (18) contains no complete Kloosterman sum;
- completing the remaining variable to manufacture one is precisely the operation G475 proves reconstructs the full product-modulus completion;
- that completion carries the full, nonseparable Mobius Fourier array rather than a product `alpha_m beta_n` for one fixed modulus.

The same interface obstruction blocks ordinary Kuznetsov/Deshouillers--Iwaniec completion.  G493's gain exists only because it transforms the smooth `h` family **before** destroying the signed shifted Mobius structure.

Verdict: **new Kloosterman technology is real but currently attached to the wrong coordinate.**

---

## T11 — classification

Proved in G493:

1. legal smooth material-frequency Poisson reduction to short `k` and `p|F` incidence — `proved_lemma` relative to hostile-certified Route125 smooth packet separation;
2. `k=0` sector is below diagonal — `proved_lemma`;
3. exact `F=0` resonance is diagonal-sized — `proved_lemma`, with finite guardrail;
4. nonresonant absolute incidence bound `diag*(L/H)` — `proved_lemma`;
5. exact aggregate closure ledger and remaining `H N^eta` energy gain — `proved exponent ledger`;
6. square-root residual benchmark would close with worst `N^{-1/96}` — `conditional proved consequence`.

Not proved:

- the required additional `H N^eta` cancellation;
- diagonal-sized aggregate energy;
- primitive M2 deletion;
- H5 deletion;
- Goldbach.

Goldbach remains OPEN.

---

## T12 — output/freeze checklist

At writing time, G493 intends to leave exactly:

- `outputs/G493/RESULT.md`
- `outputs/G493/TRACE.md`

No source cache or checker is intended to persist.

Freeze hash and completion metadata are appended below after validation; RESULT is not modified after freezing.

## T13 — freeze/completion metadata

Pre-freeze validation passed:

- exact output scope: `RESULT.md,TRACE.md` only;
- strict UTF-8 decode passed, no U+FFFD;
- `git diff --check -- outputs/G493` passed;
- secret scan on `outputs/G493/*.md` returned no findings.

Frozen RESULT SHA-256:

`190070563F96A7A44C7508088FE54B576E0339BFDAE746D64EC697E37AEEFA20`

RESULT is frozen from this point.

Official durable completion succeeded:

```json
{
  "child_task_id": "goldbach-g493-260830",
  "durable_task_status": "completed",
  "completion_ref": "outputs/G493/RESULT.md#sha256=190070563F96A7A44C7508088FE54B576E0339BFDAE746D64EC697E37AEEFA20",
  "generation": 0,
  "protocol_revision": 1,
  "legacy_task_state": "COMPLETED"
}
```

A final post-completion hash/scope/UTF-8/diff/secret check is performed after this TRACE append; RESULT is not modified.
