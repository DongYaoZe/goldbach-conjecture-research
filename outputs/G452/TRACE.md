# G452 TRACE — signed-modulus residual-free U1 attack

Date: 2026-08-30
Durable child: `goldbach-g452-260830`
Logical session: `s_403996a8603ccc4000714d3e`
Logical run: `r_947b0c8eb905a9fdc477fc10`
Goal plan: `cde170845311411fb31b95eb96dce18c`

## Scope / protocol

- Started a new Local Shell durable logical session in Goal mode.
- Bound `goldbach-g452-260830` to that session before substantive work.
- Child-owned writes restricted to `outputs/G452`.
- No Lean/lake command was run.
- No push, reset, clean, rebase, or destructive workspace operation was run.
- Finite algebra scripts were used only for exponent corroboration.
- Fixed Goldbach target `N` was kept fixed throughout; no target averaging was introduced.

## Task

Audit the residual-free U1 range

`9/16 < beta < 7/12`,

starting before Route188's majorization

`sum_q mu(q)(...) -> sum_q max_a |S_q(a;P)|`,

and preserve both the physical Möbius sign on the modulus-side family and the material frequency family

`h ~ H=P/Q`.

Goal: find a literal existing signed varying-modulus / q-h theorem proving a new substrip, or isolate the weakest exact theorem required.

## Frozen project-source hashes

- `00_RESEARCH_PROTOCOL.md`
  `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- `tasks/G452.md`
  `A419F206986A2583CE42B03B227E4BA1CBDC672AAFEFA9D456D2598A6E31214D`
- Route188
  `157F905F53A53803D0195FFED85261364D9DA81E6F5AFA31B90C41D128BFA600`
- Route125
  `353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085`
- Route175
  `E4ED9ACF6B2355444889157F7F4C0232AA3B16080DB046014926AFD7B5C58303`
- G436 RESULT
  `F401EAF330DB4BDBF32FD2B52B934515EA53A4B425801B35DCDE7C3094C63CA1`
- G440 RESULT
  `0670564B26F45157FA7D606BA0508FAFB462C637C7B734C5BB36283B0143F9D4`
- G441 RESULT
  `F835D4457CE14095C3CCA12F633928CB0F749C236CAED390F637AA0D4DAA0981`
- G273 RESULT
  `6E47C34A14127C43A3F0D023108880EB133B7A29092229742CA9F9821A011E61`
- G301 RESULT
  `9D20F4E3550A07E80935E69CA3E9297D5682AF11F75D412013BAA5F0BE1210AF`

## Primary sources independently acquired/read

### Irving

A. J. Irving, *Average Bounds for Kloosterman Sums Over Primes*, arXiv:1301.6372.

Temporary G452-owned primary TeX:

`outputs/G452/sources/irving/kloost_paper2.tex`

SHA-256:

`23B836B587BC53733BAA04A97F37615CF9C96AD5095E58E7E00642F9CA2F4C8E`

Direct source checks:

- definition `W_{a,q}` at source line ~180;
- Lemma 3.1 (`typeiimax`) at ~186--188, including literal `1<=L,M<=Q` and
  `Q(Q^(1/(2k))L^((2k-1)/(2k))M^(1/2)+L^((2k-1)/(2k))M)Q^epsilon`;
- Type I Lemma 3.4 (`typei`) at ~300--305;
- Vaughan setup from ~312 onward.

This independently confirms the Route188 source interface rather than merely trusting the parent summary.

### Fouvry--Kowalski--Michel

É. Fouvry, E. Kowalski, P. Michel, *Algebraic trace functions over the primes*, arXiv:1211.6043.

Temporary G452-owned primary TeX:

`outputs/G452/sources/fkm/weights-over-primes.tex`

SHA-256:

`71A2FE608E44A5313D07D4B3B7066A82B68CC237913DF74AF7CAAD9B7EA6AB1E`

Direct source checks:

- exceptional trace-weight definition around source lines 520--540;
- theorem `moebiussumthm` around lines 593--607;
- smoothed Möbius bound
  `sum mu(n)K(n)V(n/X) << Q_V X(1+p/X)^(1/6)p^(-eta)` for every `eta<1/24`;
- source remarks identifying the nontrivial length scale and smoothness dependence;
- rational additive-function discussion in the Introduction, confirming bounded-conductor rational phases are native trace-function examples.

## Current literature scan

A current web scan was made because G452 explicitly asks for a genuinely new signed theorem and the literature is time-sensitive.

Checked at least:

- Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, arXiv:2511.08445; published in GAFA on 2026-08-21. The paper gives strong complete-Kloosterman bilinear bounds for fixed composite moduli, but not the varying-modulus incomplete Möbius packet required here.
- William D. Banks and Igor E. Shparlinski, *Multiple sums with the Möbius function*, arXiv:2506.08787; QJM 77 (2026), 109--127. Its stated scope concerns Möbius sums over additive equations; the paper itself emphasizes that binary analogues remain out of reach. No literal reciprocal `q x h` theorem matching G452 was located.
- Recent complete/bilinear Kloosterman literature already surveyed by G436/G273 was treated as a possible interface only when coefficient/modulus geometry matched; no forced attachment was made.

Classification: literature scan, not an impossibility proof.

## Reconstruction of the packet

From Route125/G273/G301:

- logarithmic lift produces a fixed-target four-variable sum with physical `mu(a)` coefficient;
- after gcd extraction and Poisson, the nonzero phase is
  `e((N/g) h overline(m0)/a0)`;
- material frequency length is `H~AM/(gN)`;
- Poisson prefactor is `H^-1` at power scale;
- target `N` is fixed and enters only as a phase parameter.

On residual-free U1:

`Q=N^(1/2), P=N^beta, H=P/Q`.

Up to the already-certified Route125 separated smooth amplitudes, the exact signed packet is therefore

`H^-1 sum_{q~Q} mu(q) sum_{h~H} c_h sum_{p~P} log(p) W e_q(N h bar(p))`.

I deliberately did **not** primitive-descend `(Nh,q)` at this stage. The original reciprocal phase only requires `(p,q)=1`, automatic because `P>Q`; descent would entangle q and h and discard the exact joint structure the task asks to retain.

## Additive reciprocity audit

For `(p,q)=1`, independently verified

`bar(p)/q + bar(q)/p = 1/(pq) mod 1`.

Therefore

`e_q(Nh bar(p)) = e(Nh/(pq)) e_p(-Nh bar(q))`.

The Archimedean phase is uniformly smooth because

`N H/(P Q)=N/Q^2=1`.

So its normalized derivatives cost only constants / Route125-admissible smooth separation mass.

For `p not| N`, since `0<|h|<p`, the q-weight modulo p is the rational additive trace

`K(q)=e_p(-Nh/q)`.

It is nonexceptional: it has a rational pole at zero and is not of the exceptional linear additive/multiplicative form in the FKM source.

If `p|N`, at most one p~P can occur because P>N^(1/2); trivial contribution is `Q polylog(N)`, negligible.

## FKM attachment calculation

Apply the smoothed FKM Möbius theorem for fixed p,h with X=Q and modulus p~P:

`sum_{q~Q} mu(q)V(q/Q)e_p(-Nh/q)`

`<< N^o(1) Q (1+P/Q)^(1/6) P^(-1/24+epsilon)`

`<< N^o(1) Q^(5/6) P^(1/8)`.

This is a genuine q-sign power saving.

But after p restoration and h-count cancellation with H^-1:

`U << N^o(1) Q^(5/6) P^(9/8)`.

Exact N exponents checked by rational arithmetic script:

- beta=9/16: `403/384 = 1.049479...`;
- beta=7/12: `103/96 = 1.072916...`.

Therefore direct FKM gives no desired substrip.

Its q-saving, relative to trivial q length and rewritten as an H power, is

`theta_FKM(beta)=(2-3 beta)/(12(2 beta-1))`.

Values:

- beta=9/16: `5/24`;
- beta=4/7: `1/6`;
- beta=11/19: `5/36`;
- beta=15/26: `7/48`;
- beta=7/12: `1/8`.

This is a calibration only; it cannot be multiplied into Irving without a new theorem.

## Structural incompatibility: why Irving x FKM is not automatic

Irving's prime-side gain requires Vaughan factorization of the von Mangoldt variable, producing `n=lm` and Type-II blocks. After that factorization, reciprocity would make the trace modulus `lm`, which is varying and composite; FKM's prime-modulus theorem is no longer literal.

If reciprocity is applied first, p remains prime and FKM is literal, but the p-family has no Irving estimate left and must be restored too crudely.

This is the core G452 obstruction.

A hypothetical lossless combination of the two strengths is useful only as a benchmark. Solving

`theta_FKM(beta)=theta_req(beta)`

gives exactly

`beta=11/19`, `theta=5/36`.

So an “Irving + full FKM q gain” joint theorem would reach `beta<11/19`, but no such theorem is currently available.

## Character completion audit

For prime p and p not| Nh, with

`tau_p(chi)=sum_x chi(x)e_p(x)`, exact multiplicative Fourier inversion gives

`e_p(-Nh bar(q))=(p-1)^-1 sum_chi tau_p(chi) bar(chi(-Nh)) chi(q)`.

After legal smooth tensor separation the packet becomes schematically

`H^-1 sum_{p~P} log p/(p-1) sum_chi tau_p(chi) bar chi(-N) H_barchi M_chi`,

with

`H_chi=sum_{h~H} c_h chi(h)`,
`M_chi=sum_{q~Q} mu(q)V(q/Q)chi(q)`.

Principal character:

- `tau(chi0)=-1`;
- `M_chi0` has standard Möbius zero-free/PNT cancellation;
- harmless.

Nonprincipal characters:

standard prime-modulus multiplicative large sieve gives

`sum_{p~P} sum_chi |H_chi|^2 << N^o(1) P^2 H`,

`sum_{p~P} sum_chi |M_chi|^2 << N^o(1) P^2 Q`.

Using `|tau|~P^(1/2)`, `(p-1)^-1~P^-1`, Cauchy yields

`U << N^o(1) P Q = N^(1+o(1)) H`.

Thus separate character moments lose the full H and are worse than Irving. A useful character theorem must retain a joint Gauss/h/Möbius correlation rather than Cauchy-separating the factors.

## Exact weakest gain calculation

Route188 Type-II:

`Q^(5/4)P^(2/3)+Q P^(7/8)`.

Postulate a common joint `H^-theta` gain on the Type-II packet. With `P=Q^sigma`, `sigma=2 beta`, target is `Q^2=N`.

First term condition:

`5/4 + 2 sigma/3 - theta(sigma-1) < 2`.

Hence

`theta > theta1(beta)=(16 beta-9)/(12(2 beta-1))`.

Second term condition:

`1 + 7 sigma/8 - theta(sigma-1) < 2`,

hence

`theta > theta2(beta)=(7 beta-4)/(4(2 beta-1))` when positive.

Difference:

`theta1-theta2=(3-5 beta)/(12(2 beta-1))>0`

through the full strip because beta<7/12<3/5.

Therefore `theta1` is the unique requirement.

Solving equality gives

`beta_theta=(9-12 theta)/(16-24 theta)`.

Exact checkpoints from rational-arithmetic script:

- theta -> 0+: opens immediately past 9/16;
- theta=1/12 -> beta=4/7;
- theta=1/8 -> beta=15/26;
- theta=1/6 -> beta=7/12.

At beta=7/12,

`H=N^(1/12)=P^(1/7)`;

therefore

`H^(-1/6)=P^(-1/42)`.

This exactly matches Route188's hostile-top missing gain.

## Finite diagnostics

Used exact Python `fractions.Fraction` arithmetic to verify all threshold identities and endpoint exponents. Key output:

- at beta 9/16: Irving E1=1, E2=127/128, theta_req=0;
- at beta 4/7: theta_req=1/12;
- at beta 11/19: theta_req=theta_FKM=5/36;
- at beta 15/26: theta_req=1/8;
- at beta 7/12: Irving E1=73/72, E2=97/96, theta_req=1/6, theta_FKM=1/8.

Computations are corroboration only; algebra is displayed in RESULT.

## Hostile verdict

No existing theorem found in this audit proves a fixed substrip above beta=9/16 while preserving both `mu(q)` and the material `h` family.

However, the task produces a sharp and materially weaker theorem target than a generic square-root cancellation demand:

prove an `H^-theta` saving on top of Irving's full Type-II pair, before q/h absolute restoration.

- any theta>0 is already new progress;
- theta=1/6 closes the entire residual-free strip;
- at the top this is exactly the already-known P^-1/42 deficit.

The most promising concrete structural route exposed by G452 is additive reciprocity followed by a theorem that extends Möbius-vs-rational-trace cancellation from fixed prime modulus to the **varying composite Vaughan modulus while simultaneously retaining the h average**. Existing FKM and Irving theorems each control one side of this desired hybrid, but not both at once.

Goldbach remains OPEN.

## Finalization record

- Temporary primary-source copies were removed after their hashes and theorem details were recorded; `outputs/G452` contains only `RESULT.md` and `TRACE.md`.
- UTF-8 check: no U+FFFD and no NUL bytes.
- Trailing-whitespace check: zero lines in both artifacts.
- `git diff --check -- outputs/G452`: clean.
- Secret scan over `outputs/G452/**`: no findings.
- Frozen `RESULT.md` SHA-256:
  `4342BF066A2135AAC929FD838A0695BA00ACAC462CE3DE755FFC39AA4B5FC57D`.
- `RESULT.md` will not be modified after this hash.

## Durable completion

LWS `child-complete` accepted the frozen result:

- durable task status: `completed`;
- legacy task state: `COMPLETED`;
- completion ref: `sha256:4342BF066A2135AAC929FD838A0695BA00ACAC462CE3DE755FFC39AA4B5FC57D`;
- generation: `0`;
- protocol revision: `1`.
