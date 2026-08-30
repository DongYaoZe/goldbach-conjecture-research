# G438 PROVISIONAL — independent fixed-cofactor reciprocity + Irving 3.2/3.4 audit

Date: 2026-08-30
Status: **PROVISIONAL PASS of the narrow theorem interface**, before reading G427 or Parent Route181. Goldbach remains OPEN.

## 1. Exact reciprocity transfer

Fix a nonzero material frequency packet and all subpower data in the Route115 primitive phase. Write the phase as
\[
 e_q\!\left(A\,\overline{cp}\right),
\]
with \((c,q)=1\), \((p,cq)=1\), and the bar in the original phase taken modulo \(q\). Then, with \(\bar p\) taken modulo \(cq\),
\[
\boxed{
 e_q\!\left(A\overline{cp}\right)
 =e_{cq}(A\bar p)\,e_c(-A\bar q\bar p).
}
\tag{G438.1}
\]
Indeed reciprocity for \(c,q\) gives
\[
 \frac{\bar c}{q}+\frac{\bar q}{c}\equiv \frac1{cq}\pmod 1.
\]
Multiplying by \(A\bar p\), where the same integer \(\bar p\) reduces to an inverse of \(p\) modulo both \(q\) and \(c\), yields (G438.1). A finite coprime sanity check over small \((c,q,p,A)\) gave maximum floating error \(2.2\times 10^{-15}\).

For the Route115 giant-prime regime, \(p\asymp P\) and \(c=N^{o(1)}\), hence \(p>c\) for large \(N\), so \((p,c)=1\) automatically. The original inverse already forces \((c,q)=1\) and \((p,q)=1\).

## 2. Splitting q modulo c and multiplicative Fourier expansion

For one unit residue \(r\pmod c\), restrict to \(q\equiv r\pmod c\). Then \(\bar q\equiv\bar r\pmod c\), and the residual factor in (G438.1) is the fixed function
\[
 f_{r,A}(u)=e_c(-A\bar r\bar u),\qquad u\in(\mathbb Z/c\mathbb Z)^\times.
\]
Expand in Dirichlet characters modulo \(c\):
\[
 f_{r,A}(u)=\sum_{\chi\bmod c}\gamma_{r,A}(\chi)\chi(u),
\]
where
\[
 \gamma_{r,A}(\chi)=\frac1{\varphi(c)}
 \sum_{u\in(\mathbb Z/c\mathbb Z)^\times}
 f_{r,A}(u)\overline{\chi(u)}.
\]
Parseval gives
\[
 \sum_\chi |\gamma_{r,A}(\chi)|^2=1,
 \qquad
 \sum_\chi |\gamma_{r,A}(\chi)|\le \varphi(c)^{1/2}\le c^{1/2}.
\tag{G438.2}
\]
Thus a fixed \((h,r,\chi)\) packet has prime phase
\[
 \chi(p)e_{C}(A\bar p),\qquad C=cq,
\]
and its coefficient twist is fixed as \(C\) varies.

## 3. Type-II coefficient independence

Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372v2, Section 3, defines
\[
 W_{a,Q_0}=\sum_{l\sim L,m\sim M\atop (lm,Q_0)=1}
 \alpha_l\beta_m e_{Q_0}(a\overline{lm}),
\]
with arbitrary complex \(|\alpha_l|,|\beta_m|\le1\). Lemma 3.2 is an average over the varying modulus and requires a **fixed** positive integer \(a\), but it imposes no \(L,M\le Q\) hypothesis.

After Vaughan, the character twist satisfies
\[
 \chi(lm)=\chi(l)\chi(m),
\]
so it is absorbed as \(\alpha_l\mapsto\alpha_l\chi(l)\), \(\beta_m\mapsto\beta_m\chi(m)\). These arrays depend on the fixed packet \((h,r,\chi,c)\), but **not** on the transformed modulus \(C=cq\). The source explicitly allows arbitrary bounded arrays; in its Section 4 Vaughan application it also says divisor-bounded Vaughan coefficients are absorbed in the \(Q^\epsilon\) factor. A fixed character or fixed coprimality indicator cannot increase those coefficient sizes.

If the Route115 smooth block has already been Abel/Mellin-separated into a finite/subpower superposition of one-variable weights (as required by its earlier theorem-facing audit), the separation modes likewise stay independent of \(C\). A raw unresolved joint \(p,q\)-weight would not be covered by Irving 3.2; the theorem interface is valid after that standard packet separation, not before it.

## 4. Enlarging C=cq to every C~cQ

For fixed \(r\),
\[
 \{C=cq:q\sim Q,\ q\equiv r\pmod c\}\subset[cQ,2cQ).
\]
After taking absolute values, this subset may be enlarged to all integers \(C\sim cQ\). This does not alter the inner definition: Irving's \((lm,C)=1\) condition is exactly the transformed inverse condition.

On the true subset, \(c\mid C\), so \((lm,C)=1\) implies \((lm,c)=1\). On the enlarged moduli that implication may fail, but extending \(\chi\) as an ordinary Dirichlet character modulo \(c\) simply makes \(\chi(lm)=0\) on non-units. The coefficient remains bounded by 1, so the enlarged sums are still source-legal.

The dyadic relation is exact: \(q\sim Q\Rightarrow C=cq\sim cQ\). Lemma 3.2 has no extra comparison hypothesis between \(L,M\) and the modulus, so the replacement \(Q\mapsto cQ\) creates no hidden range failure.

## 5. Irving Lemma 3.2 — line-by-line interface audit

Primary PDF pages 6–9 were checked visually.

* Statement: any integer \(a>0\), any \(L,M,Q\ge1\), arbitrary bounded coefficient arrays.
* The preliminary coprimality-to-\(a\) assumption is removed inside Irving's proof by factoring \((l,a)\) and \((m,b)\); the final lemma therefore does **not** require \((lm,a)=1\).
* Cauchy is applied after the outer modulus sum and produces a short Kloosterman sum in the modulus variable.
* Irving uses reciprocity internally and Lemma 2.1; the temporary case \(LM^2\ge Q^2\) is declared trivial, so it is not an external hypothesis.
* The final bound is
\[
\boxed{
\sum_{Q_0\sim Q'}|W_{a,Q_0}|
\ll_\epsilon
\left(1+\frac{a}{LMQ'}\right)^{1/2}
\left(Q'LM^{1/2}+Q'^{1/2}L^{5/4}M^{3/2}\right)(aQ')^\epsilon.
}
\tag{G438.3}
\]
No maximum over \(a\) occurs, hence the fixed-numerator feature from (G438.1) is essential for Type II.

Applying (G438.3) with \(Q'=cQ\) is therefore literal.

## 6. A is fixed per material-frequency packet, and the conductor factor is uniform

The Route115 Poisson family has material-frequency length
\[
 H=N^{S+T-1+o(1)}=\frac{PQ}{N}N^{o(1)}
\]
for the two giant scales \(P=N^{S+o(1)}\), \(Q=N^{T+o(1)}\). After the already-certified small-gcd division, the primitive numerator on one frequency is
\[
 A=A_h=hN_0,
 \qquad N_0=N^{1+o(1)},
\]
with all small packet data fixed before the \(p,q\) summations. Thus **A is literally fixed for a fixed nonzero h packet**, though not across the whole h-family.

Uniformly for every material frequency \(|h|\le H\),
\[
 |A_h|\le PQ\,N^{o(1)}.
\]
Since Vaughan has \(LM\asymp P\) and the transformed modulus scale is \(Q'=cQ\),
\[
 \frac{|A_h|}{LMQ'}
 \ll \frac{PQN^{o(1)}}{P\,cQ}
 =N^{o(1)}.
\tag{G438.4}
\]
Hence Irving's conductor/archimedean factor
\[
 \left(1+\frac{|A_h|}{LMcQ}\right)^{1/2}
\]
is uniformly \(N^{o(1)}\) over the **entire** material-frequency range. Negative \(h\) causes no issue: the \(a>0\) statement applies to \(|A_h|\) after conjugating the bounded coefficient arrays. The zero mode is outside this nonzero-frequency interface.

The Route115 observation that the nonzero frequency length is smaller than either giant prime scale also ensures the primitive condition: after excluding giant primes dividing the fixed target, a giant modulus cannot divide a nonzero \(h\), so \((A_h,q)=1\).

## 7. Type I should be left untransformed

For the original modulus \(q\),
\[
 e_q(A\overline{cn})=e_q(a_q\bar n),
 \qquad a_q\equiv A\bar c\pmod q.
\]
On the primitive family \((A,q)=1\), hence \((a_q,q)=1\). Irving Lemma 3.4 gives
\[
\boxed{
 \sum_{q\sim Q}\max_{(a,q)=1}|W_{a,q}|
 \ll_\epsilon (LM+Q^{3/2}L)Q^\epsilon.
}
\tag{G438.5}
\]
Therefore the varying numerator \(A\bar c\) is absorbed directly by the maximum. No reciprocity, residue splitting, character expansion, or transformed-modulus enlargement is needed for Type I.

This is cleaner than invoking the second, fixed-\(a\), clause of Lemma 3.4.

## 8. Vaughan legality

Irving's primary page 10 explicitly uses Vaughan's identity with \(U=V\le x^{1/3}\), \(LM\asymp x\), then reduces to Type I with \(L\le U\) and Type II with \(U\le L\le x/U\). It explicitly notes that divisor-bounded coefficients are absorbed into \(Q^\epsilon\), and that the condition \(lm\asymp x\) can be introduced/removed by Fourier analysis or by modifying the Type-I proof.

The transformation changes only the modulus scale \(Q\to cQ\); it does not change \(x=P\), \(LM\asymp P\), or the Vaughan cutoffs. Neither Lemma 3.2 nor Lemma 3.4 imposes a modulus-vs-\(L,M\) range restriction, so the same cutoffs remain source-legal. Fixed characters modulo \(c\) and fixed \((\cdot,c)=1\) indicators factor across \(lm\) and preserve divisor-boundedness.

Prime powers with base dividing \(c\) can be removed together with the usual Vaughan prime-power error. For the actual giant prime variable \(p\), \(p>c\) already makes \((p,c)=1\) automatic.

## 9. Explicit c=N^{o(1)} loss ledger

A deliberately crude but uniform ledger is:

1. split \(q\) into at most \(\varphi(c)\le c\) unit residue classes;
2. for each residue, multiplicative Fourier costs at most \(\sum_\chi|\gamma|\le c^{1/2}\);
3. replacing \(Q\) by \(cQ\) in Lemma 3.2 multiplies its first main term by \(c\) and its second by \(c^{1/2}\);
4. the epsilon factor changes to \((|A|cQ)^\epsilon\), contributing \(c^\epsilon\) beyond the usual \((|A|Q)^\epsilon\);
5. divisor-bounded Vaughan coefficients, smooth packet separation, and fixed cofactor coprimality cost only the already-allowed \(N^{o(1)}\).

Thus, relative to a formal \(c=1\) Type-II application, the worst crude total cofactor factors are
\[
 c^{5/2+\epsilon}
\quad\text{on the }Q'LM^{1/2}\text{ term},
\qquad
 c^{2+\epsilon}
\quad\text{on the }Q'^{1/2}L^{5/4}M^{3/2}\text{ term}.
\tag{G438.6}
\]
Both are \(N^{o(1)}\). Type I, left untransformed, has no corresponding residue/character loss.

## Provisional theorem-interface verdict

**PASS, narrowly.** Starting from the Route115 primitive nonzero-frequency phase and after the already-required smooth packet separation, Type I can be handled on the original modulus with Irving Lemma 3.4, while Type II can be transferred exactly to modulus \(C=cq\), split by \(q\bmod c\), Fourier-expanded in fixed characters modulo \(c\), enlarged to all \(C\sim cQ\), and then fed literally into Irving Lemma 3.2. The transformed Type-II coefficient arrays are independent of the varying modulus; \(A\) is fixed on each \(h\)-packet; every cofactor loss is subpower; and the Lemma-3.2 conductor factor remains uniformly subpower through the full material-frequency family.

This is only a theorem-interface certification. It does not by itself prove that the surrounding Route119/Route181 exponent budget closes, and it does not prove Goldbach.
