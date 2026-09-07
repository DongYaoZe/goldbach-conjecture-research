# G1078 RESULT — hostile audit of G1018 all-sector Ramanujan bypass

Date: 2026-09-02
Durable child: `goldbach-g1078-260901`
Logical session: `s_2011d746e7fba53a697dec55`

## Verdict

\[
\boxed{\textbf{REPAIR / FAIL THE CLAIMED ALL-SECTOR PHYSICAL CLOSURE.}}
\]

G1018 contains a useful exact local transform, but its promoted fixed-power deletion repeats the precise shellwise one-count transfer error isolated by hostile G1016.

The following part **passes**.  For one fixed independently unfolded outer state, with
\[
E_i=X_i-q_i r_0,\qquad X_i=a_0b_i-N_0,
\]
G1018's finite Fourier inversion followed by one-dimensional Poisson gives the exact all-sector identity
\[
\boxed{
\mathcal T_{c_1,c_2}(X_1,X_2)
=\sum_{x\in\mathbb Z}W(x/R)
 c_{c_1}(X_1-q_1x)c_{c_2}(X_2-q_2x).
}
\tag{1078.1}
\]
No favorable coprimality is needed, no target average appears, and no physical Möbius/kappa/root-number/centered-semiprime sign is spent in deriving (1078.1).  The associated double-divisor/lcm algebra is likewise a legitimate local reparameterization.

The fatal point is what happens next.  At the distinguished point `x=r_0`, the exact term for a general unfolded state is
\[
\boxed{
W(r_0/R)c_{c_1}(E_1)c_{c_2}(E_2),
}
\tag{1078.2}
\]
not
\[
W(r_0/R)\phi(c_1)\phi(c_2).
\tag{1078.3}
\]
Formula (1078.3) follows only **after imposing both physical equations**
\[
E_1=E_2=0.
\tag{1078.4}
\]
But the whole point of the G736 two-delta transform is that `b_1,b_2,r_0` have first been independently unfolded; the physical common-one-count is recovered only after the complete two delta expansions are recombined.  Most unfolded outer states have `(E_1,E_2)\ne(0,0)`.

Therefore G1018's Sections 5--8 silently switch quantifiers:

1. derive (1078.1) as a transform of a fixed **unfolded** state;
2. replace `X_i` by `q_i r_0`, which restricts to the exact physical locus;
3. split `x=r_0` from `x\ne r_0` and call the first term a universal identity shell of size `\phi(c_1)\phi(c_2)`;
4. estimate the second term positively and then restore the inherited physical envelope/one-count.

Steps 2--4 are not a legal inference for the original shellwise unfolded packet.  The complete two-delta identity does imply that off-shell states cancel after full recombination, but it does **not** imply that an arbitrary Ramanujan/geometric subpiece separately enjoys the physical one-count cardinality after absolute values.

This is exactly the G1016 transfer obstruction, now in the all-sector Ramanujan coordinate.

---

## 1. Dependency gate

Frozen/hash-valid inputs checked directly:

- G1018 RESULT SHA-256 `dcf11f16183736e70989dece76f124759060ab5781dda4f9a7fc0335ddd2262f`;
- hostile G1016 `89455220c28f216b87849f4989eb9f89be303fac41f4b4f117ffdd3ace7181fa`;
- G736 `c2f245649a32b28e94f8e1ff2ea04996bd4be29c37df6d23548396901512fbd8`.

All three RESULT files were read-only and matched their sidecars at the G1078 dependency gate.

The target `N` remains one fixed sufficiently large adversarial even integer.  No target averaging is used.

No new external theorem is used positively in G1078.  The Heath-Brown delta theorem is inherited only through frozen G736; the hostile issue below is internal chronology/algebra, not a new literature question.

---

## 2. Exact chronology: where finite Fourier is legal

Frozen G736 starts with the physical selector
\[
\delta(E_1)\delta(E_2),
\qquad E_i=X_i-q_i r_0,
\tag{1078.5}
\]
and opens each delta before either equation is imposed.  Thus the transformed outer box has independent legal values of `b_1,b_2,r_0`.

For fixed such outer data, G1018 sums the primitive circle numerators and the common-quotient Poisson frequency.  Its finite Fourier coefficient
\[
C^{-1}c_{c_1}(X_1+a q_1)c_{c_2}(X_2+a q_2)
\tag{1078.6}
\]
and the resulting formula (1078.1) are exact.  This operation occurs **before** physical two-delta recombination, and that is allowed because it is still an equality of the complete local circle packet.

What is not allowed is to replace the resulting local packet by its restriction to (1078.4) and then treat the pieces of that restricted formula as positive components of the still-unrecombined outer sum.

Thus the answer to the task's first chronology question is:

\[
\boxed{\textbf{finite Fourier/Ramanujan summation is applied before exact two-delta recombination; the transform is legal, but the later on-shell specialization is not a shellwise transfer theorem.}}
\]

---

## 3. The alleged identity shell

Equation (1078.2) is immediate from (1078.1) at `x=r_0`.

The elementary bound
\[
|c_c(n)|\le (c,n)
\tag{1078.7}
\]
shows how different this is off shell.  If `E_i\ne0`, the circle average is typically much smaller than `c_i`, and in any case is not the positive constant `\phi(c_i)`.

Only for `E_i=0` does
\[
c_{c_i}(0)=\phi(c_i)
\tag{1078.8}
\]
hold.  Consequently the raw `Q^4` scale used by G1018 — `Q^2` circle pairs times `Q^2` identity coefficient — is a legitimate description of the **already physical on-shell locus**, but not an `L^1` baseline for arbitrary unfolded states or arbitrary Ramanujan subpieces.

G736's `ARK^2` is similarly a maintained physical scale recovered after paying the density of both deltas.  Hostile G1016 already proved that it is not a shellwise positive envelope for the independently unfolded box.

Therefore
\[
\boxed{\textbf{the }Q^4\textbf{ identity-shell scale is not a legal positive baseline for the G1018 pre-recombination component estimate.}}
\]

This does not refute the exact on-shell identity coefficient.  It refutes its use as the denominator in a relative component deletion before a transfer theorem has restored the two-delta density.

---

## 4. Off-identity gcd summation: local estimate PASS, physical deletion FAIL

For a genuinely physical state satisfying (1078.4), put `t=r_0-x\ne0`.  Then G1018 correctly obtains
\[
|c_{c_i}(q_i t)|\le(c_i,q_i t)
\tag{1078.9}
\]
and
\[
\sum_{c_i\asymp Q}(c_i,q_i t)\ll Q\tau(|q_i t|).
\tag{1078.10}
\]
Hence for fixed physical outer data
\[
\sum_{c_1,c_2\asymp Q}
|c_{c_1}(q_1t)c_{c_2}(q_2t)|
\ll Q^2N^{o(1)},
\tag{1078.11}
\]
and after `O(R)` nonzero `t` values,
\[
\ll RQ^2N^{o(1)}.
\tag{1078.12}
\]
Against the **on-shell** identity circle mass `Q^4N^{o(1)}`, this ratio is indeed
\[
R/Q^2=Q^{-1+o(1)}.
\tag{1078.13}
\]
So the elementary gcd calculation itself passes.

But (1078.12)--(1078.13) do not prove that the corresponding component of the original G736 unfolded sum is `Q^{-1}` smaller than the physical M1 scale.  To make that inference one needs a separate bridge from the independently unfolded state space to the physical two-delta measure after the `x=r_0`/`x\ne r_0` split.

No such bridge is proved in G1018.  Taking absolute values in (1078.11) destroys exactly the cross-piece cancellation by which the complete delta symbols kill off-shell states.

Accordingly:

\[
\boxed{\textbf{G1018 proves a fixed-physical-state off-identity circle estimate, not an aggregate physical component deletion.}}
\]

---

## 5. Exact one-count audit

Let `\mathcal U` denote the independently unfolded G736 outer state space and let `a_X` contain the two physical Möbius factors, two centered-semiprime coefficients, all smooth masks, one-count data, and still-live kappa/root-number factors.  Schematically the complete exact identity is
\[
S_{\rm phys}=\sum_{X\in\mathcal U}a_X\,\mathcal K_X,
\tag{1078.14}
\]
where `\mathcal K_X` is the full two-delta/circle kernel.

After G1018's exact transform one can split algebraically
\[
\mathcal K_X=I_X+R_X,
\tag{1078.15}
\]
with
\[
I_X=W(r_0/R)c_{c_1}(E_1)c_{c_2}(E_2)
\tag{1078.16}
\]
for the chosen `x=r_0` geometric term.  For off-shell `X`, neither `I_X` nor `R_X` is a physical one-count component.  Only their complete sum, together with the rest of the exact circle/delta expansions, has the certified recombination property.

Thus an estimate of the form
\[
|R_X|\le Q^{-1+o(1)}M_X
\tag{1078.17}
\]
would yield only
\[
\left|\sum_Xa_XR_X\right|
\le Q^{-1+o(1)}\sum_X|a_X|M_X.
\tag{1078.18}
\]
To conclude a physical M1 deletion, one must separately prove an unfolded positive-transfer theorem bounding the right side at the correct two-delta density.  G736 does not supply it, and G1016 explicitly showed this missing bridge for the favorable-shell decomposition.

Therefore G1018's offidentity positivity does **not** preserve the physical one-count automatically.

No physical sign is literally reused; the failure is more basic: the physical selector is invoked after positivity on a subpiece for which it has not been proved.

---

## 6. What survives from G1018

Promote the following:

1. the all-sector periodic frequency packet;
2. the finite Fourier coefficient as a product of Ramanujan sums;
3. the exact local transform (1078.1);
4. the exact double-divisor/lcm descendant algebra for a fixed unfolded state;
5. the on-shell identity coefficient `\phi(c_1)\phi(c_2)` as an identity **conditional on `E_1=E_2=0`**;
6. the elementary gcd-average estimate (1078.11)--(1078.13) for a fixed already-physical state.

Do **not** promote:

1. `Q^4` as a positive baseline for pre-recombination transformed pieces;
2. the inference that all offidentity all-sector descendants are a proved `Q^{-1}`-small component of the original physical M1 packet;
3. the statement that the independent non-favorable-sector gate is closed at the physical component level;
4. compression of the entire remaining M1 frontier to only the all-sector local-density four-structure covariance.

The non-favorable sectors have been **algebraically unified**, but their shellwise transfer through the two-delta one-count remains open.

---

## 7. Weakest sufficient successor theorem

The minimal repair is a transfer theorem on the full unfolded all-sector state space, not another pointwise Ramanujan estimate.

For some fixed `\delta>0`, prove directly
\[
\boxed{
\left|
\sum_{X\in\mathcal U}a_X
\sum_{c_1,c_2}
\sum_{x\ne r_{0,X}}W_X(x/R)
 c_{c_1}(X_{1,X}-q_{1,X}x)
 c_{c_2}(X_{2,X}-q_{2,X}x)
\right|
\ll ARK^{2-\delta}N^{o(1)},
}
\tag{1078.S}
\]
with the exact normalized Heath-Brown weights, both physical delta expansions, common one-count, all gcd masks, both Möbius factors, both true centered-semiprime coefficients, and every still-live kappa/root-number factor retained until the gain is produced.

A stronger sufficient alternative is a positive transfer inequality proving the appropriate analogue of G1016's missing envelope for this Ramanujan remainder, including the full `B_0^{-2}` two-delta density.  No such inequality is presently available.

Only after (1078.S) or an equivalent transfer theorem is proved may the on-shell identity/local-density covariance be promoted as the sole all-sector survivor.

---

## 8. Claim ledger

| Claim | G1078 hostile verdict |
|---|---|
| fixed adversarial `N`; no target averaging | **PASS** |
| G1018 all-sector finite Fourier/Ramanujan transform | **PASS / PROMOTE as exact local transform** |
| transform occurs before exact two-delta recombination | **YES** |
| applying transform before recombination is itself illegal | **NO; exact equality is legal** |
| at `x=r0`, general unfolded term equals `phi(c1)phi(c2)` | **NO / REFUTED** |
| at `x=r0`, general unfolded term is `c_{c1}(E1)c_{c2}(E2)` | **PROVED exact** |
| `phi(c1)phi(c2)` on exact physical support | **PASS, on-shell only** |
| raw `Q^4` identity-shell scale is an unfolded positive baseline | **FAIL** |
| gcd average gives `RQ^2` offidentity bound for fixed physical state | **PASS** |
| ratio `RQ^2/Q^4=Q^{-1+o(1)}` on that fixed physical state | **PASS locally** |
| this ratio automatically transfers to physical M1 component after outer absolute values | **FAIL / same G1016 transfer gap** |
| physical one-count preserved automatically after offidentity positivity | **NO** |
| literal sign reuse found | **NO** |
| all non-favorable sectors algebraically covered by one transform | **YES** |
| all-sector nonidentity physical component deleted | **NOT PROVED** |
| sole remaining M1 gate is local-density four-structure covariance | **NOT YET JUSTIFIED** |
| M1 | **OPEN** |
| binary Goldbach | **OPEN** |

---

## Parent-facing conclusion

G1018 has a real algebraic advance: it removes the need for favorable coprimality in the **local circle transform** by summing primitive numerators into Ramanujan sums.  That part survives hostile review.

Its claimed all-sector closure does not.  The exact transformed packet still lives on G736's independently unfolded two-delta state space.  At `x=r_0` the term is `c_{c_1}(E_1)c_{c_2}(E_2)`, and it becomes the positive `phi(c_1)phi(c_2)` identity only after both physical deltas have been restored.  G1018 then uses that on-shell identity scale as the positive denominator for an offidentity estimate and restores the physical one-count after absolute values.  G1016 already certifies that this kind of shellwise transfer is not inherited from G736.

So the correct status is:

\[
\boxed{\textbf{G1018 local Ramanujan bypass PASS; claimed aggregate all-sector }Q^{-1}\textbf{ deletion FAIL pending a two-delta transfer theorem.}}
\]

M1 remains OPEN. Binary Goldbach remains OPEN.
