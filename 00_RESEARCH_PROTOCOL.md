# Goldbach conjecture research protocol

## 当前执行方式（2026-09-06 用户最新指示）
<!-- PARENT_DIRECT_NO_NEW_DISPATCH_2026_09_06 -->

A025–A048 已全部返回并完成有范围的父级验收，记录见 synthesis/PARENT_ROUTE_447_A02_acceptance_and_direct_progress.md。用户本轮明确要求暂不派发新任务，由父会话自己继续推进证明。后续 continue 默认继续父级直接研究；在用户改变此指示前，不创建下一批分发任务，也不启动子代理。

A 系列的一次性 Chat 规则继续保留在 tasks/A_CHAT_RULES.md，供以后用户重新授权手工分发时使用：约18分钟有效研究、15分钟整理、最晚约20分钟完成工具调用，一批最多30项；用户手工粘贴到普通Chat。Work的额度节省仍是调度目标。

只保留必要数学记录。不做 SHA-256 或其他哈希，不做 LWS 注册/绑定/lease/mark-complete、Goal、watchdog、自动分发或续跑。旧第1条共享流水日志和第10–11条旧分发/续跑流程不适用于当前工作。数学严谨性、fixed-target、来源与依赖、独立审计、输出隔离、禁止 Lean/lake 与本机 TeX 编译仍保留。父级只在自己的输出和共享总结中整合，旧子任务结果保持原样。

## Scope

Target: the strong/binary Goldbach conjecture: every even integer N >= 4 is the sum of two primes.

This workspace is a research notebook, not a claim of resolution. Every route must preserve enough provenance to reconstruct what was tried, what assumptions were used, what external theorem was invoked, what failed, and what remains open.

## Hard constraints

1. **Every substantive exploration step leaves a trace.** Record it in `audit/ACTIVITY.jsonl` and, when it produces mathematical content, in a dedicated note under `outputs/`, `claims/`, `experiments/`, `literature/`, `formalization/`, or `synthesis/`.
2. **No local Lean compilation.** Lean source/specification drafts may be written, but commands such as `lake build`, `lake env lean`, `lean`, or other local formalization builds are forbidden in this project because of local memory limits.
3. **No fake proof.** A claimed proof step must be tagged as one of: proved from stated inputs, heuristic, conditional, computationally checked on a finite range, literature-dependent, or unresolved.
4. **Proof claims require adversarial checking.** Any route that appears to prove Goldbach must be assigned to independent checkers before it is promoted from `candidate` to `verified`.
5. **Counterexample claims require exact reproducibility.** Record the integer, primality method, code/version, and an independent verification path.
6. **Literature claims need bibliographic provenance.** Prefer papers/preprints/author pages over tertiary summaries. Record exact theorem numbers or quoted hypotheses when they matter.
7. **Children do not edit shared synthesis files.** Each child owns only `outputs/<task-id>/` (and may create files only there). The parent integrates results.
8. **No destructive workspace operations.** Do not reset/clean/delete other researchers' outputs.
9. **Computational exploration is evidence, not proof of the infinite conjecture.** Its role is to test lemmas, find patterns, falsify candidate inequalities, or verify finite reductions.
10. **25-minute web-turn continuation.** Long child chats should use durable LSM sessions/Goal plans and LWS continuation. A web conversation is a replaceable worker; the task is the durable child record and filesystem output.
11. **Hard browser-window cap: 3 total, including the parent chat; reuse immediately after prompt submission.** Across this Goldbach project, the current parent conversation plus all child ChatGPT windows must total at most three visible Chrome windows, so at most two child windows may be visible while the parent is open. Prefer reusing the same exact child HWND in place rather than opening a new window and later closing the old one. Once LWS has durably fenced the spawn and the prompt has actually been submitted/accepted into a newly created conversation, the frontend window may be immediately navigated/recycled for the next child; **do not wait for that child to bind its Local Shell durable session**. The submitted ChatGPT conversation is expected to continue server-side after navigation. Before reusing or closing a window, still verify its exact current HWND/conversation identity and never replay an ambiguous send; use LWS reconcile/exactly-once state when submission outcome is uncertain.

## Claim status vocabulary

- `heuristic`: plausibility argument only.
- `conditional`: rigorous given explicitly stated unproved assumptions.
- `finite_verified`: exact/computational proof over a finite range.
- `literature`: imported theorem/result with citation, not re-proved here.
- `proved_lemma`: internally checked mathematical lemma with complete argument.
- `candidate_breakthrough`: appears to bridge a known obstruction but has not survived independent review.
- `refuted`: explicit counterexample or logical flaw found.
- `open`: unresolved step.

## Initial imported note

`session001-chat01-Goldbach conjecture.md` is the user's preserved copy of the first exploratory ChatGPT answer. It is treated as an immutable source note. Subsequent work should cite or supersede it rather than silently editing it.
