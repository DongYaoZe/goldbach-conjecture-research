# U1 buffered Vaughan continuation: fine-step TRACE

Continuation of SOURCEGATE S019. Binary Goldbach and UPC remain OPEN.

## U001 — keep the full Type-I range instead of sending it into covariance

For Vaughan cutoff Z, the exact identity is Lambda=mu_{<=Z}*log - mu_{<=Z}*1*Lambda_{<=Z} + Lambda_{<=Z} + (mu_{>Z}*1)*Lambda_{>Z}. The full Type-I short factor is <=Z^2. Irving's elementary Type-I bound summed over q~Q gives P+Q^(3/2) Z^2, up to N^{o(1)}, also with the fixed numerator N h by the divisor bound sum_{q~Q}(Nh,q)<<Q N^{o(1)}. The normalized rapidly decaying h sum has total mass N^{o(1)}.
Therefore there is no requirement to place the intermediate Type-I lengths Z..Z^2 into the missing covariance theorem.
Next: choose a cutoff strictly above the physical h scale.

## U002 — choose the balanced cutoff Z=N^(1/9)

Let beta lie in a compact subset of (9/16,7/12), P=N^beta, Q=N^(1/2), H=P/Q, and Z=N^(1/9). The full Type-I exponent is 3/4+2/9=35/36<1. Vaughan legality Z<=P^(1/3) holds throughout this strip.
Every genuine Type-II cell can be oriented Z<=U<=P^(1/2), V=P/U<=P/Z. At the top beta=7/12, U/H>=N^(1/36) and V/Q<=N^(-1/36). Thus, after the polylogarithmic h truncation, |h|<u in every surviving cell.
The choice 1/9 balances the full Type-I margin 1/4-2z and the top-end ratio/support margin z-1/12, both 1/36.
Next: check the exact primitive-ratio consequences of this buffer.

## U003 — all bounded-denominator ratio channels disappear from support

Write h/u=a/b in lowest terms, h nonzero and u~U. Since |a|>=1, b=u/gcd(|h|,u)>=u/|h|. Hence every surviving primitive denominator is at least N^(1/36-o(1)), uniformly up to the top beta endpoint. No nonzero integer-ratio channel survives. This is an actual support exclusion obtained by an exact decomposition; no cancellation or new covariance estimate is claimed.
For the Lambda-on-short-side branch, restrict u first to prime powers. Distinct prime powers in one half-open dyadic interval have distinct prime bases, unless they are equal, and hence are coprime. Equality h1/u1=h2/u2 would force u1|h1 when u1!=u2, impossible because |h1|<u1. Thus the map (h,u)->h/u is injective on that branch.
Next: pass to modular ratios using the already proved good-target-gcd lift.

## U004 — proper prime powers on the short Lambda side gain U^(-1/4)

For d=(N,q)<=N^(1/8), G1043's strict-cell inequality 2H(log N)^B P^(1/2)<q/d implies every modular collision lifts to h1u2=h2u1. U003 therefore makes Gamma exactly collision-free on a short Lambda prime-power dyadic cell.
There are O(U^(1/2) log U) proper prime powers u~U. Their squared ratio-vector norm is at most H U^(1/2) N^{o(1)}, while the complementary Fourier norm is at most (q V)^(1/2)N^{o(1)}. With the exact Kloosterman norm q and normalization 1/(Hq), the packet is bounded by q U^(-1/4)N^{o(1)}. As U>=Z, positive q restoration costs at most N^(35/36+o(1)).
This is a power-saving component theorem from exact geometry; it does not estimate the surviving prime-u covariance.
Next: account separately for proper prime powers on the long Lambda side.

## U005 — proper prime powers on the long Lambda side are smaller by a trivial count

When Lambda is on v~V with V>=P^(1/2), proper prime powers contribute at most U V^(1/2)N^{o(1)}=P V^(-1/2)N^{o(1)} per modulus after normalized h restoration. Summing q~Q gives Q P^(3/4)N^{o(1)}, with top exponent 1/2+(3/4)(7/12)=15/16<35/36.
The previously isolated bad-target-gcd moduli have top exponent 23/24<35/36. Thus full Type I and both proper-power sides can all be placed in one O(N^(35/36+o(1))) error, subject to the inherited physical normalization and fixed-depth separation.
Next: test the exact identity and collision claims on finite cases, then state the remaining actual coefficient class.

## U006 — finite identity and modular support checks pass

exact_checks.py verified 16800 exact formal-log Vaughan identities (not floating logarithms), 40 modular lift configurations and 2238 injective ratio edges, as well as all rational exponents in U002-U005. It also records the composite-support collision 2/10=3/15: the injectivity conclusion must stay restricted to the short Lambda prime-power support.
Finite checks supplement the written proofs and do not certify an asymptotic covariance theorem.
Next: test whether the two Vaughan cutoffs can be separated without losing the positive margins.

## U007 — asymmetric cutoffs yield an explicit tradeoff family

Fix 0<eta<=1/36. Set Z=N^(1/12+eta) for the Mobius cutoff and R=N^(1/6-2eta) for the Lambda cutoff, so R>=Z. The exact identity becomes Lambda=mu_{<=Z}*log-mu_{<=Z}*1*Lambda_{<=R}+Lambda_{<=R}+(mu_{>Z}*1)*Lambda_{>R}.
The full Type-I short factor is <=ZR=N^(1/4-eta), hence its global bound is N^(1-eta+o(1)). Every genuine Type-II variable is >=Z, while the Lambda variable is >=R. Thus U/H>=N^eta, V/Q<=N^-eta at the beta=7/12 endpoint, and every primitive ratio denominator is >=N^(eta-o(1)).
For short-Lambda proper powers the gain is at least R^(-1/4). Since (1/6-2eta)/4>=eta exactly when eta<=1/36, their restored error also fits N^(1-eta+o(1)). Long powers and bad gcd already fit. Eta=1/36 recovers the symmetric U002 choice; eta=1/72 gives Z=N^(7/72), R=N^(5/36).
Next: state the exact surviving Vaughan coefficient and avoid an arbitrary-vector replacement.

## U008 — the surviving coefficient is a prime times one truncated divisor sum

After the above deletions, every remaining exact atom has one genuine prime p>R and a complementary integer m>Z, pm~P, with coefficient (log p)*b_Z(m), up to the inherited separated weights, where b_Z(m)=sum_{d|m,d>Z}mu(d)=-sum_{d|m,d<=Z}mu(d). The still-live physical q,h coefficients remain in their original chronology.
This is a sharper source target than arbitrary complete vectors or arbitrary unrelated Type-II sequences. The prime is on either the short or long side. On the short-prime side, the modular ratio map is injective after the already recorded gcd deletion.
Next: identify what cancellation is actually present in b_Z, rather than assuming a Mobius random-sign gain.

## U009 — rough constant-sign core and small-prime-radical support split

If P^-(m)>Z, then b_Z(m)=-1 exactly. Moreover m<=P/R=N^(beta-1/6+2eta), while Z^5=N^(5/12+5eta); since beta<7/12, m<Z^5 by a fixed power margin at least 3eta. Hence every such rough m has at most four prime factors counted with multiplicity.
Let R_Z(m)=product of the distinct primes <=Z dividing m. If 1<R_Z(m)<=Z, every squarefree divisor formed from these primes lies below Z, so sum_{d|m,d<=Z}mu(d)=prod_{p|R_Z(m)}(1-1)=0. Thus b_Z(m) can be nonzero only if m is Z-rough, or R_Z(m)>Z.
This exactly divides the remaining coefficient support into a constant-sign rough <=4-factor core and a small-prime-radical >Z component. It does not prove either oscillatory contribution small.
Next: extend the finite identity checks to asymmetric cutoffs and save the theorem statement.

## U010 — asymmetric and support certificates pass

The extended checker now verifies 50400 exact formal-log identities, 16724 truncated-divisor support cases, the previous 40 modular configurations and 2238 injective edges. Exact examples eta=1/36,1/72,1/1000 satisfy every cutoff/error inequality. This is a direct verification of algebra and finite support, not a substitute for the asymptotic arguments.
Next: inspect which simple tests already cancel against b_Z.

## U011 — b_Z has arbitrary-log cancellation against every additive character

Import Davenport's uniform estimate sum_{n<=X}mu(n)e(alpha n)<<_A X(log X)^(-A), as explicitly recalled by Tao in his 2021-07-05 primary research note, equation before the U^2 bound:
https://terrytao.wordpress.com/2021/07/05/quantitative-bounds-for-gowers-uniformity-of-the-mobius-and-von-mangoldt-functions/
For Z=N^zeta with fixed zeta>0 and Z<M<=N^C,
sum_{m<=M}b_Z(m)e(alpha m)
=sum_{k<=M/Z}sum_{Z<d<=M/k}mu(d)e(alpha k d).
Uniform Davenport bounds both endpoints of each inner sum. Summing M/k+Z over k costs O(M log N), so the result is <<_{A,zeta,C} M(log N)^(-A) after requesting A+2 at source. The same is true on ordinary intervals by endpoint subtraction and for fixed/polylogarithmic variation weights by Abel summation.
This statement concerns the unprojected b_Z. It does not silently include an arbitrary large-modulus unit projector or the reciprocal test e_q(Nh/(p m)). In particular, zero-mean cancellation can occur between the rough constant-sign part and the small-prime-radical part; those two parts must remain signed until a valid theorem applies.
Next: formulate the remaining reciprocal covariance as a joint target, not two separately positive norms.

## U012 — neutral norm is still neutral after the buffer

For the surviving full coefficient class, the known energies remain ||Gamma||_2^2<<H U N^{o(1)} and ||Bhat||_2^2<<q V N^{o(1)}. Because UV=P~Hq, their product is Hq N^{o(1)}, regardless of the enlarged cutoff. The exact complete Kloosterman norm q therefore still yields only |T_q|<<qN^{o(1)} and a global N^{1+o(1)} bound.
The new buffer deletes explicit support/component families, but a shorter complementary interval alone supplies no extra covariance power. The open theorem must use the actual prime/b_Z reciprocal structure (including unit projectors and physical q,h data), or exploit the signed modulus aggregate before positivity.
Next: save the stand-alone theorem, source/input ledger, and a concrete next proof target.

## U013 — Möbius additive uniformity survives an arbitrary polynomial-size unit projector

For an integer q<=N^C, let S(q) be the multiplicative semigroup generated by primes dividing q. The exact convolution identity is mu(n)1_{(n,q)=1}=sum_{d|n,d in S(q)}mu(n/d).
For X>=N^delta, split d at X^(1/2). The small-d contribution to an additive twist is bounded by Davenport times X sum_{d in S(q)}1/d. This Euler product is O_C(log N): split p|q at log N, dominate the small-p product by the telescoping product over all integers 2..floor(log N), and bound the number of larger primes by C log N/loglog N.
For d>X^(1/2), Rankin gives sum 1/d<=X^(-1/4) prod_{p|q}(1-p^(-1/2))^(-1). The latter product is exp(O_C(sqrt(log N)))=N^{o(1)}, by the same split. Hence the large-d part is X^(3/4)N^{o(1)}, which is arbitrary-log negligible compared with X.
Conclusion: uniformly in alpha and every q<=N^C, sum_{n<=X,(n,q)=1}mu(n)e(alpha n)<<_{A,C,delta} X(log N)^(-A). This closes the unit-projector caveat for linear tests, without a large-modulus progression theorem.
Next: transfer this exact result through the truncated convolution defining b_Z.

## U014 — the actual unit-projected b_Z is uniformly small against all additive characters

Exactly,
sum_{m<=M,(m,q)=1}b_Z(m)e(alpha m)
=sum_{k<=M/Z,(k,q)=1}sum_{Z<d<=M/k,(d,q)=1}mu(d)e(alpha k d).
Apply U013 at both endpoints of the d interval; every nonempty upper endpoint is >=Z=N^zeta. Summing M/k+Z costs O(M log N), so after increasing the Davenport exponent the result is <<_A M(log N)^(-A), uniformly in alpha and q<=N^C. Ordinary interval and polylogarithmic bounded-variation versions follow.
Thus the actual Fourier vector of b_Z with its large-modulus coprimality projector has arbitrary-log L-infinity saving relative to its length. The earlier U011 unit-projector caveat is now discharged for additive tests.
This does not supply the physical reciprocal covariance. Completion still couples that Fourier vector to the structured Kloosterman/ratio vector, whose neutral L2 normalization has not changed.
Next: verify the new convolution identity and incorporate it into the standalone result.

## U015 — complete proof and verification checkpoint

The final checker passed 50400 formal-log identities, 16724 divisor-support cases, 14400 unit-projector identities, 40 modular configurations and 2238 injective ratio edges. RESULT.md now includes the full unit-projector proof, replacing the earlier additive-test caveat. The modular lift is written with the explicit safe bound 4H_*U<q/(N,q); strict compactness absorbs fixed constants. The core reciprocal covariance remains open. Next: quantify a logarithmically tapered cutoff while preserving the buffer, and check the true second-moment ledger before claiming any new cancellation.
