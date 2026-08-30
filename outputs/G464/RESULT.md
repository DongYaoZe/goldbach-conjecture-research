# G464 RESULT — proof-level Irving–FKM incompatibility for the signed q×h U1 target

Date: 2026-08-30  
Durable child: `goldbach-g464-260830`  
Logical session: `s_1c5fa0b78a7c24e8a7bbf7c6`

## Verdict

**NO NEW DELETION PROVED. The strongest legal proof-level Irving+FKM fusion currently gives no positive material-frequency exponent: `theta = 0`. Goldbach remains OPEN.**

The task starts from the residual-free U1 packet
\[
Q=N^{1/2},\qquad P=N^\beta,\qquad H=P/Q=N^{\beta-1/2},
\qquad \frac9{16}<\beta<\frac7{12},
\]
and the exact signed Type-II target
\[
\mathcal U_{II}
=\frac1H
\sum_{q\asymp Q}\mu(q)
\sum_{h\asymp H}c_h
\sum_{\ell\asymp L}\alpha_\ell
\sum_{m\asymp M}\beta_m
 e_q\!\left(Nh\overline{\ell m}\right),
\qquad LM\asymp P.
\]
All weights are restricted to the already-certified Route125 smooth/Abel class, `N` is one fixed adversarial even target, and the Vaughan coefficients are divisor-bounded.

The Route198 sufficient target is an extra
\[
H^{-\theta}
\]
over Irving's Type-II pair
\[
Q^{5/4}P^{1/2}L^{1/4}+QP L^{-1/4}.
\]
The exact required exponent is
\[
\boxed{
\theta>\theta_{\rm req}(\beta)
:=\frac{16\beta-9}{12(2\beta-1)}.
}
\]
Thus any fixed `theta>0` opens a subinterval beyond `9/16`, while `theta>1/6` reaches the full hostile top `7/12`.

G464 reopens both primary proofs. The obstruction is structural and occurs at a specific step in each proof.

---

## 1. Primary Irving proof: the physical `mu(q)` sign is lost before the Cayley gain exists

Primary source:

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372 (2013).

### Irving Lemma 3.1, printed pp.5–6

For one fixed modulus `q`, Irving studies a Type-II reciprocal bilinear form `W_{a,q}`. The proof starts with the local even moment
\[
|W_{a,q}|^{2k}
\]
and Hölder in the outer Type-II variable. Only **after fixing this one q** does it extend that variable to all residues modulo `q`, expand the `2k`-th power, and invoke additive-character orthogonality. This produces the single-modulus Cayley energy
\[
J_M^{(k)}(q).
\]
The modulus average is then bounded by Irving Lemma 2.3,
\[
\sum_{q\sim Q}J_M^{(k)}(q)
\ll_{k,\varepsilon}(QM^k+M^{2k})M^\varepsilon.
\]

This ordering is essential. The physical coefficient `mu(q)` cannot survive it: by the time the `q`-average is taken, the proof is estimating a nonnegative local quantity derived from `|W_{a,q}|^{2k}`.

### Exact failure if one tries to keep the q-sign

If instead one first keeps
\[
\sum_q\mu(q)W_{q}
\]
linear and applies a global `2k`-th moment, the expansion contains independent moduli
\[
q_1,\ldots,q_{2k}.
\]
The additive phases no longer live in one cyclic group `Z/qZ`; there is no single residue variable whose completion gives Irving's congruence and no literal `J_M^{(k)}(q)` to which Lemma 2.3 applies. Passing to a common modulus would have size comparable to a product/lcm of the `q_i` and is a different theorem.

**Classification:** proved proof-interface obstruction. Irving's published Cayley gain and the physical q-sign occur on opposite sides of the local absolute moment.

---

## 2. Primary FKM proof: Möbius survives only while the other variable is a fixed prime modulus

Primary source:

É. Fouvry, E. Kowalski, Ph. Michel, *Algebraic trace functions over the primes*, Duke Math. J. 163 (2014), 1683–1736; arXiv:1211.6043.

### Theorem 1.7 and Remark 4.2

FKM Theorem 1.7 gives power cancellation in
\[
\sum_n\mu(n)K(n)V(n/X)
\]
for a bounded-conductor nonexceptional trace weight `K` **modulo a fixed prime p**. Remark 4.2 states that the Möbius theorem is proved by replacing the Heath–Brown identity for `Lambda` by the analogous identity for `mu` and then using exactly the same Type-I/Type-II architecture.

### Section 3 / Theorem 1.17, printed pp.19–20

The Type-II theorem fixes the prime field `F_p`, writes
\[
T=\sum_{m,n}\alpha_m\beta_nK(mn),
\]
applies Cauchy, completes the remaining variable modulo that same prime `p`, and reduces to correlations
\[
C(m_1,m_2,t;K)
=\sum_{z\in\mathbf F_p}K(m_1z)\overline{K(m_2z)}e_p(tz).
\]
Square-root cancellation comes from a finite-field geometric correlation theorem at this fixed prime modulus.

For the U1 packet, additive reciprocity gives exactly
\[
e_q(Nh\overline p)
=e\!\left(\frac{Nh}{pq}\right)e_p(-Nh\overline q).
\]
So FKM applies literally to the Möbius q-sum **only while the original prime p remains the fixed prime modulus**.

But Irving's prime-side gain starts by replacing the prime indicator by `Lambda` and applying Vaughan, so the prime-side variable becomes
\[
p\rightsquigarrow n=\ell m,
\qquad LM\asymp P.
\]
After reciprocity the trace modulus is then
\[
\ell m,
\]
a varying composite integer. FKM Theorem 1.17 is no longer a theorem over one prime field and its correlation machinery does not apply.

Conversely, applying FKM first keeps `p` prime but outputs a bound for the q-sum separately for each `p`; restoring the `p`-family trivially loses the Irving prime-side Type-II gain.

**Classification:** proved proof-interface obstruction. FKM's Möbius cancellation and Irving's prime-side Vaughan factorization require incompatible roles for the same prime variable.

---

## 3. The h-average does not repair the interface by a coefficient-blind Parseval argument

For one Type-II cell define, modulo each q,
\[
B_q(s)
=\sum_{\substack{\ell\sim L,m\sim M\\ \ell m\equiv s\pmod q}}
\alpha_\ell\beta_m,
\]
so
\[
F_q(h)=\sum_{s\bmod q}^{*}B_q(s)e_q(Nh\bar s).
\]
Put
\[
\mathcal E:=\sum_{q\sim Q}\sum_{s\bmod q}^{*}|B_q(s)|^2.
\]
Cauchy in q, Cauchy in the physical h-family, and complete Parseval in h modulo q give the exact generic upper-bound architecture
\[
\boxed{
|\mathcal U_{II}|
\ll N^{o(1)}\frac{Q}{H^{1/2}}\,\mathcal E^{1/2}.
}
\tag{464.1}
\]

Even granting the optimistic **diagonal-scale** energy
\[
\mathcal E\ll QP\,N^{o(1)},
\]
(464.1) gives
\[
\frac{Q}{\sqrt H}(QP)^{1/2}
=Q^2N^{o(1)}
=N^{1+o(1)},
\]
because `H=P/Q`.

Thus coefficient-blind h-Parseval reaches the critical wall but supplies no fixed positive `H`-power. To obtain
\[
N H^{-\theta},
\]
one needs the genuinely sub-diagonal estimate
\[
\boxed{
\mathcal E\ll QP\,H^{-2\theta}N^{o(1)}.
}
\tag{464.2}
\]
This is new arithmetic cancellation, not a consequence of ordinary large sieve/Parseval.

The elementary residue-multiplicity estimate is weaker still and reproduces the familiar exponent
\[
N^{3/4+\beta/2+o(1)}>N
\]
throughout the task strip.

---

## 4. Keeping h inside Irving exposes a new weighted-Cayley theorem, not a free gain

One may try to avoid the previous Cauchy step by inserting the physical h-sum before Irving's local moment. The fixed-q orthogonality then produces weighted reciprocal congruences of the form
\[
\sum_{i=1}^{k}h_i\bar m_i
\equiv
\sum_{i=k+1}^{2k}h_i\bar m_i
\pmod q.
\]
Define their count by `J_{M,H}^{(k)}(q)`.

A sufficient analogue of Irving Lemma 2.3 for an `H^{-theta}` gain would be
\[
\boxed{
\sum_{q\sim Q}J_{M,H}^{(k)}(q)
\ll
H^{2k(1-\theta)}
\left(QM^k+M^{2k}\right)N^{o(1)}.
}
\tag{464.3}
\]
Taking the `2k`-th root supplies `H^{1-theta}` before the physical normalization `H^{-1}`, hence exactly `H^{-theta}`.

Irving's proof of Lemma 2.3 does **not** prove (464.3). Its exact-equality input (Lemma 2.2) treats
\[
\frac1{m_1}+\cdots+\frac1{m_k}
=
\frac1{m_{k+1}}+\cdots+\frac1{m_{2k}}
\]
and uses the fact that a prime dividing only one denominator would give a contradiction; consequently the denominator product is square-full.

For
\[
\frac{h_1}{m_1}+\cdots+\frac{h_k}{m_k}
=
\frac{h_{k+1}}{m_{k+1}}+\cdots+\frac{h_{2k}}{m_{2k}},
\]
that argument fails exactly: a prime dividing only one `m_i` may instead divide its numerator `h_i`. The square-full conclusion disappears. Therefore the published Irving energy theorem cannot be upgraded to (464.3) by inserting h as a harmless extra coordinate.

**Classification:** (464.3) is an open weighted-Cayley theorem target.

---

## 5. Exact reciprocity form of the joint missing theorem

On a Type-II cell, before any destructive absolute value, additive reciprocity gives
\[
\boxed{
\begin{aligned}
\mathcal U_{II}
=\frac1H\sum_{\ell\sim L}\alpha_\ell
\sum_{m\sim M}\beta_m
\sum_{h\sim H}c_h
\sum_{q\sim Q}\mu(q)
&\,e\!\left(\frac{Nh}{q\ell m}\right)\\
&\times e_{\ell m}(-Nh\bar q),
\end{aligned}}
\tag{464.4}
\]
up to the already-certified smooth tensor factors and coprimality restrictions.

The Archimedean factor is harmless because
\[
\frac{NH}{PQ}=1.
\]
Thus the true proof-level gap is a Möbius reciprocal theorem for **varying factorable composite moduli** `n=ell m`, simultaneously retaining the `(ell,m)` Type-II structure and the physical h-average.

A theorem directly proving
\[
\boxed{
|\mathcal U_{II}|
\ll N^{o(1)}H^{-\theta}
\left(Q^{5/4}P^{1/2}L^{1/4}+QP L^{-1/4}\right)
}
\tag{464.5}
\]
for one fixed adversarial `N` is sufficient and is essentially the weakest useful target.

Current FKM is the prime-modulus special case before the prime side is factorized; current Irving is the unsigned composite/fixed-q-moment side after factorization. Neither source contains (464.5).

---

## 6. Quantitative calibration

The Irving binding exponent after maximizing the Type-II cells is
\[
E_I(\beta)=\frac58+\frac{2\beta}{3}.
\]
It equals `1` at `beta=9/16` and at the hostile top `beta=7/12` equals
\[
\frac{73}{72}.
\]
Since there
\[
H=N^{1/12},
\]
the missing factor `N^{-1/72}` is exactly
\[
H^{-1/6}.
\]

FKM Theorem 1.7, applied before Vaughan to each fixed prime p after reciprocity, gives a genuine Möbius-q saving but restoring p trivially is still supercritical. Expressed only as a calibration against trivial q summation, the separate FKM gain corresponds to
\[
\theta_{\rm FKM}(\beta)
=\frac{2-3\beta}{12(2\beta-1)}.
\]
The formal equality
\[
\theta_{\rm FKM}=\theta_{\rm req}
\]
occurs at
\[
\beta=\frac{11}{19}.
\]
This is **not** a theorem combining the two savings; it only quantifies the incompatibility. G464 does not multiply them.

---

## 7. Current-literature check

A targeted current scan was also made for composite-modulus substitutes. Pascadi's 2026 work gives strong bilinear estimates for **complete classical Kloosterman sums** at composite moduli, not the incomplete Möbius reciprocal family (464.4). Banks–Shparlinski 2026 treats multiple Möbius sums but explicitly leaves binary analogues out of reach. No published theorem located in this audit supplies the varying-composite-modulus, signed q×h, Type-II estimate (464.5).

This is a theorem-interface statement, not an impossibility theorem.

---

## 8. Final classification

- Irving Lemma 3.1/2.3 proof order and loss of `mu(q)`: **primary-source checked / proved interface obstruction**.
- FKM Theorem 1.7 / Remark 4.2 / Theorem 1.17 fixed-prime-modulus requirement: **primary-source checked / proved interface obstruction**.
- h-Parseval critical bound (464.1) and sub-diagonal requirement (464.2): **proved lemma**.
- weighted Cayley target (464.3): **open**.
- varying-composite Möbius reciprocal Type-II target (464.5): **open**.
- legal positive `theta` from current Irving+FKM proofs: **none; theta=0**.
- new U1 interval beyond `beta=9/16`: **NOT PROVED**.
- Goldbach conjecture: **OPEN**.

`outputs/G464/checker.py` verifies all rational exponent identities and the energy normalization exactly.
