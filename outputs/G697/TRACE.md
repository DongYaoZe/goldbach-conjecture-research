# G697 TRACE

Date: 2026-08-31
Durable child: `goldbach-g697-260831`
Logical session: `s_fa6c47c89af6180af115b205`

## 1. Session / protocol

- Started a NEW Local Shell MCP durable logical session in Goal mode for G697.
- Read `tasks/G697.md` and bound the durable child with
  `python -m lws child-bind-session goldbach-g697-260831 --session-id s_fa6c47c89af6180af115b205`.
- Bound output confirmed: `goldbach-g697-260831 session=s_fa6c47c89af6180af115b205`.
- Followed task constraints: fixed adversarial target; no target averaging; no reuse of spent physical signs; no Lean/lake; no push; writes only under `outputs/G697`.

Task objective: direct two-moving-spectrum Hadamard/product-family large-sieve attack for the hostile-certified I30 core. Whole-route closure forbidden unless actually proved.

## 2. Project sources read

Hashes:

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
2710240D42CC496CD515A07F8DD6F3BFEFD693CDBAE5AF013BD5CF1CF54BF241  tasks/G697.md
4693EA31B7AFC84BC9D223139B4E6FB984A00C969221BD011067C44A30454B42  synthesis/PARENT_ROUTE_305_hostile_certified_I30_split_two_spectrum_interface.md
1D292D84EFE357DDAA6F7C65AFA79B6887C26B9E17F2E7256FF02B160436629F  synthesis/PARENT_ROUTE_319_hostile_certified_I30_moving_level_Hadamard_interface.md
53CA00426978BF581138244DBC822264A7C14C66F448CD8F345B9BD586779B3F  synthesis/PARENT_ROUTE_339_candidate_I30_padic_product_spectrum_interface.md
01AC68604D66A586A18C5D0D99F553868E6923794412924848A25B0625B22493  outputs/G649/RESULT.md
59E8E40138B90C1B9A774B758C19A41DAFEDBE6D0CA2FDA1B02A86BC6B37FB34  outputs/G665/RESULT.md
6D0344836F9804EE795E68D6E0A5B0EB2838B7719C4C67DB9F109D13FEE58721  outputs/G680/RESULT.md
```

Inherited hostile-certified ledger retained:

- raw positive energy `P^(6+o(1))`;
- sufficient target `P^(11/2-2delta+o(1))`;
- same-`b` energy diagonal `P^(5+o(1))`;
- required off-diagonal covariance gain `P^(1/2+2delta)`;
- both balanced arrays and common `q,r,d,k` must survive.

## 3. Primary-source audits

### Drappeau general cusps

Read `outputs/G56/drappeau_src/divtm-siegel.tex`, SHA-256
`871F1F293D2A72D940E8660804FF000B2A64DE87D0098BA2AAFCB5ECCF69B763`.

Directly checked:

- general cusp representatives `u/w` for `Gamma_0(q)`;
- scaling matrix with `sqrt([q,w^2])`;
- singular cusp condition: character conductor divides `q/(w,q/w)`;
- Fourier coefficients at general singular cusps;
- Kuznetsov spectral side;
- one-spectrum large sieve at a general cusp.

Applied to Route339 `q=L=Sv`, cusp denominator `S`:

`[L,S^2]=S^2*v/(S,v)=S^2 w`, so the scaling factor is `S sqrt(w)`.
Also `L/(S,L/S)=Sv/(S,v)=Sw`, so a character of conductor dividing `v` is source-legal.

Conclusion: G680's `L=Sv`, `w=v/(S,v)` width/dilation is source-compatible. This supplies no power saving.

### Assing--Blomer--Li

Read `literature/assing_blomer_li_2005.13915.tex`, SHA-256
`5805686CB7BF581FF50DC8BA02893F41D91DE3876DF944AA01827421C3B53A7F`.

Used as the coprime factorable-modulus / moving-cusp benchmark. It confirms special coprime cusp-to-usual-Kloosterman reductions and one-spectrum geometry, but does not contain the required two-moving product-family covariance theorem.

### Pascadi--Thorner, arXiv:2508.14888

Downloaded the current arXiv source into `outputs/G697/sources`.

```text
056DDE7CD691379B0ABA31266E71FA5DF2CE746EECFDAEDCA6491697EFEC065F  pt_2508.14888.tar.gz
4998504F027DF388CB17E132CAEAEE0B86D6F5B534306EDD7B2F23FA1F35BAEB  V4_PascadiThorner_LargeSieve.tex
```

Directly inspected:

- Theorem `thm:large_sieve2`;
- Corollary `cor:large_sieve2`;
- Proposition `prop:inequality-RS-covers`;
- general covered-coefficient large sieve.

Key new source finding: Proposition `prop:inequality-RS-covers(ii)` is genuinely two-moving. For finite `S1,S2` it bounds a weighted pair Rankin--Selberg coefficient sum squared by a product of two positive self-Gram kernels. This refutes the too-narrow wording that PT is relevant only with a fixed partner.

However the printed power-saving large-sieve norms remain one moving family (with optional fixed partner). The two-moving proposition is algebraic PSD domination, not a direct pair-family power-saving norm.

### Ramakrishnan tensor product

Primary PDF cached as `outputs/G697/sources/ramakrishnan_2000.pdf`, SHA-256
`5EB24DC4F43248652D3C04A2829B931F9DD58630BFA2D6FD80942CB50E722368`.

Used only for the existence of GL2 x GL2 -> GL4 automorphic tensor-product packaging. No numerical I30 estimate is imported from this source. Local text extraction was badly garbled, so the PDF itself, not the text extraction, is the source of record.

## 4. Mathematical derivations

### 4.1 PSD product-Gram bottleneck

After a favorable conversion of the physical pair coefficient to Rankin--Selberg coefficients, PT yields schematically

`|pair_sum(k)|^2 <= G_+(k) G_-(k)`

with both `G_+`,`G_-` positive self-correlation Gram kernels.

The I30 energy then requires a power-saving bound for

`sum_k G_+(k) G_-(k)`

while common `q,r,d,k` and both original balanced arrays remain attached.

Separate Cauchy/Hölder on the two Gram factors destroys precisely the common-`k` covariance Route319 needs. No audited theorem controls this product at target scale.

### 4.2 Local-vector obstruction remains distinct

For standard newvectors and unramified primes, the first Rankin--Selberg coefficient is exactly the product of Hecke eigenvalues, and multiplicativity gives the squarefree unramified analogue. The exact checker also confirms that this identification already fails at `p^2`: for trivial central characters the standard GL4 tensor coefficient exceeds `lambda_f(p^2)lambda_g(p^2)` by exactly `1`.

But the full G680/Route339 packet contains `rho_{f,u/S}(wk)` with moving ramified cusp vectors, varying `u,S,w`, and common DFI local data. No source-legal uniform reduction of the full packet to standard GL4 Dirichlet coefficients was found.

Thus two independent gaps remain:

1. local generalized-cusp vector -> controlled product coefficient;
2. global product-Gram covariance.

The second survives even if the first is granted for free.

### 4.3 PT short-sieve envelope under an idealized GL4 pair-family packaging

Assume only for calibration that the whole pair packet has already become a standard GL4 family with

`|S_pair|=P^mu`, `Q_pair=P^kappa`, coefficient length `N=P`.

PT Corollary `cor:large_sieve2` gives for Hölder integer `h`:

`N |S|^((h-1)/h) + Q^(4/h) |S|`.

Relative to trivial `N|S|`, gains are

`mu/h` and `1-4*kappa/h`.

Continuous optimum solves

`mu/h = 1-4*kappa/h`, hence `h=4*kappa+mu` and

`g_PT = mu/(4*kappa+mu)`.

To beat the I30 deficit `1/2+2delta` requires

`mu > 4*kappa*(1+4delta)/(1-4delta)`.

At `delta=0`, necessary condition is `mu>4*kappa`.

This is a conditional calibration, not a claim that the actual Route339 pair family has particular `mu,kappa`.

Exact diagnostic `pt_envelope_check.py` verifies the optimization and threshold algebra. Output SHA-256:

`FB1902AC2BC90E84FB9DAC28DCD7149586E1C132CFDC5804657912E37E224BD4`.

Representative diagnostic line: `mu=2, kappa=3 -> gain=1/7`.

## 5. Hostile failed shortcut: nonsquarefree-k deletion

A tempting shortcut was to use G616's theorem that any selected `k`-set of cardinality `<=P^(3/4-eta)` is negligible, then delete all nonsquarefree `k` and reduce to clean squarefree Rankin--Selberg coefficients.

This is false: nonsquarefree integers have positive density (`1-6/pi^2`), not `O(P^(1/2))`. The initial thought confused “perfect squares” / powerful integers with “not squarefree”. The crude union over `d^2|n` is `Theta(P)`, not sparse.

The shortcut was rejected before final RESULT. G616 remains usable only for genuinely sparse localized frequency strata whose cardinality is separately proved.

## 6. Tool / source anomalies

- One `file_write` of an overlong first RESULT draft returned connector HTTP 502. No file was created by that failed call. RESULT was shortened and written successfully on retry.
- Ramakrishnan PDF text extraction was encoding-garbled; no mathematical statement was inferred from the garbled text. The primary PDF was retained and used only for the established tensor-product packaging theorem.
- No OCR was used.

## 7. Final research verdict

Positive advance:

- Current literature already contains a **genuine two-moving PSD Rankin--Selberg Gram domination**.

Negative/no-closure result:

- It does not provide the required power-saving norm for the common-`k` product of two positive Gram kernels.
- The full Route339 moving-cusp / Fourier-dilation packet is not uniformly identified with a standard GL4 coefficient family by any audited theorem.
- Direct idealized GL4+PT packaging faces the gain envelope `mu/(4kappa+mu)` and the threshold `mu>4kappa(1+4delta)/(1-4delta)`.

Therefore the shortest missing theorem is a product-family / product-Gram large sieve preserving common `q,r,d,k` and exact local cusp data, gaining `P^(1/2+2delta)` before positive separation.

I30 remains OPEN. Goldbach remains OPEN.

## 8. Freeze / durable completion

Final frozen `RESULT.md` SHA-256:

`BC970DF2F38144A7632F39A87ACDCA837DCFC96C39D0E6A447759FF8FC276166`

`RESULT.sha256` was written and `RESULT.md` was marked read-only. Secret scan returned no findings; `git diff --check -- outputs/G697` passed.

Durable completion command returned:

- `child_task_id`: `goldbach-g697-260831`
- `durable_task_status`: `completed`
- `legacy_task_state`: `COMPLETED`
- `completion_ref`: `sha256:BC970DF2F38144A7632F39A87ACDCA837DCFC96C39D0E6A447759FF8FC276166`

## 9. Output scope

G697-created files are confined to `outputs/G697`:

- `RESULT.md`
- `TRACE.md`
- `audit_check.py`
- `audit_check.txt`
- `pt_envelope_check.py`
- `pt_envelope_check.txt`
- `sources/` primary-source cache

No Lean/lake. No push.
