# A019 TRACE

- 启动：仅按任务包审 Route443 旧层全第二素数区间、slot assignment 与 Lichtman Proposition 5.2 四条指数条件；未读本批其他 A 结果。
- 必读材料：读取 `SOURCE_TRANSFER.md` §1、§4--5；`LICHTMAN_PROJECT.md` 的 G853 §2、§5；`PRIMARY_SOURCE_MAP.md` 的 Lichtman 入口。
- 原文核验：从 `literature/lichtman_2309.08522_source.tar` 内存读取 `primesAPGold2.tex`，未解压覆盖。核对 Definition 1.3 的 `Q_i>=1`、Type-II 范围 `x^ε<=U<=x^(1/3+ε)`，以及 Proposition 5.2 (`proposition:MainProp`) 的四个条件。
- 旧层计算：写 `d=θ(s)-λ-s`, `A=ν-2ε`, `C=d-ν+2ε`。按 `A>=C` 放 slot 1、否则 slot 3。因本 strip 上 `θ(s)=(1+s)/2`，精确得到承载 `p` 后的统一剩余 exponent `>3/40-10ε=0.074999999`。
- medium 域检查：取 G853 repaired range `4ε<=ν<=1/3-4ε`，得到 `A_min=2ε`，旧层 `C_min=29/300-14ε>0`，故 full `1/20<=v<s` 的固定数组容量成立。
- 原始 ν 下端：literal source 允许到 `ν=ε`；此时项目 fixed split 给 `A=-ε`，不能作为 Definition 1.3 cap。`Q1=1` unit endpoint 可单独处理，但在 `ν↓ε` 没有统一正 exponent reserve；因此不能把 G853 后的 fixed-reserve 结论无条件扩成 source ν 全域。
- 四条件：代入后相对原文 RHS 的保证 gap 依次为 `ε,28ε,22ε,247ε/8`；分别由 anatomy 三条 affine 上界控制，全部严格正确。
- improved `t=s+v`：四条 source inequalities 仍成立，但 factor cap 另需 `C=θ(t)-t-ν-18ε>=0`。全 medium ν 统一可用只到 `t<=107/480-(28/5)ε≈0.2229166661067`，而 full strip 可到 `t<0.28`；因此 improved 与 old 适用域必须分开。
- 最终：`RESULT.md` 已改为 `交付状态：FINAL`。数学状态为 conditional pass / scope correction required；最小后继仅需核对 Route443 caller 是否强制继承 `ν>=4ε` 且 improved cells 留 `C>0` fixed margin。
