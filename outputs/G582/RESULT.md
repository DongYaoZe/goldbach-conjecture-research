# G582 RESULT — direct I30 far-core double-Kloosterman audit

Date: 2026-08-31
Durable child: `goldbach-g582-260831`

## Verdict

**NO CURRENT UNCONDITIONAL FAR-CORE DELETION; SHARPER LITERAL DOUBLE-KLOOSTERMAN / SPARSE-QUADRATIC-LEVEL TARGET. Goldbach remains OPEN.**

Treating Route241 as certified and G569 only as a candidate input, G582 independently rederives the lcm completion used in the proposed far core and audits the strongest current Pascadi, Blomer--Pascadi, Blomer--Risager--Shparlinski and Kuznetsov interfaces.

On the compulsory primitive cross-gcd sector
\[
g=(l_1m_1,l_2m_2)=1,
\]
put
\[
a=l_1m_1,\qquad b=l_2m_2,
\qquad a,b=P^{1+o(1)}.
\]
After reciprocity and Poisson in the physical transformed modulus `C~P`, the exact nonzero-frequency kernel is
\[
\boxed{
\frac{P}{ab}
\sum_k W_{a,b}(k)
S(-A,k\bar b;a)S(A,k\bar a;b),
}
\tag{1}
\]
where `|k|<<P^{1+o(1)}` and
\[
S(-A,k\bar b;a)S(A,k\bar a;b)
=S(A(a-b),k;ab).
\tag{2}
\]
The bars in (1) are modulo the opposite factor. The coefficient arrays remain the original uncompressed
\[
\alpha_{l_1}\beta_{m_1}
\overline{\alpha_{l_2}\beta_{m_2}}.
\]
No physical Möbius/kappa sign is credited after this positive second-moment reduction.

The absolute natural size of the primitive `(a,b,k)` family is
\[
P^{3+o(1)}.
\]
The inherited sufficient second-moment target is
\[
P^{11/4-\delta},
\]
so the genuinely missing gain is only
\[
\boxed{P^{1/4+\delta}.}
\tag{3}
\]

G582 finds no printed theorem which supplies (3) while retaining the coupled moving factorization. It does, however, sharpen the theorem-facing obstruction in two ways:

1. **Fixed-lcm complete-Kloosterman theorems are already nontriviality-wrong before family restoration.** For `c=ab~P^2`, the actual fixed-`c` problem has one singleton difference argument and one `k` interval of length `P`, i.e. the extreme unequal geometry `(M,N)=(P,1)`, not the advertised `sqrt(c) x sqrt(c)` balanced geometry.
2. **The remaining spectral target can be written as a sparse quadratic-level Kuznetsov problem.** With `d=a-b`, one has
   \[
   c=ab=b(b+d),\qquad |d|>P^{3/4-\eta},
   \]
   and the hard kernel is `S(Ad,k;b(b+d))`. A theorem gaining only `P^{1/4+delta}` in this `b`-level average suffices; full square-root cancellation in `b` would give the stronger final scale `P^{5/2+o(1)}`.

No whole I30 deletion and no Goldbach conclusion follows.

---

## 1. Certified / candidate starting anatomy

Route241 is treated as certified. It deletes all fixed-margin large cross-gcd layers
\[
(l_1m_1,l_2m_2)\ge P^{1/6+\varepsilon}
\]
from the opened positive second moment, with
\[
\mathcal M_G^{\rm off}\ll P^{3+o(1)}G^{-3/2}.
\]
Therefore the live certified cross-gcd range is
\[
(l_1m_1,l_2m_2)\le P^{1/6+o(1)}.
\tag{4}
\]

G569 is not promoted here. Its proposed additional localization is used only as the assigned hard-core hypothesis:
\[
(l_i,m_i)\le P^{1/8+o(1)},
\tag{5}
\]
\[
|l_1m_1-l_2m_2|>P^{3/4-\eta}.
\tag{6}
\]
The completion algebra needed below is independently rederived in Sections 2--3.

---

## 2. Exact reciprocity and completion

Let
\[
n_1=ga,\qquad n_2=gb,\qquad(a,b)=1,
\]
and
\[
L=[n_1,n_2]=gab.
\]
On the inverse support `(C,n_1n_2)=1`, additive reciprocity gives
\[
 e_C(A\bar n_1)\overline{e_C(A\bar n_2)}
 =e\!\left(\frac{A(b-a)}{CL}\right)
  e_L\!\left(A(a-b)\bar C\right).
\tag{7}
\]
Also
\[
(a-b,ab)=1.
\tag{8}
\]
Thus the product difference creates no new numerator gcd against the coprime quotient factors; any nonprimitive numerator is inherited from `A`.

The archimedean factor in (7) has only the inherited `P^{o(1)}` smooth variation. For a smooth dyadic modulus localizer `Psi`, Poisson on residue classes modulo `L` gives
\[
\sum_{(C,L)=1}\Psi(C/P)e_L(B\bar C)
=
\frac{P}{L}\sum_{k\in\mathbb Z}
\widehat\Psi(kP/L)S(B,k;L),
\tag{9}
\]
up to the harmless Fourier sign convention. Hence
\[
|k|\ll L/P\,P^{o(1)}.
\tag{10}
\]
For `g=1`, `L=ab~P^2`, so the material dual length is `P^{1+o(1)}`.

Equation (9) is a direct Fourier identity, not a theorem-level saving.

---

## 3. Primitive `g=1`: the exact double-Kloosterman kernel

For `g=1`, CRT gives
\[
\boxed{
S(A(a-b),k;ab)
=
S(-A,k\bar b;a)
S(A,k\bar a;b).
}
\tag{11}
\]
This identity was independently finite-checked by the G582 checker.

A useful equivalent scaling identity is
\[
S(-A,k\bar b;a)=S(-A\bar b,k;a),
\qquad
S(A,k\bar a;b)=S(A\bar a,k;b),
\tag{12}
\]
but (12) does not remove the coupling: the first Kloosterman argument still depends on the opposite modulus factor.

The hard primitive contribution therefore has the literal shape
\[
\boxed{
\begin{aligned}
\mathfrak D_{\rm prim}
=&
\sum_{\substack{l_1,m_1,l_2,m_2\asymp P^{1/2}\\
(l_i,m_i)\le P^{1/8+o(1)}\\
(l_1m_1,l_2m_2)=1\\
|l_1m_1-l_2m_2|>P^{3/4-\eta}}}
\alpha_{l_1}\beta_{m_1}
\overline{\alpha_{l_2}\beta_{m_2}}
\\ &\qquad\times
\frac{P}{ab}
\sum_{|k|\ll P^{1+o(1)}}
W_{a,b}(k)
S(-A,k\bar b;a)S(A,k\bar a;b),
\end{aligned}}
\tag{13}
\]
with `a=l_1m_1`, `b=l_2m_2`.

Using Weil separately in (13):
- there are `P^{2+o(1)}` uncompressed quadruples;
- there are `P^{1+o(1)}` material `k`;
- the product of the two Weil bounds is `P^{1+o(1)}`;
- `P/(ab)=P^{-1+o(1)}`.

Therefore
\[
\boxed{\mathfrak D_{\rm prim}\ll P^{3+o(1)}}
\tag{14}
\]
is the natural positive size, and (3) is exact.

---

## 4. New fixed-lcm test: Pascadi is too unbalanced even before restoring lcm moduli

Fix one full lcm
\[
c=ab\asymp P^2.
\]
For fixed `c`, the number of balanced divisor-pair representations `c=ab` is only `P^{o(1)}`. Thus the moving first argument `A(a-b)` is a `P^{o(1)}` family of singletons, while `k` occupies an interval of length `P`.

This gives a more favorable and more accurate fixed-modulus test than pretending that both Kloosterman arguments occupy length `P` intervals.

### Pascadi Theorem 7.1

Pascadi's current factorable-modulus theorem has
\[
\|\alpha\|\|\beta\|c^{1+o(1)}
\left(
\frac{dM^3N}{c^3}
+
\frac{fM^2}{c^2}
+
\frac f{d^2}
\right)^{1/6}.
\tag{15}
\]
Grant the most favorable balanced factorization of `c=ab` and primitive numerator, with
\[
M=P,\quad N=1,\quad c=P^2,\quad d=f=P.
\]
Then the parenthesis in (15) is `P^{-1+o(1)}`. Since the singleton-by-`k` coefficient norms contribute `P^{1/2+o(1)}`,
\[
\boxed{
\text{Pascadi fixed-}c\text{ RHS}=P^{7/3+o(1)}.
}
\tag{16}
\]
But the direct fixed-`c` Weil sum over `k` is only
\[
P^{2+o(1)}.
\tag{17}
\]
Thus (16) is **worse than the direct fixed-`c` bound by `P^{1/3}`**. The celebrated balanced factorable saving is not the relevant geometry after the product pair is frozen.

This is a theorem-interface no-go, not a lower bound for the actual sum.

---

## 5. New fixed-lcm test: Blomer--Pascadi is also pointwise worse than direct Weil

For the all-moduli Blomer--Pascadi theorem, substitute
\[
c=P^2,\qquad M=P,\qquad N=1.
\]
In their exact function `H(M,N,c)`, the five relevant power exponents are
\[
-\frac1{16},\quad -\frac18,
\quad -\frac1{15},\quad -\frac5{18},
\quad -\frac1{15}.
\]
Hence the binding term is
\[
H(P,1,P^2)=P^{-1/16+o(1)}.
\]
With coefficient norm product `P^{1/2+o(1)}` and `c=P^2`, the theorem gives
\[
\boxed{
P^{39/16+o(1)}.
}
\tag{18}
\]
Again the direct fixed-`c` Weil benchmark is `P^{2+o(1)}`. Therefore the current Blomer--Pascadi theorem is worse by
\[
\boxed{P^{7/16+o(1)}}.
\tag{19}
\]
So applying the fixed-modulus record and then hoping to recover the varying `a,b` family cannot be the solution: the theorem has already lost before that restoration step.

---

## 6. Fixed-`a` Pascadi modulus average: the common divisor is legal, but moving singleton support kills the gain

There is a genuine near-match not fully exposed by the coarse G569 discussion.

Fix
\[
a\asymp P.
\]
Then the lcm moduli
\[
c=ab\asymp P^2,\qquad b\asymp P,
\]
all share the **fixed common divisor**
\[
q=a.
\]
This is exactly the structural hypothesis of Pascadi's modulus-average corollary. Moreover that corollary explicitly allows modulus-dependent coefficient arrays dominated by fixed envelopes.

The obstruction is the moving singleton
\[
B(c)=A(a-b)\pmod c.
\]
The corollary does not charge only one `m` per modulus; it charges the fixed envelope containing all positions used as `b` varies.

Even in the favorable hypothetical case where all `B(c)` lie in a single interval of length `P`, take
\[
C=P^2,\qquad q=d=f=P,\qquad M=N=P.
\]
The source RHS before the Poisson factor is
\[
P^{23/6+o(1)}.
\]
After the inherited `P/c=P^{-1+o(1)}` completion factor, the fixed-`a` bound is
\[
\boxed{P^{17/6+o(1)}},
\tag{20}
\]
whereas direct Weil gives only `P^{2+o(1)}` for that fixed `a`. Thus even this gifted short-span version is worse by `P^{5/6}`.

For the full uniform G582 numerator range there is no certified reason that `B(c)` stays in a `P`-length interval. In the safe full-residue envelope, the source specialization is still worse. Hence no nonempty uniform far-core deletion arises from the current fixed-common-divisor corollary.

---

## 7. BRS / one-level Kuznetsov: fixing the difference fixes the argument but makes the modulus sparse quadratic

Write
\[
d=a-b.
\]
Then
\[
|d|>P^{3/4-\eta},
\qquad
c=ab=b(b+d),
\tag{21}
\]
and (2) becomes
\[
S(Ad,k;b(b+d)).
\tag{22}
\]
For fixed `(d,k)`, the Kloosterman arguments are now fixed integers and the modulus varies. This is exactly the direction in which a Kuznetsov theorem would be desirable.

Blomer--Risager--Shparlinski prove, for a **full modulus interval**,
\[
\sum_{m\sim M}\sum_{n\sim N}
\left|\sum_{c\le X}S(m,n;c)\right|
\ll
\left(MNX+(MN)^{2/3}X^{7/6}\right)(MNX)^{o(1)},
\tag{23}
\]
and their proof is a standard level-one Kuznetsov/spectral-large-sieve argument. The source also proves a corresponding second moment.

But (22) does not sum over a full or smoothly weighted interval of moduli. It is supported on the sparse quadratic sequence
\[
\boxed{c=b(b+d)}.
\tag{24}
\]
The BRS theorem has no arbitrary modulus coefficient/selector in (23); the arbitrary sequence in its spectral large sieve lives on the **Kloosterman argument/frequency side**, not on the modulus side. Replacing (24) by the complete `c` interval is not a valid upper-bound enlargement of an oscillatory sum.

Assing--Blomer--Li's Kuznetsov framework has the same decisive issue in another form: the spectral formula accepts independently organized modulus/progression parameters, while here the level `b(b+d)`, the difference `d`, both product factorizations and the fixed target numerator are algebraically locked.

Thus present one-level Kuznetsov does not attach literally.

---

## 8. Why reciprocity and Cauchy re-orderings do not decouple the two factors

The scaling rule
\[
S(m,n;c)=S(mr,n\bar r;c),\qquad(r,c)=1,
\]
can move the opposite-factor inverse from one Kloosterman argument to the other, but cannot remove it from both factors simultaneously.

If one first bounds either factor in (1) by Weil, the remaining factor becomes a standard one-modulus object but the only cross-coupling that could supply (3) has been discarded.

If one Cauchy-squares in `a`, `b`, or `k` before obtaining a cross-coupled gain, the resulting positive diagonal contains the natural complete Kloosterman energy and returns to `P^{3+o(1)}` at the second-moment level. This is compatible with the exact critical large-sieve diagnostics in G540/G541.

Finally, Fourier completion in `k` simply inverts (9): the complete Fourier transform of the `k`-Kloosterman sequence is a reciprocal phase. It does not create a new independent averaging variable.

These are algebraic/normalization observations, not impossibility theorems for every future spectral argument.

---

## 9. Sharpest literal successor theorem found by G582

The best new formulation is a **sparse-quadratic-level double-Kloosterman theorem**.

For fixed small `eta>0`, preserve the uncompressed variables and the conditions (5)--(6), together with `g=1`. Put `d=l_1m_1-l_2m_2`, `b=l_2m_2`, so `a=b+d`. Prove, uniformly in the legal fixed target numerator/localizers,
\[
\boxed{
\begin{aligned}
&\sum_{\substack{d:\ P^{3/4-\eta}<|d|\ll P}}
\sum_{|k|\ll P^{1+o(1)}}
\left|
\sum_{\substack{l_1,m_1,l_2,m_2\asymp P^{1/2}\\
 l_1m_1-l_2m_2=d\\
(l_i,m_i)\le P^{1/8+o(1)}\\
(l_1m_1,l_2m_2)=1}}
\alpha_{l_1}\beta_{m_1}
\overline{\alpha_{l_2}\beta_{m_2}}
\\ &\qquad\qquad\qquad\times
W_{a,b}(k)
S(-A,k\bar b;a)S(A,k\bar a;b)
\right|
\ll P^{15/4-\delta+o(1)}.
\end{aligned}}
\tag{25}
\]
Because `P/(ab)=P^{-1+o(1)}`, (25) implies
\[
\mathfrak D_{\rm prim}\ll P^{11/4-\delta+o(1)}.
\]

Equivalently, by (11), the inner kernel in (25) is
\[
S(Ad,k;b(b+d)).
\tag{26}
\]
Thus (25) asks for only a `P^{1/4+delta}` saving from the natural unnormalized `P^4` sparse-level size.

### Calibration

If one had genuine square-root cancellation in the `b` / factorization-level direction for fixed `(d,k)`, then
\[
\sum_b S(Ad,k;b(b+d))
\quad\text{would have size}\quad P^{3/2+o(1)}
\]
instead of `P^{2+o(1)}`. Restoring the `d,k` families and the `P/(ab)` factor would give
\[
\boxed{P^{5/2+o(1)}},
\tag{27}
\]
which lies below `P^{11/4}` by the fixed margin `P^{-1/4}`.

Therefore a full square root is not required. Any theorem supplying more than one quarter of a `P`-power across this sparse quadratic level/factorization average is enough.

This is substantially more specific than “improve Irving” or “use two Kuznetsov formulas”: the missing theorem must accept the linked level
\[
b(b+d),
\]
the same material `k`, the fixed adversarial `A`, and the original two balanced factorizations without replacing them by arbitrary independent variables.

---

## 10. Classification ledger

| claim | status |
|---|---|
| Route241 large-cross-gcd deletion | **certified project input** |
| G569 far-difference localization | **candidate input only; not promoted by G582** |
| reciprocity (7), Poisson normalization (9), CRT factorization (11) | **proved algebra / independently checked** |
| natural primitive far-core scale `P^3` and required gain `P^(1/4+delta)` | **proved exponent ledger** |
| Pascadi fixed-`c` `(P,1)` specialization `P^(7/3)` | **literature-dependent + exact substitution** |
| Blomer--Pascadi fixed-`c` `(P,1)` specialization `P^(39/16)` | **literature-dependent + exact substitution** |
| fixed-`a` Pascadi common-divisor attachment is structurally legal | **literature-dependent interface check** |
| fixed-`a` current theorem yields a useful far-core saving | **NO** |
| BRS full-modulus Kuznetsov accepts sparse `c=b(b+d)` selector | **NO, not in printed theorem** |
| current two-level/spectral theorem proves (25) | **not found / OPEN** |
| nonempty unconditional G582 far-core deletion | **NONE** |
| Goldbach conjecture | **OPEN** |

---

## 11. Primary/current source ledger

Directly inspected local primary sources:

1. **Alexandru Pascadi**, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, current GAFA paper (published 2026-08-21), especially Theorem 7.1 / `thm:MN-bilinear-forms-composite` and `cor:MN-bilinear-forms-avg-c`. Local TeX SHA-256:
   `89bbb2e677d13d8f1f8a0b6e5f3c95bbaaf9152bb67bb6f628a3d5927330425b`.
2. **Valentin Blomer and Alexandru Pascadi**, *Bilinear forms with Kloosterman sums via quadratic characters*, arXiv:2607.24311 (2026-07-27), especially `thm:bilinear-forms-general`. Local TeX SHA-256:
   `77e8455fe4cc18f7d58aa0da9950023f093a8a300ef5538da92682473e840400`.
3. **Valentin Blomer, Morten S. Risager, Igor E. Shparlinski**, *Triple sums of Kloosterman sums and the discrepancy of modular inverses*, JLMS 112 (2025) / arXiv:2411.17823, `thm:Triple Sum`, `thm:second`, and the underlying Kuznetsov Lemma `lem2a`. Primary TeX SHA-256:
   `5685a5fcd90f180e36f7270f23b3e79213e73a6b3812ab9c92d488b0193e59f1`.
4. **Edgar Assing, Valentin Blomer, Junxian Li**, *Uniform Titchmarsh divisor problems*, especially the Kloosterman/Kuznetsov theorem `thm-dr`. Local TeX SHA-256:
   `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`.

Project hashes:

- Route241: `c0d047075cf4aee4b0636087eeff1372b9d23a456d3ff62f4377d450e1799fa5`;
- G569 RESULT: `14c5077898b937a5e4cbc6d6aeae97803836c35382ff5975b5a32f8c72886ad4`;
- G540 RESULT: `aa1a95b687769acc90007365f3aacc940e1fbf61ad9a5e3aa519690a96b4a1f8`;
- G541 RESULT: `4f5fe009b95e990a4eabbf45b996125c73be4d52df1820d1131d4c267e32c510`.

`checker.py` verifies the exact exponent substitutions and finite algebra diagnostics. Finite computation is not used as a proof of an infinite analytic estimate.

No Lean/lake was used. No push was performed.

## Final status

G582 supplies **no new unconditional far-core deletion**. It does sharpen the obstruction from a generic varying-lcm mismatch to the explicit sparse quadratic-level theorem (25): gain `P^(1/4+delta)` while retaining the same `(d,b,k)` coupling and the uncompressed two-factor Type-II coefficients.

**Goldbach remains OPEN.**
