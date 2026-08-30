# G278 TRACE

Date: 2026-08-30  
Durable child: `goldbach-g278-260830`  
Logical session: `s_ad730e04d55a09c0eeefd18d`  
Session run: `r_d3262a7d88c8d346ce3b2c55`

## Scope discipline

- Read `00_RESEARCH_PROTOCOL.md` and `tasks/G278.md`.
- Read the actual parent synthesis notes cited by the G278 context: Routes 111, 116, 117, 118, 120, 121, 122.
- Did not use concurrent G259–G290 sibling `RESULT.md` / `TRACE.md` files.
- Read the cached primary-paper text for Murty–Vatwani, *A remark on a conjecture of Chowla*, and independently located Proposition 3 on p.115.
- No Lean/lake command.
- No push.
- Writes confined to `outputs/G278`.

## Exploration log

1. Recovered the exact Route117 survivor
   \[
   -\sum (\log b)\mu(d)\mu(N-bdm)
   \]
   with `dm>Q_0`, `bd>Q_1`, and central additive endpoints.

2. Set `q=bd` at fixed `m`. The survivor coefficient becomes
   \[
   K_m(q)=\sum_{d|q,\ dm>Q_0}\mu(d)\log(q/d).
   \]

3. Completed the divisor sum using
   \[
   \sum_{d|q}\mu(d)\log(q/d)=\Lambda(q),
   \]
   obtaining exactly
   \[
   K_m(q)=\Lambda(q)-\sum_{d|q,\ dm\le Q_0}\mu(d)\log(q/d).
   \]

4. Tested whether the complementary low-`d` term gives a missed Type-I regime. It does: fixing `(m,d)` makes `y=N-mdb` a Möbius progression modulo `md<=Q_0`; Abel summation costs `O(log N)` and Murty–Vatwani Proposition 3 applies to all residues and maximal endpoints.

5. Quantified aggregation over `m<=log^C N`. Taking absolute values only on this already-Type-I completion costs `log^C N`, paid by spare powers in the source theorem. No absolute values were taken on the reassembled main.

6. Restored the central endpoints trivially using `Lambda(q)<=log N`; with `H` chosen sufficiently large the loss is arbitrary-log negligible. This yielded
   \[
   R_{m\le L^C}
   =-\sum_{m\le L^C}\sum_{q<N/m}\Lambda(q)\mu(N-mq)+O_A(NL^{-A}).
   \]

7. Audited fixed `N`: the BV step uses residue `N mod md` and is uniform in that residue; after the completion, no averaging remains that resolves the fixed target.

8. Diagnostic `m=2`:
   - For `4|N`, with `X=N/2`, the parity identity for `mu(2r)` gives
     \[
     P_2(N)=-(\Lambda\oplus\mu)(X)+O(\log N),
     \]
     hence the Route117 slice equals the Route121 naked q=1 core at target `X`.
   - For `N≡2 mod4`, the same parity condition forces `q` even, so only powers of 2 have nonzero `Lambda(q)`; this slice is negligible. This caught the false overclaim that every fixed small `m` slice is automatically hard.

9. Generalized the hard diagnostic: for fixed squarefree `m_0` with `m_0^2|N`,
   \[
   P_{m_0}(N)=\mu(m_0)(\Lambda\oplus\mu)(N/m_0)+O_{m_0}(\log N).
   \]

10. Finite sanity checks (temporary Python, no proof role):
    - checked the kernel identity for multiple nonintegral cutoffs `D` and `2<=q<80`, with floating residual below `1e-15`;
    - checked the `m=2` parity identities at `N=40,44,50,58`;
    - checked the general squarefree `m^2|N` identity for `(m,N)=(2,40),(3,90),(6,360),(5,250)`.

## First exact obstruction

The complementary-divisor Type-I step stops after the low-`d` completion. Its complement is the fixed-target prime–Möbius main
\[
\sum_q\Lambda(q)\mu(N-mq).
\]
For `4|N`, `m=2` reduces this to the already-known naked q=1 core at target `N/2`. Therefore a fixed-`m`-localization-stable “second Type-I” theorem would secretly ask for the existing hard q=1 two-Möbius estimate.

A cancellation theorem for the one fixed aggregate over many `m` could still be genuinely weaker and is not ruled out here.

## Finalization

- `RESULT.md` frozen read-only before hashing.
- SHA-256: `2a54d78f654a69d17cd4dd0282233367b3c8c80f3645e6073a6ef0a2ea634bdb`.
- Hash sidecar: `outputs/G278/RESULT.sha256`.
- Final scope audit: all intentional project writes from this child are confined to `outputs/G278` (`RESULT.md`, `TRACE.md`, `RESULT.sha256`, `exact_complement_switch_check.py`).
- `RESULT.md` was not modified after the recorded digest was computed.
