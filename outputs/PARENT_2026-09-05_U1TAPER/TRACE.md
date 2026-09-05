# U1 taper continuation: fine-step TRACE

Continues Route444 U015. Start commit 2eae7e3. New primary-source inputs and component deductions are marked separately.

## U016 — exact identity for an arbitrary truncated Mobius coefficient

Let alpha be any arithmetic function and put c=(mu-alpha)*1. Since mu*1=delta_1 and log=1*Lambda, associativity gives
Lambda=alpha*log-alpha*1*Lambda_{<=R}+Lambda_{<=R}+c*Lambda_{>R}
exactly. No asymptotic estimate or positivity is used.
For w(d)=[log(Z1/d)_+-log(Z0/d)_+]/log(Z1/Z0), alpha=mu*w equals mu for d<=Z0 and vanishes for d>=Z1. Therefore c(n)=0 for n<=Z0, and for n>1,
c(n)=-[Lambda_{Z1}(n)-Lambda_{Z0}(n)]/log(Z1/Z0),
where Lambda_Y(n)=sum_{d|n}mu(d)log(Y/d)_+.
Next: verify the three-cutoff exponent ledger.

## U017 — three-cutoff support and power ledger are legal

Fix 0<eta<=1/60 and z0=1/12+eta, z1=1/12+2eta, r=1/6-3eta. Then R>=Z1>=Z0, Z1 R=N^(1/4-eta), and the full Type-I error is N^(1-eta+o(1)).
All genuine Type-II variables are >Z0; the Lambda variable is >R. Hence U/H>=N^eta and V/Q<=N^-eta up to beta=7/12. The ratio-denominator buffer and prime-power injectivity from Route444 remain valid.
Short-Lambda proper powers gain R^(-1/4), and r/4>=eta holds for eta<=1/42, so it holds on the retained eta<=1/60 range. Long-Lambda proper powers and bad target gcd keep their 15/16 and 23/24 top exponents, both below 1-eta.
Next: control the squared tapered divisor coefficient without replacing it by a divisor bound.

## U018 — source identified and fixed-modulus theorem isolated

The taper is the classical Barban--Vehov weight, not a newly invented sieve. Primary input: Sebastian Zuniga Alterman, arXiv:2005.04280v6, Theorem 1, used ONLY at fixed q=1: Sigma_1(Y)=log Y+O(1). Here Sigma_1 is the logarithmically weighted lcm quadratic form. No q-dependent error constant is asserted uniform for growing physical q. The unit-projector convolution in Route444 also has classical provenance: the same paper Lemma 3.2, with references to Graham and Helfgott.
Next: obtain a physical-interval second moment by direct counting.

## U019 — long complementary coefficient moment proved, with its error

For any integer interval I of length M, expansion and the count of multiples give sum_I Lambda_Y(n)^2 = M Sigma_1(Y)+O(Y^2); sum_{d<=Y}log(Y/d)<=Y controls the floor error. Therefore, with D=log(Z1/Z0),
sum_I |c(n)|^2 <= 2 D^(-2) [ M(Sigma_1(Z1)+Sigma_1(Z0))+O(Z1^2+Z0^2) ]
for I not containing 1. This is O_eta(M/log N+Z1^2/log^2 N). For the prime-on-short-side branch M=V>=sqrt(P), the gap beta/2-2*z1>=23/480 is positive throughout 0<eta<=1/60. Thus sum_{v~V,(v,q)=1}|c(v)|^2 <<_eta V/log N uniformly in q, since projection only decreases the positive sum.
Next: account for the prime logarithm before claiming a saving.

## U020 — one logarithm is exactly consumed in the short-prime L2 ledger

The prime ratio map is injective on good gcd moduli. For normalized bounded separated atoms, ||Gamma||_2^2 << H sum_{p~U}(log p)^2 << H U log U. Parseval and U019 give ||Bhat||_2^2 <<_eta q V/log N. As UV=P=HQ, their product remains O_eta(Hq) on q~Q. The complete Kloosterman norm q and normalization 1/(Hq) give O_eta(q), hence O_eta(N) after q restoration before further physical losses. The 1/log in the squared c norm cancels the log in the squared prime weight; no negative logarithm or power saving follows.
For unweighted full dyadic c alone the order V/log N is sharp: every prime v>Z1 has c(v)=-1, and a polynomial-size q removes only O(1) such primes. This lower bound is NOT a lower bound for the actual weighted covariance, which can still cancel.
Next: investigate c on the SHORT side, where the O(Z1^2) expansion error need not be smaller than U.

## U021 — sharper mixed second moment from an independently readable primary theorem

V. Kumar Murty, The Barban--Vehov Theorem in Arithmetic Progressions, Hardy--Ramanujan Journal 41 (2018), Proposition 2.4, at r=1 gives sum_{n<=X} Lambda_Y(n)Lambda_Z(n)=X log(min(Y,Z))+O(X+YZ). Applied to the two endpoints of a dyadic interval, the signed combination gives
sum_{M<n<=2M} c(n)^2 = M/D + O((M+Z1^2)/D^2).
Thus the long-side moment has an actual main term; the coarse triangle bound of U019 is sufficient but not sharp in its eta-dependent constant. On projected units only the upper bound is imported. Graham's original 1978 PDF could not be fetched (403); its stronger all-prefix result is mentioned by Murty, but is NOT needed for this proposition or silently promoted to a separately checked input here.
Next: handle the lower c cutoff by exact arithmetic.

## U022 — exact lowest dyadic boundary

For Z0<n<=min(2Z0,Z1), every divisor d>Z0 equals n. Therefore c(n)=mu(n) log(n/Z0)/D, and |c(n)|<=log(2)/D. For fixed eta, Z1/Z0=N^eta>2 eventually, so this covers the whole first dyadic boundary (Z0,2Z0]. This formula retains the Mobius sign and is independent of a moment theorem.
Next: account for ratio collisions when this c is the short variable.

## U023 — short-boundary ratio restoration still consumes both logarithms

For 1<=|h|<=H and u in a dyadic interval of length U>H, the number of integer ratio coincidences is O(HU(1+log H)); parameterize h=ag,u=bg with (a,b)=1, count pairs g1,g2 in common dyadic g blocks, and sum HU over O(log H) blocks. Hence bounded normalized physical weights and U022 give ||Gamma_c||_2^2 << HU(1+log H)/D^2 on good gcd moduli. The long prime factor gives ||Bhat_prime||_2^2 << qV log V. After multiplying, the remaining factor is sqrt((1+log H)log V)/D, of constant order for fixed exponents. This positive-energy route also remains neutral. This is an upper-bound ledger, not a lower bound for the signed Mobius ratio energy.
Next: preserve the already-proved additive cancellation under tapering.

## U024 — taper inherits projected additive uniformity by averaging

Exactly w(d)=D^(-1) int_{Z0}^{Z1} 1_{d<=t} dt/t and c(n)=D^(-1) int_{Z0}^{Z1} b_t(n) dt/t, using b_t=(mu_{>t})*1, including n=1. Route444's projected additive bound is uniform for t in this fixed power window: its proof needs only t>=Z0 and polynomial upper scales. Integrating the bound proves sum_{m<=M,(m,q)=1} c(m)e(alpha m) <<_{A,eta,C} M log(N)^(-A), for M>=Z0 and q<=N^C; intervals and polylog variation follow as before. It still supplies no reciprocal covariance theorem.
Next: exact formal-log identities, scope audit, and close this finite investigation.

## U025 — exact formal-log audit passed

The checker represents log(prime) by independent formal variables and multiplies the actual logarithmic-taper identity by D. All 10,800 degree-two polynomial identities passed, without floating-point evaluation. Also passed: 60 zero-support cases, 60 lowest-boundary formulas, 308 large-prime coefficients, 20 direct-versus-lcm interval quadratic expansions, and 84 rational exponent checks. These audit the algebra and finite parameter ledger, not infinite covariance.
Next: finish the scope review and save the current finite investigation.

## U026 — finite taper investigation complete; exact successor retained

RESULT.md contains the complete parent derivation and its two fixed-modulus primary inputs. Reviewed separately: strict beta endpoint, physical (q,h) coefficient dependence, prime logarithmic square, unit projection by positivity, short-variable floor error, and the power-length requirement in projected Davenport. The neutral full bound is explicit on both the short-prime branch and the lowest short-c cell. No result is promoted as an independently hostile-certified theorem.
The global Goal stays active. NEXT.md specifies a bounded signed ratio-ray inventory before applying cancellation, with short ray blocks explicitly separated. The user's request for a candid confidence and gpt5.6sol collaboration assessment follows this completed checkpoint; no new external batch was launched as part of that assessment.
