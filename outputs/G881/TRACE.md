# G881 TRACE

Date: 2026-09-01  
Durable task label: `goldbach-g881-260901`  
Durable logical session: `s_7ae35944456ea16378a29cbe`

## T00 — task/protocol gate

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G881.md` before writing any G881 artifact.  Hard constraints retained: fixed adversarial even `N`; no target averaging; no Lean/lake; no push; write only under `outputs/G881`; preserve sign chronology; self-contained RESULT; diagnostics finite only; freeze/hash/scope/secret-scan at closeout.

The task asks for a theorem on the matched exceptional finite short-`v` branch, targeting arbitrary-log deletion on a nontrivial short range.

## T01 — dependency gate and dispatch chronology

Rechecked SHA-256/read-only state of relevant predecessors.

Frozen/hash-valid/read-only at gate:

- G608 `9a94e3a1c912ffe48dd1a62e01a3dc938d3ddee6ec6b5d9ee45611ead69eae0a`
- G661 `f82c49e3fe55e15ce3ab6bb332e4997102592e65e63a5f470787ba448822e216`
- G677 `a344f8271477abfb95e24c90709f5a4f8665db312e4592f2ad017f2057cda871`
- G705 `336de54b4d7e5fa60b36a7977096a34e2740c675100290698f8e9fbd1a1149a0`
- G709 `7086b9e2bc5c38fb68b00c8d40ae2f58b770992286651f97e664b2c2989465f6`
- G733 `67005348cdbfec684419e2852448a1071288b439deafac23eb6d52d1c80ba1a6`
- G755 `19a64f8a4b280e4c168f80b3e8eec3574c65cbf27ecbc9f989133d2c4bcd338e`
- G783 `0a0718de2f05077ff85e43e54620b6cf780ed633c83172ccf01b74ebdb4407f8`
- G832 `bd3ff57002e324ba5996bb39f5dbd2d2d78475cc158e1f1be5a8f4469662feb6`
- G784 `47fb100e9492a5f1c9d1354a4916a3477d1771fda474fb5d744a42ab1aff8b4e`

Special task-packet chronology:

- G824 was unfinished at dispatch but had become frozen/hash-valid by the resumed G881 dependency gate: `728d4ac9eed486b5eaafb108ea69fe9577a28405186248b08361e3f6df35e045`. It was not needed or used.
- G830 remained unfinished at the gate: no `RESULT.sha256`, `RESULT.md` not read-only. It was not used positively.

No unfinished sibling is used below.

## T02 — exact short exceptional object

Read G661 Section 6 and G709 Section 6 directly.

Key inherited rules:

1. short physical `v` is a finite Dirichlet polynomial, hence no third `v` pole;
2. after a legal first projector exceptional residue the matched same-character functional is G661 (661.25);
3. global synchronization supplies one primitive `chi_*` and exact condition `r_h^* in {1,2}`;
4. exact signs satisfy `mu(hv)mu(g_h)=mu(v)mu(t_h)`;
5. fixed-product compression `z=hvn=un` is legal but removes visibility of the useful row length `X/h`.

Decision: prove the new estimate before z-compression, with every physical selector zero-extended literally.

## T03 — primary-source scalar audit

The geometric theorem needs only a fixed-polylog bound for the already isolated exceptional projector scalar.

### Tao--Teräväinen

Directly read cached primary `outputs/G784/sources/tt_sieve.tex`, SHA-256

`C5D099FA00638E27E4AD3AD6702EE328322E36E5BE392539953BD447E99B2D93`.

The printed local Siegel passage states `L'/L=1/(s-beta)+O(log q)`, `L(s)>>|s-beta|` near the zero, and then takes the limit to obtain `1/L'(beta,chi_Siegel)<<1`.

Current arXiv metadata rechecked online on 2026-09-01: arXiv `2107.02158`, *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*, is v4, last revised 2023-11-09, with JEMS DOI linked.  No later arXiv version was displayed.

### Benli--Goel--Twiss--Zaman

Directly read cached primary `outputs/G784/sources/benli_src/main-arxiv-v3.tex`, SHA-256

`01059A1A6BAADF97F740F2DFDF5651B4ADD5A796F35C38AC7484EBDAD4B4012F`.

Read the primitive-character Phragmen--Lindelof lemma itself.  It supplies the upper bound used by G784's Cauchy argument, giving `|L'(beta_*-2 i tau,chi_*)|<=L^{O(1)}` on fixed-polylog material `tau`.

Current arXiv metadata rechecked online on 2026-09-01: arXiv `2410.06082` is v3, last revised 2026-01-08. No later revision/withdrawal was displayed.

No Deuring--Heilbronn contour shift is used in the new G881 tail lemma itself.

## T04 — first candidate: reuse G677 few-row criterion

Initial idea was to combine G677's bound

`sum_n |P_1^(tau)(c-an)| << L {Y tau(a)(1+log c)+sqrt(c)}`

with the fact that short `v` makes `h` large.

This was improved before freezing G881.  G661 (661.25) shows that the matched exceptional object after the first projector residue no longer contains `P_1^(tau)`; it contains the pole density `M^(beta_*-i tau-1)`.  Thus the `tau(a)` divisor tax is not part of the actual matched residue theorem target.

The stronger post-residue argument below replaces this provisional route.

## T05 — per-row absolute bound

On the exact matched short residue:

- `M=c_h-a_hvn` is a positive integer;
- `0<beta_*<1`, so `M^(beta_*-1)<=1`;
- Möbius/character/root-number factors have modulus <=1;
- gcd mask is 0/1;
- normalized smooth/tensor/one-count and bounded material-frequency restoration costs only `L^{C_0}` for fixed `C_0`;
- physical `n` interval has `O(Y)` integers.

After first isolating the target family to be deleted and only then taking absolute values, one `(h,v)` row costs `O(Y L^{C_0})`.

No sign is used after this positivity step.

## T06 — row-length insight

On a representative outer dyadic support `X<=hv<=2X`, fixed `h` leaves at most `X/h+1` integer `v` values.  A populated row has `h<=2X`, hence `X/h+1<=3X/h`.

Therefore large `h` rows restore with reciprocal weight:

`deep mass << X Y L^{C_0} sum_{h|rad C,h>=H} 1/h`.

This is the new mechanism absent from `V_* tau(rad C)`.

## T07 — reciprocal divisor tail proof

Set `L=log N`, `ell=log L`, `theta=1/ell`, and

`T_C(H)=sum_{h|rad C,h>=H}1/h`.

Rankin:

`T_C(H) <= H^{-theta} prod_{p|C}(1+p^{-1+theta})`.

Bound the Euler product without PNT/Mertens.

Small primes `p<=L^2`:

`p^theta<=e^2`, so their logarithmic product cost is at most `e^2 sum_{n<=L^2}1/n <= e^2(1+2ell)`.

Large primes `p>L^2`:

for `ell>=2`, `theta<=1/2`, so `p^{-1+theta}<1/L`.  Since `C<=N`, the number of such prime divisors is <=`L/(2ell)`.  Their total logarithmic cost is <=`1/(2ell)`.

Hence product `<=L^20` for all sufficiently large N, with a deliberately coarse absolute exponent.

Thus

`T_C(H)<=H^{-1/ell}L^20`.

## T08 — choose the deep-short threshold

Take

`H_A=exp(D_A ell^2)`.

Then

`H_A^{-1/ell}=L^{-D_A}`.

Choosing `D_A>A+C_0+21` gives total deep-row contribution `O_A(XY L^{-A})`.

Because `u>=X`, the physical range

`v<=X/H_A`

lies inside `h>=H_A`.  This yields the announced deep-short theorem.

The range is genuinely growing on cells with `X/H_A -> infinity`; no claim is made that every cell satisfies this.

## T09 — primitive-g support compatibility

Read/used only frozen G755/G783/G832 support statements.

- nonsquarefree `d=(B,C)` cell: exact zero;
- conductor part of primitive `e`: forced by `z`;
- doubled eligible target primes: forced into `e`;
- only singleton nonconductor primes remain optional;
- impossible cubefree/deep-shared states already zero.

G881 sums over the larger superset `h|rad C`, so all these reductions only decrease the absolute tail.  No Walsh contraction is asserted or used.

## T10 — survivor

After the new deletion, the matched short survivor has

`h<H_A`, hence on `u>=X`, `v>X/H_A`, while still lying below whatever separate long-`v` corridor applies.

No theorem currently supplied to G881 controls this whole middle/upper finite packet.  The singleton primitive-g localizer cube also remains without uniform Walsh contraction.

H4 and Goldbach remain open.

## T11 — diagnostic plan

Create `check_g881.py` to verify finite instances of:

- Rankin tail inequality;
- exact dyadic `v` row-count inequality;
- deep-short implication from `v<=X/H` to `h>=H`;
- `M^(beta-1)<=1` for representative values.

Finite tests are sanity checks, not proof of the asymptotic theorem.

## T12 — closeout checklist

Pending after file write:

1. run diagnostic;
2. inspect RESULT/TRACE for forbidden overclaims;
3. scope check: only `outputs/G881` written;
4. secret scan;
5. SHA-256 RESULT;
6. write `RESULT.sha256`;
7. freeze `RESULT.md` read-only;
8. re-hash and verify;
9. finish Goal plan and durable session.

## T13 — diagnostic and pre-freeze audit

`python outputs/G881/check_g881.py` returned `G881 CHECK PASS` with:

- Rankin: 38,336;
- row count: 62,248;
- deep implication: 592,396;
- density: 2,495;
- split pointwise: 4,465.

Pre-freeze secret scan over every file in `outputs/G881` found no API-key/private-key/password patterns.

Overclaim scan confirmed the RESULT explicitly states the whole matched short branch is open and H4/Goldbach remain open.

Current G830 gate was rechecked immediately before freeze: `RESULT.md` still writable and no `RESULT.sha256`; it remains unused.

Scope validation: all G881-created artifacts are confined to `outputs/G881`; no shared synthesis, task, source, or repo file was modified.

Next: hash/freeze RESULT and verify immutable hash.

## T14 — RESULT freeze

Final `RESULT.md` SHA-256:

`63cf7afee5b55a5f0001124d78e9bd8469a4a5814518d6cb685357077d9b9002`

Wrote `RESULT.sha256` in project convention and set `RESULT.md` read-only.  A final independent re-hash/read-only/secret/scope check follows before durable completion.

## T15 — final acceptance verification

Final independent closeout returned:

- `HASH_MATCH=True`;
- actual SHA-256 `63cf7afee5b55a5f0001124d78e9bd8469a4a5814518d6cb685357077d9b9002`;
- `RESULT.md` read-only `True`;
- `SECRET_SCAN_PASS`;
- `SCOPE_PASS outputs/G881 only`.

Required artifacts present: `RESULT.md`, `RESULT.sha256`, `TRACE.md`, `check_g881.py`.

Mathematical final status: proved arbitrary-log deletion of the deep matched-short collar `v <= X exp(-D_A(log log N)^2)`; middle/upper finite short packet remains open; H4 and binary Goldbach remain open.

All acceptance gates are satisfied; durable logical session may be marked complete.
