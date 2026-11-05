#!/usr/bin/env python3
"""生成 Remix Icon 的精简 CSS 与子集字体。

扫描 index.html 中实际出现的 ri-* 图标类，只把这些字形保留下来。
源素材（完整 CSS / 字体）保存在 _assets/remixicon-src/，不会被页面加载。

用法：
    python3 _assets/subset_icons.py

以后新增图标时：在 index.html 里照常写 ri-xxx，然后重跑本脚本即可。
依赖：fonttools、brotli（pip3 install --user fonttools brotli）
"""

import re
import sys
from pathlib import Path

try:
    from fontTools import subset
    from fontTools.ttLib import TTFont
except ImportError:
    sys.exit("缺少依赖，请先运行：pip3 install --user fonttools brotli")

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_assets" / "remixicon-src"
HTML = ROOT / "index.html"
OUT_CSS = ROOT / "static" / "css" / "remixicon.css"
OUT_FONTS = ROOT / "static" / "fonts"

# 只把具体图标类名算进去，排除通用选择器里可能出现的尺寸辅助类
SKIP = {"ri-lg", "ri-xl", "ri-xxs", "ri-xs", "ri-sm", "ri-1x", "ri-2x",
        "ri-3x", "ri-4x", "ri-5x", "ri-6x", "ri-7x", "ri-8x", "ri-9x",
        "ri-10x", "ri-fw", "ri-rotate-90", "ri-rotate-180", "ri-rotate-270",
        "ri-flip-horizontal", "ri-flip-vertical", "ri-pull-left", "ri-pull-right"}

html = HTML.read_text(encoding="utf-8")
used = sorted({c for c in re.findall(r"ri-[a-z0-9-]+", html) if c not in SKIP})
if not used:
    sys.exit("index.html 中没有找到任何 ri-* 图标类")

full_css = (SRC / "remixicon.full.css").read_text(encoding="utf-8")
rules, unicodes = [], []
for name in used:
    m = re.search(
        r"^\." + re.escape(name) + r":before\s*\{\s*content:\s*\"\\([0-9a-fA-F]+)\";\s*\}",
        full_css, re.M)
    if not m:
        sys.exit(f"完整 CSS 中找不到图标规则：{name}")
    rules.append(m.group(0))
    unicodes.append(int(m.group(1), 16))

header = """/*
 * Remix Icon v3.5.0 — 子集版，仅含 index.html 实际使用的图标。
 * 由 _assets/subset_icons.py 生成；完整素材见 _assets/remixicon-src/。
 * Copyright RemixIcon.com · Apache License 2.0
 */
@font-face {
  font-family: "remixicon";
  src: url("../fonts/remixicon.woff2") format("woff2"),
  url("../fonts/remixicon.woff") format("woff");
  font-display: swap;
}

[class^="ri-"], [class*=" ri-"] {
  font-family: 'remixicon' !important;
  font-style: normal;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

"""
OUT_CSS.write_text(header + "\n".join(rules) + "\n", encoding="utf-8")

for fmt in ("woff2", "woff"):
    src = SRC / f"remixicon.full.{fmt}"
    font = TTFont(src)
    options = subset.Options()
    options.layout_features = []
    options.name_IDs = [1, 2, 4, 6]
    options.notdef_outline = True
    sub = subset.Subsetter(options=options)
    sub.populate(unicodes=unicodes)
    sub.subset(font)
    font.flavor = fmt
    dest = OUT_FONTS / f"remixicon.{fmt}"
    font.save(dest)
    print(f"{fmt:5s} {dest.stat().st_size:>7,} bytes")

print(f"图标类 {len(used)} 个，CSS {OUT_CSS.stat().st_size:,} bytes")
