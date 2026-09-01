# G718 BLIND PROVISIONAL — M2 near-primitive composite common-frequency state collapse

Date: 2026-09-01 (+08:00)
Status: **STRICT-BLIND PROVISIONAL.** Written before reading `outputs/G696`, `outputs/G712`, or Route365.

## 0. Blind inputs actually used

Allowed hostile-certified/project inputs used before this freeze:

- Route194: exact near-primitive conductor decomposition `q=sR`, with lift coefficient `chi*(s)/phi(s)` and no surviving `mu(s)` lift sign;
- Route206/G478: polylog compression of `s`, retaining the exact `chi*(s)/phi(s)` twist and `(h,s)=1`;
- Route201/237/243/249 and strict-blind repair G571: exact primitive divisor-projector, small-projector compression, corrected numerator/h-coprimality descent, and common-frequency map;
- Route358 only as a certified scope guardrail that composite near-primitive conductors remain genuinely relevant; no Route365/G712/G696 content was read.

No external analytic theorem is used positively below. The new claims are exact algebra/state classification plus a finite diagnostic check.

Goldbach remains OPEN.

---

## 1. Exact combined conductor/projector/descendant coordinates

Use distinct notation to avoid the overloaded `r` of earlier routes.

Let

- `q` be the physical squarefree modulus, `q~Q`;
- `R` be the true primitive character conductor, with exact near-primitive lift
  \[
  q=sR,\qquad s\le (\log N)^B,
  \]
  after Route206 compression;
- `m` be the primitive divisor-projector quotient inside `R`;
- after the exact numerator-gcd descent and the corrected `h`-coprimality expansion, write
  \[
  \boxed{R=a t c m D},\qquad \boxed{q=s a t c m D},
  \]
  where `a` is the target-gcd factor, `t` the numerator descent factor, `c` the corrected h-coprimality divisor, and `D` the final reduced incidence modulus;
- write
  \[
  h=tcy,
  \]
  and note that squarefreeness gives pairwise coprimality of the displayed conductor factors. Since `(s,R)=1`, the inherited lift mask becomes exactly
  \[
  (h,s)=1\iff(y,s)=1.
  \]

The no-lift corrected Route249/G571 phase on this layer is
\[
 e_D\!\left((N/a)y\,\overline{m u}\right),
 \qquad u=p_1p_2.
\]
The lift twist `chi*(s)` inserts `s` in the inverse argument, hence the exact lifted additive phase is
\[
\boxed{
 e_D\!\left((N/a)y\,\overline{s m u}\right)
}
\tag{718.1}
\]
with the `(y,s)=1` mask retained.

Classification: **proved algebra from the exact hostile-certified identities.**

---

## 2. Exact CRT-Fourier transform of the lift mask

Let
\[
A\equiv (N/a)\overline{s m u}\pmod D,
\qquad (D,s)=1.
\]
The periodic function
\[
f(y)=1_{(y,s)=1}e_D(Ay)
\]
has period `Ds`. Its exact finite Fourier transform is
\[
\boxed{
\widehat f(k)
=D\,1_{\,k\equiv As\ (D)}\,c_s(k),
}
\tag{718.2}
\]
where `c_s(k)` is the Ramanujan sum. Since
\[
As\equiv (N/a)\overline{m u}\pmod D,
\]
the lift cancels from the Poisson congruence:
\[
\boxed{
D\mid N/a-mku.
}
\tag{718.3}
\]

The y-length is `H/(tc)` and the Fourier period is `Ds`, so the material dual scale is
\[
|k|\asymp \frac{Dstc}{H}.
\]
Define exactly
\[
\boxed{j=amk.}
\tag{718.4}
\]
Then, because `q=s a t c mD`,
\[
\frac{Hk}{Dstc}=\frac{Hj}{q},
\]
so every lift/projector/descendant state lies on the same physical common-frequency scale
\[
\boxed{|j|\asymp J:=Q/H}
\]
(up to the inherited polylog/subpower collar), and (718.3) becomes
\[
\boxed{aD\mid N-ju.}
\tag{718.5}
\]

**Key point:** the correct common frequency is still `j=amk`; it is **not** `asmk`. The retained `(h,s)=1` mask and the exact lift twist are what remove `s` from the congruence.

Classification: **proved lemma.**

---

## 3. All gcd states and one-count recovery

Set
\[
\widetilde R:=R/(tc)=amD,
\qquad
\widetilde q:=q/(tc)=samD.
\]
The congruence (718.3), together with the inherited unit support, implies
\[
(D,k)=1.
\]
Hence
\[
\boxed{(\widetilde R,j)=am.}
\tag{718.6}
\]
As in G571, the target gcd is
\[
\boxed{a=(\widetilde R,N),}
\tag{718.7}
\]
so within every exact `(s,t,c)` layer
\[
\boxed{
m=\frac{(\widetilde R,j)}{(\widetilde R,N)},
\qquad
D=\frac{\widetilde R}{(\widetilde R,j)}.
}
\tag{718.8}
\]
Thus the divisor-projector quotient is not an independent summation state after common-frequency reindexing.

The lift produces one additional exact gcd state
\[
\boxed{g:=(s,k)=(s,j)}
\tag{718.9}
\]
because `(s,am)=1`. Put
\[
\boxed{v:=s/g.}
\tag{718.10}
\]
Then `(v,k)=1`, and the physical reduced gcd is
\[
\boxed{(\widetilde q,j)=amg.}
\tag{718.11}
\]
Therefore
\[
\boxed{
\frac{\widetilde q}{(\widetilde q,j)}=vD.
}
\tag{718.12}
\]

This yields three distinct objects which must not be conflated:

1. `D`: the **true incidence modulus** in `D | N/a-mku`;
2. `v=s/(s,j)`: the **passive lift cofactor**, carried only by the lift/Ramanujan weight;
3. `vD=q/(tc,(q/(tc),j))`: the **physical reduced modulus** after common-gcd removal.

Only `D`, not `vD`, divides `N/a-mku` in the exact Poisson state.

Within a fixed exact conductor state `s=q/R` and exact `(t,c)` layer, the tuple `(a,m,D,g,v)` is uniquely recovered from `(R,q,N,j)`. There is no hidden divisor-family multiplicity.

Classification: **proved one-count state collapse.**

---

## 4. Exact lift Ramanujan weight

For squarefree `s`, with `g=(s,k)` and `v=s/g`,
\[
\boxed{c_s(k)=\mu(v)\phi(g).}
\tag{718.13}
\]
Since `phi(s)=phi(g)phi(v)`,
\[
\boxed{
\frac{c_s(k)}{\phi(s)}=\frac{\mu(v)}{\phi(v)}.
}
\tag{718.14}
\]
Thus the lift coprimality expansion also collapses exactly to the single gcd cofactor `v`; no sum over divisors of `s` remains after the CRT-Fourier transform.

Combining the Route571 repaired sign with the lift factor, the schematic post-Poisson state coefficient is
\[
\boxed{
\frac{H}{tc}\,
\frac{1}{s}\,
\mu(t)\frac{\mu(amD)}{\phi(m)}
\frac{\mu(v)}{\phi(v)}
}
\tag{718.15}
\]
up to the inherited smooth/tensor/unit localizers. Equivalently, using pairwise coprimality,
\[
\frac{H}{tcs}\,
\mu(t)\mu(aD)
\frac{\mu(mv)}{\phi(m)\phi(v)}.
\]
No `mu(s)` sign is introduced: the physical lift Möbius sign was already exactly canceled in the induced Gauss identity. The `mu(v)` in (718.14) is a new **Ramanujan-state sign**, and may not be reinterpreted as the old lift sign.

Classification: **proved sign/weight ledger.**

---

## 5. Reduced-modulus types

The exact state space separates naturally into the following mutually exclusive reduced states.

### Type P0: `D=1`

Then the incidence is tautological after the target descent. This is the deep reduced-modulus-one/principal face. In the centered projector below it contributes zero. Route243/G571 already classify the complete deep zero/principal face as power-small, but it must remain explicit in the exact ledger.

### Type P1: `D>1` prime

This is the prime reduced-incidence benchmark. It is the source of the G679 prime-boundary picture on the primitive/lift-trivial main face, but prime sparsity does not cover the full near-primitive family.

### Type PC: `D>1` squarefree composite

This is the genuine composite reduced-incidence state. It has no prime-family `1/log Q` sparsity and remains the hard Titchmarsh/large-prime-factor object.

Independently of P0/P1/PC, the lift state is

- `v=1`: all lift primes divide the common frequency (`g=s`), so the physical reduced modulus equals `D`;
- `v>1`: nontrivial passive lift cofactor; physical reduced modulus is `vD`, but the divisor incidence is still only modulo `D` and the exact weight is `mu(v)/phi(v)`.

Thus a composite physical reduced modulus `vD` need not mean a composite **incidence** modulus. Any argument that replaces `D` by `vD` in the divisibility condition is false.

Classification: **proved exhaustive structural classification.**

---

## 6. Exact principal baseline and centered divisor projector

On the exact reduced support of (718.3),
\[
(D,N/a)=1,
\qquad
(D,mku)=1.
\]
Therefore multiplicative detection modulo `D` gives the identity
\[
\boxed{
1_{D\mid N/a-mku}
=\frac1{\phi(D)}
\sum_{\psi\bmod D}
\psi(N/a)\overline{\psi(mku)}.
}
\tag{718.16}
\]
The principal character contribution is exactly
\[
\boxed{B_D=\frac1{\phi(D)}}
\tag{718.17}
\]
on this unit state (with the inherited unit mask written explicitly off the exact support).

Hence the exact centered divisor projector is
\[
\boxed{
\mathcal P_D^{\circ}(N/a;m,k,u)
:=
1_{D\mid N/a-mku}-\frac1{\phi(D)}
}
\tag{718.18}
\]
on the exact unit support, or globally
\[
\boxed{
1_{(D,(N/a)mku)=1}
\left(
1_{D\mid N/a-mku}-\frac1{\phi(D)}
\right).
}
\tag{718.19}
\]
Equivalently,
\[
\mathcal P_D^{\circ}
=\frac1{\phi(D)}
\sum_{\substack{\psi\bmod D\\\psi\ne\psi_0}}
\psi(N/a)\overline{\psi(mku)}.
\tag{718.20}
\]
For `D=1`, (718.18) is identically zero, so the reduced-modulus-one state is purely principal.

For composite `D`, the sum in (718.20) includes imprimitive nonprincipal characters. That is not an error: (718.18) is the exact centered **divisibility** projector. A further primitive-conductor decomposition of (718.20) is another exact coordinate change and must not be silently treated as extra cancellation.

Classification: **proved exact baseline/centering identity.**

---

## 7. What the blind derivation does and does not prove

The exact near-primitive composite common-frequency state is therefore indexed one-count by
\[
\boxed{(s,t,c;a,m,D;g,v;j,u)}
\]
with
\[
q=satcmD,\qquad j=amk,\qquad g=(s,j),\qquad v=s/g,
\]
\[
(D,k)=1,\qquad aD\mid N-ju,\qquad |j|\asymp Q/H.
\]
The two divisor-lattice expansions — the primitive divisor projector and the lift coprimality expansion — both collapse to exact gcd states after common-frequency Poisson. This removes bookkeeping multiplicity but does **not** produce cancellation on the composite `D` family.

The remaining analytic object is the signed/localized sum of
\[
\frac{\mu(v)}{\phi(v)}
\frac{\mu(m)}{\phi(m)}
\mu(t)\mu(aD)
\mathcal P_D^{\circ}(N/a;m,k,p_1p_2),
\]
with the exact `1/(tcs)` Poisson/lift weight and all physical one-count localizers retained before positivity.

Absolute divisor switching on squarefree composite `D~Q^{1-o(1)}` gives at best a divisor-function/subpower count and does not supply the missing logarithm. Prime sparsity is only a subfamily mechanism. Therefore the full composite centered covariance remains **OPEN**.

No whole M2 deletion is obtained. Goldbach remains OPEN.

---

## 8. Finite diagnostic

A local exact checker (not a proof) tested 277 squarefree/coprime `(s,R,m,D,N,u)` configurations and verified:

- the CRT-Fourier identity (718.2);
- cancellation of `s` from the Poisson congruence;
- `(R,j)=m` on the primitive main layer;
- `(sR,j)=m(s,j)`;
- `c_s(k)/phi(s)=mu(v)/phi(v)`.

Output:

```text
finite_fourier_cases 277 PASS
centered_baseline_sanity PASS
```

## Blind provisional verdict

\[
\boxed{\textbf{PASS for exact composite-state collapse / NO analytic closure.}}
\]

The strict blind phase finds a precise one-count state reduction and exact centered divisor projector, but no theorem yielding the required extra logarithm on unrestricted composite `D`.

**Goldbach remains OPEN.**
