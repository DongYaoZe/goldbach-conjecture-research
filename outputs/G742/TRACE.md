# G742 TRACE

Date: 2026-09-01 (+08:00)  
Durable child: `goldbach-g742-260831`  
Logical session: `s_34f46807f77dbc6e28b495f8`  
Plan: `069267caea724a069785904533f08e96`

## Task / protocol intake

- Read `tasks/G742.md` completely.
- Read `00_RESEARCH_PROTOCOL.md` completely.
- G742 does **not** declare STRICT BLIND.  Unfinished sibling evidence may therefore be used only as provisional planning evidence; frozen/hash-validated results may be used as project input.
- No Lean/lake.  No push.  Writes restricted to `outputs/G742/`.
- Fixed adversarial even target `N`; no target average.
- Physical Möbius/Route125-`kappa`/root-number signs must stay linear until an explicitly declared positive norm.

Initial date-derived bind attempt `goldbach-g742-260901` was not registered.  Reading the Wave32 manifest showed the actual durable batch is dated `260831`.  Binding

```powershell
$env:PYTHONPATH='src'; python -m lws child-bind-session goldbach-g742-260831 --session-id s_34f46807f77dbc6e28b495f8
```

succeeded.

## Main project inputs inspected

Controlling/current inputs included:

- Route190 — near-primitive joint Gauss-character critical target;
- Route204 — primitive Gauss/root-number reassembly no-free-lunch;
- Route249 — hostile-certified corrected common-frequency/small-quotient descendant geometry;
- Route324 — hostile-certified grouped Bettin–Chandee M2 attachment;
- Route338 / frozen G679 — near-primitive logarithmic boundary;
- frozen G695 — prescribed composite conductor component;
- frozen G711 — cross-factor-scale positive-norm saturation;
- frozen G718 — mask-aware repair/refutation of Route365's old `j=svk` composite-state collapse.

G718 is important: the inducing lift retains the exact `(h,s)=1` mask.  G742 therefore did **not** use Route365's obsolete common-frequency collapse.  The direct transform was performed before h-Poisson and pointwise in a fixed legal lift/descendant cell.

## Research path

### 1. Tested direct signed/root-number approaches

The task requested a bypass before common-frequency positivity: root-number weighted large sieve, spectral reciprocity, trace formula, or mixed same-character moment.

Re-confirmed the existing no-free-lunch:

- multiplying vectors by unit phases `mu(r) epsilon_chi` cannot improve a positive Hilbert norm;
- summing primitive characters with a single Gauss factor directly reassembles the reciprocal/additive physical kernel (Route204);
- therefore any gain must occur before positive direct-sum norming.

### 2. One-prime additive dualization

For the first prime polynomial

```text
P1_chi = sum_{p1} b1(p1) chi(p1)
```

defined

```text
B_r(a) = sum_{p1} b1(p1) e_r(a p1).
```

Used the exact Gauss transform

```text
P1_chi = 1/tau(bar chi) * sum_{a mod r} bar chi(a) B_r(a).
```

The original `tau(chi)` then combines as

```text
tau(chi)/tau(bar chi) = chi(-1) epsilon_chi^2.
```

For fixed legal `(s,h,p2,a,descendants)` the remaining character factor becomes

```text
chi(t),  t = -s p2 / (N h a)  (mod r),
```

so the core is exactly

```text
sum_{chi mod r}^* epsilon_chi^2 chi(t).
```

No h-Poisson or positive norm was used.

### 3. New exact epsilon^2 projector identity

Expanded both Gauss sums and the primitive-character projector.  For odd squarefree `r` proved

```text
sum_chi^* epsilon_chi^2 chi(t)
 = (1/r) sum_{d|r} mu(r/d) phi(d)
   S(1, overline(r/d)^2 * bar(t); d).
```

After multiplying by the physical `mu(r)/phi(r)`, squarefreeness gives

```text
(mu(r)/phi(r)) sum_chi^* epsilon_chi^2 chi(t)
 = 1/(r phi(r)) sum_{d|r} mu(d) phi(d)
   S(1, overline(r/d)^2 * bar(t); d).
```

Hence the top shell is literally

```text
mu(r)/r * S(A a, h; r),
A = -N * inverse(s p2) mod r.
```

This is the first exact G742 normal form in which the original signed root-number covariance produces the literal complete-Kloosterman kernel of current fixed-modulus theorems.

### 4. Finite exact diagnostic

`outputs/G742/CHECKER.py` enumerates primitive characters for small odd squarefree conductors and verifies the identity numerically.

Final preserved run:

```text
PASS epsilon^2 Kloosterman-shell cases=284 maxerr=2.124e-13
PASS Pascadi block-restoration cells=3990 max(saving-Cauchy_cost)=-0.023810
G742 EXACT/EXPONENT DIAGNOSTICS PASS
finite checks are diagnostic only
```

The finite check is diagnostic only; the identity is proved algebraically in `RESULT.md`.

### 5. Primary/current theorem audit

Directly audited the current published source:

- Alexandru Pascadi, *Non-Abelian Amplification and Bilinear Forms with Kloosterman Sums*, GAFA, published 21 Aug 2026, especially Theorem 7.1.

The local top shell is now a literal theorem-kernel match for fixed `(r,s,p2)`.  The theorem was used only for an optimistic scale comparison.

Also checked as structural/non-positive near-matches:

- Chung-Hang Kwan and Wing Hong Leung, *Character sum, reciprocity, and Voronoi formula*, BLMS 57 (2025): root-number factors survive automorphic reciprocity identities, but the paper does not print the required varying-squarefree-conductor first-moment inequality;
- hostile-audited Blomer–Pascadi 2026 complete-Kloosterman source: correct local kernel after G742 dualization, but no full-Fourier-vector/cross-conductor theorem is printed.

Details preserved in `outputs/G742/SOURCE_AUDIT.md`.

### 6. Full Fourier-width obstruction

Parseval gives exactly

```text
sum_{a mod r} |B_r(a)|^2 = r sum_{p1} |b1(p1)|^2.
```

Thus the additive dual of one physical prime occupies the **full conductor width** `a mod r`; it is not a short Voronoi-type dual.

For a block `M=r^theta`, `H=r^eta`, with

```text
eta = 2 beta - 1 in (1/7,1/6),
```

Pascadi Theorem 7.1, under the deliberately optimistic assumption of a continuous best divisor `d=r^delta`, gives the ideal per-block savings

```text
s(theta) = (1-theta)/6                      if theta+eta <= 1,
s(theta) = (3-3theta-eta)/12               if 1-eta <= theta < 1-eta/3,
no positive saving                         if theta >= 1-eta/3.
```

Restoring `r^(1-theta)` blocks by the best positive Cauchy costs

```text
r^((1-theta)/2).
```

The margins are exactly

```text
-(1-theta)/3 < 0
```

in the first region and

```text
-[3(1-theta)+eta]/12 < 0
```

in the second.  For blocks shorter than `H`, even a crude maximal sixth-root gain is far smaller than the block restoration cost.

Therefore the architecture

```text
one-prime Gauss dualization
 -> shell/blockwise fixed-modulus Kloosterman theorem
 -> positive full-Fourier restoration
```

cannot give the missing logarithm.  This is **not** a universal impossibility theorem: cross-block, cross-shell or cross-conductor linear interference remains an open possibility.

## Output artifacts

Created only under `outputs/G742/`:

- `RESULT.md` — self-contained mathematical result;
- `TRACE.md` — this trace;
- `SOURCE_AUDIT.md` — theorem/source-interface audit;
- `CHECKER.py` — finite exact and exponent diagnostics;
- `RESULT.sha256` — written only after final freeze.

## Provenance hashes captured before freeze

```text
67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3  00_RESEARCH_PROTOCOL.md
659440924DDF2C80A1E9B15A85B8E7C5DCAA3BA3B840A2EBC4FDA370C3E1B158  tasks/G742.md
71EBCFEBED4A2437010CFA94F821495FE9D895D76F27E4F35839EB8F674F7379  BATCH_23_G714_G745_MANIFEST.md
92BC30A96972EC5575F51A46C63479C87DCF5A3E2738A8C2659B30981AA28707  Route190
72F6814C81327637C814EF99CD08C1E275A396E436037A1259D184A896F31F0F  Route204
11564B68AA26E732550CB61DA477218D66D9DA610653BE02F657848AFC59E099  Route249
4B6EF0A5EA687CE758C0091834808DB91837B0C94AAE89A0CFA0315B8121FD27  Route324
8E45694C560D88FC25146E122F0E2A5596952E086F192416886DC2F466BEBB07  Route338
DB61C69482A754FBF5B57434BE75A56B50973A11F6D571D60D8AB848E7EF20D3  G679 RESULT
492530726645317A9817A6EF7A7A758E9F24279D5E1C50F581B3CDFCFDD0B76A  G695 RESULT
28299184BF3433BD08EF1CA9F6CAACF7791670A7ADFF25EE997928A14A0B1D76  G711 RESULT
56C500EF238421DA614BBEC9B87CA2EC7D64A234FAB2DFFC4D6E2F09A53DF485  G718 RESULT
32D773AB7D2D23FE7AE64A96685623A9A3E19A4E0E1CFF96950B78DDBF2A4772  outputs/G742/CHECKER.py
ED62ED6A1CAA37E3219310EBA22776D102C6118EDAB1F5790F3E9747A59C8384  outputs/G742/SOURCE_AUDIT.md
3FF988FFA98BF1AAD33DF3AE9681FD67F508C527C6BFDC4E32DCAAC5D4B3461E  outputs/G742/RESULT.md (pre-freeze content hash)
```

## Final mathematical status

New proved structural result:

```text
single Gauss/root-number covariance
 -> one-prime additive dualization
 -> epsilon_chi^2 primitive projector
 -> signed complete-Kloosterman divisor shell.
```

Current fixed-modulus Kloosterman strength is locally sufficient to make the kernel interesting, but positive restoration of the full prime Fourier width loses more than the local theorem gains.  The next genuine target is a full-vector/cross-shell/cross-conductor signed spectral theorem before positivity.

No extra fixed logarithm is proved.  M2 remains open.  Goldbach remains open.
