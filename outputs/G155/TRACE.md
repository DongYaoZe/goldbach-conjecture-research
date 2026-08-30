# G155 TRACE — rough-Möbius Bombieri–Vinogradov transfer and Type-I audit

Date: 2026-08-31  
Durable child: `goldbach-g155-260829`  
Logical session: `s_3ce37fb152e2d71d1588d897`  
Session run: `r_1bbf93cb3790b2f306ba9697`

## T00 — session, Goal mode, binding, and isolation

A new Local Shell MCP logical session was started in Goal mode and bound to the durable child with

```text
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g155-260829 --session-id s_3ce37fb152e2d71d1588d897
```

The binding succeeded. All task-owned writes were restricted to `outputs/G155/`. No Lean/lake command was used. No push was performed. No destructive operation outside the task-owned output directory was used.

## T01 — governing task and project inputs

Read in full:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G155.md`;
- Route070 pre-Cauchy additive-product interface;
- Route082 rough-Möbius Davenport candidate;
- Route083 hyperbolic-recombination rule;
- Route084 adaptive subpower cutoff candidate;
- Route085 full-centered minor-only reduction;
- G131, G150, G151, G152, G153, and G154 RESULT/TRACE material as it became available during the run;
- G126's exact Vaughan decomposition because G155 must insert the new BV theorem into the same exact Type-I geometry.

The task was treated as an adversarial theorem-interface audit, not as an invitation to assume the moving rough selector has a standard BV theorem.

## T02 — primary Granville–Shao source audit

Downloaded and read the exact primary TeX for:

1. Granville–Shao, arXiv:1706.05710, SHA-256 of decompressed TeX
   `974D9F68390DD5AD22DDE2CA6206CA11E991C783EEB5F508736C3DE8EAC5638A`.
2. Granville–Shao, arXiv:1703.06865, SHA-256 of decompressed TeX
   `56F2ADABEBE540E84802095920BF1D55E5CD0FF167F92161F4D9ED627E535EC2`.

The first paper defines

```text
Delta(f,x;q,a)
 = sum_{n<=x,n=a mod q} f(n)
   - 1/phi(q) sum_{n<=x,(n,q)=1} f(n)
```

and its BV hypothesis with

```text
sum_{q <= sqrt(x)/(log x)^B} max_{(a,q)=1} |Delta(f,x;q,a)|
  <<_A x/(log x)^A.
```

Its global theorem is the advertised convolution-inverse criterion, but the paper explicitly notes that the global formulation is inconvenient when the multiplicative function itself depends on the chosen ambient `x`. It then states uniform finite-`x` versions. This is the decisive quantifier fact for G155: an `N`-dependent family is not automatically excluded.

The second paper was audited separately. Its broad theorem for general class-C multiplicative functions only saves about `log^{1-epsilon}`, not arbitrary powers. Its beyond-root theorem reaches `x^{20/39-delta}` only for a fixed/small integer residue `1<=|a|<<Q`. That hypothesis does not match the Goldbach Type-I residue, which varies with the modulus and whose fixed representative `N` is much larger than `Q`.

## T03 — exact inverse and class-C verification

Checked coefficientwise that

\[
\rho_y(n)=\mu(n)1_{P^-(n)>y},\qquad
 g_y(n)=1_{P^-(n)>y}
\]

satisfy

\[
\rho_y*g_y=\delta_1.
\]

At `p<=y`, both local positive-exponent coefficients vanish. At `p>y`, the local factors are

```text
g_y(p^j)=1,
rho_y(1)=1,
rho_y(p)=-1,
rho_y(p^j)=0 for j>=2,
```

so every positive prime-power convolution coefficient is `1-1=0`.

The Dirichlet series are reciprocal Euler products over `p>y`. Their generalized von Mangoldt coefficients have magnitude exactly `Lambda(p^k)` on those primes and vanish below the threshold. Hence both functions are 1-bounded multiplicative functions in class `C`, uniformly in moving `y`.

A finite dependency-free sanity script checked the inverse identity, rough-sieve local main normalization, and a gcd-reduction identity on small examples; the script returned `G155 finite algebra checks passed`. The script was removed before finalization.

## T04 — uniform Siegel–Walfisz for rho_y

Route082/G153 supplies the macroscopic additive-phase estimate

\[
\sup_\theta\left|\sum_{n\le X}\rho_y(n)e(n\theta)\right|
\ll_A X(\log X)^{-A}
\]

uniformly in the promoted moving threshold. G154 independently optimized the large smooth-divisor Rankin tail and identified the all-orders sufficient condition

\[
 u\log u/\log\log X\to\infty,
\qquad u=\log X/\log y.
\]

For one reduced residue `b mod k`, finite additive Fourier inversion has a factor `1/k` in front of the `k` phases, so there is no `k`-fold error loss. The coprime total is handled by the same cancellation with finite local exclusions / the already-audited G131 rough-Möbius SW lemma. This gives the exact Granville–Shao normalization relative to the sequence's own coprime mean.

Important distinction retained: SW does not mean that an arbitrary interval mean of the sequence is zero. It means equidistribution relative to its own local mean.

## T05 — uniform Siegel–Walfisz for g_y

This is subtler because `g_y` has a positive rough-number main.

Used the one-dimensional fundamental lemma for the sifted progression `n=b mod k`, `(b,k)=1`, with a power-size sieve level below the ambient length. The residue-class main and the coprime-total main have the same local density, giving exactly the required factor `1/phi(k)`. The optimized fundamental-lemma error is of the form

\[
X\,\operatorname{polylog}(X)e^{-c u\log(2+u)}.
\]

Therefore the same G154 all-orders condition makes the SW error `O_A(X/log^A X)` uniformly in the moving threshold. No zero-main assertion was made for `g_y`.

## T06 — prime restriction

On primes,

\[
\rho_y(p)=-1_{p>y},\qquad g_y(p)=1_{p>y}.
\]

Classical prime BV handles the complete prime sequence. Deleting the initial primes `p<=y` contributes at most, very crudely,

\[
Qy\log X
\]

to the modulus sum. For `Q<=sqrt X/log^B X` and every admissible `y=X^{o(1)}`, this is `X^{1/2+o(1)}`, which is below `X/log^A X` for every fixed `A`.

Thus the moving threshold causes no prime-restriction leakage.

## T07 — independent Fouvry–Tenenbaum cross-check

Read the primary source TeX of Fouvry–Tenenbaum, *Multiplicative functions in large arithmetic progressions and applications*, arXiv:2004.04766, SHA-256

`196A0B5369BE04F513AEBF9612224BC24EF9548AF0C961F9B3A65EC7E82C9AA1`.

Its central absolute-value theorem gives arbitrary-log root-minus-log distribution uniformly over a class of essentially periodic multiplicative functions. The prime values of `rho_y` and `g_y` are step functions with one moving threshold, which can be placed at a partition boundary. This independently supports the same conclusion and is useful insurance against a hidden fixed-function dependency in the Granville–Shao transfer.

## T08 — current 2026 source check

Also inspected the current Grimmelt–Teräväinen rough/Cramér-model source used in the project generation, decompressed `main.tex` SHA-256

`0571022706107A8FAD40FF890E9B6F9315FB17530FB522F07EB7523157684C81`.

It contains strong power-saving BV statements after retaining low-conductor-character mains and extensive rough-number/fundamental-lemma machinery. It does not supply a stronger directly matching fixed-even-`N`, selector-preserving Type-II theorem for the signed `ab+pcd=N` packet. No current source located in this audit removes the final Route070/085 interface.

## T09 — resulting rough-Möbius BV range

Applying the Granville–Shao uniform theorem to `rho_y` and `g_y` yields, for every fixed `A`,

\[
\sum_{q\le\sqrt X/(\log X)^{B(A)}}
\max_{(a,q)=1}|\Delta(\rho_y,X;q,a)|
\ll_A X(\log X)^{-A},
\]

uniformly in the allowed moving `y`. The same holds for `g_y`.

For the least-prime packet with fixed `p`, the rough length is `X_p~N/p`, so the modulus range is

\[
Q_p\le \sqrt{N/p}/L^{B(A)}.
\]

Uniformly for `p<=alpha`, the worst case is

\[
Q_*:=\sqrt{N/\alpha}/L^{B(A)}.
\]

Since `alpha=N^{o(1)}`, every fixed `N^{1/2-delta}` is eventually below `Q_*`. But `Q_*` cannot uniformly be simplified to `sqrt N/L^C` because `alpha` may be larger than every fixed power of `L`.

## T10 — fixed-target reduced-residue audit

The exact pre-peel Type-I equation is

\[
ab+pr=N.
\]

Fixing the Vaughan divisor `a` gives

\[
r\equiv N\bar p\pmod a.
\]

Granville–Shao's max is only over reduced residues, so this interface was checked rather than assumed.

The Route064/G119/G120 bookkeeping already separates the globally negligible nonprimitive packet. On the primitive bulk `(pr,N)=1`. Since `a|(N-pr)`, any common factor of `a` and `N` would divide `pr`, contradiction. Hence `(a,N)=1`, and the displayed residue is reduced.

This is the clean route. A separate gcd-descent formulation was explored during the audit as a backup, but the already-established primitive/nonprimitive split makes it unnecessary and avoids importing needless divisor-loss bookkeeping.

## T11 — exact Vaughan Type-I insertion

G126 uses the exact four-piece Vaughan identity. The nonboundary pieces have

- `a_2`: short convolution variable `a` with potential range `a<=UV`, coefficient `|alpha_2(a)|<=log a`;
- `a_3`: short variable `a<=V`, with `beta_3(b)=log b`;
- `a_4`: both factors large, genuine Type II.

With the illustrative old choice `U=V=N^{1/3}`, `a_3` is now inside the new rough-BV range, but `a_2` can reach `N^{2/3}`. Therefore the statement “new BV + old Vaughan parameters clears all Type I” is false.

Vaughan's identity permits arbitrary `U,V>1`. Retune, for example,

\[
U=V\asymp Q_*^{1/2}L^{-C}
\]

with enough fixed slack. Then `UV<Q_*` and `V<Q_*`, so every `a_2` and `a_3` Type-I modulus is legal. The `a_1` boundary becomes shorter, not harder. Coefficient logs, partial summation, dyadic endpoints, the harmonic `p` sum, and even an outer `log p` stress weight cost only fixed powers of `L`, absorbable by asking the BV theorem for additional fixed log saving.

No outer Cauchy is used in this Type-I clearance, so the rough Möbius sign is preserved.

Conclusion:

```text
all genuine Vaughan Type-I discrepancy blocks are arbitrary-log controlled
once the parameters are legally retuned.
```

The explicit principal/local mains are not discarded; they remain part of the Route085/G151 whole-packet recombination.

## T12 — surviving sector

After retuning, the `a_4` block begins with both factors roughly `N^{1/4-o(1)}` or larger. After the exact sign-preserving quotient-prime peel, the hard equation remains

\[
ab+pcd=N.
\]

Granville–Shao and Fouvry–Tenenbaum are one-variable distribution theorems and do not control this simultaneous fixed-target prime quotient. Full `c,d` recombination reconstructs the original Möbius parity coefficient; Cauchy before using the sign still destroys it. G150/G151 remove the major only after whole-packet recombination, and Route085 leaves the coupled minor coordinate.

No Type-II or Goldbach closure is claimed.

## T13 — final classification

Promoted:

- uniform arbitrary-log root-minus-log BV for `rho_y` and `g_y` in the admissible moving-threshold window;
- exact worst-case modulus `sqrt(N/alpha)/L^B` across `p<=alpha`;
- reduced-residue legality after the existing primitive/nonprimitive split;
- complete Type-I discrepancy clearance after legal Vaughan retuning.

Rejected/qualified:

- fixed-function objection to moving `y`;
- confusing the `1703.06865` `log^{1-eps}` theorem with arbitrary-log BV;
- using the `20/39` fixed-residue theorem for the Goldbach residue;
- claiming frozen `U=V=N^{1/3}` already clears every Type-I block;
- discarding Type-I local mains;
- any Type-II or Goldbach conclusion.

## T14 — final files and freeze

Temporary source caches and the finite sanity-check script were removed before finalization. The final task-owned directory contains only:

- `outputs/G155/RESULT.md`;
- `outputs/G155/TRACE.md`.

`RESULT.md` was frozen before this TRACE was written. Its SHA-256 is

```text
7AE97ABACE029BA9D41AD1C1206E72F34432A69EA7624158AD0C93FF1D57DA29
```

No Lean/lake command was used. No push was performed.
