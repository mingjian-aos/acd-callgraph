# 许可（Licensing）

本仓**双许可**：数据与文档归 CC BY 4.0，脚本归 MIT。两个标准文本都完整存在于仓库根目录。

| 范围 | 许可 | 标准文本 |
|:--|:--|:--|
| `report/`、`docs/`、`viewer/`、根目录文档与图片、`CITATION.cff`、`CHANGELOG.md`，以及随 Release 分发的图数据（`acd_graph.json` / `denominator.json` / `target_set.json`）| **CC BY 4.0** | [`LICENSE`](LICENSE)（法律全文，18,657 B）|
| `scripts/` 下的全部脚本 | **MIT** | [`LICENSE-MIT.txt`](LICENSE-MIT.txt) |

## 为什么根 `LICENSE` 只放 CC BY 4.0

GitHub（以及多数合规扫描工具）只读仓库根目录的**一个** `LICENSE` 来判定许可。放「索引 / 双语摘要 / 双许可说明」会被判成 `NOASSERTION`（未知许可）——仓库页不显示 License 徽章，扫描器报 “unknown”，读者会当成不规范。

所以：`LICENSE` = CC BY 4.0 的完整法律文本（本仓内容以数据与文档为主，故以它作为仓库级许可）；MIT 的完整文本单独放 `LICENSE-MIT.txt`。**两个标准文本都在，归属不因文件位置而改变。**

[`LICENSE-CC-BY-4.0.txt`](LICENSE-CC-BY-4.0.txt) 保留为中文说明与指针，不构成许可正文；正文一律以 `LICENSE` 为准。

## 引用条件（CC BY 4.0 的 attribution）

可以自由复制、分发、改编、商用，条件是：

1. **署名**：注明来源为本仓库（ACD / acd-callgraph）；
2. **保留出处**：引用任何数字时，同时保留该数字对应的**图 md5**与 **FFmpeg commit**；
3. **标注修改**：若改动了数据或结论，需说明改动内容；
4. **不得暗示背书**：不得暗示原作者为你或你的使用背书。

哪些能引、哪些必须带限定、哪些禁止引，见报告 §10。

## 署名与版权主体

版权主体为**小鹏（Xiao Peng）**，见 `LICENSE-MIT.txt` 第 3 行与 `CITATION.cff` 的 `authors`；联系邮箱只在 `CITATION.cff` 里，不写进许可正文。

如需改为以个人或公司名义持有，只需替换上述两处主体名（各一行），许可条款与全部数字均不受影响；CC BY 4.0 的 attribution 同样以这两处为准。

## 第三方

- FFmpeg 源码不在本仓。复现需自行获取并遵守其 LGPL/GPL 条款。
- 本仓仅分发**分析结果**（函数名、文件路径、行号、计数等），不含任何 FFmpeg 源码片段。
- 查看器中出现的源码位置信息为「路径 + 行号」，不展示源码正文。
- 本仓与 FFmpeg 项目**无隶属、赞助或背书关系**；FFmpeg 名称与标识归其项目所有者，本仓仅在事实性说明中提及。
