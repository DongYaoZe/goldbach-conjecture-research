# G590 RESULT — blind hostile duplicate of the U1 nonzero-shift gcd collapse and two-prime sieve

Date: 2026-08-31  
Durable child: `goldbach-g590-260831`  
Logical session: `s_2810d72bf4941d1f833903c3`

**Classification:** `blind hostile PASS / proved structural lemmas / literature-dependent upper-sieve bound / sharpened local-factor uniformity / open final logarithm`. Binary Goldbach remains **OPEN**.

## Verdict

G590 independently reproduces the core G584 nonzero-shift reduction under the required strict blind fence and finds **no fatal flaw**. Before opening `outputs/G584`, G590 froze a read-only provisional with SHA-256

`5c057c8f467a47d033720f011f8fe155cc00b15aff14d37540822011d128b89c`.

The blind derivation proves, on the hostile-certified U1 equality geometry,

\[
R=H^2,\qquad RG=Q_0,\qquad HRG=P,
\]

that every bounded nonzero shift

\[
\boxed{h_2r_1p_1-h_1r_2p_2=k n},
\qquad k\ne0,
\tag{0.1}
\]

with `n~P` prime satisfies:

1. if
   \[
   g=(h_2r_1,h_1r_2),
   \]
   then
   \[
   \boxed{g\mid k};
   \tag{0.2}
   \]
2. the two giant primes are distinct:
   \[
   \boxed{p_1\ne p_2};
   \tag{0.3}
   \]
3. after writing
   \[
   A=\frac{h_2r_1}{g},\qquad B=\frac{h_1r_2}{g},\qquad C=\frac{k}{g}n,
   \]
   one has
   \[
   \boxed{(A,B)=1,\qquad (AB,C)=1}
   \tag{0.4}
   \]
   and the prime pair lies on the coprime two-linear-form family
   \[
   \boxed{Ap_1-Bp_2=C};
   \tag{0.5}
   \]
4. only the bounded common residual divisor is squared out of the Möbius sign; if
   \[
   d=(r_1,r_2)\mid k,\qquad r_1=du_1,\quad r_2=du_2,\quad(u_1,u_2)=1,
   \]
   then on squarefree support
   \[
   \boxed{\mu(r_1)\mu(r_2)=\mu(u_1)\mu(u_2)=\mu(u_1u_2)};
   \tag{0.6}
   \]
5. the coefficient-blind support of one fixed nonzero bounded shift and one fixed prime `n~P` is
   \[
   \boxed{
   \mathcal I_{n,k}^{\ne0}
   \ll_k
   \frac{P\log\log N}{(\log N)^2}.
   }
   \tag{0.7}
   \]

The last statement is a classical dimension-two Selberg **upper bound**, not a prime-pair asymptotic and not signed cancellation.

G590 also sharpens one part of G584. The local sieve factor can be written exactly, rather than only as `(loglog N)^{O(1)}`. For the two linear forms below,

\[
\boxed{
\mathfrak S(A,B,C)
=2C_2
\prod_{\substack{\ell\mid ABC\\\ell>2}}
\frac{\ell-1}{\ell-2}
\ll \log\log N,
}
\tag{0.8}
\]

where

\[
C_2=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right).
\]

Thus the iterated-log loss in the raw support theorem may be taken to be **one factor `O(loglog N)`** at this sieve stage, before inherited fixed logarithmic localization/restoration costs.

After unblinding, G584 agrees with every requested core statement. G590 therefore returns **PASS WITH A PRECISION STRENGTHENING**, not a repair.

This does **not** close the centered equality nucleus. Once the proportional `k=0` Gram is legally projected/compensated inside a physical dispersion identity, the nonzero-shift incidence already contributes the natural two-prime density `L^{-2}`. The remaining genuinely new input is still an additional fixed logarithmic saving while retaining the surviving residual Möbius signs and root-number/one-count structure before positivity.

Goldbach remains **OPEN**.

---

## 1. Blindness certificate and inherited equality geometry

The task imposed a strict blindness fence: before freezing a provisional, do not read `outputs/G584`, Route258, Route259, Route260, or syntheses derived from them.

G590 obeyed this fence. The blind phase used only:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G590.md`;
- task-permitted Route253 / G562--G575 ancestry;
- a directly inspected primary Selberg-sieve source.

The current Route253 synthesis contains a later one-sentence pointer saying that G584 gives a candidate refinement. That sentence was encountered passively because Route253 itself was explicitly permitted by the task; no mathematical content from the pointer was used. The entire derivation below was reconstructed from the pre-G584 equality incidence.

The blind result was then frozen as

`outputs/G590/PROVISIONAL.md`

with SHA-256

`5c057c8f467a47d033720f011f8fe155cc00b15aff14d37540822011d128b89c`

and made read-only before G584 was opened.

Only after that freeze were `outputs/G584/RESULT.md` and `TRACE.md` read. Routes258--260 were not needed and were not opened.

The inherited equality scales are

\[
Q_0=N^{1/2},\qquad
P=N^\beta,\qquad
H=N^{\beta-1/2},
\]

\[
R=N^{2\beta-1}=H^2,
\qquad
G=N^{3/2-2\beta},
\]

on a compact strict substrip

\[
\frac9{16}<\beta<\frac7{12}.
\]

They satisfy

\[
\boxed{R=H^2},\qquad
\boxed{RG=Q_0},\qquad
\boxed{HRG=P}.
\tag{1.1}
\]

The particularly important separation is

\[
\boxed{
\frac{G}{HR}=N^{3-5\beta}
\ge N^{1/12+o(1)}
}
\tag{1.2}
\]

at the hostile top endpoint, with a better fixed-power margin in the interior. Therefore every coefficient of size `O(HR)` is shorter than the giant-prime scale `G` by a fixed power.

G562/G575 give the centered bounded-shift incidence

\[
h_2r_1p_1-h_1r_2p_2=k n,
\tag{1.3}
\]

where `n~P` is prime, `p_i~G` are primes, `r_i~R` are squarefree residuals, and `0<|h_i|\ll H` on the actual material packet. The actual normalized support has `k=O(1)`; a deliberately enlarged polylogarithmic material localizer must pay its enlarged `k` family explicitly.

---

## 2. Exact nonzero-shift gcd collapse

Fix `k!=0` in (1.3) and put

\[
X_1=h_2r_1,\qquad X_2=h_1r_2,\qquad
 g=(X_1,X_2)>0.
\]

Then `g|kn`. By the equality scales,

\[
g\le \min(|X_1|,|X_2|)\ll HR<n
\]

by a fixed power. Since `n` is prime,

\[
(g,n)=1.
\]

Hence

\[
\boxed{g\mid k}.
\tag{2.1}
\]

This immediately implies

\[
(r_1,r_2)\mid k,\qquad (h_1,h_2)\mid k.
\tag{2.2}
\]

Thus the macroscopic proportional common factor that exists at `k=0` is impossible on a bounded nonzero shift.

**Classification:** `proved_lemma`.

---

## 3. Equal giant primes are impossible

Divide by `g` and write

\[
A=X_1/g,\qquad B=X_2/g,\qquad C=(k/g)n.
\]

Then

\[
Ap_1-Bp_2=C,\qquad(A,B)=1.
\tag{3.1}
\]

Suppose `p_1=p_2=p`. Then

\[
(A-B)p=(k/g)n.
\]

The physical giant prime satisfies `p~G<n~P`, so `p!=n`. Also `p>|k/g|` for every bounded shift once `N` is large. Hence primality would force `p|(k/g)`, impossible. Therefore

\[
\boxed{p_1\ne p_2}.
\tag{3.2}
\]

The same proof remains valid for any fixed polylogarithmic shift range because `G` exceeds every fixed polylogarithm by a fixed power.

**Classification:** `proved_lemma`.

---

## 4. Exact primitivity of the two-linear-form equation

The blind derivation yields a useful strengthening not displayed explicitly in G584:

\[
\boxed{(AB,C)=1}.
\tag{4.1}
\]

Indeed, suppose a prime `ell|A` and `ell|C`. Reducing (3.1) modulo `ell` gives

\[
B p_2\equiv0\pmod\ell.
\]

Since `(A,B)=1`, `ell` does not divide `B`, so `ell|p_2`, hence `ell=p_2`. But

\[
ell\le |A|\ll HR\ll G\asymp p_2,
\]

contradiction. The argument for a prime dividing `B` and `C` is symmetric.

This removes a possible hidden dimension-one local degeneration and makes the local singular-factor computation exact.

**Classification:** `proved_lemma`.

---

## 5. Coprime two-linear-form parametrization

Given one integer solution `(u_0,v_0)` of

\[
Au-Bv=C,
\]

all integer solutions are

\[
\boxed{
 p_1=u_0+B t,\qquad
 p_2=v_0+A t,
}
\tag{5.1}
\]

because `(A,B)=1`.

The physical dyadic prime box is contained in an interval in `t` of length

\[
T\ll
1+rac{G}{\max(|A|,|B|)}
\ll
1+rac{Gg}{\max(|h_2|r_1,|h_1|r_2)}.
\tag{5.2}
\]

There is one precision point in applying the sieve. The **actual intersection** of the two physical prime intervals can, in principle, be shorter than its natural coefficient scale. One should therefore not assert that this physical intersection itself always has fixed-power length. Instead choose the prime coordinate with slope `max(|A|,|B|)`, retain its full dyadic `~G` interval, and drop the second dyadic restriction. This enlarges the family and gives a containing parameter interval of natural length

\[
X\asymp \frac{G}{\max(|A|,|B|)}.
\tag{5.3}
\]

Since

\[
\max(|A|,|B|)\ll HR/g,
\]

(1.2) gives

\[
X\gg G/(HR)=N^{3-5\beta}
\tag{5.4}
\]

up to harmless constants. Hence

\[
\log X\asymp\log N
\]

uniformly on compact strict cells. The Selberg upper bound can be applied on this containing interval; the omitted physical restriction can only reduce the set of prime pairs.

This is a precision clarification of G584's parameter-length sentence, not a change to its bound.

**Classification:** `proved_lemma / interface precision`.

---

## 6. Exact local root count

For a prime `ell`, define

\[
\nu(\ell)
=
\#\left\{t\pmod\ell:
(u_0+B t)(v_0+A t)\equiv0\pmod\ell
\right\}.
\]

Using `(A,B)=1`, `(AB,C)=1`, and

\[
A u_0-B v_0=C,
\tag{6.1}
\]

one gets the exact formula

\[
\boxed{
\nu(\ell)=
\begin{cases}
1,&\ell\mid ABC,\\
2,&\ell\nmid ABC.
\end{cases}}
\tag{6.2}
\]

Proof:

- If `ell|A`, then `ell` does not divide `B C`; `p_2(t)=v_0+A t` is the nonzero constant `v_0 mod ell`, while `p_1(t)=u_0+B t` has one root. The case `ell|B` is symmetric.
- If `ell` divides neither `A` nor `B`, both forms have one root. Their roots coincide iff
  \[
  -u_0\bar B\equiv -v_0\bar A\pmod\ell,
  \]
  equivalently iff `A u_0-Bv_0=C` vanishes modulo `ell`.

### Parity

Actual giant primes are odd. Reducing (3.1) modulo `2`, if `A,B` are both odd then `C` is even; if they have opposite parity then `2|AB`; they cannot both be even because `(A,B)=1`. Thus

\[
\boxed{2\mid ABC},
\tag{6.3}
\]

so `nu(2)=1`. There is no parity singularity in the local upper-sieve model.

**Classification:** `proved_lemma`.

---

## 7. Exact singular factor and uniformity

The standard dimension-two local product attached to (6.2) is

\[
\mathfrak S(A,B,C)
=
\prod_\ell
\left(1-\frac{\nu(\ell)}\ell\right)
\left(1-\frac1\ell\right)^{-2}.
\tag{7.1}
\]

At `ell=2`, (6.3) gives the factor `2`. For odd generic primes `ell not|ABC`, the local factor is

\[
1-\frac1{(\ell-1)^2}.
\]

If `ell|ABC`, replacing `nu(ell)=2` by `nu(ell)=1` multiplies the generic factor by

\[
\frac{\ell-1}{\ell-2}.
\]

Therefore

\[
\boxed{
\mathfrak S(A,B,C)
=2C_2
\prod_{\substack{\ell\mid ABC\\\ell>2}}
\frac{\ell-1}{\ell-2}.
}
\tag{7.2}
\]

This is exact.

For uniformity, use

\[
\frac{\ell-1}{\ell-2}
=
\frac\ell{\ell-1}
\left(1+\frac1{\ell(\ell-2)}\right).
\tag{7.3}
\]

The second product over all odd primes converges absolutely. The first product over primes dividing `ABC` is the `m/phi(m)` factor of the squarefree kernel `m=rad(ABC)`, hence

\[
\prod_{\ell|ABC}\frac\ell{\ell-1}
\ll \log\log(3|ABC|).
\]

All variables here are polynomially bounded in `N`, and `C=(k/g)n` with bounded `k`. Hence

\[
\boxed{
\mathfrak S(A,B,C)\ll\log\log N
}
\tag{7.4}
\]

uniformly in the fixed adversarial target and all legal equality cells.

The large prime `n|C` contributes only

\[
\frac{n-1}{n-2}=1+O(P^{-1}),
\]

so the fixed prime-modulus coordinate introduces no singular-factor blowup.

This strengthens G584's stated `(loglog N)^{O(1)}` local bound to an explicit single `O(loglog N)` factor.

**Classification:** `proved_lemma`.

---

## 8. Classical two-prime upper sieve

Primary source inspected directly:

Robert C. Vaughan, *Math 571, Chapter 4: The Selberg Sieve*, 13 January 2025. Its general Selberg upper-bound setup and Example 5 (binary Goldbach) use exactly the dimension-two local-root model: one forbidden class at a target-dividing prime and two classes generically.

A reproducible child-owned copy is

`outputs/G590/sources/vaughan_selberg_sieve_2025.pdf`

with SHA-256

`8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

For squarefree `d`, CRT gives on the containing interval of length `X`

\[
\#\{t:d\mid (u_0+Bt)(v_0+At)\}
=
\frac{\nu(d)}d X+O(\nu(d)),
\tag{8.1}
\]

uniformly in the coefficients. Choose the sieve level to be a sufficiently small fixed power of `X`; by (5.4), this is also a fixed power of `N` and lies below the physical giant primes. The Selberg upper-bound sieve therefore gives

\[
\#\{t:\ p_1(t),p_2(t)\text{ are both physical primes}\}
\ll
\frac{X}{(\log X)^2}\mathfrak S(A,B,C).
\tag{8.2}
\]

Using (5.3), (7.4), and `log X~log N`, this becomes

\[
\boxed{
\#\{p_1,p_2\text{ for fixed }h_i,r_i,k,n\}
\ll
\frac{Gg}{\max(|h_2|r_1,|h_1|r_2)}
\frac{\log\log N}{(\log N)^2}.
}
\tag{8.3}
\]

This is a positive upper bound. It does not use, and therefore does not certify, any cancellation from `mu(r_1)mu(r_2)`.

**Classification:** `literature-dependent upper sieve + proved local geometry`.

---

## 9. Summing all h,r families

On fixed dyadic residual boxes `r_i~R`,

\[
\max(|h_2|r_1,|h_1|r_2)
\gg R\max(|h_1|,|h_2|).
\tag{9.1}
\]

For positive integers `a,b<=H`, the exact harmonic identity is

\[
\sum_{a,b\le H}\frac1{\max(a,b)}
=
\sum_{m\le H}\frac{2m-1}{m}
=
2H-H_H
\ll H.
\tag{9.2}
\]

Sign cells for `h_i` change only an absolute constant. Since `g|k`, bounded nonzero `k` implies `g=O_k(1)`. Thus (8.3) gives

\[
\begin{aligned}
\mathcal I_{n,k}^{\ne0}
&\ll_k
\frac{G\log\log N}{(\log N)^2}
\sum_{h_1,h_2}
\sum_{r_1,r_2\asymp R}
\frac1{R\max(|h_1|,|h_2|)}\\
&\ll_k
\frac{GRH\log\log N}{(\log N)^2}\\
&=
\boxed{
\frac{P\log\log N}{(\log N)^2}.
}
\tag{9.3}
\end{aligned}
\]

because `GRH=P`.

For the actual compact material packet there are only `O(1)` nonzero shifts, so summing all of them preserves (9.3). If a later localizer truly enlarges the shift range to `|k|<=(log N)^B`, its count and divisor factor must be restored explicitly; G590 does not relabel such a cost as an iterated logarithm.

**Classification:** `proved support bound` conditional only on the cited classical sieve input.

---

## 10. Residual Möbius sign survives the nonzero shift

Let

\[
d=(r_1,r_2).
\]

Then `d|g|k`. On squarefree residual support write

\[
r_1=d u_1,\qquad r_2=d u_2,\qquad(u_1,u_2)=1.
\]

Squarefreeness gives `(d,u_1u_2)=1`, so

\[
\mu(r_1)\mu(r_2)
=
\mu(d)^2\mu(u_1)\mu(u_2)
=
\boxed{\mu(u_1u_2)}.
\tag{10.1}
\]

Thus the only squared-away residual factor is a divisor of bounded `k`. The two macroscopic coprime residual variables retain their complete physical Möbius product sign.

This is the sharp contrast with the proportional zero shift, where the common macroscopic cofactor appears as `mu(s)^2` and no sign survives in that coordinate.

The positive sieve estimate (9.3) deliberately discards (10.1) and claims no cancellation from it. A future logarithmic improvement must preserve this sign before the first positivity step if it wants to monetize it.

**Classification:** `proved identity / sign-discipline PASS`.

---

## 11. Fixed-target legality

Everything above is pointwise in the fixed adversarial even Goldbach target `N`.

- No average over `N` is introduced.
- The character/incidence modulus `n~P` is treated at its actual value.
- The bounded shift `k` is treated at its actual value.
- The inherited smooth/gcd/one-count masks may only reduce the coefficient-blind support when their absolute value is bounded; G590 does not use them as a cancellation source.
- The exceptional target-forced layer `n|N` contains at most one prime `n>P>N^{1/2}` and is already lower-dimensional in the inherited equality architecture; no target average is needed for that cleanup.
- The local singular factor is uniform in `A,B,C`; the factor from the large `n|C` is `1+O(1/P)`.

Therefore the two-prime sieve reduction is legal for one fixed adversarial target.

**Classification:** `proved interface statement`.

---

## 12. Hostile comparison with G584

After the blind provisional was frozen, G584 was opened. Its frozen hashes are:

- `outputs/G584/RESULT.md`: `90593ea070cb4295c16f359d6e54232490a39136c8a8d76b98a634c5203c3a44`;
- `outputs/G584/TRACE.md`: `a9e334b398a6c1ff2bf84078d6609e9a80b23579e0a7e1b132dd145e8175a4db`.

The comparison is:

| Item | Blind G590 | G584 | G590 verdict |
|---|---|---|---|
| `g=(h2 r1,h1 r2)` divides nonzero `k` | proved | same | **PASS** |
| `p1 != p2` | proved | same | **PASS** |
| common residual gcd bounded by divisor of `k` | proved | same | **PASS** |
| macroscopic residual Möbius sign survives | proved exactly | same | **PASS** |
| coprime two-linear-form parametrization | proved | same | **PASS** |
| natural parameter scale `Gg/(R max |h|)` | proved with containing-interval precision | same power ledger | **PASS / precision clarification** |
| local exceptional singular factor | exact formula (7.2) | `(loglog N)^{O(1)}` | **STRENGTHENED** |
| uniform local-factor loss | `O(loglog N)` | iterated-log power | **STRENGTHENED** |
| total coefficient-blind support | `P loglog N/L^2` | `P/L^2 (loglog N)^{O(1)}` | **PASS / sharpened** |
| whole centered equality closure | not claimed | not claimed | **PASS** |
| need extra fixed log beyond sieve scale | yes | yes | **PASS** |

No discrepancy affecting G584's structural conclusion was found.

---

## 13. What this does and does not buy

G562/G575's zero shift is the proportional family

\[
p_1=p_2,\qquad
h_1=\sigma ad,\quad h_2=\sigma bd,\qquad
r_1=as,\quad r_2=bs.
\]

Its positive natural scale is `P` up to fixed logarithmic factors: only one giant prime remains, and the harmonic proportional-ratio family restores another logarithmic source. By contrast, `k!=0` forbids both effects:

- `p_1=p_2` is impossible;
- every common `(h,r)` factor divides bounded `k`.

The nonzero support therefore sits naturally at the two-prime scale `P/L^2`, now with explicit local loss only `O(loglog N)` at the sieve stage.

This is a **structural reduction**, not the missing cancellation theorem. The original centered target still needs a signed/root-number weighted estimate after the full proportional zero-shift projector has been implemented legally inside a physical dispersion identity. One cannot simply subtract a positive quadratic diagonal and declare the original linear packet small.

A clean successor target, for fixed prime `n~P` and bounded nonzero `k`, is

\[
\mathcal C_{n,k}
=
\sum_{(0.1)}
\mu(r_1)\mu(r_2)\,
\Omega_{n,k}(h_1,h_2,r_1,r_2,p_1,p_2),
\tag{13.1}
\]

where `Omega` retains the inherited one-count/smooth/gcd/root-number phase before positivity. The coefficient-blind support is (9.3). A sufficient genuinely new estimate is, after the inherited fixed-log restoration budget is explicitly charged,

\[
\boxed{
|\mathcal C_{n,k}|
\ll
P(\log N)^{-2-\delta}
}
\tag{13.2}
\]

for some fixed `delta>0`, uniformly in the exact equality packets. This asks only for one additional fixed logarithmic cancellation over the classical sieve scale.

Status of (13.2): **OPEN**.

---

## 14. Diagnostic checks

Finite checks were used only diagnostically.

A pure-Python exact checker verified:

- the equality exponent identities at `beta=9/16,23/40,7/12`;
- the exact harmonic identity (9.2);
- 1,890 local-root instances of (6.2) for randomly generated coprime triples satisfying `(AB,C)=1`;
- the exact exceptional/generic local-factor ratio `(ell-1)/(ell-2)`.

Output:

```text
equality exponent identities: PASS
harmonic pair identity: PASS
local root-count checks: 1890 PASS
singular-factor ratio identity: PASS
```

An initial version of the diagnostic tried to import optional `sympy`; that package is absent from the Local Shell environment, so the diagnostic exited immediately without project writes. It was rerun using only the Python standard library. No mathematical claim depends on either finite run.

---

## Final classification

| Claim | G590 verdict |
|---|---|
| strict blind protocol before provisional | **PASS** |
| frozen blind provisional | **YES; SHA-256 recorded** |
| `g|k` for `k!=0` | **PROVED** |
| `p1!=p2` | **PROVED** |
| `(AB,C)=1` | **PROVED; useful strengthening** |
| exact two-linear-form parametrization | **PROVED** |
| exact local root count | **PROVED** |
| exact local singular product | **PROVED** |
| singular product uniform bound | **`O(loglog N)`** |
| dimension-two upper sieve | **LITERATURE; primary checked directly** |
| total coefficient-blind nonzero support | **`O_k(P loglog N / log^2 N)`** |
| residual Möbius sign survival | **PROVED** |
| cancellation credited after positive sieve | **NONE** |
| fixed-target legality | **PASS** |
| G584 core structural result | **BLIND HOSTILE PASS** |
| whole U1 equality nucleus | **OPEN** |
| extra logarithmic signed covariance theorem | **OPEN** |
| Goldbach conjecture | **OPEN** |

## Provenance

Project inputs read before blind freeze:

- `00_RESEARCH_PROTOCOL.md`;
- `tasks/G590.md`;
- task-permitted Route253 / G562--G575 ancestry.

Primary positive source:

- Robert C. Vaughan, *Math 571, Chapter 4: The Selberg Sieve*, 13 January 2025, especially the general Selberg upper-bound framework and Example 5 (Goldbach/two-linear-form root counts). Child-cached PDF SHA-256: `8c4fbd674d0fe5daf8f9b88d8ded5dec530220b944daea10cb271095265b330a`.

Post-provisional comparison only:

- `outputs/G584/RESULT.md`, SHA-256 `90593ea070cb4295c16f359d6e54232490a39136c8a8d76b98a634c5203c3a44`;
- `outputs/G584/TRACE.md`, SHA-256 `a9e334b398a6c1ff2bf84078d6609e9a80b23579e0a7e1b132dd145e8175a4db`.

Routes258--260 were not needed and were not read.

No Lean/lake command was run. No push was performed.

**Binary Goldbach remains OPEN.**
