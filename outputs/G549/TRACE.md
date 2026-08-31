# G549 TRACE

Date: 2026-08-31
Logical session: `s_90711a940bd2a1bcab7a8137`
Task: direct attack on the high-quotient M1 determinant survivor.

## Infrastructure / scope note

The G549 task packet explicitly forbids `git`, `python`, and the Python LWS CLI and requests PowerShell-only work.

Before the packet had been read, the inherited older child template caused two attempted operations:

1. `python -m lws child-bind-session goldbach-g549-260830 ...`; this failed with `unknown child dispatch` and did not bind or mutate the Goldbach workspace.
2. one `git status --short -- outputs/G549`; it returned no output and made no write.

Immediately after reading the packet, these restrictions were recognized. **No git, Python, or Python LWS CLI command was invoked thereafter.** All substantive G549 investigation, checking, writing, hashing and freezing used PowerShell/Local Shell only.

The requested registry id `goldbach-g549-260830` is not registered. Because the task forbids the Python LWS CLI, durable child-registry completion is therefore **deferred rather than fabricated**. The MCP logical session/Goal plan is still used and will be closed normally.

Intentional workspace writes are restricted to `outputs/G549/`.

## Sources read

### Project inputs

- `00_RESEARCH_PROTOCOL.md`
- `tasks/G549.md`
- `outputs/G514/RESULT.md`
  - SHA-256 `3aae7cb86f0c85bcd28249205529c1bdaa50a2babacdade41e0d89230d279bb6`
- `outputs/G533/RESULT.md`
  - SHA-256 `e6f8c0c2ac49a9360ae519d1eb8dca4a7ee4589abb7d59a432299657d832a1c3`
- the certified M1 anatomy lines needed only to verify the middle-prime upper exponent and hence `P<Q^(2/3)`.

No independent-duplicate fence was stated in G549.

### Primary theorem sources checked directly

- Bettin--Chandee, primary TeX, Corollary c1 and surrounding proof.
  SHA-256 `6df1439b3e777a73d62134b432490b55bb6210cdfecc280fd6c07d09803c039e`.
- Rachita Guria, determinant with arbitrary coefficient + one prime.
  SHA-256 `54d59c81de1b4ae7f6bebf6706e99d61d45cde2b983793ff6cde1c41f42c54ea`.
- Ganguly--Guria, smooth determinant/Kuznetsov theorem.
  SHA-256 `f02f3f23a0c21c37866b2243673596ee816210522a7dad3ac816e1f34af08441`.
- Assing--Blomer--Li, *Uniform Titchmarsh divisor problems*.
  SHA-256 `5805686cb7bf581ff50dc8ba02893f41d91de3876df944aa01827421c3b53a7f`.
- Blomer--Pascadi, *Bilinear forms with Kloosterman sums via quadratic characters*.
  SHA-256 `8f4f462836983626796b5c1dae20c4aff30c881cadad4b6795ab54d1f358de91`.
  The source bundle was read in place with `tar -tf` / `tar -xOf`; nothing was extracted into the workspace.

## Mathematical derivation

1. Retained G533 high quotient only: `Q/K<R<=Q`; did not redo the low-R deletion.
2. Coprime affine solution:
   `q_j=q0+ja`, `b_j=b0+jr`, `j~K`.
3. New high-R residue lift:
   `r=c+ka`, `q0=q0(c)`, `B_j=(N+q_jc)/a`, hence exactly
   `b_jk=B_j+q_j k`.
   The k length is `L=R/a~RK/Q`; at `R~Q`, `L~K`.
4. Opened the j-square:
   `q2-q1=Delta a`, `b2-b1=Delta r`, and
   `q2 b1-q1 b2=N Delta`.
5. Defined mean square `M_R=sum_{a,r}|S(a,r)|^2`.
   - diagonal `O(ARK N^o)`;
   - trivial full square `O(ARK^2 N^o)`;
   - any `M_R<<ARK^(2-delta)` gives by Cauchy physical
     `HQR K^(-delta/2)`;
   - at `R~Q`, this is `Q^2H K^(-delta/2)`.
6. Opened both actual semiprime entries:
   `b1=p1t1`, `b2=p2t1'`, obtaining
   `q2 p1t1-q1 p2t1'=N Delta` together with the two difference constraints.
7. Strict M1 factor sizes give `P<Q^(2/3-o(1))`; from `PT1=QK`,
   `T1/K=Q/P>Q^(1/3-o(1))`. Hence `L<=K<T1` and fixed-t1 divisibility has at most one k on the primitive factor face.
8. Audited the Möbius-BDH near miss: without beta, c sweeps reduced q residues modulo a; with beta, the q-dependent semiprime progression weight blocks direct BDH, and Cauchy restores the critical diagonal.
9. Reused G533 BC exponent exactly:
   `Delta_BC=(22 upsilon-1)/20`, endpoints `3/28,2/15`.
   A pure K^-theta repair of the existing BC estimate needs theta >3/4 to 4/5 even when K=H; smaller K is worse.
10. Primary-source audit found no literal current theorem with the required coefficient slots / varying-modulus geometry.
11. Formulated the new minimal theorem target (549.38) and equivalent factorized offdiagonal (549.41).

## Checker

Created `outputs/G549/high_quotient_check.ps1` using PowerShell only.

It checks 828 finite affine examples plus the exact scale/exponent identities. Current status:

`G549 PowerShell exact algebra/exponent checks: PASS`.

## Finalization to perform

- write/final-review `RESULT.md` and this `TRACE.md`;
- run the PowerShell checker again;
- validate UTF-8 / artifact list with PowerShell;
- mark `RESULT.md` read-only;
- compute SHA-256 via `Get-FileHash` and write `RESULT.sha256`;
- verify frozen hash again;
- close MCP Goal session;
- registry completion remains deferred because the requested dispatch is unknown and Python LWS CLI is prohibited.

Goldbach remains OPEN.

## Frozen result

RESULT.md frozen read-only.
SHA-256: `4f2038a59bc0c364cac8f5d8ac2af47ff9cc9d3b3f44a5e0b0d83ff6092a4db3`

Registry completion: DEFERRED because `goldbach-g549-260830` is not registered and this task forbids the Python LWS CLI. MCP Goal/session finalization is used instead.

