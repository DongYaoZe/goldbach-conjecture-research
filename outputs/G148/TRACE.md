# G148 TRACE — subpower-to-one-third whole physical transport audit

Date: 2026-08-29  
Durable child: `goldbach-g148-260829`  
Logical session: `s_3afada0968d9399d2382e48a`  
Session run: `r_763209f1dfc903fd1cdc4f19`

## 0. Protocol / scope

Task packet: `tasks/G148.md`.

Required objective: hostile audit of whether Route072/G133 physical alpha-invariance extends from two fixed powers to

`alpha0=exp((loglog N)^3)` and `alpha1=N^(1/3)`, using G106/G116/Route066 at the lower endpoint and repaired Route011 at the upper endpoint.

Hard constraints obeyed:

- only `outputs/G148/` written;
- no Lean/lake;
- no push;
- no destructive git operation;
- existing dirty/untracked workspace state treated as foreign and left untouched.

Pre-write `git status --short` was already heavily dirty/untracked across the project; `outputs/G148` did not exist. This child did not attempt to clean or normalize that state.

## 1. Durable LWS session

Started a new Goal-mode logical session:

- session id: `s_3afada0968d9399d2382e48a`;
- session run: `r_763209f1dfc903fd1cdc4f19`.

Bound it exactly with

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g148-260829 --session-id s_3afada0968d9399d2382e48a
```

from `D:\Documents\tools\localshell-web-supervisor`.

## 2. Mandatory project inputs read

Read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G148.md`;
- Route006 exact triangular signed criterion;
- Route011 repaired high-k BV wedge;
- both Route064 notes (subpower least-prime reduction and full centered kernel);
- Route066 full subpower infrastructure;
- Routes069,070,072,073,075,076;
- G44, G106, G108, G116, G119, G120, G128, G130, G133, G135, G138, G139, G140 results;
- G44/G106/G116/G133 traces/source regions as needed for the decisive claims.

The crucial hostile source checks were not delegated to parent summaries:

1. reopened G44/Route011 to verify the coprimality repair `(d,N)=1,(c,N)=1` and the separate physical conclusion `P_H=O_A(N/log^A N)`;
2. reopened G116 Sections 5--7 to verify the strengthened `U_N` argument and both physical AP-main branches;
3. reopened G133 result/trace to verify common dyadic blocks, unequal natural tops, and the primitive/unrestricted bookkeeping;
4. reopened Huang--Li primary TeX around Lemma 1, Lemma 2, the squarefree expansion, and `S1/S2` definitions.

## 3. Primary-source checks

### Huang--Li primary TeX

Local source:

`outputs/G35/hl_v2_src/Huang-Li_CANT_2019_updated.tex`

SHA-256:

`9B9A204484EA053EAC27ECA53FF515075FB6C48BF29F7550711CFB2983F8EE4F`

Directly checked:

- Lemma 1, source lines 195--211: for `log N << log R`, the two `mu/phi` coefficient sums have singular-series main `S(N)` and zero main respectively, with `exp(-c sqrt(log R))` error;
- Lemma 2, source lines 216--229 and proof through 367: the `g_N/phi` logarithmic coefficient has singular-series main; the proof explicitly uses the zeta zero-free region and controls the `N`-dependent Euler factors;
- squarefree replacement/source lines 556--607: `Lambda`, low/high divisor split, `mu^2`, and the exact strict `k<(N-n)/alpha` representation;
- squarefree expansion/source lines 624 onward: progression modulus `[d,b^2]`.

The original source's fixed-power hypothesis `log N << log R` is **not** itself enough at `R=alpha0`; the task correctly needs G106/G116's sharpened zero-free analysis. I did not silently apply the published fixed-power statement outside its written range.

### Endpoint/sign literature reopened

These are not needed to prove the mixed transport, but they are mandatory context for deciding whether transport is a new signed estimate.

- Wu 2008 local text `outputs/G128/wu_0709.3764.txt`, SHA-256 `2E6BD146E686A5F263E5A8A024DC949B33C116036843814004290A802CD218EC`; source around Lemma 2.2 and line 219 explicitly drops `S4` by non-negativity.
- Matomaki--Zuniga Alterman local text `outputs/G128/matomaki_zuniga_2405.19063.txt`, SHA-256 `17A05CCB05624C8E81461C5A172CF12F3616C35C2C692EF7F54DD6C8A13CC407`; source explicitly introduces `W^+(n)=max(W(n),0)` before switching.
- Runbo Li 2026 local text `outputs/G128/runbo_li_chen_2026.txt`, SHA-256 `0FC4123421BAE6CAD440E731054B9877A9B8617DEF50C36F820F90EFEF18F45F`; checked `1.9728`, the `1/11.49`, `1/6.18` Wu parameters, and the stated `19101/32000` level.
- Friedlander--Iwaniec local text `outputs/G38/fi_asymptotic_sieve.txt`, SHA-256 `F02B3311575B9DEDE51011746ECA80DFA15F5D88038656C2659FE63073CD066F`; checked the primary-source discussion that bilinear cancellation is the additional parity-breaking input.

These checks reinforce the negative strategic conclusion: a global physical transport theorem does not legalize multiplying one-sided nonnegative sieve certificates by Route006's sign-changing coefficients.

## 4. Provenance hashes for governing project files

Key hashes recorded before writing G148:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
D9480CC7817E9AB922AD9702AD0C14D39BC20E5F3733174FF8D5B921B3D91202  tasks/G148.md
6BCFFB24AF24B915D092C036DB7788AC6FBA077B092F6ED3F1B73EC0A5CCB63E  Route006
56C910CEE7B10DA3CF75C4914817D32ED3BEB73878B788D5B01AA1AEF37E260C  Route011
95F3A9DA15C4BC252ED20DD00C7364AFDC3F61E48A181E17D3EE47A192DE6106  Route064 centered
58AFDD84F0C20F246AD77D4863B75F860218813983EC88345C2CCABCBAB08278  Route064 least-prime
0BF3840E531BF32C6355BA794FF6323E7F4F495C8FB6D83D44ED53F39345752A  Route066
F0A3540802F9C3358FACB80A210B66DFAABB2644D76F886EB4ADC0C343FDC070  Route069
76B254D71C7012782D40CC8ECB8E776BAE93CC77421C4C1999AEB94C40900968  Route070
7AF3E184457E08B3DA8C61DCFC975EF572BF03E100AB253196C5F07675E99033  Route072
EA2339E87664EB7A2B5BA19AA8CE2809FA34234B2098DE51E0C8DBB99437B5A4  Route073
1E914B51B3831139B4565BE9CD246826EC18C5C28E1707378B6F61D9409D9A3D  Route075
335D02445115F77BD09A96A84DD48F22FD6742499172225B8FE2834D4F914EA7  Route076
8606EDBAFC69F3C77F0A08D79C367FDC06FEE3A208B315279C064BF8F668AE4F  G44 RESULT
A41B5230F9DFEB10E6A68FA40718DBA8665FF5A2B5C8C2CB2F54FFC9A14D877D  G106 RESULT
44433DAEFA6F6AB6553936F6F08ED010E6F8BE3592131D77541135D08127345E  G108 RESULT
A896D2242C81DB707D03A055236E315BEE6E5FF19DC2E75E597E4FCEDD95CB1C  G116 RESULT
739D9A4050D3E222F7ECAFA7F6D8F9FCDD61FC93386B2BFA4A33F230ECE3B238  G119 RESULT
BA66895DA1727F9B314EDCD06D33AC8AE58343278AAFCCD4702CCC6F5C209FCC  G120 RESULT
E4DA7FC21A044E7BFA8B3DA74275332A21AE378081A4041B7052F6366A2F721D  G128 RESULT
95946D3FCBA85959CBF9E00CA0743B9B796EFAFC269824A9529E9537D4EBDCCC  G130 RESULT
4F947757A5D6FC1C7871E76A7E90D1CF921837473D8EA4A522101CBF9BEE8488  G133 RESULT
20875CEEA238D864B30335F84B35ADBEA9DD9A4C33A81C35A057E433D820FAA4  G135 RESULT
0C6ED54848AB086C5D0826C7813E4E3E81C7A0AFD78727D01E3270CF3AE46210  G138 RESULT
F8AAE82ED73B025BE635FD5A67C1206E98CEED1BCC5E0D3937AD07F1041E7CC3  G139 RESULT
C1C9A6EA4DFE2B9316DE218413118732351AE7F197051E5053DF74BCE2176398  G140 RESULT
```

## 5. Independent derivation ledger

### A. Exact sign/endpoints

Started from complete physical

`P(alpha)=-sum_{d>alpha} mu(d)log d sum_{k<N/d} mu^2(dk)Lambda(N-dk)`.

Subtracting at `alpha1>alpha0` gives plus sign on `(alpha0,alpha1]`. Checked strictness against the original `d>alpha` and `dk<N`; no `d=alpha0`, yes `d=alpha1`, and no `dk=N` term.

### B. Low-k multiplicity attack

Tried to find a missing `tau(m)` or selected-prime multiplicity. None exists in the annulus formulation: the original double sum indexes one physical divisor incidence by `(d,k)`. Direct count is at most `alpha1*K_BV`, hence `N^(5/6)polylog`. Canonical small-prime multiplicity only becomes an issue after a later least-prime reorganization, not in the annulus proof.

### C. The dangerous mixed-endpoint issue

G133's fixed-power proof cannot simply be quoted with `eta0=o(1)`, because its lower-endpoint coefficient constants are not uniform as `eta->0`. Replaced exactly that endpoint by G116. No limit-in-eta argument was used.

### D. Whole physical versus centered block

Potential failure: G116's final boxed statement names `E_triangle,H`, so perhaps only `P_H-M_H` is known.

Resolution: G116 Section 6.1 estimates `M_H` separately; Sections 6.2--6.5 independently process the physical prime-progressions, tails, nonprimitive packet and AP main. Route011's repaired source explicitly boxes `P_H=O_A`. Hence the same G116 physical proof gives `P_H(alpha0)=O_A` separately. This is sufficient for the physical annulus.

### E. U/V endpoint attack

Potential failure: top blocks have `D<2alpha0`, so `D/2<alpha0` and the subpower coefficient lemmas cannot be used there.

Resolution: the exact top formula contains only `alpha0,D`; it does **not** insert `D/2`. For `D>=2alpha0`, every one of `alpha0,D/2,D` is admissible. Therefore no illegal coefficient cutoff occurs.

Potential failure: `V_N` tends to a nonzero constant.

Resolution: correct. `V_N(R)=-S(N)+small`, not `o(1)`. The same constant occurs at both physical interval endpoints and cancels exactly before estimating the errors. Dropping it would be a proof error; keeping and cancelling it makes the block small.

Potential failure: `H U_N(alpha0)` could be huge in the last blocks.

Resolution: `U_N(alpha0)=O_A(alpha0/log^A N)` and `H alpha0=N alpha0/D<N`; in the three-endpoint branch it is at most `N/2`. No blowup.

### F. Unequal natural tops

`K(alpha1)~N^(2/3)` but `K(alpha0)=N^(1-o(1))`. Used one common dyadic family. Above the upper fixed-power top, `P_H(alpha1)=0`, leaving `-P_H(alpha0)`, which is still an entire legal G116 block. Each straddling/final block is exactly a repaired partial-top block. Only `O(log N)` blocks occur.

### G. Nonprimitive / proper-prime-power conventions

Did not identify unrestricted and primitive coefficients pointwise. Used the exact unrestricted annulus, while citing the audited global nonprimitive restoration. Proper prime powers belong to the common squarefree-replacement error and do not alter the cutoff annulus.

## 6. Strongest inference and forbidden stronger inferences

Proved inference:

`P(N^(1/3)) = P(alpha0) + O_A(N/log^A N)` for every fixed `A`.

With separately audited mean asymptotics and nonprimitive bookkeeping:

`E_triangle(N;N^(1/3)) = E_triangle(N;alpha0) + O_A(N/log^A N)`.

Not proved / explicitly rejected:

- semiprime-restricted transport;
- Omega-restricted transport;
- least-prime-band transport;
- factor-restricted Route011;
- termwise identification of Route070's `q=pc` family with the endpoint packet;
- any new lower bound on the common scalar.

## 7. Strategic interpretation

At `alpha0`, squarefree rough composites have exactly zero physical high coefficient. The physical scalar is therefore reorganized into prime complements plus canonical least-prime/nonrough boundary families. On a hypothetical Goldbach counterexample the prime-complement family is absent, leaving the subpower least-prime physical packet.

But the full centered coefficient in the bulk is

`W_high,alpha0(m) + S(N) mu(m)`.

Thus rough composites still carry the parity coefficient `S(N)mu(m)`. The mixed transport merely proves that the apparently different `eta=1/3` physical geometry and the subpower least-prime physical geometry encode the same global scalar. It does not diminish the signed obstruction.

Route070 is therefore best viewed as a theorem interface / coordinate system for this same obstruction after complete recombination, not as a separately small transported sector.

## 8. Final verdict

**Mixed physical transport survives.** No first failure exists in the low-k support, subpower coefficient uniformity, top block, nonprimitive restoration, or unequal top ranges. The first would-be failure — applying the fixed-power theorem nonuniformly as `eta->0` — is avoided by using G116 directly at `alpha0`.

The result is structurally useful but analytically non-closing: it is a global near-invariance theorem, not a parity-breaking sector estimate.
