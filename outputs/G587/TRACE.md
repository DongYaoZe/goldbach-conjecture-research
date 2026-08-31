# G587 TRACE — hostile source audit of G581 Möbius-BV Type I and centering order

Date: 2026-08-31  
Durable child: `goldbach-g587-260831`  
Logical session: `s_4442f908510c4f6a60ff2bf8`

## 0. Protocol and scope

Task packet: `tasks/G587.md`.

Required scope was narrow:

- audit G581's literature-dependent root-minus-logs Möbius-BV Type-I deletion;
- inspect Murty--Vatwani and Siebert--Wolke primary sources directly;
- check modulus range, maximal endpoint norm, partial summation, coefficient and ratio-twist losses, and physical `u/g` restoration;
- independently audit the centering commutator;
- do not assume G586;
- no whole-H4 claim.

Only `outputs/G587` was written. No Lean/lake and no push were used.

## 1. Durable setup

Started new logical session `s_4442f908510c4f6a60ff2bf8` in Goal mode.

Bound:

`goldbach-g587-260831 session=s_4442f908510c4f6a60ff2bf8`.

The output directory was absent at task start.

## 2. Project inputs read

Main audit target:

- `outputs/G581/RESULT.md`, SHA-256  
  `53F559D89FAC9CB988AC73B114D5842632A6363FFE4A38B43F02E96914731229`
- `outputs/G581/TRACE.md`, SHA-256  
  `A2B379605F4D3D11063A3A3BDF77AC3F0F6B516275B2AB34C2FBBB1ED53B69BF`

Upstream geometry/centering:

- `outputs/G567/RESULT.md`, SHA-256  
  `BC59B4A21412000C7696251A7DA7852369EF588A53C647623D5AC639F806BF66`
- `outputs/G568/RESULT.md`, SHA-256  
  `F789BE7BB4DE02E5C17B65A472CED65550A43176A64A5507137BF12AEF48CB90`
- `outputs/G552/RESULT.md`, SHA-256  
  `405EA4596CE9363829EE95174C141D8B79CBE2BCA9D0FD152A8154D0553A5194`

Protocol/task:

- `00_RESEARCH_PROTOCOL.md` SHA-256  
  `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G587.md` SHA-256  
  `8D0198ADADD0B918A1A12CBE008213BE868A84B720C7608F82CE4E37F4BD04D4`

G586 was not read or assumed.

## 3. Murty--Vatwani primary audit

Located the author-hosted primary PDF:

`https://mast.queensu.ca/~murty/chowla.pdf`

and preserved it as

`outputs/G587/sources/murty_vatwani_chowla.pdf`.

SHA-256:

`8C24673584E4BF71975467B39B33B48806A1DCE410510A262D4B81D102E6257E`.

Primary printed p.115 was inspected directly. Proposition 3 states:

- for every `A>0`, there exists `B=B(A)>0`;
- modulus range `q <= x^(1/2)/(log x)^B`;
- maximum over `a mod q`;
- maximum over `y<=x`;
- inner sum of `mu(n)` in `n=a mod q`;
- total modulus sum `<< x/(log x)^A`.

The proposition explicitly says it is Corollary 1 of Siebert--Wolke [12].

## 4. Direct Siebert--Wolke primary audit

The task explicitly requested the underlying primary source, not only the Murty--Vatwani quotation.

Located Göttinger Digitalisierungszentrum volume METS:

`PPN266833020_0122`.

Parsed the METS record. Logical article `LOG_0053` is

*Über einige Analoga zum Bombierischen Primzahlsatz*,

H. Siebert and D. Wolke, Math. Z. 122 (1971), 327--341.

`LOG_0053` maps to physical pages `PHYS_0346` through `PHYS_0360`, printed pp.327--341.

Downloaded the complete 15-page primary scan to

`outputs/G587/sources/siebert_wolke/p327.jpg` through `p341.jpg`.

The source METS was preserved as

`outputs/G587/sources/siebert_wolke/volume122.mets.xml`,

SHA-256

`96F754BE985430C4315A76F9913CC0448371DCDE6FD29E209B7A226DF6870D1A`.

Direct visual inspection:

- printed p.327: Satz 1, general Bombieri-type theorem;
- printed p.328: after observing that Möbius satisfies Satz 1, the authors state **Korollar 1**.

Korollar 1 has exactly the form required by G581:

`sum_{k<=x^(1/2)/(ln x)^B} max_l max_{y<=x} |sum_{n<=y,n=l mod k} mu(n)| << x/(ln x)^A`.

Most important hostile-source checks:

1. the exponent is exactly `1/2` with a negative fixed log power;
2. `max_l` runs over all residue classes, not only reduced residues;
3. the endpoint maximum `max_{y<=x}` is part of the printed statement.

Thus the G581 quotation does not strengthen the source.

Primary scan hashes:

- p327 `BBAD1FC0C440FF778B9A8C44959871E865AE77896152558893C466EECF327E89`
- p328 `B814B2A9BF385A45635133BA9B719282D3214776DA958A103175E3C4F37F409E`
- p329 `98170D251CA3643030C88246E0B4DD236540A67FDF3C0130DEE3DD1D21179473`
- p330 `95094D9B03240301F9B617821639775B5E0724995D9879A9A982ADD24B68A7A4`
- p331 `D12ABA158129484DF5E0E6054A8C2D07B197CB6EB440F05FD99312B073EEB888`
- p332 `1C02FE3044F65758F3CEA4C3B46C31CFD6DBCD76E4DEB148607B281689678941`
- p333 `DCC86C236FAD2EF2B26553E1FAD6D27542C0AFD7B1490A8E246499F929B8D11B`
- p334 `A4E9602F188A93BAB2D559D580ED51ECCE863480E1C7A1DE3077D3B9263A9646`
- p335 `B1333746B8E2FCB61DBD2309E5C26FA6A4E78FD8CE476EB0D13BD8236BB17600`
- p336 `25D43952FB2B24AAF656949A86415174761BB09184289831877C27C76CED8537`
- p337 `23C8089771E1D532A1E71EA0ED763D9DEA162CC30FC2E181EDAFE3998C25885A`
- p338 `E2E4F56AE42FF462C461FD9E179A13ECB5463EC52EB528A06BF4416CABC4ABE2`
- p339 `6941611485594415E827C2AA53A99B712AFC175618189DF35F04DEB32DDE09F8`
- p340 `2034E45B13B30DE110A636C04F00888AF0AFC66C5FE1C678F9F53AAD45BE2EC3`
- p341 `05C816941EB16775F0E56A448D026723F11F5013DBA5BE68E1515A0E67615659`

## 5. Type-I derivation audit

For fixed physical `u`, put

`g=(Bu,C), a=Bu/g, c=C/g`.

Since `(a,c)=1`, if `d|(c-an)` then `(a,d)=1`, and the condition is exactly the single progression

`n = c * a^{-1} (mod d)`.

The residue need not be coprime to `d`; this is harmless because Siebert--Wolke Corollary 1 allows all residue classes.

For a smooth dyadic weight `F_d`, Abel summation bounds the progression sum by

`max_{z<=O(Y)} |M_{d,r}(z)| * (2 sup|F_d| + Var(F_d))`.

Thus fixed-polylog coefficient and variation losses multiply the primary BV norm by a fixed log power. To preserve requested `log^-A`, first ask the source for exponent `A+A0`, then choose its corresponding `B(A+A0)`.

This establishes G581's Type-I component lemma with the literal gate

`D <= Y^(1/2)/(log Y)^B`.

It does not justify replacing that by equality at the square root, or by a generic `Y^(1/2-o(1))` statement without quantifying the log gap.

It also does not make every divisor-bounded grouped coefficient legal: a generic divisor function is `N^o(1)` pointwise but need not be bounded by one fixed log power.

## 6. Ratio-twist / localizer audit

On the physical heavy cell,

`gM=C-Bun~C`, hence `M~c`, and

`aY/c = BuY/C ~ 1`.

For the n-dependent factor `M^(i tau)`,

`F'/F = -i tau a/M`,

so normalized derivatives obey

`Y^j |F^(j)| <<_j (1+|tau|)^j`.

The material range is `|tau|<=log^D N`, giving fixed-polylog loss.

For G567's ordinary density

`p_tau(M)=M^(i tau)(a_tau log M+b_tau)`,

its already-audited `a_tau,b_tau` bounds are polylogarithmic; the same normalized derivative statement follows.

The exact all-tau collapse also rescales the physical E-localizer as `W_E(E)->W_E(gE')`; fixed `g` does not change normalized dyadic smoothness.

No claim was made across `M=0`; the argument uses the inherited `M~c` physical support.

## 7. u/g restoration audit

The BV norm is positive and spends the inner `mu(n)` sign. After applying it per fixed `u`, G587 pays the physical `u` family absolutely.

This costs the natural factor `X` and no more.

`g=(Bu,C)` is deterministic for each `u`. There is no second independent `g` family; grouping by `g` is a one-count partition. The surviving `mu(g)g^(-i tau)` multiplier has absolute value one, but no cancellation from it is claimed after the BV norm.

On the assigned bulk,

`g<=Bu<<BX=N^o(1)`

while `Y` is macroscopic. Hence, for every fixed `B`, eventually

`g < Y^(1/2)/(log Y)^B`.

This observation is used in the centering sharpening.

## 8. Independent all-tau collapse check

Re-derived from the factor definition:

`P_q^tau(gM)=I_g(M) mu(g) g^(-i tau) P_1^tau(M)`.

Reason: squarefree Möbius support forces all primes of `g` into `E`; nonsquarefree `g` or `(M,g)>1` forces a forbidden prime into `k`; otherwise `E=gE'` gives a bijection.

`checker.py` independently tests:

- 23,644 complex-valued all-tau collapse cases;
- `P_1^0=Lambda` for `m<300`;
- 21,916 residue-legality divisor cases;
- coefficientwise noncommutation at `tau=0,g=1` for every `2<=a<50`.

Output:

`PASS: G587 finite algebra diagnostics`.

Finite checks are diagnostic only.

## 9. Centering commutator audit

From definitions and the collapse:

`R_{ga}^tau(gM)`

`= I_g mu(g)g^(-i tau) P_1^tau(M) - phi(ga)/(ga) p_tau(gM)`.

Subtract/add `I_g mu(g)g^(-i tau)p_tau(M)` to obtain

`R_{ga}^tau(gM)`

`= I_g mu(g)g^(-i tau) R_1^tau(M) + C_{g,a,tau}(M)`,

where

`C = I_g mu(g)g^(-i tau)p_tau(M) - phi(ga)/(ga)p_tau(gM)`.

At `tau=0,g=1`, `C=1-phi(a)/a`, so coefficientwise commutation is false.

This independently confirms G581.

## 10. New global commutator deletion

G587 then checked whether the nonzero coefficientwise commutator is actually a global obstruction on the physical outer sum.

Second term:

since `ga=Bu`, `gM=C-Bun`, it is exactly the original G567 physical density `Pi_{Bu,tau}(C-Bun)`, whose complete outer contribution G567 already deletes at arbitrary logarithmic strength.

First term:

for squarefree `g`, expand

`1_(M,g)=1 = sum_{d|g,d|M} mu(d)`.

For each fixed `u`, this is a sum of Möbius progressions with moduli `d|g`. Since `g` is inside the root-minus-logs range, enlarge the positive norm from `d|g` to all `d<=g` and apply the directly audited Siebert--Wolke Corollary 1 after smooth partial summation. The `p_tau(M)` and inherited weights have only polylog variation.

Thus the first term is `Y log^-A N` per `u`; paying `u` gives `XY log^-A N`.

Conclusion:

although physical-q and collapsed-q=1 centers do not commute coefficientwise, their complete physical H4 sums differ by arbitrary-log error on this macroscopic bulk.

This sharpening was derived without G586.

## 11. Strategic limit

At `tau=0`, the globally legal q=1 centered coefficient is

`R_1^0(M)=Lambda(M)-1`.

Hence the hard fixed-target reflected correlation remains. The smooth center is not the balanced obstruction.

No whole-H4 deletion is claimed.

## 12. Output inventory before freeze

Task-owned artifacts created:

- `RESULT.md`
- `TRACE.md`
- `checker.py`
- `sources/murty_vatwani_chowla.pdf`
- `sources/siebert_wolke/p327.jpg` ... `p341.jpg`
- `sources/siebert_wolke/volume122.mets.xml`

## 13. Final freeze / validation identity

Final `RESULT.md` was set read-only before completion.

SHA-256:

`8FB407B79C86A1485A40C07997211F47C495000177E61D0A91FE34BEF8CA0ED5`.

`RESULT.sha256` contains the same lowercase digest and `RESULT.md` filename.

Final UTF-8/structural checks passed; `checker.py` passed with 23,644 all-tau cases and 21,916 residue-legality cases. Task-local secret scan returned no findings. Scoped Git status showed only the new `outputs/G587/` tree for this child. No project file outside `outputs/G587` was written.

Canonical durable completion reference:

`file:outputs/G587/RESULT.md#sha256=8fb407b79c86a1485a40c07997211f47c495000177e61d0a91fe34bef8ca0ed5`.

`RESULT.md` is not modified after this hash.
