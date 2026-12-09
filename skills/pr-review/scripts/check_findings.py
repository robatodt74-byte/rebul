#!/usr/bin/env python3
"""pr-review の指摘が実在する行を指しているかを照合する。

指摘ファイルから `[Important|Nit|Pre-existing] path:line `quote`` の行を拾い、
path が --root 配下に在り、line が範囲内で、quote が line の前後2行に含まれるかを確かめる。
空白は1つにまとめて比べる。標準ライブラリのみ。

使い方: check_findings.py <findings.md> --root <repo> [--window 2]
終了コード: 0 全件OK（--allow-empty なら指摘0件も0）/ 1 NGあり / 2 指摘が1件も見つからない・引数エラー
"""
import argparse
import re
import sys
from pathlib import Path

PAT = re.compile(r"^\s*\[(Important|Nit|Pre-existing)\]\s+(\S+?):(\d+)\s+`([^`]+)`")


def norm(s: str) -> str:
    return " ".join(s.split())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("findings")
    ap.add_argument("--root", default=".")
    ap.add_argument("--window", type=int, default=2)
    ap.add_argument("--allow-empty", action="store_true", help="指摘0件を正常（終了コード0）として扱う")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    rows = [m for m in (PAT.match(l) for l in Path(a.findings).read_text(encoding="utf-8").splitlines()) if m]
    if not rows:
        print("指摘が見つからない（形式: [Important] path:line `引用`）")
        return 0 if a.allow_empty else 2
    bad = 0
    for m in rows:
        sev, rel, line, quote = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        p = (root / rel).resolve()
        why = None
        if root not in p.parents and p != root:
            why = "リポジトリの外"
        elif not p.is_file():
            why = "ファイルが無い"
        else:
            lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
            if not 1 <= line <= len(lines):
                why = f"行が範囲外（全{len(lines)}行）"
            else:
                lo, hi = max(0, line - 1 - a.window), min(len(lines), line + a.window)
                if norm(quote) not in norm(" ".join(lines[lo:hi])):
                    why = "引用がその行の前後に無い"
        print(("NG" if why else "OK") + f"\t{sev}\t{rel}:{line}" + (f"\t{why}" if why else ""))
        bad += bool(why)
    print(f"{len(rows) - bad}/{len(rows)} OK")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
