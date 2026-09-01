# G743 TRACE

Date: 2026-09-01
Durable child: `goldbach-g743-260831`
Logical session: `s_7960e87eecee6270a43d6a28`

## Task and protocol

- Task packet: `tasks/G743.md`, SHA-256 `E8D1F7E7EF9A959DFADDC2952520F962395EEF191C8C6E16169E530DACA19DBD`.
- Protocol: `00_RESEARCH_PROTOCOL.md`, SHA-256 `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`.
- No STRICT BLIND restriction.
- Fixed adversarial even `N` throughout.
- Only writes under `outputs/G743`.
- No Lean/lake. No push.

## Durable session setup

Started fresh Goal-mode logical session `s_7960e87eecee6270a43d6a28` labeled `Goldbach G743 exploration`.

An initial bind guess used `goldbach-g743-260901`; LWS returned `unknown child dispatch`. Registry/dispatch inspection then identified the exact persisted child as `goldbach-g743-260831`, which bound successfully to the fresh logical session. The failed date guess caused no child mutation and is preserved here for provenance.

## Sources read

Project/frozen inputs:

- Route305 `4693EA31B7AFC84BC9D223139B4E6FB984A00C969221BD011067C44A30454B42`.
- Route319 `1D292D84EFE357DDAA6F7C65AFA79B6887C26B9E17F2E7256FF02B160436629F`.
- Route344 `21FCD83F9A03B0F0BCED2EE8BB893504014FEB43A276EDA10521C2AC6E997941`.
- Route366 `DE60B9F415C5B500D6523FCC2D2C3E61EDD58FD0C2392E1AD8FEAB0D00A47A8B`.
- G616 RESULT `CE2E96C314AEB988FA6E7C3E33DD68741BFF8B1BF165FA6BFC8940DB3714F78A`.
- G633 RESULT `5664463E0CFD3CFB3974DED90FA65C85B8E71FC92897AC4F6273F17BECE745FF`.
- G649 RESULT `01AC68604D66A586A18C5D0D99F553868E6923794412924848A25B0625B22493`.
- G665 RESULT `59E8E40138B90C1B9A774B758C19A41DAFEDBE6D0CA2FDA1B02A86BC6B37FB34`.
- G680 RESULT `6D0344836F9804EE795E68D6E0A5B0EB2838B7719C4C67DB9F109D13FEE58721`.
- G684 RESULT `C4A669E680C4F5C2A0C391A7ADFE65B69A70259A4F7D2805D2925D3F85A3050A`.
- G713 RESULT `721B65E86D28C971678A49FA76334901E983C80BB377E1E4EAB6EBC745E36098`.
- G717 RESULT `7455F96AD4031EB6BC51883C4ECE70B828A16895A93219A585969C245D489063`.

Primary sources read directly for positive facts:

- Drappeau general-cusp source `outputs/G56/drappeau_src/divtm-siegel.tex`, SHA-256 `871F1F293D2A72D940E8660804FF000B2A64DE87D0098BA2AAFCB5ECCF69B763`.
  - checked generalized-cusp normalization;
  - checked Kuznetsov geometric factor `1/c` and Bessel argument;
  - checked spectral `sqrt(mn) rho(m)rho(n)` normalization;
  - checked regular large-sieve cusp factor `mu(a)` for a later-analytic guardrail only.
- Assing--Blomer--Li/DFI source `outputs/G616/sources/assing_blomer_li_2005.13915.tex`, SHA-256 `D2CB54B4C7013A52E715E34109A476B578A5FA22143BF10FD2DAD2E2805636BE`.
  - checked DFI delta lemma with `q << T^(1/2)`, `1/q`, and primitive residue sum.

No withdrawn/corrected theorem was used positively.

## Mathematical work log

### 1. Re-established the repaired Route344 packet

For one side on a fixed valuation cell:

`v=q/(q,sc)`, `c=h c0`, `S=sh`, `(c0,v)=1`.

The residual additive phase is the coherent character packet

`e_v(alpha c0)=sum_chi A_v(chi;alpha) bar{chi}(c0)`

with `sum |A_v|^2=1`.

For primitive conductor `d_chi|v`:

- `L_chi=S d_chi`;
- `g_chi=(S,d_chi)`;
- `w_chi=d_chi/g_chi`;
- generalized modulus `S sqrt(w_chi)c0`;
- Fourier index `w_chi k`;
- exact source geometric prefactor `sqrt(w_chi)`.

The Bessel scale is exactly unchanged:

`sqrt(m w k)/(S sqrt(w)c0)=sqrt(mk)/(Sc0)`.

### 2. Imported the exact G717 packet-mass obstruction

G717 proved:

- width-weighted character mass `M(v,S) ~ v/(S,v)`;
- if character and cusp labels are positively separated, joint coefficient-square mass `J(v,S)=v^(1+o(1))`.

Thus on `p^e||q`, with `M=v_p(S)` and residual exponent `r=(e-M)_+`, one side can apparently cost `p^(r+o(1))`; two sides can apparently cost `p^(r_++r_-+o(1))`.

### 3. First exploratory normalization ledger and correction

An intermediate exploratory calculation tried to combine the above packet mass with Drappeau's fixed-cusp large-sieve term `q0^(1/2) mu(a) N` and wrote a provisional exponent budget `B_p<=3e`. Finite tests supported the algebraic inequality, but hostile review showed that this mixes two logically different stages:

- exact Kuznetsov reparametrization/raw normalization;
- a later positive fixed-cusp large-sieve estimate after packet separation.

The latter is not an intrinsic raw normalization factor. That stronger intermediate claim was therefore discarded before final RESULT freeze.

The final RESULT explicitly records this correction and does **not** use `B_p<=3e`.

### 4. New common-DFI-r compensation lemma

The plus and minus repaired Gauss packets contain the same DFI residue `r mod q`. Their product gives one product character `psi` in the common `r`-sum

`R_q(d;psi)=q^(-1) sum_{r mod q}^* bar{psi}(r)e_q(-rd)`.

For `q=p^e` and primitive conductor `p^t`, `t>0`:

- the lift-variable geometric progression forces `p^(e-t)|d`;
- primitive Gauss orthogonality kills `p^(e-t+1)|d`;
- hence nonzero iff `v_p(d)=e-t`;
- on that layer, `|R|^2=p^(-t)`.

The physical `d`-layer has density `p^(-(e-t)+o(1))`, giving a uniform `p^(-e+o(1))` energy factor independent of `t`.

For principal product character, normalized Ramanujan sums give the same `O(p^-e)` average after the `d` layers are counted.

CRT makes the statement multiplicative for arbitrary `q`.

### 5. DFI-q valuation density

On a dyadic `q~Q` block,

`#{q~Q : v_p(q)=e} << Q/p^e`.

The DFI `1/q` and smooth delta weights are uniform at fixed dyadic `Q`, so the coefficient-blind positive q-norm gains `p^(-e+o(1))` on this valuation cell.

### 6. Exact p-adic compensation

Combining the two-side packet mass with common-r/physical-d and q-cell density gives

`p^(r_++r_- - 2e + o(1))`

which equals exactly

`p^(-min(e,M_+) - min(e,M_-) + o(1)) <= 1`.

Equality occurs iff `M_+=M_-=0`.

Thus genuine overlap never creates a new raw power loss. It gives a local credit; the global credit is a fixed `P`-power only when the product over overlapping primes is polynomial in `P`.

### 7. Global repaired ledger

Define

`D_cell=prod_{p^e||q} p^(min(e,M_{+,p})+min(e,M_{-,p}))`.

Then the exact repaired pair interface has cellwise coefficient-blind envelope

`E_raw,cell << P^(6+o(1))/D_cell`.

With `theta_cell=log_P D_cell`, the further covariance gain needed to reach `P^(11/2-2delta)` is at most

`P^(max(0,1/2+2delta-theta_cell)+o(1))`.

Worst case `theta_cell=0` recovers the old deficit `P^(1/2+2delta)`.

### 8. Boundary preserved

Drappeau's fixed-cusp large-sieve term becomes `K sqrt(d_chi)/S` after width cancellation. This is retained as a later theorem cost if one positively separates packets. G743 does not claim that separate one-spectrum large sieves are power-neutral. The remaining theorem is still a moving repaired pair/Schur-product covariance preserving common `q,r,d,k`.

## Diagnostics

Final `CHECKER.py` SHA-256 before RESULT freeze:

`197C36DEB3A23152C8FD22B8B1B33C7F734146FC57187706FB04A5BD1BC27061`

Final checker output:

```text
G743 CHECKER PASS
odd common-r Gauss cases= 116508
2-adic common-r Gauss cases= 682
max complex-roundoff= 2.768618667658984e-15
normalization ledger cases= 23416
equality cells are exactly M_+=M_-=0; count= 24
```

The checker verifies the exact Gauss/Ramanujan selector, 2-adic cases, p-adic exponent identity, Bessel invariance, and dyadic q-cell counting. It is diagnostic only.

## Final classification before freeze

- Full repaired exact normalization wall: **CLOSED / positive component result**.
- Worst raw physical/repaired exponent: `P^(6+o(1))`.
- Target: `P^(11/2-2delta+o(1))`.
- Worst remaining deficit: `P^(1/2+2delta)`.
- Separate fixed-cusp large-sieve architecture: **not certified**.
- Moving repaired pair/Schur-product covariance: **OPEN**.
- I30: **OPEN**.
- Goldbach: **OPEN**.

## Completion actions pending at time of this trace write

1. rerun final checker;
2. freeze `RESULT.md` read-only;
3. write `RESULT.sha256`;
4. secret scan;
5. scope and `git diff --check` validation;
6. verify no child spawn remains;
7. durable-complete `goldbach-g743-260831`;
8. finish Goal plan/session.

## Durable completion

Final child-spawn status before completion: `[]`.

Durable completion published successfully:

```json
{
  "child_task_id": "goldbach-g743-260831",
  "durable_task_status": "completed",
  "completion_ref": "sha256:95F387EB57FF53649B373FD32AFA3D68874A08B8063A6DFF0C2BAE28D9D7A64A",
  "generation": 0,
  "protocol_revision": 1,
  "legacy_task_state": "COMPLETED"
}
```

No Lean/lake. No push. RESULT remained frozen and unchanged after completion.
