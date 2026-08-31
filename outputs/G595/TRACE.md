# G595 TRACE - direct H4 attack after all-tau primitive collapse

Date: 2026-08-31  
Durable child: `goldbach-g595-260831`  
Logical Local Shell session: `s_5c42dab6eabe1cdbd569b9f3`  
Write boundary: `outputs/G595/` only.

No Lean/lake command was used. No push was performed. Fixed adversarial even Goldbach target throughout; no target average was used as a positive input.

## T00 - durable setup

The initial inherited shorthand `goldbach-g595-260830` did not exist in the LWS registry. `tasks/G595_PROMPT.txt` and `BATCH_15_G586_G601_MANIFEST.md` showed the actual wave24 durable id is

`goldbach-g595-260831`.

The child was bound to logical session `s_5c42dab6eabe1cdbd569b9f3` with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g595-260831 --session-id s_5c42dab6eabe1cdbd569b9f3
```

The Goal plan has steps bind/read/research/write/finalize.

## T01 - independence fence

G595 is not formally blind, but its task says to assume Route256 only as a candidate and independently derive any identity used. I therefore did **not** read the wave24 sibling outputs G586--G601 while deriving the result.

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G595.md`, `tasks/G595_PROMPT.txt`;
- `tasks/BATCH_15_G586_G601_MANIFEST.md`;
- candidate `PARENT_ROUTE_256_candidate_H4_all_tau_exact_primitive_collapse.md` only as a target statement;
- pre-wave24 maintained/certified H4 routes 171, 183, 208, 212, 219, 239, 247, 250, 251;
- G552 for the already-identified ratio-Mellin localization interface.

No wave24 sibling RESULT/TRACE was used.

## T02 - independent algebraic primitive collapse

For

\[
\mathcal P_q^{(\tau)}(m)
=\sum_{kE=m,(k,q)=1}\mu(E)\log k\,(k/E)^{i\tau},
\]
write
\[
q=ga,\ C=gc,\ (a,c)=1,\ m=C-qn=gM,\ M=c-an.
\]

Termwise support gives:

1. `(k,q)=1` forces every prime factor of `g` into `E`;
2. `mu(E)!=0` forces `g` squarefree;
3. if `(M,g)>1`, either `E` receives a repeated prime or `k` shares a prime with `g`, so the sum vanishes;
4. on the surviving support, `E=gE'`, `k=M/E'` is a bijection and `(M,a)=1` follows from `M=c-an`, `(a,c)=1`.

Hence exactly

\[
\mathcal P_q^{(\tau)}(gM)
=1_{\mu^2(g)=1}1_{(M,g)=1}\mu(g)g^{-i\tau}\mathcal P_1^{(\tau)}(M).
\]

This was derived independently after seeing only Route256's candidate statement, not its sibling proof.

## T03 - exact checker

Created `outputs/G595/checker.py`.

It currently verifies:

- `P_1^(tau)=Lambda_tau*h_tau`: 595 `(m,tau)` cases, max error `8.881784197001252e-15`;
- all-tau primitive collapse: 50,264 `(q,C,n,tau)` cases, 7,836 forced-zero cases, max error `2.6645352591003757e-15`;
- fixed-k affine parameterization: 28,465 solution checks;
- selected reflected-Liouville sign identity: 12,609 nonzero-Mobius checks.

Finite checks are diagnostic only; the proofs in RESULT are algebraic/analytic.

## T04 - exact Lambda_tau * h_tau factorization

The Dirichlet series is

\[
\sum_m \mathcal P_1^{(\tau)}(m)m^{-s}
=-\zeta'(s-i\tau)/\zeta(s+i\tau).
\]

Define `Lambda_tau(n)=Lambda(n)n^(i tau)` and

\[
H_\tau(s)=\zeta(s-i\tau)/\zeta(s+i\tau).
\]
Then `P_1^(tau)=Lambda_tau*h_tau`, with

\[
h_\tau(n)=n^{i\tau}\sum_{d|n}\mu(d)d^{-2i\tau}
=n^{i\tau}\prod_{p|n}(1-p^{-2i\tau}).
\]

Consequences:

- `|h_tau(n)| <= d(n)` uniformly;
- `|h_tau(n)| << |tau| log n d(n)` for `n>1`;
- the `h=1` face is exactly `Lambda(m)m^(i tau)` with coefficient one for every tau.

Thus convolution opening does not erase the hard fixed-target Mobius-prime face.

## T05 - primary Mobius-BV source audit

Preserved the project primary PDF as

`outputs/G595/sources/murty_vatwani_chowla.pdf`

SHA-256:

`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

Direct text extraction and a rendered page-5 image were saved under the owned source directory. Proposition 3 on printed p.115 states, citing Siebert--Wolke Corollary 1, that for every fixed `A>0` there is `B(A)>0` such that

\[
\sum_{q\le x^{1/2}/(\log x)^B}
\max_{a\pmod q}\max_{y\le x}
\left|\sum_{n\le y,n\equiv a(q)}\mu(n)\right|
\ll_A x(\log x)^{-A}.
\]

Important interface facts independently checked from the printed source:

- maximum is over **all** residue classes modulo q;
- endpoint maximum is explicit;
- the modulus range is root-minus-log;
- no coprimality condition on the selected residue is required by the theorem.

The rendered Prop.3 page image SHA-256 is

`20BBA7CB8346FCFFFD79DA9E143007FB3EA8F02E3D84DBAFB8623B875183991B`.

## T06 - primitive Type-I deletion

For a primitive row `(a,c)=1`, directly expand the complete projector before any Cauchy:

\[
\sum_E\mu(E)E^{-i\tau}
\sum_{n\sim Y,E|c-an}
\mu(n)\log((c-an)/E)((c-an)/E)^{i\tau}W_\tau.
\]

Any solution forces `(E,a)=1`, so

\[
n\equiv ca^{-1}\pmod E.
\]

For `|tau|<=L^D`, the remaining n-weight has fixed-polylog total variation on a legal smooth tensor cell. Abel/partial summation plus Proposition 3, with spare logarithms, gives arbitrary-log saving for the entire family

\[
E\le Y^{1/2}L^{-B(A,D)}.
\]

The outer `mu(u)` is not discarded before the inner estimate; after the inner arbitrary-log saving it may be restored absolutely at the already-certified one-count cost.

This is the source-legal Type-I component requested by G595.

## T07 - new central Mellin-window lemma

For one factor cell, use

\[
m=kE,\qquad z=\log(k/E).
\]
If `F_m(z)` is the legal smooth cell localizer, normalize

\[
\widehat F_m(\tau)=(2\pi)^{-1}\int F_m(z)e^{-i\tau z}dz.
\]
Then exactly

\[
P_{1,cell}(m)=\int \widehat F_m(\tau)P_1^{(\tau)}(m)d\tau.
\]

Define

\[
\mathcal N_R=\sup_m\sum_{j\le R}\|\partial_z^jF_m\|_1.
\]
The inherited smooth/tensor cell has `N_R<=L^(C_R)` for fixed R. Hence

\[
|\widehat F_m(\tau)|\ll N_0,
\quad
|\widehat F_m(\tau)|\ll_R N_R(1+|\tau|)^{-R}.
\]
There is no `1/tau` singularity at zero.

Trivially

\[
|P_1^{(\tau)}(m)|\le d(m)\log m.
\]

For `(a,c)=1` and n in an interval of length Y,

\[
\sum_{n\sim Y}d(c-an)
\le 2\sum_{d\le\sqrt c}\#\{n\sim Y:an\equiv c\pmod d\}
\ll Y\log c+\sqrt c.
\]
The reason divisors with `(d,a)>1` give zero solutions is precisely `(a,c)=1`.

Therefore a central frequency interval `|tau|<=delta` costs

\[
\ll \delta N_0(YL^2+\sqrt c L)
\]
per primitive row. On the maintained macroscopic H4 bulk `B,X=N^o` and `BXY~C`; short residual / large target-gcd tails are already power-small, so the square-root remainder is harmless after outer restoration.

Choosing

\[
delta=L^{-J},\quad J>A+C_0+4
\]
gives `O_A(XY L^-A)` for the complete central-frequency component.

The far tail follows similarly from Fourier decay:

\[
\int_{|tau|>L^D}\cdots
\ll XY L^{C_R+2-D(R-1)+o(1)},
\]
which is arbitrary-log small for fixed sufficiently large R,D.

This is the main new G595 component reduction. It means no future physical-cell theorem needs to control tau=0 pointwise; only `L^-J<=|tau|<=L^D` survives.

## T08 - Vaughan / Heath-Brown audit

Preserved and directly read the Tao--Teravainen arXiv source tarball

`outputs/G595/sources/tao_teravainen_2107.02158.tar`

SHA-256:

`21AC9BDEB8785F61E4911D3C2156AB804D30BF39F08C043773E7945B67A93199`.

In `orthogonality.tex`, Proposition 7.2 gives source-level Vaughan-type classes and the explicit Lambda identity

\[
\Lambda(n)=\Lambda(n)1_{n\le N^{1/3}}
-\sum_{d\le N^{2/3}}a_d1_{d|n}
+\sum_{d\le N^{1/3}}\mu(d)1_{d|n}\log(n/d)
+\sum_{d,w>N^{1/3}}\Lambda(d)b_w1_{dw=n},
\]
with divisor-bounded coefficients.

For G595:

- the Mellin twist is unit modulus and smooth;
- `h_tau` is divisor bounded;
- any induced divisor modulus still below the Mobius-BV root can be paid by T06;
- outside the root-minus-log BV range, the Type-II piece retains the factor-side Mobius structure and the outer `mu(n)`;
- the exact h=1 prime face already shows that no decomposition can be claimed as a free cancellation theorem.

No Tao--Teravainen Gowers estimate itself is imported as a positive H4 theorem.

## T09 - balanced Type-II affine core

After Type-I removal, isolate a dyadic block

\[
T_\tau=\sum_{k\sim K,E\sim E_0,n\sim Y;kE+an=c}
\mu(E)\mu(n)(\log k)(k/E)^{i\tau}W_\tau,
\qquad E_0>\sqrt Y L^{-B}.
\]

A populated fixed-k fiber automatically has `(a,k)=1`. Choosing one solution `(E_*,n_*)`, all solutions are exactly

\[
E=E_*+at,\qquad n=n_*-kt,
\qquad an_*+kE_*=c.
\]

Thus the two affine Mobius forms have fixed determinant c. The parameter length is

\[
\asymp\min(E_0/a,Y/k),
\]
and on central balanced blocks these lengths are comparable.

On nonzero Mobius support, with `x=kE`,

\[
\mu(E)\mu(n)
=\lambda(a)\lambda(k)\lambda(x)\lambda(c-x)
\mu^2(x/k)\mu^2((c-x)/a),
\]
while `(k/E)^(i tau)=k^(2i tau)x^(-i tau)`.

Hence this is a selected reflected fixed-target Liouville component, not the whole reflection.

## T10 - current literature no-match

Primary/current sources were checked directly on the web for theorem interfaces:

- Jizhou Guo, arXiv:2608.23500 (submitted 2026-08-24): all-scale logarithmically weighted two-point Liouville, shifts <=(log x)^kappa for kappa<1/700; explicitly not ordinary Cesaro Chowla. Wrong weight/geometry/component.
- Tao--Teravainen, arXiv:1809.02518: ordinary two-point Chowla at almost all scales, not every fixed adversarial scale.
- Mangerel, arXiv:2404.12117: fixed-sum whole-Liouville strict non-extremality `<N-1`, not o(N), no component localization.
- Lichtman, arXiv:2009.08969: Mobius on shifted primes after averaging shifts; fixed shift remains conjectural in the relevant sense.
- Tao--Teravainen, arXiv:2107.02158: decomposition/Gowers results; no literal theorem taking the second Mobius affine form in T09 as a nilsequence coefficient.

No audited current theorem gives arbitrary-log cancellation for the G595 punctured-frequency, root-scale, fixed-determinant component.

## T11 - sharpened theorem target

After T07 and T06, only

\[
L^{-J}\le|\tau|\le L^D,
\qquad
E_0>Y^{1/2}L^{-B}
\]
needs a new theorem.

A sufficient pointwise row theorem is

\[
T_\tau(a,c;K,E_0,Y)\ll_A YL^{-A}.
\]

A weaker physical theorem may retain the outer signed u-family and bound only

\[
\sum_u\mu(u)\mu(g_u)g_u^{-i\tau}T_\tau(a_u,c_u;\cdots)
\ll_A XYL^{-A}.
\]

An even weaker integrated theorem against the actual Fourier kernels is enough. Thus a uniform all-tau pointwise theorem is stronger than necessary.

## T12 - source/provenance hashes

Project input hashes were recorded immediately before RESULT/TRACE writing. Principal ones:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
390C81446F3F5E1240793C74E915EF1CA5DB54F9A14A167AD9F7137E627E1BBD  tasks/G595.md
41E1452857C8A7C6048D703C5B80A7F825E5B7322EF5B12C575409D3F0091530  tasks/G595_PROMPT.txt
48AE01A284D0F6942C6AADBF9963BC7D974DA11AF2D985771A0D80EA3128779F  Route256 candidate
7089255C325322FBA4B6A4F85EC207B8D00346C035FCD3800CB95D3894750E34  Route250
AE503D8CA493F83CF214577F5D89D745DD02BAEB8BE0E005405554D3ABE39399  Route251
F640327C683C9B85A89853ABF052219502D5428ABEFAE20218CFFD189D6EEA47  Route219
C0529E5CD7EF25C8665ED83A5C8578DD957F0C3CDB22083E50DEA7A714C3B679  Route183
405EA4596CE9363829EE95174C141D8B79CBE2BCA9D0FD152A8154D0553A5194  G552 RESULT
```

Primary-source hashes:

```text
8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E  murty_vatwani_chowla.pdf
21AC9BDEB8785F61E4911D3C2156AB804D30BF39F08C043773E7945B67A93199  tao_teravainen_2107.02158.tar
053E2EB33641DB6B8A6C115AF44413BC5A42ACF999F90C048E1A631562CB38EB  tt2107/orthogonality.tex
```

## T13 - classification before freeze

- all-tau algebraic collapse: proved in G595, but Route256 remains under project hostile-duplicate gate;
- central Mellin window deletion: new proved lemma / recommended hostile duplication before parent promotion;
- far Mellin tail: proved standard smooth Fourier bound;
- Type-I root-minus-log: proved with primary Mobius-BV;
- balanced Type-II: exact structural reduction, OPEN;
- H4: OPEN;
- Goldbach: OPEN.


## T14 - pre-freeze hostile audit

Re-ran the exact checker, `git diff --check`, UTF-8/NUL scan, reparse-point scan, and secret-marker scan. All passed.

A claim-level wording audit made two precision repairs before freeze:

1. Tao--Teravainen's almost-all-scales theorem leaves the possibility that an adversarial fixed scale is exceptional; G595 does not assert that the Goldbach scale is known to be exceptional.
2. The surviving condition `E>sqrt(Y)L^{-B}` is a root-scale / outside-root-minus-log-BV condition, not uniformly a strict `E>sqrt(Y)` statement.

These wording repairs do not change the algebraic identities, component deletions, or successor theorem.

## T15 - RESULT freeze

`RESULT.md` was frozen read-only after all claim-level repairs.

Final SHA-256:

`BDBCCA9064DCA723E191B39EFB13FD87EA03E93EC53D4ED8DBCC9146A3525E06`

Recorded in `RESULT.sha256`; immediate post-freeze rehash matched exactly. RESULT is no longer modified after this point.

## T16 - durable completion fence

`child-spawn-status goldbach-g595-260831 --json` returned `[]`, so there were no unresolved spawn attempts.

Durable completion succeeded with

`sha256:BDBCCA9064DCA723E191B39EFB13FD87EA03E93EC53D4ED8DBCC9146A3525E06`.

Registry response:

- `durable_task_status = completed`
- `legacy_task_state = COMPLETED`
- `generation = 0`
- `protocol_revision = 1`

Final RESULT rehash remains unchanged. Goldbach remains OPEN.
