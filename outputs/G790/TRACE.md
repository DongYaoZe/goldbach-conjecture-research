# G790 TRACE — coherent full-prime-Fourier Kloosterman-shell attack

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g790-260901`  
Logical session: `s_099b30027d7f42ebea39de9a`

## 0. Task and protocol initialization

Read before substantive work:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G790.md` and `tasks/G790_PROMPT.txt`;
- frozen `outputs/G742/{RESULT,TRACE}.md` and its hash;
- frozen/current supporting M2 records `G679`, `G695`, `G711`, `G718`, `G571` as needed to identify the physical coefficient and descendant class;
- Wave33 manifest only for task placement / sibling boundaries.

Bound durable child `goldbach-g790-260901` to logical session `s_099b30027d7f42ebea39de9a` before the main derivation.

No unfinished sibling output was used. In particular G789/G791 task descriptions were seen only to avoid scope collision; their results were not imported.

## 1. Controlling G742 obstruction

G742's exact shell is

\[
\frac1{r\phi(r)}
\sum_{d|r}\mu(d)\phi(d)
S\!\left(1,-Nha\overline{s p_2}\overline{(r/d)}^2;d\right)
\]

against the complete additive Fourier vector

\[
B_r(a)=\sum_{p_1\asymp P}b_1(p_1)e_r(ap_1).
\]

G742's negative certificate is specifically against splitting the full `a mod r` range into short blocks, applying current fixed-modulus complete-Kloosterman estimates blockwise, and using positive Cauchy/triangle restoration. Parseval forces the full conductor-width energy back in and destroys the local gain.

Therefore G790 did **not** search for a slightly better short-block Pascadi estimate first. The first question was whether the complete `a` contraction has a simpler exact inverse.

## 2. First exact observation: prime modulus

For a prime `q`, the primitive characters are the nonprincipal characters. Define

\[
K_q(u)=
-\frac1{q-1}
\sum_{\chi\ne\chi_0}\tau_q(\chi)\chi(u).
\]

Opening the Gauss sum and using character orthogonality gives immediately

\[
K_q(u)=-e_q(\bar u)-\frac1{q-1}.
\]

This suggested that the full G742 Fourier vector is not an additional random coordinate at all: coherent inversion recovers a centered reciprocal-prime phase.

A direct finite check against G742's printed Kloosterman shell for `N=h=s=p2=1` confirmed this sign and normalization before attempting the composite case.

## 3. Squarefree composite CRT derivation

For odd squarefree `r`, use

\[
\sum_{\chi\bmod r}^{*}\chi(z)
=
\prod_{q|r}
\left((q-1)1_{z=1\ (q)}-1\right).
\]

After opening `tau_r(chi)`, CRT factorizes both the additive character and primitive projector. The local factor at `q|r` is

\[
-\left(e_q(\overline{r/q}\,\bar u)+\frac1{q-1}\right).
\]

Expanding the product by a subset whose product is `d|r` yields

\[
\boxed{
\mathcal K_r(u)
=
\mu(r)
\sum_{d|r}
\frac1{\phi(r/d)}
 e_d(\overline{r/d}\,\bar u).
}
\]

The phase recombination was checked as follows. For `q|d`, the CRT factor for `e_d(c\bar u)` is

\[
e_q(c\bar u\overline{d/q}).
\]

Taking `c=overline(r/d)` gives

\[
\overline{r/d}\,\overline{d/q}
=\overline{r/q}\pmod q,
\]

exactly the local phase above.

## 4. Critical restoration identity

The divisor coefficients satisfy

\[
\sum_{d|r}\frac1{\phi(r/d)}
=
\prod_{q|r}\left(1+\frac1{q-1}\right)
=
\frac r{\phi(r)}.
\]

This was the decisive structural improvement over the naive concern that one might have to pay `tau(r)` independent shell blocks. The full primitive centering has already placed `1/(q-1)` on every omitted local phase, so the exact absolute mass is only `r/phi(r)`.

This is why it becomes legal to use triangle inequality **after** coherent inversion: the sign/coherence has already been used to manufacture the small proper-shell coefficients, and no sign is reused later.

## 5. Physical phase after contraction

With

\[
u=s p_1p_2\overline{Nh},
\]

one has for every `d|r`

\[
\overline{r/d}\,\bar u
=
\left(\overline{r/d}\,Nh\overline{s p_2}\right)\bar p_1
\pmod d.
\]

Hence the complete vector/shell contraction becomes

\[
\mu(r)
\sum_{d|r}\frac1{\phi(r/d)}
\sum_{p_1\asymp P}
b_1(p_1)e_d(A_d\bar p_1),
\]

where `(A_d,d)=1` on the exact character unit support.

At this point the problem is a literal homogeneous Kloosterman sum over primes, not a bilinear complete-Kloosterman form.

## 6. Literature raid and source selection

Searched current sources for:

- short Kloosterman sums with primes near square-root length;
- arbitrary composite moduli;
- homogeneous phase `a\bar p` rather than requiring an added `bp` term;
- theorem statements strong enough for `P=r^(0.571...)`.

Hits included Korolev's 2018/2019 work and the Changa--Korolev / Korolev 2019--2020 inhomogeneous papers. The key source is the published 2020 paper by Korolev and Changa, *New Estimate for Kloosterman Sums with Primes*.

The MathNet full-text PDF was read directly. Its equation (1.1) is exactly

\[
T_q(X)=\sum'_{n\le X}\Lambda(n)e_q(a\bar n),
\]

and Theorem 1 is for arbitrary integer `q`, `(a,q)=1`, with

\[
q^{1/2+\varepsilon}\le X\le q^{3/2}.
\]

This is a better literal match to G790 than the complete-Kloosterman bilinear theorems audited by G742.

The exact source statement and bibliographic audit are in `SOURCE_AUDIT.md`.

## 7. Extracted uniform power corollary

The source has

\[
T_q(X)\ll Xq^\delta\Delta
\]

with five piecewise branches. Put

\[
\alpha_K=(29-5\sqrt{33})/8,
\qquad
\varepsilon=1/30,
\qquad
\delta=\alpha_K/60.
\]

On

\[
q^{17/30}\le X\le q^{3/2},
\]

the weakest point is the lower endpoint of the first branch, where the net exponent is

\[
\alpha_K(17/30-1/2)-\alpha_K/60
=\alpha_K/20.
\]

All later branches are stronger. Therefore

\[
T_q(X)\ll Xq^{-\alpha_K/20}.
\]

`CHECKER.py` numerically scans the branch exponents only as a diagnostic; the displayed branchwise inequality is the proof.

## 8. Smooth-prime coefficient audit

Potential failure mode: the source theorem is not coefficient-uniform for arbitrary `b(p)`.

Checked the frozen physical records. G679 explicitly states the semiprime coefficient norm for **normalized smooth prime weights**, and G742 works inside a fixed legal tensor/localizer cell. Thus the physical `p1` coefficient is in a fixed smooth class, not an arbitrary adversarial prime sequence.

Standard Abel summation converts the `Lambda` estimate into the needed dyadic smooth-prime estimate, with only `L^{O(1)}` variation loss. Prime powers contribute `O(P^(1/2) log P)` and are negligible.

This is recorded as an explicit limitation in RESULT: G790 does not assert the same theorem for arbitrary prime coefficient arrays.

The character unit condition `(p1,r)=1` differs slightly from a divisor-`d` theorem's `(p1,d)=1`. The extra primes allowed by the latter but excluded by the former must divide `r/d`; there are only `O(log r/log P)=O(1)` such primes in the physical dyadic interval, so subtracting them is power-negligible.

## 9. Divisor split only after coherent contraction

Take

\[
D=P^{3/4}.
\]

### Large divisors `d>=D`

Because `r=Q^(1-o(1))` and `beta>4/7>17/30`, eventually

\[
P\ge r^{17/30}\ge d^{17/30}.
\]

Also

\[
d^{3/2}\ge P^{9/8}>2P,
\]

so every partial-summation prefix in the dyadic prime box is inside the source theorem range.

Thus each large divisor gains `d^(-alpha_K/20)`. Summing its exact coefficient with (l1 identity) gives an aggregate factor

\[
D^{-\alpha_K/20}\frac r{\phi(r)}
=
P^{-3\alpha_K/80}\frac r{\phi(r)}.
\]

Since `P>=Q^(4/7)`, the raw fixed-power `Q` exponent is at least

\[
3\alpha_K/140=0.000742\ldots.
\]

### Small divisors `d<D`

Write `e=r/d>r/D`. Then

\[
1/\phi(e)\ll (D/r)\log\log r.
\]

Multiplying by at most `tau(r)=r^o(1)` divisors gives

\[
\sum_{d<D,d|r}1/\phi(r/d)
\ll (D/r)Q^{o(1)}.
\]

Since `D<=Q^(7/16)` and `r=Q^(1-o(1))`, this is `Q^(-9/16+o(1))`.

Therefore both ranges are power-saving; the large-divisor source theorem is the weaker one.

## 10. Conservative exponent declaration

Rather than optimize the tiny explicit exponent, RESULT declares

\[
c_0=\alpha_K/1000>3\cdot10^{-5}.
\]

This leaves ample room for:

- the `r=Q^(1-o(1))` conductor collar;
- fixed smooth/tensor restoration logs;
- `r/phi(r)`;
- inherited `Q^{o(1)}` bookkeeping.

The point is existence of a fixed positive power, which is much stronger than G742's requested fixed negative logarithm.

## 11. Mask/sign hostile checklist

- Fixed adversarial `N`: retained.
- `(h,s)=1`: retained literally; theorem is pointwise in `(h,s)`.
- `s=1`: never imposed.
- `mu(r)`: retained through exact contraction; not reused after absolute bounding.
- Root-number / `epsilon_chi^2`: not randomized; exactly inverted.
- Proper shells: all retained through exact CRT product before triangle.
- `p2`: fixed during prime theorem; appears only in unit `A_d`.
- descendant labels: fixed throughout one legal G742 cell.
- first physical prime: counted once.
- target averaging: none.
- unfinished siblings: none used.

## 12. Diagnostic checker

Created `outputs/G790/CHECKER.py`.

Observed output:

```text
PASS coherent shell/Fourier contraction cases=104 maxerr=8.647e-16
PASS divisor-shell l1 identity
PASS Korolev-Changa uniform exponent margin min=0.001732417 at theta=0.566666667; alpha/20=0.001732417
PASS restoration margin large-divisor Q exponent=0.000742465, safe claimed c=0.000034648
G790 diagnostics PASS (finite checks are diagnostic only)
```

The shell test directly compares the N=h=s=p2=1 specialization of G742 equation (4.1), summed over the complete unit Fourier variable `a`, against the new CRT formula for squarefree `r=3,5,7,15,21,35,105` and all unit physical residues.

## 13. Promotion discipline

The mathematical attachment in RESULT is proved from the stated frozen physical coefficient class plus a published primary theorem. However it changes the status of a central M2 bottleneck, and no blind/hostile duplicate has yet checked the complete parent restoration from every physical localizer.

Therefore the result is deliberately labeled

`candidate_breakthrough`

rather than silently promoted to a globally verified M2 theorem.

A hostile successor should try first to break one of these exact interfaces:

1. find a legal G742 physical tensor cell whose `p1` weight is not smooth/partial-summation admissible;
2. find a descendant in which the inverse-prime multiplier `A_d` is nonunit despite the original character term being nonzero;
3. find a restoration family larger than fixed logs / `Q^o(1)` that was hidden by the fixed-cell statement;
4. recheck the exact CRT sign/scaling in (2.1) independently;
5. re-read Korolev--Changa Theorem 1 directly and audit the arbitrary-modulus / homogeneous hypotheses.

Until that hostile duplicate is passed, no downstream claim should say that all corrected M2 packets are solved.

## 14. Output inventory

- `RESULT.md` — self-contained theorem, proof, source interface, restoration and status.
- `TRACE.md` — this research trace.
- `SOURCE_AUDIT.md` — direct primary-source theorem audit.
- `CHECKER.py` — exact finite diagnostics and exponent comparison.

No files outside `outputs/G790` were written by this child.

## 15. Final freeze / validation

Final task-owned validation after freezing `RESULT.md`:

- `RESULT.md` read-only: PASS;
- frozen SHA-256: `4ee11afaf8e32be75be4e90ef379b7c6d5e5e794e209e9534aae6189651ca252`;
- `RESULT.sha256` sidecar matches frozen bytes: PASS;
- `CHECKER.py` rerun: PASS on exact coherent contraction, divisor-shell l1 identity, Korolev--Changa exponent margin, and restoration margin;
- `git diff --check -- outputs/G790`: PASS;
- scoped `git status --short -- outputs/G790`: only the new task-owned `outputs/G790/` tree;
- task-scoped native `secret_scan` over `outputs/G790/**`: zero findings;
- exact owned files before durable completion: `CHECKER.py`, `RESULT.md`, `RESULT.sha256`, `SOURCE_AUDIT.md`, `TRACE.md`.

The durable completion reference is the frozen result hash above. The mathematical promotion status remains `candidate_breakthrough`; no statement in this completion step upgrades M2 or binary Goldbach to verified/closed.
