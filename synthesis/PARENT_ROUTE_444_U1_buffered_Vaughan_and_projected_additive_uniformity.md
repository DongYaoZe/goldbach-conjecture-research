# Route444 — buffered U1 Vaughan reduction and projected additive uniformity

Canonical current proof: outputs/PARENT_2026-09-05_U1BUFFER/RESULT.md.
Next concrete investigation: outputs/PARENT_2026-09-05_U1BUFFER/NEXT.md.

For beta in a compact subset of (9/16,7/12), put P=N^beta, Q=N^(1/2), H=P/Q. From the inherited physical pre-Cauchy and restoration inputs, fix
\[
0<\eta\le1/36,\quad Z=N^{1/12+\eta},\quad R=N^{1/6-2\eta}.
\]
An exact asymmetric Vaughan identity deletes all Type I and all proper-prime-power descendants with total error
\[
N^{1-\eta+o(1)}.
\]
At eta=1/36 this is N^(35/36+o(1)).

The remaining genuine packet has one prime p>R, a complementary m>Z, and coefficient
\[
(\log p)b_Z(m),\qquad b_Z(m)=-\sum_{d|m,\ d\le Z}\mu(d).
\]
Every oriented Type-II cell has U/H>=N^eta and V/Q<=N^-eta. Every primitive h/u denominator is >=N^(eta-o(1)); on short-prime support the modular ratio map is injective after the existing target-gcd deletion.

The coefficient b_Z is nonzero only on the rough m component, where it equals -1 and Omega(m)<=4, or on rad_{<=Z}(m)>Z. Their signs are retained jointly.

A separate exact convolution argument, plus Davenport, proves arbitrary-log additive uniformity for b_Z even with the full projector (m,q)=1, uniformly for polynomial-size q. The Euler-product truncation proof is included in RESULT.md section 10.

The covariance with the actual reciprocal phase is still OPEN. The known complete Kloosterman L2 bound remains globally neutral N^(1+o(1)); neither the buffer nor additive uniformity is labeled a proof of a new reciprocal saving.

Exact checks pass: 50400 formal-log Vaughan identities; 16724 coefficient-support cases; 14400 projector identities; 40 modular configurations; 2238 injective ratio edges. TRACE U001--U015 records the small proof steps.

This is a parent component proof from declared inputs, awaiting independent adversarial review. U1 and binary Goldbach remain OPEN; Route441 remains the detailed entry point for the other covariance branches.
