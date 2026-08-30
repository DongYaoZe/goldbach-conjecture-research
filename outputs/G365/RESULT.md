# G365 RESULT — hostile no-free-lunch for lower-prime joint prime × signed-kappa schemes

Date: 2026-08-30  
Durable child: `goldbach-g365-260830`  
Logical session: `s_039bf01cb03d8dd1e347fa28`

## Verdict

**Reusable no-free-lunch obtained. No new whole-box deletion was proved. Goldbach remains OPEN.**

For the primitive squarefree lower-prime cell isolated by Route146, ordinary Cauchy + large sieve / complete-frequency Parseval, multiplicative-character diagonalization, prime localization, q-dispersion, or simply opening `kappa=mu*mu` cannot by themselves produce the fixed-power saving needed beyond the Route135 wall. After every `p,r,q,h` family and the Route125 Poisson normalization are restored, even an **optimistic diagonal-scale product-residue energy bound** lands exactly at size `N` when the reduced modulus is `Q~sqrt(N)`. A power saving requires a genuinely new signed joint prime×`kappa` energy theorem below that diagonal scale.

Reciprocity does not unlock the earlier Deng Möbius-reciprocal theorem: it turns the q-sum into a Möbius reciprocal sum of length `Q` with modulus `rp~M`, whereas the live exterior has `M>Q` by a fixed power and Deng requires modulus at most the summation length divided by a logarithmic factor.

There is a genuine fixed-power **component** in the Baker-accessible prime window, but it is the already-known corrected Route139 phenomenon rather than a whole lower-prime theorem. With strict theorem margins it occurs for
\[
\tau>\max\{1/4,\ 5\beta-9/4,\ 12\beta-6\},\qquad \tau<1/2,
\]
in the primitive layer, subject to the actual post-descent Baker hypotheses. In particular, at `beta=10/19` it starts at `tau>29/76`. It does not reach the bottom lower-prime scale `tau=1/4`, and at `beta=13/24` its lower threshold reaches `1/2`, leaving no strict lower-prime interval.

---

## 1. Exact live family and normalization

Route135 has already closed the zero mode and every complete Route125 lifted smooth box lying a fixed distance inside the Bettin--Chandee polygon. At
\[
A\asymp N^{1/2}
\]
the first live large-`M` exterior begins at
\[
M\ge N^{10/19+o(1)}.
\]

After the exact Route139 cube-free/square-part prime peel, the primitive squarefree lower-prime cell has scales
\[
Q=A=N^{1/2},\qquad M=N^\beta,\qquad
P=N^\tau<Q,
\]
\[
R=N^\rho,\qquad \rho=\beta-\tau,\qquad M=RP.
\]
The relevant nonzero Route125 Poisson frequency length is
\[
\boxed{H\asymp \frac{AM}{N}=\frac{M}{Q}=N^{\beta-1/2}.}
\tag{1}
\]
The Poisson prefactor is the reciprocal scale
\[
\boxed{\frac{N}{AM}\asymp H^{-1}.}
\tag{2}
\]

After the standard finite smooth/Mellin separations and primitive phase descent, the theorem-facing family is schematically
\[
\boxed{
\mathcal T
=\frac1H
\sum_{q\sim Q}\mu(q)
\sum_{1\le |h|\ll H} w_h
\sum_{r\sim R}\kappa(r)
\sum_{p\sim P\atop p\ {m prime}}
(\log p)W_q(r,p)
 e_q(K_qh\overline{rp}),
}
\tag{3}
\]
with fixed adversarial even target `N` inside `K_q`. Coprimality restrictions and a bounded number of smooth-separated amplitudes are suppressed in (3) but do not change the power ledger. This child never substitutes averaging over `N` or over an additive shift.

The task is precisely to determine whether standard joint manipulations can exploit the signed `kappa(r)` before paying the `R` family by absolute values.

---

## 2. Product-residue compression and the Cauchy/large-sieve barrier

For each fixed primitive modulus `q`, compress the `r,p` family by the product residue
\[
B_q(s):=
\sum_{\substack{r\sim R,\ p\sim P\\rp\equiv s\pmod q}}
\kappa(r)(\log p)W_q(r,p),
\qquad s\in(\mathbb Z/q\mathbb Z)^\times.
\tag{4}
\]
Then the h-transform is
\[
F_q(h)=\sum_s B_q(s)e_q(K_qh\bar s).
\tag{5}
\]
For `(K_q,q)=1`, inversion permutes the unit residue classes, so the complete additive Parseval identity is exact:
\[
\boxed{
\sum_{h\bmod q}|F_q(h)|^2
=q\sum_s|B_q(s)|^2.
}
\tag{6}
\]
The left side includes the zero frequency only as an **upper bound** for the nonzero h-family; it does not reopen or re-estimate Route135's already-closed zero mode.

Cauchy over only the actual `H` nonzero frequencies and (6) give
\[
\left|\sum_{|h|\ll H}w_hF_q(h)\right|
\ll H^{1/2}q^{1/2}\|B_q\|_2.
\tag{7}
\]
Restoring the Poisson factor `H^{-1}`, then summing q and using Cauchy once more,
\[
\boxed{
|\mathcal T|
\ll \frac{Q}{\sqrt H}\,\mathcal E^{1/2},
\qquad
\mathcal E:=\sum_{q\sim Q}\|B_q\|_2^2.
}
\tag{8}
\]
This formula restores the full `p,r,q,h` ledger. The entire problem is now visibly the signed product-residue energy `mathcal E`.

### 2.1 What a literal multiplicity bound gives

For a fixed residue s, the integer products `n=rp` occupy an interval of length `asymp M`; there are
\[
O(M/q+1)=O(H)
\]
possible integers n in one residue class, and each n has only `N^{o(1)}` relevant factor representations. Therefore, with the divisor/log weights included,
\[
\|B_q\|_2^2\ll H M N^{o(1)},
\qquad
\mathcal E\ll QHMN^{o(1)}.
\tag{9}
\]
Substitution into (8) yields
\[
\boxed{|\mathcal T|\ll Q^{3/2}M^{1/2}N^{o(1)}.}
\tag{10}
\]
At `Q=N^{1/2}` this is
\[
N^{3/4+\beta/2+o(1)},
\]
which is larger than N for every fixed `beta>1/2`. At the first exterior wall `beta=10/19`, the exponent is exactly
\[
\frac{77}{76}>1.
\tag{11}
\]

### 2.2 Even ideal diagonal energy only reaches N

Now grant, optimistically, the standard large-sieve dream bound that removes the entire residue-class multiplicity H:
\[
\boxed{\mathcal E\ll QMN^{o(1)}.}
\tag{12}
\]
Then (8) gives
\[
|\mathcal T|
\ll \frac{Q}{\sqrt H}(QM)^{1/2}N^{o(1)}.
\]
Using `H=M/Q`,
\[
\boxed{|\mathcal T|\ll Q^2N^{o(1)}=N^{1+o(1)}.}
\tag{13}
\]
Thus even a perfect **diagonal-scale** product-residue large sieve has no fixed-power or logarithmic margin at the square-root modulus.

More generally, before setting `A=Q=sqrt(N)`, the same calculation gives the diagonal-scale barrier
\[
\boxed{|\mathcal T|\ll A\sqrt N\,N^{o(1)}.}
\tag{14}
\]
The post-BV Route125 geometry has `A>=sqrt(N)/polylog`, so this is exactly the critical boundary rather than a source of a new power saving.

Consequently a bound
\[
|\mathcal T|\ll N^{1-\delta}
\]
requires at least
\[
\boxed{\mathcal E\ll QM\,N^{-2\delta+o(1)}.}
\tag{15}
\]
Likewise, a desired saving `R^{-theta}` in the final scalar requires the genuinely sub-diagonal energy estimate
\[
\boxed{\mathcal E\ll QM\,R^{-2\theta+o(1)}.}
\tag{16}
\]
This is a reusable no-free-lunch criterion: standard Cauchy/large-sieve technology may organize the problem, but the needed gain must enter as a new arithmetic theorem about the **signed joint prime×kappa product-residue coefficients**.

---

## 3. Character expansion is the same missing mixed energy

Multiplicative characters diagonalize the product convolution in (4). Ignoring only harmless primitive/coprime bookkeeping, define
\[
R_q(\chi)=\sum_{r\sim R}\kappa(r)W_r(r)\chi(r),
\qquad
P_q(\chi)=\sum_{p\sim P}(\log p)W_p(p)\chi(p).
\]
Then character Parseval gives
\[
\boxed{
\|B_q\|_2^2
=\frac1{\phi(q)}
\sum_{\chi\bmod q}|R_q(\chi)P_q(\chi)|^2.
}
\tag{17}
\]
So the character route has not removed the difficult object; it has rewritten `mathcal E` as a mixed prime×kappa character second moment.

If one separates the two factors by Cauchy/Hölder,
\[
\sum_\chi |R_qP_q|^2
\le
\left(\sum_\chi|R_q|^4\right)^{1/2}
\left(\sum_\chi|P_q|^4\right)^{1/2},
\tag{18}
\]
then even ideal diagonal fourth-moment bounds only recover the diagonal scale `\|B_q\|_2^2~M`, hence the N-boundary (13). A successful character theorem must save in the **mixed** moment itself; separate large sieves for prime and kappa are insufficient.

The cruder per-`(q,h)` character/Cauchy treatment is even worse: granting square-root Gauss size and ordinary L2 orthogonality gives the same power as (10), `Q^{3/2}M^{1/2}` after all q,h families are restored.

**Verdict: characters are a reformulation, not free cancellation.**

---

## 4. Opening `kappa(r)` does not change the critical mass invariant

Opening
\[
\kappa(r)=\sum_{uv=r}\mu(u)\mu(v)
\tag{19}
\]
and dyadically fixing `U V~R` produces a three-factor signed family `u,v,p`, but
\[
\boxed{UVP=RP=M,\qquad H=M/Q}
\tag{20}
\]
remains unchanged.

If the factors are treated by separate Cauchy/Hölder or standard character large sieves, their diagonal masses multiply back to M; inserting them into (8) again gives only (13). Fixing one of u,v and restoring that family by absolute values is worse. Thus the exact convolution structure is potentially useful only if a theorem couples at least two of the signed factors before generic norm compression.

This is the precise sense in which “opening kappa” is not itself a saving.

---

## 5. Prime localization does not create a gain after block restoration

Suppose p or `(r,p)` is subdivided into many shorter boxes so that individual product boxes have fewer collisions modulo q. If those boxes are then estimated separately and triangle-summed, the missing collision factor simply reappears as the number of boxes.

For example, breaking a product interval of total mass M into about H pieces of mass about Q can reduce each local residue multiplicity from H to O(1), but restoring all H pieces returns the same diagonal mass M in (12). Hence ordinary dyadic/smooth prime localization does not beat (13). It can help only if a theorem preserves cancellation **between** localized boxes, which again is extra joint arithmetic information.

---

## 6. q-dispersion reaches the same energy target

Equation (8) is already the natural q-dispersion endpoint after the h-family has been handled without throwing away the signed `r,p` coefficients. A standard q-large-sieve/dispersion diagonal gives (12) and hence the N boundary.

Therefore q-dispersion can progress only by proving a sub-diagonal estimate of the form (15) or (16). Such an estimate is not a consequence of “there is a q-average”: the fixed adversarial target enters the reciprocal numerator `K_q`, and the coefficient at one product residue is the signed convolution of a genuine prime with kappa.

This also explains why taking a maximum over q or over the reciprocal numerator too early is fatal: it converts the problem back to Fouvry--Shparlinski/Baker plus absolute restoration of R, precisely the loss Route146 was designed to avoid.

---

## 7. Reciprocity + Möbius reciprocal is in the wrong length/modulus direction

For coprime `q` and `n=rp`, additive reciprocity rewrites the reciprocal phase schematically as
\[
e_q(Kh\bar n)
=e_n(-Kh\bar q)\,e\!\left(\frac{Kh}{qn}\right),
\tag{21}
\]
where the final smooth phase is harmless for the length comparison.

The q-sum then becomes a Möbius reciprocal sum of length
\[
X\asymp Q
\]
with modulus
\[
n=rp\asymp M=QH.
\]
In the live exterior `beta>1/2`,
\[
\boxed{M/Q=H=N^{\beta-1/2}>N^c}
\tag{22}
\]
for every fixed-margin cell.

Peiming Deng, *On Kloosterman Sums with Oscillating Coefficients*, Canad. Math. Bull. 42 (1999), Theorem on p.285, applies to a Möbius reciprocal sum of length X only when the modulus satisfies
\[
q_{\rm mod}\le X/(\log X)^{3/4}
\tag{23}
\]
(up to the paper's notation), and gives the two-term bound recorded in Route095. Here the transformed modulus is M while the Möbius length is Q, the opposite inequality by a fixed power. The primitive cell has no systematic gcd descent capable of reversing (22).

Opening `kappa` after reciprocity merely writes the modulus as `uvp~M`; it does not turn the q-Möbius sum into a Deng-admissible long sum.

**Verdict: the direct Deng Möbius-reciprocal theorem does not attach to the lower-prime Route146 geometry.**

---

## 8. Current prime-only theorems and a genuine fixed-power component

Two primary averaged reciprocal-prime theorems were independently checked.

### Fouvry--Shparlinski 2011, Theorem 3.3

E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), Theorem 3.3, printed p.301:
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
(Q^{13/10}x^{3/5}+Q^{13/12}x^{5/6})Q^\varepsilon,
\tag{24}
\]
uniformly for `1<=x<=Q^{3/2}`. Its averaging variable is q; it has no signed residual-r average. Fixing r merely changes the primitive numerator, so restoring r absolutely gives exactly Route146's powers
\[
E_{FS,1}=\beta+\frac{13}{20}-\frac25\tau,
\qquad
E_{FS,2}=\beta+\frac{13}{24}-\frac16\tau.
\tag{25}
\]
No new lower-prime joint saving follows from the theorem statement.

### Baker 2012, Theorem 2

R. C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), Theorem 2, printed p.352:
\[
\sum_{q\sim Q}\max_{(a,q)=1}|S_q(a;x)|
\ll_\varepsilon
(Q^{11/10}x^{4/5}+Qx^{11/12})Q^\varepsilon,
\tag{26}
\]
for
\[
Q^{1/2}\le x\le2Q.
\tag{27}
\]
Again this is a q-average with a maximum over the primitive numerator, not a joint signed-r theorem.

After restoring the residual r-family in the primitive layer and setting `Q=N^{1/2}`, (26) gives
\[
E_{B,1}=\beta+\frac{11}{20}-\frac15\tau,
\qquad
E_{B,2}=\beta+\frac12-\frac1{12}\tau.
\tag{28}
\]
Thus, wherever the **actual descended prime block** satisfies Baker's range with fixed margin, both exponents are below one provided
\[
\boxed{
\tau>\tau_B(\beta):=\max\left\{\frac14,\ 5\beta-\frac94,\ 12\beta-6\right\},
\quad \tau<\frac12.
}
\tag{29}
\]
Representative thresholds are
\[
\tau_B(10/19)=29/76,
\quad
\tau_B(8/15)=5/12,
\quad
\tau_B(15/28)=3/7,
\quad
\tau_B(13/24)=1/2.
\tag{30}
\]
This recovers a genuine fixed-power **upper part of the lower-prime window** for `beta<13/24`, but only as the corrected Route139 component. It does not cover all lower-prime blocks and cannot be promoted to a complete H5 box theorem. Nonprimitive descent and all residual gcd/squarepart families must still be matched to the exact theorem range, as already emphasized by the Route139 hostile audits.

At the difficult bottom point `beta=10/19, tau=1/4`, even Baker gives
\[
E_{B,1}=39/38,
\qquad
E_{B,2}=917/912,
\tag{31}
\]
so neither term has a saving. The joint theorem target remains real.

---

## 9. Quantitative no-free-lunch at the first wall

At
\[
\beta=10/19,\qquad \tau=1/4,\qquad \rho=21/76,
\]
black-box Fouvry--Shparlinski gives
\[
E_{FS,1}=409/380=1+29/380,
\qquad
E_{FS,2}=39/38.
\tag{32}
\]
Therefore Route146 correctly computes that the first term would be repaired by a joint residual saving stronger than
\[
R^{-29/105-\varepsilon}.
\tag{33}
\]
The crude character/Cauchy route has exponent
\[
3/4+\beta/2=77/76,
\tag{34}
\]
while the ideal diagonal product-residue energy route improves this only to the exact exponent 1. These two numbers sharply distinguish the two barriers:

1. elementary family restoration still leaves an explicit polynomial loss;
2. ordinary diagonal large-sieve strength can remove that loss but **not cross the N boundary**.

Near `tau=29/76`, Route146's required r-saving falls to about `R^{-0.164}`, so a medium lower-prime collar remains a plausible target for a genuinely mixed theorem. Nothing in the natural schemes audited here supplies it automatically.

---

## 10. Reusable theorem-interface criterion

A future result genuinely advances this lower-prime sector if it proves, uniformly for every fixed adversarial N and the exact Route125 coefficient family, a bound of the following kind for some fixed `eta>0` on a fixed-power region:
\[
\boxed{
\sum_{q\sim Q}
\sum_{s\bmod q}^{*}
\left|
\sum_{r\sim R}\kappa(r)
\sum_{p\sim P\atop rp\equiv s(q)}
(\log p)W_q(r,p)
\right|^2
\ll QRP\,R^{-2\eta}N^{o(1)}.
}
\tag{35}
\]
Equivalently one may state the mixed character-moment version obtained from (17). With `Q~sqrt(N)`, (35) feeds (8) and produces the desired `R^{-eta}` gain in the final normalized reciprocal family.

The essential feature is **sub-diagonal signed joint energy**. The following are not enough by themselves:

- separate prime and kappa large sieves;
- separate fourth moments followed by Hölder;
- localization plus triangle summation;
- opening kappa followed by fixing/restoring one factor;
- q-dispersion that only reaches diagonal energy;
- reciprocity followed by Deng in a length/modulus regime it does not cover.

This is the strongest reusable no-go/target produced by G365.

---

## 11. Primary-source provenance

Independently inspected primary/cached sources used here:

1. É. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), Theorem 3.3, p.301. Cached PDF SHA-256:
   `DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`.
2. R. C. Baker, *Kloosterman sums with prime variable*, Acta Arith. 156.4 (2012), Theorem 2, p.352; proof begins p.363. Cached extracted primary text SHA-256:
   `A5A1B4B338A9645DC2B15BD02B1C9B914F7657FA737376D13BA3B0FB5FCBF8F6`.
3. Peiming Deng, *On Kloosterman Sums with Oscillating Coefficients*, Canad. Math. Bull. 42(3) (1999), pp.285--290, theorem on p.285. Cached PDF SHA-256:
   `190E399B5F840B1E2E17BF7FA0FBFDAFFF5AE8EEA1034C56E8A02F0AD0C4026B`.

No claim relies on withdrawn DRZ arXiv:2601.00292 v1.

---

## 12. Classification

| item | G365 verdict |
|---|---|
| Route135 zero mode | **CLOSED inherited input; not reopened** |
| product-residue Parseval (6) | **PROVED exact on primitive layer** |
| full Cauchy/large-sieve reduction (8) | **PROVED** |
| literal collision-energy bound (9) | **PROVED up to divisor/log `N^{o(1)}` factors** |
| ideal diagonal energy would give a power saving | **REFUTED: it gives exactly `N^{1+o(1)}` at `Q=sqrt N`** |
| characters provide an independent free gain | **NO; exact mixed-moment reformulation** |
| opening `kappa=mu*mu` alone changes the critical ledger | **NO; `UVP=M`, `H=M/Q` remains** |
| prime localization + block restoration gives a fixed power | **NO without cross-block arithmetic cancellation** |
| ordinary q-dispersion automatically crosses the wall | **NO; diagonal dispersion is the N boundary** |
| reciprocity + Deng attaches to the live exterior | **NO; transformed modulus `M` exceeds q-sum length `Q` by fixed power** |
| Baker-accessible strict component (29) | **LITERATURE-DEPENDENT FIXED-POWER COMPONENT; already Route139-type, not whole box** |
| new complete lower-prime theorem | **NO** |
| missing useful theorem | **sub-diagonal signed joint prime×kappa energy, e.g. (35)** |
| Goldbach conjecture | **OPEN** |

## Bottom line

The natural “joint” schemes fail for a common structural reason. In the square-root Route125 exterior, `M=RP` and the Poisson frequency length `H=M/Q` are locked together. Once q and h are restored, ordinary diagonal orthogonality in the combined product residue is exactly critical. To gain a power, a proof must use arithmetic cancellation that makes the signed prime×kappa product-residue energy itself **smaller than diagonal scale**. That is a concrete new theorem target, not a bookkeeping artifact.

The only fixed-power region recovered here is the already-known Baker-accessible upper part of the lower-prime window, with strict threshold (29); it must not be mistaken for a whole-box deletion. Goldbach remains OPEN.
