# 变更记录

对外可见的版本变化。内部审计台账不在此列；数字与口径以 `data/denominator.json` 与图为唯一源。

## v4.1 — 2026-12-05

**首次运行闭环**（此前 clone 下来既没有图也没有 zip，第一条 `verify_graph.py` 命令必然失败）

- 新增 `scripts/get_graph.py`：一条命令下载发布包到 `release/` 并校验 md5；`--check` 只校验不联网、`--force` 重下、`--url` / `--out` 换源换落点。本仓唯一联网的脚本。
- `verify_graph.py` / `verify_matched_rate.py` / `export_views.py` 与 `query.py` 一致，**直接读发布 zip**，默认路径 `release/acd-ffmpeg-n9.1-dev-b357bf8e.zip`；不再需要解压 106 MB。
- 新增 `scripts/_graph_io.py`：共用图加载器（zip / json 双读），四个脚本共用一份实现。
- 缺图报错改为可执行提示：给出 `python scripts/get_graph.py` 与资产直链，不再只是“找不到文件”。
- README 复现章节新增「第 0 步：先取图」；`FULL_GRAPH.md`、`VERIFICATION.md`、`docs/reproduce.md`、`docs/anchors.md`、「30 秒上手」的复算命令同步为默认读 zip。
- 所有下载链接改用 `releases/latest`（资产名不变，后续发版不必再改文档）。

**许可识别**（此前 GitHub 判为 `NOASSERTION`，不显示 License 徽章，合规扫描报 unknown）

- 根 `LICENSE` 改为 **CC BY 4.0 完整法律文本**（18,657 B，verbatim），由 GitHub 正常识别为 `CC-BY-4.0`。
- 新增 `LICENSING.md`：双许可范围表、CC BY 署名条件、为什么根 `LICENSE` 只放 CC BY 4.0、版权主体与第三方说明。
- `LICENSE-CC-BY-4.0.txt` 改为中文说明与指针（不构成正文）；`LICENSE-MIT.txt` 未改，仍是 `scripts/` 的完整 MIT 文本。

**发布一致性**

- 打 tag `v4.1` 与 `main` 对齐（`v4.0` 原地不动——已发布的 tag 不移动，避免读者手里的副本对不上号）。
- 图与资产与 v4.0 **完全相同**：`b357bf8e…` / zip `2545fb57…`，全部数字未变，16 项判据 16/16 PASS。

## v4.0 — 2026-11-24

**发布形态**

- 首个对外版本：报告 `v4.0`、图锚 `b357bf8e`、三栏查看器、`scripts/` 六个脚本（`query.py` 查询 CLI 与 `smoke_test.py` 回归测试为本次新增）。
- 新增只读查询 CLI `scripts/query.py`（`--callees / --callers / --edge / --selfcheck`，纯标准库，直读发布 zip，不必解压）。
- 全图与分母随 Release 分发（zip 5,385,408 B / `2545fb57…`）；git 内永远没有 106 MB 的图。

**口径**

- 术语统一为「多源」（此前出现过"三层 / 六源 / 五路"的写法）；来源四类 = `static` / `runtime` / `asm` / `static-reg`。
- 数值唯一源 = `data/denominator.json`；`docs/caliber.md` 刻意不含数值表。
- 新增 `scripts/verify_matched_rate.py`（互证率 7 条判据，含负例）。
- 引用纪律分三档：可引 / 必须带限定 / 禁止引用，见报告 §10。

**数据**

- 图锚 `b357bf8e`（106,072,639 B）；报告体原锚 `d690c09e` 标记为**不随仓、不随包分发（不对读者开放）**，复核路径见 `docs/anchors.md`。
- 分母换为脱敏分发版（1,955 B / `1da5867b…`），`values` 逐字段未改；审计原件不随包。
- 目标集 `5633cb3a…`（14,375 条）。

**文档与上架准备**

- 新增中文导读 `导读.md`（八节）与英文 `README.en.md` / `GUIDE.en.md`。
- 新增英文版方法文档 `docs/caliber.en.md`（口径与边界全文）与 `docs/faq.en.md`（七问）；两对文档的数字与中文版逐项相同，`smoke_test.py` 有机器门禁。
- 新增英文版报告 `report/ACD-ffmpeg-report-v4.0.en.md`：章节编号、表格、全部数字与中文版逐条对齐（含 §8.3 对账示例已按 §5.1 现行数更新）。
- 新增 `docs/faq.md`（七问，含「查看器为什么只有几百个节点」）、`docs/anchors.md`（双锚点与复核路径）、`CITATION.cff`。
- issue 只开两条通道（数据 / 口径质疑、建图可行性咨询），模板在 `.github/ISSUE_TEMPLATE/`；空白 issue 关闭；**暂不接受 PR**，修改先走 issue。
- `LICENSE-MIT.txt` 版权主体写明为 **小鹏 (Xiao Peng)**；联系邮箱只放在 `CITATION.cff` 的作者字段，许可正文不含邮箱；`LICENSE` 增「署名与版权主体」一节（换成公司名只需改两行）。
- 报告 §6.2.3 / §8.1 标注 `denominator_macro_audit.json` 为审计原件、不随仓分发，不再指向仓里没有的文件。
- 双许可拆分为标准文本：`LICENSE-MIT.txt`（脚本）、`LICENSE-CC-BY-4.0.txt`（文档与数据），`LICENSE` 为索引。

**查看器**

- 中英双语：单文件 `viewer/acd-viewer.html` 内建 `I18N{zh,en}`（约 100 键，两侧键集相等）与 `TR()` 取词，顶栏 `中 / EN` 运行时切换；语言按 `#lang=` > `localStorage` > `navigator.language` 解析，`permalink` 会带上 `lang`。
- 切片标注补齐：内置 3 个切片共 414 节点 / 1,147 边，占全图 38,697 / 114,175 的 **1.07% / 1.00%**；顶栏徽标、画布下提示、右栏账目、页脚右下四处同标，导出的 PNG 水印同步。
- `scripts/export_views.py` 视图规格扩为 8 元组，产物多写 `title_en / note_en`。

**验证**

- `scripts/verify_graph.py` 在发布图上 **16/16 PASS**；`scripts/query.py --selfcheck` 报 **38,697 / 114,175**。
- `scripts/smoke_test.py` 扩到 **13 项**（新增：查看器 `zh/en` 键集相等、每个视图都有 `title_en/note_en`、产物与模板同源、中英方法文档数字一致），13/13 PASS，不依赖全图；配最小 CI。
