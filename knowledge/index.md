# 经验库索引（自动生成，请勿手改）

> 由 knowledge/tools/kb.py build 生成；时间 2026-12-27 12:04（本机时区）。
> 条目：lessons 9 / cases 4 / playbooks 3 / anatomy 1。

## Lessons（原子教训）

| ID | 标题 | 状态 / 置信度 | 类别 | 标签 | 摘要 |
|---|---|---|---|---|---|
| [L001](lessons/l001.md) | 杠杆排序：新证据通道 ≫ 去混淆 > 新约束/门控 > 重加权 > 重调参 | verified / high | method | frontier, evidence-channel, deconfounding, lever-order | 公开前沿 ≥0.003 的跳都来自加新证据通道或去混淆；权重/后处理微调多在 ±0.002 噪声内。 |
| [L002](lessons/l002.md) | 先审计基座的真实分数，再做自研增量 | verified / high | engineering | base-audit, decoy, version-pinning, reproducibility | 静默降级、数据集版本漂移和路径错误会把自研信号全部吞掉；先证明基座真跑在目标版本上。 |
| [L003](lessons/l003.md) | 自训成员的价值来自独立信息，不是同配方再训一个 | verified / high | strategy | ensemble, self-training, diversity, lora | 集成成员的边际价值由误差相关度与自身强度共同决定；同族同数据的复制品几乎没有独立增量。 |
| [L004](lessons/l004.md) | 没有目标模型访问、分布也对不齐时，不投入生成训练数据 | verified / high | strategy | data-generation, synthetic-data, feasibility, api-cost | 合成训练数据只有在能调用目标类别模型且版本/分布对齐时才有意义；拿不到最难类，补数据只会补到容易类。 |
| [L005](lessons/l005.md) | 验证协议：prompt 分组 CV + 实测 LB；不拿标题分与小 OOF 差做决策 | verified / high | validation | cv, leakage, noise, lb | 文本多分类必须按 prompt/来源分组切折；OOF 只做相对比较；单次 0.001–0.002 在重跑噪声内不能单独采纳。 |
| [L006](lessons/l006.md) | 单变量、不跨栈迁移：旋钮只在目标栈上生效 | verified / high | validation | ablation, single-variable, non-transfer, tuning | 同一改动在不同栈上符号相反很常见；冻结栈、单变量验证，再谈叠加。 |
| [L007](lessons/l007.md) | 可复现性和运行时间是一等约束 | verified / high | engineering | runtime, timeout, fallback, final-submission | code competition 的方案价值 = 分数 × 重跑存活率；最终两个 final 必须都完整验证过。 |
| [L008](lessons/l008.md) | 复现跑步机：只追公开前沿会随前沿更新而落后 | verified / medium | strategy | frontier, speed, strategy, final-selection | 榜单更新快于复现周期时，只追公开方案最高只能抓到某个时间切片的前沿。 |
| [L009](lessons/l009.md) | fork 跑通 ≠ 工程能力：源码要解包、标注、复写、单旋钮改造 | open / medium | meta | engineering-capability, code-reading, practice, animation | 工程能力以能解构并重写为准，不以 fork 次数或阅读时长计量；必须产出 anatomy 笔记、可运行复写与一次单旋钮改造。 |

## Cases（复盘）

| ID | 标题 | 状态 | 更新 | 教训 | 结果 |
|---|---|---|---|---|---|
| [C001](cases/C001.md) | 0.663–0.684 阶段：为什么自研没有带来分数 | reviewed | 2026-12-27 | L002, L003, L004, L005, L006, L008 | 自研阶段最好 0.684（社区全公开栈）；可见提升主要来自绕开 Decoy Fallback、钉池等工程修复和跟随公开方案，而不是自研方法。 |
| [C002](cases/C002.md) | 数据生成路线复盘：为什么会建议、最后停在哪 | reviewed | 2026-12-27 | L004, L003, L001 | DeepSeek 模仿 pilot 证伪（2.8% vs 随机 5.6%）；真实模型生成只产出 GLM/Qwen/Kimi 小批量，claude/gpt 目标类拿不到；未完成、无 LB 证据。 |
| [C003](cases/C003.md) | posuto V16 六连跳：单栈连续迭代长什么样 | reviewed | 2026-12-27 | L001, L006, L007, L008 | 公开声称 0.805→0.814；我们的 C99–C103 五个 fork 仍在评（截至 2026-12-27 11:35 均 PENDING），实测分待确认。 |
| [C004](cases/C004.md) | 0.663→0.814：从 fork+自研到自动追前沿的思路改进历程 | reviewed | 2026-12-27 | L001, L002, L003, L005, L006, L007, L008 | 实测最好 0.775（C95，2026-12-26）；C99–C103 已于 12-27 提交、公开声称 0.806–0.814，尚未出分。提升主要来自跟随公开前沿与工程修复，自研探索没有产生显著 … |

## Playbooks（流程）

| ID | 标题 | 状态 | 触发 | 教训 |
|---|---|---|---|---|
| [P01](playbooks/P01.md) | 公开前沿跟踪与提交协议 | active | 每 30–60 分钟自适应巡检；每日 08:01 CST 提交触发；出现新的高分公开 notebook 时。 | L002, L005, L007, L008 |
| [P02](playbooks/P02.md) | 自研想法准入与验证闸门 | active | 想在现有栈上改方法、加数据、自训成员、改后处理；或被低 recall/低 OOF 触发想到“补数据”时。 | L001, L002, L003, L004, L005, L006, L007 |
| [P03](playbooks/P03.md) | 源码解构与从零复写训练法 | active | 想把公开前沿方案变成自己的工程能力；或准备在强栈上做自己的增量之前。 | L001, L002, L005, L007, L009 |

## Anatomy（工程解构）

| ID | 标题 | 状态 | Notebook | 入口 | 摘要 |
|---|---|---|---|---|---|
| [E001](anatomy/E001.md) | V16 0814 four-wcal-glm060 源码解构（第一层：模块地图 + 旋钮定位） | analyzed | posuto/ntllm-0814-verified775-four-wcal-glm060 | notebook cell 53 → guard(stage_worker.py, LIMIT=8h40m) → st… | V16 0814 的工程骨架：8h40 进程守卫 + .ready 快照恢复 + 多阶段读器/分组后验/融合/门控。0811→0814 只改了两处数值：四读器权重份额重分配，以及主进程 GLM_AL… |

## 待验证问题

（暂无）
