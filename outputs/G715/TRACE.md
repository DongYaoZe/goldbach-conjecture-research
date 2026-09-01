# G715 TRACE — hostile algebra/source audit of G708 / Route362

Date: 2026-08-31  
Durable child: `goldbach-g715-260831`  
Logical session: `s_83df34792a549d45c7acb752`  
Owned write scope: `outputs/G715` only.

## T00 — protocol / task

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G715.md`, SHA-256 `0b9fa66f447f98a1d7bbec8fdffe5d2ef48f252c65eff36ba13d90a07e0f9145`.

Task: line-by-line hostile audit of G708/Route362, including discriminant algebra, root multiplicity, divisor-pair reconstruction/progression step, `lambda=mu*1_square` degeneracy, hidden family/square-root multiplicities, and a fresh primary-source search across quadratic-root / binary quadratic form / half-integral Kuznetsov / square-sieve technology.

No strict-blind fence was declared. Frozen G708 and certified upstream sources were therefore legal inputs. No target averaging is used positively. No Lean/lake and no push.

A new Goal session was started and bound successfully:

```text
goldbach-g715-260831 session=s_83df34792a549d45c7acb752
```

## T01 — project inputs

Read:

- frozen `outputs/G708/RESULT.md`, SHA-256 `d76b1e6d9966d6664f689048d2e0ff0d8448c9305d2b0b7df06528b2c2419994`;
- frozen `outputs/G708/TRACE.md`, SHA-256 `da03ff9da743fb989839b05cc0d09282a64302fbc14aaff9e27f21780aa2cd9d`;
- `synthesis/PARENT_ROUTE_362_candidate_H4_quadratic_discriminant.md`, SHA-256 `c1c87b4dc72786440e3db5f558420db233a733dc6aa95517c09864151ac69342`;
- hostile-certified Route345, SHA-256 `49c2f29c4a63a59a6e6c536c019226a400730e0078c98f7e3a7eac686cda04ef`;
- strict-blind-certified G685 RESULT, SHA-256 `b8e386ca3ad1c1644e97aa4ce9c7d4a1ef0b451792cbee59b96f83b38b271963`.

The primitive packet accepted for audit is

\[
E=gX,\quad E'=gX',\quad n=hY,\quad n'=hY',\quad r=ghs,
\]

with

\[
X'-X=ahs,\qquad Y'-Y=-kgs,
\]

\[
kgX+ahY=kgX'+ahY'=c_2,
\]

\[
XY'-X'Y=-c_2s,
\]

and exact primitive / squarefree / target selectors including

\[
(X,X')=(Y,Y')=(X,Y)=(X',Y')=1.
\]

Define

\[
M=XY'=En'/(gh),
\qquad
M+c_2s=X'Y.
\]

The exact retained sign is

\[
\mu(E)\mu(E')\mu(n)\mu(n')
=\lambda(M)\lambda(M+c_2s).
\]

## T02 — independent quadratic derivation

Set

\[
P=akgh.
\]

From `X'=X+ahs`, `Y'=M/X`, and the shifted endpoint equation,

\[
kg(X+ahs)+ah(M/X)=c_2.
\]

Multiply by `X`:

\[
kgX^2+(Ps-c_2)X+ahM=0.
\]

Discriminant:

\[
\Delta=(c_2-Ps)^2-4kg\,ahM=(c_2-Ps)^2-4PM.
\]

But

\[
kgX+ahY'=c_2-Ps,
\]

so

\[
\Delta=(kgX-ahY')^2.
\]

Thus G708's displayed quadratic and square discriminant were independently reproduced exactly.

## T03 — hostile converse check

Potential gap tested: a root of the bare quadratic need not automatically divide `M`.

On the inherited packet, however:

- `(a,E)=1` and `E=gX` imply `(a,X)=1`;
- `(E,n)=1` and `n=hY` imply `(X,h)=1`;
- hence `(X,ah)=1`.

Reducing the quadratic modulo `X` gives

\[
ahM\equiv0\pmod X,
\]

so `X|M`. Hence `Y'=M/X` is integral. Then

\[
X'=X+ahs,\qquad Y=Y'+kgs
\]

reconstruct the tuple uniquely for that root.

Conclusion: G708's converse is correct under its inherited-support qualification. Parent integration should make `(X,ah)=1` explicit if the quadratic is quoted independently of the packet.

## T04 — square-root / root multiplicity

Quadratic formula:

\[
X=(c_2-Ps+z)/(2kg),
\qquad
Y'=(c_2-Ps-z)/(2ah).
\]

Therefore `z` and `-z` are precisely the two algebraic quadratic roots. There is no second independent square-root family on top of the quadratic-root count. If `Delta=0` there is one root; otherwise there can be at most two positive integer roots before physical selectors.

Once one legal root is specified, all endpoints are unique. Thus the legal root sum is pointwise of cardinality at most 2.

Finite diagnostic (ephemeral Local Shell; not proof):

```text
cases 50787 max_roots 2 two_root_cases 18282
```

This deliberately included many algebraic configurations and confirmed the expected two-root ceiling.

## T05 — common-discriminant / reflection replay

Define

\[
C_-=c_2-Ps,\qquad C_+=c_2+Ps,\qquad z=kgX-ahY'.
\]

Direct substitution gave

\[
C_--z=2ahY',\quad C_-+z=2kgX,
\]

\[
C_+-z=2ahY,\quad C_++z=2kgX'.
\]

Hence

\[
C_-^2-z^2=4PM,
\]

\[
C_+^2-z^2=4P(M+c_2s).
\]

The product of all four linear factors is `(4P)^2 M(M+c_2s)`, so complete multiplicativity yields the exact four-Liouville identity in G708.

Same-slope differences are `2Ps`; cross-pair sums are `2c_2`. All signs checked.

## T06 — new conceptual hostile note: split quadratic form

The fundamental discriminant equation is

\[
C_-^2-z^2=4PM,
\]

or

\[
(C_--z)(C_-+z)=4PM.
\]

This is the split hyperbolic binary form `U^2-V^2`, of square discriminant. It is not a generic nonsplit/fundamental-discriminant binary quadratic form. Factoring it recovers the endpoint divisor pair exactly.

This does not refute Route362, whose value is the `O(1)` factor-switch and removal of the literal giant AP modulus from the theorem statement. It does block the informal inference “quadratic discriminant => generic class-group/closed-geodesic technology applies.”

## T07 — primitive divisor-pair / progression reconstruction

From

\[
M=XY',\qquad M+c_2s=X'Y,
\]

obtain

\[
X\mid M,\qquad X'\mid M+c_2s,\qquad X'=X+ahs.
\]

Modulo `g`, shifted endpoint equation gives

\[
ahY'\equiv c_2\pmod g.
\]

Since `(ah,g)=1`,

\[
M/X\equiv c_2(ah)^{-1}\pmod g.
\]

Hostile gcd checks:

- `(X,X')=1` is inherited;
- `E=gX` squarefree => `(g,X)=1`;
- `E'=gX'` squarefree => `(g,X')=1`.

First two divisibility conditions select one `M mod XX'`. Writing `M=M_0+tXX'`, the quotient `M/X` changes by `tX' mod g`; `(X',g)=1` gives exactly one `t mod g`. Thus one class modulo

\[
gXX'=EE'/g.
\]

Finite diagnostic:

```text
unique progression checks 29428
```

No hidden `phi(g)`, `tau(g)`, or root-family factor appeared.

## T08 — progression-scope repair

Two true but different one-dimensional coordinates were separated.

Route345/G685 physical same-side progression:

\[
M_\ell=M_0-(EE'/g)\ell,
\]

with `E,E'` held fixed and `k` varying in the allowed `h` residue class.

G708 auxiliary fixed-`(g,h,k,s)` endpoint lattice:

\[
X\mapsto X+ah,\qquad Y'\mapsto Y'-kg,
\]

which implies

\[
z\mapsto z+2P.
\]

Both are exact. They are not the same slice. Future literature matching must say which coordinate is being averaged and preserve the accompanying moving coefficient/support.

## T09 — `lambda = mu * 1_square` replay

Checked exact identity

\[
\lambda(n)=\sum_{d^2\mid n}\mu(n/d^2).
\]

C4 shape from G685:

\[
M=p^2AD,\qquad M+c_2s=q^2BC,
\]

with relevant squarefree/coprime factors.

For `mu(M/d^2)` to be nonzero, every exponent-two prime in `p^2` must be removed exactly once and no exponent-one prime from `AD` may enter `d`. Therefore `d=p` uniquely. Likewise `d=q` for the shifted argument.

Finite diagnostic:

```text
C4 square-divisor unique-survivor checks 1918
```

Thus the standard square-divisor expansion is algebraically degenerate on the certified support and creates no long bilinear variable.

## T10 — primary-source search: DFI quadratic roots

Primary author PDF cached and inspected:

- Duke--Friedlander--Iwaniec, *Weyl sums for quadratic roots*;
- SHA-256 `0501D04689C53B37B9D99D0E11A3B6FFCB3148F5D93B0E72AC36FD139A53FF7C`.

The theorem controls smooth modulus averages of

\[
W_h(D;c)=\sum_{b^2\equiv D\,(c)}e(hb/c)
\]

for fixed positive odd fundamental `D`, with explicit dependence on `h,D,Y`.

Correction/erratum also read:

- SHA-256 `226762478F5A70BBE594267E31F9CC9F5818C014687E3EB67CE5A62C5327AA0F`.

The correction changes a subsidiary square condition but states the main applications/conclusions remain valid. No DFI theorem is used positively in G715.

Mismatch with H4:

- integer equality-square versus congruence roots;
- moving/split square parameter rather than fixed fundamental `D`;
- no free smooth modulus average;
- physical Liouville and localizer weights move with the discriminant state.

## T11 — primary-source search: half-integral Kuznetsov / Kloosterman

### Andersen--Duke

Corrected current author PDF cached:

`3A3F50EF7526B782CC6637B4434F13CB5525684EB78F86C6C9E0FB94C58734A7`.

The relevant plus-space/half-integral Kloosterman theorems average the modulus `c` and have explicit fixed Fourier-index / discriminant factorization conditions. No exact H4 transform supplies their geometric side.

### Qihang Sun

Primary TeX cached/read:

`094AE192E01EF4E34921507074ECABBAF66BFC1D60B1737B6CEF5BF43468871D`.

The same-sign theorem states, for admissible half-integral multipliers,

\[
\sum_{N\mid c\le X} S(m,n,c,\nu)/c
\]

as exceptional-spectrum main terms plus an explicit uniform error involving `A_u(m,n)` and `X^(1/6)`.

Again this is a genuine Kloosterman-modulus average. G708 has no source-legal way to convert the equality-square packet to this family while retaining the physical Liouville sign.

## T12 — primary-source search: Salié sums

Louvel, *The first moment of Salié sums*, primary TeX:

`EF93CE1D375E7F7EA3765F2717B8C30A0A1E4D44D8E15327C06A57C023F7B2CE`.

The main theorem averages normalized Salié sums over `c ≡ 0 mod D`. In the exceptional quadratic-character / positive-square-shaped parameter regime it can have a linear main term; otherwise the displayed error is `X^(3/4+eps)`.

This is an important no-free-lunch warning: square-shaped half-integral spectral parameters can create a theta/exceptional main rather than cancellation. But no literal H4 specialization exists because H4 lacks the required free modulus average and fixed `m,n`.

## T13 — square / polynomial sieve audit

Checked current primary polynomial-sieve literature, including Bonolis--Pierce, *Application of a polynomial sieve: beyond separation of variables*.

Square/polynomial sieve technology counts ambient parameter values admitting a square/polynomial preimage through nonnegative sieve weights and character sums.

H4's equality-square selector is exactly equivalent to the already-populated endpoint family up to two roots. The natural unsaved H4 state count already lives on that thin set. Therefore a coefficient-blind square sieve can at best recover the coordinate's existing dimensional sparsity.

If absolute values are taken to enter a standard sieve, the Liouville pair is spent. A genuinely signed sieve would require new mixed Liouville x quadratic-character estimates with the moving physical kernel. No printed square-sieve theorem supplies that.

## T14 — current binary-form Liouville audit

Checked Yijie Diao's current primary theorem on Liouville/von Mangoldt values at random binary forms. Its strong Chowla conclusions hold for all but a logarithmically sparse exceptional set in **form coefficient space**.

The Route362 object is one prescribed structured split form / moving physical family at a fixed adversarial Goldbach target. There is no independent coefficient-cube average. Therefore the random-form theorem does not transfer.

## T15 — source verdict

No literal theorem attachment found in any requested family.

The missing theorem is still signed and aggregate. A future spectral route must first derive a theorem-legal modulus average without spending the Liouville sign or recreating the critical positive energy. It must also retain/subtract any theta/exceptional main term.

## T16 — final classification

PASS:

- quadratic equation;
- square discriminant;
- common-discriminant factors;
- linked shifts and fixed-target reflections;
- root multiplicity <=2;
- no extra `±sqrt` family;
- divisor-pair reconstruction;
- unique quotient lift;
- step `EE'/g`;
- C4 square-divisor collapse.

Repairs/guardrails:

1. converse explicitly uses inherited `(X,ah)=1` before `X|M`;
2. `z -> z+2P` is an auxiliary fixed-`(g,h,k,s)` lattice, not the Route345 physical `M` progression;
3. the discriminant form is split (`C_-^2-z^2`), so generic nonsplit quadratic-form rhetoric must be avoided.

Open:

- any fixed negative logarithmic saving for the exact signed physical discriminant aggregate;
- whole H4;
- binary Goldbach.

## T17 — intended final artifacts

Final G715-owned deliverables:

- `RESULT.md` — self-contained final audit;
- `TRACE.md` — this chronology;
- `RESULT.sha256` — frozen RESULT digest.

Primary source caches were used only during source verification and may be removed before final scope freeze because their hashes and theorem interfaces are recorded above.

No Lean/lake. No push.

## T18 — final freeze / validation / durable completion

- `RESULT.md` frozen read-only.
- Frozen RESULT SHA-256: `4D88F10BF5E6268E0F63C38BAA7D038935FBC772B26AD41493AF535121EE1F9F`.
- `RESULT.sha256` written and recomputed successfully.
- Final owned files: `RESULT.md`, `RESULT.sha256`, `TRACE.md` only; temporary primary-source caches removed after hashes/theorem details were recorded.
- UTF-8 validation: PASS.
- `git diff --check -- outputs/G715`: PASS.
- secret scan: no findings.
- LWS `child-complete` succeeded for `goldbach-g715-260831` with the frozen RESULT completion reference; durable status `completed`, legacy task state `COMPLETED`.

No Lean/lake. No push.
