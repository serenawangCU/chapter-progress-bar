Follow [Serena心心](https://serenaxinxin.com/) on [YouTube](https://www.youtube.com/@serena_xinxin) and [Xiaohongshu](https://www.xiaohongshu.com/user/profile/65247d43000000002b000469).

[简体中文](README.md) | **English**

# Video Chapter Progress Bar · v3.0

Create transparent chapter progress bar overlays from `.srt` subtitles or timestamps using HyperFrames. On macOS, deliver a compact HEVC Alpha MOV compatible with video editing software.

## What's new in v3.0

- HyperFrames HTML replaces Remotion as the default implementation.
- HEVC Alpha MOV replaces WebM as the default delivery format, avoiding the black background some editors show with VP9 Alpha.
- ProRes 4444 is used only as a temporary intermediate. Delete it after verifying the final alpha output to avoid retaining several gigabytes of temporary files.
- The default output is a full 1920×1080 transparent canvas, so the progress bar does not need repositioning after import.

## Seven styles

### 1. Chapter (default)

Beige segmented bar with chapter names.

![Chapter](previews/chapter-preview.png)

### 2. Dash

Short segmented lines with chapter names.

![Dash](previews/dash-preview.png)

### 3. Minimal

A thin line with circular nodes.

![Minimal](previews/minimal-preview.png)

### 4. Text Highlight

Highlighted chapter names without a bar.

![Text Highlight](previews/text-highlight-preview.png)

### 5. Customize

A progress bar with your transparent PNG avatar.

![Customize](previews/customize-preview.png)

### 6. Crab

A pink progress bar with an SVG crab.

![Crab](previews/crab-preview.png)

### 7. [Goldline](templates/goldline.html)

A fine yellow line highlights the current chapter over a transparent background.

![Goldline](previews/goldline.svg)

Preview images are in [`previews/`](previews/). Detailed parameters are in [`references/styles.md`](references/styles.md) (Chinese).

## Example request

```text
Create a Chapter-style progress bar from this SRT file.
Place it at the top of a landscape 16:9 video. Let me confirm the chapters first,
then preview the design before exporting a transparent MOV into the assets folder.
```

Default workflow:

1. Analyze the subtitles and confirm the chapters.
2. Create the transparent overlay with HyperFrames.
3. Check text, layout, and key timestamps.
4. Confirm the style in the HyperFrames preview.
5. Render a temporary ProRes 4444 Alpha intermediate.
6. Convert it to HEVC Alpha MOV and verify the actual alpha channel.
7. Copy the compact final MOV into the assets folder and delete the large intermediate.

## Output formats

| Format | Transparency | File size | Use |
|---|---|---|---|
| HEVC Alpha MOV | Yes | Small | Default final overlay |
| ProRes 4444 MOV | Yes | Very large | Temporary intermediate or compatibility fallback |
| VP9 Alpha WebM | Yes | Very small | Only when the target editor explicitly supports it |

See [`SKILL.md`](SKILL.md) for the complete workflow (Chinese).

## Author

Made by [Serena心心](https://serenaxinxin.com/) · [AI community](https://pathunfold.com/serena)
