# G810 TRACE

Date: 2026-09-01
Logical session: `s_06d9613e1470cda34c6ff116`
Task packet: `tasks/G810.md`

## Scope and protocol

- Read `00_RESEARCH_PROTOCOL.md` before substantive work.
- G810 owns only `outputs/G810/`; no shared synthesis file was edited.
- No Lean/lake command was run.
- No push was performed.
- Fixed-target semantics were maintained: `N` is one adversarial sufficiently large even integer throughout the audit.
- G760 was used only to locate the alleged defect; the load-bearing check was redone directly from Li–Liu v2.
- Current source status was rechecked on arXiv on 2026-09-01: v2, revised 2026-08-08, is current; no v3/correction/withdrawal is listed.

## Primary source

Primary paper:

- Jiamin Li and Jianya Liu, *Theorem `(1+1.9)` on the Goldbach Conjecture*, arXiv:2606.05224v2.
- Preserved TeX: `outputs/G745/sources/li_liu_src/1+1.9v2.tex`.
- Source SHA-256: `819995667a2bd1246bf489b11f398b4694323ea6fdd400c83d51a497c0e33283`.

Relevant source locations inspected directly:

1. standard linear sieve: TeX lines about 607–630;
2. well-factorable `Sieve-WF`: about 632–677;
3. weighted Bombieri–Vinogradov / WEH(1/2): introduction and Section 3;
4. Goldbach density `omega(p)=p/(p-1)` and `V(z)=2C(N)e^{-gamma}/log z(1+O(1/log z))`: about 1790–1820;
5. `G3,G8,G9,G10` switching and estimates: about 2057–2215;
6. final numerical ledger: about 2319 onward;
7. later explanatory `G8` discussion: about 3320 onward.

## Chronology

### 1. Verified the G760 mismatch

Li–Liu reduce `G8` to

`G8 <= S(B;P(N),N^(1/2)) + O(N^(1/2))`

and then state that Lemma `Sieve-WF` is applied with

`Q = sqrt(N)/log^B N`.

But that lemma explicitly requires

`2 <= z <= Q^(1/2)`.

A direct application to the displayed sifted term would use

`z=N^(1/2)`,

whereas

`Q^(1/2)=N^(1/4)/log^(B/2)N`.

Hence the hypothesis fails by a power of `N`. In addition

`log Q/log z = 1-2B loglogN/logN < 1`,

outside the source's displayed first branch of the upper-sieve function `F`, which starts at `s=1`.

Conclusion: **the printed invocation is invalid as written**.

### 2. First attempted repair: standard upper sieve

An initial repair attempt lowered the sifting threshold to approximately `Q` and invoked the paper's standard upper-sieve Lemma 2.3 with `D=z=Q`, hence `s=1` and `F(1)=2e^gamma`.

At the formal main-term level this reproduced the intended coefficient, and the source's weighted Bombieri–Vinogradov estimate plus its non-coprime `R2` bound were enough to control the absolute remainder.

However, Lemma 2.3 carries an additional Mertens-type hypothesis that would require separate bookkeeping for the moving sifting set `P(N)`. This route is therefore retained only as a plausible non-load-bearing alternative.

### 3. Stronger final repair: monotonicity plus the same `Sieve-WF` lemma

Keep the source's level

`Q=sqrt(N)/log^B N`

and define

`z0=Q^(1/2)=N^(1/4)/log^(B/2)N`.

Since `z0<N^(1/2)`, monotonicity of the sifting function gives

`S(B;P(N),N^(1/2)) <= S(B;P(N),z0)`.

Now the same Lemma `Sieve-WF` is legal at the endpoint `z=z0=Q^(1/2)`. Its sieve parameter is exactly

`s=log Q/log z0=2`,

and the source's Lemma on sieve functions gives

`F(2)=e^gamma`.

This is the final load-bearing repair.

### 4. Recomputed the repaired main coefficient

Li–Liu have

`V(z)=2 C(N) e^(-gamma)/log z * (1+O(1/log z))`.

At `z0=Q^(1/2)`,

`V(z0)F(2)=4 C(N)/log Q * (1+O(1/log N))`.

Since

`log Q=(1/2)log N-B loglogN`,

this equals

`8 C(N)/log N * rho_B(N) * (1+O(1/log N))`,

where

`rho_B(N)=(1-2B loglogN/logN)^(-1)=1+o(1)`.

Thus the repaired first-order coefficient is exactly the intended one in the limit.

### 5. Remainder interface after the repair

The repair does not change `Q`, so the same level-`Q` arithmetic-progression input used by Li–Liu remains available.

For the switched sequence, the remainder decomposes into the same two types appearing in the paper:

1. weighted prime-progression errors with `(q,m)=1`, controlled by the Pan–Ding weighted Bombieri–Vinogradov theorem at `q<=Q`;
2. the `(q,m)>1` correction, bounded in the paper by `O(N^(8/11) log^2 N)` because every prime factor of `m=p1p2` is at least `N^(3/11)`.

The `Sieve-WF` finite `l`-sum has `L=exp(8 epsilon^(-3))`, fixed for fixed `epsilon`; choose the weighted-BV logarithmic saving large enough that the total remainder is `o(N/log^2N)`.

No stronger distribution theorem and no larger modulus range are introduced.

### 6. `g8` survives

The source's PNT calculation of the switched main mass `X` is independent of the illegal direct choice of `z`:

`X=(1-epsilon+O(1/logN))*N/logN*int_2^(8/3) log(t-1)/t dt`.

Combining this with the legal endpoint sieve gives

`G8 <= g8*(1+o(1))*C(N)N/log^2N`,

with the same

`g8=8*int_2^(8/3) log(t-1)/t dt <= 0.60962`.

### 7. Final numerical headroom

`repair_check.py` independently reproduces the paper's rounded ledger:

- positive terms: `59.17103`;
- negative terms: `59.16931`;
- resulting coefficient on the `4D` scale: `0.00172`;
- `D>0.0004` requires only `4D>0.0016`;
- headroom: `0.00012`.

The repair changes `G8` only by a multiplicative `1+o(1)`, so the repaired final coefficient tends to `0.00172`; it is therefore eventually larger than `0.0016`.

The script's isolated relative-`G8` tolerance `~9.8422e-5` is diagnostic only. The proof is the symbolic convergence to the strictly larger limiting constant.

A separate standard-library Simpson integration cross-check gave `g8 = 0.609611573201939`, confirming the source rounding `g8<=0.60962`. A representative check of `rho_B(N)` also numerically decreases toward `1`, consistent with the symbolic `rho_B(N)=1+o(1)` argument. An attempted optional `mpmath` check failed because that package is not installed; it was immediately replaced by the dependency-free calculation and plays no mathematical role.

### 8. Nearby hostile bookkeeping findings

These are local repair notes, not additional fatal obstructions.

- The source says all switched `b in B` are prime, but its definition of `B` does not impose primality. Treat `B` as the enlarged switched sequence; only inclusion of every original `G8` configuration is needed for the upper bound.
- For exact multiplicity bookkeeping, treat the switched object as a sequence indexed by admissible `(m,p)` rather than a set that collapses duplicate values.
- The residual-quotient-is-prime argument can have degenerate small factors excluded from `P(Np1)`: a repeated factor `p1` or a factor dividing `N`. Trivial counting gives `o(N/log^2N)` for these cases, so an explicit exceptional term repairs the statement.
- The later explanatory Section 8 writes an impossible extra condition `m>=epsilon N` together with `m=p1p2<=N^(2/3)`; Section 5.3 does not use it. This is non-load-bearing.

## Final classification

- G760 `z,Q` mismatch: **verified**.
- Printed direct `G8` application of `Sieve-WF`: **FAIL as written**.
- Monotonicity step to `z0=Q^(1/2)`: **PASS**.
- Same `Sieve-WF` lemma at the legal endpoint: **PASS**.
- Remainder/distribution interface after repair: **PASS**.
- Limiting `g8<=0.60962`: **PASS**.
- Preservation of the published `0.0004` constant under this local repair: **PASS asymptotically**.
- Printed `G8` proof interface overall: **REPAIR**.
- Entire Li–Liu v2 paper: **not globally certified by G810**.
- Binary Goldbach conjecture: **OPEN**.
