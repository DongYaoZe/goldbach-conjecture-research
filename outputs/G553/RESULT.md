# G553 RESULT — product-sensitive I30 cross-modulus second moment

Date: 2026-08-31
Status: **NEW POSITIVE COMPONENT REDUCTION + SHARPENED CENTRAL THEOREM TARGET. Whole balanced I30 wall remains OPEN. Goldbach OPEN.**

## Verdict

G553 finds a genuine fixed-power improvement on a nonempty component of the hostile-certified balanced I30 packet by opening the modulus second moment **before discarding the product-pair arithmetic**.

For

\[
W_C=\sum_{l,m\asymp P^{1/2}}
\alpha_l\beta_m e_C(A\overline{lm}),
\qquad C\asymp P,
\tag{553.1}
\]

let `n_i=l_i m_i` after opening `|W_C|^2`, and put

\[
G\asymp (n_1,n_2).
\]

Then the off-diagonal dyadic cross-pair-gcd layer satisfies

\[
\boxed{
\mathcal M_G^{\rm off}
\ll P^{3+o(1)}G^{-3/2}.
}
\tag{553.2}
\]

Consequently, for every fixed `epsilon>0`, all layers

\[
\boxed{G\ge P^{1/6+\epsilon}}
\tag{553.3}
\]

obey the sufficient G540/G553 second-moment target with the explicit fixed gain

\[
\boxed{
\mathcal M_G^{\rm off}
\ll P^{11/4-(3/2)\epsilon+o(1)}.
}
\tag{553.4}
\]

Thus on this component one may take

\[
\boxed{\delta=\frac32\epsilon.}
\]

The mechanism is elementary but genuinely cross-modulus: the common gcd shortens the reciprocal conductor from `n_1 n_2~P^2` to

\[
{\rm lcm}(n_1,n_2)\asymp P^2/G,
\]

and the fixed adversarial numerator gcd can be paid on average without assuming primitivity.

This does **not** improve the whole balanced I30 family. It narrows the genuinely live off-diagonal wall to

\[
\boxed{(n_1,n_2)<P^{1/6+o(1)}}
\tag{553.5}

in addition to the already/subsequently identified genuinely balanced and low-internal-gcd conditions below.

The closest clean current source-legal theorem after compressing `n=lm` is Bettin--Chandee, which gives the second-moment exponent

\[
\boxed{P^{29/10+o(1)}}.
\tag{553.6}

It misses the desired `P^(11/4-delta)` by

\[
\boxed{P^{3/20+\delta}},
\tag{553.7}

and, crucially, has already erased the product structure that the new G553 component uses.

Goldbach remains **OPEN**.

---

## 1. Certified starting point

Route214/G501 gives the hostile-certified mesoscopic I30 transformed packet. After freezing all subpower packet parameters, the binding Type-II object is (553.1), with:

- fixed numerator `A` within the packet, with the certified material-frequency bound `|A|<=P^(2+o(1))`;
- actual divisor-bounded Type-II arrays `alpha_l,beta_m`, independent of `C`;
- inverse condition `(lm,C)=1`;
- physical transformed moduli of cardinality `P^(1+o(1))` which, after the certified Route214 scalar/twist removal, may be enlarged to the full dyadic integer family `C~P` for an upper bound;
- fixed adversarial Goldbach target `N`; no target averaging.

The current first-moment wall is

\[
\sum_C|W_C|\ll P^{15/8+o(1)}.
\tag{553.8}
\]

G540 independently isolates the sufficient second-moment target

\[
\boxed{
\sum_{C\asymp P}|W_C|^2
\ll P^{11/4-\delta}
}
\tag{553.9}
\]

for some fixed `delta>0`. The generic scale is `P^(3+o(1))`, so the missing whole-family gain is a little more than `P^(1/4)`.

The diagonal in the product variable is only `P^(2+o(1))`; the hard part is the cross-modulus off-diagonal.

---

## 2. Open the second moment and retain the cross-pair gcd

For organization only, write

\[
n=lm,
\qquad
\gamma_n=\sum_{lm=n}\alpha_l\beta_m.
\tag{553.10}
\]

Divisor-bounded physical arrays give

\[
|\gamma_n|\le P^{o(1)},
\qquad
\|\gamma\|_2^2\le P^{1+o(1)}.
\tag{553.11}
\]

Opening the second moment gives

\[
\mathcal M^{\rm off}
=
\sum_{n_1\ne n_2}
\gamma_{n_1}\overline{\gamma_{n_2}}
\sum_{C\asymp P\atop(C,n_1n_2)=1}
 e_C(A\bar n_1)e_C(-A\bar n_2).
\tag{553.12}
\]

Now put

\[
g=(n_1,n_2),
\qquad n_1=ga,
\qquad n_2=gb,
\qquad(a,b)=1.
\tag{553.13}
\]

On a dyadic layer `g~G`, one has

\[
a,b\asymp X:=P/G.
\]

This cross-pair gcd is the product structure that disappears if one immediately replaces the two original factor pairs by one arbitrary `L^2` sequence and applies a generic theorem.

---

## 3. Exact reciprocity reduces the conductor to the lcm

For `(C,n_1n_2)=1`, additive reciprocity gives

\[
e_C(A\bar n_1)e_C(-A\bar n_2)
=
 e_{n_1}(-A\bar C)e_{n_2}(A\bar C)
 e\!\left(\frac AC\left(\frac1{n_1}-\frac1{n_2}\right)\right).
\tag{553.14}
\]

Since `(a,b)=1`, the two finite phases combine exactly as

\[
\boxed{
 e_{n_1}(-A\bar C)e_{n_2}(A\bar C)
 =e_{gab}(A(a-b)\bar C).
}
\tag{553.15}
\]

The new reciprocal modulus is therefore

\[
q'=gab={\rm lcm}(n_1,n_2)\asymp P^2/g.
\tag{553.16}
\]

The final Archimedean factor in (553.14) has `P^o(1)` endpoint size/total variation on `C~P`: the certified numerator is at most `P^(2+o(1))`, while `C,n_i~P`. It may be removed by partial summation.

Irving's primary Lemma 2.1 for an incomplete reciprocal sum then yields, with

\[
B=A(a-b),
\qquad D=(B,q'),
\]

\[
\sum_{C\asymp P\atop(C,q')=1}e_{q'}(B\bar C)w(C)
\ll
P^{1+o(1)}g^{-1/2}D^{1/2}.
\tag{553.17}
\]

This form deliberately retains the nonprimitive numerator gcd. No condition `(A,q')=1` is assumed.

---

## 4. Paying the fixed adversarial numerator gcd

Because `(a-b,ab)=1`,

\[
D=(A(a-b),gab)
\le (A,ab)\,(A(a-b),g).
\tag{553.18}
\]

Define

\[
S_1=\sum_{g\sim G}\sum_{a,b\sim X}(A,ab),
\qquad
S_2=\sum_{g\sim G}\sum_{a,b\sim X}(A(a-b),g).
\tag{553.19}
\]

Dropping `(a,b)=1` only enlarges these sums.

For `S_1`, the gcd identity

\[
(A,ab)=\sum_{d\mid(A,ab)}\varphi(d)
\]

is combined with a product-sensitive divisor count. If `d|ab`, distribute the prime-power factors of `d` between `d_1|a` and `d_2|b`, `d_1d_2=d`. Every effective pair has `d_1,d_2\ll X`, so

\[
\#\{a,b\sim X:d|ab\}
\ll X^2\tau(d)/d.
\]

Thus there is no uncharged endpoint term, and

\[
\boxed{
S_1\ll \frac{P^2}{G}P^{o(1)}.
}
\tag{553.20}
\]

For `S_2`, expand over `d|g` and write

\[
h=d/(d,A).
\]

On the off-diagonal, `h|a-b` has solutions only for `h\ll X`, and in that range the pair count is

\[
\ll X^2/h=X^2\frac{(d,A)}d.
\]

Summing `g~G` divisible by `d` costs `O(G/d+1)`. The resulting divisor sums satisfy

\[
\sum_{d\le2G}\frac{\varphi(d)(d,A)}{d^2}=P^{o(1)},
\qquad
\sum_{d\le2G}(d,A)\ll GP^{o(1)},
\]

so for every effective dyadic `G`,

\[
\boxed{S_2\ll \frac{P^2}{G}P^{o(1)}.}
\tag{553.21}
\]

The fixed integer `A` causes only divisor-type `P^o(1)` factors throughout; its possible arithmetic alignment with the adversarial target is fully retained.

Cauchy and (553.18) now give

\[
\sum_{g\sim G}\sum_{a,b\sim X}D^{1/2}
\ll \frac{P^2}{G}P^{o(1)}.
\tag{553.22}
\]

Multiplying by the completion factor `P G^(-1/2)` from (553.17) proves (553.2) for every effective off-diagonal dyadic layer:

\[
\boxed{
\mathcal M_G^{\rm off}
\ll P^{3+o(1)}G^{-3/2}.
}
\tag{553.23}
\]

The diagonal is separately `P^(2+o(1))`.

Substitution `G=P^(1/6+epsilon)` gives exactly

\[
3-\frac32\left(\frac16+\epsilon\right)
=
\frac{11}{4}-\frac32\epsilon,
\]

which proves (553.4).

### Status of this lemma

The starting packet is hostile-certified. The large-cross-gcd reduction above is a new internally proved G553 component lemma using only exact reciprocity, fixed-target divisor identities and Irving Lemma 2.1. It should receive an independent hostile replay before parent promotion. It is not presented as a whole-I30 theorem.

---

## 5. Additional product-anatomy reductions

G553 also makes two clean localizations explicit.

### 5.1 Any fixed Type-II imbalance already beats 15/8

Write the Type-II lengths as

\[
L=P^{1/2+t},
\qquad
M=P^{1/2-t},
\qquad0\le t\le1/6,
\]

with `L` the longer factor. Irving Lemma 3.2 gives

\[
E_1=\frac74+\frac t2,
\qquad
E_2=\frac{15}{8}-\frac t4.
\tag{553.24}
\]

For `0<=t<=1/6`, the second is binding until the two meet at `t=1/6`. Thus any fixed imbalance `t>=tau>0` has

\[
\boxed{
\sum_C|W_C|\ll P^{15/8-\tau/4+o(1)}.
}
\tag{553.25}
\]

The true wall is therefore confined to `t=o(1)`, not the whole Type-II range.

### 5.2 Large internal gcd `(l,m)` is sparse

On one balanced product pair, restrict to `(l,m)~H`. The number of pairs is

\[
\ll P^{1+o(1)}H^{-1}.
\]

Paying the `P` modulus family trivially gives

\[
\sum_C|W_C^{(H)}|
\ll P^{2+o(1)}H^{-1}.
\tag{553.26}
\]

Therefore

\[
\boxed{
H\ge P^{1/8+\epsilon}
\Longrightarrow
\sum_C|W_C^{(H)}|
\ll P^{15/8-\epsilon+o(1)}.
}
\tag{553.27}
\]

So a genuinely hard product pair may additionally be restricted to internal gcd `P^(1/8+o(1))` or smaller.

---

## 6. What remains after the positive reductions

The central I30 wall can now be localized to a much more rigid packet:

1. genuinely balanced Type-II lengths `L,M=P^(1/2+o(1))`;
2. no large internal pair gcd (large dyadic `(l,m)` layers are already subcritical);
3. off-diagonal product pairs satisfying
   \[
   \boxed{(n_1,n_2)<P^{1/6+o(1)}};
   \]
4. fixed numerator `A<=P^(2+o(1))`, with all its adversarial gcds retained;
5. a physical transformed modulus whose fixed common cofactor is only `P^o(1)` while the giant prime varies.

No current primary theorem audited in G553 closes this central small-cross-gcd family with a fixed `delta>0`.

---

## 7. Current theorem comparisons on the remaining core

### Bettin--Chandee: closest clean compressed second moment

If one now deliberately compresses `n=lm`, Bettin--Chandee Theorem 1 gives an operator norm `P^(19/20+o(1))` from the `n` coefficients to the `C` family at the balanced scale. Since `||gamma||_2^2<=P^(1+o(1))`, duality gives

\[
\boxed{
\sum_{C\sim P}
\left|\sum_{n\sim P}\gamma_n e_C(A\bar n)\right|^2
\ll P^{29/10+o(1)}.
}
\tag{553.28}
\]

The exact gap to the `delta=0` G553 target is

\[
\boxed{29/10-11/4=3/20.}
\]

Thus any positive target `delta` requires a further `P^(3/20+delta)` improvement over this compressed BC route. It is the closest clean source-legal compressed comparison located here, but it has lost `n=l*m`.

Shen 2026 Part II provides a directly printed raw reciprocal second moment; at `M=N=Q=P` it gives

\[
P^{35/12+o(1)},
\]

short by `P^(1/6+delta)`, slightly weaker than (553.28).

### Pascadi / modern complete-Kloosterman averages

Pascadi's genuine modulus-average corollary requires a fixed common divisor of the moduli. The full physical I30 family shares only a `P^o(1)` cofactor; the giant prime varies. Splitting by that prime destroys the `P`-sized modulus average. Therefore its common-divisor gain is only subpower on the actual physical family.

Trying to manufacture a macroscopic common divisor only after completing the opened second moment produces a modulus-dependent one-point coefficient graph. Pascadi's allowed modulus-dependent arrays are controlled by fixed ambient arrays, so this costs the full ambient coefficient interval and does not supply (553.9).

Blomer--Pascadi and other fixed-modulus records remain below the universal `P^(-1/8)` saving needed merely to beat `15/8` after trivial restoration of `P` moduli.

### ABL/Kuznetsov, Wright, DFI, Baker, Shen Part I, trace functions

The source/interface conclusions of G540/G541 survive the sharper G553 localization:

- current spectral/Kuznetsov normalizations do not give `P^(11/4-delta)` on the balanced small-gcd geometry;
- Wright/DFI/BC become useful only after a grouping/compression that loses the two-factor product structure and are quantitatively insufficient;
- Baker and the optimistic Shen arithmetic-exponent-pair route restore to `P^(23/12)` first-moment scale, worse than Irving;
- fixed-prime trace-function results either have the wrong modulus axis or savings below the required restoration threshold;
- final AP-distribution theorems cannot be reversed to infer an internal arbitrary-coefficient Type-II bound.

### Signed Möbius/kappa

The isolated G553 target is already a positive modulus second moment. The physical sign has been squared/dualized away. No cancellation from that sign may be claimed after this point. A signed solution would have to replace an earlier positive step and then imply the second-moment/first-moment target after exact restoration.

---

## 8. Sharpened successor theorem

Within the G540 second-moment route, the strongest source-legal formulation left by G553 is no longer the unrestricted second moment. It is the **small-cross-gcd balanced product-sensitive** target:

> For the hostile-certified I30 packet, fixed numerator `A<=P^(2+o(1))`, actual divisor-bounded Type-II arrays, and the off-diagonal after opening the modulus square, prove
> \[
> \boxed{
> \mathcal M_{\rm small\ gcd}^{\rm off}
> \ll P^{11/4-\delta}
> }
> \]
> for some fixed `delta>0`, where only pairs with
> \[
> (l_1m_1,l_2m_2)<P^{1/6+o(1)}
> \]
> remain.

Equivalently, a successful theorem must extract a fixed cross-modulus power from **almost-coprime balanced product pairs**. Large common-divisor pairs no longer need new technology.

---

## 9. Classification / scope

- Route214/G501 balanced packet and endpoint ledgers: **hostile-certified imported input**.
- G540/G541 second-moment target and no-current-full-family-match: **independent project inputs**.
- Exact lcm reciprocity (553.14)--(553.16): **proved lemma**.
- Fixed-adversarial-`A` gcd ledger (553.18)--(553.23): **proved lemma**.
- `M_G^off << P^3 G^(-3/2+o(1))`: **new proved component lemma**, independent hostile audit recommended.
- Fixed-power deletion `G>=P^(1/6+epsilon)` with `delta=3epsilon/2`: **new positive component reduction**.
- Fixed Type-II imbalance and large internal-gcd reductions: **proved source-legal/elementary component reductions**.
- Full balanced I30 aggregate below `P^(15/8)`: **OPEN**.
- Binary Goldbach conjecture: **OPEN**.

## Infrastructure note

The G553 task packet explicitly forbids Git, Python, and the Python LWS CLI while those components are under repair. A single legacy bind attempt made before reading that packet failed with `unknown child dispatch`; it was not retried. The work proceeded in native Local Shell MCP Goal mode. `RESULT.md` is to be frozen and SHA-256 hashed with PowerShell only. LWS registry completion is therefore deferred per the task packet rather than falsely reported as complete.
