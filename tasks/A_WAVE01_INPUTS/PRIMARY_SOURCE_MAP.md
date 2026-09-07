# 本批引用入口

原件路径均相对于项目根目录。这里只提供入口，不表示本批重新认证了引用论文。只读任务指定的一个定理/章节，避免全面搜索。

## 本地已有源文件

- Irving, Average Bounds for Kloosterman Sums Over Primes, arXiv:1301.6372：
  outputs/G483/sources/irving-src/kloost_paper2.tex
  核查 Type I lemma / Vaughan ranges；原论文入口 https://arxiv.org/abs/1301.6372 。
- Blomer–Pascadi, Bilinear forms with Kloosterman sums via quadratic characters, arXiv:2607.24311：
  literature/blomer_pascadi_2607.24311/main.tex
  按任务只选一个定理；不要将 support cardinality 当 additive interval length。
- Lichtman, arXiv:2309.08522v1：
  literature/lichtman_2309.08522_source.tar
  归档中 primesAPGold2.tex；Definition 1.3、Proposition 5.2、§6.1 modified sieve weights。
  原文入口 https://arxiv.org/html/2309.08522v1 。
  如需取 TeX，用 Python tarfile.open(...).getmembers() 定位名称，再 extractfile(...).read().decode(...)；只读，不解压覆盖共享目录。必要摘录只写自己的 outputs/Axxx。

## 两项在线源定理

- V. Kumar Murty, The Barban–Vehov Theorem in Arithmetic Progressions, Hardy–Ramanujan Journal 41 (2018), 157–171：
  https://hrj.episciences.org/5118/pdf
  重点是 Proposition 2.4；Graham 原始全前缀结论入口在该文引言和参考文献。上轮没有成功取得 Graham 原始 PDF，不可据此说原文已核查。
- Sebastian Zuniga Alterman, On a logarithmic sum related to the Selberg sieve, arXiv:2005.04280v6：
  https://arxiv.org/pdf/2005.04280
  本轮有关 Theorem 1 和 Lemma 3.2。
- 普通 Davenport 均匀 Möbius additive estimate 的研究者说明入口：
  https://terrytao.wordpress.com/2021/07/05/quantitative-bounds-for-gowers-uniformity-of-the-mobius-and-von-mangoldt-functions/
  不要求任务重证经典 Davenport 定理；须明确作为外部输入。来源访问最多花约 5 分钟，不能为了下载耗尽本轮。

## 数值程序（只允许审阅/复制，不在原目录运行会改文件的程序）

- outputs/PARENT_2026-09-05_POSTPEAK/independent_certificate.py
- outputs/PARENT_2026-09-05_POSTPEAK/certificate.json
- outputs/PARENT_2026-09-05_POSTPEAK/rational_corollaries.py
- outputs/PARENT_2026-09-05_POSTPEAK/stronger_point.json
- outputs/PARENT_2026-09-05_SOURCEGATE/rising_repair.py
- outputs/PARENT_2026-09-05_SOURCEGATE/rising_repair.json

上轮独立区间程序有成功运行记录；不是本批的审计结论。若需要运行，把脚本复制到自己的 outputs/Axxx，并检查写出路径。不要安装环境、创建后台作业或校验哈希。
