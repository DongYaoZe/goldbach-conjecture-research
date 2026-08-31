# G545 TRACE — hostile algebra/source audit of the M1 full-covariance projection

Date: 2026-08-31
Local Shell logical session: `s_5449e57756d299f184c14fda`
Expected LWS registry child id: `goldbach-g545-260831`

## T00 — protocol, infrastructure and durable-session discipline

Read `tasks/G545.md` and `00_RESEARCH_PROTOCOL.md` first.

The G545 packet explicitly overrides the usual child completion mechanics while local infrastructure is under repair:

- do not invoke Git;
- do not invoke Python;
- do not invoke the Python LWS CLI;
- use PowerShell `Get-FileHash -Algorithm SHA256`;
- freeze `RESULT.md` read-only;
- record deferred LWS registry binding/completion rather than blocking the mathematics.

Accordingly, a fresh Local Shell MCP durable logical session and Goal plan were started, but the usual

`python -m lws child-bind-session ...`

was deliberately not executed. The mathematical/filesystem child is completed under `outputs/G545`; registry bind/completion remains deferred until the Python LWS CLI repair is finished.

No Lean/lake and no push were used.

## T01 — sources read

Project sources read:

- `outputs/G531/RESULT.md` and `TRACE.md`;
- `synthesis/PARENT_ROUTE_207_M1_centered_covariance_critical_reduction.md`;
- `synthesis/PARENT_ROUTE_230_M1_wave20_full_covariance_frontier.md`;
- `synthesis/PARENT_ROUTE_234_wave20_late_return_correction_and_wave21_launch.md`;
- `outputs/G496/RESULT.md`;
- `outputs/G497/RESULT.md`;
- `outputs/G512/RESULT.md`;
- `outputs/G514/RESULT.md` and the relevant numerator-gcd lines of `TRACE.md`.

Adjacent G544/G546 **task packets only** were read to check the Wave21 certification intent. No G544 result/trace was read.

Primary/author sources inspected:

1. H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134. The extracted Section 8 text was read and physical p.132 was rendered and visually checked. It explicitly groups characters induced by the same primitive character and records the squarefree/coprime inducing-quotient condition for nonzero induced Gauss sums, with primitive conductor size in `|tau(chi)|^2`.
2. Kevin Ford, James Maynard, Terence Tao, *Chains of large gaps between primes*, arXiv:1511.04468, Lemma 2.1. The possible exceptional character is unique/quadratic and its conductor is squarefree apart from a factor at most 4.
3. Robert C. Vaughan, *Math 571 Chapter 6: The Bombieri–Vinogradov Theorem* (author notes, 13 Jan 2025), including the primitive-character mean-value setup.

PowerShell SHA-256 provenance for all key files was recorded in `SOURCE_HASHES.txt`.

## T02 — maintained M1 scales

Use

\[
Q=N^{1/2},\qquad M=PT_1T_2=N^\beta,\qquad
H=M/Q,
\]
\[
X:=PT_1=QK,\qquad K=H/T_2,\qquad
Y:=HT_2,
\qquad XY=QH^2,
\]
with
\[
\frac47<\beta<\frac7{12}.
\]

The repaired Route207 covariance target on the nonresonant packet is

\[
\mathcal D_{nr}
=\sum_{q\asymp Q}\mu(q)
\sum_{a(q)}^*\Delta_q(a)B_q(a).
\]

The raw critical scale is

\[
Q^2H.
\]

G496/G512 certify the separate positive product variance only automatically for primitive conductor `D>=K`; G531 claims that low induced conductors can instead be projected **linearly inside the covariance** before the damaging positive Cauchy step.

## T03 — exact multiplicative Fourier normalization

For unit numerator `A` and unit reciprocal variable `u` modulo q,

\[
 e_q(A\bar u)
 =\frac1{\phi(q)}
 \sum_{\chi\bmod q}
 \tau_q(\chi)\overline{\chi(A)}\chi(u),
\]
where
\[
\tau_q(\chi)=\sum_{x\bmod q}\chi(x)e_q(x).
\]

Expanding the Gauss sum, character orthogonality forces `xu=A mod q`, proving the normalization exactly.

This formula is literal only on the unit numerator layer. In the maintained M1 root G514 explicitly records `(N,q)=1`, so its extra unit condition is `(h,q)=1`.

This restriction is the eventual scope repair: G531 correctly states the formula on the primitive/unit numerator packet, but the broad phrase “full covariance” can obscure the fact that `(h,q)>1` requires a separate exact descent.

## T04 — induced character formula and local masks

Let q be squarefree,
\[
q=ds,\qquad(d,s)=1,
\]
and let `psi mod d` be primitive. The induced character modulo q is exactly

\[
\chi_{\psi,s}(n)=\psi(n)1_{(n,s)=1}.
\]

Thus the p and t1 factors retain the exact exclusions `p\nmid s`, `t_1\nmid s`, and the complementary packet retains `1_{(ht_2,s)=1}`. No local inducing-cofactor mask may be discarded before a theorem interface is checked.

For the G531 absolute-envelope argument, these masks only delete terms. Hence

\[
|P_\psi^{(s)}T_{1,\psi}^{(s)}|\ll XN^{o(1)},
\qquad
|\mathcal C_{ds,\psi}^{nr}|\ll YN^{o(1)}
\]
legally.

The complementary q-dependent packet is still one physical `(h,t_2)` family of size `YN^{o(1)}`. The s-lift family is outside it and is paid exactly once through the `1/phi(ds)` sum. No hidden `Q/d` multiplicity is present inside `C`.

## T05 — exact induced Gauss sign and orientation

CRT gives

\[
\tau_{ds}(\chi_{\psi,s})
=
\left(\sum_{a\bmod d}\psi(a)e_d(a\bar s)\right)
\left(\sum_{b\bmod s}^* e_s(b\bar d)\right).
\]

The second factor is `mu(s)`. In the first factor, substitute `a=sx`:

\[
\sum_a\psi(a)e_d(a\bar s)
=\psi(s)\sum_x\psi(x)e_d(x)
=\psi(s)\tau_d(\psi).
\]

Therefore

\[
\boxed{
\tau_{ds}(\chi_{\psi,s})
=\mu(s)\psi(s)\tau_d(\psi),
}
\]
and, because q is squarefree,

\[
\boxed{
\mu(ds)\tau_{ds}(\chi_{\psi,s})
=\mu(d)\psi(s)\tau_d(\psi).
}
\]

The surviving orientation is `psi(s)`, not its conjugate. This agrees with G497/G531.

Montgomery–Vaughan p.132 independently confirms the induced magnitude ledger: the Gauss magnitude is controlled by the primitive conductor d, not the physical modulus q.

## T06 — exact lift mass

For squarefree coprime d,s,

\[
\frac1{\phi(ds)}=\frac1{\phi(d)\phi(s)}.
\]

With `s\asymp Q/d`, the standard `n/phi(n)=N^{o(1)}` envelope gives

\[
\frac1{\phi(s)}\ll\frac{N^{o(1)}}s,
\qquad
\frac1{\phi(d)}\ll\frac{N^{o(1)}}d.
\]

Therefore

\[
\boxed{
\sum_{s:ds\asymp Q}^{sf,(s,d)=1}
\frac1{\phi(ds)}
\ll\frac{N^{o(1)}}d.
}
\]

This remains uniform when `Q/d` is O(1): there are O(1) compatible s and `1/phi(ds)\ll N^{o(1)}/Q\le N^{o(1)}/d`.

## T07 — per-character and conductor-block bounds

The exact unit projected component has the form

\[
\mathcal D_{d,\psi}^{nr}
=\mu(d)\tau_d(\psi)\overline{\psi(N)}
\sum_{s:ds\asymp Q}^{sf}
\frac{\psi(s)}{\phi(ds)}
P_\psi^{(s)}T_{1,\psi}^{(s)}
\mathcal C_{ds,\psi}^{nr}.
\]

Using only

\[
|\tau_d(\psi)|=\sqrt d,
\]
the T04 envelopes and T06 lift mass,

\[
\boxed{
|\mathcal D_{d,\psi}^{nr}|
\ll XYd^{-1/2}N^{o(1)}.
}
\]

On d~D, there are O(d) primitive characters for each conductor and O(D) conductors. Thus

\[
\boxed{
\mathcal D_D^{nr}
\ll XYD^{3/2}N^{o(1)}.
}
\]

No primitive-character count was omitted. The D^(3/2) is the correct absolute block scale.

Relative to Q^2 H,

\[
\frac{\mathcal D_D^{nr}}{Q^2H}
\ll\frac HQD^{3/2}N^{o(1)}.
\]

For `D=N^delta`, the relative exponent is

\[
\boxed{\beta-1+\frac32\delta.}
\]

Hence the exact fixed-power linear projection frontier is

\[
\boxed{
D_{lin}=(Q/H)^{2/3}=N^{\frac23(1-\beta)}.
}
\]

## T08 — all d<K and hostile-top margins

Summing all low conductors absolutely gives

\[
\mathcal D_{2\le d<K}^{nr}
\ll XYK^{3/2}N^{o(1)}.
\]

Since `K<=H`,

\[
\frac{XYK^{3/2}}{Q^2H}
=\frac{HK^{3/2}}Q
\le\frac{H^{5/2}}Q.
\]

At beta->7/12,

\[
\frac52(\beta-1/2)-1/2=-7/24.
\]

So the entire d<K band is fixed-power negligible throughout strict M1.

At the same top endpoint,

\[
\log_ND_{lin}=5/18,
\qquad
\log_NK<1/12.
\]

Thus the low linear range and the high primitive-large-sieve range overlap by a large fixed power.

## T09 — high-conductor unit stitch

G496/G512 give on d~D

\[
V_A(D)\ll(D+X/D)X N^{o(1)}.
\]

Because D<=Q, this is O(QX) for every D>=K=X/Q.

Choose the partition at D_lin. Since D_lin>>K:

- D<D_lin is handled by the linear projected bound;
- D>=D_lin is handled by the already-audited positive large sieve.

Every physical character has a unique primitive conductor, so there is no duplication. There is no intermediate conductor gap.

Cauchy with

\[
V_B\ll Q^2Y N^{o(1)}
\]
gives

\[
(QX)^{1/2}(Q^2Y)^{1/2}=Q^2H.
\]

This reaches **only the critical scale**. There is no K^-eta gain.

## T10 — principal, exceptional, (d,N), conductor-4 and prime-power cases

### Principal

The conductor-one character is the separately centered/Ramanujan packet. Route207/G496 bound it by

\[
QH^2N^{o(1)},
\]
fixed-power below Q^2H.

### (d,N)>1

G514 records `(N,q)=1` on the maintained M1 primitive root. Since d|q, `(d,N)>1` cannot occur in this root. G531's separate discussion is harmless but not needed here.

### conductor 4 / prime-power conductors

Physical mu(q) forces squarefree q. Any primitive conductor inducing to q divides q and is squarefree. Hence no p^2 conductor, in particular no conductor carrying a factor 4, occurs.

Ford–Maynard–Tao Lemma 2.1 says the possible exceptional conductor is squarefree apart from a factor at most 4. A genuinely 4-divisible exceptional conductor is therefore incompatible with this physical q-family.

### compatible exceptional character

For a compatible squarefree exceptional conductor d0,

\[
\frac{|\mathcal D_{exc}|}{Q^2H}
\ll\frac{H}{Q\sqrt{d_0}}N^{o(1)}
\le N^{-5/12+o(1)}.
\]

Uniqueness is not used as a quantitative smallness theorem.

## T11 — nonunit numerator scope repair

This is the first line where the literal “full covariance” reading needs repair.

The ordinary formula in T03 assumes `(h,q)=1`. For a nonunit numerator define

\[
g=(h,q),\qquad h=gh_0,\qquad q=gq_0.
\]

Because q is squarefree and `(N,q)=1`,

\[
(g,q_0)=1,\qquad(Nh_0,q_0)=1.
\]

The phase descends exactly:

\[
 e_q(Nh\bar u)=e_{q_0}(Nh_0\bar u).
\]

Write q0=ds. Then

\[
\mu(q)=\mu(g)\mu(d)\mu(s)
\]
and the induced Gauss identity gives

\[
\mu(q)\tau_{ds}(\chi_{\psi,s})
=\mu(g)\mu(d)\psi(s)\tau_d(\psi).
\]

The extra mu(g) has unit magnitude.

For fixed h, every exact g is a divisor of h, so the number of possible exact gcd values is

\[
\tau(h)=N^{o(1)}.
\]

The lift sum in s for each fixed (g,d) still satisfies `N^{o(1)}/d`. Consequently the same trivial linear projection gives

\[
\boxed{
|\mathcal D_{d,\psi}^{all\ gcds}|
\ll XYd^{-1/2}N^{o(1)}.
}
\]

Thus the **low-conductor projection frontier survives numerator-gcd descent unchanged**.

However G531 does not write this argument, and its high-conductor unit-packet large-sieve stitch should not simply be transplanted to every descended q0 without rechecking the changed physical modulus/frequency ledger. G514 already supplies the exact project-level solution: include `(h,q)=1` by Möbius inclusion-exclusion, perform the second h-Poisson/divisor switch, and reach the complete numerator-gcd family at the same critical Q^2H power scale.

Therefore G545's parent-facing repair is:

> G531 certifies the induced-conductor projection on the unit packet. The low projection itself extends through exact numerator-gcd descent with no exponent loss, but full physical criticality should be stated as **G531(unit) + G514(nonunit/gcd stitch)** unless a separate high-conductor nonunit character proof is written.

## T12 — PowerShell-only finite guardrail

Because the task forbids Python, `outputs/G545/CHECK.ps1` was written and executed.

It tests:

1. the exact induced quadratic Gauss identity on several squarefree `q=ds` examples;
2. the generalized nonunit numerator identity on squarefree `q=gds` examples;
3. the hostile-top D_lin exponent `5/18`;
4. the K ceiling `1/12`;
5. the all-d<K normalized hostile-top exponent `-7/24`.

An initial checker failure was traced to a **PowerShell case-insensitive variable collision** (`$A` and `$a` referred to the same variable). The script was repaired by renaming the additive numerator and loop variable; no mathematical formula changed.

Final run:

- induced Gauss maximum numerical error `<9e-16`;
- generalized nonunit maximum numerical error `<4e-14`;
- `Dlin_N_exponent_top = 0.277777...`;
- `K_N_exponent_ceiling = 0.083333...`;
- `all_d_lt_K_normalized_exponent_top = -0.291666...`;
- `ALL_G545_CHECKS_PASSED`.

The checker is a finite guardrail only, not evidence for an infinite theorem.

## T13 — verdict

\[
\boxed{\textbf{REPAIR}}
\]

Passed literally:

- unit Fourier normalization;
- induced character and every s-local mask;
- induced Gauss sign and psi(s) orientation;
- physical mu(q) cancellation on the inducing cofactor;
- no hidden complementary-packet lift multiplicity;
- lift mass N^o/d;
- per-character XY/sqrt(d);
- block XY D^(3/2);
- all d<K fixed-power deletion;
- D_lin=(Q/H)^(2/3);
- exceptional/conductor-shape ledger;
- unit high-conductor stitch with no gap/double count.

Repair required:

- do not describe the G531 character proof alone as covering all numerator-gcd layers;
- state it as a unit-numerator projection, or explicitly stitch to G514 for `(h,q)>1`;
- the low-conductor projection does extend through numerator-gcd descent at the same frontier, but G545 does not promote a new high-conductor nonunit character theorem.

The conclusion is only

\[
\mathcal D_{nr}\ll Q^2H N^{o(1)}
\]
at the raw power scale after proper assembly. It is not subcritical. No K^-eta and no arbitrary-log gain is proved.

M1 remains open. Goldbach remains OPEN.

## T14 — finalization plan

Before declaring filesystem completion:

1. re-read RESULT and TRACE;
2. recheck key shared-source hashes for concurrent drift;
3. rerun CHECK.ps1;
4. remove `_tmp` source render;
5. validate that every remaining file under outputs/G545 is task-owned;
6. scan for secrets;
7. freeze RESULT read-only;
8. hash RESULT with PowerShell Get-FileHash;
9. append the frozen digest and final file ledger to TRACE;
10. finish the Local Shell Goal/session while recording LWS registry completion as deferred per the task packet.

## T15 — final freeze, hash, scope and deferred registry completion

All key parent/source hashes were rechecked immediately before freeze and remained byte-stable. `CHECK.ps1` was rerun after the final mathematical draft and returned `ALL_G545_CHECKS_PASSED`.

The temporary primary-source rendering directory was removed. Before freeze, `outputs/G545` contained only task-owned files and the PowerShell trailing-whitespace audit returned zero findings. The Local Shell secret scan returned zero findings. Git was not invoked, as required by the task packet.

`RESULT.md` was then set read-only. Frozen SHA-256:

`a22376b081aae2756c8645cad946b909deb9a2564def6fa4586683de0c318197`

The same digest is stored in `RESULT.sha256`. `RESULT.md` was not modified after this freeze.

Final task-owned artifact set is intended to be:

- `RESULT.md`;
- `RESULT.sha256`;
- `TRACE.md`;
- `CHECK.ps1`;
- `CHECK.txt`;
- `SOURCE_HASHES.txt`.

The usual Python LWS registry bind/completion commands were **not** invoked. This is deliberate, not an execution failure: `tasks/G545.md` and Route234 explicitly prohibit Python/Python-LWS operations while infrastructure repair is ongoing and instruct children to record deferred registry completion instead. The expected registry id is `goldbach-g545-260831`; binding/completion of that registry record remains deferred until the CLI repair is complete.

The Local Shell logical Goal session itself is being finished normally. Mathematical/filesystem status: **complete**. Registry status: **deferred by protocol**.

G545 verdict remains **REPAIR**. M1 and binary Goldbach remain OPEN.
