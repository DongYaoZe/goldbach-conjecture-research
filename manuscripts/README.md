# Goldbach 三篇 LaTeX 论文（2026-09-07 更新）

数学前线：Route448 / U85。受限表示的系数点：Route447。
本次整理既有成果并修订论文，没有新增任务批次，也未声称完成哥德巴赫证明。

| 稿件 | 阅读入口 | 本次内容 |
|---|---|---|
| 总述 | [goldbach_exploration_2026/main.tex](goldbach_exploration_2026/main.tex) | 同步受限指数、U85、A 系列组件、修正与开放目标 |
| 受限表示 | [restricted_goldbach_2026/main.tex](restricted_goldbach_2026/main.tex) | 0.7509823；两个不相交增益区域；固定缩量损失；精确证书；明确解析输入 |
| 结构性结果 | [structural_goldbach_barriers_2026/main.tex](structural_goldbach_barriers_2026/main.tex) | U85 完整块公式和求和恢复；缓冲 Vaughan；taper 二次矩；Möbius 加性引理；其他分支 |

受限表示是依赖正文 (T1)–(T4) 及所引外部定理的推论。
其系数余量至少为 1.566396678513606195 × 10⁻⁶。
U85 从明确的固定 atom 输入得到低导子二次型删除；高导子真实系数协方差仍开放。

每篇以自身目录内的 main.tex 为入口。总述包含 u1_current.tex；
结构性论文包含 u1_conductor_blocks.tex 与 additional_results.tex。
复制源码时请保留这些同目录文件。

- [本次修订说明](REVISION_NOTES_2026-09-07.md)
- [静态核对报告](STATIC_CHECK_REPORT_2026-09-07.md)
- [本次结果目录](PROJECT_THEOREM_CATALOG_2026-09-07.md)
- [开放定理接口](PROJECT_OPEN_THEOREM_TARGETS_2026-09-07.md)
- [旧稿备份](archive_2026-09-03/ARCHIVE_NOTICE.md)
- [研究来源与已有证书](evidence_2026-09-07/README.md)

沿用用户要求：本次未调用 TeX 编译器，未生成或验证排版后的 PDF。
静态检查不等于编译成功或全证明链独立验收。
