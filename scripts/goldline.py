"""Generate a transparent, seekable HyperFrames subcomposition. Times in seconds."""
import argparse
import html
import json
import math
from pathlib import Path
import unicodedata


def build(chapters, duration):
    ends = [start for start, _ in chapters[1:]] + [duration]
    if not chapters or chapters[0][0] != 0 or not math.isfinite(duration):
        raise ValueError("Start at zero relative to the body of the video.")
    labels, cues = [], []
    for i, ((start, title), end) in enumerate(zip(chapters, ends)):
        if not 0 <= start < end <= duration or not title.strip():
            raise ValueError("Use strictly increasing times and nonempty titles.")
        left, right = (round(t * 1920 / duration) for t in (start, end))
        width = right - left
        units = sum(1 if unicodedata.east_asian_width(c) in "WF" else .72 for c in title)
        size = min(32, int((width - 10) / units))
        if size < 24:
            raise ValueError(f"Shorten chapter {i + 1} or merge it with a neighbor.")
        labels.append(f'<div class="gl-label" id="gl-{i}" style="left:{left}px;width:{width}px;font-size:{size}px">{html.escape(title)}</div>')
        cues.append(f'tl.set("#gl-{i}", {{color:"#ffdc4e",opacity:1}}, {start});')
        if i:
            cues.append(f'tl.set("#gl-{i-1}", {{color:"#fff",opacity:.72}}, {start});')
    return """<template>
<style>
#goldline {position:absolute;inset:0;pointer-events:none;background:transparent;font:850 32px/1 HFText,"PingFang SC",sans-serif}
#goldline .gl-band {height:87px;background:linear-gradient(#090a10a6,transparent)}
#goldline .gl-label {position:absolute;top:10px;height:44px;line-height:44px;white-space:nowrap;text-align:center;color:#f9f9f9;opacity:.72;text-shadow:0 2px 5px #000b}
#goldline .gl-rail {position:absolute;top:0;width:100%;height:5px;background:#ffffff55}
#gl-fill {width:100%;height:100%;background:#ffdb46;transform-origin:left;transform:scaleX(0)}
</style>
""" + f'<main id="goldline" data-composition-id="goldline" data-start="0" data-duration="{duration}" data-width="1920" data-height="1080" data-fps="30">' + """
<div class="gl-band">
""" + "\n".join(labels) + """
</div>
<div class="gl-rail"><div id="gl-fill"></div></div>
</main>
<script>
(() => {
const tl = gsap.timeline({paused:true});
""" + f'tl.fromTo("#gl-fill", {{scaleX:0}}, {{scaleX:1,duration:{duration},ease:"none"}}, 0);\n' + "\n".join(cues) + """
window.__timelines = window.__timelines || {};
window.__timelines.goldline = tl;
})();
</script>
</template>
"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("chapters", type=Path, help='JSON array [[0,"Intro"],[12,"Demo"]]')
    parser.add_argument("duration", type=float)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(build(json.loads(args.chapters.read_text(encoding="utf-8")), args.duration), encoding="utf-8")
