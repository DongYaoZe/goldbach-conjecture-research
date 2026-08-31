# G600 TRACE — prime-preserving short reciprocal completion audit

Date: 2026-08-31  
Durable child: `goldbach-g600-260831`  
Logical session: `s_b7cf3c79c1b76dda4e87c00c`

## 0. Task / protocol / durable setup

Read:

- `tasks/G600.md`;
- `00_RESEARCH_PROTOCOL.md`.

G600 has no blindness fence. Its exact target is the interface left open by G580: on the Route249 common-frequency M2 packet, with squarefree reduced modulus `d~Q`, preserve one prime factor of physical length `P` and seek a legal completion/dispersion that creates effective complementary length `d/P` without replacing the prime projector by an arbitrary full Fourier spectrum. If successful, attach current Blomer--Pascadi/Pascadi bounds and restore the exact `j,g,t,c` families; otherwise prove a sharp no-go for natural completion schemes and state the weakest missing theorem.

A fresh durable logical session was started and Goal plan created. The exact persisted child id was found/bound successfully:

`goldbach-g600-260831`.

Hard constraints obeyed:

- fixed adversarial even target `N`;
- only project writes under `outputs/G600`;
- no Lean/lake;
- no push;
- preserve physical Möbius/projector signs and one-count structure;
- exact finite checks used only diagnostically.

## 1. Input provenance

Local project/source hashes used by G600:

- `tasks/G600.md`  
  `29bad4b2b08120937262fc091eb39e47551ba86902e309e61d0b727106362251`
- `00_RESEARCH_PROTOCOL.md`  
  `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`
- `outputs/G580/RESULT.md`  
  `4761e3d790ed46a29bf830daa9e9836c3939d384458e86516a39fe7b5b940505`
- `outputs/G580/TRACE.md`  
  `d4f9618d833613c332aa8a76735541b75b71669a4e4c0e8e6d7dcbcc2c90a303`
- `outputs/G566/RESULT.md`  
  `96a92668e57437ada21224912e88eb0881f137922185a5b3412a485e15029129`
- `outputs/G571/RESULT.md`  
  `b559886fcb9b9b5b479f0961633e08ca2e9b5ab56bdc440225fb666b1ad69624`
- `synthesis/PARENT_ROUTE_249_hostile_certified_repaired_M2_common_frequency_small_quotients.md`  
  `11564b68aa26e732550cb61da477218d66d9da610653be02f657848afc59e099`
- Blomer--Pascadi primary TeX `outputs/G580/sources/bp/main.tex`  
  `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`
- Pascadi primary text `outputs/G580/sources/pascadi_2511.08445.txt`  
  `499affddc118c99ebea779a86ebf8ea09ec9996ed881d0898c183a48972bcf02`
- cached Qixiang Shen 2026 source from the neighboring literature audit `outputs/G423/sources/shen2026.txt`  
  `4c19590710943453b2c6404fdd084cc2666f935f53f7128b801bfd71aefa179b`

A current web literature check was also made on 2026-08-31. In particular:

- Blomer--Pascadi, arXiv:2607.24311, current July 27 2026 version;
- Qixiang Shen, *A problem of D. H. Lehmer in short intervals. I*, arXiv:2607.07710;
- Dong--Robles--Zeindler, arXiv:2601.00292;
- other recent incomplete/bilinear Kloosterman search results.

No web source is used as a substitute for the locally inspected Blomer--Pascadi/Pascadi primary theorem in the positive exponent calculation. Shen's prime-variable Bourgain citation is recorded as a lead only, not promoted to a G600 certified positive theorem because the original Bourgain Theorem A.9 was not directly recovered in the local source set. An attempted direct publisher PDF fetch returned HTTP 403 and created no source file.

## 2. Inherited exact M2 scales

Route249/G566/G571 gives

`Q=N^(1/2)`, `H=N^(beta-1/2)`, `P=N^(beta/2)`, `4/7<beta<7/12`,

so

`P^2=QH=N^beta`, `J=Q/H=N^(1-beta)`, and `JP^2=N=Q^2`.

For a small projector quotient `m`:

`d~Q/m`, `k~Q/(mH)`, `j=mk~J`, and

`d | N-j p1 p2`.

On primitive squarefree support `q=dm` and exactly `m=(q,j)`. Hence the primitive physical face is `m=1`, the gcd-one stratum. This is why a completion theorem must already work there.

G571's full repair was retained rather than G566's incomplete descendant shorthand. After exact numerator and h-coprimality descent:

`q=amtcr`, `j=amk`, `ar | N-jp1p2`.

With `qtilde=q/(tc)=amr`,

`(qtilde,j)=am`, `a=(qtilde,N)`, and `m=(qtilde,j)/(qtilde,N)`.

The signed coefficient is `mu(t)mu(qtilde)/phi(m)`, and Poisson amplitude is `H/(tc)`. The `t,c` layers restore harmonically/logarithmically, but cannot be omitted.

## 3. Recheck of the formal Blomer--Pascadi power room

The squarefree fourth-moment theorem was re-read directly in the cached primary TeX. It bounds interval-supported bilinear forms

`sum alpha_m beta_n S(a m,n;c)`

by

`||alpha|| ||beta|| c^(1+o(1)) F(M,N,c,c2)^(1/4)`.

For squarefree `c=d`, `c2=1`. Insert the hypothetical G580 geometry

`M=P=d^beta`, `N=d/P=d^(1-beta)`, `MN=d`.

Direct source-formula substitution yields exponents in `F`:

- squarefree/square-full term: `-(1-beta)`;
- first F0 term: `-(1-beta)/4`;
- second F0 term: `-1/4+beta/8=-(2-beta)/8`.

The first F0 term dominates. The outer fourth root yields the relative saving

`d^(-(1-beta)/16+o(1))`.

Endpoints:

- beta=4/7 -> `3/112`;
- beta=7/12 -> `5/192`.

`check_g600.py` independently verifies these rational exponents and ordering. Conclusion: downstream BP strength is genuinely adequate if the legal Cartesian geometry can be manufactured.

## 4. Exact additive completion — first key calculation

For fixed squarefree `d` and unit `C`, set

`S_d(C)=sum_{p1,p2~P} a_p1 b_p2 e_d(C /(p1 p2))`.

Extend `b` by zero mod d and define

`bhat(h)=sum_x b(x)e_d(-h x)`.

Fourier inversion and the source convention

`S(u,v;d)=sum_{x unit mod d} e_d(u x+v/x)`

give exactly

`S_d(C)=(1/d) sum_{h mod d} bhat(h) sum_{p~P} a_p S(h,C/p;d)`.

This is a legitimate full completion. It does not have a short h-range.

## 5. Rank no-go for a universal short additive completion

Let R be the number of physical primes in the dyadic P interval. Since P<d, their residue classes are distinct, and the prime-supported coefficient space has dimension R~P/log P.

A fixed set of H*=d/P additive Fourier modes defines a linear map into a space of dimension at most H*. But

`R/H* ~ P^2/(d log P) = d^(2beta-1)/log P`.

Across the strip, `2beta-1` runs from `1/7` to `1/6`, so R>H* by a fixed power for large d. Therefore the short Fourier coordinates have a nontrivial kernel on the prime-support coefficient space.

This refutes every **coefficient-uniform exact linear** completion that simply keeps O(d/P) scalar additive modes. It does not refute a prime-specific arithmetic theorem.

## 6. Parseval no-go for the actual prime projector

For unweighted prime indicator b, Parseval gives

`sum_h |bhat(h)|^2=dR`.

For any frequency set E with `|E|<=d/P`, pointwise `|bhat(h)|<=R` gives

`sum_{h in E}|bhat(h)|^2 <= (d/P)R^2`.

Therefore the energy proportion in any d/P modes is at most

`R/P ~ 1/log P`.

The same argument with Lambda weights uses

`sum Lambda(p)^2 ~ P log P`, `sum Lambda(p)~P`,

and gives the same O(1/log P) proportion.

This was important: the obstruction survives after dropping arbitrary prime-by-prime coefficients. The prime projector itself is not Fourier-short. Any successful theorem must control the long Fourier tail jointly with the remaining reciprocal/Kloosterman structure.

## 7. Kloosterman orientation obstruction

The exact completed kernel is `S(h,C bar p;d)`. BP needs two independent interval coordinates in `S(a m,n;d)`.

Kloosterman scaling preserves the product of the two arguments. In particular, forcing one coordinate to become the physical prime p forces the other to contain `bar p^2`. Thus the two arguments become jointly dependent rather than Cartesian.

Equivalently, the invariant product in the completed kernel is `C h bar p`; replacing one factor `bar p` by p necessarily contributes `bar p^2` elsewhere.

Therefore even a hypothetical short h-range would not by itself produce a `P x d/P` BP box with the preserved physical prime variable.

## 8. Inverse-prime block decomposition loses too much

Grant a short h-interval of length d/P and partition the inverse-prime ambient residue range into B=d/P intervals of length P. BP can then be applied to each interval-supported sparse coefficient block.

But block restoration gives

`sum_I ||a_I||_2 <= sqrt(B)||a||_2`,

hence cost `d^((1-beta)/2)`. BP only saves `d^(-(1-beta)/16)`. Net loss is

`d^(7(1-beta)/16)`.

At the strip endpoints this loss exponent is `3/16` and `35/192`.

If h is also full and chopped into d/P-length blocks, there are P h-blocks and d/P inverse-prime blocks; naive two-dimensional Cauchy costs sqrt(d). This decisively kills the BP saving.

This does not rule out a future theorem with cross-block orthogonality. It does rule out ordinary blockwise triangle/Cauchy restoration.

## 9. Other failed natural interfaces

1. **Ambient inverse-prime interval length d.** Putting the sparse inverse-prime coefficient into an interval of ambient length d makes the BP squarefree F term at least `d^(1-beta)>1`; no saving.
2. **Smooth Poisson then multiply by prime projector.** Smooth Fourier shortness is destroyed by convolution with the full Fourier transform of Lambda/prime indicator.
3. **Vaughan/Heath--Brown after smoothing.** This may create smooth Type-I/II factors, but then one has abandoned the literal preserved prime variable; it is a different multilinear problem.
4. **Multiplicative characters.** Prime support is preserved, but the full conductor family restores the G518/G566 conductor-square criticality; no d/P additive dual arises.
5. **Reciprocity to the prime modulus.** This makes the modulus vary with p and leaves the fixed squarefree-d BP theorem interface.

## 10. Current literature lead: Bourgain prime-variable reciprocal sum

The 2026 Shen preprint `A problem of D. H. Lehmer in short intervals. I` explicitly restates Bourgain 2005 Theorem A.9: for prime modulus r and prime length X>r^(1/2+eta), the reciprocal-prime exponential sum has a power saving.

This matters because M2 has P=d^beta with beta>4/7>1/2. It demonstrates that prime arithmetic can indeed create cancellation in precisely the regime where a formal short Fourier truncation is impossible.

But it is not a literal solution of G600:

- Route249 reduced d is arbitrary squarefree;
- CRT complementary phases remain prime-dependent;
- no arbitrary squarefree weighted theorem with the exact Route249 interface was found;
- the original Bourgain A.9 primary theorem was not directly recovered in this task, so protocol forbids promoting it as a positive imported component theorem.

I therefore left it as a source lead only.

## 11. Repaired weakest missing theorem

G580's phrase “prime-preserving completion to d/P” is too strong if interpreted as coefficient-uniform Fourier truncation: G600 proves that impossible.

A viable completion-style theorem must exploit the physical prime projector and produce a norm-stable decomposition into BP boxes:

- interval lengths P and d/P;
- only d^o(1) aggregate coefficient-norm restoration;
- exact unit/squarefree masks;
- long-tail/nonunit errors power-small;
- no arbitrary prime-by-prime coefficient uniformity that contradicts the rank lemma.

Alternatively, avoid literal short support and prove directly a mixed operator estimate for

`(1/d) sum_h bhat(h) sum_p a_p S(h,C bar p;d)`

with any fixed-power gain beyond the existing full-spectrum L2xL2 critical bound, uniformly in the exact Route249 family.

Architecture-free, the parent target remains G571's full repaired theorem

`T_full_B(N) <<_{A,B} Q^2 log^{-A} N`

with exact `(t,c)` layers and physical sign retained.

## 12. Exact checker

Created `outputs/G600/check_g600.py`.

Output:

`G600 EXACT EXPONENT CHECKS PASS`

It checks:

- beta strip 4/7 to 7/12;
- BP saving endpoints 3/112, 5/192;
- support/dual dimension exponent 1/7 to 1/6;
- block restoration minus BP saving = 7(1-beta)/16;
- two-sided block restoration exponent 1/2;
- source F-term dominance.

## 13. Final status before freeze

Mathematical conclusion:

- no legal prime-preserving d/P completion found for arbitrary squarefree d;
- several natural completion architectures are now rigorously ruled out;
- the exact missing theorem is sharpened from “short completion” to “prime-specific norm-stable transference / mixed long-tail cancellation”;
- downstream squarefree BP has enough fixed-power strength if such a theorem is supplied;
- no whole M2 deletion;
- Goldbach remains OPEN.

No Lean/lake was run. No push was performed.

## 14. Final validation and durable completion

- `python outputs/G600/check_g600.py`: **PASS**, output begins `G600 EXACT EXPONENT CHECKS PASS`.
- `git diff --check -- outputs/G600`: **PASS**.
- `secret_scan` on `outputs/G600/**`: **no findings**.
- Final `RESULT.md` frozen read-only.
- Frozen RESULT SHA-256: `bb6d64815ad6c8e86156b22d5132357baec264bb4abc390a2fdaa721716ac20a`.
- `RESULT.sha256` contains that exact digest.
- `child-complete goldbach-g600-260831` succeeded:
  - `durable_task_status=completed`;
  - `legacy_task_state=COMPLETED`;
  - `generation=0`;
  - `protocol_revision=1`;
  - `completion_ref=sha256:bb6d64815ad6c8e86156b22d5132357baec264bb4abc390a2fdaa721716ac20a`.
- Scope validation: all G600-created project files are under `outputs/G600`; no shared synthesis, sibling output, or pre-existing project file was modified.

No Lean/lake was used. No push was performed.
