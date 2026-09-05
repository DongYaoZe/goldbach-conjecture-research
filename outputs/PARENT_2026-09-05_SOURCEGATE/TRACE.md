# Fine-step TRACE: Route442 analytic source gate

User directive: /goal continue persistently, use smaller TRACE steps and more records.
Session: s_dad5c937f56c24dbfd8b45ef. Start commit: 628860e.

Each numbered entry records one inspectable claim: inputs, exact action or derivation, evidence/result, status, and next question. Entries are appended after each substantial proof step, not reconstructed only at closeout. Proved algebra, imported analytic theorems, finite certificates, and open interfaces stay separate.

## S001 — start the full-interface gate

Input: Route442 NEXT, CURRENT_FRONTIER, and user continuation instruction.
Finding: the scalar gain is already certified; no further decimal optimization is needed before the analytic insertion is justified.
Action: locate G901 section 4, the original assertion that the old level covers every second-prime term.
Status: source recovery, not a theorem promotion.
Next: read the exact assignment proof and reconstruct the physical sequence.

## S002 — uniform two-slot capacity at the old level

Inputs: G901 section 4; G851 literal source assignment; s in [11251/100000,7/50], z=x^(1/20), 1/20<=v<s, e=10^-10, lambda=20e.
Let d=theta(s)-lambda-s, A=nu-2e and C=d-nu+2e. Then A+C=d. Place the second prime p in the larger of the A,C source slots. The residual capacity in that slot is at least d/2-v >= (theta(s)-lambda-3s)/2 >= 74999999/1000000000 >0.
Thus the whole second-prime interval, including the complement of the gain region, admits a uniform assignment with two residual factors. This is stronger and clearer than the verbal overlap argument.
Status: exact exponent-capacity lemma proved. It does not yet establish coefficient factorability or the analytic discrepancy theorem.
Next: prove that residual factorization can preserve the small-prime support needed for unique fusion.

## S003 — support truncation preserves a convolution factorization

Suppose lambda=alpha*beta is any exact arithmetic convolution and lambda(n)=0 whenever n has a prime factor outside a fixed allowed set S. Put alpha_S(n)=alpha(n)1_{all prime factors of n lie in S}, similarly beta_S. Then lambda=alpha_S*beta_S: for an S-smooth n every divisor is S-smooth, so the convolution is unchanged; for a nonsmooth n each divisor pair has a nonsmooth factor, so the truncated convolution is zero, agreeing with lambda(n).
The same argument imposes coprimality to the fixed target by excluding its prime divisors. Sup-norm and support-size bounds cannot increase.
Status: exact structural lemma proved. No claim that each factor must be squarefree is needed.
Next: fuse the running second prime into one residual factor and check one-count.

## S004 — unique prime-prefix fusion remains 1-bounded

Fix a packet Y<=p<Y(1+eta) and residual factors supported on primes strictly below Y. For c(n)=sum_{p*d=n} a(p)b(d), p is uniquely recoverable as the largest prime factor of n (and occurs to exponent one). Therefore at most one summand is nonzero and |c(n)|<=1 when |a|,|b|<=1.
The same holds for c(n) formed from an ordered pair ell>p above all residual prime factors. A priori convolution divisor multiplicity does not arise from these exposed primes.
This does not make a factorization that depends on p independent. Packet-fixed residual level and fixed cutoff must be arranged BEFORE choosing the convolution factors.
Status: exact boundedness lemma proved, with an explicit independence precondition.
Next: read the source definition of well-factorable and freeze both exposed-prime parameters.

## S005 — primary well-factorability and packet-fixed parameters

Source read: Lichtman 2309.08522v1 Definition 1.3 (local TeX lines 210-215), and modified-sieve-weight discussion (1627-1630). The definition gives two 1-bounded factors for ANY prescribed factorization of the level into factors >=1. The modified upper/lower weights are the source-supported weight class; ordinary Rosser weights must not be substituted without this input.
Use fixed packets L0<=ell<L1 and Y0<=p<Y1 with Y1<=L0, and fix total target level T=x^Theta. Select a common residual weight at level D=T/(L1 Y1), cutoff Y0. This D and its factorization do not depend on the running ell,p.
Old assignment p in slot 1: D1=Q1/Y1, D3=Q3, with Q1*Q3=T/L1; put p*d1 into Q1, ell into Q2, d3 into Q3. Old assignment p in slot 3 is symmetric.
Strong assignment: Q2=ell*p, D1=Q1, D3=Q3 with Q1*Q3=T/(L1Y1).
All arrays are fixed for a packet; changes of levels by packet endpoint ratios are recorded separately as a main-coefficient perturbation. This is a proposed exact packet construction under the stated source weight theorem, not a claim that a running-parameter factorization was already independent.
Next: obtain the literal physical sequence and check positive sieve chronology before attaching these arrays.

## S006 — physical sequence and bounded multiplicity

Define a fixed positive prime-pair box W of ordered pairs (r,q), r<=q, with rq<N and x<=rq<2x. Let A be the multiset of positive integers N-rq with (r,q) in W, and A_d the subsequence divisible by d. The map (r,q)->rq is injective by unique factorization and orientation, including the square r=q once. Thus #A_d<=x/d+O(1), uniformly in d, because rq lies in an interval of length O(x) and one residue class modulo d.
For prefix primes ell>p>=y, sifting A_{ell p} by primes below y is equivalent to sifting the quotient (N-rq)/(ell p), because the prefix is coprime to P_N(y).
Status: exact count and notation lemma proved. ResearchGate primary Bado page was unavailable through web; no wording from that inaccessible text is asserted. The physical sequence is defined directly here.
Next: write the exact signs with both packet cutoffs.

## S007 — physical chronology with two frozen cutoffs

Write P_N(y)=prod_{prime t<y,t not dividing N}t. For first packet L0<=ell<L1, Buchstab gives S(A_ell,L0)-S(A_ell,ell)=E1>=0. Hence -S(A_ell,ell)=-S(A_ell,L0)+E1.
Expand the frozen first layer exactly: S(A_ell,L0)=S(A_ell,z)-sum_{z<=p<L0,p not dividing N}S(A_{ell p},p).
For a second packet Y0<=p<Y1<=L0, S(A_{ell p},p)<=S(A_{ell p},Y0), with difference E2=sum_{Y0<=t<p}S(A_{ell p t},t)>=0.
Thus first-term lower sieve and every second-term upper sieve are used with the correct physical signs. All second-prime packets are retained; only their legal upper levels differ on the selected gain region.
Status: exact identities/inequalities proved before any Heath--Brown or positive discrepancy norm.
Next: bound E1,E2 by the bounded-multiplicity lemma.

## S008 — uniform cutoff-freeze bounds on the complete strip

Take packet relative width eta=(log x)^(-B). On a dyadic first-prime range ell~L, the near-diagonal first-freeze count is O(eta*x+eta*L^2).
For ell~L, p~Y in a fixed dyadic second-prime range, sum E2 over pairs p,t in the same eta-packet. There are O(eta^-1) packets and O((eta*Y)^2) pairs per packet for sufficiently large x; summing 1/ell over the first range is O(1). Therefore E2_total=O(eta*x+eta*L*Y^2). This uses #A_{ell p t}<=O(x/(ell p t)+1), not a distribution theorem.
Throughout ALL expanded terms, s<=7/50 and v<s, so L*Y^2<=x^(21/50+o(1)) and L^2<=x^(7/25+o(1)). The finitely/polylogarithmically many dyadic ranges are absorbed by increasing B after the requested log exponent.
Status: full-strip elementary freezing bound proved. E2 bounds the weakening already present in the upper-cutoff inequality; it is not a negative credit.
Next: compare fixed packet levels and main coefficients without p-dependent factorization.

## S009 — uniform level-rounding perturbation

For L0<=ell<L1<=(1+eta)L0 and Y0<=p<Y1<=(1+eta)Y0, common residual level D=T/(L1Y1) differs from T/(ell*p) by a ratio in [1,(1+eta)^2]. Its logarithm changes by at most 2eta. Since all cutoff exponents are >=1/20, the normalized sieve argument changes by O(eta/log x), uniformly.
On the old first and second levels the normalized arguments lie in a fixed compact subset of (0,infinity), with upper end <9; standard sieve functions are locally Lipschitz there. Hence common-level choice and packet cutoff replacement change the main coefficient by o(1), and by an arbitrary fixed inverse logarithm with B large enough after restoration.
The FIXED source loss lambda is distinct and remains paid by Route442; it is not included in this vanishing packet error.
Status: exact parameter comparison plus the stated standard sieve regularity. No new fixed positive loss is hidden.
Next: assemble the source convolution arrays and local main term.

## S010 — the source theorem is used only after aggregating sieve inequalities

For each fixed ell,p the upper/lower sieve inequality is applied algebraically to the positive sequence. The resulting remainder is then SUMMED over the packet's exposed primes with the fixed residual weight. The desired object is sum_{ell,p,d} a_ell b_p lambda(d) Delta(ell*p*d), not sum_{ell,p}|sum_d lambda(d)Delta(ell*p*d)|.
After support truncation and prefix fusion (S003-S005), this aggregate is exactly a product of three 1-bounded source arrays. Lichtman Proposition 5.2 applies to it as a whole. No pointwise-in-ell,p distribution theorem is assumed or claimed. The target residue N remains fixed.
This is the load-bearing order of operations. A triangle inequality over individual primes would lose the needed result; triangle inequalities only over the polylogarithmic packet/Heath--Brown labels are permitted and paid by source log savings.
Status: exact source-interface identification, conditional only on the quoted source estimate and the already recorded material decomposition.
Next: prove the physical local density and match normalization.

## S011 — local density and the singular-product normalization

For squarefree sieve d coprime to N, with all its prime factors below the exposed cutoffs and hence below the physical r,q scales, the congruence rq=N mod d has phi(d) unit solutions among phi(d)^2 pairs. Thus the local density is g(d)=1/phi(d). For ell,p distinct and outside d, g(ell*p*d)=g(ell)g(p)g(d).
Let V_N(y)=prod_{3<=t<y, prime t not dividing N}(1-1/(t-1)). Then
V_N(y)=(prod_{t<y}(1-1/t))/(1-1/2) * prod_{3<=t<y}(1-1/(t-1)^2) * prod_{3<=t<y,t|N}(t-1)/(t-2).
For y>=x^(1/20), x>=N/log^K(N), the omitted factors t|N,t>=y give 1+o(1) uniformly: there are O(log N/log y) of them and each is 1+O(1/y).
Mertens therefore gives V_N(y)=(2e^-gamma C(N)/log y)(1+o(1)). Multiplication by F=2e^gamma Phi gives the coefficient 4 C(N) Phi/log y; the same factor applies to f=2e^gamma phi.
Status: exact Euler-product algebra plus the classical Mertens input. No extra factor two from prime-pair ordering.

## S012 — the continuous recurrence and outer weight match the physical normalization

For a fixed first exponent s let d_s=theta(s)-lambda-s and H_s(v)=phi(d_s/v)/v. The standard differential system gives H_s'(v)=-Phi((d_s-v)/v)/v^2. Integrating from z-exponent to the first cutoff reconstructs the old lower-sieve coefficient after all second-prime terms are included.
The physical prime-pair density in variables t=rq and rho=log r/log t is dt/(log t) * d rho/(rho(1-rho)). Each sifted layer contributes another inverse log t, and the normalized first/second prime integrals give the factors 1/s and 1/v^2 in Route442.
Since L=1-rho ranges from 1/2 to theta(s)-lambda on the retained strip, its exact weight is integral dL/[L(1-L)]=log[(1+s-2lambda)/(1-s+2lambda)]. Hence the same W_lambda and coefficient 4 used by the finite certificate are recovered.
Status: algebra/main-term matching with PNT/Mertens and the inherited standard fixed-N endpoint cleanup. No averaging over target N is introduced.
Next: state the transfer corollary with every imported input and every newly closed interface listed.

## S013 — old tiny-margin accounting isolated

Input: G1024 and the prior parent certificate. The old claimed surplus at a=1.75105467531 was only about 4.25e-11. A fixed lambda=2e-9 changes the first lower-sieve coefficient; treating it only as asymptotic o(1) is not sufficient for that particular numerical certificate. This observation challenges the displayed bookkeeping, not the truth of the representation statement.
Next: use the parent positive-series derivative envelope to recertify the same exponent with explicit loss.

## S014 — rising-region finite certificate passes

Tracked job job_d68387d488b5 completed with RISING_SHRINK_REPAIR_PASS. On s in [1/9+1e-6,147/1280-3e-6], (1-s)/11+1e-6 <= v <= 25/128-s-1e-6, the 16256 retained rectangles give a lower sum >11927107/10^12. The independently enclosed baseline excess is at most 0.000010278276782796. The explicit first-level shrink loss is 2183751251986000/211018164044676005627289. The repaired scalar margin is >1638481/10^12.
The tiny interval around the finite lower sum is not an interval enclosing the full integral. This certificate does not yet certify every analytic endpoint bridge.
Evidence: rising_repair.py, rising_repair.json, rising_repair.log.
Next: inspect the outer rho cutoff and exact source weight class before declaring the transfer complete.

## S015 — positive-part clipping also pays the outer rho slice

Define c_0(s,L)=4/s^2 [phi((theta(s)-s)/s)-phi((L-s)/s)]_+ and c_lambda(s,L)=4/s^2 [phi((theta(s)-lambda-s)/s)-phi((L-s)/s)]_+, on the original favorable L interval. On this strip the arguments are <=4, phi is nondecreasing, and 0<=phi'<=1/2. Since positive-part truncation is 1-Lipschitz, 0<=c_0-c_lambda<=2lambda/s^3, including the outer slice theta(s)-lambda<L<theta(s) where the new correction vanishes.
The outer integral of 1/[L(1-L)] over 1/2<=L<=min(1/a,theta(s)) is <=log[(1+s)/(1-s)]<1 for s<=7/50. Consequently the SAME bound lambda*(s_0^-2-s_1^-2) covers both the first-level shift and removal of the outer rho slice. No extra unrecorded O(lambda) term remains.
This justifies the scalar shrink budgets in Route442 and S014 without relying on W_lambda for the missing outer slice. Arguments below 2 use phi=0; the kink is Lipschitz.
Status: exact proof of the endpoint accounting. This does not reprove inherited physical cleanup.
Next: state the aggregate source transfer with its explicit imported modules.

## S016 — literal source inequalities for either anatomy parameter

Let t be the exponent of the Q2 exposed-prime product, Theta=vartheta(t)-20e, A=nu-2e, C=vartheta(t)-t-nu-18e, kappa=7/32, and pay N_target^kappa<=x^(kappa+e). The four source conditions have reserves respectively e, 28e, 22e, (247/8)e:
2nu+t+2C=2vartheta(t)-t-36e<=1-36e;
kappa+e+nu+A+5t+2C=kappa+2vartheta(t)+3t-37e<=2-37e;
2kappa(nu+C-t)+nu+A+5t+2C=(39/16)vartheta(t)+(17/8)t-(367/8)e<=2-(367/8)e.
Each follows from one of the three defining branches of vartheta. The conditions remain valid when any actual dyadic source cap is decreased, because all combined cap exponents are positive, including 5-2kappa in the fourth condition.
For old level t=s, put p into the larger residual slot. For strong level t=s+v, put ell*p into Q2. The postpeak geometric certificate gives C>162479/15000000000 at its worst corner; the rising region has much larger positive residual capacity.
Next: isolate the material decomposition imported from G851-G854.

## S017 — no-medium branch is unchanged by exposed-prime fusion

Import the explicit two-Heath--Brown material dichotomy from G851-G853: either a rough SW factor has exponent nu in [4e,1/3-4e], or there are two large unrestricted factors with at most ten other factors below x^(4e). In the latter case the product M of small factors is <=x^(40e). The maximum total modulus level is x^(153/256-20e), below the two-large-variable level (x/M)^(2/3-3e) by 53/768-29e/3+120e^2>0.
Every modulus built from residual small-prime support and a fixed ordered exposed-prime prefix recovers that prefix uniquely. Thus its aggregate modulus coefficient remains 1-bounded; the source absolute modulus sum in Proposition 3.2 applies. The two large logarithms and proper prime powers are handled by the explicitly imported G852/G854 modules. No new Heath--Brown decomposition is asserted.
Status: extension of the already audited material interface to the newly constructed modulus arrays.
Next: assemble the precise conditional-on-inputs transfer proposition.

## S018 — source-transfer assembly completed with explicit inputs

SOURCE_TRANSFER.md now states and proves the complete two-Buchstab coefficient replacement from the declared source and frozen material/cleanup inputs. The stronger a=1.750984 coefficient has a full assembled insertion argument under that input boundary; it is not promoted as independently blind-reviewed. The unchanged Route434 point has an explicit shrink-paid margin >1.638481e-6. All physical/factorization/freeze/shrink Goal steps are complete.
Next: attack U1's remaining physical pre-Cauchy covariance, preserving the actual Vaughan coefficient class.

## S019 — literal Vaughan ranges checked before entering U1

Irving local primary TeX lines 312-329 explicitly starts with Type I up to cutoff^2, then reclassifies cutoff<=L<=cutoff^2 as Type II. Therefore Type I L<=H and Type II H<=L<=P/H is a legal conclusion; no cutoff-square omission is found. G1043's energy form and neutral scale remain the starting point.
The exact Vaughan identity separates the genuine Type-II coefficient as Lambda_{>H} * (mu_{>H}*1), besides the reclassified Type-I pieces. The latter have an interval-constant long factor and must be kept distinct.
Next: use the Lambda-on-short-side anatomy to identify which primitive ratio resonances actually occur.
