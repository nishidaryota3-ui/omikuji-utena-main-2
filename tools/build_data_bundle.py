#!/usr/bin/env python3
"""
haiku.json / saijiki.json から data_bundle.js を再生成します。

haiku.json や saijiki.json を更新したら、リポジトリ直下で次を実行してください:
    python3 tools/build_data_bundle.py

data_bundle.js はオフライン時や file:// で開いた時の初期データです。
更新し忘れると、通信できない環境で古い号までしか表示されません。
"""
import collections
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    saijiki = json.loads((ROOT / "saijiki.json").read_text(encoding="utf-8"))
    haiku = json.loads((ROOT / "haiku.json").read_text(encoding="utf-8"))

    out = (
        "// 📦 オフライン＆ローカル環境（file://）完全保証データバンドル\n"
        "window.__UTENA_SAIJIKI_DATA__ = "
        + json.dumps(saijiki, ensure_ascii=False, indent=2)
        + ";\n"
        "window.__UTENA_HAIKU_DATA__ = "
        + json.dumps(haiku, ensure_ascii=False, indent=2)
        + ";\n"
    )
    (ROOT / "data_bundle.js").write_text(out, encoding="utf-8")

    counts = collections.Counter(
        (str(h.get("issueYear", "")), str(h.get("issueMonth", ""))) for h in haiku
    )
    print(f"data_bundle.js を更新しました（俳句 {len(haiku)} 句 / 季語 {len(saijiki)} 件）")
    print("号ごとの句数（新しい順）:")
    for (y, m), n in sorted(counts.items(), key=lambda kv: (int(kv[0][0] or 0), int(kv[0][1] or 0)), reverse=True):
        print(f"  {y}年{m}月: {n}句")


if __name__ == "__main__":
    main()
