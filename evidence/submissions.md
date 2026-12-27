# 提交台账（ref 是 Kaggle 给的编号，改不了；下面这列"代号"才是人看的）

> 规矩：以后每条提交的说明都写成 `[代号] 一句话说明 | 关键改动 | 预期`，
> 这样在 Kaggle 的 My Submissions 页面和本地台账里都能一眼认出来。

| 代号 | ref | kernel（notebook） | 一句话说明 | 关键改动 | LB |
|---|---|---|---|---|---|
| **C1** | 58058356 | `weywuy/ntl-0672-pin` | 0.672 钉池复现 | 公开池按 `id<ntlop_279271` 钉回 v13（190,588 行） | 0.667 |
| **B1** | 58056961 | `weywuy/ntl-fast-ours` | 快栈 + 自训成员 | 加入自训 LoRA24（OOF 0.4805，w=0.8） | **ERROR**（隐藏集重跑报错） |
| **A2** | 58046534 | `weywuy/ntl-fast-offs` | 快栈 + 偏置 | ATLAS 1200s + 学到的每类偏置 | 0.633 |
| **A1** | 58046529 | `weywuy/ntl-fast-base` | 快栈基准 | ATLAS 1200s，无偏置 | **0.666** ← 当前最好 |
| **O1** | 58039702 | `weywuy/ntl-fork-offsets` | 完整栈 + 偏置 | OOF 学到的每类偏置 | 0.632 |
| **D1** | 58004828 | `weywuy/ntl-fork-0667` | 对照重跑 | 同代码再跑一遍，测确定性 | 0.663 |
| **P1** | 58004740 | `weywuy/ntl-fork-prior` | 先验校正 | tau=0.5 往均匀先验推 | 0.663 |
| **G1** | 58004727 | `weywuy/ntl-fork-post` | 结构后处理 | em-dash 守卫 + 稠密簇匈牙利 | 0.659 |
| **F2** | 57991137 | `weywuy/push_fork0668` | 修复版 fork | pathlib 修复 + 批次钉死 + 开放池提示行 | 0.659 |
| **H1** | 57986583 | `weywuy/ntl-fork-hung` | 聚类匈牙利 | perpassage=0 + 每 prompt 强制一对一 | 0.519 |
| **T2** | 57970843 | `weywuy/ntl-v2-pool-tfidf` | TF-IDF 基线 v2 | 12.4 万段公开语料 + TF-IDF/SVC | 0.401 |
| **F1** | 57969729 | `weywuy/ntl-fork-0667` | 社区栈首个 fork | 照抄公开 0.667 pairwise verifier 栈 | 0.663 |

## 下一步要用的代号

| 代号 | 计划 | 预期 |
|---|---|---|
| **C2** | `ntl-0669-ac`（58072236）：别人验证过的 0.669 栈原样 | 0.669 |
| **C5** | 58077092 | `ntl-0672-pinfast` | 0.672 钉池栈 + ATLAS 1200s | 砍 ATLAS 预算 | **0.669** |
| **C6** | `ntl-0672-ours6b`：0.672 栈 + 6-adapter 自训成员 + q14v5 bs4 + expandable_segments | 0.671 |
| **C7** | `ntl-0669-fast`：C2 的 0.669 栈 + ATLAS 1200s | 0.671 |
| **C8** | `ntl-0673-pub`：绕过 Decoy Fallback 的全公开 0.673 方案 | 0.673 |
| **C9** | `ntl-0673-fast`：0.673 栈 + ATLAS 1200s | **0.672**（反而降了） |
| **C10** | `ntl-0677`：社区声称 0.677 的全公开版 | **0.673**（未复现） |
| **C11** | `ntl-0673-pin`：0.673 栈 + 池钉回 190,588 行 | **0.673**（无变化） |
| **C13** | `ntl-0680-fix`：alexchilton 的 0.680 全公开版 + 路径按我们账号重写 | **0.680** ← 当前最好 |
| **C14** | `ntl-0680-pin60`：C13 + 原生专家权 0.4→0.6 | **0.674**（反而降 0.006） |
| **C15** | `ntl-0680-pin50`：C13 + 原生专家权 0.4→0.5 | **0.679**（略低，噪声内） |
| **C16** | `ntl-0680-pin30`：C13 + 原生专家权 0.4→0.3 | **0.674**（也降） |
| **C17** | `ntl-own682`：自有栈 + GSQ 12% + sinkhorn 目标 0.50 | 0.682 |
| **C18** | `ntl-own683`：C17 + ATLAS 10%→15% | 0.683 |
| **C19** | `ntl-own684`：GSQ 18% + mix 50% | **重跑失败**（三个同因） |
| **C20** | `ntl-own-gsq06`：C13 + GSQ 3%→6% | **0.681**（+0.001，社区结论复现） |
| **C21** | `ntl-own-mix50`：C13 + sinkhorn 目标 0.50（单变量） | **0.678**（单独改有害 −0.002） |
| **C22** | `ntl-0684`：社区 0.684 全公开栈（glob 自适应路径，删掉 legacy v1 适配器 + 72/28 双 LoRA） | **0.684** ← 当前最好 |
| **C23** | `ntl-0684-gsq06`：0.684 栈 + GSQ 3%→6% | **0.682**（叠加失效 −0.002） |
| **C24** | `ntl-0684-noq25`：0.684 栈删掉 q25_14 | **0.680**（−0.004 → **q25_14 有贡献，保留**） |
| **C3** | `ntl-fast-pin`（58072249）：自己栈 + 池钉死 | 0.667–0.668 |
| **M2** | 6-adapter bagging 成员 | 成员 OOF +0.01 |
| **M3** | 配对损失成员（若 OOF 有效） | 待定 |

> 2026-11-08 08:02：C8 出分 **0.673**，排名 169/5062（前 3.3%），进入银牌区。| **C25** | `ntl-0684-nodeb`：0.684 栈删掉 `deb`（DeBERTa） | **0.674**（−0.010 → **deb 是最有价值的成员**） || **C26** | `ntl-0684-sink20`：sinkhorn 0.30→0.20 | **0.679**（减平衡也掉） || **C27** | `ntl-0684-deb15`：deb 权重 1.0→1.5 | **0.684**（无变化） |
| **C28** | `ntl-0684-comp25`：互补栈 0.15→0.25 | **0.684**（无变化） |
| **C29** | `ntl-0687`：排版族内残差（0.687 公开方案） | **0.687 复现成功** ✅ |
| **C30** | `ntl-0694`：lightningv08 的 **已验证 0.694**（José Padilla 0.689 基础 + **GLM-5.3 / Flash 真实似然重排**，GLM 族内约束） | 目标 0.694 || **C31** | `ntl-0694-cov10`：覆盖 20%→10% | **0.684**（−0.007 → **覆盖确实是瓶颈**） |
| **C32** | `ntl-0694-cov30`：覆盖 30% + 170k | **0.690**（比 20% 略低 → **曲线在 20% 见顶**） || **C33** | `ntl-0694-baseonly`：覆盖 0.01 → 触发 `fallback_s10` 分支，**只测基线**（诊断 0.694 差距是否在基座） | 诊断 || **C34** | `ntl-0694-typo`：在 0.691 管道的 final-logits 上**先做排版族内残差**（0.687 的方法），再跑 GLM 似然重排 | 目标 0.692+ || **C35** | `ntl-0700`：0.700 版（160k 预算） | **无分数**（评分重跑失败，疑似 9h 超时） || **C36** | `ntl-0700-fast`：0.700 版 + 提吞吐 | **0.688**（无提升，噪声内） || **C37.1-3** | `ntl-0694` v2 重复 3 次 | **三次全部无分数**（同一 kernel 曾得 0.691，说明评分环境变慢、撞 9h 墙） || **C38** | `ntl-0701`：0.701 全公开版 | **0.701 ✅ 精确复现**（+0.010，当前最好） || **C39** | `ntl-0702`：0.702 + Open Pool 同族专家 | **0.691**（−0.010，噪声下沿；专家未显效） || **C40.1-2** | `ntl-0701` 重复 2 次 | **两次都 0.701**（与 C38 完全相同）→ **固定预算流程是确定性的，重复提交无意义** || **C41** | `auto-...apex-style-15`：Apex 15% + GLM + 27B LoRA | **0.702**（+0.001） || **C42** | `auto-...glm-fable-routing`：GLM Fable 路由 + 27B LoRA | **0.702**（与 C41 同分） || **C43** | `auto-asteriospa-0-704-...` | **未提交成功**：是**分析型 notebook**（输出里无 submission.parquet）→ 400 报错 || **C44** | `auto-areebbb-0-704-fingerprint-sibling`：指纹 + 同族专家 | **0.703**（当前最好，+0.001） || **C45** | `auto-omerfarukm-0-706-...`：256-token 似然 | **0.706 ✅ 当前最好**（+0.003，银牌区内） || **C46** | `auto-sanpier-0-709-...`：320-token 似然 | **0.709 ✅ 当前最好**（+0.003） || **C47** | `auto-areebbb-0-711-who-wrote-it`：0.711「Who Wrote It?」 | **0.711 ✅ 当前最好**（+0.002） || **C48** | `auto-areebbb-0-716-who-wrote-it`：0.716 | **无分数**（8h 后失败，疑似超时/缺源降级） || **C49** | `auto-asteriospa-0-717-...`：0.717「Which LLMs Look Alike」 | **0.717 ✅ 当前最好**（+0.006，前 1.6%） || **C50** | `auto-areebbb-0-719-...`：保留 GLM→Fable 修正 | **0.718 ✅ 当前最好**（公开称 0.719，我们 0.718） || **C51** | `ntl-0719-fable-soft`：我改的阈值 (.25/.20) | **0.718**（与基线同分 → **放宽阈值无收益**） || **C52** | `auto-...0-720-preserve-glm-to-fable-corr`：0.720 版 | **0.717**（低于预期，比公开低 0.003） || **C53** | `auto-zayd88903-0-721-name-that-llm`：0.721 版 | **无分数**（9h 后失败，疑似超时/缺源） || **C54** | `auto-areebbb-0-728-the-model-lineup`：0.728 版 | **0.728 ✅ 完全复现**（+0.010，名次 393/7284，5.4%） ||... (line truncated to 2000 chars)
| **C58** | `ntl-0729-lineup-clean`：同样 clean 版（areebbb 0.729 the-model-lineup），双保险 | **0.729 ✅ SAFE** || **C59** | `ntl-0730-option2-nocorr`：另一条 clean 线（option2 fork 0.730 no-corr），**已提交 59285607** || **C60** | `ntl-0731-r47b-clean`：**0.731**（kouxiang R47b native-first + collision），无镜像 | **0.721**（低于 0.730，弃用） |
| **C61** | `ntl-0731-amanatar-clean`：**0.731+**（amanatar upgraded SOTA），无镜像 | **0.723**（低于 0.730，弃用） || **C62** | `own-lr102`：**我们自己的第一条管线**（char TF-IDF + LR + 分组 CV + 组内匈牙利分配），无任何外部权重 | 学习用，不追分 || **C63** | `ntl-0730-kozy-clean`：kozyappa「0.730 GLM Queue Ramp + Curly-Free」（无 jamesliebel 镜像） | **0.722**（低于 0.730）→ 弃用 || **C65** | `auto-shoryakuma-ntl-rebuild-kozykappa-0-731exp-c`：shoryakumarmishra 的 kozy 重建（署名原始作者） | **已提交 59525493** || **C66** | `auto-romanrozen-icefire-v4-the-0-734-stack-mirro`：romanrozen 的 0.734 镜像栈 | **0.733**（折 0.001） |
| **C67** | `ntl-0733-clean`：alexchilton 0.733（修了 model_sources） | **0.734 ✅ 反超声明分** |
| **C68** | `auto-areebbb-0-735-the-model-lineup` | **0.735** |
| **C69** | `auto-kozykappa-ntl-atlas-pair-review-0-737-base`（13 dataset + 1 kernel + 20 model） | **0.737 ✅ 当前最好，第 158 名 / top 1.7%** |
| **C73** | `auto-lightningv-0-743-qwen3-8-27b-kimi-paired-at`（Qwen3.8-27B + Kimi + Paired ATLAS） | **0.743 ✅ 当前最好，第 295 名 / top 3.0%** |
| **C74** | `auto-joey1d-ntl-auto-fork-0-744-every-model`（dennis6886 V42：ATLAS 权重 0.40→0.44） | **0.744 ✅ 当前最好，第 513 名 / top 5.1%（铜区边缘）** |
| **C76** | `auto-katsudonch-road-to-229th-silver-0-748-ntl-v`（声称 0.748） | **0.752（超预期）** |
| **C77** | `auto-cosmorin-0-747-ntl-what-failed-public-exa` | **0.747** |
| **C75** | `ntl-0752-zehao-v44`（声称 0.752） | ❌ 超时（runtime exceeded） |
| **C78** | `ntl-0754-areebbb`（areebbb 0.754 every-model-fingerprint） | **0.754 ✅ 当前最好，第 403 名 / top 3.9%（银区）** |
| **C79** | `ntl-0754plus-ozertuu`（ozertuu 0.754+ Dual-SVC Residual） | ❌ 超时（runtime exceeded） |
| **C80** | `ntl-0755-wellkilo`（wellkilo 0.755 Cross-Family ATLAS） | **0.755 ✅ 新最好，第 278 名 / top 2.6%（银区）** |
| **C81** | `ntl-0755-areebbb`（areebbb 0.755 Who Wrote It，基于 lightningv08 V22 0.756） | **0.756 ✅ 新最好（第 323 名 / top 3.0%，银区）** |
| **C82** | `auto-maratsarat-0-756-line-qwen3-8-27b-flash-mor`（maratsaratov 0.756） | ❌ 超时 |
| **C83** | `auto-gatewood-how-to-hit-0-757-ntl-flash-gate`（gatewood 0.757 Flash Gate Exact Lab） | **0.757 ✅ 新最好，第 474 名 / top 4.3%（银区）** |
| **C84** | `ntl-0758-lightningv`（lightningv08 0.758 Qwen-Kimi-ATLAS-Flash Pairs） | ❌ 重跑报错（unhandled error） |
| **C85** | `auto-wellkilo-...0-758...`（wellkilo 0.758 Kimi+ATLAS+Flash）（v2 关网后） | **0.692（超时→last-good 降级）** |
| **C86** | `ntl-0758plus-ozertuu`（ozertuu 0.758+ Dual-SVC Residual） | 0.733（低于声称） |
| **C87** | `auto-ozertuu-0-766-dual-svc-residual-refineme`（ozertuu 0.766+） | **0.766 ✅ 新最好，第 294 名 / top 2.6%（银区）** |
| **C88** | `auto-youdai0429-0-767-...`（youdai0429 0.767 verified public lab） | **0.767 ✅ 新最好** |
| **C89** | `auto-rahulkrttt-ntl-v20-0-767-...`（rahulkrttty 0.767 verified public lab） | **0.767 ✅ 新最好** |
| **C90** | `auto-gatewood-how-to-hit-0-768-ntl-share-exact`（gatewood 0.768 Share Exact Lab） | **0.746（降级 −0.022）** |
| **C91** | `auto-zhk567-ntl-0-769-three-bi-cluster-mfix`（zhk567 0.769 Three Bi-Cluster Mfix） | **0.768 ✅ 新最好，第 674 名 / top 5.9%** |
| **C92** | `auto-areebbb-0-773-who-wrote-it`（areebbb 0.773 Who Wrote It） | ❌ 重跑报错（unhandled error） |
| **C93** | `auto-gatewood-how-to-hit-0-773-ntl-four-reader` v3（路径修好后） | **0.774 ✅ 新最好，第 689 名 / top 5.9%** |
| **C94** | `auto-lightningv-0-776-bi-cluster-gemma-4-qwen3-8`（lightningv08 0.776） | ❌ 评分重跑超出允许运行时间（exceeded allowed runtime） |
| **C95** | `auto-youdai0429-0-776-ntl-verified-public-lab`（youdai0429 0.776） | **0.775 ✅ 新最好，第 673 名 / top 5.8%** |
| **C96** | `auto-youdai0429-0-776-...` v1 **重复提交 1**（同一版本，测重跑方差） | **0.775**（与 C95 同分） |
| **C97** | `auto-gatewood-how-to-hit-0-773-...` v3 **重复提交 1** | **0.774**（与 C93 同分） |
| **C98** | `auto-youdai0429-0-776-...` v1 **重复提交 2** | ❌ 超出允许运行时间（runtime exceeded） |
| **C99** | `auto-posuto-ntllm-0808-v16-mutual-split18`（公开称 0.808） | PENDING（ref 60523826，2026-12-27 08:02 提交） |
| **C100** | `auto-posuto-ntllm-0807-v16-qwen-quality-cap6`（公开称 0.807） | PENDING（ref 60523875） |
| **C101** | `auto-posuto-ntllm-0806-v16-mutual-hungarian`（公开称 0.806） | PENDING（ref 60523885） |
| **C102** | `auto-posuto-ntllm-0811-verified775-four-weq`（公开称 0.811） | PENDING（ref 60530095，2026-12-27 09:48 提交） |
| **C103** | `auto-posuto-ntllm-0814-four-wcal-glm060`（公开称 0.814） | PENDING（ref 60532310，2026-12-27 10:51 提交；当日额度 5/5） |
