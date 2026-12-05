# Release · v4.1（2026-12-05）· ACD 多源合流调用图

> **v4.1 是发布流程修订，不是数据修订。** 图、分母、目标集与 v4.0 **逐字节相同**（图 md5 `b357bf8e…`、zip `2545fb57…`），全部数字与判据结果不变；改的是「第一次跑得通」和「许可能否被识别」这两件仓库外的事。

> 验证状态（2026-11-26）：16/16 自洽、7/7 互证率、13/13 smoke test PASS；图 md5 `b357bf8e…`。命令与原始输出：https://github.com/mingjian-aos/acd-callgraph/blob/main/VERIFICATION.md 。这不是第三方审计。

## 这一版改了什么

1. **一条命令取图**：`python scripts/get_graph.py` —— 下载 + 校验 md5，落到 `release/`，约 5.1 MiB。此前 clone 下来既没有图也没有 zip，README 里第一条命令必然失败。
2. **不必解压**：`verify_graph.py` / `verify_matched_rate.py` / `export_views.py` / `query.py` 都直接读发布 zip（此前只有 `query.py` 能）。
3. **缺图会说人话**：报错里直接给出 `get_graph.py` 和资产直链，不再只是“找不到文件”。
4. **许可可识别**：根 `LICENSE` 换成 CC BY 4.0 完整法律文本（18,657 B），GitHub 不再判成 `NOASSERTION`；双许可的范围与署名条件移到 `LICENSING.md`，`LICENSE-MIT.txt` 仍是脚本的完整 MIT 文本。

## 三分钟验证（只读）

```bash
python scripts/get_graph.py       # 1) 取图 + 校验 md5（约 5.1 MiB，不必解压）
python scripts/query.py --callees av_make_error_string
#   → av_strerror@ffmpeg-src#libavutil#error.c ｜ sources=runtime,static ｜ confidence=high
#     ｜ call_sites=libavutil/error.h:114 ｜ trace_count=772

python scripts/query.py --selfcheck
#   → caller 键 38,697 ／ 边 114,175，PASS（退出码 0）

python scripts/verify_graph.py    # 2) 16 项自洽
#   → 汇总：总 16 / PASS 16 / FAIL 0
```

## 附件

| 文件 | 字节 | md5 |
|---|---:|---|
| `acd-ffmpeg-n9.1-dev-b357bf8e.zip` | 5,385,408 | `2545fb575b7eb5cd305a75d2e8f0f2de` |
| └ `acd_graph.json` | 106,072,639 | `b357bf8ea8a4b6bae4892ab99254bf2a` |
| └ `target_set.json` | 1,285,383 | `5633cb3add38fe2210ad09128b627526` |
| └ `denominator.json`（脱敏分发版） | 1,955 | `1da5867bafdede493bb3901e4bd7c4a5` |
| └ `MANIFEST.txt` | 1,138 | `aab1600ff6fe61ad99b8b41b2d99fe65` |

FFmpeg commit：`818cecc6e1afab932cf4d40ef0d7b8cd40311a17`（`n9.1-dev-1030-g818cecc6e1`）

## 已知边界（先读再引）

- 边级 precision / recall **未测**（报告 §6 #1）。本仓能证的是自洽与可复算，不是准确率。
- 函数**触达率 49.74%** 不是覆盖率：不产出行覆盖 / 分支覆盖。
- `static-reg` 的 8,571 条是"**可能**被调用"（低置信），不得当实际调用引用。
- 2,650 个 `DEAD_SUSPECT` 是**疑似**，未证实；不得称"死代码"。
- 实证范围只有这一个样本：FFmpeg 9.1-dev / MinGW-w64 / x86_64，不外推。

## 引用与许可

- 数据与文档 **CC BY 4.0**（根 `LICENSE` 为法律全文）；`scripts/` **MIT**（`LICENSE-MIT.txt`）。范围见 `LICENSING.md`。
- 引用任何数字请同时带**图 md5** `b357bf8e…` 与 **commit** `818cecc6e1`。
- 机器可读格式见 `CITATION.cff`；可引 / 需限定 / 禁引三档见报告 §10。
