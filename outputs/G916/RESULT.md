# G916 RESULT — strict-blind duplicate of Stage-A A1 cancellation

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g916-260901`  
Logical session: `s_b1bb6d8dfbb45f961c928c7a`

## Executive verdict

\[
\boxed{\textbf{STRICT-BLIND DUPLICATION PASS: THE CENTERED STAGE-A A1 COVARIANCE HAS A FIXED-POWER SAVING.}}
\]

Starting from frozen G819/G820 and the literal pre-G865 Route125 Poisson formula, G916 independently recovered the mechanism that closes the centered Stage-A local-density covariance on every fixed compact strict U1 prime-residual equality cell at one adversarial sufficiently large even target `N`.

Write
\[
L=\log N,\qquad Q_0=N^{1/2},\qquad P=N^\beta,
\qquad H=N^{\beta-1/2},\qquad \frac9{16}<\beta<\frac7{12},
\]
with fixed positive distance from the endpoints.  For the G820 centered term
\[
\mathcal A_1
=\sum_c\sum_{\omega:c_\omega=c}
W_\omega\bigl(\mathfrak S_{E,\omega}-\mathfrak A_E(c)\bigr)
\mathcal V_{E,\omega},
\]
G916 independently certifies the conservative bound
\[
\boxed{
|\mathcal A_1|
\ll
Q_0P\,L^{-4}\,H^{-1/20+o(1)}
+Q_0P\,L^{-4-A}
}
\tag{916.1}
\]
for every prescribed fixed `A>0`, after choosing the finite Euler cutoff with enough logarithmic margin.  Hence, on every compact strict cell,
\[
\boxed{|\mathcal A_1|\ll Q_0P L^{-4-\delta}}
\tag{916.2}
\]
for some fixed `\delta>0`; indeed the fixed power beats every prescribed fixed negative logarithm as `N` grows.

The proof is elementary once the exact project inputs are available.  Its cancellation source is not summable local variance, a residual Möbius sign, a root-number sign, or target averaging.  It is **weighted residue equidistribution of the actual smooth Poisson material coefficient**, followed by exact recombination of all resonant divisor states into the already-defined primitive constant projection `\mathfrak A_E(c)`.

G916 does **not** estimate the constant Stage-A channel
\[
\mathcal X_0=\sum_c(\mathfrak A_E(c)-1)X_c,
\qquad X_c=\sum_{\omega:c}W_\omega\mathcal V_{E,\omega}.
\]
Therefore
\[
\boxed{
\textbf{A1: CLOSED.}\qquad
\textbf{A0/X0: OPEN.}\qquad
\textbf{whole U1 equality: OPEN.}\qquad
\textbf{Goldbach: OPEN.}
}
\]

---

## 1. Strict-blind chronology

The strict fence in `tasks/G916.md` was obeyed literally.

Before the provisional freeze G916 read G819/G820 and only pre-G865 ancestry needed to reconstruct the physical Poisson coefficient and one-count geometry, principally G273/G301, G583, G688, G706, G550/G605 and the Route125 synthesis.  It did **not** read `outputs/G865/**` or G865-derived results.

The blind argument was frozen as

```text
outputs/G916/PROVISIONAL.md
SHA-256 758e20a09cce414e0adbe9d2063be38ac0fd747bc1ec11323cceb803d29f9ee3
ReadOnly = True
```

Only after that immutable fence was established did G916 read G865 for comparison.  The blind provisional had independently found the same decisive mechanism and an aggressive `H^{-1/2}L^{O(1)}` tail ledger.  Post-unblinding, G916 deliberately does **not** promote that stronger exponent: the final certified statement uses the more conservative `H^{-1/20+o(1)}` truncation ledger, which is fully sufficient and avoids making the duplicate depend on a sharper tail optimization that has not itself received a second hostile audit.

G865 is therefore comparison evidence, not a premise of the G916 proof.

---

## 2. Exact physical coefficient and BV progression lemma

The literal Route125 Poisson step appears already in pre-G865 G301.  For a smooth progression
\[
b\equiv N_0\overline{a_0}\pmod{m_0},
\]
one has
\[
\sum_{b\equiv N_0\bar a_0\,(m_0)}\Psi(b)
=
\frac1{m_0}\sum_{h\in\mathbb Z}
 e\!\left(\frac{hN_0\bar a_0}{m_0}\right)
 \widehat\Psi(h/m_0).
\tag{916.3}
\]
On a fixed smooth cell, after scaling the primal variable and extracting the normalizing prefactor `H^{-1}`, this is a sampled smooth Fourier transform
\[
\boxed{c_h=\widehat W(h/H_q),\qquad H_q\asymp H,}
\tag{916.4}
\]
up to the legal bounded smooth/Stieltjes superpositions already present in the Route125/G583 architecture.  G583 supplies fixed derivative norms and rapid decay, so after multiplication by one G819 smooth projective side mode the material sequence has
\[
\boxed{\|f\|_{BV}\ll L^C}
\tag{916.5}
\]
for a fixed `C`.

For any finitely supported complex sequence `f`, define
\[
\|f\|_{BV}=\|f\|_\infty+\sum_a|f(a+1)-f(a)|.
\]
If
\[
b_a=1_{m\mid a}-\frac1m,
\]
all partial sums of `b_a` are `O(1)`.  Discrete Abel summation gives the proved lemma
\[
\boxed{
\sum_{m\mid a}f(a)
=\frac1m\sum_af(a)+O(\|f\|_{BV}).
}
\tag{916.6}
\]
If one first fixes one of finitely many residue classes modulo a bounded local modulus `q_0`, CRT gives the same result for `(m,q_0)=1` with only an `O_{q_0}(1)` constant.

No assertion that `\sum f=0` is made or needed.  The unrestricted same-scale Archimedean material sum may be of natural size; A1 requires only that divisibility subclasses occur in the correct proportions relative to that same unrestricted sum.

---

## 3. Exact Stage-A multiplier and one-count interface

On a bounded nonzero quotient cell write
\[
h_i=e a_i,\qquad (a_1,a_2)=1,
\]
and
\[
A=a_2r_1,\qquad B=a_1r_2,\qquad C=cn.
\]
G820 gives on the pairwise-coprime affine shell
\[
\mathfrak S(A,B,C)=2C_2F(A)F(B)F(C),
\]
where
\[
F(m)=\prod_{\substack{p\mid m\\p>2}}\frac{p-1}{p-2}
=
\sum_{\substack{d\mid m\\d\text{ odd squarefree}}}\lambda(d),
\qquad
\lambda(d)=\prod_{p\mid d}\frac1{p-2}.
\tag{916.7}
\]

The hostile one-count issue does not create an arbitrary material-residue mask.  G819 states that deterministic one-count membership and the already-fixed numerator-gcd descendants are one-side or finite-state projectors after the continuous-shell reduction.  On the prime-residual strict cell `r_i\asymp R=H^2` while `|a_i|\ll HL^B`; hence residual primes cannot divide opposite material slopes, except the separate residual diagonal `r_1=r_2`, which is already fixed-power exceptional.  The hard prime is larger still.  Thus the only unbounded material coupling retained in the main packet is exactly
\[
(a_1,a_2)=1.
\]
Parity, primes dividing bounded `c`, and already-conditioned local primes are finite local states and are handled inside `q_0` in (916.6).

This is the required bridge from the physical one-count packet to the material BV theorem; no unconstrained replacement of the physical family is made.

---

## 4. Primitive Möbius and local-divisor expansion

Open the primitive projector exactly:
\[
1_{(a_1,a_2)=1}
=
\sum_{d_0\mid a_1,\ d_0\mid a_2}\mu(d_0).
\tag{916.8}
\]
For two slow physical material-side weights `f,g`, put
\[
F_f(m)=\sum_{m\mid a}f(a),\qquad
F_g(m)=\sum_{m\mid a}g(a).
\]
Opening both material Euler multipliers gives exactly
\[
\sum_{d_0,d_1,d_2}
\mu(d_0)\lambda(d_1)\lambda(d_2)
F_f([d_0,d_1])F_g([d_0,d_2]).
\tag{916.9}
\]
The corresponding primitive baseline is the same expression with `d_1=d_2=1`.

Use the elementary estimate
\[
\lambda(d)
\le \frac{3^{\omega(d)}}d
\le \frac{\tau_3(d)}d,
\tag{916.10}
\]
so
\[
\sum_{d\le X}\lambda(d)\ll(1+\log X)^3,
\qquad
\sum_{d>D}\frac{\lambda(d)}d\ll D^{-1/2}.
\tag{916.11}
\]
No external theorem is needed for these inequalities.

Choose
\[
D=H^{1/10}.
\tag{916.12}
\]
For `d_0,d_1,d_2\le D`, insert (916.6) into (916.9).  The main contribution is a scalar multiple of `F_f(1)F_g(1)` and the progression errors are only
\[
O(HL^{C'}+DL^{C'})
\tag{916.13}
\]
against natural two-material mass `H^2`.

For `d_0>D`, discard the auxiliary Möbius sign only in the already-isolated tail.  Positive counting gives
\[
\sum_{d_0>D}(H/d_0+1)^2
\ll H^2D^{-1}+H\log H,
\tag{916.14}
\]
so the primitive-gcd tail is relatively
\[
O(H^{-1/10}L^{C'}+H^{-1}L^{C'}).
\tag{916.15}
\]

For a local-divisor tail on one side, (916.11) gives
\[
\sum_a|f(a)|\sum_{\substack{d>D\\d\mid a}}\lambda(d)
\ll
HL^{C'}D^{-1/2}+L^{C'+3}.
\tag{916.16}
\]
After restoring the other material side this is relatively
\[
\boxed{O(H^{-1/20}L^{C''}+H^{-1}L^{C''}).}
\tag{916.17}
\]
This is the binding conservative error.

---

## 5. The finite main is exactly the existing constant projection

It is essential that the scalar produced by (916.9) be the same `\mathfrak A_E(c)` subtracted in G820.

For one unconditioned odd prime `p\nmid c`, the primitive residue domain is
\[
\mathcal D_p=\{(a_1,a_2)\bmod p:(a_1,a_2)\ne(0,0)\}.
\]
Hence
\[
\Pr(p\mid a_1\mid\mathcal D_p)=\Pr(p\mid a_2\mid\mathcal D_p)=\frac1{p+1}.
\tag{916.18}
\]
With `\lambda_p=1/(p-2)`, the primitive mean of the material multiplier is
\[
1+\frac{2\lambda_p}{p+1}.
\tag{916.19}
\]
Multiplying by the generic affine local factor gives
\[
\frac{p(p-2)}{(p-1)^2}
\left(1+\frac{2}{(p-2)(p+1)}\right)
=
\boxed{\frac{p^2}{p^2-1}},
\tag{916.20}
\]
which is exactly the G688/G820 primitive local mean.

Equivalently, the local Euler ratio of the divisor-expanded density is
\[
\frac{C_{F,p}}{C_{0,p}}
=
\frac{p(p-1)}{(p-2)(p+1)}.
\tag{916.21}
\]
For `p\mid c`, the material slopes are forced to be units and the local factor is already constant; parity and other already-conditioned primes are deleted/normalized consistently.  Therefore the finite small-state scalar is precisely the finite-cutoff `\mathfrak A_{E,z}(c)`.

The centered main in A1 consequently cancels **algebraically before positivity**.  Resonant divisor states are not separately thrown away as nonprincipal modes; they are exactly what rebuilds the primitive constant ledger.

---

## 6. Restoration and Euler tail

G819 gives fixed-polylogarithmic projective mass for the normalized Stage-A continuous-shell kernel.  Apply Sections 2–5 for each fixed residual/projective/local state.  Once the material main has canceled, all remaining terms carry the fixed-power factor (916.17), so residual-prime, hard-prime, smooth, dyadic, gcd and one-count families may be restored by their already-certified absolute envelopes.  No residual-prime sign cancellation is used.

Thus the finite-Euler centered term obeys
\[
|\mathcal A_{1,z}|
\ll Q_0P L^{-4}H^{-1/20+o(1)}.
\tag{916.22}
\]
The frozen G688/G674 high-Euler bookkeeping permits `z=L^{1+\eta}` and gives a relative tail
\[
O(L^{-\eta}/\log\log N).
\]
Taking `\eta` larger than all fixed restoration powers and the desired final margin gives
\[
O_A(Q_0P L^{-4-A}).
\tag{916.23}
\]
Combining (916.22) and (916.23) proves (916.1).

---

## 7. Sign, target and positivity chronology

- `N` is fixed and adversarial throughout; no target average occurs.
- The physical material coefficients remain signed/complex through the residue comparison and centered Euler-main cancellation.
- On the prime-residual covariance pair, `\mu(r_1)\mu(r_2)=+1`; no Möbius gain is credited.
- Previously reassembled/cancelled root-number structure is not reused.
- The auxiliary Möbius sign in (916.8) is used algebraically to construct the primitive measure; positivity is invoked only in the tail after the centered main is isolated.
- The deterministic one-count `q=rp` structure is retained on its physical side and is not replaced by an extra averaging variable.
- The exact Poisson zero mode is not resurrected or spent a second time.

---

## 8. Strict-blind comparison with G865

After `PROVISIONAL.md` was frozen read-only, G916 opened frozen G865.  The comparison is unusually strong:

1. both independently identify the actual material coefficient as a sampled smooth Fourier transform on the `H` scale;
2. both prove the same discrete Abel progression discrepancy;
3. both open the exact primitive Möbius projector and the same `F(a)` squarefree divisor expansion;
4. both find that the finite density main reconstructs exactly `\mathfrak A_E(c)` prime by prime;
5. both isolate the local-divisor tail as a safe source of fixed-power saving;
6. both leave the unrestricted constant material mode A0/X0 open.

G865 uses `D=H^{1/10}` and obtains the same conservative `H^{-1/20}` exponent certified above.  G916's immutable blind provisional contains a sharper `H^{-1/2}` global-tail organization.  That stronger exponent remains a **candidate refinement**, not part of the final G916 theorem, because the task is duplication/certification rather than exponent optimization.

This post-freeze agreement constitutes a genuine independent duplicate rather than a paraphrase of G865.

---

## 9. Diagnostic checker

`outputs/G916/checker.py` uses exact rational arithmetic and standard-library-only finite tests.  It checks:

- the primitive local mean `p^2/(p^2-1)` for odd primes below 80;
- the local Euler-ratio identity (916.21);
- finite CRT products for several prime sets;
- bounded weighted progression discrepancy for compact BV test sequences.

Recorded output:

```text
G916 BLIND CHECK PASS
exact/local checks = 61
verified: primitive local centering, Euler-ratio match, finite CRT, BV progression sanity
```

These tests are diagnostics only; the infinite result is proved in Sections 2–6.

---

## 10. Claim ledger

| Claim | G916 status |
|---|---|
| strict-blind fence before G865 | **verified by immutable provisional/hash chronology** |
| actual smooth Poisson coefficient on material scale | **proved from pre-G865 G273/G301 + G583** |
| BV progression lemma | **new proved_lemma** |
| physical one-count creates no arbitrary material residue mask after G819 | **proved project input / audited bridge** |
| exact primitive Möbius/divisor expansion | **proved algebra** |
| finite density main equals `\mathfrak A_E(c)` | **new proved_lemma** |
| primitive-gcd tail fixed-power small | **proved by positive count** |
| local-divisor tail `H^{-1/20}` relative | **proved** |
| centered Stage-A A1 covariance | **CLOSED / fixed-power** |
| blind `H^{-1/2}` refinement | **candidate refinement; not promoted** |
| Stage-A A0/X0 | **OPEN** |
| whole Stage A / U1 equality | **OPEN** |
| binary Goldbach conjecture | **OPEN** |

## Final conclusion

The strict-blind duplicate succeeds.  The missing A1 cancellation is supplied by the arithmetic progression regularity of the **actual physical Poisson coefficient**, not by a generic coefficient envelope.  Exact primitive/local divisor algebra rebuilds the pre-existing constant projection and removes the centered main, after which elementary tails give a fixed power.

\[
\boxed{\textbf{G916 PASS: A1 independently closed; A0 remains the Stage-A obstruction. Goldbach remains OPEN.}}
\]
