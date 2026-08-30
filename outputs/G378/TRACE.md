# G378 TRACE — hostile proof-stage audit of G366 FS/Vaughan signed-residual component

Date: 2026-08-30
Durable child: `goldbach-g378-260830`
Logical session: `s_beb2d94a8c77cd4318b28ab7`

## Protocol / isolation

Read independently:
- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G378.md`;
- `outputs/G366/RESULT.md` (explicit audit target);
- current parent Routes139/143/146 and Route135 normalization context;
- the primary Fouvry--Shparlinski 2011 paper itself.

I did **not** use any result/trace from G377 or any other possible hostile duplicate of G378.
No Lean/lake. No push.

Primary source copied into this child for reproducibility:
- `fouvry_shparlinski_2011.pdf`
- SHA-256 `DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`
- text extraction `fouvry_shparlinski_2011.txt`

Bibliography: E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), 285--314, DOI 10.4064/aa150-3-5.

## Hostile source read

Primary printed p.295, Lemma 2.4:
- double sum `S(a,q,beta,L,M,(M_l))`;
- `(a,q)=1`;
- `L,M<=q`;
- outer variable `l` is unweighted except for the outer absolute value;
- inner coefficient sequence `beta_m` is arbitrary complex, controlled **only** by `||beta||_infty`;
- endpoint `M_l` may depend on the outer variable.

Primary printed p.294, Lemma 2.3:
`sum_{q~Q} J_K(q) << (K^2 Q+K^4)K^eps`.

Primary pp.295--296, Corollary 2.6:
for `L,M<=Q`,
`sum_{q~Q} max_(a,q)=1 S << ||beta|| Q^eps (Q^(5/4)L^(1/2)M^(3/4)+QLM^(3/4))`.

Primary pp.298 and 302--303, Vaughan decomposition and Theorem 3.3 proof:
- `W2` has outer coefficient `log n` and an unweighted inner `m` sum;
- `W3` has `log m`;
- `W4` has outer `Lambda(n)` and an inner coefficient `beta_m` satisfying `|beta_m|<=tau(m)`;
- Theorem 3.3 is proved after `sum_{q~Q} max_(a,q)=1`, and Corollary 2.6 is applied before any theorem-level need to isolate a prime numerator.

This confirms the crucial architectural claim of G366: the FS proof contains a theorem-facing bounded coefficient slot *before* the prime maximum is irreversibly localized in the Route146 residual `r`.

## 1. Re-derive the symmetric average, do not trust G366 algebra

From the **first** alternative of FS Lemma 2.4,

`S_q <= ||beta|| q^(eps+1/8) L^(1/2)M^(1/2) J_L(q)^(1/8)J_M(q)^(1/8)`.

Sum over `q~Q`. Holder with exponents `8,8,4/3`, followed by Lemma 2.3, gives

`Q^(7/8+eps)L^(1/2)M^(1/2)(L^2Q+L^4)^(1/8)(M^2Q+M^4)^(1/8)`.

Expanding gives exactly G366-A:

`Q^(9/8)(LM)^(3/4)
 + Q L^(3/4) M
 + Q L M^(3/4)
 + Q^(7/8) L M`,

up to `Q^eps ||beta||_infty`.

No missing q-family count: the q sum is already inside Lemma 2.3 / Holder. `max_a` costs nothing because Lemma 2.4 is uniform in every primitive `a` and its RHS is independent of `a`.

Verdict on G366-A: **certified**.

## 2. Can `kappa(r)` legally be the arbitrary inner coefficient?

Primitive squarefree Route139 cell has `r~R` squarefree and `kappa(r)=(-2)^omega(r)`, hence
`|kappa(r)|=tau(r)<=r^eps`.

After Vaughan on the prime variable `p`, phase is
`e_q(a overline{r m n})`.

### W2
Fix Vaughan `n~Q^ell`; `(n,q)=1`, so replace primitive numerator `a` by `a overline n`. Apply symmetric FS to variables `(m,r)` with `r` in the inner coefficient slot:
`beta_r=kappa(r) 1_{r~R}`.
This sequence is independent of the outer FS variable `m` and of q. The q-coprimality is imposed by the theorem's `(r,q)=1`, not hidden in `beta_r`.

### W3
Same arrangement. The `log m` outer weight costs `log Q` or is removed by partial summation; it does not make the inner `kappa(r)` coefficient depend on the outer variable.

Thus the specific concern in G378's packet is resolved positively: **there is no hidden outer-variable dependence in the direct W2/W3 insertion**.

## 3. Recompute W2/W3 exponents

Write
`RP=Q^(1+h)`, `P=Q^sigma`, `R=Q^(1+h-sigma)`.
For fixed Vaughan `n~Q^ell`, the other factor has scale `M0=Q^(sigma-ell)`.
Restore the `Q^ell` n-values only after applying the q-averaged FS bound to `(M0,R)`.

The four exponents are independently recomputed as

`D1=15/8 + 3h/4 + ell/4`,
`D2=2+h-sigma/4+ell/4`,
`D3=7/4+3h/4+sigma/4`,
`D4=15/8+h`.

They are `<2` if
`ell<(1-6h)/2`,
`ell<sigma-4h`,
`sigma<1-3h`,
`h<1/8`.

Length hypotheses: in the eventual collar `sigma>7h`, the residual exponent `1+h-sigma<1`, and `M0<P<Q`; hence both FS variables are `<=Q`.

Verdict: G366 (4.2) exponent ledger is correct.

## 4. Hostile audit of grouping `t=r m`

This is the likeliest hidden failure, because a sharp hyperbola condition `m<=P/n` can make the convolution coefficient depend on n.

The grouping is legal **only after a precise smooth/separation step**.

For a Route125 smooth dyadic component, use Mellin inversion on every product-dependent smooth factor. Schematically, a prime cutoff contributes factors `(nm/P)^{it}` after separation. Setting `t0=rm` gives
`m^{it}=t0^{it} r^{-it}`.
Therefore the grouped coefficient can be written

`gamma_t0(theta)=sum_{r m=t0} kappa(r) r^{-i theta} beta_m`

(up to additional unit-modulus Mellin twists), and is independent of the outer Vaughan variable n. Any smooth factor of `rp`, `nm`, or `rnm` is handled similarly; Route125's already-separated smooth amplitudes have rapidly decaying Mellin transforms.

For the actual Route139 squarefree residual,
`|kappa(r)|<=tau(r)` and source p.302 gives `|beta_m|<=tau(m)`, hence

`|gamma_t0| <= sum_{rm=t0} tau(r)tau(m) = (tau*tau)(t0)=d4(t0) << t0^eps`.

The q-coprimality also recombines exactly:
`(r,q)=(m,q)=1` iff `(t0,q)=1`.

Thus Corollary 2.6 may be applied to `(n,t0)` once `t0<=Q`.

**Statement-level repair required:** G366-B's phrase allowing general smooth `W(p,r,q)` is too informal if read literally. The proof certifies weights with a uniformly `Q^o(1)`-bounded finite/partial-summation/Mellin decomposition into multiplicatively separated factors. This includes the Route125 smooth separated component, but not an arbitrary two-variable smooth function with no stated transform norm. This is a theorem-interface guardrail, not a failure of the intended Route125 application.

## 5. Recompute grouped W4 exponents

For `n~Q^ell`, grouped length
`T=RP/Q^ell=Q^(1+h-ell)`.
It is `<=Q` as soon as `ell>=h`; G366 uses the stronger `ell>3h`.

Corollary 2.6 gives, after the harmless outer `Lambda(n)<=log Q`,

`Q^(5/4)(RP)^(3/4)Q^(-ell/4)
 + Q(RP)^(3/4)Q^(ell/4)`,

with exact exponents

`G1=2+3h/4-ell/4`,
`G2=7/4+3h/4+ell/4`.

Thus the grouped W4 range is exactly
`3h<ell<1-3h`.

No residual R count is restored: r has been absorbed into the single divisor-bounded coefficient `gamma_t0`.

Verdict: G366 (4.3) is correct for the repaired smooth/Mellin-separated model.

## 6. Vaughan split and exponent elimination

Take `U=Q^c`, `V=Q^zeta`, with `zeta` below every fixed exponent margin.

Direct W2 must run through `ell<=c+zeta`, while grouped W4 starts at `ell>c`.
Ignoring the arbitrarily small zeta, need

`3h<c<min(sigma-4h,(1-6h)/2)`
and independently `sigma<1-3h`.

Existence is equivalent to
- `sigma>7h`,
- `h<1/12`,
with the upper `sigma<1-3h`.

The W1 trivial exponent is
`Q R U = Q^(2+h-sigma+c)`;
`c<sigma-4h` is stronger than the needed `c<sigma-h`.

The exact power gaps are
`(1-6h-2c)/8`,
`(sigma-4h-c)/4`,
`(1-3h-sigma)/4`,
`1/8-h`,
`(c-3h)/4`,
`sigma-h-c`,
up to zeta/epsilon. G366's list is correct.

`CHECKER.py` verifies this with exact rationals and grid-checks the elimination.

At beta=10/19, tau=1/4:
`h=1/19`, `sigma=1/2`, `c=17/76` is admissible and the minimum displayed exact gap is `5/304`.

Verdict: collar
`0<h<1/12`, `7h<sigma<1-3h`
is algebraically correct with fixed margin.

## 7. Prime powers and restored `p|r`

To run Vaughan without the `(p,r)=1` coupling, first restore the forbidden prime diagonal and bound it absolutely.

### Proper prime powers
Replacing `sum_p log p` by a von Mangoldt sum adds proper prime powers. Per nonzero Poisson frequency,

`sum_{q~Q} sum_{r~R}|kappa(r)| sum_{p0^j~P,j>=2} Lambda(p0^j)
 << Q R P^(1/2+o(1))
 = Q^(2+h-sigma/2+o(1))`.

Since `sigma>7h`, this is fixed-power below `Q^2`.

### Restored `p|r`
Crude bound is enough:
`sum_{r~R}|kappa(r)| sum_{p~P,p|r} log p << R(log R)^O(1)`.
Including q gives
`Q R Q^o(1)=Q^(2+h-sigma+o(1))`,
again fixed-power below `Q^2` because `sigma>7h>h`.

No prime-power or diagonal error reaches the main Q^2 scale in the certified collar.

## 8. Restore q, Poisson frequency, r, p families

The primitive Route125 cell at `A=Q=N^(1/2)`, `M=Q^(1+h)` has
`F=N/M=Q^(1-h)`.
The Poisson prefactor is
`F/A=Q^(-h)`
and the material nonzero frequency count is
`H=AM/N=Q^h`.

Hence absolute restoration of **all** material nonzero frequencies costs exactly
`Q^(-h)*Q^h=1`
at power level (plus Q^o(1) smoothing tails). The joint FS theorem already contains the complete q family; r and p are internal theorem variables. Dyadic/Mellin partitions cost only Q^o(1).

This is the family ledger missing from G366's theorem statement but needed for Route146 application. It closes with no polynomial loss.

Zero frequency is not part of this component and remains closed by Route135.

## 9. Fixed even N and primitive numerator

In the primitive squarefree cell, after absorbing factors already coprime to q, the actual numerator is of the form `N*j` times an invertible q-dependent unit. Restrict to
`(N j,q)=1`.
For each fixed adversarial N and each material j, FS's `max_(a,q)=1` dominates the actual primitive numerator for every q. No averaging in N is introduced.

When W2 fixes a Vaughan n, `(n,q)=1`, so multiplying the numerator by `bar n` preserves primitivity. Grouping W4 does not alter numerator primitivity.

**Nonprimitive `(Nj,q)>1` cells are not covered by this proof.** They require modulus descent and a new family ledger. Therefore G366 must remain a primitive component lemma; it cannot be promoted to the nonprimitive or whole-H5 claim.

## 10. Max-a audit

Legal order:
1. keep r signed inside the joint p x r sum;
2. apply Vaughan;
3. use Lemma 2.4/Cor.2.6 on theorem-facing double sums;
4. only then use the primitive max over a already present in FS.

Illegal black-box order (Route146 old loss): freeze r first, turn numerator into `a bar r`, take `max_a` separately for each r, then restore `sum_r |kappa(r)|`. G366 correctly avoids exactly this step.

Thus the q-dependent fixed target is harmless on the primitive component, while the residual sign is not destroyed before the FS coefficient slot.

## 11. Classification after hostile attempt to falsify

- FS primary theorem / proof architecture: **source-certified**.
- G366-A symmetric average from Lemmas 2.3--2.4: **proved, certified**.
- `kappa(r)` in direct W2/W3 arbitrary coefficient slot: **legal**.
- grouped `gamma_t`: **legal after explicit Mellin/partial separation; d4 sup bound certified**.
- arbitrary vague smooth-weight reading of G366-B: **needs narrowing** to controlled separated/Mellin norm.
- prime-power error: **certified negligible in collar**.
- restored `p|r` error: **certified negligible in collar**.
- q family: **inside FS modulus average**.
- nonzero Poisson-frequency family: **exactly canceled by Poisson prefactor at power level**.
- fixed N: **allowed in primitive numerator cell via max_a; no target averaging**.
- collar `h<1/12`, `7h<sigma<1-3h`: **certified**.
- N-scale translation `1/2<beta<13/24`, `7beta-7/2<tau<2-3beta`: **certified**.
- nonprimitive phase descent: **OPEN / not certified here**.
- squarepart/gcd/u=1/full H5: **OPEN / not certified here**.
- Goldbach: **OPEN**.

Hostile verdict: I failed to falsify the intended **primitive squarefree smooth lower-prime component**. It survives the proof-stage audit, with the explicit weight-class repair above. This does not certify any whole-box or nonprimitive extension.

## Freeze / validation record

Final `RESULT.md` SHA-256:
`c3c7b3bf57df7c0a875c91a97524c526fd0fd91e4cc6a095fd7c8634226137e1`

Validation before freeze:
- `CHECKER.py`: PASS (`OK: G366/G378 exact exponent, Poisson-family, error, and d4 ledgers verified`).
- UTF-8/control-character audit: PASS after cleaning only `pdftotext` layout controls in the child-owned primary-source text extraction; `RESULT.md` itself required no repair.
- secret scan under `outputs/G378`: no findings.
- scoped git status before hash: only child-owned files under `outputs/G378`.
- no Lean/lake; no push.

`RESULT.md` is frozen at the hash above. No edits to RESULT are permitted after this record except by an explicitly requested new revision.
