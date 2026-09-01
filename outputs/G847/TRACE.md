# G847 TRACE

Date: 2026-09-01
Durable child: `goldbach-g847-260901`
Logical session: `s_6ea04cb8137bc6887874ea6b`
Goal plan: `116f303352984cd8a98c2d06283ae5e9`

## 1. Assignment and scope

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G847.md` first. Task: end-to-end certification gate for the G805 classical-BV `(1+a)` candidate against Runbo Li's published `D_{1,2}>=1.9728` theorem.

Kept one fixed adversarial sufficiently large even target `N`. No target averaging was used. No Lean/lake and no push. All G847 writes are under `outputs/G847`.

## 2. Dependency chronology

At the dependency gate recomputed frozen hashes/read-only flags rather than trusting directory names:

- G805 PASS frozen/hash-valid: `9b34fd26b5974cebfa2844b4dd8e41f0f75e23bddd23b3224680c4ccccad2355`.
- G802 frozen/hash-valid: `e6535774dd57ab973894e5416cbdd3306cd30704e1e1c1e45c8aafb47220d7c1`.
- G804 frozen/hash-valid: `59bfff1075c1686ff2ffa1ea9428495abe86aa7fe8f1d47cdd7428d43e90b446`.
- G807 frozen/hash-valid: `961494ec8a3c6c659faea692997337030ea95862ea06f08e11f0b8a5b8085dfd`.
- G824 had become frozen after dispatch: `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`; unrelated, not used.
- G830 still lacked `RESULT.sha256`; provisional only and not used positively.
- G845/G846/G848/G849 had no output directories at this gate.

Therefore G847 could not outsource the G805 hostile audit to G845/G846; it performed it directly.

During finalization, two frozen audits were inspected and recorded chronologically:

- G806 hash `0d6ed2dfd8fe9c4889eb60778fdb1ea609b0f417217f789bbe5a2a9da00d23cf`: published Li theorem accepted structurally at `literature` status; numerical `1.9728` not independently interval-certified because the source ancillary uses ordinary Mathematica `NIntegrate` with thin slack. This is not a rejection; downstream use as a published theorem is explicitly allowed.
- G846 hash `674fa1557e8942e4e9e336c21c20c10034ca37a4f609790750faeaca910868dd`: `REPAIR AND ACCEPT` for G805. It identifies the correct source-facing sieve hypothesis as Iwaniec's `Omega_1` product condition rather than a stronger convenient density equality, recommends exact mass `pi(X)`, and writes errors as `o_a(1)`. Coefficient `8` and root bracket unchanged. G847 had independently reconstructed the same coefficient before this result froze; the repair is incorporated post hoc into final wording.

## 3. Runbo Li primary source

Read official current publication:

Runbo Li, *On Chen's theorem, Goldbach's conjecture and almost prime twins II*, Mathematical Reports 28(78) (2026), 39--61, DOI `10.59277/mrar.2026.28.78.1.2.39`.

Official journal PDF directly checked:

- `P_r`: integer with at most `r` prime factors counted with multiplicity;
- `D_{1,2}(N)=#{p<=N prime:N-p=P_2}`;
- exact `C(N)=product_{ell|N,ell>2}(ell-1)/(ell-2) product_{ell>2}(1-1/(ell-1)^2)`;
- Theorem 1.1: `D_{1,2}(N)>=1.9728 C(N)N/log^2N` for sufficiently large even `N`;
- end of proof: `4D>=7.8912 C(N)N/log^2N`, then divide by `4`.

Current official issue/PDF checked on 2026-09-01; no correction/retraction/withdrawal notice located.

Local extracted primary text hash:
`outputs/G128/runbo_li_chen_2026.txt` -> `0fc4123421bae6cad440e731054b9877a9b8617def50c36f820f90efef18f45f`.

## 4. Exact Proposition `(1+a)` terminology

Read current primary Li--Liu v2 TeX:
`outputs/G745/sources/li_liu_src/1+1.9v2.tex`, SHA-256
`819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

Its definition: fixed `1<=a<=2`; every sufficiently large even N is `N=p+rq`, `r<=q^(a-1)`, `r=1` or prime, `p,q` prime.

Only this terminology is imported; G847's theorem does not depend on Li--Liu's `(1+1.9)` proof.

## 5. G805 hostile re-derivation

Put `b=a-1`, `beta=b/(1+b)`, `R0=N^beta`.

Badness gives `q<r^(1/b)`; positivity gives `q<N/r`; canonical order gives `r<=sqrtN`. The active bounds cross at `R0`.

For prime `r` not dividing N and fixed-power X define `A_r(X)={N-rq:q<=X prime}`. For squarefree d on odd primes not dividing Nr,

`|A_{r,d}(X)|=pi(X;d,N*r^{-1})`.

This exact residue was the main hostile interface check.

### Bombieri source

Read primary full text of E. Bombieri, *On the large sieve*, Mathematika 12 (1965), 201--225, via the MathNet full-text archive. Theorem 5A states the square-root-level modulus estimate with `max_{(a,q)=1}`. Hence the residue may move with r and d; a new theorem call for each fixed r is uniform. Standard partial summation converts its psi formulation to pi.

### Linear sieve

Read the original full-text primary paper H. Iwaniec, *Rosser's sieve*, Acta Arith. 36 (1980), 171--202, DOI `10.4064/aa-36-2-171-202`, directly from the ICM/Acta archive. Theorem 1 gives the `F(s),f(s)` linear-sieve inequalities; the dimension-one table has `beta=2`, `A=2e^gamma`, so `F(s)=2e^gamma/s` up to `s=3` and `F(2)=e^gamma`. The official IMPAN record for Iwaniec's companion 1980 error-term paper was also checked.

The exact modern upper-sieve notation was additionally read in the current primary Li--Liu TeX: `S<=XV(z)(F(s)+O(log^{-1/3}D))+R_D`, and `F(s)=2e^gamma/s` on `1<=s<=3`.

Take `D=X^(1/2)log^{-B}X`, `z=D^(1/2)`, so `s=2` and `F(2)=e^gamma`.

Local product is `prod_{2<ell<z,ell not| Nr}(1-1/(ell-1))`. Using `(ell-2)/(ell-1)=(1-1/ell)(1-1/(ell-1)^2)` gives the same C(N) as Runbo Li. With log z~(1/4)logX the fixed-r main coefficient is `8`.

Result rederived:

`#{q<=X prime:N-rq prime} <= (8+o(1)) C(N)(r-1)/(r-2) X/log^2X + E_r(X)`

with `E_r(X)<<_A X/log^A X` uniformly.

## 6. Exceptional/remainder audit

- prime p below the varying sieve z: globally at most `pi(N^(1/(4a)+o(1)))` by uniqueness of canonical semiprime factorization;
- r|N: then prime `p=N-rq` divisible by r, so p=r; at most one q per prime divisor r of N;
- r<=N^(beta/2): trivial count gives `N^(1/2+o(1))`;
- `N^(beta/2)<r<=R0`: fixed-r sieve/PNT yields `O_a(C(N)N/log^3N)` main plus arbitrary-log BV remainder;
- main branch: summed BV error is `O_a(N/log^A N)`; even an integer harmonic bound would only spend one spare log;
- sieve intrinsic `O(log^{-1/3}D)` is uniform o(1) because every X is a fixed power of N;
- PNT/Mertens errors uniform on fixed exponent intervals;
- extra `(r-1)/(r-2)-1=O(1/r)` lower-order.

No target average appears.

Main prime-r partial summation gives integral

`int_beta^(1/2) dt/[t(1-t)^2]=2-a-log(a-1)`.

Therefore independently recovered

`B_a(N) <= (8(2-a-log(a-1))+o(1)) C(N)N/log^2N`.

No defect found in G805 for the threshold regime.

## 7. Count/endgame audit

Define repaired count

`D* = #{p<N prime: 2<=N-p, Omega(N-p)<=2}`.

Regardless of whether one's `P2` convention includes 1, only `p=N-1` can differ, so `D*>=D-1`.

Canonical semiprime factorization `r<=q` is unique:

- r<q counted once, no factor 2;
- r=q square counted once; for a<2 it is bad because r>r^(a-1);
- prime complement is automatically good with r=1;
- semiprime outside B_a is exactly good because r<=q^(a-1).

Thus `B_a<D*` forces Proposition `(1+a)`.

Runbo and G805 quantities are both raw unweighted counts and use exactly the same C(N). Ordinary HL notation `2C(N)` is irrelevant.

## 8. Root certificate

Created `outputs/G847/root_check.py`, using exact rational endpoints and `mpmath.iv` at 80 decimal digits.

SHA-256:
- script `40da00c5bdd4b2bd6cbe670b7c5442ab5944f531d92fd997f91c183fd5f12dd2`;
- output `8a8dfb3cd543c2dbe570bf6cfcab526368c082e0dc90e3faa19a16204b289f1c`.

It certifies:

- K(1.88057742355)-1.9728 > 0;
- K(1.88057742356)-1.9728 < 0;
- K(1.880577)-1.9728 > 0;
- K(1.880578)-1.9728 < 0.

Analytically `K'(a)=-8(1+1/(a-1))<0`, so the root is unique.

## 9. Strict endgame

For fixed a>a_BV put delta=1.9728-K(a)>0. Write G805 error as epsilon_a(N)->0. For large N choose |epsilon|<delta/2. Then

`D* - B_a >= (delta/2) C(N) N/log^2N - 1`.

Because `C(N)>=product_{p>2}(1-1/(p-1)^2)>0`, this tends to infinity. Hence D*>B_a and a good representation exists.

At exact a=a_BV there is no coefficient margin, so no theorem from this comparison. Literal six-decimal 1.880577 lies below the root; 1.880578 lies above.

## 10. Final verdict before artifact freeze

PASS.

Promotable project theorem: for every fixed `a_BV<a<=2`, Proposition `(1+a)` holds for every sufficiently large even N, where

`1.88057742355<a_BV<1.88057742356`.

This is literature-dependent (standard BV + linear sieve + Runbo Li 2026), not an internally self-contained reproof of those classical/published theorems.

Do not promote literal `(1+1.880577)`; safe explicit six-decimal theorem is `(1+1.880578)`.

Binary Goldbach remains OPEN.



## 11. Final validation and freeze

Final hostile validation after incorporating frozen G806/G846 chronology:

- reran `root_check.py`: PASS;
- strict UTF-8 decode for all G847 files: PASS;
- trailing-whitespace scan: PASS;
- scoped secret scan for common credential/key signatures: PASS;
- scoped Git status: only `?? outputs/G847/` for this child;
- recomputed frozen dependency hashes for G805/G806/G846/G802/G804/G807: all sidecars matched and all RESULT files were read-only;
- durable logical session was bound to LWS child `goldbach-g847-260901` before completion.

The final result keeps Runbo Li `1.9728` at `literature` status, per G806's numerical-certification caveat, and incorporates G846's `Omega_1` source-interface repair without changing the coefficient or threshold.

No Lean/lake. No push. No shared/sibling output writes.

### Durable completion

LWS child completion succeeded after final hash validation:

- child: `goldbach-g847-260901`
- durable task status: `completed`
- legacy task state: `COMPLETED`
- completion ref: `outputs/G847/RESULT.md#sha256=102c4a8576438b8c22cb8392cab66d80d3d07ff91fa6b2ff19939b0acb7a0099`
