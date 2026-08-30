# G427 TRACE — Route119 ordinary-central Q^{-1/36} theorem attack

Date: 2026-08-30  
Durable child: `goldbach-g427-260830`  
Logical session: `s_6374e54aa3bf4a6fdcb3aebc`  
Session run: `r_8f71058cfa5a6225c0eaa52d`

## 0. Scope / write discipline

- Started a fresh Local Shell durable logical session in Goal mode.
- Bound `goldbach-g427-260830` to `s_6374e54aa3bf4a6fdcb3aebc` through the LWS CLI.
- All project writes are confined to `outputs/G427/`.
- No Lean/lake command was run.
- No push was performed.
- The fixed even Goldbach target remains fixed throughout.
- G427 is not designated as an independent duplicate, so the certified Route115/G239 starting normalization was read as required input.
- The final positive claim is marked for an independent hostile duplicate before parent promotion.

## 1. Task and protocol

Read first:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- `tasks/G427.md`, SHA-256 `F4421D5474674B3B4AE923F3E399826D14F5DA9CAB2F44D91827A90E84D2CED0`.

The task asks for an attack on the remaining Route119 corridor

`17/33 < S <= T < 9/17`, `T + 11S/12 >= 1`,

with a clean sufficient target of a `Q^{-1/36-eta}` improvement over Baker, or equivalently a `Q X^(8/9-eta)` average prime-reciprocal theorem in the near-balanced range.

## 2. Certified project normalization read

Read:

- `synthesis/PARENT_ROUTE_114_Baker_prime_prime_strip.md`;
- `synthesis/PARENT_ROUTE_115_Baker_Route106_boundary_sector_candidate.md`, SHA-256 `D13E22E31E046CE963234FBEAD95A025DD8E7E567FF91D5D86179D8950A85D3E`;
- `synthesis/PARENT_ROUTE_119_Baker_exterior_exact_gap.md`, SHA-256 `D20B7D6C0DFAFCBCBBEB285F734BD74C3C602E5F18084D1FAE110E4FDAF24A0B`;
- `outputs/G239/RESULT.md`, SHA-256 `10F23ADC40C46429A0DE571C928B5F0152C66BE7FBDC2D835C33F54D815E8495`;
- `outputs/G239/TRACE.md`, SHA-256 `05DB82C0403B24D365AC88410AA98CB2097625BE1DDFB8693214104070CFAC2D`.

The exact Route115 packet retained for G427 is:

`m1=g a`, `m2=g c`, `(a,c)=1`, `n=N/g`,

and after Poisson plus the small nonprimitive cancellation `s=(nh,a)`,

`q=p1*a/s`, `A=nh/s`, phase `e_q(A overline(c p2))`.

All `a,c,s,g` are subpower. The material frequency length is

`H=N^(T+S-1+o(1))`,

and its `H` applications cancel the Poisson `H^-1` prefactor. The zero mode is already separately controlled in Route115/G239.

## 3. Baker source reopened

Primary source:

Roger C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156 (2012), cached text `outputs/G206/sources/baker_2012.txt`, SHA-256 `A5A1B4B338A9645DC2B15BD02B1C9B914F7657FA737376D13BA3B0FB5FCBF8F6`.

Verified Theorem 2:

`sum_{q~Q} max_{(a,q)=1}|S_q(a;x)|`

`<< (Q^(11/10)x^(4/5) + Q x^(11/12)) Q^eps`

for `Q^(1/2)<=x<=2Q`.

Reopened the proof and isolated the exact second-term bottleneck:

- Heath--Brown decomposition yields Type I and Type II pieces.
- Baker Lemma 9 estimates Type II via fourth reciprocal energies.
- Baker Lemma 10 is the Fouvry--Shparlinski averaged Cayley-energy estimate.
- In the worst Type-II endpoint, lengths are `M~x^(1/3)`, `N~x^(2/3)`.
- The `N^4` contribution in `sum_{q~Q} J_N(q)` produces the binding `Q x^(11/12)` term.
- Baker's alternate Type-I case requiring `Q` much larger than `x` is absent in G427's near-balanced ratio.

This showed where an energy improvement would have to enter if no better prime theorem existed.

## 4. Fouvry--Shparlinski Section 2 reopened

Primary source:

E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150 (2011), cached text `outputs/G362/sources/fouvry_shparlinski_2011.txt`, SHA-256 `EE518550A217E35647E0A74E8B1DCC57ACA96C1B70573013E2D4626E420F9BF6`.

Checked:

- Lemma 2.2 pointwise reciprocal energy;
- Lemma 2.3 averaged reciprocal energy;
- Lemma 2.4 double reciprocal sum with one arbitrary coefficient and variable terminal cutoffs;
- Corollaries 2.5/2.6;
- Lemma 2.7.

Important guardrail: the superficially strong asymmetric branches of FS Lemma 2.4 do not directly control a general Vaughan Type-II block with arbitrary coefficients on both factors. This is why Baker/Irving use a different Hölder-energy mechanism for full Type II.

## 5. Irving source: the missed direct improvement

Primary source:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2 / Funct. Approx. Comment. Math. 51 (2014).

Local primary text SHA-256:

`2A11E879CE470B9119A0CD1A50CE0C65E758F7D09853D261287D2139C3D10100`.

Local PDF SHA-256:

`E33CE581863D13081BDE2F7DA03B3E798C237DCA9C553C7710B917C96F8EB810`.

### 5.1 Theorem 1.1

Irving states

`sum_{q~Q} max |S_q(a;x)|`

`<< (Q^(5/4)x^(5/8) + Q x^(9/10) + Q^(7/6)x^(13/18)) Q^eps`

for `Q^(2/3)<=x<=Q^(3/2)`.

Irving explicitly notes that this improves the preceding Fouvry--Shparlinski and Baker estimates in the near-balanced range.

With `Q=N^T`, `x=N^S`, the three exponents are

`I1=5T/4+5S/8`,
`I2=T+9S/10`,
`I3=7T/6+13S/18`.

Because Route119 has `T/S<297/289`,

`I1-I2=(10T-11S)/40<0`,
`I3-I2=(15T-16S)/90<0`.

Thus `I2` binds everywhere.

This immediately gives a new direct Route119 deletion line

`T+9S/10<1`.

Diagonal improvement:

`12/23 -> 10/19`, width `2/437`.

The line hits the old top `T=9/17` at `S=80/153`.

At the top diagonal, `I2=171/170`, so direct Irving leaves only a `Q^-1/90` gap, much smaller than the old Baker `Q^-1/36` gap.

### 5.2 Source proof details

Read Irving Lemma 2.3, Lemma 3.1, Lemma 3.2, Lemma 3.4 and proof §§4.1/4.3.

Important facts:

- Lemma 2.3 gives higher averaged reciprocal moments.
- Lemma 3.1 allows arbitrary bounded Type-II coefficients and is the source of Theorem 1.1's higher-moment improvement.
- Lemma 3.2 removes the maximum over numerator and gives a stronger fixed-numerator average for arbitrary bounded Type-II coefficient sequences.
- Lemma 3.4 retains the max-over-numerator Type-I bound.
- Irving explicitly says Vaughan coefficients bounded by divisor functions are absorbed in `Q^eps`.
- The product cutoff `lm~x` is removed by Fourier analysis for Type II.
- Prime powers contribute only `O(x^(1/2+eps))` before modulus restoration.
- Logarithmic prime weights are removed by partial summation.

These proof-level facts made a hybrid fixed-cofactor route possible.

## 6. Tempting but initially blocked Theorem 1.3

Irving Theorem 1.3 gives the substantially stronger fixed-numerator shape

`(1+a/(xQ))^(1/2) (Q^(1/2)x^(11/8)+Q^(7/6)x^(2/3))(aQ)^eps`.

A naive application fails because the Route115 phase is

`e_q(A overline(c p)) = e_q(A bar(c) bar(p))`,

and `bar(c) mod q` varies with `q`.

This was treated as a genuine hypothesis failure rather than silently identifying the numerator with a fixed integer.

## 7. Exact fixed-cofactor transfer discovered

For `(c,q)=(p,cq)=1`, checked the exact identity

`e_q(A overline(c p)) = e_(cq)(A overline(p)) * e_c(-A overline(q) overline(p))`.

Derivation uses

`bar(c)_q/q + bar(q)_c/c == 1/(cq) mod 1`.

This moves the main reciprocal phase to modulus `cq` with literal fixed numerator `A`. The remaining factor is only modulo the small fixed `c`.

`checker.py` verified this phase identity exactly on 33,120 finite coprime tuples.

## 8. Periodic factor separation

Fix `q mod c`. Then

`omega(p)=e_c(-A bar(q) bar(p))`

is a function on the finite unit group modulo `c`.

Expand it by multiplicative Fourier inversion:

`omega(r)=sum_chi hatomega(chi) chi(r)`.

With the normalized Fourier convention,

`sum |hatomega(chi)| <= sqrt(phi(c))`.

Because `c<=R=N^o(1)`, this costs no fixed power.

On a Vaughan Type-II factorization `p=lm`,

`chi(lm)=chi(l)chi(m)`,

so the twist splits between the two arbitrary Irving Lemma-3.2 coefficient sequences. It does not create a modulus-dependent inner coefficient.

Splitting `q mod c` costs at most another factor `c=N^o(1)`.

## 9. Why a wholesale twisted Theorem 1.3 is unnecessary

A character twist would spoil the literal `beta_m=1` condition of Irving's Type-I Lemma 3.4 if one tried to transform the whole prime sum before Vaughan decomposition.

The repair is to decompose first and treat the two types differently:

- **Type II:** apply the fixed-cofactor transfer, character expansion, and Irving Lemma 3.2 at modulus `C=cq` with fixed numerator `A`.
- **Type I:** leave the phase in its original modulus `q`; use Irving Lemma 3.4 with its maximum over the varying effective numerator `A bar(c)`.

Thus no unstated twisted Type-I theorem is needed.

## 10. Hybrid optimization

Irving Theorem-1.3 proof gives Type II

`(1+A/(XQ))^(1/2) [Q X U^(-1/2) + Q^(1/2) X^(11/8)] N^o(1)`

and Type I

`Q^(3/2) U N^o(1)`.

The transformed Type-II modulus is `cQ`, but `c=N^o(1)`, so the N-power ledger is unchanged.

Choose

`U=min(X^(1/3),Q^(-1/3)X^(2/3))`.

Since `S<=T`, the second branch applies at fixed-power level. The two resulting powers are

`Q^(1/2)X^(11/8)`

and

`Q^(7/6)X^(2/3)`.

Hence

`J1=T/2+11S/8`,
`J2=7T/6+2S/3`.

Since

`J1-J2=(17S-16T)/24`

and `T/S<297/289<17/16`, `J1` dominates throughout Route119.

At the hostile limiting corner:

`J1(9/17,9/17)=135/136`,
`J2(9/17,9/17)=33/34`.

Thus the full Route119 nonzero family is `N^(135/136+o(1))`.

## 11. Fixed target / conductor

For `A=(N/g)h/s` and material `h<=H=N^(T+S-1+o(1))`,

`A <= N^(T+S+o(1))`.

But `XQ=N^(S+T+o(1))`, so

`1+A/(XQ)=N^o(1)`.

No averaging in the Goldbach target occurs. The fixed target only determines the fixed numerator of each separately treated frequency packet.

## 12. Smooth weights / tensor audit

G239 had already hostile-certified fixed/polylog normalized variation for the Route115 smooth prime weights.

For the stronger fixed-numerator Type-II use, coefficient independence from the modulus is preserved by an elementary tensor separation on every normalized dyadic compact box:

`W(q/Q,p/X)=sum_j c_j U_j(q/Q)V_j(p/X)+O(N^-A)`

with total coefficient mass `N^o(1)` after fixed-order Fourier/Mellin truncation.

The `q`-only factor is harmless inside an L1 modulus sum. The `p`-only factor is handled by partial summation / the same product-cutoff Fourier device Irving uses.

Thus the hybrid does not hide a `q`-dependent Type-II coefficient.

## 13. Prime powers / exceptions / families

Irving's prime-power error after full q restoration is at most

`Q X^(1/2) N^o(1)`,

whose N-exponent is

`T+S/2 < 27/34 < 1`.

Restoring all small factors, q-residue classes mod c, character expansions, frequency signs, tensor pieces, and small gcd packets costs `N^o(1)`.

The frequency count cancels the Poisson prefactor exactly at fixed-power scale.

The G239 exceptional cases (`p1=p2`, giant prime dividing N, giant prime dividing h) remain unchanged and power-negligible/no-solution.

The zero mode remains the separately hostile-certified Route115 zero theorem; no reciprocal estimate is used for h=0.

## 14. Current literature audit

### Bourgain--Garaev

Independently inspected:

- `outputs/G423/sources/bourgain_garaev2012.txt`, SHA `5302551191855EEA7593FB82C912F8E7292AD464D388E4DC49A61C6716959ED3`;
- `outputs/G423/sources/bourgain_residue_rings2013.txt`, SHA `F6B8E7AE4B6253B77F2C00A46D6F4F21CDBA5F31AE4C27D93CD96BEEC3500270`.

The explicit general-modulus bilinear inverse-product theorem does not improve the Irving hybrid in this near-balanced q-average geometry. Prime-modulus multilinear results also do not cover the full composite modulus family.

### Wright

Inspected cached primary source `literature/wright_2604.25177_source`, SHA `DC6D5309D2A5CFC87E6F5FD02D1A39855683FB15E330928E46B39E053917A3E2`.

Theorem 2.1 has a fixed denominator factor R but the physical Route115 cofactors are subpower; its R gains are fixed-power inert here. It is not needed for the positive proof.

### Pascadi / Milićević--Qin--Wu / Blomer--Pascadi

Inspected:

- Pascadi current source text SHA `499AFFDDC118C99EBEA779A86EBF8EA09EC9996ED881D0898C183A48972BCF02`;
- Milićević--Qin--Wu source SHA `AD7973362AB19843836365FBDCCD4980B53696928F546480A62364775EED6A4C`;
- Blomer--Pascadi `main.tex` SHA `77E8455FE4CC18F7D58AA0DA9950023F093A8A300EF5538DA92682473E840400`.

These theorems concern bilinear forms of complete Kloosterman sums. They do not directly estimate the incomplete prime reciprocal kernel. Completion creates full dual coefficient arrays; at the hostile Vaughan endpoint the balanced dual scale reaches roughly `c^(2/3)`, outside Blomer--Pascadi's displayed balanced nontrivial upper range `c^(7/12-eps)` because other terms dominate. Pascadi's near-prime modulus case is also not his strongest anatomy.

A current web search on 2026-08-30 found no later direct varying-modulus prime-reciprocal theorem superseding the relevant Irving interface. The withdrawn Dong--Robles--Zeindler v1 input was excluded.

## 15. Exact checker

Created `outputs/G427/checker.py` and preserved output in `checker.txt`.

Current output:

```
phase identity checks: 33120
Route119 rational residual cells checked: 1594
Irving Theorem 1.1 middle term is binding throughout Route119: PASS
Direct Irving 1.1 extends Baker frontier to T + 9S/10 < 1: PASS
Fixed-cofactor hybrid Irving exponents J1,J2: PASS
Whole Route119 residual has J1 <= 135/136 and J2 < J1: PASS
Conductor/frequency exponent cancellation and prime-power ledger: PASS
```

## 16. Classification / next hostile target

G427's strongest reusable statement is the fixed-small-cofactor Irving lemma in RESULT.md, equation (41).

The project integration consequence is:

- Baker Route115 boundary `T+11S/12<1` is obsolete as the final ordinary-central frontier.
- Direct Irving Theorem 1.1 alone moves it to `T+9S/10<1`.
- The stronger fixed-cofactor hybrid removes the entire remaining Route119 corridor with `N^(-1/136+o(1))` worst margin.
- Route115 zero mode is already closed.

Because this is a new positive mechanism, the next action should be an **independent hostile duplicate** focused on:

1. the exact phase identity and CRT signs;
2. legality of the multiplicative-character expansion for every small c packet;
3. coefficient independence after smooth tensor separation;
4. using Lemma 3.2 only on Type II and Lemma 3.4 only on original Type I;
5. fixed-A conductor and h restoration;
6. all q-family/small-factor multiplicities.

Until such hostile review, this should be treated as a strong candidate project lemma rather than silently parent-promoted.

**Goldbach remains OPEN.**
