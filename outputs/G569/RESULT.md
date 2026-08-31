# G569 RESULT — close-product deletion and exact lcm double-Kloosterman reduction for the I30 central core

Date: 2026-08-31  
Durable child: `goldbach-g569-260831`

## Verdict

**Positive component reduction / sharper theorem target; no whole residual-central-second-moment deletion. Goldbach remains OPEN.**

Starting only from the hostile-certified Route214/G501 transformed Type-II packet, G569 proves a new fixed-power deletion inside the assigned small-cross-gcd central second moment and derives an exact product-sensitive lcm-completed coordinate for the remaining hard core.

The new unconditional deletion is:

> For every fixed `eta>0`, the exact product diagonal together with all off-diagonal pairs satisfying
> \[
> 0<|l_1m_1-l_2m_2|\le P^{3/4-\eta}
> \]
> contributes
> \[
> \boxed{
> \ll P^{11/4-\eta+o(1)}.
> }
> \]

Thus a successor theorem may restrict to the genuinely far-product sector

\[
\boxed{
|l_1m_1-l_2m_2|>P^{3/4-\eta}
}
\]

for any chosen fixed positive `eta`, while retaining

\[
(l_i,m_i)\le P^{1/8+o(1)},
\qquad
(l_1m_1,l_2m_2)\le P^{1/6+o(1)}.
\]

No estimate from G553 is used as an input theorem.

---

## 1. Certified starting object

The hostile-certified Route214/G501 balanced Type-II packet has

\[
W_C(A)
=
\sum_{l\sim P^{1/2}}
\sum_{m\sim P^{1/2}}
\alpha_l\beta_m e_C(A\overline{lm}),
\qquad C\asymp P,
\]

up to the inherited `P^{o(1)}` dyadic/localizer flexibility, with fixed divisor-bounded Type-II coefficient arrays independent of `C`. The critical second moment is

\[
\mathcal M(P;A)
=
\sum_{C\asymp P}|W_C(A)|^2.
\]

The desired whole-core target is

\[
\mathcal M(P;A)\ll P^{11/4-\delta}
\]

for some fixed `delta>0`.

The Goldbach target remains fixed and adversarial throughout; no target averaging is introduced.

---

## 2. A proved close-product lemma

Define

\[
n=lm,
\qquad
\gamma_n=\sum_{lm=n}\alpha_l\beta_m.
\]

Since the Type-II arrays are divisor-bounded and each integer has only `P^{o(1)}` relevant factorizations,

\[
|\gamma_n|\le P^{o(1)}.
\]

The exact product diagonal `n_1=n_2` contributes

\[
\ll P^{2+o(1)}.
\]

For `D>=1`, there are only `O(PD)` ordered product-value pairs `n_1,n_2\asymp P` with

\[
0<|n_1-n_2|\le D.
\]

Even paying the complete physical modulus family `C\asymp P` trivially therefore gives

\[
\boxed{
\mathcal M_{0<|n_1-n_2|\le D}
\ll P^{2+o(1)}(D+1).
}
\tag{2.1}
\]

Putting

\[
D=P^{3/4-\eta}
\]

for any fixed `eta>0` yields

\[
\boxed{
\mathcal M_{\rm close}
\ll P^{11/4-\eta+o(1)}.
}
\tag{2.2}
\]

This is an unconditional component theorem and is independent of the proposed G553 large-cross-gcd argument.

---

## 3. The internal-gcd `1/8` wall is an exact counting boundary

If

\[
(l,m)\asymp H,
\]

then the number of balanced factor pairs in that dyadic gcd block is

\[
\ll P^{1+o(1)}H^{-1}.
\]

Hence two internal-gcd blocks `H_1,H_2`, with the modulus family paid trivially, contribute at most

\[
\boxed{
P^{3+o(1)}(H_1H_2)^{-1}.
}
\tag{3.1}
\]

Therefore

\[
H_1H_2\ge P^{1/4+\eta}
\]

is already `P^{11/4-\eta+o(1)}`. The residual conditions

\[
H_i\le P^{1/8+o(1)}
\]

sit exactly at the boundary where elementary counting stops giving a fixed saving. This explains why the central `1/8` anatomy remains genuinely critical.

---

## 4. Cross gcd alone still misses the target

Write

\[
g=(n_1,n_2)\asymp G,
\qquad
n_1=ga,\quad n_2=gb,\quad(a,b)=1.
\]

Without importing G553, elementary counting gives only

\[
\#\{(n_1,n_2): (n_1,n_2)\asymp G\}
\ll P^{2+o(1)}G^{-1},
\]

and hence

\[
\mathcal M_G\ll P^{3+o(1)}G^{-1}.
\tag{4.1}
\]

At the top residual scale `G=P^{1/6}`, (4.1) is

\[
P^{17/6+o(1)},
\]

still above `P^{11/4}` by the fixed exponent

\[
\boxed{1/12}.
\]

So the assigned small-cross-gcd core really requires oscillation, not just divisor counting.

---

## 5. Exact lcm reciprocity

Let

\[
n_1=ga,\qquad n_2=gb,\qquad(a,b)=1,
\qquad
L=[n_1,n_2]=gab.
\]

On the Type-II inverse support `(C,n_1n_2)=1`, additive reciprocity gives the exact identity

\[
\boxed{
 e_C(A\overline{n_1})
 \overline{e_C(A\overline{n_2})}
 =
 e\!\left(\frac{A(b-a)}{CL}\right)
 e_L\!\left(A(a-b)\overline C\right).
}
\tag{5.1}
\]

Also

\[
\boxed{(a-b,ab)=1.}
\tag{5.2}
\]

Thus the product difference itself introduces no nonprimitive gcd against the two large coprime quotient factors. Any nonunit complication in the completed Kloosterman numerator comes from the inherited `A`-gcd and must be retained explicitly.

The archimedean factor in (5.1) has only `P^{o(1)}` smooth variation on the inherited Route214/G501 conductor scale and can be absorbed into the smooth modulus weight.

For a smooth `C\asymp P` localizer, Poisson completion modulo `L` produces complete Kloosterman sums and dual frequency length

\[
|k|\ll L/P\,P^{o(1)}\asymp P/G.
\]

This is the natural product-sensitive completion requested by G569.

---

## 6. Primitive `g=1`: exact coupled double-Kloosterman form

The primitive cross-gcd subfamily `g=1` is already compulsory for any whole-core deletion. There

\[
L=ab,\qquad a,b\asymp P,\qquad(a,b)=1,
\]

and CRT gives

\[
\boxed{
S(A(a-b),k;ab)
=
S(-A,k\overline b;a)
S(A,k\overline a;b).
}
\tag{6.1}
\]

The bars are taken modulo the opposite factor.

This is the key structural reduction of G569. It preserves both product factorizations instead of compressing them into one arbitrary product coefficient, but the price is a genuinely coupled family:

- the Kloosterman sum modulo `a` sees `\bar b`;
- the Kloosterman sum modulo `b` sees `\bar a`;
- the same dual frequency `k\asymp P` runs through both factors.

Consequently a future proof needs simultaneous cancellation in the `(a,b,k)` family rather than another one-modulus estimate followed by triangle inequality.

---

## 7. Published theorem-interface tests

### Irving

Irving's primary Type-II proof reaches the balanced `P^{15/8}` wall by fixing one factor and applying a positive second moment plus incomplete reciprocal Weil. Repeating that step cannot exploit the second product factorization.

### Bettin–Chandee

Their trilinear Kloosterman-fraction theorem is powerful after compressing a product to one coordinate, but that compression discards the two factorizations needed in (6.1). The known compressed calibration is

\[
P^{29/10},
\]

which misses the `P^{11/4}` target by `P^{3/20}`.

### Pascadi factorable modulus

For one fixed lcm `c=ab\asymp P^2`, Pascadi's factorable-modulus theorem can see the factorization and, in the model balanced substitution, gives a genuine `P^{-1/6}` kernel gain. But its modulus-average corollary requires a **fixed common divisor** of every modulus in the average. The useful divisor `a` or `b` varies with the product pair. Freezing it makes the theorem legal while losing the outer family whose cancellation is needed.

### Blomer–Pascadi

Their all-moduli fixed-level theorem saves `c^{-1/32}` at square-root argument length. After CRT at fixed `a`, however, the natural `(b,k)` lengths are both `\asymp a`, i.e. full-modulus length. Treating the whole lcm `ab` restores square-root argument length but leaves a varying lcm tied to `(a,b)`, outside the printed fixed-modulus interface.

### Spectral/Kuznetsov

Completion has indeed created a spectral-looking complete-Kloosterman problem, but the level `ab`, numerator `A(a-b)`, and both factorization variables move together. The audited published fixed-level/fixed-common-divisor interfaces do not supply this coupled average.

Therefore no tested current theorem yields a bound `P^{11/4-\delta}` for the complete far-difference residual core.

---

## 8. Signed alternative cannot start from the certified transformed packet

At the hostile-certified Route214/G501 Type-II interface, the modulus-level absolute value has already been taken, and the Vaughan Type-II arrays are certified only as arbitrary fixed divisor-bounded sequences. There is no legal surviving one-variable Möbius or `kappa` sign available for a Möbius-BV shortcut.

A signed approach is still a legitimate future branch, but it must reopen the **physical pre-absolute-value Route214 packet** and preserve the original Möbius/`kappa` anatomy through both product factorizations. That is a different theorem interface and is not proved by G569.

---

## 9. Sharpened successor theorem

Fix any small positive `eta`. After G569, a future theorem may restrict to

\[
\boxed{
\begin{gathered}
l_i,m_i=P^{1/2+o(1)},\\
(l_i,m_i)\le P^{1/8+o(1)},\\
(l_1m_1,l_2m_2)\le P^{1/6+o(1)},\\
|l_1m_1-l_2m_2|>P^{3/4-\eta},
\end{gathered}}
\tag{9.1}
\]

with the **uncompressed** coefficient

\[
\alpha_{l_1}\beta_{m_1}
\overline{\alpha_{l_2}\beta_{m_2}}.
\]

A bound

\[
\boxed{
\mathcal M_{\rm hard}(P;A)
\ll P^{11/4-\delta}
}
\tag{9.2}
\]

for some fixed `delta>0`, uniformly in the fixed adversarial target and legal localizers/gcd descents, is now the precise remaining second-moment target.

The primitive `g=1` double-Kloosterman family (6.1) is a minimal diagnostic subproblem for (9.2).

---

## 10. Side-layer discipline

G569 changes only the central transformed Type-II main-prime layer.

- Principal and zero-frequency layers remain under the inherited Route214/G501 certified treatment.
- Prime powers remain removed on the physical family as in G501; they are not enlarged into the lcm-completed family.
- Nonunit Kloosterman numerators must retain `(A,L)` gcd factors; G569 does not erase them.
- G553's large-cross-gcd estimate remains guidance only and is not promoted here.

Hence this result must not be read as a whole-I30 or Goldbach proof.

---

## 11. Exact checks and provenance

`outputs/G569/checker.py` passes:

- 46,435 exact lcm-reciprocity cases, maximum error `2.976e-13`;
- 1,507 coprime quotient-difference checks;
- 5,688 CRT Kloosterman-factorization cases, maximum error `6.426e-13`;
- exact exponent checks for the close-product lemma, internal-gcd boundary, cross-gcd gap, and theorem calibrations;
- finite close-product count checks.

Final line:

`ALL G569 CHECKS PASSED`

Primary/project source hashes are recorded in `TRACE.md`.

**Goldbach remains OPEN.**
