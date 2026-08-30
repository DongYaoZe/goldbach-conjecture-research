# G438 RESULT — hostile source audit of fixed-cofactor reciprocity + Irving Lemmas 3.2/3.4

Date: 2026-08-30  
Durable child: `goldbach-g438-260830`  
Status: **NARROW THEOREM-INTERFACE PASS.** Goldbach remains OPEN.

## Verdict

The fixed-small-cofactor hybrid proposed at the Route115/Route119 interface is **source-legal at the level requested by G438**.

Starting from one hostile-certified primitive nonzero-frequency packet
\[
 e_q\!\left(A\overline{cp}\right),
\]
with fixed subpower cofactor \(c=N^{o(1)}\), one may:

1. leave every Vaughan **Type I** piece on the original modulus \(q\) and use Irving Lemma 3.4, whose maximum over primitive numerator absorbs the varying residue \(A\bar c\pmod q\);
2. for every **Type II** piece, use the exact identity
   \[
   e_q(A\overline{cp})=e_{cq}(A\bar p)e_c(-A\bar q\bar p),
   \]
   split \(q\bmod c\), multiplicatively Fourier-expand the fixed mod-\(c\) factor, put \(C=cq\), enlarge the resulting special subset to all \(C\sim cQ\), and apply Irving Lemma 3.2 with the literal fixed integer numerator \(A\).

For a fixed material frequency \(h\), \(A\) is genuinely fixed across the transformed modulus average. The character-twisted Vaughan coefficient arrays are independent of \(C\), all explicit cofactor losses are \(N^{o(1)}\), and Irving's factor
\[
\left(1+\frac{|A|}{LM\,cQ}\right)^{1/2}
\]
is uniformly \(N^{o(1)}\) over the full Route115 material-frequency range.

This certifies the **Irving theorem interface**, not the entire surrounding Route119 bookkeeping. I do not independently re-promote the whole Route181 closure here. Goldbach remains OPEN.

---

## 1. Independence fence

G438 required that G427 and Parent Route181 not be read before an independent provisional result was frozen.

Before that freeze I independently read:

- `tasks/G438.md`;
- `00_RESEARCH_PROTOCOL.md`;
- Parent Route115;
- Irving's primary paper, A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, especially primary PDF pages 6–10 and 13.

The existing OCR text loses inverse bars, so the primary PDF pages were rendered and checked visually. `PROVISIONAL.md` was then frozen read-only with SHA-256

`22548827568e071bf20e51e166d7ab226c018238a2c421d5fc67ba66782d99b8`.

Only after that freeze were G427 and Parent Route181 opened for comparison. The post-freeze comparison agreed with the independent verdict on the narrow interface.

---

## 2. Exact fixed-cofactor reciprocity lemma

### Lemma

Let \((c,q)=1\) and \((p,cq)=1\). Then for every integer \(A\),
\[
\boxed{
 e_q\!\left(A\overline{cp}\right)
 =e_{cq}(A\bar p)\,e_c(-A\bar q\bar p).
}
\tag{2.1}
\]
Here the inverse in the first factor on the right is modulo \(cq\), while the inverses in the second are modulo \(c\).

### Proof

Additive reciprocity for \(c,q\) gives
\[
 \frac{\bar c_q}{q}+\frac{\bar q_c}{c}
 \equiv \frac1{cq}\pmod1.
\]
Choose \(\bar p\) modulo \(cq\); its reductions are inverses of \(p\) modulo \(q\) and \(c\). Multiplication by \(A\bar p\) gives
\[
 \frac{A\bar c_q\bar p}{q}
 \equiv
 \frac{A\bar p}{cq}
 -\frac{A\bar q_c\bar p}{c}\pmod1,
\]
which is (2.1).

This is an internally proved lemma. A finite sanity check over many small coprime tuples gave maximum numerical discrepancy about \(2.1\times10^{-15}\), confirming the sign and modulus placement.

### Coprimality

The original inverse \(\overline{cp}\pmod q\) already requires \((c,q)=(p,q)=1\). In Route115 the prime variable is giant while \(c=N^{o(1)}\), hence \(p>c\) and \((p,c)=1\) for large \(N\). Thus the transformed inverse modulo \(cq\) is legitimate.

---

## 3. Exact Route115 packet and fixedness of A

The post-freeze G427 comparison gives the packet notation
\[
 m_1=ga,\qquad m_2=gc,\qquad (a,c)=1,\qquad n=N/g,
\]
and after primitive numerator descent
\[
 s=(nh,a),\qquad
 q=p_1\frac as,\qquad
 A=\frac{nh}{s},\qquad
 p=p_2.
\tag{3.1}
\]

For one frozen small packet \((g,a,c,s)\) and one fixed nonzero material frequency \(h\), the integer \(A=nh/s\) is therefore **literally fixed** while \(q\) varies. It is not fixed across different \(h\)'s; Irving Lemma 3.2 must be applied frequency-by-frequency and the frequency family restored afterwards.

The primitive condition is also exact. Because \(s=(nh,a)\),
\[
 (A,a/s)=1.
\]
The giant-prime factor of \(q\) cannot divide a nonzero material frequency because Route115 has frequency length strictly below either giant-prime scale; giant primes dividing the fixed target were already separated as exceptional. Hence
\[
\boxed{(A,q)=1}
\tag{3.2}
\]
on the primitive family.

This is exactly what the untransformed Type-I use of Lemma 3.4 needs.

---

## 4. q mod c split and multiplicative Fourier expansion

Fix one unit residue
\[
 q\equiv r\pmod c,
 \qquad (r,c)=1.
\]
Then (2.1) becomes
\[
 e_q(A\overline{cp})
 =e_{cq}(A\bar p) f_{r,A}(p),
\]
where
\[
 f_{r,A}(u)=e_c(-A\bar r\bar u)
 \quad ((u,c)=1).
\]

The Dirichlet characters modulo \(c\) form an orthonormal basis for functions on \((\mathbb Z/c\mathbb Z)^\times\), so
\[
 f_{r,A}(u)=\sum_{\chi\bmod c}\gamma_{r,A}(\chi)\chi(u),
\tag{4.1}
\]
with
\[
 \gamma_{r,A}(\chi)
 =\frac1{\varphi(c)}
 \sum_{u\in(\mathbb Z/c\mathbb Z)^\times}
 f_{r,A}(u)\overline{\chi(u)}.
\]
Parseval and Cauchy give
\[
 \sum_\chi|\gamma_{r,A}(\chi)|^2=1,
 \qquad
 \boxed{\sum_\chi|\gamma_{r,A}(\chi)|\le\varphi(c)^{1/2}\le c^{1/2}.}
\tag{4.2}
\]

No squarefreeness or primitivity of \(c\) is needed; this is Fourier analysis on the finite unit group.

---

## 5. Type-II coefficient arrays are genuinely independent of C

Irving Section 3 fixes arbitrary complex arrays \(\alpha_l,\beta_m\) with
\[
 |\alpha_l|,|\beta_m|\le1
\]
and studies
\[
 W_{a,Q_0}
 =\sum_{l\sim L,m\sim M\atop(lm,Q_0)=1}
 \alpha_l\beta_m e_{Q_0}(a\overline{lm}).
\tag{5.1}
\]

After a fixed \((h,r,\chi)\) packet, put
\[
 C=cq.
\]
For Vaughan's factorization \(p=lm\), the character in (4.1) satisfies
\[
 \chi(lm)=\chi(l)\chi(m).
\]
Hence it merely changes
\[
 \alpha_l\longmapsto\alpha_l\chi(l),
 \qquad
 \beta_m\longmapsto\beta_m\chi(m).
\tag{5.2}
\]
Those arrays depend on the frozen \((h,r,\chi,c)\) packet, but **not on \(C\)**.

A fixed indicator \(1_{(lm,c)=1}\) also factorizes as \(1_{(l,c)=1}1_{(m,c)=1}\) and can be absorbed the same way. On the enlarged modulus family a Dirichlet character may vanish on a non-unit; that only decreases the coefficient magnitude.

Irving's page-10 Vaughan paragraph explicitly says that the actual Vaughan coefficients are divisor-bounded rather than literally bounded by 1 and that these divisor-function factors are absorbed into the \(Q^\epsilon\) loss. Multiplication by a fixed Dirichlet character or fixed coprimality indicator does not worsen that divisor bound.

**Verdict:** the transformed Type-II arrays are source-legal and modulus-independent.

### Smooth coupled weights

One qualification is necessary and should remain explicit. If the raw Route115 amplitude is still a genuinely joint \(p,q\) weight, Irving 3.2 does not by itself permit a \(q\)-dependent coefficient array. The interface is legal after the standard Route115 Abel/Mellin/tensor packet separation that turns the smooth joint amplitude into a subpower superposition of modulus scalars times prime-side weights. This was already part of the theorem-facing smooth-weight treatment; G438 does not re-prove the full global weight decomposition.

---

## 6. Enlarging the transformed modulus subset is legal

For fixed \(r\),
\[
 \mathcal C_r=
 \{C=cq:q\sim Q,\ q\equiv r\pmod c\}
 \subset[cQ,2cQ).
\]
After absolute values,
\[
 \sum_{C\in\mathcal C_r}|W_{A,C}|
 \le
 \sum_{C\sim cQ}|W_{A,C}|.
\tag{6.1}
\]

Every source condition survives:

- **dyadic range:** \(q\sim Q\) implies exactly \(C=cq\sim cQ\);
- **inverse/coprimality:** on the true subset, Irving's \((lm,C)=1\) is precisely the condition needed for \(\overline{lm}\pmod C\);
- **cofactor support:** because \(c\mid C\) on the true subset, \((lm,C)=1\Rightarrow(lm,c)=1\);
- **enlarged moduli not divisible by c:** fixed character coefficients remain bounded (and may vanish), so Irving's coefficient hypothesis remains true;
- **coefficient independence:** (5.2) does not depend on \(C\);
- **range restrictions:** Lemma 3.2's statement has only \(a>0\) and \(L,M,Q\ge1\); there is no hidden \(L,M\le Q\) assumption.

The temporary condition \(LM^2\le Q^2\) appearing inside Irving's proof is not an external hypothesis: the paper explicitly says the complementary case is trivial before continuing.

---

## 7. Irving Lemma 3.2 line-by-line audit

Primary PDF pages 6–9 were visually checked.

### Literal statement

For every integer \(a>0\), \(L,M,Q\ge1\), and \(\epsilon>0\), Irving proves
\[
\boxed{
\sum_{q\sim Q}|W_{a,q}|
\ll_\epsilon
\left(1+\frac{a}{LMQ}\right)^{1/2}
\left(QLM^{1/2}+Q^{1/2}L^{5/4}M^{3/2}\right)(aQ)^\epsilon.
}
\tag{7.1}
\]

There is no maximum over \(a\), so a fixed numerator is genuinely required.

### Proof checks relevant to G438

1. Irving first assumes \(\alpha_l,\beta_m\) are supported on integers coprime to \(a\).
2. Cauchy is applied to the modulus/m-variable sum.
3. Expansion produces a reciprocal modulus sum; Irving uses additive reciprocity and summation by parts.
4. This is the source of
   \[
   \left(1+\frac{a}{LMQ}\right)^{1/2}.
   \]
5. The diagonal \(m_1=m_2\) is separated.
6. For \(m_1\ne m_2\), the short Kloosterman sum is bounded by Lemma 2.1.
7. The internal branch \(LM^2\ge Q^2\) is declared trivial, so no additional theorem hypothesis arises.
8. Finally Irving removes the temporary coprimality-to-\(a\) assumption by factoring \((l,a)\) and then \((m,b)\), at cost \(a^\epsilon\).

Thus the transformed packet may use (7.1) **literally** with
\[
 Q'=cQ,
 \qquad a=|A|.
\tag{7.2}
\]
For negative \(A\), conjugating the bounded coefficient arrays reduces the absolute-value bound to \(|A|>0\). The zero material frequency is a separate zero-mode problem and is not part of this interface.

---

## 8. Uniform conductor factor over the full material-frequency range

Route115 gives material-frequency length
\[
 H=N^{S+T-1+o(1)}
 =\frac{XQ}{N}N^{o(1)},
\tag{8.1}
\]
where
\[
 X=N^{S+o(1)},\qquad Q=N^{T+o(1)}.
\]
Using the exact packet (3.1),
\[
 |A|=\frac{N}{g}\frac{|h|}{s}
 \le XQ\,N^{o(1)}
\tag{8.2}
\]
uniformly for every nonzero \(|h|\le HN^{o(1)}\).

Vaughan has
\[
 LM\asymp X.
\]
The **literal transformed** Lemma-3.2 factor is therefore
\[
\left(1+\frac{|A|}{LM\,cQ}\right)^{1/2}
\le N^{o(1)}.
\tag{8.3}
\]

This verifies the conductor factor uniformly through the entire material-frequency range. Writing the weaker denominator \(LMQ\), as in an exponent-level ledger that suppresses \(c=N^{o(1)}\), is also safe because \(c\ge1\); the literal source substitution is (8.3).

No target averaging is used: \(N\) sits inside the fixed integer \(A\) for each fixed \(h\).

---

## 9. Type I should remain untransformed

On the original modulus,
\[
 e_q(A\overline{cn})
 =e_q(a_q\bar n),
 \qquad
 a_q\equiv A\bar c\pmod q.
\tag{9.1}
\]
Because the phase is primitive, (3.2) and \((c,q)=1\) imply
\[
 (a_q,q)=1.
\]

Irving Lemma 3.4 states
\[
\boxed{
 \sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
 \ll_\epsilon (LM+Q^{3/2}L)Q^\epsilon
}
\tag{9.2}
\]
for Type I (\(\beta_m=1\)). Thus the varying residue \(a_q=A\bar c\pmod q\) is absorbed by the maximum.

This is exactly why the hybrid works. If Type I were also transformed, the mod-\(c\) character twist would generally replace the source condition \(\beta_m=1\) by \(\beta_m=\chi(m)\), and Lemma 3.4 would no longer apply as stated. Leaving Type I untransformed avoids that obstruction completely.

The second clause of Irving Lemma 3.4, which sums a fixed positive \(a\) without a max at an extra \((aQ)^\epsilon\) cost, is not needed here.

---

## 10. Vaughan cutoffs and product restriction are source-legal

Irving primary page 10 states the exact application architecture:

- replace the prime indicator by \(\Lambda\), with prime powers treated separately;
- use Vaughan's identity with \(U=V\le x^{1/3}\);
- obtain \(LM\asymp x\);
- reduce to Type I with \(L\le U\);
- reduce to Type II with \(U\le L\le x/U\);
- absorb divisor-bounded Vaughan coefficients in the \(Q^\epsilon\) factor;
- remove/insert the condition \(lm\asymp x\) by Fourier analysis (Type II) or by modifying the Type-I proof.

Primary page 13, in the proof of Theorem 1.3, further checks the asymmetric Lemma-3.2 range and obtains for \(x^{1/2}\le L\le x/U\)
\[
\left(1+\frac{a}{xQ}\right)^{1/2}
\left(QxU^{-1/2}+Q^{1/2}x^{11/8}\right)(aQ)^\epsilon,
\tag{10.1}
\]
while Type I contributes \(Q^{3/2+\epsilon}U a^\epsilon\), followed by
\[
 U=\min(x^{1/3},Q^{-1/3}x^{2/3}).
\tag{10.2}
\]

For G438 the Type-II replacement \(Q\mapsto cQ\) leaves \(x=X\), \(LM\asymp X\), and every Vaughan cutoff unchanged. Since \(c=N^{o(1)}\), even re-optimizing (10.2) with \(cQ\) changes only subpower factors, not fixed-power exponents.

Fixed cofactor characters and coprimality indicators factor over \(lm\) and preserve divisor-boundedness. Hence the Vaughan cutoffs/twists are source-legal.

---

## 11. Prime powers and p|c

For the actual giant prime variable \(p\), \(p>c\) makes \((p,c)=1\) automatic.

If one first replaces primes by \(\Lambda\), terms with \((n,c)>1\) in the giant interval can only arise from prime powers whose base divides \(c\). These are included in the usual prime-power error that Irving explicitly removes before Vaughan. Alternatively one may insert \(1_{(n,c)=1}\); after \(n=lm\) it factorizes into fixed coefficient indicators.

Therefore no hidden \((p,c)\) or Vaughan-support obstruction is introduced by the reciprocity step.

---

## 12. Complete c=N^{o(1)} loss ledger

Let \(Q\) denote the original modulus scale and \(cQ\) the transformed one.

1. **Residue split:** at most \(\varphi(c)\le c\) unit classes \(q\bmod c\).
2. **Multiplicative Fourier:** per residue class, (4.2) costs at most \(c^{1/2}\) in \(L^1\) character mass.
3. **Modulus rescale inside Lemma 3.2:**
   \[
   QLM^{1/2}\mapsto c\,QLM^{1/2},
   \]
   \[
   Q^{1/2}L^{5/4}M^{3/2}
   \mapsto c^{1/2}Q^{1/2}L^{5/4}M^{3/2}.
   \]
4. **Epsilon factor:** \((|A|Q)^\epsilon\mapsto(|A|cQ)^\epsilon\), an additional \(c^\epsilon\).
5. **Fixed character/coprimality twists:** no pointwise size loss; only the Fourier \(L^1\) mass above.
6. **Vaughan divisor coefficients / product Fourier removal / smooth packet separation:** the source/project architecture already records these as \(N^{o(1)}\).

Thus a deliberately crude total comparison with a formal \(c=1\) Type-II estimate is
\[
\boxed{c^{5/2+\epsilon}}
\]
for the first Lemma-3.2 term and
\[
\boxed{c^{2+\epsilon}}
\]
for the second.

Since \(c=N^{o(1)}\), neither affects any fixed-power exponent. The Type-I branch, deliberately left untransformed, does not pay the residue/character cost.

---

## 13. Post-freeze comparison with G427 / Parent Route181

After the independent provisional was frozen, G427 and Parent Route181 were read.

The comparison found **no contradiction** with the independent interface audit. In particular, both independently and in G427 one obtains:

- the same exact reciprocity identity and sign;
- the same \(q\bmod c\) split;
- the same \(L^1\le\sqrt{\varphi(c)}\) character cost;
- fixed Type-II arrays after \(\chi(lm)=\chi(l)\chi(m)\);
- legal enlargement from \(C=cq\) to all \(C\sim cQ\);
- Type I left on \(q\) and handled by Lemma 3.4's max;
- fixed \(A=nh/s\) per \(h\)-packet;
- a uniformly harmless material-frequency conductor factor;
- unchanged fixed-power exponents because every \(c\)-loss is subpower.

G427 goes farther and re-integrates the full Route119 exponent map, claiming the nonzero estimate
\[
N^{T/2+11S/8+o(1)}+N^{7T/6+2S/3+o(1)}.
\]
That global exponent restoration is outside G438's requested narrow audit. G438's result should therefore be read as an **independent certification of the critical theorem-facing interface**, not as a second independent reconstruction of every Route119 outer-family and smooth-weight ledger.

---

## 14. Reusable theorem-interface statement

### Fixed-cofactor Irving hybrid lemma

Let \(c=N^{o(1)}\) be fixed. For one fixed nonzero packet suppose
\[
 (c,q)=1,\qquad (A,q)=1,
\]
and consider a prime reciprocal phase
\[
 e_q(A\overline{cp})
\]
with \(p\asymp X\), \(q\sim Q\), and smooth weights already separated so that theorem-facing Vaughan coefficients are independent of the varying modulus.

Then:

1. **Type I:** on the original modulus,
   \[
   e_q(A\overline{cn})=e_q((A\bar c)\bar n),
   \]
   and Irving Lemma 3.4 applies through its max over primitive numerator.

2. **Type II:** after splitting \(q\bmod c\),
   \[
   e_q(A\overline{cp})
   =e_{cq}(A\bar p)e_c(-A\bar q\bar p),
   \]
   and multiplicative Fourier expansion of the mod-\(c\) factor produces fixed character twists of total \(L^1\) mass at most \(c^{1/2}\) per residue class. With \(C=cq\), the transformed modulus subset can be enlarged to all \(C\sim cQ\), and Irving Lemma 3.2 applies with literal fixed numerator \(A\).

3. If \(LM\asymp X\) and
   \[
   |A|\ll XQ\,N^{o(1)},
   \]
   then its literal conductor factor satisfies
   \[
   \left(1+\frac{|A|}{LM\,cQ}\right)^{1/2}=N^{o(1)}.
   \]

All additional cofactor costs are \(N^{o(1)}\).

**Classification:** exact reciprocity = `proved_lemma`; Irving bounds = `literature`; application interface = `literature-dependent / hostile-audited`; Goldbach = `open`.

---

## Goldbach

Nothing in G438 proves binary Goldbach or changes the protocol-level status of the conjecture.

\[
\boxed{\text{Goldbach remains OPEN.}}
\]
