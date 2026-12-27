# Kaggle 工程笔记 · name-that-llm 0.30 → 0.775 的方法与工程复盘

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![validate](https://github.com/k1ngW/kaggle-engineering-notes/actions/workflows/validate.yml/badge.svg)](https://github.com/k1ngW/kaggle-engineering-notes/actions/workflows/validate.yml)

> 一份可检索、可验证、可复用的 Kaggle 工程经验库：从 0.30 的自建基线，到 0.775 的公开方案复现，再到 0.8x 前沿方案的源码解构（记录日期 2026-12-27，比赛仍在进行）。

## 三个数字

| | | |
|:---:|---|---|
| **0.2993** | **0.775** | **52** |
| 自建零外部依赖基线的分组 CV balanced accuracy | 复现公开方案达到的 LB（2026-12-26，约 top 7%） | 从 V16 0814 notebook 解包出的模块数（661,783 字符代码） |

## 能直接读什么

| 入口 | 内容 |
|---|---|
| [0.663→0.814 思路改进历程](knowledge/cases/C004.md) | 七个阶段的分数与机制演进、五个认知转折、自研经验边界 |
| [V16 0814 源码解构](knowledge/anatomy/E001.md) | 按职责分桶的 52 模块地图、8h40 进程守卫与快照恢复、0811→0814 的精确 diff |
| [经验库索引](knowledge/index.md) | 9 条原子教训、4 个复盘、3 个可执行流程、1 份工程解构 |
| [前沿拆解 0.724→0.792](https://github.com/k1ngW/ntl-own-baseline/blob/master/docs/frontier_anatomy.md) | 29 步公开前沿的机制、噪声、复现失败分类与操作协议 |

## 五条最值得带走的结论

1. **证据源决定天花板**：同一份文本，看表层风格只能到 0.30；用候选模型自身的 token 似然，公开方案能到 0.73+。
2. **加新证据通道 > 去混淆 > 加约束 > 调权重**：公开前沿里 ≥0.003 的跳基本都来自前两类；权重/后处理微调多在 ±0.002 噪声内。
3. **先审计基座**：缺私有数据集会触发 Decoy Fallback 静默封顶（0.666）；数据池版本没钉住会差 0.006。基座未验证，自研结论全作废。
4. **验证按 prompt 分组**：同一 prompt 的 18 条样本高度同源；随机 K 折会严重高估。OOF 只能做相对比较，标题声称分要实测确认。
5. **fork 跑通 ≠ 工程能力**：源码要解包、画数据流、复写核心组件、做单旋钮改造并留档，才能变成自己的东西。

## 仓库导航

```
knowledge/
  index.md / index.json   自动生成的经验索引
  lessons/                原子教训（L001–L009）
  cases/                  复盘（C001–C004）
  playbooks/              执行流程（P01–P03）
  anatomy/                源码解构（E001）
  templates/              新条目模板
  tools/kb.py             校验 + 重建索引
  tools/unpack_notebook.py 解包 %%writefile / base85+lzma 模块
evidence/                 提交台账与实验台账快照
tests/                    对解包器和知识库校验器的单元测试
.github/workflows/        CI：每次 push 校验知识库并跑测试
```

## 本地使用

需要 Python 3.10+ 与 PyYAML：

```bash
python knowledge/tools/kb.py validate
python knowledge/tools/kb.py build
python -m unittest discover -s tests -v
python knowledge/tools/unpack_notebook.py <notebook.ipynb> <out_dir>
```

## 边界与致谢

- 本项目是对 **公开 Kaggle notebook / 公开方案的复现与工程分析**，原作者署名与来源见各 notebook 与本仓库文档；**不包含第三方源码分发**。
- 0.775 为本账号实测最好分；更高公开分与在评结果不计入实测成绩。比赛尚未结束，分数以 Kaggle 最终榜单为准。
- 本仓库聚焦“思路改进历程、工程解构、复盘与可复用流程”，不是比赛提交专用仓库；可复跑基线与长文见 [ntl-own-baseline](https://github.com/k1ngW/ntl-own-baseline)。

相关链接：[Kaggle](https://www.kaggle.com/weywuy) · [ntl-own-baseline](https://github.com/k1ngW/ntl-own-baseline) · [Kaggle Projects](https://github.com/k1ngW/kaoyan-kaggle-projects) · [GitHub Profile](https://github.com/k1ngW)
