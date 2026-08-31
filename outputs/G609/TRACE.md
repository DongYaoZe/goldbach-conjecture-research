# G609 TRACE — hostile functional/source audit of the G595 punctured-tau reduction

Date: 2026-08-31  
Durable child: `goldbach-g609-260831`  
Logical session: `s_972dc5b572f009b03cad2361`  
Write boundary: `outputs/G609/` only.

No Lean/lake. No push. Fixed adversarial Goldbach target throughout.

## T00 — durable setup

Started a new Local Shell logical session in Goal mode and bound

`goldbach-g609-260831 -> s_972dc5b572f009b03cad2361`.

Read:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G609.md`;
- `tasks/G609_PROMPT.txt`;
- Wave25 manifest.

Task scope: audit G595's central ratio-frequency deletion, including exact Fourier normalization, `F_m` dependence, affine divisor first moment, `sqrt(c)` endpoint, smooth seminorms, `u/g` one-count restoration, and interaction with the certified centering commutator. Required categorical verdict: PASS/REPAIR/FAIL.

## T01 — principal project inputs

Read directly before reaching the verdict:

- G595 RESULT + TRACE;
- Route250, Route251;
- hostile-certified Route261;
- candidate Route272;
- maintained Route274;
- Route219 H4 whole-family one-count geometry;
- G552 ratio-Mellin interface;
- G581 exact all-tau collapse / centering noncommutation;
- G587 hostile source audit / global centering commutator;
- G586 hostile blind certification of the exact localizer scale map.

The independent G609 verdict was already derived before opening Wave25 blind sibling G608.

## T02 — exact Fourier normalization

For each actual external state `xi` and product `m=kE`, set `z=log(k/E)` and keep the true profile `F_{xi,m}(z)`.

G595 uses

`hat F(tau)=(2pi)^-1 int F(z)e^{-i tau z} dz`

and

`F(z)=int hat F(tau)e^{i tau z} dtau`.

This convention is correct. Since the divisor sum at fixed `m` is finite, inserting Fourier inversion termwise yields the exact localized identity with the **m-dependent** kernel remaining inside the outer `(u,n)` sum.

Diagnostic: `checker.py` numerically reconstructs a Gaussian using exactly this normalization.

## T03 — mixed seminorm repair

G595 defines only

`N_R = sup_m sum_{j<=R} ||partial_z^j F_m||_1`.

That is enough for raw central/tail absolute bounds but is not enough, as written, to invoke G587's centering commutator after Fourier localization because G587 needs fixed-polylog sup/variation in `n`.

For the actual physical cell the missing bound is nevertheless provable.

Using

`k=sqrt(m)e^(z/2)`, `E=sqrt(m)e^(-z/2)`,

both `partial_z` and `m partial_m` are fixed linear combinations of normalized factor derivatives. Hence the physical dyadic localizer satisfies mixed bounds

`sup_{xi,m} sum_{j<=R,r<=S} ||(m d/dm)^r partial_z^j F_{xi,m}||_1 <= L^(C_{R,S})`.

On `M=c-an~c`, `aY/c~1`, so `Y partial_n` is `O(1)` times `M partial_M`. Therefore `hat F_{xi,M}(tau)` has the n-variation required by G587, uniformly for any fixed `|tau|<=L^D`.

G586 independently certifies that the exact collapse `E=gE'` only relabels `E_0` and the ratio scale and does not change normalized smooth seminorms. The Fourier effect is a unit factor `g^{-i tau}`.

## T04 — affine divisor first moment

For every real tau,

`|P_1^(tau)(m)| <= tau(m) log m`.

For `M=c-an>0`, `(a,c)=1`, divisor pairing gives

`sum_{n in interval Y} tau(c-an) <= 2 sum_{d<=sqrt(c)} # {n: an == c mod d}`.

If `(a,d)>1`, the congruence has no solutions because `(a,c)=1`. Otherwise it is one residue class, so its count is `<=Y/d+1`. Thus

`sum tau(c-an) << Y log(2c)+sqrt(c)`.

`checker.py` verified the underlying finite inequality in 515,508 coprime affine test states.

## T05 — sqrt(c) endpoint restoration

For each physical `u`, `g=(Bu,C)` is deterministic and `c=C/g<=C`. Therefore

`sum_{u~X} sqrt(c_u) <= X sqrt(C)`.

Maintained heavy H4 has

`C~BXY`, `B,X=N^o(1)`, `Y=N^(eta+o(1))` with fixed `eta>0` on a strict macroscopic cell.

Hence

`X sqrt(C)/(XY)=sqrt(BX/Y)=N^(-eta/2+o(1))`.

So the endpoint term is fixed-power smaller. It is not legitimate to make this claim outside the maintained macroscopic bulk; short-residual/boundary states remain assigned elsewhere.

## T06 — one-count versus N^o wording

A key quantifier repair: a fixed `L^-J` does not automatically beat an unspecified `N^o(1)` factor.

G595 used `sum_u Y_u << XY N^o(1)` in prose. G587 gives the actual sharper restoration:

- u has natural one-count length X;
- g is not an independent family;
- after the positive norm, u is paid absolutely;
- remaining legal tensor/smooth weights have fixed polylog costs.

Therefore G609 replaces the vague `N^o` restoration by a fixed exponent `C_out` in `L^(C_out)`. This is essential for an arbitrary-log conclusion.

## T07 — explicit J and D

Let `C_{R,S}` be the mixed Fourier-cell seminorm exponents and `C_out` the remaining fixed restoration exponent.

Central window:

`S_cen << XY L^(-J+C_{0,0}+C_out+2) + fixed-power endpoint`.

Sufficient choice:

`J >= max(2, A+C_{0,0}+C_out+4)`.

Far tail, fixed `R>=2`:

`S_tail << XY L^(C_{R,0}+C_out+2-D(R-1)) + fixed-power endpoint`.

Sufficient choice:

`D(R-1) >= A+C_{R,0}+C_out+4`.

Thus J and D are fixed after A and the legal fixed-log budget are fixed. A single finite J does not give every A.

## T08 — centering commutator integration

Route261/G587 proves pointwise-in-tau global equivalence between original q-level centering and collapsed q=1 centering, with arbitrary logarithmic saving, for each fixed material band `|tau|<=L^D` and fixed-polylog weights.

The actual weight after Fourier localization is

`W_tau(u,n) * hat F_{xi,c-an}(tau)`.

T03 proves it satisfies the same n-sup/variation hypotheses. To integrate the commutator over a band of length `O(L^D)`, request G567/G587 at the stronger internal exponent

`A_ctr = A + D + C_ctr(D) + 4`.

Then the integrated commutator remains `O(XY L^-A)`.

Safe operation order:

1. remove far Fourier tail directly from the raw physical inversion;
2. inside `|tau|<=L^D`, use certified physical-center / primitive-center equivalence with the actual m-dependent Fourier kernel;
3. remove the central interval by width;
4. leave only the punctured centered middle band.

No sign is used after it has been erased by a positive norm.

## T09 — direct primary-source audit

G609 directly inspected the original Siebert--Wolke scan page

`outputs/G587/sources/siebert_wolke/p328.jpg`.

Corollary 1 visibly contains:

- modulus range `<=x^(1/2)/(log x)^B`;
- maximum over all residue classes;
- maximum over all endpoints;
- arbitrary logarithmic saving.

This supports G587's first commutator term and smooth partial summation.

G609 also inspected the Lee--Leong v4 primary TeX

`outputs/G360/sources/lee_leong_2208.06141/main.tex`.

It contains explicit Mertens bounds of the form

`M(x) << x exp(-c sqrt(log x))`

and reciprocal-zeta bounds in the required zero-free regions. This supports the already-certified ordinary-density part used in the centering equivalence.

No external theorem is needed for the new Fourier/divisor estimates.

## T10 — independent verdict before sibling comparison

Verdict reached independently:

**REPAIR.**

The puncture/tail component is mathematically valid, but the theorem-facing statement must:

1. retain the actual `m`-dependent Fourier kernel;
2. state mixed `(m,z)` seminorms, not only z-seminorms;
3. replace arbitrary `N^o` restoration by fixed-log/exact one-count costs;
4. quantify J and D from the fixed log budget;
5. state the maintained macroscopic-Y support for the sqrt(c) deletion;
6. include enough spare logs when integrating the G587 centering commutator.

The balanced punctured Type-II theorem remains open.

## T11 — post-derivation G608 comparison

Only after T10 was fixed did G609 read Wave25 strict blind duplicate G608.

G608 frozen RESULT SHA-256:

`9A94E3A1C912FFE48DD1A62E01A3DC938D3DDEE6EC6B5D9EE45611EAD69EAE0A`.

G608 independently PASSes the puncture/tail mechanism and agrees on:

- exact m-dependent Fourier inversion;
- affine divisor first moment;
- sqrt(c) endpoint being power-small on maintained bulk;
- natural one-count restoration;
- J depending on requested A;
- D chosen from the smooth seminorm budget;
- far tail removed before invoking Route261 outside its tau range.

There is no mathematical contradiction. G609's `REPAIR` classification concerns the stronger source/functional parent wording, especially mixed seminorms and integrated centering.

## T12 — diagnostic files

Created under owned scope only:

- `checker.py`;
- `checker.out`.

Checks include:

- 515,508 finite affine divisor inequalities;
- Fourier normalization via Gaussian inversion;
- heavy-H4 sqrt(c) exponent ledger;
- sample J/D budget inequalities.

Finite checks are diagnostic only.

## T13 — provenance hashes

```text
BDBCCA9064DCA723E191B39EFB13FD87EA03E93EC53D4ED8DBCC9146A3525E06  G595 RESULT
EBA8DD892E1FB12B9E6AF48027B4BC213F29E02CE7A914EB9F14B40B92DE2424  G595 TRACE
799DB30E92EC56584904115084E312BBE330A7183305C6D9EAE002D7911C8426  Route261
ADA187B9330A1C028EBADD9DC34A767BE4C46330A0DB1B6E617CA1D70D4A7CB6  Route272
F640327C683C9B85A89853ABF052219502D5428ABEFAE20218CFFD189D6EEA47  Route219
8FB407B79C86A1485A40C07997211F47C495000177E61D0A91FE34BEF8CA0ED5  G587 RESULT
405EA4596CE9363829EE95174C141D8B79CBE2BCA9D0FD152A8154D0553A5194  G552 RESULT
BF18CB21624B66AA2BF55D1FA9950F1645FFF7A05ABE414B3B6F6B0E3BEB5CA4  Lee--Leong primary TeX
B814B2A9BF385A45635133BA9B719282D3214776DA958A103175E3C4F37F409E  Siebert--Wolke original p328 scan
```

## T14 — status before freeze

- Fourier/puncture/tail mechanism: proved component after repair;
- Route272 wording: REPAIR;
- strict blind G608 puncture/tail duplicate: PASS;
- punctured balanced centered H4 Type-II: OPEN;
- H4: OPEN;
- Goldbach: OPEN.

Final validation, freeze, `RESULT.sha256`, secret scan, durable completion, and Goal finish follow below.

## T15 — freeze checkpoint

Terminal scope validation passed: `git diff --check -- outputs/G609` was clean, the secret scan returned no findings, and `checker.out` still ends with `ALL G609 DIAGNOSTIC CHECKS PASSED`.

`RESULT.md` was frozen read-only with SHA-256

`40232C092A174B94FC018A3848B92B1442FE3D556EB77235149D40474D817364`.

`RESULT.sha256` contains the same digest. RESULT is not modified after this checkpoint.

## T16 — durable completion

LWS durable completion succeeded for `goldbach-g609-260831` with completion reference

`outputs/G609/RESULT.md#sha256=40232C092A174B94FC018A3848B92B1442FE3D556EB77235149D40474D817364`.

The returned durable status and legacy state are both completed/COMPLETED, protocol revision 1. Goldbach remains OPEN.
