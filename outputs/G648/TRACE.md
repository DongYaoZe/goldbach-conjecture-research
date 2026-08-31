# G648 TRACE — strict-blind M2 CRT-stable weighted reciprocal-prime attack

Date: 2026-08-31
Durable child: `goldbach-g648-260831`
Logical session: `s_48d95440f420c9146dea13d3`

## 0. Blind fence and scope

Task SHA-256:

`461F5F5E3D972F7C2EDDE4126676A4470A1401F0584933730A09E77CBAE262FB`

Protocol SHA-256:

`67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`

Owned write scope is only `outputs/G648/`.

Before freezing `PROVISIONAL.md`, G648 did **not** read:

- `outputs/G632/**`;
- Route299;
- Route300;
- any synthesis known to be derived from G632/Route299/Route300.

Blind-safe project inputs read before the provisional freeze:

- Route249 SHA `11564B68AA26E732550CB61DA477218D66D9DA610653BE02F657848AFC59E099`;
- Route268 SHA `D04908BC6AED23CE5C6A2DB2BADA2C0FECA48A84D58572094D3DEC6185552DEA`;
- Route285 SHA `5EA0D1DCD5509C53D1589A9FCD5B46A7C339FD794FE591585F745EE264A25BDE`;
- earlier pre-G632 results G580, G600, G614, G566, G571;
- Vaughan character large sieve source SHA `35D4AFB3260B4B1EA8134B62C3D45F8CF137D419D1908288CC47D5F3CE9FF91D`.

The durable child was bound successfully before substantive work.

## 1. Exact inherited M2 normalization

Use Route249/268/285 notation relative to the square-root modulus scale `Q`:

\[
P=Q^\beta,\qquad H=Q^{2\beta-1},\qquad \frac47<\beta<\frac7{12},
\qquad P^2=QH.
\]

For the primitive quotient `m=1`, one separated legal pre-absolute-value tensor is

\[
\mathcal C=
\sum_{d\asymp Q}^{sf}\mu(d)
\sum_{h\asymp H}
\sum_{p_1,p_2\asymp P}
W(d,h,p_1,p_2)
 e_d(Nh\overline{p_1p_2}),
\]

with exact unit, smooth, fixed-target, and localizer conditions retained.

Its trivial scale is

\[
QHP^2=Q^2H^2,
\]

while the pre-Route125 target is

\[
Q^2H(\log N)^{-A}.
\]

Thus a direct fixed-modulus reciprocal theorem must indeed recover one full factor `H`, as Route285 states.

Small proper quotients `m<=log^B N` and the corrected descendants remain exact outer layers. In the complete Route249/G571 notation

\[
q=amtcr,\qquad j=amk,\qquad ar\mid N-jp_1p_2,
\qquad (q/(tc),j)=am.
\]

G648 never drops the `(t,c)` family or reuses a Möbius sign after a positive norm.

## 2. Blind attack A — additive reciprocity before the d-absolute value

On the primitive unit layer,

\[
e_d(Nh\overline{p_1p_2})
=e_{p_1p_2}(-Nh\bar d)
 e\!\left(\frac{Nh}{dp_1p_2}\right).
\]

This keeps `mu(d)` and changes the modulus to the semiprime `p1 p2=P^2=QH`, while the Möbius variable has length `Q`, which is longer than the square root of `P^2` throughout the M2 strip.

This is scale-attractive, but the available prime-modulus Möbius/trace-function theorems do not literally attach to the semiprime modulus. CRT splitting of `p1p2` leaves two linked prime-modulus trace factors on the same `d`, and residue splitting asks for Möbius cancellation in moving arithmetic progressions. No source-legal positive theorem was obtained from this orientation.

Classification: **open interface / no current attachment found**, not an impossibility theorem.

## 3. Blind attack B — one-count semiprime compression into Bettin–Chandee

Compress the pair `(p1,p2)` into the one-count semiprime coefficient `u=p1p2`. The exact phase is a Bettin–Chandee trilinear Kloosterman fraction with

\[
A=H,\qquad M=P^2,\qquad N_{BC}=Q,\qquad \vartheta=N_{Goldbach}=Q^2.
\]

The conductor factor is exactly harmless at power scale:

\[
\frac{|\vartheta|A}{MN_{BC}}=
\frac{Q^2H}{P^2Q}=1.
\]

Primary source read directly:

Bettin--Chandee, *Trilinear forms with Kloosterman fractions*, Theorem 1 / `thm:boundTri`, cached as

`outputs/G648/sources/bc/bettin_chandee.tex`, SHA-256

`6DF1439B3E777A73D62134B432490B55BB6210CDFECC280FD6C07D09803C039E`.

The theorem gives

\[
\|\alpha\|\|\beta\|\|\nu\|
\left((AMN)^{7/20}(M+N)^{1/4}
 +(AMN)^{3/8}(AN+AM)^{1/8}\right)Q^{o(1)}.
\]

For the M2 scales, the norm product has exponent `Q^(2 beta)` and the two total exponents are

\[
Q^{39\beta/10+o(1)},
\qquad
Q^{4\beta-1/8+o(1)}.
\]

Against the trivial `Q^(4 beta)`, their relative savings are

\[
Q^{-\beta/10},\qquad Q^{-1/8}.
\]

The first branch dominates throughout M2, so the actual BC attachment recovers only `Q^(beta/10)`, much less than the required

\[
H=Q^{2\beta-1}.
\]

The remaining exponent is

\[
(2\beta-1)-\beta/10=19\beta/10-1,
\]

which ranges from `3/35` to `13/120`.

If one could independently eliminate the first BC branch, the second branch would leave only

\[
Q^{2\beta-9/8},
\]

namely `Q^(1/56)` at beta=4/7 and `Q^(1/24)` at beta=7/12. No legal elimination was found.

### Wright II, 2026-08-27

Primary source independently fetched and read:

Thomas Wright, *Trilinear Kloosterman fractions II: subdyadic intervals and nearly balanced convolutions*, arXiv:2608.27732, source SHA

`9FF5963EA621D44D980BD8D07A2994E93E9E0F66EF2A3E69C5A33EFC28B24769`.

Its `BCsubdy` theorem obtains additional savings when **both** relevant physical sets are genuinely subdyadic intervals or consecutive elements of a congruence class, with cardinalities shortened by `X^-eta`. The M2 semiprime support is sparse but is not such an interval/congruence segment, while the physical squarefree `d` family is still a full dyadic family. Artificial chopping creates a restoration cost rather than a free theorem hypothesis. Therefore this very recent result does not literally improve the G648 packet.

Classification: BC is a legal but insufficient literature attachment; Wright II is a theorem-shape mismatch for this packet.

## 4. Blind attack C — put h inside Bourgain--Garaev multilinear reciprocity

On `(h,d)=1`,

\[
h\bar p_1\bar p_2
=\overline{p_1p_2\bar h}\pmod d.
\]

So one can formally view the physical sets as

\[
\mathcal P_P,\quad \mathcal P_P,\quad \overline{[H,2H]}.
\]

This is the natural way to ask Bourgain--Garaev to recover the frequency family before it is restored trivially.

Primary source read directly:

Bourgain--Garaev, *Kloosterman sums in residue rings*, arXiv:1309.1124, PDF SHA

`3746ADB39E0A64BDBAB19F49596E9623BA943CA505211B95224ED0CA04D8D785`.

Their general-modulus multilinear Lemma 1 says that for each fixed `gamma>0` there exist `epsilon,tau>0` and a theorem-prescribed integer

\[
k=k(\gamma)
\]

such that `k` independent sets satisfying size and anti-concentration conditions enjoy a power-saving product-exponential estimate. It does **not** state that `k<=3`. G648 has only the two physical prime factors and the one physical frequency factor. Manufacturing further independent variables would change the one-count packet.

The explicit two-variable Theorem 3 is the source used in G614's direct two-prime analysis; adding the short `h` variable by a naive moment does not improve the M2 power because `H<P`.

Classification: **no source-legal three-factor Bourgain--Garaev power saving**.

## 5. Blind attack D — exact multiplicative Fourier / conductor decomposition

This is the strongest blind reduction found.

For units `A,y mod d`, with

\[
\tau_d(\chi)=\sum_{x\bmod d}\chi(x)e_d(x),
\]

character orthogonality gives the exact identity

\[
\boxed{
e_d(A\bar y)
=\frac1{\phi(d)}
\sum_{\chi\bmod d}
\tau_d(\chi)\bar\chi(A)\chi(y).
}
\]

Thus on the primitive quotient one separated tensor is exactly

\[
\boxed{
\mathcal C=
\sum_{d\asymp Q}^{sf}
\frac{\mu(d)}{\phi(d)}
\sum_{\chi\bmod d}
\tau_d(\chi)\bar\chi(N)
H_\chi P_{1,\chi}P_{2,\chi},
}
\]

where

\[
H_\chi=\sum_{h\asymp H}c_h\bar\chi(h),
\qquad
P_{i,\chi}=\sum_{p\asymp P}a_{i,p}\chi(p),
\]

and nonunits are represented by the standard zero extension of Dirichlet characters. This keeps `d`, `mu(d)`, `h`, and both prime variables joint until the character transform.

### 5.1 Exact CRT-stable induced Gauss formula

Let `d=rs` be squarefree and let `chi mod d` be induced from a primitive `psi mod r`. Then directly by CRT,

\[
\boxed{
\tau_d(\chi)=\mu(s)\psi(s)\tau_r(\psi).
}
\]

Indeed, CRT separates the Gauss sum into

\[
\sum_{a\bmod r}\psi(a)e_r(a\bar s)
\cdot
\sum_{b\bmod s,(b,s)=1}e_s(b\bar r),
\]

which equals `psi(s) tau_r(psi) * mu(s)`.

Therefore the physical squarefree sign satisfies the exact cancellation

\[
\boxed{
\mu(d)\tau_d(\chi)
=\mu(r)\psi(s)\tau_r(\psi).
}
\]

The complementary CRT factor does **not** disappear. Its Möbius sign is converted into the explicit character weight `psi(s)`. This is the multiplicative-Fourier version of Route285's warning that a complementary CRT reciprocal weight on the same prime cannot be discarded.

The physical polynomials also retain the complementary nonunit masks:

\[
H_{\psi;s}=\sum_{h\asymp H,(h,s)=1}c_h\bar\psi(h),
\quad
P_{i,\psi;s}=\sum_{p\asymp P,(p,s)=1}a_{i,p}\psi(p).
\]

No cofactor is silently removed.

### 5.2 Existing character large sieve recovers the full H power

Primary source directly inspected: Vaughan, *Math 571 Chapter 5: The Large Sieve*, Theorem 4, SHA

`35D4AFB3260B4B1EA8134B62C3D45F8CF137D419D1908288CC47D5F3CE9FF91D`.

For primitive characters it gives

\[
\sum_{q\le R}\frac q{\phi(q)}
\sum_{\chi\bmod q}^{*}
\left|\sum_n a_n\chi(n)\right|^2
\ll (L+R^2)\sum_n|a_n|^2,
\]

where `L` is the physical polynomial length.

Fix a dyadic primitive-conductor layer `r~R` and first fix the complementary cofactor `s~S=Q/R`. Since

\[
\frac{|\tau_r(\psi)|}{\phi(rs)}
\ll \frac{R^{1/2}}Q(\log Q)^{O(1)},
\]

trivial restoration of the `S~Q/R` cofactors costs exactly `R^{-1/2}` at power scale.

For each fixed `s`, the large sieve gives

\[
\sum_{r\sim R}\sum_{\psi\bmod r}^{*}|H_{\psi;s}|^2
\ll (R^2+H)H L^{O(1)}.
\]

For each prime polynomial, applying the same theorem to its square/product convolution gives

\[
\sum_{r\sim R}\sum_{\psi}^{*}|P_{i,\psi;s}|^4
\ll (R^2+P^2)P^2L^{O(1)}.
\]

The product-convolution coefficients have bounded representation multiplicity on one-count dyadic prime tensors, so their `L2` norm costs no fixed power beyond `P^2`.

Hölder `2 x 4 x 4` therefore gives the complete conductor-layer envelope

\[
\boxed{
\mathcal C_R
\ll
R^{-1/2}
\sqrt{H(R^2+H)}
\,P\sqrt{R^2+P^2}
L^{O(1)}.
}
\tag{G648.1}

At the top primitive conductor `R=Q`, using `P^2=QH`, this is exactly

\[
\boxed{
\mathcal C_Q\ll Q^2H L^{O(1)}.
}
\]

Thus the exact same-character family plus existing large sieve has already recovered the **entire missing fixed power H**. What it does not provide is the required negative logarithm.

This does not contradict Route285: Route285 calibrated a direct fixed-modulus reciprocal-prime theorem. G648 instead keeps the squarefree modulus family, material frequencies and both primes joint until multiplicative Fourier expansion, and obtains the H power from their common-character covariance.

### 5.3 Every conductor separated by a fixed power from Q is negligible

Equation (G648.1) gives three regimes.

If `R>=P`,

\[
\frac{\mathcal C_R}{Q^2H}
\ll \left(\frac RQ\right)^{3/2}L^{O(1)}.
\]

If `H^{1/2}<=R<=P`,

\[
\frac{\mathcal C_R}{Q^2H}
\ll \frac{\sqrt{RH}}Q L^{O(1)},
\]

whose maximum at `R=P` is `Q^{-3(1-beta)/2+o(1)}`.

If `R<=H^{1/2}`,

\[
\frac{\mathcal C_R}{Q^2H}
\ll \frac{H}{Q\sqrt R}L^{O(1)},
\]

which is fixed-power small throughout M2.

Consequently, for every fixed `delta>0`, all conductor layers

\[
\boxed{R\le Q^{1-\delta}}
\]

are fixed-power negligible. The only same-character sector that can remain critical is

\[
\boxed{R=Q^{1-o(1)},}
\]

i.e. a primitive or near-primitive conductor with complementary cofactor

\[
s=Q^{o(1)}.
\]

On this survivor the exact CRT weight `psi(s)` must remain.

## 6. The sharpened blind theorem target

The primitive top-conductor core is

\[
\boxed{
\mathfrak R=
\sum_{d\asymp Q}^{sf}
\frac{\mu(d)}{\phi(d)}
\sum_{\chi\bmod d}^{*}
\tau_d(\chi)\bar\chi(N)
H_\chi P_{1,\chi}P_{2,\chi}.
}
\]

The separated large-sieve argument gives only

\[
\mathfrak R\ll Q^2H L^{O(1)}.
\]

Therefore the weakest clean successor found blindly is a **CRT-stable primitive-rootnumber cubic character covariance theorem**: for every fixed `A`, prove

\[
\boxed{
\mathfrak R\ll_A Q^2H L^{-A}
}
\tag{G648.2}

uniformly over the exact inherited tensor/localizer class, fixed adversarial target `N`, and the near-primitive cofactor twists arising from exact conductor induction.

For the complete small-quotient/descended packet, the theorem must additionally tolerate:

- `m<=L^B`, which appears as the exact unit twist `chi(m)` and a polylog modulus rescaling;
- the exact Route249/G571 `(t,c)` layers, with their physical signs and harmonic restoration;
- target-gcd descendants;
- nonunit/prime-power/principal layers kept separately until their inherited power-small estimates apply.

G648 does **not** claim (G648.2). It only proves that ordinary positive character moments recover the whole H power and localize the remaining fixed-power obstruction to the near-primitive root-number covariance.

This is substantially weaker than asking a future pointwise reciprocal-prime theorem to save a new full power `H`: after the exact family transform, the genuinely missing analytic strength is logarithmic.

## 7. Diagnostic checker

`outputs/G648/checker.py` / `checker.out` verifies:

- the M2 identities `P^2=QH`;
- BC branch savings and exact residual H deficits at beta=4/7, 23/40, 7/12;
- 60 induced quadratic-character Gauss identities `tau_{rs}=mu(s)psi(s)tau_r`;
- the physical `mu(d)`/induction-sign cancellation;
- 296 exact character Fourier identities on small prime moduli;
- the conductor-layer exponent formulas in all three regimes.

The run ends `G648 BLIND CHECK PASS`.

Finite checks are diagnostic only; the displayed algebraic identities are proved directly and the infinite analytic estimates use the cited large sieve.

## 8. Blind verdict before unblinding

\[
\boxed{\textbf{STRUCTURAL POSITIVE REDUCTION / NO WHOLE M2 DELETION}}
\]

Blind G648 independently finds:

1. direct pointwise reciprocal-prime technology remains short of the required full H;
2. grouped-semiprime Bettin--Chandee is legal but saves only `Q^(beta/10)` because of its first branch;
3. Wright II subdyadic improvement does not literally match the sparse semiprime/full-modulus supports;
4. Bourgain--Garaev's arbitrary-modulus multilinear lemma requires a theorem-prescribed number of independent factors and cannot be invoked with only `(p1,p2,h)`;
5. exact multiplicative Fourier expansion is CRT-stable and converts the cofactor Möbius sign into the indispensable weight `psi(s)`;
6. existing primitive-character large sieve plus `2 x 4 x 4` Hölder recovers the **full H fixed power**;
7. every conductor `R<=Q^(1-delta)` is fixed-power negligible for fixed `delta>0`;
8. the only fixed-power-critical same-character sector is primitive/near-primitive conductor, where one additional logarithmic root-number cubic covariance is still open.

No target averaging is used. No sign is reused after a positive norm. No whole M2 theorem and no Goldbach proof is claimed.

Goldbach remains **OPEN**.

## 9. Provisional freeze and unblind record

After the blind analysis above was written, `PROVISIONAL.md` was hashed and frozen **before** any forbidden comparison source was opened.

Freeze SHA-256:

`AC2F61298819BC5A11D30A04185E9C47840421E8C621E358909A40F42CDFF8BB`

The file attributes after freezing were `ReadOnly, Archive`, and the hash was rechecked unchanged. The frozen provisional is not edited after this point.

Only after that freeze, G648 opened:

- `outputs/G632/RESULT.md`, SHA `9CFEB31179B5546765110D73DDFD3BFBAFCC6154AB34DF8A980F20469B02039F`;
- Route194, SHA `E7565D430C0B32FFCAEC57A0212BA554D604C8E875AC080107AF9B6567B54A58`;
- Route299, SHA `C7FA80CEC7E303A534DEBDF0092A779EA4299ACEED840E7D70F03A239C72903A`;
- Route300, SHA `20BAF3E3E96136C3233511C829A7E9C87BA84EE9F6B257A58E2B06AF13F7C93A`.

### 9.1 Blind conductor result compared with Route194

The strongest blind G648 result is not a new project theorem. Route194 had already hostile-certified the same exact chain

`character completion -> exact induced-conductor decomposition -> primitive large sieve by conductor`, including

\[
\mu(rs)\tau_{rs}(\chi)=\mu(r)\psi(s)\tau_r(\psi),
\]

and the conclusion that every polynomial conductor drop is fixed-power small while only `r=Q N^{-o(1)}` remains critical. Therefore G648 is an **independent blind replication/PASS** of Route194 on the later Route249/268/285 packet, not a new deletion.

A point checked explicitly in G648 is that the induced-character unit masks do not invalidate the large-sieve ledger. For fixed squarefree `s`,

\[
1_{(h,s)=1}=\sum_{c\mid(h,s)}\mu(c),
\]

so the `h` polynomial is a divisor expansion over `c|s` with only `tau(s)=Q^{o(1)}` pieces. For prime variables, `p|s` with `p~P` can occur for only `O(log s/log P)` primes, hence only `Q^{o(1)}` exceptional coefficient cost. Thus the complementary cofactor is retained, not silently erased.

### 9.2 G632 / Route299 Bettin--Chandee source replay

The blind provisional used only the headline Bettin--Chandee theorem and therefore understated the legal grouped-semiprime attachment. G632 points to a stronger asymmetric estimate occurring at the end of the proof.

G648 independently located it in the primary source `bettin_chandee.tex`, equation label `unconditional` in the completion of the proof of Theorem `thm:boundTri`:

\[
\mathcal B\ll \|\alpha\|\|\beta\|\|\nu\|(AMN)^\varepsilon
\left(1+\frac{|\vartheta|A}{NM}\right)^{1/4}
\left(
A^{1/2}M^{1/2}N^{3/8}+A^{1/2}N^{7/8}
+A^{1/5}M^{3/5}N^{7/20}
+A^{7/20}M^{3/10}N^{13/20}
\right).
\]

For the M2 grouping

\[
A=H=Q^{2\beta-1},\qquad M=mP^2=Q^{2\beta+o(1)},\qquad N=Q/m=Q^{1+o(1)},
\]

and `theta~Q^2`, the conductor ratio is `1+Q^{o(1)}`. The coefficient norm product is `Q^{2 beta+o(1)}`. G648 independently obtains

\[
E_1=4\beta-1/8,\quad
E_2=3\beta+3/8,\quad
E_3=18\beta/5+3/20,\quad
E_4=33\beta/10+3/10.
\]

`E3` is the largest over the entire strict M2 strip. Therefore

\[
\boxed{g_{BC}=4\beta-E_3=2\beta/5-3/20}
\]

and the exact remaining full-H deficit is

\[
\boxed{D_{BC}=2\beta-1-g_{BC}=8\beta/5-17/20>0.}
\]

At `beta=4/7`, `gBC=11/140` and `DBC=9/140`; at `beta=7/12`, `gBC=1/12` and `DBC=1/12`. Equivalently the BC attachment recovers `H^kappa` with `11/20` at the lower endpoint and `1/2` at the upper endpoint.

Thus G648 gives an **independent source/interface PASS** for the central G632/Route299 grouped-semiprime Bettin--Chandee calculation. It does not close M2.

### 9.3 Relative hierarchy after unblinding

There are two different comparisons which must not be conflated:

1. As a direct pre-absolute reciprocal-fraction theorem relative to the trivial `Q^2 H^2` scale, the proof-level BC attachment is a real improvement and is stronger than the blind headline-BC branch.
2. The already-certified signed conductor decomposition is stronger at the M2 target scale: ordinary primitive-character large sieve reaches the **critical** `Q^2 H L^{O(1)}` power, whereas the BC estimate remains above `Q^2H` by `Q^{D_BC}`.

Hence the strongest maintained theorem-facing M2 obstruction remains the near-primitive signed Gauss/root-number cubic covariance. The missing gain there is logarithmic (or any fixed positive power, which is more than enough), not another full `H` fixed power.

G632/Route299 is nevertheless a valid transverse attachment in the original reciprocal-fraction variables and may be useful if a future theorem exploits the special physical `mu(d)` coefficient beyond generic BC.

## 10. Final checker update

The final checker now additionally verifies:

- all four proof-level BC exponents and `E3` dominance;
- the exact saving `2 beta/5-3/20` and residual `8 beta/5-17/20`;
- endpoint relative recoveries `11/20` and `1/2` of `H`;
- the high-conductor ratio `Q^{-3(1-rho)/2}`;
- finite Möbius inclusion-exclusion checks for the complementary unit mask.

The final run ends:

`G648 FINAL CHECK PASS`.

No Lean/lake was run. No push was performed. Final result/validation is recorded below in the terminal completion record.

## 11. Terminal completion record

Final `RESULT.md` was validated, frozen read-only, and rehashed unchanged.

Final SHA-256:

`48570C25D10B5333496562A3B46B055ABF9DC403449EE24CE8403D1361E576CD`

`RESULT.sha256` was written with that digest. Pre-freeze and post-freeze checks include:

- `checker.py`: `G648 FINAL CHECK PASS`;
- frozen blind provisional hash unchanged and still read-only;
- `git diff --check -- outputs/G648`: clean;
- task-owned text trailing-whitespace scan: clean after removing two metadata-line spaces from RESULT;
- suspicious-marker scan: clean;
- secret scan under `outputs/G648`: no findings;
- project write scope remained `outputs/G648/` only.

Durable completion and logical-session closure are performed after this trace entry.
