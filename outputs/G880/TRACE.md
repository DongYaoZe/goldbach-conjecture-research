# G880 TRACE

Date: 2026-09-01  
Durable logical session: `s_5336e0516a904adb853db55a`

## Assignment

Task: `tasks/G880.md` — control the surviving matched exceptional residue left by G784/G835 at one fixed adversarial even target `N`.

Hard rules observed:

- fixed adversarial `N`; no target averaging;
- preserve physical Möbius/kappa/root-number/one-count chronology;
- no reuse of a sign after positivity;
- G824/G830 chronology gate observed;
- no Lean/lake;
- no push;
- writes restricted to `outputs/G880`.

## Dependency gate

Read directly:

- `00_RESEARCH_PROTOCOL.md`, SHA-256 `67fac6d6ac80dd8ba8158a0b240474d182701bcbe4b7fbc4e40ee5d4687e7ad3`;
- `tasks/G880.md`, SHA-256 `ede8c2cce48bc3258c5541b8171e26e7735dc5f3eccc20b8bb656177f8cbfb5e`;
- frozen G784 RESULT, SHA-256 `47fb100e9492a5f1c9d1354a4916a3477d1771fda474fb5d744a42ab1aff8b4e`;
- frozen G835 RESULT, SHA-256 `61af066b479849ed8c22f69e3b55557900a7d6b2c9916193629f3dbd78f3aa8a`.

At the first gate, G824 had become frozen/hash-valid but is an M2 packet and was not used. G830 still had no `RESULT.sha256`; it was not used positively. G879 had no output at the first gate. During the later continuation G879 had frozen, but G880 did not retroactively depend on it. G830 still had no frozen sidecar at the final provenance check.

Additional frozen structural inputs inspected:

- G539 `17b43ed63e971b035700aa5b0b53adf3e81b5bb7b9e4230319f242cfc473ac6d`;
- G552 `405ea4596ce9363829ee95174c141d8b79cbe2bca9d0fd152a8154d0553a5194`;
- G595 `bdbcca9064dca723e191b39efb13fd87ea03e93ec53d4ed8dbcc9146a3525e06`;
- G609 `40232c092a174b94fc018a3848b92b1442fe3d556eb77235149d40474d817364`;
- G693 `7712f08df2e6529fd14aa52474a61fc610868db8fab99393171117d0c36a1b68`;
- G716 `c6f9858cd531adfe7c9a28bb8800ca581e83f5e3ce00a88f0dbcfef98e265371`;
- G732 `21ab2b62a68b8891e43f697c8119d390af3631e4f0f7952ece7aabcc64d34258`;
- hostile Route288 `cbaca321fa4f357f70b7760badd6e92d9220435c775ac978ef9b03caf30cda89`.

## Exact surviving object

G732's corrected triple-residue formula was re-read directly. The important pieces are:

- matched coherence `r_h^*=q_*/(q_*,c_h) in {1,2}`;
- `g_h=h t_h`, `t_h=(B,C/h)`, `a_h=B/t_h`, `c_h=C/(h t_h)`;
- physical sign `mu(hv)mu(g_h)=mu(v)mu(t_h)`;
- target-coprime third residue `G_C(beta_*)/L'(beta_*,chi_*)`;
- surviving numerator `L'(beta_*-2 i tau,chi_*)`;
- literal endpoint/localizer/one-count kernel retained.

G784 proves the third contour on its actual-conductor/length corridor. G835 promotes its remainder estimate to the full matched family with only fixed-polylog restoration. The residue itself was still open.

## Failed/closed cancellation ideas rechecked

1. **Target sharing alone.** Route288 gives a nonzero coherent `E/L` direction; G732 has `G_C(beta_*)>0`. No algebraic pole zero.
2. **A free `mu(h)` sign.** None exists after `mu(hv)mu(g_h)=mu(v)mu(t_h)`.
3. **Natural h/t_h complement.** G693 proves the complete arithmetic transfer is sign-preserving.
4. **Free g_h^{-i tau} oscillation.** G693 already shows it collapses with affine density; the new derivation below identifies exactly where it goes.
5. **Conductor averaging.** At fixed `N`, Landau--Page synchronization leaves at most one primitive real exceptional conductor. No honest exceptional-conductor ensemble remains.
6. **Bounded reciprocal derivative.** `1/L'(beta_*) << 1` prevents blow-up but is not cancellation.

## New derivative-to-k reconstruction

The key observation was to avoid taking absolute values of the shifted numerator.

For the primitive matched projector,

`-L'(s-i tau,chi_*)/L(s+i tau,chi_*)`

is the exact Dirichlet-series transform of the physical ratio projector. When the denominator pole is taken at `s+i tau=beta_*`, the residue has numerator `-L'(beta_*-2 i tau,chi_*)/L'(beta_*,chi_*)`.

Because `chi_*` is nonprincipal,

`L'(beta_*-2 i tau,chi_*) = -sum_k chi_*(k) log(k) k^{-beta_*+2 i tau}`

converges conditionally and locally uniformly; this was justified by bounded periodic character sums and summation by parts, not by absolute Euler-product convergence.

For the affine residual

`M_h(v,x)=c_h-a_h v x`, `g_h=h t_h`,

one has exactly

`g_h M_h = C-B h v x`.

Combining the explicit tau phases in the triple residue gives

`k^(2 i tau) g_h^(-i tau) M_h^(-i tau)
 = exp(i tau log(k^2/(g_h M_h)))`.

Define the inverse-normalized actual Fourier profile

`F(z)=int W_tau exp(i tau z) d tau/(2 pi)`.

Then the tau integral returns

`F(log(k^2/(g_h M_h)))`.

Since the original physical factor satisfies `k E_phys=g_h M_h`, the returned coordinate is exactly

`log(k^2/(g_h M_h))=log(k/E_phys)`.

This is the main G880 repair: the shifted derivative is not just a scalar; it is the Fourier image of the live signed physical `k` variable.

## Character-sum estimate proved internally

Rather than importing Pólya--Vinogradov, G880 proved it from finite Fourier analysis for a primitive character modulo `q`:

- primitive Gauss sums at nonunit additive frequencies vanish;
- Parseval gives `|tau(chi)|=sqrt(q)`;
- additive Fourier inversion plus the geometric-series bound gives
  `max_I |sum_{n in I} chi(n)| <= 2 sqrt(q)(1+log q)`;
- Abel summation gives the weighted version
  `|sum chi(n)A(n)| <= 2 sqrt(q)(1+log q)(||A||_inf + int |A'|)`.

No external theorem is used in this new cancellation step.

## Application to the physical k cell

For one dyadic `k~K` cell set

`A(k)=log(k) k^{-beta_*} F(log(k^2/m))`.

G609's fixed-polylog normalized ratio seminorms imply

`||A||_inf + int |A'| << K^{-beta_*}(1+log K)L^{C_F}`.

Hence

`sum_{k~K} chi_*(k) log(k) k^{-beta_*}F(...)`

is bounded by

`sqrt(q_*)(1+log q_*) K^{-beta_*}(1+log K)L^{C_F}`.

Compared with the same smooth absolute envelope, this supplies the factor

`min(1, sqrt(q_*)(1+log q_*)/K)`.

After the fixed-log G835 restoration, every requested final `A` is obtained on

`K >= sqrt(q_*)(1+log q_*) L^{B_A}`

for a sufficiently large fixed `B_A` absorbing the maintained physical/tensor/restoration budget.

Thus the extracted matched residue itself is `O_A(XY L^{-A})` on the long-k part of the G835 corridor. Combining with the already arbitrary-log G835 contour remainder deletes the complete matched contribution there.

## Surviving residue

The surviving corridor residue is the same reconstructed formula restricted to

`K < K_A(q_*) = sqrt(q_*)(1+log q_*) L^{B_A}`.

It has the schematic exact form

`sum_{k<K_A} chi_*(k) log(k) k^{-beta_*} A_{N,chi_*,A}(k)`

with all `h`, `mu(t_h)`, parity/coherence, local factors, affine endpoints and physical localizers retained inside the coefficient.

On the maximum G784/G835 corridor `log q_*=O_A((loglog N)^4)`, so `log K_A=O_A((loglog N)^4)` and the surviving `k` range is subpower in `N`.

The one-dimensional character argument cannot uniformly delete a singleton/few-state `k` cell: an interval of length one can have character sum of modulus one. G552 also explicitly warns that H4 does not force `K` above the long-character-sum threshold. Any successor must exploit new correlation between this short `k` and the full target-sharing coefficient, not merely bound the shifted derivative.

## Diagnostic computation

Created `checker.py`, SHA-256 `9dfb4367ccd595c794e3b9440a60c71563c1c8bbad3dcbc86840a0033c1f6cd6`.

It checks:

- the complex phase identity;
- the literal `log(k/E)` ratio identity;
- the `d tau/(2 pi)` Fourier normalization on a Gaussian;
- finite interval sums for quadratic characters at small prime moduli against the loose PV envelope.

Observed:

```text
G880 checker PASS
max phase identity error: 7.850e-16
max physical ratio identity error: 0.000e+00
max Gaussian inverse error: 6.029e-14
max finite PV/bound ratio: 0.171383
Finite checks are diagnostic only; RESULT.md contains the exact proofs.
```

Finite computation is diagnostic only.

## Final classification before freeze

- derivative-to-physical-k inversion: PROVED;
- long-k matched residue deletion on G835 corridor: PROVED COMPONENT THEOREM;
- surviving short-k residue: OPEN;
- short-v/high-conductor exceptional walls outside G835 corridor: OPEN;
- H4: OPEN;
- binary Goldbach: OPEN.

No target averaging. No Lean/lake. No push.

## Freeze / acceptance checks

Final RESULT.md SHA-256:

`4457b530d2100cf819a05977a25ee4788c8ec63bafa3cd876517f150b30513cf`

`RESULT.sha256` written with the same digest. `RESULT.md` set read-only.

Static review before freeze: `git diff --check -- outputs/G880` clean; no TODO/FIXME/TBD markers. Checker passed. Final secret/scope/hash checks follow in the durable completion gate.
