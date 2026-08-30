# G112 TRACE — shifted-prime Möbius average mapping audit

## Task / session identity

- Durable child: `goldbach-g112-260829`
- New Local Shell logical session: `s_2a69ac2e67cfd769fdc91714`
- Active run: `r_32b046e28368916bf978b78b`
- Goal plan: `e5c8ac5d037040669e2b1f77fe8923fd`
- Write scope respected: project writes were confined to `outputs/G112`.
- No Lean/lake invoked. No push invoked. No reset/rebase/clean invoked.

## Governing inputs read

1. `00_RESEARCH_PROTOCOL.md`
2. `tasks/G112.md`
3. `synthesis/PARENT_ROUTE_064_subpower_centered_kernel_and_alpha_invariance.md`
4. `synthesis/PARENT_ROUTE_064_subpower_least_prime_reduction.md`
5. `synthesis/PARENT_ROUTE_065_alpha_tradeoff_parity_density.md`
6. `outputs/G99/TRACE.md`, `outputs/G99/RESULT.md`
7. `outputs/G100/TRACE.md`, `outputs/G100/RESULT.md`

Relevant inherited facts:

- Route064 isolates a rough shifted Möbius–prime target and says a new signed theorem is needed.
- G99 gives the exact least-prime face decomposition and shows the bulk coefficient is `log p`, with roughness / squarefree support and an AP modulus `p u g c^2` after expansion.
- G100 audits bilinear/AP theorems and leaves the low-complement/reflected Möbius–prime sectors open.
- Route065 quantifies the parity tax: fixed-power `alpha` only needs iterated-log gain, while subpower `alpha` needs a near-log-sized gain.

## Primary sources acquired/read

All local copies below are under `outputs/G112/sources`.

### Murty–Vatwani

- M. Ram Murty, A. Vatwani, *Twin primes and the parity problem*, Journal of Number Theory 180 (2017), 643–659.
- Local PDF: `sources/murty_vatwani_twin_parity.pdf`.
- Text extracted from first five pages to `sources/murty_vatwani_twin_parity.txt` without OCR.
- Checked equation (1.2), the shifted-Möbius Elliott–Halberstam conjecture, and Theorem 1.1.
- Finding: `h` is fixed; the key input is conjectural/conditional, not an unconditional average over a varying coefficient.

### Matomäki–Radziwiłł–Tao, averaged Chowla

- arXiv:1503.05121, *An averaged form of Chowla's conjecture*.
- Local source: `sources/mrt_chowla/Chowla.tex`.
- Checked source lines 94–96 and 133–139.
- Main bound averages `h_1,...,h_k` in `lambda(n+h_i)` and gains roughly `log log H / log H` plus a small log-power term.
- Finding: additive-shift geometry only.

### Matomäki–Radziwiłł–Tao, long-shift von Mangoldt/divisor correlations

- arXiv:1707.01315, *Correlations of the von Mangoldt and higher divisor functions I. Long shift ranges*.
- Local source: `sources/mrt_hl/correlations-repaired.tex`.
- Checked Theorem `Averaged correlations` (label `unav-corr`), source lines 278–293.
- Finding: parts (i)–(iii) are almost-all additive-shift results. Part (iv) is Goldbach for most `N` in `[X,X+H]`, not a fixed-`N` uniform result.

### Lichtman, shifted-prime Möbius averages

- Jared Duker Lichtman, *Averages of the Möbius Function on Shifted Primes*, QJM 73 (2022), 729–757; arXiv:2009.08969.
- Local source: `sources/lichtman/Lichtman_Mobius_shifted_QJM3.tex`.
- Checked:
  - Theorem 1.1 (source lines 120–129): average over `h` in `mu(p+h)`; qualitative range `log H/log_2 X -> infinity`; quantitative `H=X^theta` saving `(log X)^{-1/3+delta}`.
  - Theorem 1.3 / mixed HLC statement (lines 152–159): average over `h_j`; `Lambda(n+a_i)` has fixed tuple `a_i`.
  - Full technical theorem (source label `thm:mainChowla`, lines 1027–1033): arbitrary moderate `G(n)` is fixed while additive Möbius shifts vary.
  - Almost-all-shift theorem (lines 1129–1135).
  - Non-pretentious shifted-prime theorem (lines 1173–1177).
- Especially important source sentence at line 209: the paper explicitly emphasizes the need to average over the shift input to Möbius while the other shifts are fixed.

### Lichtman–Teräväinen, later average HLC

- Jared Duker Lichtman, Joni Teräväinen, *On the Hardy–Littlewood–Chowla conjecture on average*, Forum Math. Sigma 10 (2022), e57; arXiv:2111.08912.
- Local source: `sources/lichtman_teravainen/main.tex`.
- Checked Theorem 1.2 (source lines 153–163):
  `sum_{h_1<=H} |sum_n mu(n+h_1)... Lambda(n+a_i)| << HX loglog H/log H`
  for `H >= (log X)^{ell+eps}` in the stated upper range, with `h_2,...,a_i` fixed.
- Checked Theorem 1.6 shape at lines 227 onward: same additive-shift direction for general non-pretentious multiplicative functions.
- Finding: improved H-range does not broaden the affine geometry.

## Adversarial algebra tests

Created `outputs/G112/mapping_audit.py` and executed it.

### Test A — slope invariant

For fixed `p`, target forms are

- `L_mu(r)=r`, slope `1`;
- `L_Lambda(r)=N-pr`, slope `-p`.

Common affine substitution `r=A n+B` gives slopes `A` and `-pA`; ratio remains `-p`. Ordinary additive-shift HLC forms have equal slopes, ratio `+1`. For positive prime `p`, equality is impossible.

### Test B — prime-variable form

Set `q=N-pr`. Verified exactly on several finite `(N,p)` pairs:

- `q ≡ N (mod p)`;
- `r=(N-q)/p`;
- target becomes `Lambda(q) mu((N-q)/p)` on one progression.

The difference `r-q`, which would have to be a constant additive shift to obtain `mu(q+h)`, takes multiple values as soon as the range contains two `r` values.

### Test C — progression-coordinate form

Write `N=pH+a`, `0<=a<p`, set `k=H-r`. Verified exactly:

- `N-pr=pk+a`;
- `r=H-k`.

Thus one can make Möbius look like a reflected translate only at the price of making the prime weight `Lambda(pk+a)` have varying slope `p` and varying residue `a=N mod p`.

All script assertions passed.

## Roughness audit

Tracked both packet versions:

- G112 unique-small-prime roughness: `P^-(r)>alpha`;
- G99 canonical least-prime version: `P^-(r)>p` plus squarefree support.

Under `q=N-pr`, roughness becomes a condition on `(N-q)/p`; under `k=H_p-r`, it becomes a condition on `H_p-k`. Expanding roughness by divisor decompositions introduces coefficients/moduli `pd`; it does not create an additive-shift average.

## Fixed-N audit

- The target `N` is fixed throughout.
- Average-over-shift theorems allow exceptional shifts; they do not certify one adversarial prescribed shift.
- MRT long-shift Theorem `unav-corr` (iv) averages `N` itself and permits an exceptional set, hence cannot be used for fixed `N`.
- In prime-variable form, fixed `N` selects residue `N mod p` simultaneously for every varying `p`; no audited theorem supplies the required coefficient/modulus and residue uniformity.

## Range/saving benchmark

For `alpha=exp((log log N)^3)`, the later Lichtman–Teräväinen H-range would numerically contain `H=alpha` if `p` were a true shift. Thus the obstruction is not an H-length failure.

Counterfactually its gain would be about `log alpha/loglog alpha`. Route065 needs a gain exceeding about `log N loglog alpha/log alpha`. Their ratio tends to zero:

`(loglog N)^6 / (log N (logloglog N)^2) -> 0`.

So the subpower route would remain quantitatively unclosed even under an unrealistically perfect structural transfer of that unweighted true-shift bound.

For fixed-power `alpha=N^eta`, Lichtman's `H=X^theta` log-power saving is a stronger counterfactual magnitude benchmark, but it still cannot be applied because the averaged parameter is the wrong variable and the target has a prime weight `log p` in that variable.

## Non-input / rejected search result

A web search surfaced a 2022 arXiv preprint by N. A. Carella claiming strong fixed-shift estimates. It was not used as an established input: the audit deliberately relied on the peer-reviewed/standard MRT–Lichtman–Teräväinen chain and the primary theorem texts above. Nothing in the G112 conclusion depends on the Carella preprint.

## Evidence SHA-256 (before final RESULT creation)

- `tasks/G112.md`: `51ADCBBDA5B03223C3B75D23D6CB95A4A82E11C9014AD64C4FBBF43962655828`
- `00_RESEARCH_PROTOCOL.md`: `67FAC6D6AC80DD8BA8158A0B240474D182701BCBE4B7FBC4E40EE5D4687E7AD3`
- Route064 centered kernel: `35DCE3BB59C04ACFCBFDC0DBCBB33EBC5D635FE6A85E7610AAEF1D93DBF70786`
- Route064 least-prime reduction: `58AFDD84F0C20F246AD77D4863B75F860218813983EC88345C2CCABCBAB08278`
- Route065 tradeoff: `9BFDB069A2AB243E10FC0945BA9B623606EF7B02501C081EE17E83D6E96CF9B3`
- G99 RESULT: `D3CE7BC5C90B871090406C3F2C666BE08B9A4C0234306924BD32C526F29A5EAA`
- G100 RESULT: `06DCF76E4356E0DCA8CDD11CA0698BAA2BF183328D8A080571B778EF76ED5015`
- Lichtman TeX: `034E3F3A69D4A0F9C15F8746C13992C9AA55AB5EA379680ED892573E778CB526`
- MRT averaged Chowla TeX: `B2149E24446E3DC653BB646B25D44E2C7C955FD8B3BA1A9B720FA9166CA95C6E`
- MRT long-shift TeX: `7EFBBBD39225B962AD0168682EFC71023C346E12F05445BF17648B39BFA8229B`
- Lichtman–Teräväinen TeX: `923DE10F3BF55D463A0E5F99FDC561E93557F20FA2E7A84A1ECF6954D017EECE`
- Murty–Vatwani PDF: `0D53D7E1ED7879FFB0FBDB958832D9697EA37D2B261AB2DB56A3CF62ADBE861E`
- mapping diagnostic: `DD753323E7988635D958A2FF0E342E91581CBE90A601563D55F874D8B03B1F18`

## Operational notes / recoverable errors

- `rg` was unavailable in the Local Shell environment; native PowerShell `Select-String` was used instead.
- Two arXiv e-print downloads were gzip-compressed single TeX files rather than tar archives; they were decompressed explicitly under `outputs/G112/sources`.
- An early `Select-String` call treated a literal parenthesis as regex and failed; rerun with `-SimpleMatch` succeeded.
- A preliminary `child-complete --help` was accidentally attempted from the Goldbach workspace rather than the LWS repo and therefore could not import module `lws`; completion is to be executed from the LWS repository with `PYTHONPATH=src` after hashing the final RESULT.
- Workspace `git status` was already heavily dirty outside `outputs/G112` from other concurrent work. No attempt was made to reset or alter those files.

## Conclusion carried to RESULT

The audited theorem family cannot legally absorb the G112 `p`-average. The formal slope-ratio invariant proves the direct affine mismatch; exact `q`/`k` changes of variable show that all obvious alternatives retain `p` as modulus/dilation and move roughness to a quotient/reflected argument. Fixed-`N` uniformity and the `log p` weight are additional failures. No current audited average-shift theorem yields a rigorous saving for the packet.

## Final RESULT hash

- SHA-256 outputs/G112/RESULT.md: `73309377DDFBB437CD4580B3A75B003783E38BD5AB2AA30B927B83E27AFDF835`

## Durable completion

- `goldbach-g112-260829` marked `completed`.
- completion_ref: `sha256:73309377DDFBB437CD4580B3A75B003783E38BD5AB2AA30B927B83E27AFDF835`
- LWS generation: `1`; protocol revision: `4`; legacy state: `COMPLETED`.
