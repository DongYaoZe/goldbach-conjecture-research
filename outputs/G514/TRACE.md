# G514 TRACE — M1 primitive full-conductor signed Gauss theorem attack

Date: 2026-08-31
Durable child: `goldbach-g514-260830`
Logical session: `s_e68d3b28ae88ede0e1ebb529`
Write boundary: only `outputs/G514/`.

No Lean/lake command is used. No push is performed. Fixed adversarial even `N` throughout.

## T00 — task and inherited critical object

G514 starts from G497's exact conductor cancellation, not from the unrepaired G461 variance claim.

On a strict nonresonant M1 cell,

\[
Q=N^{1/2},\qquad M=PT_1T_2=N^\beta,\qquad H=M/Q=N^{\beta-1/2},
\qquad 4/7<\beta<7/12,
\]
\[
K=H/T_2=PT_1/Q,
\qquad X:=PT_1=QK,
\qquad Y:=HT_2,
\qquad XY=QH^2.
\]

Route197/G460 has separately deleted the exact resonance `t_2|h`. G496 repairs Route207 by retaining the low induced-conductor obstruction `E_<K`; G497 then shows that in the Gauss decomposition every imprimitive lift loses the hoped-for lift Möbius sign and the hard signed sector is the primitive full-conductor family

\[
\boxed{
\mathfrak G_{\rm prim}^{nr}
=\sum_{q\asymp Q}^{sf}\frac{\mu(q)}{\phi(q)}
\sum_{\psi\bmod q}^{*}
\tau_q(\psi)\overline{\psi(N)}
P_\psi T_{1,\psi}\,\mathcal C_{q,\psi}^{nr}.
}
\tag{T00.1}
\]

The raw critical scale is `Q^2 H`; after the unchanged Route125 factor `H^{-1}` this is `Q^2=N`. On fixed-power `K`, G514 seeks any `K^{-eta}` beyond criticality before Hölder/Cauchy erases `mu(q) tau_q(psi)`.

## T01 — exact primitive Gauss projector, M1-specific version

For squarefree `q` and units `A,B mod q`, primitive character orthogonality plus CRT gives

\[
\boxed{
\frac{\mu(q)}{\phi(q)}
\sum_{\psi\bmod q}^{*}
\tau_q(\psi)\overline{\psi(A)}\psi(B)
=
\sum_{de=q}
\frac{\mu(d)\mu(e)}{\phi(e)}
 e_d\!\left(A\overline{eB}\right).
}
\tag{T01.1}
\]

Apply this pointwise with
\[
A=Nh,\qquad B=pt_1t_2.
\]
The nonresonant selector `t_2\nmid h` is untouched because the identity is pointwise in `(h,t_2)`.

The `e=1,d=q` face of (T01.1) is exactly
\[
\boxed{\mu(q)e_q(Nh\overline{pt_1t_2}),}
\tag{T01.2}
\]
the original signed physical M1 reciprocal phase, with coefficient one.

Thus linear primitive root-number/Gauss orthogonality is an invertible projector reassembly. Any proof which estimates the divisor faces independently and positively has not gained anything on the `e=1` face.

`checker.py` verifies (T01.1) numerically on 150 unit-pairs over the squarefree composite moduli `15,21,35,55,65,77`, with maximum error below `9.2e-15`.

## T02 — prime-modulus saturation kills a pure q-sign explanation

For prime `q=p`, every nonprincipal character is primitive and (T01.1) reduces to

\[
\frac{\mu(p)}{p-1}
\sum_{\psi\ne\psi_0}
\tau_p(\psi)\overline{\psi(A)}\psi(B)
=
-e_p(A\bar B)-\frac1{p-1}.
\tag{T02.1}
\]

Since `mu(p)=-1` is constant over the whole prime-modulus subfamily, there is no direct Möbius-sign oscillation there. The correction `1/(p-1)` is power-small after full family restoration. Hence, at fixed `N`-power scale, the primitive prime-q Gauss packet is simply the original reciprocal packet.

This is not a lower bound for the signed total over all q. It is a no-free-lunch certificate for any proposed mechanism whose only source of saving is variation of `mu(q)` or calling the Gauss factor a root number.

## T03 — bounded-order primitive characters are a genuine negligible subfamily

Fix an integer `J>=2`. For squarefree `q`, the number of primitive characters with `psi^J=1` is at most
\[
J^{\omega(q)}=N^{o(1)}.
\]
On the full-conductor layer `|tau_q(psi)|=q^{1/2}` and `phi(q)=q^{1+o(1)}`. Trivially,
\[
|P_\psi T_{1,\psi}|\ll XN^{o(1)},
\qquad
|\mathcal C_{q,\psi}^{nr}|\ll YN^{o(1)}.
\]
Using `XY=QH^2`, the complete fixed-order contribution obeys
\[
\boxed{
\mathfrak G_{\psi^J=1}
\ll Q^{3/2}H^2N^{o(1)}.
}
\tag{T03.1}
\]
Relative to `Q^2H`, the ratio is
\[
\frac{H}{Q^{1/2}}
=N^{\beta-3/4}
\le N^{-1/6+o(1)}
\]
throughout `beta<7/12`. After the physical `H^{-1}` prefactor this is
\[
N^{\beta+1/4+o(1)}\le N^{5/6+o(1)}.
\]

Therefore every fixed-order primitive sector, including real/quadratic/self-dual characters, is fixed-power negligible. The critical character mass necessarily lies in high-order complex primitive characters.

## T04 — second Poisson in the smooth material h family gives a direct critical bypass

G493 confirms at proof level that a Route125 material-frequency variable can be Poisson-summed after the standard tensor/Mellin separation because its inherited localizer is smooth. The same ancestry applies to the M1 packet.

The only arithmetic h-couplings that must not be silently smoothed away are:

1. the primitive numerator condition `(h,q)=1` (with `(N,q)=1` already fixed); and
2. the nonresonant selector `t_2\nmid h`.

The resonance `t_2|h` is separately power-small by G460, so it may be added back and subtracted after the transform. For `(h,q)=1`, use the exact Möbius inclusion-exclusion
\[
1_{(h,q)=1}=\sum_{g\mid(h,q)}\mu(g).
\tag{T04.1}
\]
Because the physical outer coefficient is `mu(q)` and q is squarefree, write
\[
q=gd,\qquad h=gk.
\]
Then the two `mu(g)` factors cancel:
\[
\mu(q)\mu(g)=\mu(d),
\]
and the phase descends exactly to
\[
e_d(Nk\overline{pt_1t_2}).
\tag{T04.2}
\]

For one separated smooth h-localizer `W(k/(H/g))`, use the standard convention `\widehat W(\xi)=\int W(x)e(-x\xi)\,dx` and define `\widehat W^{\sharp}(\xi):=\widehat W(-\xi)`. Poisson gives
\[
\sum_k W\!\left(\frac{k}{H/g}\right)e_d(Nk\bar u)
=
\frac Hg
\sum_{\ell\equiv N\bar u\ (d)}
\widehat W^{\sharp}\!\left(\frac{H\ell}{gd}\right),
\qquad u=pt_1t_2.
\tag{T04.3}
\]
Rapid decay restricts
\[
|\ell|\ll \frac{d}{H/g}N^\varepsilon
\asymp \frac QH N^\varepsilon=:LN^\varepsilon,
\tag{T04.4}
\]
**independently of g**. The congruence is
\[
\boxed{d\mid \ell u-N.}
\tag{T04.5}
\]

Now reorder the sums. For fixed `(g,ell,u)`, the admissible `d\asymp Q/g` are divisors of the polynomial-sized nonzero integer `ell u-N`, hence there are only `N^{o(1)}` choices.

The exact zero case `ell u=N` forces `u|N`; the structured three-prime `u` choices are `N^{o(1)}` and the resulting family is power-small. In particular `ell=0` is impossible on the primitive numerator layer because `(N,d)=1`.

On a dyadic `g\asymp G` block, the absolute family count is therefore
\[
G\cdot \frac HG\cdot L\cdot M\,N^{o(1)}
=H\frac QH(QH)N^{o(1)}
=\boxed{Q^2H N^{o(1)}}.
\tag{T04.6}
\]
There are only logarithmically many g-blocks.

Thus **without any all-character positive variance estimate** one directly reaches the repaired critical raw scale for the physical M1 packet. This does not give `K^{-eta}`, but it shows that the open low-conductor energy `E_<K` is not logically necessary merely to reach `Q^2H`; it is an obstruction specific to the centered-character proof architecture.

This is a coordinate/reduction advance, not an M1 deletion, because the Route125 logarithmic restoration still requires genuine saving below criticality.

## T05 — exact fixed-determinant geometry exposed by h-Poisson

On the principal `g=1` determinant face of (T04.5), put
\[
a:=\ell t_2,\qquad b:=pt_1,
\qquad r:=\frac{ab-N}{q}.
\]
Then
\[
\boxed{ab-qr=N.}
\tag{T05.1}
\]
The scale identities are exact at N-power level:
\[
\ell\asymp L=Q/H,
\qquad T_2=H/K,
\qquad PT_1=QK,
\]
so
\[
\boxed{a\asymp Q/K,\qquad b\asymp QK,\qquad q\asymp Q,\qquad r\ll Q.}
\tag{T05.2}
\]
In particular
\[
\boxed{AB=Q^2=N.}
\tag{T05.3}
\]
The parameter `K` is exactly the anisotropy of the two complementary first-row lengths.

The full g-expansion yields the same first-row lengths but
\[
d\asymp Q/g,\qquad r\ll Qg,
\]
so every numerator-gcd block is another determinant-N rectangle with reciprocal second-row aspect ratio.

The `checker.py` finite guardrail verifies 108 congruence-to-determinant instances and the exact exponent identities
\[
\log_N A=1/2-\kappa,\qquad
\log_N B=1/2+\kappa,
\]
where `K=N^kappa`, as well as the critical count identity
\[
H\cdot(Q/H)\cdot M=Q^2H.
\]

## T06 — theorem target in determinant coordinates

For the g=1 bulk, after compressing the divisor-bounded representations `a=ell t_2` and `b=pt_1` but retaining their actual coefficient class, the new theorem-facing object is schematically
\[
\boxed{
\mathfrak D_K(N)
:=
H\sum_{ab-qr=N}
\alpha_a\beta_b\,\mu(q)\,W(a,b,q,r),
}
\tag{T06.1}
\]
with
\[
a\asymp Q/K,\quad b\asymp QK,\quad q\asymp Q,\quad |r|\ll Q
\]
on the main dyadic quotient block, plus the exact g-descended variants.

The coefficient `alpha_a` is the short-dual/prime convolution coming from `(ell,t_2)`; `beta_b` is the two-prime product coefficient from `(p,t_1)`. These are not arbitrary dense sequences, and `mu(q)` must remain inside the determinant sum.

A sufficient fixed-power theorem is
\[
\boxed{
\mathfrak D_K(N)\ll Q^2H K^{-\eta}N^{o(1)}
}
\tag{T06.2}
\]
for some fixed `eta>0` on strict cells with `K=N^{\kappa+o(1)}`, uniformly in fixed adversarial `N` and the exact Route125 localizers/gcd blocks. On subpower K one instead needs enough arbitrary logarithmic saving to pay the Route125 log budget.

(T06.2) is an arithmetic restatement of the G514 primitive-Gauss target, not a proof of it.

## T07 — current theorem interfaces do not supply the determinant saving

### Harper 2025 BDH

Primary PDF preserved in `sources/harper_bdh_2025.pdf`.

Harper's Theorem 1 studies the natural Barban--Davenport--Halberstam variance of **one fixed sequence** and assumes a Progressions Condition, Non-concentration On Multiples, and a Hereditarily Sparse condition. The main variance scale is itself the diagonal scale `(Q/2) sum |a_n|^2`; the theorem does not produce a fixed-residue, signed-modulus `K^{-eta}` gain. Even if the compressed `ab` sequence satisfied the hypotheses, passing from the variance to the selected residue `N mod q` by Cauchy is critical rather than subcritical.

### Blomer--Risager--Shparlinski 2025

Primary PDF preserved in `sources/blomer_risager_shparlinski_2025.pdf`.

Their Theorem 1.1 proves
\[
\mathcal K(M_1,M_2;X)
\ll
\big(M_1M_2X+(M_1M_2)^{2/3}X^{7/6}\big)(M_1M_2X)^{o(1)}
\]
for a triple average of **complete Kloosterman sums**. They explicitly identify the first term with square-root cancellation in the modulus sum. G514, however, has a Möbius-weighted fixed-determinant component with structured entry coefficients. Fourier-completing it to complete Kloosterman sums introduces the same coefficient/dual-family issues already isolated in G497; BRS does not state an arbitrary `mu(c)`-weighted modulus theorem for those arrays. No literal attachment yields (T06.2).

### Dhanda--Haynes--Prasala 2026

Primary PDF preserved in `sources/dhanda_haynes_prasala_2026.pdf`.

Their Theorem 1 gives a uniform asymptotic for unweighted sup-norm counts of `2x2` integer matrices of determinant `n`, significant down to `X=n^{1/2+delta}`. Their Theorem 2 shows that at the exact square-root threshold `X=n^{1/2}`, prime and prime-square determinants have a **different arithmetic main term** from the large-box asymptotic. This is a useful guardrail: determinant-N lattice points at the square-root scale do not automatically exhibit generic mixing.

The result is isotropic and unweighted; inserting the anisotropic `Q/K x QK` support, prime-factor convolutions, the exact signed `mu(q)` component, and fixed target does not follow from it. Bounding the G514 rectangle by an isotropic box of side `QK` loses powers of K rather than gaining them.

### Current complete-Kloosterman / Kuznetsov route

G497/G423 already source-audit Blomer--Pascadi/Pascadi and related 2025--26 results. Completing the q or d inverse variable creates a full Möbius Fourier dual array; applying Cauchy/Parseval at that interface restores critical energy. The new determinant coordinate does not remove this issue.

## T08 — tested mechanisms / exact status

| Mechanism | G514 outcome |
|---|---|
| direct `mu(q)` sign | no standalone gain; prime q has constant sign `-1` |
| primitive root number / Gauss orthogonality | exact projector reassembly; physical reciprocal face survives with coefficient one |
| functional-equation/unitary transform | no positive L2 gain; same projector geometry |
| bounded-order/real primitive characters | fixed-power negligible, proved by counting |
| separate positive character moments | prohibited by task and anyway critical/low-conductor-sensitive |
| second Poisson in smooth material h | **positive structural reduction**: direct `Q^2H` critical bound and determinant surface |
| divisor switching after h-Poisson | exact critical count, no `K^{-eta}` |
| generic BDH | diagonal/critical; wrong selected-residue signed target |
| complete Kloosterman/Kuznetsov | wrong coefficient/dual family after completion |
| fixed-determinant unweighted counting | wrong weights/aspect ratio; square-root threshold itself arithmetically non-generic |
| joint high-order primitive Gauss/determinant cancellation | **OPEN / right target** |

## T09 — main research conclusion

G514 does not prove a fixed positive-power saving. It does sharpen the M1 architecture in two ways.

1. **Fixed-order primitive characters are eliminated:** all bounded-order root-number sectors are power-small, so the hard character mass is high-order complex primitive.
2. **Critical-scale bypass and determinant duality:** on each smooth Route125 packet, exact h-Poisson plus divisor switching reaches the raw `Q^2H` scale without invoking the repaired low-conductor product variance. The unresolved `K^{-eta}` is equivalent to a fixed-target signed determinant problem with complementary lengths `Q/K` and `QK`.

Thus the primitive full-conductor wall is not best described merely as a mysterious Gauss moment. Its irreducible physical face is a square-root determinant surface
\[
\boxed{ab-qr=N}
\]
with a structured prime-convolution row, a Möbius-signed modulus entry, and a quotient coordinate dyadically ranging up to `Q`. Current spectral, BDH and determinant-counting theorems do not provide the required component saving.

Goldbach remains OPEN.

## T10 — provenance hashes

Project inputs:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
1114AE4B0312610F3B068BC80711282AC50AAB7EB8FB0BD2F084E0267C49E203  tasks/G514.md
353B9BB5DB297026A632DF367FC4C7D6C4829AC9A7F8602CA799938E681BA085  Route125
DBF34C4CA0DE5B2AE0DB1BCA1B498EE7F3103ACEFDC402568DC0D7871CCD429D  Route207
B3819C6FC16FD5FAA66BA4A5A5CD55664AB6659CFECBA103E5FFEA2501564B33  G460 RESULT
EE9EB02945C0B8D10572B4890FF6EC0CF2FD51E6A52158C5B4FF3A6346B89E56  G461 RESULT
0AEEBF8E1EE2B0447FA538D9DB5014A13D956ED43C46B71757E91A1325F45359  G476 RESULT
190070563F96A7A44C7508088FE54B576E0339BFDAE746D64EC697E37AEEFA20  G493 RESULT
E7833AF41BC74EB4E419738C1CA8CE2CB423037C9DED5B50D8F1EF6297BD6887  G496 RESULT
E0A220EC043347E408935EDEFA55FD43631AAABE73078E933CCB3DFEDABCC0D1  G497 RESULT
1599697D907A181E6CCDB234C95F93116A1EA68CF1CFDCBE598E4FF706ED8231  G500 RESULT
5CF953E51D31926570B17B32AECC861BD22E8548F89B6667C71885613E301392  G462 RESULT
```

Primary sources preserved under `outputs/G514/sources/`:

```text
E128CF0174D2E4576F3D861FC3FB567DF63F715DD903AA5BEA731B18633FFF09  blomer_risager_shparlinski_2025.pdf
A03B8B050CFAADFD79640889A884405982407897A6C263E2BA88D09472CC1DAD  dhanda_haynes_prasala_2026.pdf
A2D1B8B241B86B8D0876FE9F8FBB5B449399112BD7FA77B1DDA54B84B844DD98  harper_bdh_2025.pdf
```

Relevant extracted-page text files and their hashes are also stored in the owned source directory.


## T11 — hostile pre-freeze audit

A final audit checked the exact M1 coefficient ancestry rather than assuming the abstract `gamma_{q,h,t2}` of G461 is arbitrary in `h`. G454 explicitly states that the Route125 amplitude is smooth in `(q,h,N)` with uniform derivative bounds on a compact cell and, after Mellin separation in the product variable, leaves a scalar smooth `h` coefficient. Therefore the second Poisson transform in T04 is source-consistent for each fixed outer arithmetic packet; the transformed weight may remain `q`/`d` dependent, but only boundedness and rapid dual decay are used in the divisor count.

The determinant quotient was also corrected before freeze: `ab-qr=N` gives `|r|=O(Q)` on the principal `g=1` block, not `r~Q` uniformly. The exact `r=0` face is `ab=N` and is fixed-target divisor-small. Every nonzero quotient is to be treated on a dyadic block `|r|~R`, `1<=R<<Q`, uniformly in `R`.

Pre-freeze guardrails:

- `python outputs/G514/checker.py`: `ALL G514 CHECKS PASSED`;
- primitive signed Gauss projector: 150 squarefree-composite unit-pair checks, max error `9.104505742017335e-15`;
- determinant reassembly: 108 exact finite checks;
- `git diff --check -- outputs/G514`: clean;
- no reparse/symlink target in the owned output tree;
- RESULT/TRACE contain no NUL or UTF-8 replacement characters;
- secret-marker scan: no hit;
- all tool writes in this child were under `outputs/G514` except the required LWS registry/session operations in the separate supervisor repository.

No Lean/lake command was run. No push was performed.

## T12 — RESULT freeze and hash

`RESULT.md` was frozen read-only after the final hostile audit.

SHA-256:

`3AAE7CB86F0C85BCD28249205529C1BDAA50A2BABACDADE41E0D89230D279BB6`

`RESULT.sha256` contains the same digest. The hash was recomputed after the read-only attribute was set and matched exactly. `checker.py` was rerun after freeze and again returned `ALL G514 CHECKS PASSED`; `git diff --check -- outputs/G514` remained clean.

## T13 — durable completion reconciliation

The frozen RESULT completion attempt used

`sha256:3AAE7CB86F0C85BCD28249205529C1BDAA50A2BABACDADE41E0D89230D279BB6`.

LWS rejected replacement of the completion reference because `goldbach-g514-260830` was **already terminal COMPLETED**. Read-only registry inspection showed:

- `task_status = completed`;
- `legacy_state = COMPLETED`;
- `lsm_session_id = s_e68d3b28ae88ede0e1ebb529`;
- existing `completion_ref = deferred-future-research:file:synthesis/PARENT_ROUTE_221_project_closeout.md#sha256=9feb87d503c62c500db5146015694fea6337332ffcf47fab7ef99193fe331a3a`.

The installed LWS worker protocol explicitly forbids reopening a completed protocol task and `child-complete` is idempotent only when the supplied completion_ref is identical. Therefore the pre-existing parent closeout reference was **not mutated or bypassed**. The actual G514 artifact hash is durably recorded in `outputs/G514/RESULT.sha256` and above in TRACE; RESULT remains read-only. No unresolved child spawn exists.
