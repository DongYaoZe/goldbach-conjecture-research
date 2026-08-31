# G588 RESULT — blind hostile PASS for G583's explicit central-share U1 log normalization, with scope confirmation

Date: 2026-08-31
Durable child: `goldbach-g588-260831`

## Verdict

\[
\boxed{\textbf{PASS within G583's stated concrete central-share scope.}}
\]

G588 independently rebuilt a fully numerical Route125/216 U1 transition log normalization under a strict blindness fence, froze it, and only then read G583 and Routes257/259/260.

The blind construction was deliberately conservative and obtained

\[
\mathcal T_{\rm cent}(Z)
\ll
N Z^{-1/4}L^{52}+N^{1-c_\beta},
\qquad L=\log N,
\tag{588.1}
\]

on a fixed constant-share central packet. For a residual restricted to a deterministic one-count product of `J` primes in prescribed fixed positive-power windows it obtained

\[
\mathcal T_{J,\rm cent}(Z)
\ll_J
N Z^{-1/4}L^{51-J}+N^{1-c_\beta},
\tag{588.2}
\]

so `J=53` was an explicit sufficient blind value.

The more important blind finding was a scope guardrail:

\[
\boxed{
\text{a concrete central additive-share normalization is only a subset of the maintained polylog-macroscopic Route125/216 packet.}
}
\tag{588.3}
\]

After the provisional was frozen, G583's sharper implementation was audited. Its improvements over the blind `52` are source-legal: it replaces the crude frequency cardinality and worst-case Abel costs by the actual `C^{12}` Poisson decay and a weighted Stieltjes/Abel moment. Consequently G588 accepts G583's tighter numerical ledger

\[
\boxed{C_{0,\mathrm{G583}}=8}
\tag{588.4}
\]

on G583's explicit convention

\[
AB\ge N/L^8,
\qquad
MF\ge N/L^8,
\tag{588.5}
\]

and accepts the prescribed-J refinement

\[
\boxed{
\mathcal T_J(Z)\ll_J NZ^{-1/4}L^{7-J}+N^{1-c_\beta}.
}
\tag{588.6}
\]

Thus on that concrete share,

\[
J=8\Rightarrow O(N/L),
\qquad
\boxed{J=9\Rightarrow O(N/L^2)=o(N/L)}.
\tag{588.7}
\]

However, neither G583 nor G588 proves that `C0=8` or `J=9` is the numerical threshold for the **whole maintained Route242 transition component**. Route257, Route259 and Route260 all preserve this limitation correctly. Their scope handling therefore also passes G588's hostile audit.

Goldbach remains OPEN.

---

## 1. Blindness / independence certificate

Before freezing the blind provisional, G588 did **not** read:

- `outputs/G583`;
- Route257;
- Route259;
- Route260;
- any synthesis derived from them.

The independent source packet consisted of Route125/135/200/205/213/216/239/242, allowed earlier audits G301/G484/G506/G527/G528/G550/G557, and primary Irving/Fouvry--Shparlinski sources.

The blind file

`outputs/G588/PROVISIONAL.md`

was made read-only before unblinding. Its SHA-256 is

`FD4492E8BD1654DE374E72A67A0A125191A499BB28B403432948E0C8A16B46BC`.

Thus agreement with G583's scope diagnosis is genuinely independent.

---

## 2. Exact transition power

On a compact strict substrip of

\[
9/16<\beta<7/12
\]

put

\[
\lambda=2\beta-1,
\qquad
\nu=3/2-2\beta,
\qquad
\lambda+\nu=1/2.
\]

The transition anatomy is

\[
q=pr,
\qquad
R=N^\lambda Z\asymp r,
\qquad
G=N^\nu/Z\asymp p,
\]

where `p` is the unique giant prime and `r` is arbitrary squarefree.

With Irving variables

\[
L_I=R,\quad M_I=G,\quad Q_I=P=N^\beta,
\]

and `rho=lambda+delta`, the critical Route205 branch is exactly

\[
E_2
=\frac\beta2+\frac34-\frac\rho4
=1-\frac\delta4.
\]

Hence

\[
\boxed{\text{binding power}=NZ^{-1/4}.}
\tag{588.8}
\]

All other branches retain fixed power saving on the compact beta strip and do not determine the equality logarithmic exponent.

---

## 3. Primary-source log audit

G588 directly archived and read:

### Irving
A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2.

- archive SHA-256: `4D845EB908844A157488A02B610521381B1CE4B3638F2C26CFA861AA4B2775B5`;
- extracted TeX SHA-256: `23B836B587BC53733BAA04A97F37615CF9C96AD5095E58E7E00642F9CA2F4C8E`.

### Fouvry--Shparlinski
E. Fouvry and I. E. Shparlinski, *On a ternary quadratic form over primes*, Acta Arith. 150.3 (2011), Lemma 2.1.

- PDF SHA-256: `DFF49B00D5E506A73ECFEAB2FD4AB3CCFDC8ED6F5774C939538EBFEDAE707CFF`;
- text SHA-256: `EE518550A217E35647E0A74E8B1DCC57ACA96C1B70573013E2D4626E420F9BF6`.

The exact Fouvry--Shparlinski square-root term is

\[
\tau(c)\tau((b,c))\log(2c)c^{1/2}.
\tag{588.9}
\]

After Irving's square root this gives one completion half-log. For unrestricted squarefree residuals, the first moment of `tau(r)` contributes one additional log, so the binding source cost is

\[
L^{3/2}.
\tag{588.10}
\]

For a prescribed J-prime residual, `tau(r)=2^J` is constant and the source cost is only

\[
L^{1/2}.
\tag{588.11}
\]

Irving's critical numerator-gcd support-removal has reciprocal weights

\[
u^{-5/4}v^{-3/2},
\]

which are absolutely summable. Route125's original gcd aggregation is likewise absolutely convergent against `g^{-9/5}` / `g^{-15/8}`. Thus no binding logarithmic gcd budget is needed.

---

## 4. Grouped Vaughan coefficient

The complete live asymmetric Vaughan B packet may be grouped before any internal Type-II/III subdivision:

\[
B(n)=\sum_{dmk=n\atop d\le P^{2/5},\,m\le P^{5/8}}
\mu(d)\Lambda(m).
\]

Exactly,

\[
|B(n)|\le\tau(n)\log n.
\]

Since

\[
\tau(n)^2\le d_4(n),
\qquad
\sum_{n\le x}d_4(n)\ll x(1+\log x)^3,
\]

one obtains the numerical weighted-modulus norm

\[
\boxed{
\|B\|_2\ll P^{1/2}L^{5/2}.
}
\tag{588.12}
\]

This `+5/2` is common to the blind reconstruction and G583.

---

## 5. Why G583 improves the blind 52 to 8

The blind provisional intentionally paid

\[
B_{dyad}=8,\qquad
B_{freq}=8,\qquad
B_{sep}=32,\qquad
B_{gcd}=0,
\]

giving

\[
3/2+5/2+8+8+32=52.
\]

These are safe but deliberately crude envelopes.

G583 makes two sharper choices that G588 hostile-checks successfully.

### 5.1 Explicit four-variable dyadic partition

G583 defines a concrete `C^{12}` polynomial smoothstep and

\[
w(x)=\chi(x)-\chi(2x).
\]

It is nonnegative, supported on `[1/2,2]`, and the multiplicative sum telescopes exactly to one. For `1<=x<=N`, at most

\[
\lceil\log_2N\rceil+3\le2L
\]

indices occur for large L. Only the four lifted variables `a,b,m,f` need restoring because the Vaughan B piece is grouped before internal subdivision and transition Z-dyads sum geometrically.

Hence

\[
\boxed{B_{dyad}=4.}
\tag{588.13}
\]

### 5.2 Weighted Poisson/Abel moment

G583 uses

\[
|c_h|\ll(1+|h|/H)^{-12}
\]

and the reciprocity factor has three-variable normalized derivative growth at most

\[
(1+|h|/H)^3.
\]

Therefore

\[
H^{-1}\sum_h|c_h|(1+|h|/H)^3\ll1.
\tag{588.14}
\]

There is no need to pay material-frequency cardinality `L^4` or `L^8`. With the explicit core `|h|<=HL^4`, the tail satisfies

\[
12-3-1=8,
\qquad
(L^4)^{-8}=L^{-32}.
\tag{588.15}
\]

Likewise, after extracting the single Route125 lift log, the normalized log quotient has bounded scale-invariant variation on G583's share convention. Repeated Abel transfer therefore has absolute Stieltjes mass rather than an extra log power.

Thus

\[
\boxed{B_{freq}=B_{sep}=0.}
\tag{588.16}
\]

This is the substantive reason G583's `8` is stronger than the blind `52`; it is not hidden use of `N^\varepsilon`.

---

## 6. Accepted G583 numerical ledger

On G583's concrete central convention

\[
AB,MF\ge N/L^8,
\]

one has `log(mf)>=L/2` for large N and the Route125 lift contributes one positive log. The unique giant-prime pair density contributes one negative log after Irving's square root. These cancel in the binding ledger.

Therefore the unrestricted critical exponent is

\[
\boxed{
\frac12
+1
+\frac52
+4
+1-1
=8.
}
\tag{588.17}
\]

The terms are respectively:

1. F-S completion half-log;
2. unrestricted residual `tau(r)` first moment;
3. grouped Vaughan L2 norm;
4. four dyadic lifted variables;
5. Route125 lift;
6. giant-prime density.

Hence

\[
\boxed{
\mathcal T_{trans}(Z)\ll NZ^{-1/4}L^8+N^{1-c_\beta}.
}
\tag{588.18}
\]

For an exactly J-prime residual in prescribed macroscopic windows, the residual divisor-moment `+1` disappears and the support density contributes `-J`, yielding

\[
\boxed{
C_J=7-J.
}
\tag{588.19}
\]

Thus

\[
C_8=-1,
\qquad
C_9=-2.
\]

So the direct G583 threshold is

\[
\boxed{J_{min}=9}
\]

for that prescribed structural component and concrete share.

---

## 7. Coverage audit

This is the key scope guardrail and independently agrees with G583/Route257.

G583 freezes

\[
AB,MF\ge N/L^8.
\]

Earlier maintained Route125/216 ancestry uses a polylog-macroscopic convention with an unspecified fixed logarithmic share exponent. It does not establish that every maintained transition cell satisfies the specific exponent 8, nor that excluded thinner logarithmic shares have already been deleted with the same numerical budget.

Therefore

\[
\boxed{
C_0=8\text{ is not currently a certified numerical }C_0\text{ for the whole maintained Route242 component.}
}
\tag{588.20}
\]

A cell with normalized share `L^{-12}`, for example, is compatible with a maintained `L^{-C}` convention when `C>=12` but fails G583's `L^{-8}` cut. Its derivative/share ledger must be audited separately before importing `8`.

The prescribed-J result has a second scope restriction: arbitrary squarefree residuals are not forced to be products of J primes in prescribed fixed power windows. Thus the `L^{-J}` support gain is a component gain, not a cover of the unrestricted transition residual family.

---

## 8. PASS / scope table

| Item | G588 verdict |
|---|---|
| transition power `NZ^{-1/4}` | **PASS** |
| literal F-S completion logarithm | **PASS, primary-source checked** |
| unrestricted source log `L^{3/2}` | **PASS** |
| prescribed-J source log `L^{1/2}` | **PASS** |
| grouped Vaughan norm `P^{1/2}L^{5/2}` | **PASS** |
| Route125 gcd log cost | **0 / PASS** |
| Irving numerator-gcd critical log cost | **0 / PASS** |
| G583 C12 dyadic partition | **PASS** |
| G583 `B_dyad=4` | **PASS** |
| G583 weighted material family `B_freq=0` | **PASS** |
| G583 direct Abel `B_sep=0` | **PASS** |
| giant-prime density cancels one Route125 lift log | **PASS** |
| G583 `C0=8` on `AB,MF>=N/L^8` | **PASS** |
| prescribed-J exponent `7-J` | **PASS** |
| direct threshold `J=9` on that component | **PASS** |
| `C0=8` covers whole maintained Route242 packet | **NO / not proved** |
| `J=9` is whole-Route242 numerical threshold | **NO / not proved** |
| Route257 scope warning | **PASS** |
| Route259/260 maintained scope | **PASS** |
| unrestricted equality residual family | **OPEN** |
| Goldbach | **OPEN** |

---

## 9. Reproducibility

`outputs/G588/checker.py` verifies exact arithmetic and finite guardrails. Latest run reports:

```
TRANSITION_RATIONAL_IDENTITIES=PASS
BLIND_EXPLICIT_C0= 52
BLIND_PRESCRIBED_EXP_J53= -2
G583_C0_CHECK= 8
G583_J8_EXP= -1
G583_J9_EXP= -2
G583_FREQ_TAIL_EXP=-32
CENTRAL_SHARE_SCOPE_DIAGNOSTIC=PASS
ALL_ASSERTIONS_PASSED
```

The checker also finite-tests the dyadic telescoping identity. Computation is only a sanity check; theorem statements above are proved/source-dependent as explicitly classified.

## Final classification

\[
\boxed{
\textbf{G583: PASS as a concrete central-share numerical normalization.}
}
\]

\[
\boxed{
\textbf{Whole maintained Route242 numerical C0/J threshold: still symbolic/open pending full share coverage.}
}
\]

Route257/259/260 already preserve exactly this distinction, so no parent repair is required.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
