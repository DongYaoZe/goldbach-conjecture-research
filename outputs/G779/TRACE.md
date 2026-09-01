# G779 TRACE

Date: 2026-09-01 (+08:00)
Durable child: `goldbach-g779-260901`
Logical session: `s_9318d82fcab0311bd7b584aa`

This trace records reproducible research actions and claim provenance; it does not replace the self-contained RESULT.md.

## 1. Task and protocol

Read `tasks/G779.md` and `00_RESEARCH_PROTOCOL.md`. The task requires a fixed adversarial target, preservation of physical signs and one-count structure, work only under `outputs/G779`, direct primary-source reading for any positive literature use, and explicit separation of zero/local-main frequencies.

Task SHA-256:
`FAF74F75A923219FAF7F1260F129C839594FDE7690D31E37FE98DBA6C46B0CAA`.

Protocol SHA-256:
`67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.

## 2. Frozen/project inputs checked

Read and hash-checked the task-designated predecessors:

- G722: `DD974FD7DD98B652CE62769D7A4B104FEBECECCB9EE7AC1EA096161FA2BE0AC7`;
- G723: `A23DBAEFD5950B696369FDA18EB0B5249877D0A4EED8A3D7369C4027FB44E111`;
- G726: `D6E580979688C8519B58C885D506831DDEF7360000A442F7ED4EE6C46C1E1E83`.

Also read frozen G673 to reconstruct the exact one-copy hard-prime Gauss/root-number packet and frozen G742 as a transfer hint for an independently rederived epsilon-squared mechanism:

- G673: `D6D3512DB4B8EEE38A91C421B6BA19D92FBE327687A1EDAF0E4A7BFEFAAC376E`;
- G742: `3FF988FFA98BF1AAD33DF3AE9681FD67F508C527C6BFDC4E32DCAAC5D4B3461E`.

G742 is a different M2 branch; no M2 conclusion was imported as a U1 theorem. Its epsilon-squared idea was rederived directly in the U1 prime-modulus algebra and independently finite-checked.

## 3. Exact transform developed

Starting from

\[
\frac1{n-1}\sum_{\chi\ne\chi_0}
\tau(\bar\chi)\chi(-N)
\sum_{h,q}\alpha_n(h,q)\chi(h)\bar\chi(q),
\]

defined the denominator additive transform

\[
B_{n,h}(a)=\sum_q\alpha_n(h,q)e_n(aq).
\]

For nonprincipal `chi`, used the exact finite Gauss identity

\[
\sum_q\alpha_n(h,q)\bar\chi(q)
=
\frac1{\tau(\chi)}\sum_{a\bmod n}\chi(a)B_{n,h}(a).
\]

The `a=0` term vanishes because the Dirichlet character is zero there. The ratio of Gauss sums is

\[
\frac{\tau(\bar\chi)}{\tau(\chi)}
=
\chi(-1)\varepsilon_{\bar\chi}^2,
\qquad
\varepsilon_{\bar\chi}=\tau(\bar\chi)/\sqrt n.
\]

Opening the squared Gauss sum and using full character orthogonality gives, for prime `n` and `t` a unit,

\[
\sum_{\chi\ne\chi_0}\varepsilon_{\bar\chi}^2\chi(t)
=
\frac{n-1}{n}S(1,t;n)-\frac1n.
\]

This yields the exact centered complete-Kloosterman representation recorded in RESULT.md.

## 4. Finite diagnostics

Created `outputs/G779/CHECKER.py`. Current SHA-256:
`A51045E4D096EE7CD0F1962EB257A3A414AD48756FD6515A920EA41C5A619BC5`.

The checker verifies:

1. the prime-modulus epsilon-squared projector identity;
2. zero mean of the centered Kloosterman kernel;
3. the complete U1 denominator-side dualization including signs and argument orientation on random finite coefficients;
4. the Pólya–Vinogradov block/restoration exponent ledger over the complete U1 beta strip;
5. the prime fourth-moment theorem in both variable orientations;
6. the uniform general theorem in both orientations.

Observed output includes:

```text
PASS epsilon2 centered-Kloosterman cases=264 maxerr=1.690e-13 meanerr=8.631e-14
PASS BP-PolyaV block-restoration max_net=0.000e+00 ...
PASS natural-Q0 block exact cancellation maxerr=0.000e+00
PASS full U1 denominator-dualization cases=84 maxerr=3.847e-14
PASS BP prime fourth-moment restoration max_net=0.000e+00
PASS BP general-theorem restoration max_net=0.000e+00
```

These checks are diagnostic only; the algebraic identities and exponent inequalities are proved in RESULT.md.

## 5. Primary literature audit

Read the project-cached primary TeX of Blomer–Pascadi 2026 directly:

`literature/blomer_pascadi_2607.24311/main.tex`

SHA-256:
`77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`.

Checked the balanced theorem, prime/square-free fourth-moment theorem, uniform general theorem, theorem `polyaV`, trivial bound and large-size remark. Details are preserved in `SOURCE_AUDIT.md`.

## 6. Main-term chronology

The manufactured Kloosterman kernel is the nonprincipal hard-prime fluctuation coordinate. Its constant subtraction is only the principal-character mean at modulus `n`. It does not remove the low-prime affine singular-series main from G726/Stage A, because those low Ramanujan modes commute with the hard-prime character coordinate. Likewise, G723's same-arc singular-series-centered endpoint cannot be declared solved merely because a Kloosterman representation exists before the later positive norm.

Thus the transform is applied before tensorization/positivity and the local arithmetic main is kept as a separate obligation.

## 7. Final classification reached

- New exact algebraic advance: **YES**, a genuine nonseparable complete-Kloosterman kernel is manufactured.
- Literal fixed-modulus Blomer–Pascadi kernel match: **YES locally**, after granting/securing a separable coefficient interface.
- Physical coefficient already rank-one/separable in `(a,h)`: **NO proof**; it is generally joint.
- Full Fourier vector restorable at only polylog cost under current printed BP theorems: **NO**.
- J=7 deletion: **NO / open**.
- Stage A deletion: **NO / open**, because `X_c`/affine local main survives.
- Stage B deletion: **NO / open**, because the same-arc endpoint remains and current blockwise Kloosterman use is restoration-critical.
- Goldbach conjecture: **OPEN**.
