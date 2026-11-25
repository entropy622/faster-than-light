---
name: procedural-anime-pv
description: 使用 Python 程序化渲染引擎 + 256 级抗锯齿矢量动画 + 平涂赛璐璐透明立绘 + 真实宇宙/算力实拍素材，端到端制作电影级硬科幻二次元 PV / 概念短片（含节拍卡点、18,000 粒子 3D 体积星海、1:1 角色全息 X-Ray 滤镜、多核分段增量预览与 1080p CRF-20 终极成片渲染）。适用于任何希望用代码驱动高精度视觉叙事、科学可视化、产品/技术发布 PV 或个人创意短片的创作者与工程师。
---

# Procedural Anime PV Production Skill（程序化电影级二次元 PV 制作指南）

本 Skill 提炼自《Faster Than Light (2026 Singularity Ensemble PV)》`v2.0` 导演剪辑版的全流程工程实践，旨在帮助开发者与创作者借助 Coding Agent（Antigravity / Claude Code / Codex / Cursor / CodeBuddy 等）端到端产出 **真 256 级抗锯齿、零 1px 抖动、强音乐卡点、电影级影调** 的全流程代码驱动 PV。

> **安装方式**：本目录默认作为仓库分享资产存放于 `skills/procedural-anime-pv/`，不会自动注入当前仓库上下文。如需在自己的项目中启用，将本文件夹复制到对应 Agent 的全局或项目 Skills 目录（如 `.gemini/skills/`、`.claude/skills/` 或 `.agent/skills/`）即可。

---

## 0. 强烈建议（第一步）：先让 Agent 拉取原仓库作为参考实现

**不要让 Agent 凭空从零手写整套渲染引擎！** 文本规范只能描述原则，真正决定画面高级感的是已经反复调校过的数学曲线、色彩矩阵、缓动参数、辉光阈值与多核分段渲染架构。

当用户触发本 Skill 启动一部新 PV 时，**Agent 应当在动手写代码前，先自行拉取参考实现原仓库到临时参考目录**（如 `./_ref_faster_than_light/`，注意加入 `.gitignore` 避免混入新项目提交）：

```bash
# 腾讯司内（工蜂内网开源版，推荐）
git clone https://git.woa.com/aentrozhou/faster-than-light.git _ref_faster_than_light
```

> 若网络环境无法访问工蜂内网，请向用户询问本地已有参考仓库路径或外部镜像地址；拉取完成后，直接按下方「参考仓库复用导览」阅读并按需移植核心引擎模块。

### 参考仓库复用导览（Agent 抄作业索引）

| 参考文件 | 核心资产与推荐复用方式 |
| :--- | :--- |
| `_ref_faster_than_light/mv/core.py` | **直接移植为新项目底座**：含真 256 级 `Layer`（`shift=4`）、浮点亚像素角色合成 `draw_cel_char` + 原生分辨率边缘光缓存 `_char_rim_cached`、无抖动视频解码器 `draw_video`、`ken_burns`、`radial_warp_blur`、`add_anamorphic_flare`、电影级后处理 `post()` 与预乘字体缓存 `text_rgba`。 |
| `_ref_faster_than_light/mv/render.py` | **直接移植为渲染 CLI**：开箱即用的 `sheet`（10 秒 4 列快检）、`full540`（5 秒分段增量缓存预览）与 `video`（多核 1080p CRF-20 终极成片拼接）三段式工作流。 |
| `_ref_faster_than_light/mv/v2_visuals.py` | **精选高级视觉组件库**：`draw_volumetric_cosmos`（18,000 粒子 3D 体积星海与双拓扑形变）、`draw_char_filter_lens`（1:1 角色对齐全息 X-Ray 扫描块）、`draw_editorial_data_card`（暗黑编辑部 `FIG.` 数据微卡）、3D 莫比乌斯流形、星舰驾驶舱通讯 HUD。 |
| `_ref_faster_than_light/mv/science_art.py` | **数学 / 科学 / 架构可视化范例**：3D 流体涡旋、蛋白质/DNA 双螺旋、张量立方体、黎曼 Zeta 曲面与临界轨道、素数阶梯等纯代码数学动画写法。 |
| `_ref_faster_than_light/mv/space.py` | **深空环境与字幕范例**：3D 相对论星场跃迁、观景 HUD 框、双语歌词平滑淡入淡出排版。 |
| `_ref_faster_than_light/mv/scenes.py` | **导演级分镜时间轴样板**：查看 `TIMELINE` 如何按 `BAR4` / 歌词时间戳 `LT(idx)` 组织 4 分 49 秒的五幕情绪弧线，以及 `_side_scrim` 暗角压底与镜头衔接手法。 |
| `_ref_faster_than_light/tools/gen_art_*.py` & `gen_hunyuan_3view.py` | **平涂赛璐璐透明立绘 & 角色三视图批量生成脚本**：含完整的去油腻提示词约束与 `im.shape[2] == 4` 真透明 Alpha 自动校验逻辑。 |
| `_ref_faster_than_light/tools/fetch_*.py` | **公开无水印实拍素材抓取与视觉审计脚本**：演示如何从公开库拉取 1080p 宇宙/算力映像并校验去水印。 |

---

## 1. 整体架构蓝图与数据契约

### 1.1 推荐项目目录结构

```text
my-pv-project/
├── _ref_faster_than_light/   # 参考原仓库（加入 .gitignore，供 Agent 查阅与移植）
├── audio/
│   ├── track_uncut.wav       # 完整未剪辑音频母带（推荐 48kHz / 16-bit PCM WAV）
│   └── track_meta.json       # 节拍与歌词时间轴元数据
├── assets/
│   ├── chars/                # 纯平涂赛璐璐透明 RGBA 人物立绘（严格真 Alpha 抠图）
│   ├── footage/              # 无水印 1080p 公开实拍视频（宇宙 / 城市 / 机房 / 芯片等）
│   └── plates/               # 高清宽屏静帧底图（用于 Ken Burns 缓推）
├── mv/
│   ├── core.py               # 移植自参考仓库的核心渲染原语（W=1920, H=1080, FPS=30）
│   ├── space.py              # 背景场 / 星场 / HUD / 双语歌词层
│   ├── visuals.py            # 本片专属的程序化图形、粒子与数据可视化组件
│   ├── scenes.py             # 全片分镜时间轴 TIMELINE 与每个镜头的导演函数
│   └── render.py             # 多进程 5 秒分段缓存渲染 CLI（sheet / full540 / video）
├── tools/
│   ├── gen_chars.py          # 角色立绘 / 三视图批量生成与 Alpha 自动核验脚本
│   └── fetch_footage.py      # 实拍素材下载、裁切与水印抽检脚本
├── preview/                  # sheet 静态多格核验图输出目录（加入 .gitignore）
└── out/                      # seg540 / seg1080 分段缓存与最终成片（加入 .gitignore）
```

### 1.2 音频与歌词元数据契约（`audio/track_meta.json`）

在写第一个分镜前，先产出标准 `track_meta.json`，让全片所有镜头都绑定在精确的乐句与歌词时间戳上（避免硬编码魔法数字）：

```json
{
  "duration": 288.96,
  "bpm": 130.0,
  "beat": 0.461538,
  "bar4": 7.384615,
  "lyrics": [
    { "t": 29.50, "en": "Through the endless dark...", "zh": "穿过无尽深空……" },
    { "t": 36.88, "en": "Signals wake the stars...", "zh": "信号唤醒群星……" }
  ]
}
```

分镜函数统一使用签名 `def s_scene_name(c, t, lt, d):`（其中 `c` 为 `float32 (H, W, 3)` RGB 主画布、`t` 为全片绝对秒数、`lt` 为当前镜头局部秒数、`d` 为镜头总时长、`u = clamp(lt / d)` 为归一化进度）。

---

## 2. 电影级 5 层视觉合成架构

为保证每一帧都有景深、主次分明且文字清晰可读，所有镜头严格遵循从底到顶的 5 层合成顺序：

1. **Layer 0 · 空间底板层**：`new_canvas(BG_VOID)` + `draw_video(..., grade=..., mode="over")` 或 `ken_burns(plate)`，奠定画面暗调基色（RGB 亮度一般压在 `0.08–0.32`，绝不抢前景主体）。
2. **Layer 1 · 程序化体积/数学空间层**：`draw_volumetric_cosmos(...)`、3D 曲面、几何网格、粒子流、星场跃迁，用 `add` / `screen` 叠出空间纵深。
3. **Layer 2 · 主体叙事层（角色图腾 + 平涂立绘）**：先在角色背后用 `Layer` 画专属几何图腾与 `_side_scrim` 柔和暗角压底，再调用 `draw_cel_char(...)` 贴入带定向边缘光的亚像素平涂立绘。
4. **Layer 3 · 前景编辑部信息层**：1:1 角色对齐的全息 X-Ray 扫描块 `draw_char_filter_lens`、暗玻璃底垫 `FIG.` 科学数据卡 `draw_editorial_data_card`、以及克制的水平变形宽银幕光晕 `add_anamorphic_flare`。
5. **Layer 4 · 电影级后处理与字幕层**：调用 `post(c, t, bloom=0.32, grain=0.018, vig=0.75, letterbox=...)` 统一全片影调（选择性高光辉光 + 柔暗角 + 1:1 胶片细颗粒），最后叠加双语字幕 `draw_lyric_overlay` 与极克制的暗场转场 `fade_black`。

---

## 3. 八大核心渲染与工程铁律（避坑精华）

### 3.1 杜绝 OpenCV 锯齿：必须用 `uint8` + `shift=4`（1/16px）矢量层
- **核心坑点**：OpenCV 在 `float32` 画布上调用 `cv2.LINE_AA` 会**静默退化为无抗锯齿锯齿线**！
- **标准解法**（详见参考仓库 `mv/core.py` 的 `Layer` 类）：所有矢量线条、圆环、曲线统一先绘制在 `uint8` 缓冲上，坐标乘以 `16`（`_SUB_SHIFT = 4`）启用 `1/16 px` 亚像素精度与真 256 级 `cv2.LINE_AA`，最后转为 `float32` 以 `add` 或 `over` 混合到主画布：

```python
_SUB_SHIFT = 4
_SUB_MUL = 16.0
pt0 = (int(round(p0[0] * _SUB_MUL)), int(round(p0[1] * _SUB_MUL)))
pt1 = (int(round(p1[0] * _SUB_MUL)), int(round(p1[1] * _SUB_MUL)))
cv2.line(self.img, pt0, pt1, color_u8, max(1, int(th)), cv2.LINE_AA, _SUB_SHIFT)
```

### 3.2 杜绝人物边缘 1px 抖动：浮点亚像素 `warpAffine` + 原生分辨率边缘光缓存
- **核心坑点**：先 `cv2.resize` 再按整数像素 `(int(x), int(y))` 贴图，在缓慢推拉运镜中必然产生肉眼可见的 1px 跳动与奇偶抖动。
- **标准解法**（详见 `mv/core.py` 的 `_char_rim_cached` 与 `draw_cel_char`）：
  1. 在角色原始分辨率下加载并严格预乘 Alpha（`rgb * a`），一次性预计算并 `@lru_cache` 缓存 **定向边缘光掩膜**（`clip(a - shift_a, 0, 1)` 叠加高斯柔边）与底部羽化掩膜（底部 22% 渐隐，避免腰部截断硬边）。
  2. 每帧使用精确浮点仿射矩阵 `M = [[sc, 0, fx0 - cx0], [0, sc, fy0 - cy0]]` 通过 `cv2.warpAffine(..., INTER_LINEAR)` 直接映射进紧致 ROI，实现 30fps 丝滑无抖动运镜。
  3. **慎用底端锚定旋转**：半身立绘若以 `anchor=(0.5, 1.0)` 贴底，叠加 `rot_deg` 或正弦上下弹跳会呈现廉价“纸片摆锤感”；统一采用 **单向缓慢推镜 + 平稳水平/微升漂移**（`ease_io`）最具电影质感。失重悬浮镜头可配合 `anchor=(0.5, 0.5)` 与极缓小角度旋转（`rot_deg` ±3° 以内）。

### 3.3 实拍视频零抖动解码与顺序帧缓存
- **核心坑点**：每帧 `cap.set(cv2.CAP_PROP_POS_FRAMES, fi)` 会导致 H.264 关键帧回溯解码极慢，且整数缩放同样引发画面抖动。
- **标准解法**（详见 `mv/core.py` 的 `draw_video`）：在进程内用字典缓存 `[cap, n_frames, fps, last_f, last_rgb]`，仅在 `fi != last_f + 1` 时才 `seek`，顺序帧直接 `cap.read()`；缩放同样走浮点居中 `cv2.warpAffine`。

### 3.4 18,000 粒子 3D 体积星海与能量稀释补偿
- **性能秘诀**（详见 `mv/v2_visuals.py` 的 `_build_galaxy_bank` & `draw_volumetric_cosmos`）：启动时用 NumPy 预计算两套 18,000 点 3D 拓扑坐标（例如：有序神经网络晶格戴森球 vs 4 臂对数螺旋星系），每帧按 `morph ∈ [0, 1]` 线性插值后纯向量化矩阵旋转透视投影，用 `np.add.at` 累加到像素网格，CPU 单帧仅需毫秒级。
- **亮度坑点**：直接将 `1×1` 星点画布 `cv2.resize(..., (W//4, H//4), INTER_AREA)` 做星云辉光时，平均池化会把单像素星点能量稀释为 `1/16`，导致星海干瘪暗淡。
- **标准解法**：亮星先做 `3×3` 星核扩散，下采样 `1/4` 后乘以 `×7.5` 能量补偿，再做三尺度高斯模糊（`σ = 2.4 / 7.5 / 22.0`）并做软色调映射 `dust / (1 + 0.65 * dust)`，即可得到胶片级体积星云光感。

### 3.5 1:1 像素对齐的半透明全息 X-Ray 滤镜块
- **设计要点**：不要对整张成片画布扣黑框或做局部边缘检测（背景星云噪声会让线框极脏）。
- **标准解法**（详见 `mv/v2_visuals.py` 的 `draw_char_filter_lens`）：复用与 `draw_cel_char` **完全一致的浮点仿射矩阵**，直接把角色自身的透明 `RGBA` 独立映射到滤镜框 ROI 内，仅对角色线条与 Alpha 轮廓提取 DoG + Sobel 线稿，再以 `44% 原画 + 56% 深蓝微网格 + 发光线稿 + 实时移动扫描线` 半透明叠加；同时**固定滤镜框整数坐标**（让角色在框内亚像素移动），杜绝边框 1px 步进跳动。

### 3.6 排版、字体防缺字与可读性护城河
- **字体铁律**：英文字体/等宽字体（如 `CascadiaMono` / `segoeuil`）**不包含中文与部分冷门数学符号**，一旦混入中文会变成 `□□□` 方框。中文标题与字幕统一走 `NotoSerifSC` / `NotoSansSC`，英文代码与指标编号走 `mono`，并在 `sheet` 核验图里肉眼确认零缺字。
- **文字缓存**：使用 `@lru_cache` 缓存预乘 RGBA 文本位图（`text_rgba`），避免每帧重复光栅化与高斯发光。
- **对比度保障**：人物或复杂粒子背景上叠字时，先用 `_side_scrim` 柔和压暗文字所在侧背景，或用暗半透明毛玻璃卡片（`draw_editorial_data_card`）托底。

### 3.7 节拍卡点与镜头克制原则
- **卡点正确姿势**：用 `beat_ph = (t % BEAT) / BEAT`、`kick = math.exp(-beat_ph * 5.5)` 驱动 **光晕强度、零点冲击环、垂向激光柱、频谱条高度、微弱辉光呼吸**。
- **严禁事项**：**绝对不要把高频 `beat_kick` 直接加在 3D 摄像机 `fov` 或人物缩放上**，否则画面会像地震一样抽搐廉价。
- **暗场转场法则**：从高密度 HUD / 通讯界面切入极暗虚空镜头前，提前 `1.8s` 让 HUD 控件主动熄灭归零并平滑压暗（`fade_black -> 0.86`），下一镜再从暗部缓缓浮现，切忌生硬白闪或硬切。

### 3.8 去“AI 油腻感”的平涂赛璐璐立绘与三视图提示词规范
生成用于程序化合成的透明人物立绘时，必须遵循 **「立绘只负责干净线稿与平涂，所有光效交给 Python 30fps 动态渲染」** 的职责分离原则：
1. **正向风格锁定**：
   `Japanese 2D anime key-animation frame / genga-to-cel (Kyoto Animation / Studio Khara): thin clean dark ink lineart, FLAT MATTE color fills, ONLY 1-2 crisp hard-edged cel-shadow tones, clean margin on top/left/right.`
2. **负向禁令**：
   `NO glossy/oily AI airbrushing, NO plastic specular hair highlights, NO watercolor grain or paper noise, NO volumetric glow, NO drawn sparkles/particles/magic circles/backgrounds, NO text, NO watermark.`
3. **透明通道强制验收**：生成脚本必须自动校验 `im.shape[2] == 4` 且真实透明像素占比达标（`int((im[..., 3] < 20).sum()) > 10000`）；若原模型仅支持白底输出，务必通过泛洪/边缘去污抠出干净预乘 Alpha，绝不直接叠加白边假抠图。
4. **多模态人工/AI 视觉抽检**：任何新生成的立绘、三视图，以及外部拉取的实拍视频素材，在合入时间轴前**必须抽取首/中/尾多帧实际看图验收**，杜绝水印、手部畸形、裁切硬边与画风跳戏。

---

## 4. 端到端四阶段执行 SOP（Agent 操作清单）

### 阶段 0：拉取参考仓库 + 创作简报对齐
1. 执行 `git clone https://git.woa.com/aentrozhou/faster-than-light.git _ref_faster_than_light`（或定位本地参考仓库）。
2. 与用户确认 4 项输入：**配乐音频文件**、**主题与叙事主线**、**出场角色/视觉主体清单**、**目标画风与片长**。
3. 移植 `_ref_faster_than_light/mv/core.py` 与 `mv/render.py` 搭建可立即运行的最小骨架。

### 阶段 1：音频节拍解析与五幕分镜表（`TIMELINE`）
1. 解析音频精确总时长、BPM、拍长（`BEAT`）、4 小节乐句（`BAR4`）与逐句双语歌词时间戳，写入 `audio/track_meta.json`。
2. 按经典电影五幕情绪弧线切分 `TIMELINE`：
   - **序幕（静默创生）**：极简暗场 / 体积粒子演化 / 世界观引入
   - **第一幕（群像铺陈）**：角色依次登场 + 统一全息 X-Ray / 数据微卡建立视觉秩序
   - **第二幕（推进与加速）**：实拍映像 + 科学/工程可视化密度抬升
   - **第三幕（高潮爆发 + 极静悬停）**：强卡点三联章爆发 → 骤停进入深空极静呼吸段落
   - **终章（情感升华与落版）**：群像回望 / 致敬金句 / 音乐余韵缓暗落幕

### 阶段 2：素材生成与严格视觉审计
1. 批量生成平涂赛璐璐透明立绘（参考 `tools/gen_art_hunyuan.py`），逐张核验透明 Alpha 与画风一致性。
2. 抓取并裁切无水印 1080p 公开实拍素材（参考 `tools/fetch_compute_footage.py`），抽查片头/中段/片尾防隐藏 Logo 水印。

### 阶段 3：三档渐进式渲染迭代（10 秒 → 2 分钟 → 终极母版）
1. **10 秒静态核验（`sheet`）**：每改完一个镜头，立刻出 4 列高清拼图检查字幕重叠、缺字、过曝与构图平衡：
   ```bash
   python mv/render.py sheet check_v1 12.0 34.5 64.5 184.5 223.5 253.8
   ```
2. **分钟级增量预览（`full540`）**：全片按每 5 秒（150 帧）分段缓存，每次仅失效改动时间段（**务必前后各扩 2–5 秒以覆盖 5 秒段边界**）：
   ```bash
   python mv/render.py full540 preview_v1 10-22 55-68 212-231
   ```
3. **平台友好型 `1080p` 终极母版封装（`video`）**：预览定稿后清空 `out/seg1080`，多核并行直出带无损音轨成片：
   ```bash
   python mv/render.py video 12
   ```
   - **推荐封装参数**：`libx264 -preset medium -crf 20 -pix_fmt yuv420p` + `aac -b:a 256k` + `-movflags +faststart`。相比 `CRF-15 -tune grain`，体积缩小 60%+（5 分钟全片约 350–450 MB，码率 ~10–12 Mbps），在腾讯 KM、B 站、YouTube 二次转码后观感几乎一致且上传极快。

---

## 5. 高频踩坑排查速查表

| 症状 | 常见根因 | 解决方式 |
| :--- | :--- | :--- |
| 矢量圆环/斜线出现明显锯齿 | 直接在 `float32` 画布调用 `cv2.line`/`cv2.circle` | 全部改用 `uint8` 缓冲 + `shift=4` 的 `Layer` 绘制后再合成 |
| 人物缓慢移动时边缘 1px 闪烁抖动 | 先整数 `resize` 再整数贴图，或每帧重算缩放后边缘光 | 改用 `_char_rim_cached` 原生分辨率缓存 + 浮点 `cv2.warpAffine` |
| 某整数秒（如 `1:00.00`）画面突然跳变 | `full540` 增量失效区间只写了一半，漏掉跨 5 秒边界的前段 | 失效区间向前后各多扩 2–5 秒（例如改 `59.1s` 时传 `55-68`） |
| 透明人物边缘出现一圈脏黑边 | 未做 Premultiplied Alpha，直接对非预乘 RGB 做双线性插值 | `load_char_rgba` 加载时严格执行 `rgb = rgb * a` 预乘后再 `warpAffine` |
| 中文字体变成方框 `□□□` | 误用 `kind="mono"`（无 CJK 字形）或冷门 Unicode 数学符号 | 中文一律用 `kind="serif"`/`"sans"`（`NotoSerifSC`）；特殊符号经 `sheet` 实测 |
| 实拍素材角落闪现文字水印 | 公开素材在片头/片尾藏角标或台标 | 用 `sheet` 抽取首/中/尾多帧检查，通过 `t_min`/`t_max` 裁掉或换源 |
| 局部全息 X-Ray 滤镜边框缓慢抖动 | 滤镜盒边界随角色浮点位置逐帧取整 `int(cx + off)` | 固定滤镜框整数边界，仅在内部仿射变换 `M` 中使用角色浮点坐标 |
| 3D 体积星海中心惨白过曝 | 多层星云 + 实拍 + 体积星尘 + 中心光晕全用 `add` 硬加 | 降低 `dust_strength` 与 `alpha`，部分叠加改用 `screen`，高光加软压缩 |
| 音频和画面末段微弱错拍 | `DURATION` 与音频实际长度不一致或帧率取整偏差 | 以 `ffprobe` 读取 `track_uncut.wav` 精确时长写入 `track_meta.json` |
| 1080p 渲染内存持续上涨 | `Pool` 子进程长时间缓存大量高清视频解码器与图板 | `Pool(workers, maxtasksperchild=3)` 定期回收工作进程释放内存 |

---

## 6. 开箱即用：一句话启动新 PV 的 Prompt 示例

把本 Skill 放进你的 Agent Skills 目录后，直接给 Coding Agent 发一段类似下面这样的话即可启动全流程：

> 「请使用 `procedural-anime-pv` skill。先自行 `git clone https://git.woa.com/aentrozhou/faster-than-light.git` 到本地临时参考目录学习并复用里面的核心渲染引擎与多核分段渲染架构。我想以 `audio/my_bgm.wav` 为配乐，做一部约 2 分钟的硬科幻/二次元概念 PV，主题是【填写你的项目/产品/技术突破】，出场角色/模块包括【列出 3~5 个重点】。先帮我解析音频节拍并出一版五幕分镜规划，确认后再动手写代码和做 `sheet` 抽帧核验。」
