# G32 TRACE — independent disproof attempt

Research child: `goldbach-g32-260828`  
Durable session: `s_5d7c106167e7a936ea4cfb88`  
Active run: `r_e02c38cfb977bcf2716bdc66`  
Started: 2026-08-28

## 2026-08-28 — setup and scope

1. Started a fresh durable Local Shell session and Goal plan; immediately bound it to LWS child `goldbach-g32-260828`.
2. Read `00_RESEARCH_PROTOCOL.md` and `tasks/G32.md`. The protocol normally asks children to also append to shared `audit/ACTIVITY.jsonl`, but the present task gives a stricter unique write scope: only `outputs/G32/`. Decision: obey the stricter child-specific scope and record the complete chronological trace here; do not modify shared audit/protocol/synthesis/task files.
3. Research target: independently seek a constructive obstruction to binary Goldbach, especially congruence/covering-system mechanisms; if no valid disproof emerges, extract rigorous necessary properties of a hypothetical least or arbitrary counterexample. Finite computation is permitted only as lemma testing/falsification, never as an infinite proof.
4. No local Lean compilation will be run.

## 2026-08-28 — shared-note audit and first obstruction formulation

5. Read only four shared notes directly relevant to this child: `synthesis/PARENT_ROUTE_001_parity_fourier.md`, `synthesis/PARENT_ROUTE_003_fixed_reflection_correlation.md`, `synthesis/ROUND1_SYNTHESIS.md`, and `claims/CORRECTIONS_SESSION001.md`. Imported constraints: (i) the classical Goldbach singular series is positive for every even target, so there is no finite local congruence obstruction of the usual admissibility type; (ii) a plain lower linear sieve cannot cross the prime/parity endpoint even at hypothetical natural distribution level 1; (iii) almost-all / mean-square control cannot exclude an individual exceptional target. These are treated as prior shared results, not re-proved here.
6. New G32 viewpoint: if an even `N` is a Goldbach counterexample, then for every prime `p < N-1`, the complement `m=N-p>1` is composite, hence has a prime divisor `q <= sqrt(m) < sqrt(N)`. Therefore every such prime `p` lies in at least one reflected residue class
   `p ≡ N (mod q)` with prime `q <= sqrt(N)`.
   If additionally `q|N`, then `p ≡ 0 (mod q)`, so primality forces `p=q`. Thus, except for the finitely many prime divisors of `N`, the covering divisor can be chosen with `q∤N`. This gives an exact necessary "prime covering" property for a hypothetical counterexample.
7. Equivalent exact sieve formulation: define `P(z)=∏_{q<=z}q`. For prime `p<N-1`, if `gcd(N-p,P(sqrt(N)))=1`, then `N-p` has no prime factor <=sqrt(N), and because `1<N-p<N`, it must itself be prime. Hence `N` is a counterexample iff there is no prime `p<N-1` for which `gcd(N-p,P(sqrt(N)))=1` (apart from the harmless `N-p=1` endpoint). This is essentially binary Goldbach restated as a one-dimensional reflected roughness problem; it exposes exactly where parity enters and is not yet progress toward proof/disproof.
8. Constructive-covering idea to test: choose congruences `N≡a_q (mod q)` so that the single class `p≡N (mod q)` for each selected small prime `q` covers all candidate primes `p`. Immediate warning: for any fixed finite set `Q` of odd primes, CRT gives a reduced residue class modulo `M=∏Q` avoiding every forbidden class `N mod q`; Dirichlet then supplies infinitely many primes in that avoiding class. Therefore a fixed finite congruence scheme cannot globally force a Goldbach counterexample. Any successful congruence construction must let its covering moduli grow with the target `N` and must also overcome the self-consistency problem that making `N` via CRT tends to enlarge the range of primes that must be covered.

## 2026-08-28 — finite local density, Linnik obstruction, and computational test

9. Primary-literature check (current as of 2026-08-28):
   - Gautami Bhowmik and Lasse Grimmelt, **"The exceptional set of the Goldbach problem"**, arXiv:2607.27282v2, revised 2026-08-13, to appear in *Analysis Mathematica*, https://arxiv.org/abs/2607.27282v2 , arXiv DOI 10.48550/arXiv.2607.27282. Their Section 2 gives the standard binary Goldbach singular series and labels the Hardy–Littlewood asymptotic as Conjecture 2.1: for even `N`, `r_2'(N) ~ S(N) N/(log N)^2`; the singular series is bounded away from zero.
   - Genheng Zhao, **"The exceptional set of Goldbach problem and Linnik's constant"**, arXiv:2511.05631v2, revised 2026-01-23, https://arxiv.org/abs/2511.05631v2 , arXiv DOI 10.48550/arXiv.2511.05631. Theorem 1.1: `E(X)=O(X^(7/10))` with ineffective implied constant. Theorem 1.4: for `(a,q)=1`, fixed `theta>=5`, `X=q^theta`, and sufficiently large `q`, one has `0<pi(X;q,a)` (with the displayed upper bound), yielding Linnik exponent 5.
   - G. H. Hardy and J. E. Littlewood, **"Some problems of 'Partitio numerorum'; III: On the expression of a number as a sum of primes"**, *Acta Mathematica* 44 (1923), 1–70, DOI 10.1007/BF02403921. This is the original source behind the prime-pair/Goldbach singular-series prediction.
   - Tomás Oliveira e Silva, Siegfried Herzog, Silvio Pardi, **"Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18"**, *Mathematics of Computation* 83 (2014), 2033–2060, electronically published 2013-11-18, DOI 10.1090/S0025-5718-2013-02787-1. The abstract states exact computational verification through `4*10^18` and reports excellent agreement of collected statistics with Hardy–Littlewood prime-k-tuple predictions. A 2026 web project (Gridbach) claims a modest extension to `4*10^18 + 5.1*10^14` as of July 2026, but I do not promote that website claim to the same independently audited/peer-reviewed status as the 2014 computation.
10. **[proved_lemma] Exact finite local pair-density formula.** Let `M_z=∏_{q<=z} q` over primes and let
    `B_z(N)=#{a mod M_z : gcd(a(N-a),M_z)=1}` for even `N`.
    CRT gives exactly one allowed residue modulo 2. For each odd prime `q<=z`, if `q|N` then excluding `a≡0` automatically excludes `N-a≡0` at the same residue, leaving `q-1` choices; if `q∤N`, the two forbidden residues `0` and `N mod q` are distinct, leaving `q-2` choices. Hence
    `B_z(N)=∏_{3<=q<=z,q|N}(q-1) * ∏_{3<=q<=z,q∤N}(q-2)`.
    Dividing by `M_z` and normalizing by `(phi(M_z)/M_z)^2` gives
    `B_z(N)/M_z / (phi(M_z)/M_z)^2
      = 2 C_{2,z} ∏_{3<=q<=z,q|N}(q-1)/(q-2)`,
    where `C_{2,z}=∏_{3<=q<=z} q(q-2)/(q-1)^2`.
    This is exactly the truncated Goldbach singular-series factor. Consequences: (a) every finite local system has positive admissible density; (b) making `N` divisible by an odd prime `q` multiplies the normalized local density by `(q-1)/(q-2)>1`, so divisibility of `N` by small odd primes helps rather than hurts the local Goldbach heuristic. Thus a CRT construction that tries to make `N` highly divisible by small primes is locally anti-obstructive.
11. **[literature-dependent proved_lemma] Linnik obstruction to a finite covering certificate.** Let `Q` be a finite set of odd primes and `M=2∏_{q in Q}q`. For a fixed even `N`, consider reduced residue classes `a mod M` satisfying `a != N (mod q)` for every `q in Q`. Their exact number is
    `A_Q(N)=∏_{q in Q,q|N}(q-1) * ∏_{q in Q,q∤N}(q-2)>0`.
    Every such class is coprime to `M` and avoids all selected divisibility certificates: if a prime `p≡a mod M`, then no `q in Q` divides `N-p`. By Zhao Theorem 1.4, for all sufficiently large `M`, each such reduced class contains a prime `p<=M^5`. Therefore, if `N>M^5+1`, the selected set `Q` cannot possibly certify `N-p` composite for every prime `p<N` by divisibility with a member of `Q`; at least `A_Q(N)` distinct residue classes contain escaping primes below `M^5<N-1`. If one only needs to cover the smaller summand range `p<=N/2`, the same argument shows that a complete selected-`Q` covering certificate with `N>2M^5` is impossible. Equivalently, any such certificate for a sufficiently large target must have `M >= (N/2)^(1/5)` (up to the theorem's finite threshold). This does **not** rule out a true counterexample because escaping complements may be composite due to prime factors outside `Q`; it proves that a bounded/modest finite congruence cover cannot be the whole mechanism.
12. Computational experiment `outputs/G32/experiment_covering.py` / `.txt`: for odd primes `p<=50000`, greedily chose one residue `N mod q` per odd prime `q<=Z` to maximize the number of currently covered primes. Results:
    - `Z=7`: 30.77% of odd primes remained uncovered;
    - `Z=13`: 25.10% remained;
    - `Z=29`: 19.88% remained;
    - `Z=53`: 16.23% remained;
    - `Z=97`: 13.27% remained.
    Meanwhile the CRT modulus grew from 3 digits (`Z=7`) to 37 digits (`Z=97`), with `M^5` reaching 182 digits. This is not an optimization proof, merely evidence for the self-reference problem: a congruence system that controls a finite prime prefix can force `N` into a modulus vastly larger than the prefix, creating an enormous new uncontrolled interval. The same script brute-force checked the exact local-density formula for `z=7,13` and sample even `N`; all checks matched.
13. The initial experiment script accidentally omitted residue `0 mod q` as a possible covering choice, causing a `KeyError` when the prime `p=q` appeared. Correction: residue 0 is mathematically valid but only efficiently covers `p=q` among primes; the rerun included it and adjusted the avoiding-class factor from `q-2` to `q-1` when chosen. The greedy optimum in the displayed runs nevertheless chose nonzero residues throughout.
14. **[heuristic] Hardy–Littlewood stress test.** Since every odd-prime divisor of `N` increases `S(N)` and the minimum asymptotic local factor is approximately `2*C2≈1.3203236`, the smallest Hardy–Littlewood expected ordered representation count at `N=4*10^18` is already about `2.8786*10^15`. A hypothetical counterexample above the computational frontier would therefore require a complete pointwise collapse from an enormous positive heuristic mean to zero. A Poisson-style `exp(-mu)` estimate would make that fantastically unlikely, but such a probabilistic model is not a theorem and cannot exclude a structured exceptional target. Zhao's `E(X)=O(X^0.7)` reinforces sparsity only in cardinality, not pointwise nonexistence.

## 2026-08-28 — iterative CRT "hydra" failure and least-counterexample shadow

15. **[finite_verified / refuted route] Iterative witness-killing CRT experiment.** Script `experiment_hydra.py` starts from the greedy `Z=7` target `N=68 (mod 210)`. At each step it finds a Goldbach witness `N=p+r` with `p<=10^6`, then introduces a fresh prime modulus `q` and the constraint `N≡p (mod q)`, which guarantees that the old complement becomes divisible by `q` at the new CRT target. Deterministic Miller–Rabin bases valid for 64-bit integers were used for complement primality while the current `N<2^64`. The first 13 targets/witnesses were:

    `68=7+61` -> kill with `q=11`;
    `1118=31+1087` -> `q=13`;
    `5738=37+5701` -> `q=17`;
    `366098=67+366031` -> `q=19`;
    `8023748=79+8023669` -> `q=23`;
    `124420028=151+124419877` -> `q=29`;
    `6371020388=97+6371020291` -> `q=31`;
    `116355805298=619+116355804679` -> `q=37`;
    `918597765818=157+918597765661` -> `q=41`;
    `15760074035438=331+15760074035107` -> `q=43`;
    `9751768506906158=379+9751768506905779` -> `q=47`;
    `585393267100387478=709+585393267100386769` -> `q=53`;
    `3659842180042844528=199+3659842180042844329` -> `q=59`.

    The final added congruence sends the next least CRT target to `1600528607562355036298 > 2^64`, where this modest deterministic-64-bit experiment deliberately stops. Each old witness was exactly killed (`q | N_new-p`), yet a new small-prime witness reappeared immediately at every tested stage. This does not prove that every adaptive CRT scheme fails, but it refutes the naive one-witness-at-a-time construction as a practical route in this experiment and illustrates the modulus/target hydra: constraints grow the target faster than they exhaust representations.

16. **[proved_lemma] Translation shadow of a least counterexample.** Suppose `N` is the *least* even Goldbach counterexample. Let even `h` satisfy `2<=h<=N-4`, and put `M=N-h`. By minimality, `M` has at least one Goldbach representation `M=p+q`. In fact, for **every** Goldbach representation `p+q=M`, both `p+h` and `q+h` must be composite. Otherwise, e.g. if `p+h` were prime, then `N=(p+h)+q` would be a Goldbach representation, contradicting the definition of `N`. Thus a least counterexample casts a deterministic "compositeness shadow" over all translations by `h` of every representation of every smaller even `N-h`.

17. **[proved_lemma] No local obstruction to the simplest shadow-escaping bridge.** Take the fixed shift `h=6`. The three linear forms in one variable
    `L1(t)=t`, `L2(t)=t+6`, `L3(t)=N-6-t`
    are locally admissible for every even `N`: modulo 2, `t=1` avoids all three roots; modulo 3, `L1,L2` have the same forbidden residue `0` while `L3` has at most one additional forbidden residue, so at least one of the three residues survives; modulo every prime `ell>=5`, at most three residues are forbidden, strictly fewer than `ell`. Hence no fixed congruence class forces the triple product `t(t+6)(N-6-t)` always divisible by a prime. If one could prove the existence, for every sufficiently large even `N`, of a `t` for which all three forms are prime, then `N=(t+6)+(N-6-t)` would satisfy Goldbach. This is a *stronger* pointwise problem, not a solution: it would in particular produce gap-6 prime pairs and lies beyond known unconditional prime-tuples technology.

18. **[heuristic] Hardy–Littlewood interpretation of the translation shadow.** The admissible triple in item 17 has positive local singular series, so the prime-tuple heuristic predicts on the order of `N/(log N)^3` values of `t` with all three forms prime (up to its `N`-dependent singular factor). A least Goldbach counterexample would force this count to be exactly zero for its target, another pointwise collapse not attributable to local congruence inadmissibility. This heuristic is diagnostic only; neither the required target-uniform prime-triple asymptotic nor even infinitude of fixed gap-6 prime pairs is currently known unconditionally.

19. Research decision after the constructive attempts: no actual counterexample or candidate counterexample has emerged. Finite congruence covers are defeated structurally by positive local density and, quantitatively for a selected finite modulus set, by Linnik-type escaping primes. Adaptive CRT can always kill finitely many known witnesses but creates a rapidly larger target with new uncontrolled prime representations; the modest hydra experiment illustrates this sharply. A genuine disproof would therefore require a globally self-consistent, target-dependent mechanism covering **all** prime summands up to the target without being overwhelmed by escaping residue classes—no such mechanism was found.

## 2026-08-28 — quantitative rough-complement cloud forced by Linnik

20. **[proved_lemma + literature] Many small-prime-cover escapees for every sufficiently large hypothetical counterexample.** Fix any `epsilon` with `0<epsilon<1/5` and let
    `y=(1/5-epsilon) log N`, `Q={odd primes q<=y}`, and `M=∏_{q<=y}q` (including 2).
    By the prime number theorem for Chebyshev's theta function, `log M=theta(y)=y+o(y)`, hence
    `M^5=N^(1-5 epsilon+o(1))=o(N)`; in particular `M^5<N/2` for all sufficiently large `N` (depending on `epsilon`).

    For every reduced class `a mod M` avoiding `a≡N (mod q)` for all odd `q<=y`, Zhao Theorem 1.4 (take exponent 5) supplies a prime `p_a<=M^5<N/2` once `M` is sufficiently large. These primes are distinct for distinct residue classes. For each one,
    `gcd(N-p_a,M)=1`, so `N-p_a` has **no prime divisor <=y**.

    If `N` is a Goldbach counterexample, every `N-p_a` is nevertheless composite. Therefore a sufficiently large counterexample forces a whole cloud of composite complements `r=N-p` with
    `p<N/2`, `r>N/2`, and least prime factor `P^-(r)> (1/5-epsilon) log N`.

    The number of allowed classes is
    `A_Q(N)=∏_{q<=y,q|N,q>2}(q-1) ∏_{q<=y,q∤N,q>2}(q-2)`.
    Uniformly in `N`, this is at least `∏_{3<=q<=y}(q-2)`. Dividing by `M` gives
    `A_Q(N)/M >= (1/2)∏_{3<=q<=y}(1-2/q)`.
    Using
    `∏_{3<=q<=y}(1-2/q)
       = C_{2,y} [∏_{3<=q<=y}(1-1/q)]^2`
    and Mertens' product theorem, the right side is asymptotic to a positive constant divided by `(log y)^2` (specifically `2 C_2 e^(-2 gamma)/(log y)^2`). Hence
    `A_Q(N) >= N^(1/5-epsilon+o(1))`.
    So any sufficiently large counterexample must have at least `N^(1/5-epsilon+o(1))` distinct prime summands `p<N/2` whose complementary numbers are composite yet `(1/5-epsilon)log N`-rough.

    This is stronger than merely saying the selected small-prime covering modulus must be large: it quantifies a polynomial-size population that must escape **all** small covering primes simultaneously. It still falls far short of contradiction because composites with least prime factor only logarithmic in `N` are plentiful; the missing step is parity/prime detection among these rough complements.

21. Equivalent covering-system consequence: for every fixed `epsilon>0`, no hypothetical sufficiently large Goldbach counterexample can be explained by assigning to every prime `p<N/2` a divisor `q|(N-p)` drawn only from `q<=(1/5-epsilon)log N`. At least `N^(1/5-epsilon+o(1))` prime summands require a complementary divisor above that threshold. Thus a congruence disproof, if it exists, must use a genuinely expanding hierarchy of covering primes rather than a bounded or logarithmically too-shallow covering system.

## 2026-08-28 — robustness/generalization of the covering obstruction

22. **[proved_lemma] Linnik-to-rough-cloud principle (general form).** The exponent `1/5` in item 20 is not intrinsic to Goldbach; it is the reciprocal of the available Linnik exponent. More generally, suppose one has a uniform theorem that for every sufficiently large modulus `m` and every reduced residue class `a mod m`, there is a prime `p<=m^L`. Then the identical primorial argument with `y=(1/L-epsilon)log N` forces any sufficiently large Goldbach counterexample to have at least `N^(1/L-epsilon+o(1))` distinct prime summands `p<N/2` such that `N-p` is composite and has least prime factor greater than `(1/L-epsilon)log N`. Zhao's Theorem 1.4 supplies `L=5`, giving item 20.
23. **[proved_lemma] Composite moduli and prime powers do not evade this obstruction.** Any proposed certificate that `N-p` is composite by requiring a composite modulus `d>1` to divide `N-p` contains a prime divisor `q|d`, hence already implies the prime-modulus condition `p≡N (mod q)`. Likewise `q^k|N-p` gives no extra coverage beyond `q|N-p` for the purpose of certifying compositeness. Therefore it is lossless, for this entire congruence-cover approach, to reduce all covering moduli to primes. The forbidden residue modulo each prime is not freely selectable once `N` is fixed: it is uniquely the reflected class `N mod q`. This rigidity is substantially stronger than an arbitrary abstract covering system.
24. Final mathematical status before synthesis: **[open]** no contradiction follows from the rough-complement cloud, because logarithmically rough composites remain abundant and the argument has not introduced parity-sensitive information capable of turning any one of those complements into a prime. **[refuted]** the simplest finite/static and iterative witness-by-witness congruence constructions tested here do not produce a counterexample. **[proved_lemma]** the exact local-density, Linnik escape, rough-cloud, and least-counterexample translation-shadow properties survive the checks above.

## 2026-08-28 — final adversarial verification before hashing

25. Re-opened the current arXiv HTML for Zhao v2 and Bhowmik–Grimmelt v2 to verify that the exact literature inputs used in `RESULT.md` were not over-stated. Zhao arXiv:2511.05631v2 (23 Jan 2026), Theorem 1.4 explicitly states: for `1<=a<=q`, `(a,q)=1`, fixed `theta>=5`, `X=q^theta`, and any positive epsilon, one has `0<pi(X;q,a)` for all sufficiently large `q`; line immediately after says `L=5` is admissible. Theorem 1.1 explicitly states `E(X)=O(X^(7/10))` with ineffective implied constant. Bhowmik–Grimmelt arXiv:2607.27282v2, Section 2 explicitly gives the even-target singular series, states it is bounded away from zero, and Conjecture 2.1 gives `r_2'(N) ~ S(N)N/(log N)^2`. Decision: retain the rough-complement theorem as `[proved_lemma + literature]` and explicitly label Zhao v2 as a primary preprint input rather than peer-reviewed consensus.
26. Re-ran `experiment_covering.py`, `experiment_construct.py`, and `experiment_hydra.py` from the saved files. SHA-256 hashes of all three `.txt` outputs were unchanged before vs. after the rerun, so the finite evidence is exactly reproducible in the present environment.
27. No further mathematical changes are planned for `RESULT.md`; it is frozen for integrity hashing. The only remaining workspace write will be final completion bookkeeping in this `TRACE.md` before the LWS child is marked complete.

## 2026-08-28 — final integrity / completion checkpoint

28. `RESULT.md` is frozen. SHA-256 computed from the saved file:
    `9904e8960150d9214bce1853b2b0de0e73b5b71267150b4f693b393c59f6d6bf`.
29. LSM status immediately before LWS completion: durable session `s_5d7c106167e7a936ea4cfb88`, active run `r_e02c38cfb977bcf2716bdc66`; Goal mode active; plan steps s1–s5 completed and s6 (integrity/completion bookkeeping) active. `TRACE.md` and `RESULT.md` both exist; all three saved experiments reproduced exactly; no Lean command was run; nothing was pushed.
30. Verified LWS CLI syntax with `python -m lws child-complete --help`. The next infrastructure action will mark child `goldbach-g32-260828` complete with completion ref
    `sha256:9904e8960150d9214bce1853b2b0de0e73b5b71267150b4f693b393c59f6d6bf`.
    This is the final write to the G32 research output directory; LWS/Goal/session terminal status will be recorded in their own durable infrastructure state and reported to the user.
