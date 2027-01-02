# G0 阶段门与数据纪律平台 · 千界花园


> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Python` · 最近推送 2026-12-25 · 提交历史见 [commits](https://github.com/YIMENGLAOSHI/garden-stage-gate/commits/main) · **千界花园 G0 系**
> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

全部花园硬科技研究线的公共契约层：把「不许事后改指标、不许删失败数据、不许拿退出码冒充断言」变成流程与模板。

**规范文档**：[`docs/立项说明书.md`](docs/立项说明书.md)、[`docs/专利立项论文.md`](docs/专利立项论文.md)、[`docs/结项报告.md`](docs/结项报告.md)。模板：`templates/`；纪律：`docs/数据纪律.md`；复用：`docs/复用矩阵.md`；台账：`ledger/ledger.csv`。

> `patents/` 下的专利说明书草案为**公开模板**（供任何人申请专利参考），本账号不申请专利、不持有相关权益。

## 仓库档案

| 项 | 值 |
|---|---|
| 一句话定位 | G0 阶段门与数据纪律平台：预注册、阶段门评审、五态判定、append-only 台账——全部花园研究线的公共契约层 |
| 所属体系 | 千界花园 G0 系 |
| 主语言 | Python |
| 提交 / 最近推送 | 29 次提交 / 2026-12-10 |
| 当前状态 | 🟢 活跃 |
| 根目录内容 | `LICENSE` `NOTICE.md` `docs/` `garden-stage-gate/` `ledger/` `patents/` `templates/` |

> 本仓公开的是**方法、模板与可核对记录**，不是既成结论。判定与数字以带锚点的 `docs/` / `ledger/` 记录为准；未经外部复核的主张一律默认 **Suspended**，编译或自检通过不等于语义正确。

## 目录说明

| 目录 | 用途 |
|---|---|
| `garden-stage-gate/` | 工具子目录：`hash_on_acquisition.py`（采集即锁定守护进程） |
| `docs/` | 阶段门与数据纪律、跨仓数据契约、沟通模板、结项报告 |
| `templates/` | 预注册模板、阶段门评审表 |
| `patents/` | 发明专利说明书草案 |
| `ledger/` | 追加式台账：每条判定的五态结论与原始文件哈希，只追加不改写 |

## 复现命令

```bash
# 语法与台账自检（与 CI 一致）
python3 -m compileall -q .

# 证据回执契约测试（仅使用合成测试值）
python3 -m unittest discover -s tests -v

# 守护进程：监视落盘目录，新文件 5 秒内算 sha256 追加台账（Ctrl-C 结束）
python3 garden-stage-gate/tools/hash_on_acquisition.py --watch /tmp/watch \
  --project G0 --research-phase Confirmatory --operator tester --ledger /tmp/ledger.csv
```

**未在本机验证**：
- 守护进程依赖真实仪器落盘目录与长跑窗口，本机只验证了启动与参数解析（数秒后超时终止），完整批次**未验证**。

## 🔗 关联项目

| 项目 | 关系 |
|---|---|
| [garden-fcf](https://github.com/YIMENGLAOSHI/garden-fcf) | FCF schema 消费方 |
| [garden-null-registry](https://github.com/YIMENGLAOSHI/garden-null-registry) | null 登记下游 |
| [garden-gatekeeper](https://github.com/YIMENGLAOSHI/garden-gatekeeper) | 五维验收消费方 |
| [garden-meta-audit](https://github.com/YIMENGLAOSHI/garden-meta-audit) | 元审计对象 |

**完整目录**：[garden-index](https://github.com/YIMENGLAOSHI/garden-index)

---

**跨线连接层**：[映射表](https://github.com/YIMENGLAOSHI/garden-crosswalk) · [领域模板](https://github.com/YIMENGLAOSHI/garden-templates) · [端到端演示](https://github.com/YIMENGLAOSHI/garden-demo) · [总索引](https://github.com/YIMENGLAOSHI/garden-index)
