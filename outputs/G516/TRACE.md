# G516 TRACE — attack on the G493 M2 prime-divisor incidence

Date: 2026-08-31
Durable child: `goldbach-g516-260830`
Logical session: `s_6c7d77a7216925201528a836`
Run: `r_fb19612645147b65939aedc1`

## T00 — durable startup

Started a new Goal-mode logical session and bound

`goldbach-g516-260830 -> s_6c7d77a7216925201528a836`.

Read `00_RESEARCH_PROTOCOL.md` and `tasks/G516.md` first. G516 has no independent-duplicate or blind-provisional fence. No Lean/lake command was used. No push was performed.

## T01 — inherited certified coordinate

Read the exact G493/G475 source results and current parent maps rather than relying on summaries:

- `outputs/G493/RESULT.md` and `TRACE.md`;
- `outputs/G475/RESULT.md`;
- `synthesis/PARENT_ROUTE_218_M2_post_polylog_compression_obstruction_map.md`;
- `synthesis/PARENT_ROUTE_220_wave18_live_map.md`;
- `outputs/G494/RESULT.md` as a transverse centered-M2 comparison.

Inherited M2 scale:

`Q=N^(1/2)`, `P=N^(beta/2)`, `H=N^(beta-1/2)`, `L=Q/P=P/H`, `4/7<beta<7/12`.

Inherited G493 nonresonant target:

`p | Nr-kd(d+qr)`, `0<|r|,|k|<<L`, coefficient `mu(d)mu(d+qr)`, transformed weight `H * What(Hk/p)`.

Absolute divisor switching: `P Q H L^2 N^o(1)`.
Sufficient new bound: divide this by `H N^eta`.

## T02 — factor-pair/Liouville coordinate

Set `e=d+qr`, `m=de`. Proved pointwise

`mu(d)mu(e)=lambda(m)mu^2(d)mu^2(e)`.

The incidence is `km=Nr mod p`.
For fixed `(q,r,m)`, `d` solves `d^2+qrd-m=0`, hence at most one positive factor pair `(d,e)` is represented. This preserves exact family multiplicity.

Interpretation: two Möbius signs can be compressed to one Liouville sign only if the `r`-dependent near-square factor-pair selector is retained. Replacing that selector by arbitrary coefficients would throw away the hard binary arithmetic rather than solve it.

## T03 — fractional-linear graph benchmark

For fixed `(p,q,d)` and nonzero admissible cell,

`k = N r / (d(d+qr)) mod p`.

This is a nondegenerate fractional-linear map of `r mod p`; the determinant is nonzero because a nonzero incidence forces `p` to be coprime to `N d r(d+qr)`.

Standard completion of two interval indicators against complete rational exponential sums gives the benchmark `L^2/p + O(sqrt(p) log^2 p)`.

Exponent ledger in `P` scale:

`theta=log_P H=2-1/beta`, `ell=log_P L=1/beta-1`, `theta+ell=1`.
On M2, `1/4<theta<2/7` and `5/7<ell<3/4`.
Thus `L^2/P=P^(2ell-1)` has exponent in `(3/7,1/2)`, whereas generic complete error is `P^(1/2+o(1))`.

Conclusion: generic incidence geometry does not even give a uniform asymptotic inside the strip; and its density term is exactly the unsigned G493 scale. The missing factor `H` must come from sign/structure.

## T04 — additive detection is exact Fourier reversal

For unit `D mod p`, additive orthogonality yields

`sum_k v(k) 1_{kD=Nr(p)} = (1/p) sum_a e_p(-aNr) sum_k v(k)e_p(aDk)`.

For `v(k)=H What(Hk/p)`, Poisson in `k` gives

`sum_k What(Hk/p)e_p(aDk) = (p/H) sum_n W((np-aD)/H)`

(up to Fourier sign convention). Reindexing `h=np-aD` reconstructs the G475 physical packet `sum_h W(h/H)e_p(-Nhr/D)`.

A finite DFT checker was prepared to verify the exact periodic analogue independently of asymptotic truncation.

Conclusion: additive expansion of `1_{p|F}` cannot be counted as a second independent transform gain after G493; it undoes the transform.

## T05 — multiplicative character coordinate and p-family bookkeeping

On the nonzero unit sector,

`1_{kD=Nr(p)}=(1/(p-1)) sum_chi chi(kD/(Nr))`.

This is exact, but unlike divisor switching it sums over every physical prime `p~P`. G493's bound instead fixes nonzero `F` and uses that only `N^o(1)` primes `p~P` divide it. Therefore a saving derived after full character expansion cannot simply be multiplied by the divisor-switching compression. They are alternative coordinate organizations of the same p-family.

This was an important correction to an initially tempting but invalid ledger that tried to stack a short-character gain on top of the already-compressed p count.

## T06 — optimistic Burgess guardrail

Define

`K_p(chi)=H sum_k What(Hk/p) chi(k)`.

For nonprincipal primitive `chi`, Gauss/Fourier duality makes this `sqrt(p)` times a length-`H` character sum. Burgess parameter `s` yields exponent

`E_s = 1/2 + theta(1-1/s) + (s+1)/(4s^2)`

in `P` scale.

Even granting the optimistic target `K_p(chi) <= P/H=P^(1-theta)` before paying the restored p-family cost, the exponent difference is

`Delta_s(theta)= -1/2+2theta-theta/s+(s+1)/(4s^2)`

and exactly

`Delta_s(theta)=1/(4s^2)+(theta-1/4)(2-1/s)>0`

for `theta>1/4` and every finite `s>=1`.

So ordinary one-dimensional Burgess is not enough. This does not rule out a genuinely joint character/Möbius theorem.

## T07 — literature audit

Fresh/current sources checked in addition to the project caches:

- Klurman--Mangerel--Teravainen, *Multiplicative functions in short arithmetic progressions*, Proc. LMS 127 (2023). Their prime-modulus Möbius sign consequences naturally require physical length at least about `q^(2+epsilon)` for uniform reduced classes. G516 has `Q=P^(1/beta)` with `1/beta<7/4<2`, and the coefficient is binary plus incidence.
- Kaisa Matomaki and Joni Teravainen, *Linnik's problem for multiplicative functions*, arXiv:2605.27833 (2026): single multiplicative-function sign existence/distribution at `q^(2+o(1))`, not the binary weighted incidence.
- Joni Teravainen, 2026 quantitative polynomial-pattern Möbius work (Mathematika): logarithmic-type quantitative orthogonality for fixed polynomial systems, not a fixed-power `H` gain with growing `q,k` and a varying prime divisor selector.
- Banks--Shparlinski, *Multiple sums with the Möbius function*, QJM 77 (2026), 109--127: nontrivial multivariable results, with binary analogues explicitly remaining out of reach.
- Blomer--Pascadi, arXiv:2607.24311 (2026): strong bilinear Kloosterman theorem, but it attaches after a completion interface which here reverses to G475/G463 and reconstructs the nonseparable Möbius Fourier array.

No positive theorem attachment with the required fixed `H N^eta` gain was found.

## T08 — classification

Proved here:

1. exact Liouville/factor-pair compression;
2. exact fractional-linear graph formulation;
3. generic Weil graph benchmark and exponent comparison;
4. additive Fourier reversal identity;
5. exact warning that full character orthogonality re-expands the p-family compressed by divisor switching;
6. exact Burgess exponent no-go for the optimistic standalone full-H target.

Open:

- any joint theorem exploiting sparse prime divisors and the signed factor-pair coefficient simultaneously;
- the G493 `H N^eta` energy gain;
- primitive M2/H5 deletion;
- Goldbach.

## T09 — intended output/freeze checklist

G516 will leave exactly:

- `outputs/G516/RESULT.md`
- `outputs/G516/TRACE.md`
- `outputs/G516/RESULT.sha256`
- `outputs/G516/g516_checker.py`

The checker verifies the algebraic identities and exponent inequalities. Freeze/completion metadata are appended to TRACE after RESULT is frozen; RESULT is not modified afterward.

## T10 — audited local source hashes

- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G516.md`: `30034F3BCD81572688722D22C129A417FCEFF30D98F2A042EB670AF93E0BD562`
- `outputs/G493/RESULT.md`: `190070563F96A7A44C7508088FE54B576E0339BFDAE746D64EC697E37AEEFA20`
- `outputs/G493/TRACE.md`: `E3A68DECB760D42152112703C3E78C6CBE381B463EC562ECDC7C60B558A9EFAC`
- `outputs/G475/RESULT.md`: `69A75BCB5F68DCB2D60341E48F0996422F7E606283CF97341D5AEFE8FAABEF62`
- `synthesis/PARENT_ROUTE_218_M2_post_polylog_compression_obstruction_map.md`: `2D7124E02209CF6EF2AF2FE83D549B0EFA7401F293310083C1A2066FCF942096`
- `synthesis/PARENT_ROUTE_220_wave18_live_map.md`: `ED113E081716B1F7A9725CDC702C779FD4BEE79837868144C10F5CD9716E514B`
- `outputs/G494/RESULT.md`: `8896D604417D1A8F543FE83EDCBF88451E7CD25A50F98BEAC765B3F80A207317`
- `outputs/G516/g516_checker.py` pre-freeze checker hash: `31D955A95F02C90B5A8A84DACBACC6D48AF3037920084577BE946ED11253E7C8`

Fresh web/source checks used only for literature-interface verification were recorded by bibliographic identifier in RESULT/T07; none is imported as a positive G516 theorem.

## T11 — freeze metadata

Frozen `RESULT.md` read-only.

SHA-256:

`CE944884070BA63EA88E339DC58AB37466D4286EEC625DC6B195DA2AE51A0CFF`

`RESULT.sha256` contains the same digest. RESULT is not modified after this point.

## T12 — durable completion reconciliation after Route221 closeout

The first `child-complete` attempt using this run's frozen RESULT hash was rejected because the durable G516 task had already been terminally completed during this session by the parent project-closeout process with a different completion reference.

Read-only registry inspection showed:

- parent task: `goldbach-main-260828`;
- durable status: `completed`;
- existing completion reference:
  `deferred-future-research:file:synthesis/PARENT_ROUTE_221_project_closeout.md#sha256=9feb87d503c62c500db5146015694fea6337332ffcf47fab7ef99193fe331a3a`;
- Route221 local SHA-256 independently rechecked as `9FEB87D503C62C500DB5146015694FEA6337332FFCF47FAB7EF99193FE331A3A`.

Route221 explicitly lists G516 among packets **not delivered at Route221 freeze** and classifies them as **DEFERRED FUTURE RESEARCH**, not as proof obligations of the closed notebook. This G516 run continued after that closeout and produced a supplementary research result under the still-valid output scope.

Therefore the historical durable completion reference is not overwritten. The supplementary frozen RESULT remains:

`CE944884070BA63EA88E339DC58AB37466D4286EEC625DC6B195DA2AE51A0CFF`.

An idempotent `child-complete` replay with the already-stored Route221 completion reference is used only to reconcile/verify terminal durable state; it does not claim that Route221 contains this supplementary RESULT.

Idempotent durable reconciliation succeeded: `durable_task_status=completed`, `legacy_task_state=COMPLETED`, protocol revision 1, generation 0, retaining the Route221 deferred-future-research completion reference.
