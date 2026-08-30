# G188 RESULT — arithmetic anatomy does not patch a complete post-BC shell

**Classification:** `negative_certificate` for the audited current-theorem anatomy-patching strategy; **not** an impossibility theorem, **not** Route085/090 closure, and **not** a Goldbach proof.

## Verdict

I find **no certified complete symmetric shell beyond `t=17/33`** that can be obtained by partitioning `a,c` according to smoothness, largest prime, prime/semiprime/near-prime/factor-rich anatomy and then patching the currently published theorems audited here.

There are real partial gains — especially the G176 very-smooth off-zero branch and Wright fixed-factor slices — but they do not exhaust a shell. In the first post-Bettin–Chandee collar

`17/33 < t < 8/15`

there is a robust relative-open uncovered anatomy: **both `a` and `c` are balanced squarefree semiprimes with two independently varying power-sized prime factors**. This family has only logarithmic density loss, is not a thin fixed-factor slice, and survives every audited theorem attachment after the required coefficient norms and factor/modulus family aggregation are restored.

Route093 also forbids calling any of the successful arithmetic subsectors a “deleted shell”: their zero modes must remain in the ledger and may only be recombined into the complete-shell zero mode after **all** off-zero anatomy pieces are controlled. The balanced-semiprime off-zero piece is not controlled, so that final recombination never closes.

## 1. Exact symmetric normalization

On the coprime `g=(a,c)=1` fixed-share symmetric shell set

`A=C=N^t`, `B=D=N^(1-t)`, `H~AC/N=N^(2t-1)`.

Route088's off-zero reciprocal phase is

`E ~ (D/A) sum_{a~A} mu(a) sum_{c~A} mu(c) sum_{h<=H} nu_h e(N h inv(c)/a)`.

Direct Bettin–Chandee gives

`E_BC,1 = N^(3/20+33t/20+o(1))`,

`E_BC,2 = N^(15t/8+o(1))`.

Thus the first term hits `1` exactly at `t=17/33`, while the second stays below `1` until `t=8/15`. The first collar has width `1/55`.

## 2. Robust survivor: balanced semiprimes

Choose, for example,

`J=(27/50,14/25)=(0.54,0.56)`

and restrict

`a=p r`, `c=q s`,

with four distinct primes, none dividing `N`, such that

`log p/log a, log q/log c in J`

and the complementary factors have exponents in `(0.44,0.46)`. Narrow the ordinary multiplicative prime intervals so that `a,c` stay in a compact subbox of the same dyadic shell.

Then:

- `mu(a)=mu(c)=+1`;
- `(a,c)=1`;
- there are `A/log^2 A` such semiprimes per long variable, hence `A^2/log^4 A` pairs up to fixed constants;
- this is not power-sparse;
- it is not prime, not subpower-smooth, not a near-prime with subpower cofactor, and not a fixed-`R` family;
- the exponent interval `J` can be perturbed to avoid any finite list of largest-prime/factorization cut points, so the same construction lies relatively open inside one cell of every finite partition of the proposed type.

In the first collar the prime factors are much larger than `H`, so after excluding prime divisors of `N` the reciprocal phases are primitive for every `h<=H`; the obstruction is not a gcd artifact.

## 3. Why the smooth branch does not cover it

G176's real positive result controls a `y`-smooth Möbius argument, with `y=X^{o(1)}`, at symmetric scale

`N^(15t/8+o(1))`,

so it covers a restricted off-zero anatomy for `17/33<t<8/15`.

The balanced semiprime family is outside that regime. To include it one would need at least `y=X^(27/50)`. The published SSW theorem carries the explicit factor `y^(1/2)`. In the most favorable fixed-power smoothness bookkeeping this changes the symmetric normalized exponent to

`t(15/8+theta/2)`.

At `t=17/33`, a power-smooth cutoff can only be useful for

`theta<9/68≈0.13235`.

At the minimum `theta=27/50` needed for the witness, the favorable limiting exponent is already

`221/200=1.105`.

Hence enlarging the smoothness cutoff to reach balanced semiprimes destroys the power saving. For `t>=8/15`, even the subpower-smooth exponent `15t/8` is no longer below one.

## 4. Wright: fixed factors improve slices, not the factor family

For one fixed factor `R=N^rho`, the exact Route088 normalization of Wright's current fixed-`R` theorem contains

`W3=(37t+1)/20-rho/2`

among its five terms. This can indeed be below one on an individual power-sized fixed-factor slice.

But a semiprime anatomy requires `R` to range through about `N^rho/log N` values. Wright supplies no mean theorem in this variable. The legal triangle sum loses the whole family size.

Even if one **gifts** an unavailable square-root family aggregation `N^(rho/2)`, the binding term becomes

`W3+rho/2=(37t+1)/20`.

At the BC endpoint this is

`331/330>1`,

and it only increases with `t`. Thus even that unrealistically favorable aggregation does not cover a relative-open post-BC factor box.

For a subpower cofactor, the fixed-`R` threshold tends to `t<19/37`, already left of `17/33`; for a positive-power cofactor, the missing family aggregation returns. This also blocks near-prime patching.

Wright's product-AP corollary does not supply the missing average: the Goldbach residue has the wrong fixed-representative size interface, and the proof Cauchy-squares the outer sequence before the Kloosterman input.

## 5. Fixed-modulus Kloosterman completion cannot close the shell

For fixed modulus `q=a`, exact finite Fourier completion gives

`T_q=q^(-1) sum_m A_q(m) sum_h nu_h S(N^(-1)m,h;q)`.

On the semiprime `c` anatomy, Parseval gives `||A_q||_2~q/log q`; the restriction changes only logarithms, not powers.

Write `H=q^r`, with

`r=2-1/t>0`,

and Fourier block length `M=q^u`. The current Blomer–Pascadi unequal-length theorem contains the positive term

`(M^(1/15)+H^(1/15))/q^(1/15)`.

After the exact Fourier factor, Parseval, the `h` norm and Fourier-block aggregation, this theorem term has ratio to the trivial fixed-modulus reciprocal sum

`q^[R_15(u,r)]`,

where

`R_15(u,r)=1/2-u/2-r/2+max(u,r)/15-1/15`.

For every `0<r<=1`,

`R_15(u,r) >= -r/2`

for all `0<=u<=1`.

But the complete symmetric Route shell has trivial scale `q^2`, and since `q=N^t`, reaching `o(N)` requires

`R < 1/t-2 = -r`.

Because `-r/2>-r`, the displayed current Blomer–Pascadi theorem **cannot meet the global normalization target for any symmetric `t>1/2`** through this exact completion. This strengthens G168's near-endpoint obstruction.

In particular throughout the first collar the older G168 lower bound

`R_BP >= 2/15-r/2`

is still positive: it is `53/510` at `t=17/33` and `17/240` at `t=8/15`. So there the theorem is actually worse than the trivial fixed-modulus reciprocal estimate by a fixed power.

Pascadi's favorable balanced-composite `q^(-1/12)` saving also does not repair the normalization. In the first-collar short-`H` geometry, even granting the full critical saving gives ratio `q^(1/6-r/2)>1`; once `r>1/12`, a raw `q^(-1/12)` saving is already smaller than the `q^(-r)` saving required by the complete shell before completion losses are paid.

## 6. Deng, Korolev, prime and near-prime branches

Deng's 1999 Möbius reciprocal theorem requires

`q <= X/log^(3/4)X`.

The balanced-semiprime survivor can be placed in the central comparable strip `q~X` with constant ratio, so neither orientation meets this logarithmic gap. Deng supplies a low/high wing, not the symmetric central cell.

Korolev's general-modulus theorems give logarithmic savings. Restoring the Route modulus family leaves the fixed power `N^(2t)` (semiprime counting changes only logs), so they cannot handle fixed `t>1/2`. The isolated-semiprime argument indicator is moreover not a multiplicative coefficient of the type in those theorems.

Korolev's Theorem 5 gives a power saving only for **prime modulus**, not the semiprime witness. Its stated constant is merely an unspecified absolute `c>0`; with `epsilon<0.1`, certifying a crossing at `t=17/33` would require `c>10000/17≈588.2`, which the theorem does not state.

Thus prime-specific results may improve a prime slice, and Wright may improve a fixed near-prime cofactor slice, without approaching an exhaustive shell cover.

## 7. Route093 zero mode: no partial sector is a deleted shell

Route093's arbitrary-log zero-mode cancellation comes from the reciprocal-zeta zero of a **complete smooth two-Möbius shell**. It is not a theorem for prime, semiprime, smooth-number, largest-prime, near-prime, or factor-rich subsectors separately.

The balanced semiprime witness makes this especially visible: `mu(a)mu(c)=+1` on the cell, so the complete-shell alternating Möbius structure has been removed.

The only legal anatomy-patching workflow is therefore:

1. control every nonzero-frequency anatomy cell;
2. retain every anatomy zero mode;
3. recombine all zero modes to the complete shell zero mode;
4. apply Route093 once to that recombined complete-shell object.

The balanced-semiprime nonzero-frequency cell fails step 1 under the audited current theorems. Therefore no complete shell is deleted.

## 8. First-collar certificate

For any compact

`I subset (17/33,8/15)`

sufficiently close to `17/33`, and any finite partition by the proposed smoothness/largest-prime/prime-semiprime/near-prime/factor-rich labels, choose the balanced-semiprime exponent interval `J` away from the finitely many partition boundaries. The resulting cell is relative-open in `(t,lambda_a,lambda_c)` and has only logarithmic density loss.

On that cell simultaneously:

- BC fails by `E_BC,1=1+33(t-17/33)/20`;
- useful SSW smoothness cannot include the cell without a fixed power loss;
- Wright requires a varying factor family and fails even after a gifted square-root aggregation (`331/330` already at the endpoint);
- exact fixed-modulus completion has full Parseval power and Blomer–Pascadi is worse than trivial throughout the collar;
- Deng excludes the central `q~X` strip;
- Korolev is logarithmic for composite modulus and prime-only for its power theorem;
- Route093 cannot delete the cell's zero mode separately.

Hence **no union of the audited current arithmetic-anatomy patches covers the complete first post-BC symmetric shell**.

More broadly, the exact Blomer–Pascadi `1/15`-term normalization obstruction and the loss of the SSW smooth mechanism at `t=8/15` show that the patching strategy does not reveal a later complete symmetric shell either within the theorem interfaces audited here.

## Final status

- Complete symmetric shell `t>17/33` from current anatomy patching: **NO CERTIFIED SHELL FOUND**.
- Restricted very-smooth off-zero collar from G176: **YES**, but partial anatomy only.
- Fixed Wright factor slices: **YES**, but no legal full factor-family aggregation.
- Prime/near-prime/factor-rich patch union: **INCOMPLETE**.
- Robust uncovered first-collar anatomy: **balanced squarefree semiprimes with both factors varying in power-sized prime intervals**.
- Route093 partial-sector zero-mode deletion: **NOT LEGAL**.
- Goldbach closure: **NO**.
