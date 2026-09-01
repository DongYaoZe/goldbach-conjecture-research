# Goldbach conjecture research notebook

This is a private, adversarial research notebook for experiments around the binary Goldbach conjecture. **The conjecture remains open.** Nothing in this repository should be read as a proof claim unless the relevant component is explicitly marked hostile-certified and its dependencies are satisfied.

## Maintained entry points

- `00_RESEARCH_PROTOCOL.md` 闂?fixed-target/adversarial proof discipline.
- `synthesis/PARENT_ROUTE_380_wave32_maintained_frontier.md` 闂?current maintained frontier after full Wave26 G618闂傚倸鍊搁崐鎼佸磹閹间礁纾归柟闂寸绾惧綊鏌熼梻瀵割槮缁炬儳缍婇弻锝夊箣閿濆憛鎾绘煕閵堝懎顏柡灞剧洴椤㈡洟鏁愰崱娆樻К缂備胶鍋撻崕鎶解€﹂悜钘夎摕闁哄洨鍠撶粻楣冩煟閹伴潧澧柣婵囨⒒缁辨帡鎮欓鈧崝銈嗙箾绾绡€鐎殿喖顭烽幃銏ゆ惞閸︻叏绱叉繝纰樻閸ㄩ潧顩奸妸鈺佺濠电姴娲﹂埛?33 acceptance.
- `tasks/` 闂?child task packets and dispatch prompts.
- `outputs/Gxxx/` 闂?child artifacts (`RESULT.md`, `TRACE.md`, checkers, hashes, source notes).
- `synthesis/` 闂?parent integrations and route maps.
- `audit/` 闂?finite checks and activity/audit utilities.
- `claims/` 闂?structured correction/claim notes.
- `literature/` 闂?local primary-source cache; retained on disk but ignored by Git.

## Repository policy

The repository versions research-facing text, code, ledgers, and result hashes. Large downloaded/rendered primary-source caches under `outputs/` are intentionally kept local and ignored by Git. They are not deleted; provenance is preserved in the corresponding result/trace/source manifests.

Child outputs are append-only in spirit. Do not rewrite a frozen `RESULT.md`; supersede it with a later parent synthesis or a new child result. Blind-audit fences in task packets are part of the research record.

## Current status

Goldbach remains **OPEN**. The maintained frontier isolates hostile-certified component deletions, repaired negative certificates, one-child candidates, and live fixed-target theorem deficits; see Route380 for the current distinction.
