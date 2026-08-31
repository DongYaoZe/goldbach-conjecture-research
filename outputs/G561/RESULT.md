# G561 RESULT — fixed-r prime-pair dispersion as a reciprocal Gram problem

Date: 2026-08-31
Status: **STRUCTURAL COMPONENT GAINS + SHARP THEOREM-INTERFACE NO-GO. Whole U1 equality nucleus remains OPEN. Goldbach OPEN.**

## Verdict

G561 attacks the exact logarithmic successor isolated by G550. It does **not** prove the requested whole-family extra `L^{-2-2eta}`. It does, however, sharpen the obstruction materially.

For fixed residual `r`, the G550 prime-pair off-diagonal is **exactly the off-diagonal of a Gram matrix of prime-indexed reciprocal vectors**. This identifies the correct future theorem as a quasi-orthogonality / large-sieve statement for those vectors, rather than a better pointwise incomplete-Kloosterman estimate.

Two nontrivial structural components are already removable with arbitrary fixed logarithmic saving:

1. very close prime pairs
   \[
   0<|p_1-p_2|\le G/L^B;
   \]
2. pairs with large residual gcd
   \[
   (p_1-p_2,r)\ge L^B.
   \]

For sufficiently large fixed `B`, each gives more than G550's required extra `L^{-2-2eta}` before the final square root. Thus the genuinely unknown fixed-r core may be restricted to prime pairs with **non-small gap and only polylog-small residual gcd**.

A strengthened modern-completion test was also carried out: retain the material frequency `h` after completion and try to feed the resulting `(dual-frequency,h)` bilinear form to the strongest 2026 complete-Kloosterman theorems. The literal Pascadi and Blomer–Pascadi bounds remain fixed-power weaker than Weil in the exact G561 length geometry. Current varying-modulus Kuznetsov/triple-Kloosterman results also do not accept the linked family

\[
(c,b)=(rp_1p_2,\,Nh(p_1-p_2)).
\]

Hence no audited current theorem closes the remaining Gram off-diagonal.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]

---

## 1. Exact equality geometry

Work on a compact strict beta substrip

\[
\frac9{16}<\beta<\frac7{12},
\qquad L=\log N,
\]
with fixed adversarial even `N`. Put

\[
\lambda=2\beta-1,
\qquad
\nu=\frac32-2\beta,
\]
\[
Q_0=N^{1/2},
\qquad P=N^\beta,
\qquad H=P/Q_0,
\]
\[
R=N^\lambda Z,
\qquad
G=N^\nu/Z,
\qquad 1\le Z\le L^C.
\]
Then

\[
RG=Q_0,
\qquad
R=H^2Z.
\]

The one-count transition modulus is

\[
q=rp,
\]
where `p~G` is the unique giant prime and `r~R` is arbitrary squarefree. The physical `mu(r)` sign remains outside the fixed-r analysis; the one-count/kappa selector and all exact bounded smooth weights are retained inside the coefficients below. The hostile-certified existing power envelope is `NZ^{-1/4}`.

For fixed `r`, material frequency `h`, numerator-gcd layer and smooth cell, G550 isolates before Irving's final square root

\[
\mathfrak K_r
=
\sum_{\substack{p_1,p_2\sim G\;\mathrm{prime}\\p_1\ne p_2}}
\sum_{n\sim P}^{*}
 w_{r,p_1,p_2,h}(n)
 e_{rp_1p_2}\!\left(A(p_1-p_2)\bar n\right),
\qquad A=Nh.
\tag{1.1}
\]

The current termwise Fouvry–Shparlinski root bound and prime cardinality give

\[
\mathfrak K_r
\ll
R^{1/2}G^3L^{-2+C_{\rm fixed}}.
\tag{1.2}
\]

Here `h!=0` is a material frequency. The inherited `h=0`/principal mode is not re-deleted sectorwise. Nonunit `n` are absent from the inverse sum, numerator-gcd descents are retained explicitly, and physical prime-power replacement errors remain the already-certified fixed-power-negligible layers.

After fixed source logarithms are normalized, G550 asks for an additional

\[
\boxed{L^{-2-2\eta}}
\]
in (1.2), before taking Irving's square root.

---

## 2. New exact Gram/CRT encoding

Define, before expanding the prime square,

\[
v_p(n)=b_{r,p,h}(n)e_n(A\overline{rp}),
\tag{2.1}
\]
where the exact one-prime smooth/selector factor is included in `b`. Then the Cauchy energy is exactly

\[
\boxed{
\sum_{n\sim P}
\left|\sum_{p\sim G\;\mathrm{prime}}v_p(n)\right|^2.
}
\tag{2.2}
\]

Additive reciprocity gives

\[
e_n(A\overline{rp})
=e_{rp}(-A\bar n)e\!\left(\frac{A}{rpn}\right),
\]
and therefore, for `p_1!=p_2`,

\[
e_n(A\overline{rp_1})
\overline{e_n(A\overline{rp_2})}
=
 e_{rp_1p_2}\!\left(A(p_1-p_2)\bar n\right)
 e\!\left(\frac{A}{nrp_1}-\frac{A}{nrp_2}\right).
\tag{2.3}
\]

Thus (1.1) is literally the Gram off-diagonal, including the Archimedean reciprocity factors. No heuristic compression is involved.

`checker.py` verifies the finite CRT identity on 50,856 coprime tuples and independently checks all exponent identities below; `checker.out` records `PASS`.

### Consequence

The missing theorem is best viewed as

\[
\boxed{
\text{prime-indexed reciprocal-vector quasi-orthogonality},
}
\]
not as a pointwise improvement for one incomplete Kloosterman sum.

---

## 3. The Gram diagonal is not the obstruction

The `p_1=p_2` part has outer power exponent

\[
E_{\rm diag}
=\lambda+\beta+\frac\nu2
=2\beta-\frac14.
\]
Hence

\[
\frac78\le E_{\rm diag}\le\frac{11}{12}.
\]

So the diagonal is uniformly fixed-power negligible. There is no need to manufacture cancellation in the diagonal; only the off-diagonal is critical.

---

## 4. Positive component theorem I: very close prime pairs

Fix `B>0` and restrict to

\[
0<|p_1-p_2|\le G/L^B.
\]

Brun–Titchmarsh in an interval of length `G/L^B` gives

\[
\#\{(p_1,p_2):p_i\sim G\text{ prime},
0<|p_1-p_2|\le G/L^B\}
\ll_B
\frac{G^2}{L^{B+2}}.
\tag{4.1}
\]

Using the same legal termwise Fouvry–Shparlinski root estimate as the baseline therefore yields

\[
\boxed{
\mathfrak K_r^{\rm close}(B)
\ll
R^{1/2}G^3L^{-B-2+C_{\rm fixed}}.
}
\tag{4.2}
\]

Thus this component has an arbitrary fixed logarithmic saving. For every fixed `eta>0`, sufficiently large fixed `B` supplies more than the required `L^{-2-2eta}` pre-root improvement, including any fixed source-log overhead.

---

## 5. Positive component theorem II: large residual gcd

For distinct primes,

\[
(p_1-p_2,p_1p_2)=1.
\]
Hence after the fixed numerator-gcd layers are separated, the pair-dependent gcd is concentrated in

\[
(p_1-p_2,r).
\]

Let `D=L^B`. If `(p_1-p_2,r)>=D`, then some divisor `d|r`, `d>=D`, satisfies

\[
p_1\equiv p_2\pmod d.
\]

Since `R` is a fixed power below `G` on every compact beta strip, Brun–Titchmarsh in progressions gives

\[
\#\{p_1,p_2\sim G\text{ prime}:p_1\equiv p_2\pmod d\}
\ll
\frac{G^2}{\phi(d)L^2}.
\]
Summing over `d|r`, `d>=D`, using `tau(r)=N^{o(1)}`, gives

\[
\#\{(p_1,p_2):(p_1-p_2,r)\ge L^B\}
\ll
G^2L^{-B-2+o(1)}.
\tag{5.1}
\]
Consequently

\[
\boxed{
\mathfrak K_r^{\rm highgcd}(B)
\ll
R^{1/2}G^3L^{-B-2+C_{\rm fixed}+o(1)}.
}
\tag{5.2}
\]

This is again arbitrarily logarithmically small for fixed large `B`.

Primes `p|A=Nh` are also harmless: a fixed positive-power dyadic interval contains only `O(1)` prime divisors of the fixed integer `A`. The inherited numerator-gcd layers inside `r` remain explicit; they are not deleted by assumption.

---

## 6. The sharpened hard core

The genuinely unknown fixed-r pair family can therefore be restricted, for any sufficiently large fixed `B`, to

\[
\boxed{
|p_1-p_2|>G/L^B,
\qquad
(p_1-p_2,r)<L^B,
\qquad
(p_1p_2,A)=1.
}
\tag{6.1}
\]

This is a useful structural reduction: on the surviving core neither close-prime sparsity nor a large residual gcd can account for the missing logarithm.

---

## 7. Stronger completion test: retain h as the second bilinear variable

For fixed `r,p_1,p_2`, complete the `n~P` sum modulo

\[
c=rp_1p_2
\asymp RG^2
\asymp N^{2-2\beta}/Z.
\]
The dual length is

\[
D=c/P
\asymp N^{2-3\beta}/Z.
\]

Instead of discarding the material-frequency family, retain `h~H`. The completed family then has the schematic complete-Kloosterman form

\[
S(k,Nh(p_1-p_2);c),
\qquad |k|\ll D,\quad |h|\ll H.
\tag{7.1}
\]

The exact length identity is

\[
\boxed{DH/c=N^{-1/2}.}
\tag{7.2}
\]

This provides a literal optimistic test of modern two-variable complete-Kloosterman bounds on primitive numerator layers.

### Pascadi 2026

For squarefree `c`, Pascadi's `thm:MN-bilinear-forms-composite` has, relative to the Weil bilinear scale, a factor containing

\[
\left(\frac{dc}{D H^3}\right)^{1/6}.
\]
Even with the optimistic divisor `d=1`,

\[
\frac{c}{D H^3}=N^\nu,
\]
so the black-box bound carries the **loss** `N^{nu/6}`. The celebrated `c^{-1/12}` gain for balanced `pq` moduli occurs near square-root-length variables and does not survive this G561 unbalanced geometry.

### Blomer–Pascadi 2026

Their all-modulus `thm:bilinear-forms-general` contains

\[
(D/c)^{1/15}=P^{-1/15}=N^{-\beta/15}.
\]
But (7.2) shows that beating the Weil bilinear scale here requires a multiplier at most

\[
\sqrt{DH/c}=N^{-1/4}.
\]
Since `beta/15<1/4`, the literal current bound is fixed-power too weak. Their balanced theorem is nontrivial for

\[
N_{\rm bil}>c^{13/28+\epsilon},
\]
whereas the direct dual ratio is only

\[
\frac{\log D}{\log c}
=
\frac{2-3\beta}{2-2\beta}
\in[3/10,5/14].
\]

Hence **completion plus the h-average still gives no current theorem attachment**.

---

## 8. Varying-modulus spectral theorem audit

Blomer–Risager–Shparlinski's `thm:Triple Sum` gives

\[
\sum_{m\sim M}\sum_{n\sim N}
\left|\sum_{c\le X}S(m,n;c)\right|
\ll
\big(MNX+(MN)^{2/3}X^{7/6}\big)(MNX)^{o(1)},
\]
with a corresponding second-moment theorem.

The G561 family is different in the decisive quantifier:

\[
\boxed{c=rp_1p_2,\qquad b=A(p_1-p_2).}
\]

The modulus and Kloosterman argument move together with the same prime pair. Writing `Delta=p_1-p_2`, the support lies on

\[
(p_1+p_2)^2-\Delta^2=4c/r.
\]

The cited spectral theorem averages a full modulus interval for fixed Kloosterman arguments. It does not accept this sparse prime-product modulus selector with a simultaneously moving linked argument. Removing that linkage by positive Cauchy returns the supercritical energy already identified by G550.

Thus current Kuznetsov/spectral modulus averaging does not prove the required logarithm.

---

## 9. Classical prime-pair dispersion and scalar prime theorems

BT/BDH genuinely help on the two structural components above, but on the hard core (6.1) the Fouvry–Shparlinski `c^{1/2}` root term contains no remaining prime congruence density for them to exploit.

Treating each fixed `r` by a scalar prime reciprocal theorem is also insufficient after restoring all `r~R`:

- Irving Theorem 1.1 requires prime length at least `Q^{2/3+delta}` for nontriviality, while here
  \[
  G=P^{\nu/\beta+o(1)},\qquad \nu/\beta\in[4/7,2/3);
  \]
- the stronger fixed-numerator Irving theorem requires the numerator interface that the physical residual cofactor destroys unless one reruns the fixed-cofactor proof; that rerun is exactly the already-audited architecture whose critical prime-pair root branch is under attack here;
- Baker's scalar average becomes fixed-power too large once the entire residual family is restored.

No scalar theorem bypasses the Gram problem.

---

## 10. Weakest clean successor theorem

After removing Sections 4–5, define the hard-core Gram off-diagonal

\[
\mathcal O_r
=
\sum_{n\sim P}^{*}
\sum_{\substack{p_1\ne p_2\sim G\;\mathrm{prime}\\
|p_1-p_2|>G/L^B\\
(p_1-p_2,r)<L^B}}
 v_{p_1}(n)\overline{v_{p_2}(n)}.
\]

A sufficient theorem is

\[
\boxed{
|\mathcal O_r|
\ll
R^{1/2}G^3L^{-4-2\eta+C_{\rm fixed}}
}
\tag{10.1}
\]
uniformly in the fixed adversarial numerator `A=Nh`, exact smooth weights and numerator-gcd layers.

Equivalently: after charging the already-certified fixed source logs, prove an **extra `L^{-2-2eta}` over prime cardinality in the hard Gram off-diagonal**.

This formulation is weaker and more precise than asking for a new pointwise Kloosterman power saving. It targets exactly the arithmetic cancellation which all current positive norms destroy.

---

## 11. Primary-source ledger

Independently cached primary TeX sources under `outputs/G561/sources/` include:

- Irving, arXiv:1301.6372, Lemma 3.2 proof and Theorems 1.1/fixed-numerator theorem;
- Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, current 2026 source, especially `thm:MN-bilinear-forms-composite`;
- Blomer–Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311, `thm:bilinear-forms-balanced-lengths` and `thm:bilinear-forms-general`;
- Blomer–Risager–Shparlinski, *Triple sums of Kloosterman sums and the discrepancy of modular inverses*, `thm:Triple Sum` and `thm:second`;
- Fouvry–Shparlinski, *On a ternary quadratic form over primes*, Lemma 2.1, independently inspected from the primary IMPAN copy.

Exact hashes are preserved in the task-owned source tree and TRACE.

---

## 12. Reusable conclusion

The G550 fixed-r logarithmic obstruction can be sharpened to:

> After arbitrary-log deletion of very close prime pairs and large residual-gcd pairs, the U1 equality obstruction is a hard-core off-diagonal Gram/quasi-orthogonality problem for prime-indexed reciprocal vectors. Current classical dispersion, scalar prime averages, 2026 fixed-modulus complete-Kloosterman bilinear bounds, and current varying-modulus Kuznetsov triple-sum theorems do not supply the required extra `L^{-2-2eta}` under the literal linked modulus/argument geometry.

This is a component reduction and theorem-interface certificate, not a proof of the full transition nucleus.

\[
\boxed{\textbf{Goldbach remains OPEN.}}
\]
