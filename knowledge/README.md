# 经验库使用说明

本目录是 [kaggle-engineering-notes](https://github.com/k1ngW/kaggle-engineering-notes) 的核心：把 Kaggle 实践中的判断、证据、复盘与工程解构，组织成**可检索、可验证、可反驳、可执行**的知识。

## 四层 + 方法

1. **原始证据**：`evidence/submissions.md`、`evidence/experiments.md`、提交 ref、Kaggle URL。
2. **cases/**：一次复盘 = 背景 + 当时判断 + 实际结果 + 归因 + 反事实 + 关联教训（C001–C004）。
3. **lessons/**：原子教训 = 可判断真假的陈述 + 证据 + 适用/不适用边界 + 决策动作 + 状态（L001–L009）。
4. **playbooks/**：可执行流程 = 触发条件 + 步骤 + 准入门槛 + 停止条件（P01–P03）。
5. **anatomy/**：工程解构 = 源码模块地图、版本差异、数据流、待核实问题与可验证练习（E001）。

自动索引：[index.md](index.md) / [index.json](index.json)。字段规范见 [SCHEMA.md](SCHEMA.md)。

## 目录

```
knowledge/
  README.md
  SCHEMA.md
  index.md / index.json
  lessons/               L001–L009
  cases/                 C001–C004
  playbooks/             P01–P03
  anatomy/               E001
  templates/             新建条目模板
  tools/kb.py            校验 + 重建索引（纯文本，不跑模型）
  tools/unpack_notebook.py  解包 notebook 的压缩代码模块
```

## 收录规则（硬性）

1. **证据可追溯**：lesson 至少一条证据，指向提交 ref、实验台账、文档章节或公开 URL；外部说法标“未验证”。
2. **写清边界**：`applies_when` / `not_applies_when` 必填；没有边界的不升级为 lesson。
3. **状态分档**：verified / falsified / open / retired；单次 +0.001–0.002 在噪声带内，不立为 verified。
4. **不删除旧结论**：有新反证时改状态、追加 `counter_evidence`，保留历史。
5. **原始数据不进库**：全文台账留在 `evidence/`，本库只引用和结论。
6. **工程解构（E）**：必须写清 notebook、source、readability、entrypoint、pipeline_steps、practice_tasks；没验证的标“待核实”。

## 维护

```bash
python knowledge/tools/kb.py validate
python knowledge/tools/kb.py build
```

每条条目用 Markdown + YAML front matter；新增时复制 `templates/` 下对应模板，id 按类型递增（L/C/P/E）。
