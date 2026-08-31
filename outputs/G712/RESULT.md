# G712 RESULT — strict-blind composite-conductor M2 common-frequency attack

Date: 2026-08-31
Durable child: `goldbach-g712-260831`
Logical session: `s_2d6db62bca37f0303653b9e0`

## Verdict

\[
\boxed{\textbf{BLIND STRUCTURAL PASS + NEW EXACT COMPOSITE-STATE COLLAPSE; NO M2 DELETION}}
\]

G712 was run strict-blind against active G696. Before reading `outputs/G696/**` or any G696-derived synthesis, it independently reconstructed the squarefree near-primitive conductor / primitive-projector / h-Poisson geometry, froze a read-only provisional, and found that absolute divisor switching is critical.

After the blind freeze, G696 was opened. Its clean composite common-frequency coordinate agrees with the independent G712 derivation. G712 then adds one further exact linear reassembly lemma that is not merely a restatement of G696:

> **At fixed physical `(q,j)`, if all conductor states with composite true primitive conductor are reassembled before positivity, the internal composite reduced-modulus strata cancel exactly. Up to the already-certified arbitrary-log tail in the conductor lift, the entire centered composite-conductor packet collapses to only**
>
> 1. the gcd-one squarefree-composite physical modulus core; and
> 2. a prime reduced-modulus boundary.

No current audited theorem gives the extra logarithm required on the gcd-one composite core. Absolute divisor switching, including a largest-prime-factor/Titchmarsh-style positive decomposition, saturates the `JP^2=Q^2=N` scale.

Thus the main positive output is an **exact dimension/state reduction**, while the analytic conclusion is a **sharp no-go/target**, not a whole-route closure.

\[
\boxed{\text{M2 OPEN. Binary Goldbach OPEN.}}
\]

---

## 1. Strict blindness record

The G712 task explicitly prohibited reading G696 before a provisional freeze.

Before the freeze G712 read only the project protocol, hostile-certified M2 conductor/common-frequency ancestry, older independent child results, and primary-source copies used for theorem-interface checking. In particular it did **not** read:

- `outputs/G696/**`;
- any synthesis known to be derived from G696.

The independent provisional was written and then frozen read-only with SHA-256

```text
DDB70DD32E281D9DED8CEB95EDBCF47D9A134FC92D9DB104AA7EFF7A01DC57A6
```

Only after this freeze was `outputs/G696/RESULT.md` read.

The blind provisional already contained:

- the common physical frequency obtained by multiplying the conductor lift and primitive-projector divisor into the Poisson frequency;
- the exact gcd recovery of that product from `(q,j)`;
- the full truncated Möbius divisor selector over conductor states;
- the `JP^2=Q^2` absolute-switching saturation;
- the warning that a fixed-largest-prime-scale `1/log` cannot simply be promoted to a whole composite family after positive scale restoration.

The post-unblinding work sharpened the truncated selector to the exact full-state three-branch collapse below.

---

## 2. Certified M2 scales and starting conductor state

Throughout

\[
\frac47<\beta<\frac7{12},\qquad
Q=N^{1/2},\qquad
H=N^{\beta-1/2},\qquad
P=N^{\beta/2},
\]
so

\[
P^2=QH,\qquad J:=Q/H,\qquad JP^2=Q^2=N.
\tag{2.1}
\]

Route194/G448 gives the source-legal squarefree conductor decomposition

\[
q=rs,
\]
where `r` is the true primitive conductor and `s=q/r` is the inducing lift. On primitive numerator support the induced Gauss identity consumes the apparent lift Möbius sign, so the exact lift factor is

\[
\frac{\chi^*(s)}{\phi(s)},
\]
not `mu(s) chi*(s)/phi(s)`.

Route206 then hostile-certifies that for every requested logarithmic accuracy there is a fixed `B` for which the complete lift tail

\[
s>(\log N)^B
\]
is arbitrary-log negligible. The theorem-facing critical state family can therefore be taken as `s<=L^B`, `L=log N`, with a later arbitrary-log tail restoration.

G712 never reuses a Möbius sign after a positive norm erases it.

---

## 3. Independent common-frequency derivation for composite primitive conductors

Open the primitive character family exactly before positivity. For squarefree primitive conductor `r`, the exact primitive Gauss projector has a divisor variable `v|r`. Put

\[
d=r/v.
\]

After the legal h-Poisson transform the material dual frequency `k` satisfies

\[
\boxed{d\mid N-svkp_1p_2.}
\tag{3.1}
\]

Define the physical common frequency

\[
\boxed{j:=svk.}
\tag{3.2}
\]

Because `r=vd` and `q=rs`, the exact physical factorization is

\[
\boxed{q=sr=s(vd)=svd.}
\tag{3.3}
\]
No extra factor is introduced.

The Fourier localizer is exactly

\[
\frac{Hk}{d}=\frac{Hj}{q},
\tag{3.4}
\]
so every `(s,v)` state has the same physical top scale

\[
\boxed{j\asymp J=Q/H.}
\tag{3.5}
\]

Equation (3.1) becomes

\[
\boxed{d\mid N-jp_1p_2.}
\tag{3.6}
\]

On exact primitive/unit support, the Poisson congruence gives `(d,k)=1`; squarefreeness gives pairwise coprimality of `s,v,d`. Hence

\[
\boxed{(q,j)=(svd,svk)=sv.}
\tag{3.7}
\]

Put

\[
g:=(q,j),\qquad d=q/g.
\tag{3.8}
\]

Then for one conductor state

\[
\boxed{s\mid g,\qquad v=g/s,\qquad r=q/s=(g/s)d.}
\tag{3.9}
\]

Conversely, every divisor `s|g` gives the corresponding algebraic state `(s,v=g/s,r=q/s)` on the inherited unit support. Thus at fixed physical `(q,j)` the conductor-state divisor is exactly `s|g`.

This is the coordinate needed for the next reassembly.

---

## 4. Exact composite-conductor state selector

For one state the uncentered common-frequency coefficient is

\[
\frac{\mu(r)}{\phi(g)}
1_{d\mid N-jp_1p_2},
\qquad r=q/s.
\tag{4.1}
\]

Now sum **linearly before positivity** over the conductor states whose true primitive conductor `r=q/s` is composite. At fixed `(q,j)`, define

\[
\boxed{
A_{\rm comp}(q,j)
:=\frac1{\phi(g)}
\sum_{\substack{s\mid g\\q/s\ \mathrm{composite}}}
\mu(q/s).
}
\tag{4.2}
\]

Because `q` is squarefree,

\[
\mu(q/s)=\mu(q)\mu(s).
\tag{4.3}
\]

Also the top-frequency range has `j<q` by a fixed power, so `d=q/g>1`.

### Theorem 4.1 — full composite-state collapse

For squarefree `q`, `1<=j<q`, `g=(q,j)`, `d=q/g`,

\[
\boxed{
\sum_{\substack{s\mid g\\q/s\ \mathrm{composite}}}
\mu(q/s)
=
\begin{cases}
\mu(q),&g=1\text{ and }q\text{ composite},\\
1,&g>1\text{ and }d\text{ prime},\\
0,&g>1\text{ and }d\text{ composite}.
\end{cases}}
\tag{4.4}
\]

#### Proof

If `g=1`, only `s=1` occurs, so the result is `mu(q)` exactly when `q` is composite.

Assume `g>1`.

If `d` is composite, then for every `s|g`

\[
q/s=(g/s)d
\]
is composite. Hence

\[
\sum_{s\mid g}\mu(q/s)
=\mu(q)\sum_{s\mid g}\mu(s)=0.
\]

If `d` is prime, `q/s=(g/s)d` is composite for every `s|g` except `s=g`, when it equals the prime `d`. Therefore

\[
\sum_{\substack{s\mid g\\q/s\ \mathrm{composite}}}\mu(q/s)
=\mu(q)\sum_{\substack{s\mid g\\s\ne g}}\mu(s)
=-\mu(q)\mu(g).
\]
Since `q=gd`, `(g,d)=1`, and `mu(d)=-1`,

\[
-\mu(q)\mu(g)
=-\mu(g)^2\mu(d)=1.
\]
This proves (4.4). ∎

This is an exact algebraic theorem. No averaging over the fixed target and no analytic estimate is used.

---

## 5. Exact centered collapse

G696, read only after the blind freeze, independently derives the exact statewise principal centering. For one state,

\[
\frac{\mu(r)}{\phi(g)}1_{d\mid M}
=
\frac{\mu(r)}{\phi(q)}
+
\frac{\mu(r)}{\phi(q)}
\left(\phi(d)1_{d\mid M}-1\right),
\quad M=N-jp_1p_2.
\tag{5.1}
\]

The ordinary principal baseline is separately arbitrary-log negligible in G696 by a pre-positivity `mu(r)/phi(r)` Mertens argument. G712 does not need to re-prove that theorem in order to establish the new state collapse.

Applying (4.4) to the **centered** terms gives the stronger exact physical decomposition

\[
\boxed{
\begin{aligned}
\mathscr C_{\rm comp}(q,j;M)
={}&1_{g=1,\ q\,\mathrm{comp}}
\,\mu(q)
\left(1_{q\mid M}-\frac1{\phi(q)}\right)\\
&+1_{g>1,\ d=q/g\,\mathrm{prime}}
\frac1{\phi(g)}
\left(1_{d\mid M}-\frac1{\phi(d)}\right),
\end{aligned}}
\tag{5.2}
\]

for the full conductor-state reassembly.

Indeed in the prime-boundary case

\[
\frac1{\phi(q)}\left(\phi(d)1_{d\mid M}-1\right)
=
\frac1{\phi(g)}
\left(1_{d\mid M}-\frac1{\phi(d)}\right).
\tag{5.3}
\]

Equation (5.2) is the main new G712 structural lemma.

It says that after exact linear cross-conductor reassembly:

1. every `g>1` state whose reduced modulus `d=q/g` remains composite cancels identically;
2. the only composite-conductor contribution with `g>1` is a **prime reduced-modulus boundary**, with positive coefficient `1/phi(g)`;
3. the genuinely composite positive-density survivor is the **gcd-one physical core**
   \[
   \boxed{(q,j)=1,\quad q\sim Q\text{ squarefree composite},}
   \tag{5.4}
   \]
   carrying the physical Möbius sign `mu(q)`.

This sharpening is compatible with G696; it results from reassembling its distinct conductor states at fixed physical `(q,j)` before positivity.

---

## 6. Polylog lift truncation does not spoil the collapse

The literal theorem-facing family is truncated to `s<=Y=L^B`. At fixed `(q,j)` its exact selector is therefore

\[
\boxed{
\frac{\mu(q)}{\phi(g)}
\sum_{\substack{s\mid g\\s\le Y\\q/s\ \mathrm{composite}}}
\mu(s).
}
\tag{6.1}
\]

This truncated Möbius divisor sum must be retained literally; it may not be replaced by an arbitrary bounded coefficient or by its complete value state-by-state.

However Route206 gives arbitrary-log control of the complete physical lift tail `s>Y` after choosing `B=B(A)` sufficiently large. Restricting that positive tail estimate to the composite-conductor subfamily cannot enlarge it. Therefore, after physical normalization, one may extend (6.1) to all `s|g` at an arbitrary requested negative logarithmic cost and then apply the exact collapse (4.4).

Thus (5.2) is the correct **main structural packet modulo an arbitrary-log conductor-tail error**.

---

## 7. Descendant guardrail: numerator, target and h-coprimality layers

G712 does not identify conductor variables with the distinct Route249/G571 descent labels.

The hostile-certified descendant packet first performs exact target/numerator gcd descent and exact h-coprimality expansion. In its own notation one has schematically

\[
q=a m t c r_0,
\qquad
j=amk\asymp J,
\qquad
ar_0\mid N-jp_1p_2,
\tag{7.1}
\]
with the corrected exact gcd identity

\[
\boxed{(q/(tc),j)=am,}
\tag{7.2}
\]
not the earlier unqualified `(q/t,j)=am`.

The conductor/projector algebra of Sections 3--6 is applied **inside the reduced squarefree primitive-character modulus after this certified descent**, not by declaring the descendant `m` equal to either the conductor lift `s` or projector divisor `v` before the algebra says so.

Consequently a whole-family theorem must retain jointly:

- the target factor `a|N`;
- numerator descent `t`;
- exact h-coprimality divisor `c` and its Möbius sign;
- the small physical gcd/projector quotient in (7.2);
- the conductor-state selector (6.1) before the arbitrary-log tail extension;
- the surviving physical Möbius/root-number sign;
- the one-count common frequency;
- every exact unit/squarefree/localizer restriction.

The known restoration of these descendants is fixed-log/harmonic, but G712 does not claim that a clean-layer theorem automatically covers them without coefficient-uniformity.

This is the descendant-safe interface required by the task.

---

## 8. Absolute divisor switching is exactly critical

Consider first the gcd-one composite core (5.4), where the centered arithmetic piece is

\[
\boxed{
\mu(q)\left(1_{q\mid N-jp_1p_2}-\frac1{\phi(q)}\right),
\qquad q\asymp Q,\ (q,j)=1.
}
\tag{8.1}
\]

The principal part may be removed separately; the incidence itself remains.

For fixed `(j,p_1,p_2)`, absolute divisor switching gives only

\[
\#\{q\asymp Q:q\mid N-jp_1p_2\}
\le \tau(|N-jp_1p_2|)=N^{o(1)}.
\tag{8.2}
\]

The material common-frequency count and the two-prime product length satisfy exactly

\[
\boxed{J\,P^2=(Q/H)(QH)=Q^2=N.}
\tag{8.3}
\]

With literal prime supports, the two prime densities contribute their natural `L^{-2}`. Hence positive divisor switching reaches only

\[
Q^2L^{-2}N^{o(1)}
\tag{8.4}
\]

before the inherited macroscopic Route125 positive logarithm. Restoring that logarithm gives the physical boundary

\[
\boxed{N/L\times N^{o(1)},}
\tag{8.5}
\]
not `o(N/L)`.

This is the sharp G712 absolute-switching no-go. It is a no-go for the **positive architecture**, not a lower bound for the signed centered sum.

---

## 9. Largest-prime-factor / Titchmarsh positive switching also spends its logarithm

One may try to exploit that every squarefree composite modulus has a largest prime factor. Write uniquely

\[
q=v\ell,
\qquad \ell=P^+(q).
\tag{9.1}
\]

On a fixed-power dyadic block `ell~R=N^theta`, direct counting gives roughly

\[
\#v\asymp Q/R,
\qquad
\#\{\ell\sim R\text{ prime}\}\asymp R/\log R,
\]
so the fixed block has the expected one-prime density

\[
\asymp Q/\log R\asymp Q/L.
\tag{9.2}
\]

But the unrestricted fixed-power largest-prime range contains `asymp L` ordinary dyadic `R`-blocks. If those blocks are restored by triangle/absolute values, the single `L^{-1}` density is consumed:

\[
L\cdot(Q/L)\asymp Q.
\tag{9.3}
\]

The sector with subpower largest prime requires separate smooth-number bookkeeping and does not create a universal free `L^{-1}` either.

Therefore:

\[
\boxed{\text{"factor off the largest prime and use its density" is not a whole-family log saving after absolute scale restoration.}}
\tag{9.4}
\]

A useful successor must keep cancellation **across the largest-prime/cofactor scales**, or exploit the surviving `mu(v)mu(ell)=mu(q)` jointly before positivity.

This is the precise Titchmarsh-type no-go requested by the task.

---

## 10. Current Titchmarsh theorem interface: why the obvious attachment is not literal

G712 directly inspected the cached primary TeX of Assing--Blomer--Li, *Uniform Titchmarsh divisor problems* (Adv. Math. 393 (2021), 108076).

The source confirms two relevant facts:

1. their machinery genuinely handles shifts comparable with the main variable, so the fixed adversarial Goldbach target is not rejected merely for being large;
2. in the critical Type-II dispersion packet the large progression/modulus variables `q_1,q_2` carry smooth `gamma(q)` weights, while the theorem's arbitrary coefficient slot belongs to different variables. In the Kloosterman stage `q_1,q_2` themselves become the moving modulus variables.

Thus inserting the G712 physical Möbius coefficient on the moving composite modulus is not a literal specialization of the published theorem. This reproduces the older Route021 interface mismatch in the present M2 coordinate.

No withdrawn/corrected theorem is used positively.

---

## 11. Sharp remaining centered theorem

After exact conductor-state reassembly and arbitrary-log removal of the lift tail, define the clean gcd-one composite core schematically by

\[
\boxed{
\begin{aligned}
\mathcal C_0(N):={}&
\sum_{\substack{q\asymp Q\\q\ sf\ composite}}
\mu(q)
\sum_{\substack{j\asymp J\\(q,j)=1}}
\sum_{p_1,p_2\asymp P}
A_{q,j,p_1,p_2}\\
&\times
\left(
1_{q\mid N-jp_1p_2}-\frac1{\phi(q)}
\right),
\end{aligned}}
\tag{11.1}
\]

where `A` ranges only over the inherited legal smooth/tensor/localizer class and the exact descendant masks are retained rather than hidden in arbitrary signs.

The prime reduced-modulus boundary is

\[
\boxed{
\begin{aligned}
\mathcal C_{\rm pb}(N):={}&
\sum_{q,j:\ g=(q,j)>1\atop d=q/g\ \mathrm{prime}}
\frac1{\phi(g)}
\sum_{p_1,p_2\asymp P}A'_{q,j,p_1,p_2}\\
&\times
\left(
1_{d\mid N-jp_1p_2}-\frac1{\phi(d)}
\right).
\end{aligned}}
\tag{11.2}
\]

A sufficient successor theorem, in the G696/G679 counting normalization after all fixed restoration logs are explicitly charged, is: for some fixed `delta>0`, uniformly for fixed adversarial even `N`, compact strict M2 beta strips and the full descendant/localizer class,

\[
\boxed{
\mathcal C_0(N)+\mathcal C_{\rm pb}(N)
\ll Q^2L^{-2-\delta}.
}
\tag{11.3}
\]

A clean one-full-log version is

\[
\boxed{
\mathcal C_0(N)+\mathcal C_{\rm pb}(N)
\ll Q^2L^{-3}.
}
\tag{11.4}
\]

After the macroscopic Route125 `+1` logarithm this gives `o(N/L)`. An arbitrary-log theorem is stronger and automatically pays every fixed descendant restoration.

The essential point is that the theorem must see the **centered signed composite family jointly**. A theorem uniform over arbitrary modulus signs after replacing `mu(q)` by `|mu(q)|`, or a theorem obtained by summing largest-prime dyads positively, has already discarded the only structure capable of crossing the critical wall.

No audited current theorem proves (11.3) or (11.4).

---

## 12. Post-unblinding comparison with G696

G696 RESULT SHA-256 read after the blind freeze:

```text
A5D822B476709932CDCC3124F8B50B38BED3B67ED347F8C34589A9C82D3FC814
```

### Exact agreement

G712 independently agrees with G696 on:

- squarefree conductor decomposition `q=rs` with no surviving lift `mu(s)`;
- h-Poisson before positivity;
- common physical frequency obtained by multiplying the lift and projector divisor into `k`;
- `j~Q/H`;
- reduced incidence `q/(q,j)|N-jp_1p_2` on the clean layer;
- exact local principal centering;
- the fact that the ordinary principal baseline is not the true wall;
- the need for one additional fixed negative logarithm on the centered composite packet.

### G712 strengthening

G696 keeps the primitive-conductor state `r=q/s` explicit, as it must for its statewise derivation. G712 then asks what happens if the **composite primitive-conductor states at one physical `(q,j)` are reassembled linearly**.

The answer is Theorem 4.1 / equation (5.2): all `g>1` composite reduced-modulus interiors cancel exactly. The residual state space is only the gcd-one squarefree-composite core plus the prime reduced-modulus boundary, modulo the already-certified lift tail.

This is a strict structural sharpening, not a contradiction of G696.

---

## 13. Exact finite diagnostics

`outputs/G712/checker.py` verifies the divisor/Möbius/common-frequency identities on finite squarefree examples. The preserved run reports

```text
G712 EXACT DIAGNOSTICS PASS
composite-selector states checked = 76229
state/common-frequency identities checked = 36582
selector: g=1 composite q -> mu(q); g>1,d prime -> +1; g>1,d composite -> 0
finite checks are diagnostic only
```

These computations are only sign/state diagnostics. The infinite identities are proved algebraically above and the analytic estimate (11.3) remains open.

---

## 14. Claim classification

| Claim | G712 status |
|---|---|
| strict blind fence before provisional freeze | **PASS** |
| frozen blind provisional | **PASS / read-only SHA recorded** |
| exact conductor lift has no surviving `mu(s)` | **hostile-certified input** |
| lift tail `s>L^B` arbitrary-log negligible | **hostile-certified input** |
| common frequency `j=svk` on clean conductor/projector state | **proved independently** |
| `j~Q/H` and `d|N-jp1p2` | **proved independently** |
| `(q,j)=sv` | **proved independently** |
| conductor states at fixed `(q,j)` are indexed by `s|g` | **proved independently** |
| full composite-state selector (4.4) | **new proved_lemma + finite diagnostic** |
| all `g>1`, composite reduced-modulus interiors cancel | **new proved_lemma** |
| gcd-one squarefree-composite physical core survives | **new proved_lemma** |
| prime reduced-modulus boundary survives with positive `1/phi(g)` coefficient | **new proved_lemma** |
| truncated state selector may be replaced pointwise by full selector without tail control | **NO** |
| full selector usable modulo Route206 arbitrary-log tail | **YES** |
| descendants may be silently identified with `s,v` | **NO; forbidden guardrail** |
| absolute divisor switching gains an extra log | **NO; critical by `JP^2=Q^2`** |
| largest-prime factor density gives a whole-family free log after triangle over scales | **NO; log is spent by scale restoration** |
| ABL published Type-II theorem literally accepts physical `mu(q)` on moving modulus | **NO / source-interface mismatch** |
| centered one-extra-log theorem (11.3) | **OPEN** |
| whole M2 deleted | **NO / OPEN** |
| binary Goldbach | **OPEN** |

---

## 15. Provenance

Controlling project inputs read before blind freeze include:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`;
- `tasks/G712.md`, SHA-256 `4581A70E04E30AD8FEC869D52C32CEEAD67DC2CB5846A076931BC7347D3A9B4A`;
- Route194 `E7565D430C0B32FFCAEC57A0212BA554D604C8E875AC080107AF9B6567B54A58`;
- Route201 `D7FF913E9E1E32B2463BE5E775F2EACF7EF09C2A0FD093892D054579A579F404`;
- Route204 `72F6814C81327637C814EF99CD08C1E275A396E436037A1259D184A896F31F0F`;
- Route206 `3C015CC956E009B8CB7852CC600FF182B1CF0B99812C08384E75121709F40FC1`;
- Route237 `AC150CD19145B040D05A7B84B2D8E4CC2771E58E88489815327DCC62D9FA4488`;
- Route243 `810E612796E112C59D042662E88A7F4E759B0786876514D43923FC55213A659B`;
- Route249 `11564B68AA26E732550CB61DA477218D66D9DA610653BE02F657848AFC59E099`;
- G448 `339B6DB84BCFA3E115449BE68B82DEA7755DF177019DE0573C0016B218339D0C`;
- G450 `84A0760370FDABE80361F65775894B81FE0A09B94597C1F298C842CAFEA6E548`;
- G517 `7BD1DEFF406D08178A7C05E2CA2E05E0E2C15A023B3A2AA07BC14636200DC331`;
- G547 `864D35DD79065709D3A0389358B21FAE251F497873930AB4AC8C2A3521120F10`;
- G566 `96A92668E57437ADA21224912E88EB0881F137922185A5B3412A485E15029129`;
- G571 `B559886FCB9B9B5B479F0961633E08CA2E9B5AB56BDC440225FB666B1AD69624`;
- G580 `4761E3D790ED46A29BF830DAA9E9836C3939D384458E86516A39FE7B5B940505`.

Post-freeze comparison:

- G696 RESULT `A5D822B476709932CDCC3124F8B50B38BED3B67ED347F8C34589A9C82D3FC814`.

Primary source directly inspected for the negative theorem-interface comparison:

- Edgar Assing, Valentin Blomer, Junxian Li, *Uniform Titchmarsh divisor problems*, Adv. Math. 393 (2021), 108076; cached task-neighbor source `outputs/G580/sources/abl/abl_2005.13915.tex`.

The new positive claims in G712 — common-frequency algebra and composite-state selector collapse — are proved directly and do not depend on an external analytic theorem. G696's principal-baseline deletion is used only as a post-blind certified comparison/available component, not as proof of the new selector lemma.

No Lean/lake command was run. No push was performed. All G712 writes are under `outputs/G712/`.

---

## Parent-facing reusable statement

> **G712 composite-conductor cross-state collapse.** On the squarefree near-primitive M2 clean conductor packet, write `q=rs`, let `v|r` be the primitive-projector divisor, put `d=r/v`, and perform h-Poisson before positivity. With `j=svk`, one has `j~Q/H`, `d|N-jp1p2`, and exactly `(q,j)=sv`. Therefore at fixed physical `(q,j)`, with `g=(q,j)` and `d=q/g`, conductor states are indexed by `s|g`, with primitive conductor `q/s`. Reassembling all states whose primitive conductor is composite gives the exact selector
> \[
> \sum_{s|g,\ q/s\,comp}\mu(q/s)
> =\mu(q)1_{g=1,q\,comp}+1_{g>1,d\,prime}.
> \]
> Hence, after exact principal centering, all `g>1` states with composite reduced modulus cancel linearly. Modulo the hostile-certified arbitrary-log lift tail, the composite-conductor packet is exactly a gcd-one squarefree-composite physical centered core plus a prime reduced-modulus boundary. Absolute divisor switching remains critical because `JP^2=Q^2=N`; factoring the gcd-one composite modulus by its largest prime yields a `1/log` only on each fixed prime scale and spends that logarithm when the `asymp log N` positive scales are restored. The remaining theorem must therefore gain an extra fixed logarithm in the centered signed family while retaining the physical Möbius sign and all Route249/G571 descendant masks. No current audited theorem supplies this, so M2 and Goldbach remain open.
