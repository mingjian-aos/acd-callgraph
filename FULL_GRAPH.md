# 全量图下载 / Full graph

`acd_graph.json` **不在 git 里**，只随 GitHub Release 分发。仓库内置的查看器只有 3 个切片，不是全图。

## 一条命令（推荐）

```bash
python scripts/get_graph.py     # 下载 + 校验 md5，落到 release/，约 5.1 MiB
```

跑完就能直接查询与核验，**不必解压**：

```bash
python scripts/query.py --selfcheck     # 38,697 / 114,175
python scripts/verify_graph.py          # 16/16 PASS
```

`get_graph.py` 会比对 MD5，不符则退出码 3；已存在且一致时自动跳过，`--force` 可重下，`--check` 只校验不联网。

## 手动下载

- 下载页：[Releases](https://github.com/mingjian-aos/acd-callgraph/releases/latest)
- 稳定直链（始终指向最新版资产）：<https://github.com/mingjian-aos/acd-callgraph/releases/latest/download/acd-ffmpeg-n9.1-dev-b357bf8e.zip>
- 压缩包：`acd-ffmpeg-n9.1-dev-b357bf8e.zip` — 5,385,408 B（约 5.1 MiB），MD5 `2545fb575b7eb5cd305a75d2e8f0f2de`
- 解压后：`acd_graph.json` — 106,072,639 B（约 106 MB），MD5 `b357bf8ea8a4b6bae4892ab99254bf2a`
- 权威清单：[`release/MANIFEST.txt`](release/MANIFEST.txt)、[`release/RELEASE_NOTES-v4.1.md`](release/RELEASE_NOTES-v4.1.md)

**为什么放 Releases：** 106 MB 的 JSON 会永久膨胀 git 历史；Release 让 `git clone` 保持小。

**拿到图之后：** zip 放仓内 `release/` 即可（`query.py` / `verify_graph.py` / `verify_matched_rate.py` / `export_views.py` 都直接读 zip）；解压后把 `--graph` 指向 `acd_graph.json` 也行。缺图时脚本会明确报出期望的文件名和下载地址。
