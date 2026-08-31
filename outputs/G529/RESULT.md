# G529 RESULT — exact U1 transition equality remains open; the final deficit is one genuinely new signed logarithm

Date: 2026-08-31  
Durable child: `goldbach-g529-260831`  
Logical session: `s_7b6f101a80a5577ce1569916`

## Executive verdict

Work on the hostile-certified residual-free U1 packet
\[
Q=N^{1/2},\qquad P=N^\beta,\qquad \frac9{16}<\beta<\frac7{12},
\]
and put
\[
\lambda=2\beta-1,\qquad \nu=\frac32-2\beta,
\qquad \lambda+\nu=\frac12.
\]
The innermost transition nucleus has dyadic cofactor scale
\[
R=N^\lambda Z,\qquad 1\le Z\le (\log N)^C,
\]
and complementary unique prime scale
\[
G=Q/R=N^\nu/Z.
\]
Here `Z=1` means the exact lower equality **scale** `R\asymp N^\lambda`; no assertion that the real number `N^\lambda` itself is an integer is intended.

**G529 does not close this nucleus.** The exact equality line remains open. What can be proved is a sharper negative/interface theorem:

1. the transition anatomy is independently rederived as
   \[
   \boxed{q=pr,\quad p\asymp G\text{ a unique prime},\quad r\asymp R,}
   \]
   with no forced internal structure on the squarefree cofactor `r`;
2. the Route205 binding Irving branch at `R=N^\lambda Z` has exact power
   \[
   \boxed{N Z^{-1/4}};
   \]
3. making the forced large factor `p` prime gives **exactly one universal prime-density logarithm** in that critical Irving branch;
4. Route125's macroscopic Möbius lift costs one positive `\log N`, so that prime-density logarithm is consumed by the lift;
5. consequently, even in the deliberately optimistic model in which every other proof-level logarithmic loss is set to `1`, the current architecture gives only
   \[
   \boxed{\mathcal T_{\rm inner}(Z)\lesssim N Z^{-1/4}.}
   \]
   To obtain `o(N/\log N)` from the collar power alone one would need
   \[
   \boxed{Z^{1/4}/\log N\to\infty,\qquad\text{i.e. }Z\gg(\log N)^{4+o(1)}.}
   \tag{G529.1}
   \]
   Thus `Z=1`, and more generally the true bounded inner polylog nucleus below this intrinsic threshold, cannot be closed merely by sharpening bookkeeping around the existing prime-sensitive Irving argument.

The methods explicitly requested in the task were all tested. Standard Brun--Titchmarsh/BDH, coefficient-blind `h`-Parseval, full residual tensor-CRT, swapping the Irving orientation, and exact Vaughan reassembly followed by current prime-modulus trace-function Type-II estimates do **not** furnish the missing logarithm. Each failure occurs at a concrete theorem interface recorded below.

The clean remaining theorem target is therefore genuinely signed and pre-triangle. A sufficient post-restoration statement is: for some fixed `eta>0`, uniformly for fixed adversarial even `N` and
\[
1\le Z\le(\log N)^C,
\]
prove
\[
\boxed{
\mathcal T_{\rm inner}(Z)
\ll
\frac{N Z^{-1/4}}{(\log N)^{1+\eta}}.
}
\tag{G529.2}
\]
Equivalently, relative to the already prime-sensitive critical Irving branch, one needs one further `\log^{-1-\eta}N` gain after all Route125 restoration. Such a gain must exploit the residual Möbius sign, cancellation across the prime-pair Kloosterman family, or an equivalent signed prime×cofactor dispersion theorem **before** the coefficient-blind outer triangle/Cauchy step destroys the relevant sign.

No such theorem is proved here. **Goldbach remains open.**

---

## 1. Independent transition anatomy at shrinking width

This part does not use G509 as a premise.

Let `w=w(N)=o(1)` and assume eventually
\[
3w<\min\{\nu-\lambda,\nu-2\lambda\}.
\tag{1.1}
\]
Absorb the harmless `O(1/\log N)` dyadic uncertainty into `w`. Suppose a squarefree physical modulus `q\asymp N^{1/2}` has an interior divisor but every divisor exponent in `(\lambda,\nu)` lies in
\[
(\lambda,\lambda+w]\cup[\nu-w,\nu).
\tag{1.2}
\]
Choose a lower-collar divisor `d|q` with exponent `\lambda+e`, `0\le e\le w`, after complementing if necessary. Put `b=q/d`, of exponent `\nu-e`.

For a prime `t|b` of exponent `\sigma`, the divisor `dt` has exponent `\lambda+e+\sigma`. Hence a prime factor of `b` cannot satisfy
\[
w-e<\sigma<\nu-\lambda-w-e,
\]
or it would create a forbidden central divisor.

Split the prime factors of `b` into small factors `\sigma\le w-e` and large factors `\sigma\ge\nu-\lambda-w-e`. If the total exponent of the small factors exceeded `w-e`, a first-crossing product of them would have exponent in `(w-e,2(w-e)]`; multiplying by `d` would again create a divisor in the forbidden interior, by (1.1). Thus their total exponent is at most `w-e`.

At least one large prime is required to make up the exponent `\nu-e`. There cannot be two, because (1.1) and `\nu>2\lambda` imply that two large primes would already have product exponent exceeding `\nu-e`. Therefore there is exactly one large prime `p`. If `s` is the product of the small factors and `r=ds`, then
\[
q=pr,
\qquad
\lambda\le\log_N r\le\lambda+w,
\qquad
\nu-w\le\log_Np\le\nu.
\tag{1.3}
\]

Conversely, if `q=pr` with `p` prime, `\lambda\le\log_Nr\le\lambda+w`, and `\log_Np=1/2-\log_Nr`, then every divisor either divides `r` and can enter only the lower collar, or contains `p` and can enter only the upper collar. No condition on the internal factorization of `r` is forced.

Thus the bounded-polylog nucleus really is
\[
\boxed{
q=pr,\quad p\text{ unique prime},\quad
r=N^\lambda Z,\quad 1\le Z\le L^C,\quad L=\log N,
}
\tag{1.4}
\]
up to dyadic constants. In particular `r` may itself be prime, but it may also be an arbitrary squarefree composite. There is no universal second divisor or second prime to harvest.

---

## 2. Equality has the special scale `R=H^2`, but this is not a free saving

Route125's material-frequency length on the residual-free U1 box is
\[
H=\frac{QP}{N}=\frac{P}{Q}=N^{\beta-1/2}.
\tag{2.1}
\]
Since
\[
\lambda=2\beta-1=2(\beta-1/2),
\]
exact equality gives the striking identity
\[
\boxed{R=N^\lambda=H^2.}
\tag{2.2}
\]
For a collar point `R=N^\lambda Z`, one has `R=H^2Z`.

This scale match is real, but a coefficient-blind use of the `h` family is exactly critical. In the standard residue-energy notation, Cauchy and complete Parseval give an architecture of the form
\[
|\mathcal U|
\ll N^{o(1)}\frac{Q}{\sqrt H}\,\mathcal E^{1/2}.
\tag{2.3}
\]
Even granting the optimistic diagonal energy
\[
\mathcal E\ll QP\,N^{o(1)},
\]
(2.3) gives
\[
\frac{Q}{\sqrt H}(QP)^{1/2}=Q^2=N.
\tag{2.4}
\]
Thus `R=H^2` does not manufacture an `H^{-1/2}` or logarithmic gain. A useful exploitation of (2.2) would itself have to prove a **subdiagonal weighted reciprocal energy theorem**, not just invoke ordinary Parseval or the large sieve.

---

## 3. Exact prime-sensitive Irving ledger at `R=N^lambda Z`

After Route205 additive reciprocity, use Irving Lemma 3.2 with reciprocal lengths
\[
R=N^\rho,\qquad G=N^{1/2-\rho},\qquad \rho=\lambda+\delta,
\]
and averaged modulus length `P=N^\beta`. Here
\[
Z=N^\delta.
\]
The binding second branch has size
\[
P^{1/2}R^{5/4}G^{3/2}.
\tag{3.1}
\]
Its exponent is
\[
\frac\beta2+\frac54\rho+\frac32\left(\frac12-\rho\right)
=
\frac\beta2+\frac34-\frac\rho4
=1-\frac\delta4.
\tag{3.2}
\]
Hence exactly
\[
\boxed{(3.1)=N Z^{-1/4}.}
\tag{3.3}
\]
The other Irving branch remains fixed-power below `N` on every compact strict `beta` substrip and is not the equality obstruction.

### The forced prime gives one logarithm, not two

The literal proof of Irving Lemma 3.2 fixes one reciprocal variable, Cauchys the other reciprocal variable together with the averaged modulus, expands a pair, and applies an incomplete Kloosterman estimate. In the transition anatomy, the large reciprocal variable is the actual prime `p\asymp G`.

The off-diagonal square-root Kloosterman term is then summed over pairs `(p_1,p_2)`. Replacing the unrestricted pair count `G^2` by the prime pair count
\[
\ll \frac{G^2}{(\log G)^2}
\]
and taking the final square root yields precisely
\[
\boxed{
P^{1/2}R^{5/4}G^{3/2}(\log G)^{-1}
}
\tag{3.4}
\]
up to the fixed proof-level divisor/logarithmic overhead. The diagonal receives only a square-root prime-density factor and is already fixed-power harmless.

This prime logarithm is genuine and source-visible. It is also the only universal density logarithm: the cofactor `r` is arbitrary squarefree and need not be prime.

---

## 4. Route125 consumes that prime logarithm

The exact Route125 Möbius lift is
\[
\mu(y)
=-\frac1{\log y}
\sum_{mf=y}(\mu*\mu)(m)\log f.
\]
On the macroscopic cells feeding Route200/205 the resulting amplitude
\[
\frac{\log b\,\log f}{\log(mf)}
\]
is of order `L=\log N`. Thus one positive logarithm is spent when the physical lifted packet is restored.

Since `\log G\asymp L` uniformly on every compact strict beta substrip and bounded-polylog `Z`, the prime density in (3.4) is canceled by this lift. If every other proof-level logarithmic loss is **optimistically discarded**, the restored critical scale is therefore only
\[
\boxed{N Z^{-1/4}.}
\tag{4.1}
\]
To be `o(N/L)` one needs
\[
Z^{1/4}/L\to\infty,
\]
which is (G529.1).

This is an intrinsic architectural threshold. Any real fixed polylogarithmic overhead in the Irving/Vaughan/smooth decomposition merely increases the required power of `L`; it cannot help equality. Therefore the exact equality scale `Z=1` remains short by at least one full negative logarithm even under ideal bookkeeping.

A useful corollary is that proving only “all hidden `N^epsilon` losses are actually fixed polylogs” is not enough to close `Z=1`. That improvement can compress the outer collar, but equality needs new cancellation.

---

## 5. Signed residual Möbius: where the sign is lost

On (1.4), squarefreeness gives
\[
\mu(q)=-\mu(r).
\]
This is potentially the right source of the missing logarithm. However the literal Irving Lemma 3.2 architecture destroys it at a precise point: the proof first bounds the outer reciprocal-variable sum by a triangle inequality and then applies Cauchy. The critical prime-pair Kloosterman estimate is created only **after** that step. Hence the `\mu(r)` sign is absent from (3.4).

Ordinary Mertens/zero-free cancellation cannot simply be attached beforehand. After reciprocity the residual variable appears inside a modular-inverse phase schematically as
\[
\sum_{r\sim R}\mu(r)
\sum_{p\sim G}^{p\ {
m prime}}
\gamma(r,p)
 e_n(-K\overline{rp}),
\qquad n\asymp P,\ K=Nh,
\tag{5.1}
\]
with a varying modulus `n`. Abel summation for `\sum_{r\le x}\mu(r)` does not control the discontinuous map `r\mapsto\bar r\pmod n`. Applying coefficient-blind Cauchy to (5.1) returns `\mu(r)^2` and loses the very sign one hoped to exploit.

Thus residual Möbius is not a free logarithm, but it identifies the correct location for a new theorem: a **signed reciprocal Möbius estimate before the outer triangle/Cauchy step**.

---

## 6. Brun--Titchmarsh / BDH at the fixed reciprocal phase does not improve the binding term

At equality,
\[
R=N^\lambda,\qquad G=N^\nu,
\]
and throughout the target strip
\[
\lambda\le \frac\nu2,
\]
with equality only at the hostile top `beta=7/12`. Hence `R\le G^{1/2}`. This makes ordinary Bombieri--Vinogradov/BDH distribution of the giant prime modulo the residual scale look tempting.

The full CRT reciprocal phase blocks the naive attachment. For `(n,pr)=1`,
\[
 e_{pr}(K\bar n)
 =e_p(K\bar r\,\bar n)
  e_r(K\bar p\,\bar n).
\tag{6.1}
\]
A prime-distribution theorem modulo `r` sees the second factor, but the first factor is simultaneously a nonconstant reciprocal trace **modulo the varying prime `p` itself**. Dropping it as a unit-modulus weight destroys precisely the cancellation being sought.

There is also a more decisive proof-level obstruction inside Irving's primary argument. After Cauchy, the binding incomplete Kloosterman estimate contains a square-root term
\[
 c^{1/2},\qquad c\asymp r p_1p_2,
\tag{6.2}
\]
which is independent of the numerator
\[
b=K(p_1-p_2).
\]
It is summed over all off-diagonal prime pairs `(p_1,p_2)`. Standard Brun--Titchmarsh or BDH can sharpen congruence counts, gcd terms, and some secondary diagonals, but (6.2) imposes no congruence condition whose prime-pair count they can reduce. Its cardinality is already the prime-density scale `G^2/L^2` used in (3.4).

Therefore classical BT/BDH does not supply an additional `L^{-eta}` in the binding Irving branch. An improvement here would require a new **mean-value cancellation theorem for the family of incomplete Kloosterman sums as `(p_1,p_2)` vary**, not merely distribution of primes in residue classes.

This is a theorem-interface no-go, not an impossibility theorem for every conceivable dispersion method.

---

## 7. Full residual tensor-CRT misses equality by a fixed entropy gap

Retain the balanced Type-III variables
\[
d,\ell,k\asymp T=P^{1/3}.
\]
If one splits all three variables into residue classes modulo the full residual `r`, the giant-prime phase becomes a three-inverse prime-field sum on intervals of length about `T/R`. The Bourgain--Garaev three-interval entropy condition, even with its positive theorem margin formally set to zero, requires
\[
(T/R)^3>G^{1/2},
\]
i.e.
\[
\beta-3\rho>rac12\left(\frac12-\rho\right).
\tag{7.1}
\]
At equality `\rho=\lambda=2\beta-1`, (7.1) simplifies to
\[
\beta<\frac9{16}.
\tag{7.2}
\]
Thus for every strict beta in the G529 strip, the exact transition equality lies outside the full tensor-CRT entropy range before any quantitative saving exponent is considered. The tensor mechanism cannot furnish the missing logarithm at `Z=1`.

A partial tensor split would require a suitable divisor of `r`; (1.4) allows `r` prime, so it is at most a component theorem.

---

## 8. Swapping the Irving orientation does not duplicate prime density

The two reciprocal factors have exponents `\lambda` and `\nu` at equality. In the Route205 orientation the critical branch is `E_2=1` at `\theta=\lambda`. Swapping the two reciprocal variables places the same equality at the opposite critical branch `E_1=1` at `\theta=\nu`.

This does not create two independent estimates whose savings can be multiplied. Both bounds count the **same unique giant prime family**. Taking their minimum, interpolating, or geometric-averaging two upper bounds cannot turn the single prime density into `L^{-2}`. One needs a genuinely new correlation across the two orientations, not a relabeling of Irving Lemma 3.2.

---

## 9. Exact Vaughan reassembly creates a prime modulus, but current FKM is still fixed-power supercritical

There is one equality-specific reorganization worth testing carefully. On the physical `n\asymp P` box, the asymmetric Vaughan identity used by Route216 has
\[
\Lambda=A-B+C+D,
\]
where `A` is already fixed-power negligible and `C,D` are empty. Thus
\[
B=A-\Lambda.
\tag{9.1}
\]
Algebraically, the hard grouped `B` packet may therefore be replaced by a genuine prime/prime-power `\Lambda(n)` packet plus the safe `A` term. This is a legal identity, but Route209 correctly warns that it is not by itself analytic progress: one has reconstructed the original von Mangoldt projector.

After Route205 reciprocity, the modulus is now the genuine prime variable `n\asymp P` (proper prime powers are separately negligible at the present scales). This allows one to test the fixed-prime trace-function Type-II theorem of Fouvry--Kowalski--Michel directly on the pair `(r,p)`.

For each fixed prime modulus `n\asymp P`, take
\[
R=N^\lambda,\qquad G=N^\nu,\qquad RG=Q=N^{1/2}.
\]
The coefficient norms are `\|\mu(r)\|_2\ll R^{1/2}` and, for an unweighted prime indicator, `\|1_{p\ {
m prime}}\|_2\ll(G/L)^{1/2}`. The primary FKM Type-II bound has the bracket
\[
P^{-1/4}+R^{-1/2}+\frac{P^{1/4}L^{1/2}}{G^{1/2}}.
\tag{9.2}
\]
Restoring the `\Lambda(n)` family contributes mass `\asymp P`. The three resulting power exponents are exactly
\[
\boxed{
\frac12+\frac{3\beta}{4},\qquad
1,\qquad
\frac{9\beta-1}{4}.
}
\tag{9.3}
\]
The third exponent exceeds one throughout `beta>5/9`, hence throughout the present strip; its excess is
\[
\frac{9\beta-5}{4},
\]
which ranges from `1/64` at `beta=9/16` to `1/16` at `beta=7/12`.

Therefore the attractive “reassemble to prime modulus, then use FKM” route is not merely logarithmically short. The currently printed Type-II trace theorem leaves a fixed-power supercritical branch after the complete prime-modulus family is restored. It cannot supply the equality logarithm sought by G529.

This test is important because it separates a real equality identity from a false free lunch: (9.1) changes the theorem interface, but the best matched current fixed-prime theorem is still quantitatively insufficient.

---

## 10. Prime residual subfamily reaches only the borderline

The complete nucleus allows `r` to be prime. On that **subfamily only**, two raw prime-density factors are available: one from `p` and one from `r`. Even granting both without loss, Route125 spends one logarithm, leaving a natural `O(N/L)` equality bound.

That is the target order, not `o(N/L)`. Thus even the semiprime extremizer does not automatically close by counting primes. More importantly, a theorem for prime `r` would not cover arbitrary squarefree `r`, so it cannot be promoted to the complete G529 nucleus.

---

## 11. Sharp remaining theorem interface

The existing prime-sensitive critical branch at the pre-lift level is, schematically,
\[
\frac{P^{1/2}R^{5/4}G^{3/2}}{L}
\tag{11.1}
\]
(up to fixed proof-level logarithmic bookkeeping), with `R=N^\lambda Z` and `G=Q/R`. The `L^{-1}` in (11.1) is the forced giant-prime density. Route125 then spends one `L`.

A clean way to state the genuinely new input is therefore **after restoration**, avoiding ambiguity about where finite bookkeeping logs are charged:
\[
\boxed{
\mathcal T_{\rm inner}(Z)
\ll
\frac{N Z^{-1/4}}{L^{1+\eta}}
\qquad(1\le Z\le L^C)
}
\tag{11.2}
\]
for some fixed `eta>0`, uniformly for every fixed adversarial even `N` and compact strict beta substrip.

Equivalently, once the already-known forced-prime gain and all finite Route125/Vaughan/smooth restorations have been normalized, one needs an additional factor
\[
\boxed{L^{-1-\eta}}
\tag{11.3}
\]
in the critical reciprocal family.

The most literal pre-Cauchy object has the shape
\[
\sum_{n\asymp P}\eta_n
\sum_{h\asymp H}c_h
\sum_{r\asymp R}\mu(r)
\sum_{p\asymp G}^{p\ {
m prime}}
\Gamma_{n,h}(r,p)
 e_n(-Nh\overline{rp}),
\tag{11.4}
\]
with the exact one-count physical selector, coprimality, smooth Archimedean reciprocity factor, and Route125 normalization retained. A theorem that proves (11.2) for this **structured** family before triangle/Cauchy would close the bounded-polylog transition nucleus.

Potential genuinely new mechanisms are therefore sharply limited to things such as:

- signed reciprocal Möbius cancellation in `r` while the prime `p` and `h` families remain present;
- prime-pair dispersion that averages the binding incomplete Kloosterman square-root term nontrivially rather than merely counting pairs;
- a weighted `h`-Cayley/subdiagonal energy theorem exploiting the equality relation `R=H^2`;
- an equivalent cross-modulus theorem preserving the physical sign before positive norms.

None is contained in the currently audited Irving, standard BT/BDH, FKM, or tensor-CRT black boxes.

---

## 12. Classification

| Statement | G529 verdict |
|---|---|
| shrinking transition anatomy `q=pr`, unique near-giant prime | **independently proved** |
| arbitrary squarefree internal cofactor `r` allowed | **proved by converse anatomy** |
| exact equality scale `R=H^2` | **proved exact algebra** |
| Route205 binding power at `R=N^lambda Z` | **`N Z^{-1/4}` exactly** |
| forced giant-prime density in critical Irving branch | **one full `1/log G` after primary-proof pair count** |
| Route125 lift cost | **one positive `log N` on macroscopic cells** |
| ideal collar threshold from existing architecture | **`Z>>log^{4+o(1)}N`; equality not reached** |
| ordinary residual Mertens cancellation | **not source-legal for modular-inverse phase** |
| standard BT/BDH gives another log in binding branch | **no; it does not touch the numerator-independent `c^{1/2}` term** |
| coefficient-blind h-Parseval exploits `R=H^2` | **no; exactly critical at `N`** |
| full residual tensor-CRT reaches equality | **no; entropy requires `beta<9/16` at rho=lambda** |
| swapping Irving orientation doubles prime gain | **no** |
| exact Vaughan reassembly + current FKM closes equality | **no; restored branch `(9beta-1)/4>1`** |
| prime-r subfamily automatically gives little-oh | **no; at best borderline and not whole-family** |
| bounded-polylog/equality nucleus | **OPEN** |
| sufficient successor | **post-restoration (11.2), one genuinely new signed logarithm** |
| Goldbach conjecture | **OPEN** |

---

## 13. Provenance

Controlling project sources read directly:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G529.md`;
- `synthesis/PARENT_ROUTE_216_integrated_residual_free_U1_after_Route205.md`, SHA-256 `CE567854620653A601A4DE4D9AE4C29CE1D6C6E6D75131F5C4256B19BEBB1794`;
- `synthesis/PARENT_ROUTE_125_log_lift_BC_central_offzero_candidate.md`, SHA-256 `353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085`;
- `synthesis/PARENT_ROUTE_205_factorable_modulus_Irving_candidate.md`;
- `synthesis/PARENT_ROUTE_198_signed_qh_U1_target.md`;
- `synthesis/PARENT_ROUTE_209_post916_structural_nogo_bundle.md`;
- G451/G464/G471/G473/G483/G484/G488/G489 project results as cross-checks of already exposed interfaces;
- G509/Route223 were read only as a candidate comparison after G529's own transition and equality calculations; G529 does not use their un-duplicated positive collar claim as a premise.

Primary Irving source read directly:

- A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, especially Lemma 2.1 and Lemma 3.2 proof pp. 6--9;
- cached text `outputs/G483/sources/irving1301.6372.txt`, SHA-256 `2A11E879CE470B9119A0CD1A50CE0C65E758F7D09853D261287D2139C3D10100`;
- cached PDF SHA-256 `E33CE581863D13081BDE2F7DA03B3E798C237DCA9C553C7710B917C96F8EB810`.

Prime-modulus trace-function sources were checked directly for the equality reassembly test, in particular the Fouvry--Kowalski--Michel Type-II trace-function theorem. They are used only for the negative quantitative comparison (9.3), not as a new positive U1 theorem.

A current-literature scan was also made for newer complete-Kloosterman / reciprocal-fraction substitutes. No literal published black box matching the signed fixed-target object (11.4) was located. This is only a literature-interface observation, not an impossibility theorem.

No Lean/lake command was used. No push was performed. All G529-owned writes are under `outputs/G529/`.
