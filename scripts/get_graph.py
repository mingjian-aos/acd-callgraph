#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""取图：把发布包下载到 release/ 并校验 md5（纯标准库；本仓唯一联网的脚本）。

    python scripts/get_graph.py            # 下载 + 校验 md5（已存在且一致则跳过）
    python scripts/get_graph.py --check    # 只校验本地文件，不联网
    python scripts/get_graph.py --force    # 重下（文件被改过或损坏时用）

    python scripts/get_graph.py --url <URL> --out <PATH>   # 换源 / 换落点

退出码：0 成功 / 2 参数或网络错误 / 3 md5 不符。
下载完不必解压：query.py / verify_graph.py / verify_matched_rate.py 都直接读这个 zip。
"""

import argparse
import hashlib
import os
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from _graph_io import DEFAULT_GRAPH, DOWNLOAD_URL  # noqa: E402

EXPECT_MD5 = "2545fb575b7eb5cd305a75d2e8f0f2de"
EXPECT_BYTES = 5385408

EXIT_OK = 0
EXIT_USAGE = 2
EXIT_MD5 = 3


def md5_of(path):
    h = hashlib.md5()
    with open(path, "rb") as fh:
        while True:
            chunk = fh.read(1 << 20)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def next_steps():
    print("")
    print("下一步（不必解压）：")
    print("  python scripts/query.py --selfcheck      # 应报 38,697 / 114,175")
    print("  python scripts/verify_graph.py           # 16 项自洽，应 16/16 PASS")
    print("  python scripts/query.py --callees av_make_error_string")


def verify(path):
    """返回 (ok, msg)。"""
    size = os.path.getsize(path)
    digest = md5_of(path)
    if digest == EXPECT_MD5:
        return True, "%s  %s B  md5 %s ✓" % (path, format(size, ","), digest)
    return False, ("%s  %s B  md5 %s ✗（期望 %s，%s B）"
                   % (path, format(size, ","), digest, EXPECT_MD5,
                      format(EXPECT_BYTES, ",")))


def download(url, out):
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    tmp = out + ".part"
    print("[get] %s" % url)
    req = urllib.request.Request(url, headers={"User-Agent": "acd-callgraph/get_graph.py"})
    try:
        with urllib.request.urlopen(req, timeout=120) as resp, open(tmp, "wb") as fh:
            total = int(resp.headers.get("Content-Length") or 0)
            got = 0
            while True:
                chunk = resp.read(1 << 16)
                if not chunk:
                    break
                fh.write(chunk)
                got += len(chunk)
                if total:
                    sys.stdout.write("\r        %s / %s B (%.0f%%)"
                                     % (format(got, ","), format(total, ","),
                                        100.0 * got / total))
                    sys.stdout.flush()
    except (urllib.error.URLError, OSError, ValueError) as exc:
        sys.stdout.write("\n")
        if os.path.exists(tmp):
            os.remove(tmp)
        sys.stderr.write("下载失败：%s\n  地址：%s\n" % (exc, url))
        return False
    sys.stdout.write("\n")
    if total and got != total:
        if os.path.exists(tmp):
            os.remove(tmp)
        sys.stderr.write("下载不完整：%s / %s B\n" % (format(got, ","), format(total, ",")))
        return False
    os.replace(tmp, out)
    return True


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="get_graph.py",
        description="下载发布包到 release/ 并校验 md5（纯标准库）",
        epilog="退出码：0 成功 / 2 参数或网络错误 / 3 md5 不符",
    )
    ap.add_argument("--url", default=DOWNLOAD_URL,
                    help="下载地址（默认 Releases 最新版资产）")
    ap.add_argument("--out", default=DEFAULT_GRAPH,
                    help="落点（默认 release/acd-ffmpeg-n9.1-dev-b357bf8e.zip）")
    ap.add_argument("--check", action="store_true", help="只校验本地文件，不下载")
    ap.add_argument("--force", action="store_true", help="即使已存在且一致也重下")
    a = ap.parse_args(argv)

    if a.check:
        if not os.path.exists(a.out):
            sys.stderr.write("本地没有这个文件：%s\n" % a.out)
            return EXIT_USAGE
        ok, msg = verify(a.out)
        if ok:
            print("[check] " + msg)
            next_steps()
            return EXIT_OK
        sys.stderr.write("[check] " + msg + "\n")
        return EXIT_MD5

    if os.path.exists(a.out) and not a.force:
        ok, msg = verify(a.out)
        if ok:
            print("[skip] 已存在且校验通过：" + msg)
            next_steps()
            return EXIT_OK
        print("[warn] 本地文件 md5 不符，将重新下载：" + msg)

    try:
        if not download(a.url, a.out):
            return EXIT_USAGE
    except KeyboardInterrupt:
        sys.stderr.write("\n已中断\n")
        return EXIT_USAGE

    ok, msg = verify(a.out)
    if not ok:
        sys.stderr.write("[fail] " + msg + "\n")
        return EXIT_MD5
    print("[done] " + msg)
    next_steps()
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
