# SCHEMA — front matter 字段规范

所有条目为 Markdown + YAML front matter（首行 `---`，第二条 `---` 后是正文）。允许取值如下：

## 通用字段（全部必填）

| 字段 | 类型 | 说明 |
|---|---|---|
| id | string | L001（lesson）、C001（case）、P01（playbook），编号唯一 |
| type | string | lesson / case / playbook / anatomy |
| title | string | 一句话标题 |
| status | string | lesson: verified/falsified/open/retired；case: reviewed/draft；playbook: active/draft/retired；anatomy: analyzed/draft/stale |
| created / updated | date | YYYY-MM-DD |
| tags | list | 小写连字符标签 |
| summary | string | 一句话摘要（≤80字，用于索引） |

## lesson 追加必填

| 字段 | 说明 |
|---|---|
| category | method / validation / engineering / strategy / workflow / meta |
| confidence | high / medium / low |
| competitions | 列表，如 [name-that-llm]；跨比赛写 [cross] |
| claim | 可判断真假的陈述，一句话 |
| applies_when | 适用条件 |
| not_applies_when | 不适用/不应迁移的条件（必填，不得写“无”） |
| evidence | 列表，至少 1 条；每个字符串给出路径/ref + 说明 |
| decision | 下次遇到类似情况具体怎么做 |
| counter_evidence | 可选列表；存在反例/冲突时必须写 |
| related | 可选列表，引用的 lesson/case/playbook id |

## case 追加必填

| 字段 | 说明 |
|---|---|
| competitions | 列表 |
| outcome | 一句话结果 |
| lessons | 列表，关联的 lesson id（至少 1 个） |
| related_playbooks | 可选，playbook id 列表 |

## playbook 追加必填

| 字段 | 说明 |
|---|---|
| trigger | 什么时候触发 |
| scope | 适用于哪类任务 |
| lessons | 列表，关联的 lesson id |

## anatomy 追加必填

| 字段 | 说明 |
|---|---|
| notebook | 原 notebook 的 owner/slug 或本地 fork 路径 |
| source | 解包目录、manifest 或本地版本路径 |
| readability | 代码规模、压缩/解码方式、SHA 校验、解构到哪一层（禁止把未解包写成已理解） |
| entrypoint | 实际入口与调用链 |
| pipeline_steps | 非空列表，按执行顺序描述主要阶段 |
| practice_tasks | 非空列表，至少包含 1 个可验证的小复写/练习 |
| lessons | 非空列表，关联 lesson id |

## 噪声与置信度约定

- 有本账号实测 LB（或确定性 verifier）支持 → confidence 可 high；只有 OOF/CV → 最高 medium；只有他人声称/标题 → open/low。
- verified 至少满足：本账号 LB 复现、或多次一致、或确定性验证（量子 verifier）。
- 同一代码/版本重跑的方差以作者口径 ±0.002 为参考；2026-12-26 用户决定不再专做重跑方差实验，记录在 case/lesson 中。

## 校验

`python knowledge/tools/kb.py validate` 会检查必填字段、id 前缀、取值、证据非空、关联 id 是否存在、日期格式。
