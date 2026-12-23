# 章节进度条风格参考 · v3.0

所有风格均使用 HyperFrames HTML 实现。`previews/` 里的图片只作为视觉参考；不要从旧 TSX 组件启动 Remotion 项目。

## 七种风格

| 风格 | 视觉特征 | 默认高度 | 备注 |
|---|---|---:|---|
| Chapter（默认） | 米色分段条、章节名、线性填充 | 62px + 10px 阴影 | 最适合 5–8 章 |
| Dash | 分段短线、下方章节名 | 120px | 标题较多时注意纵向空间 |
| Minimal | 6px 细线、章节节点圆点 | 40–80px | 无文字，最轻量 |
| Text Highlight | 章节名与 `|` 分隔，高亮当前进度 | 80px | 适合短标题 |
| Customize | Chapter + 用户透明 PNG 头像 | 62px | 头像不能遮挡标题 |
| Crab | 粉色进度条 + 螃蟹 SVG | 60px | 吉祥物沿进度移动 |
| Goldline 细黄线 | 顶部黄线、当前章黄字、其余白字 | 5px 线，87px 渐隐 | [访谈模板](../templates/goldline.html) |

## 默认 Chapter 配色

```css
--filled: rgba(192, 144, 112, 0.94);
--unfilled: rgba(237, 228, 212, 0.92);
--text: #493120;
--divider: rgba(150, 125, 96, 0.64);
```

## 布局

| 位置 | 横屏 | 竖屏 |
|---|---|---|
| 顶部 | 1920×1080，`top: 0` | 1080×1920，`top: 0` |
| 底部 | 1920×1080，`bottom: 0` | 1080×1920，`bottom: 0` |

Overlay 始终保留完整目标画布尺寸和透明背景。只有在 HEVC Alpha 不被目标软件支持、需要裁切 ProRes 回退时，
才把画布裁到进度条实际高度，并提示用户手动对齐位置。

## 文字适配

- 先按章节时长分配格宽，再决定字号。
- 最短格可以单独设置更小字号。
- 允许使用 `white-space: nowrap; overflow: hidden`，但交付前必须截图核查。
- 短格优先使用 `1.`、`2.`、`3.` 等紧凑标题，不使用 `Demo 1 / Demo 2` 的冗长前缀。

## 动画

- 普通线性进度：`scaleX(0 → 1)`，`ease: none`，总时长与视频一致。
- Customize / Crab：角色位置与同一线性进度绑定。
- 所有动画必须可 seek；不要依赖 `requestAnimationFrame`、真实时钟或不可重复随机数。
