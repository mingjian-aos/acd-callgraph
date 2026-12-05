# -*- coding: utf-8 -*-
"""图加载器（纯标准库）：.zip 用 zipfile 直读，其他按 UTF-8 JSON 读。

给 verify_graph.py / verify_matched_rate.py 共用，使它们和 query.py 一样
**不必先解压** 106 MB 的 acd_graph.json。

    from _graph_io import DEFAULT_GRAPH, load_graph
    db = load_graph(DEFAULT_GRAPH)
"""

import io
import json
import os
import sys
import zipfile

GRAPH_MEMBER = "acd_graph.json"
RELEASE_ASSET = "acd-ffmpeg-n9.1-dev-b357bf8e.zip"
DOWNLOAD_URL = ("https://github.com/mingjian-aos/acd-callgraph"
                "/releases/latest/download/" + RELEASE_ASSET)

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_GRAPH = os.path.join(REPO_ROOT, "release", RELEASE_ASSET)


def missing_hint(path):
    """缺图时的一句话说明：去哪里取、怎么取、拿到之后不用解压。"""
    return ("找不到图：%s\n"
            "  图不在 git 里（106 MB）。先取一份，约 5.1 MiB：\n"
            "    python scripts/get_graph.py\n"
            "  或手动下载：%s\n"
            "  拿到后放 release/ 即可，不必解压——脚本直接读 zip。" % (path, DOWNLOAD_URL))


def load_graph(path):
    if not os.path.exists(path):
        sys.exit(missing_hint(path))

    if path.lower().endswith(".zip"):
        try:
            zf = zipfile.ZipFile(path)
        except (zipfile.BadZipFile, OSError) as exc:
            sys.exit("打不开 zip：%s（%s）" % (path, exc))
        with zf:
            members = [n for n in zf.namelist()
                       if os.path.basename(n) == GRAPH_MEMBER]
            if not members:
                sys.exit("zip 里没有 %s：%s" % (GRAPH_MEMBER, path))
            with zf.open(members[0]) as fh:
                return json.load(io.TextIOWrapper(fh, encoding="utf-8"))

    try:
        with io.open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError) as exc:
        sys.exit("读不了图：%s（%s）" % (path, exc))
