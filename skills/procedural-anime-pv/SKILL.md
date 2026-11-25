---
name: procedural-anime-pv
description: 使用 Python 程序化渲染引擎 + 256 级抗锯齿矢量动画 + 平涂赛璐璐透明立绘 + 真实宇宙/算力实拍素材，端到端制作电影级硬科幻二次元 PV / 概念短片（含节拍卡点、18,000 粒子 3D 体积星海、1:1 角色全息 X-Ray 滤镜、多核分段增量预览与 1080p CRF-20 终极成片渲染）。适用于任何希望用代码驱动高精度视觉叙事、科学可视化或技术发布 PV 的创作者与工程师。
---

# Procedural Anime PV Production Skill（程序化电影级二次元 PV 制作指南）

本 Skill 提炼自《Faster Than Light (2026 Singularity Ensemble PV)》`v2.0` 导演剪辑版的全流程工程实践，旨在帮助开发者与创作者借助 Coding Agent 端到端产出 **无锯齿、零抖动、强卡点、电影级影调** 的全流程代码驱动 PV。

> **安装方式**：本目录默认作为仓库分享资产存放于 `skills/procedural-anime-pv/`，不会自动注入当前仓库上下文。如需在自己的项目中启用，将本文件夹复制到对应 Agent 的全局或项目 Skills 目录（如 `.gemini/skills/`、`.claude/skills/` 或 `.agent/skills/`）即可。

---

## 1. 整体架构蓝图（推荐目录结构）

```text
project/
├── audio/
│   ├── track_uncut.wav       # 完整未剪辑音频母带
│   └── track_meta.json       # BPM、小节时长(BAR4)、拍长(BEAT)与逐句双语歌词时间戳
├── assets/
│   ├── chars/                # 纯平涂赛璐璐透明 RGBA 人物立绘（严格真 Alpha 抠图）
│   ├── footage/              # 无水印 1080p 公开实拍视频（NASA / ESO / 算力机房 / 芯片）
│   └── nasa/                 # 高清深空静帧底图（用于 Ken Burns 缓推）
├── mv/
│   ├── core.py               # 亚像素浮点合成、256 级抗锯齿 Layer、边缘光缓存、影调后处理
│   ├── space.py              # 3D 相对论星场、HUD 边框、双语歌词排版
│   ├── science_art.py        # 数学/科学/工程可视化组件库（3D 曲面、复平面轨道、阶梯图等）
│   ├── v2_visuals.py         # 18,000 粒子 3D 体积星海、1:1 X-Ray 扫描块、暗黑编辑部信息卡
│   ├── scenes.py             # 全片分镜时间轴 TIMELINE 与每个镜头的导演编排函数
│   └── render.py             # 多进程分段缓存渲染 CLI（sheet / full540 / video）
└── tools/
    ├── gen_art_*.py          # 角色立绘/三视图批量生成脚本（带 Alpha 与分辨率自动校验）
    └── fetch_footage.py      # 公开素材抓取、裁剪与视觉水印审计脚本
```

---

## 2. 六大核心渲染与工程准则（避坑精华）

### 2.1 杜绝 OpenCV 锯齿：必须用 `uint8` + `shift=4`（1/16 像素）矢量层
- **核心坑点**：OpenCV 在 `float32` 画布上调用 `cv2.LINE_AA` 会**静默退化为无抗锯齿锯齿线**！
- **标准解法**：所有矢量线条、圆环、曲线统一先绘制在 `uint8` 缓冲的 `Layer` 上，坐标乘以 `16`（`_SUB_SHIFT = 4`）启用 `1/16 px` 亚像素精度与真 256 级 `cv2.LINE_AA`，最后再转为 `float32` 以 `add` 或 `over` 混合到主画布。

### 2.2 杜绝人物边缘 1px 抖动：浮点亚像素 `warpAffine` + 原生分辨率边缘光缓存
- **核心坑点**：先 `cv2.resize` 再按整数像素 `(int(x), int(y))` 贴图，在缓慢平移动画中必然产生肉眼可见的 1px 跳动与奇偶抖动。
- **标准解法**：
  1. 在角色原始分辨率下一次性预计算并 `@lru_cache` 缓存 **定向边缘光掩膜**（`a - shift_a` 叠加高斯柔边）与底部羽化掩膜。
  2. 每帧使用精确浮点矩阵 `M = [[sc, 0, fx0 - cx0], [0, sc, fy0 - cy0]]` 通过 `cv2.warpAffine(..., INTER_LINEAR)` 直接映射进紧致 ROI，实现 30fps 丝滑无抖动运镜。
  3. **慎用底端锚定旋转**：半身立绘若以 `anchor=(0.5, 1.0)` 贴底，叠加 `rot_deg` 或正弦上下弹跳会呈现“纸片摆锤感”；统一采用 **单向缓慢推镜 + 平稳水平/微升漂移**（`ease_io`）最具电影质感。

### 2.3 18,000 粒子 3D 体积星海与能量稀释补偿
- **性能秘诀**：用 NumPy 预计算 18,000 颗 3D 粒子的两套拓扑坐标（如 3D 戴森球参数晶格 + 4 臂对数螺旋星系），每帧纯向量化矩阵旋转透视投影 + `np.add.at` 累加，CPU 渲染仅需毫秒级。
- **亮度坑点**：直接将 `1×1` 星点画布 `cv2.resize(..., (W//4, H//4), INTER_AREA)` 做星云辉光时，平均池化会把单像素星点能量稀释为 `1/16`，导致星海暗淡。
- **标准解法**：亮星先做 `3×3` 星核扩散，下采样 `1/4` 后乘以 `×7.5` 能量补偿，再做三尺度高斯模糊（`σ = 2.4 / 7.5 / 22.0`）并加软色调映射 `dust / (1 + 0.65 * dust)`，即可获得胶片级体积星云光感。

### 2.4 1:1 像素对齐的半透明全息 X-Ray 滤镜块
- **设计要点**：不要直接对整张成片画布扣黑框或做局部边缘检测（背景噪声会让线框极脏）。
- **标准解法**：复用与 `draw_cel_char` **完全一致的浮点仿射矩阵**，直接把角色自身的透明 `RGBA` 独立映射到滤镜框 ROI 内，仅对角色线条与 Alpha 轮廓提取 DoG + Sobel 线稿，再以 `44% 原画 + 56% 深蓝微网格 + 发光线稿 + 实时移动扫描线` 半透明叠加；同时**固定滤镜框整数坐标**（让角色在框内亚像素移动），避免边框 1px 步进跳动。

### 2.5 节拍卡点与镜头克制原则
- **卡点正确姿势**：用 `beat_ph = (t % BEAT) / BEAT`、`kick = exp(-beat_ph * 5.5)` 驱动 **光晕强度、零点冲击环、垂向激光柱、频谱条高度**。
- **严禁事项**：**绝对不要把高频 `beat_kick` 直接加在 3D 摄像机 `fov` 或人物缩放上**，否则整幅画面会像地震一样不自然抽搐。
- **暗场转场**：从高密度 HUD / 通讯界面切入极暗虚空镜头前，提前 `1.8s` 让 HUD 控件主动熄灭归零并平滑压暗（`fade_black -> 0.86`），下一镜再从暗部缓缓浮现。

### 2.6 去“AI 油腻感”的平涂赛璐璐立绘提示词规范
生成透明人物立绘时，必须在提示词中同时声明：
1. **正向风格**：`Japanese 2D anime key-animation frame / genga-to-cel (Kyoto Animation / Studio Khara): thin clean dark ink lineart, FLAT MATTE color fills, ONLY 1-2 crisp hard-edged cel-shadow tones`.
2. **负向禁令**：`NO glossy/oily AI airbrushing, NO plastic specular hair highlights, NO watercolor grain or paper noise, NO drawn sparkles/glow/magic circles/backgrounds`.（所有发光、粒子、星芒全部留给 Python 渲染引擎在 30fps 下动态合成！）
3. **强制自动验收**：生成脚本自动检查 `im.shape[2] == 4` 与真实透明像素占比；**任何新生成的立绘、三视图、以及外部下载的实拍素材，在合入时间轴前必须经过人工/多模态视觉抽检**，杜绝水印、截断与画风跳戏。

---

## 3. 高效四步迭代工作流

1. **阶段一：节拍与分镜对齐**
   - 先解析音频 BPM 与精确歌词时间戳写入 `meta.json`，按音乐乐句（通常 4 小节 `BAR4` 为一镜）划分 `TIMELINE`，确定主视觉母题与情绪曲线（静默 → 递进 → 爆发 → 极静 → 黎明升华）。
2. **阶段二：10 秒级多格静态核验（`sheet`）**
   - 每改动任何镜头或排版，先跑 `python mv/render.py sheet check_name t1 t2 ...`（10 秒内输出 4 列高清拼图），肉眼/视觉模型检查：
     - 字幕与人物/图表是否重叠；
     - 字体是否缺字（如等宽英文字体 `CascadiaMono` 不含中文，中文与标点必须走 `NotoSerifSC`）；
     - 中心辉光是否叠加过曝。
3. **阶段三：分钟级增量 `540p` 动态预览（`full540`）**
   - 将全片按每 5 秒（150 帧）切分缓存，每次仅失效改动时间段：`python mv/render.py full540 preview_vX 15-24 55-68 ...`。
   - 12 核并行仅需 1–3 分钟即可产出带完整无损音频的全片 `540p` 预览，用于反复打磨节奏、转场和卡点手感。
4. **阶段四：平台友好型 `1080p` 终极母版封装（`video`）**
   - 预览定稿后清空 `out/seg1080`，执行 `python mv/render.py video 12`。
   - **推荐编码参数**：`libx264 -preset medium -crf 20 -pix_fmt yuv420p` + `aac -b:a 256k` + `-movflags +faststart`。相比 `CRF-15 -tune grain`，体积缩小 60%+（5 分钟全片约 350–450 MB，码率 ~10–12 Mbps），在 B 站、YouTube、腾讯 KM 等平台二次转码后视觉清晰度几乎完全一致且上传极快。

---

## 4. 常见问题排查速查表

| 症状 | 常见根因 | 解决方式 |
| :--- | :--- | :--- |
| 某整数秒（如 `1:00.00`）画面突然跳变 | 增量缓存只失效了后半段，漏掉了跨 5 秒边界的前一段（如 `seg_11 = 55–60s`） | 失效区间务必向前后各扩 2–5 秒（如改 `59.1s` 镜头时传入 `55-68`） |
| 中文字体变成方框 `□□□` | 使用了 `kind="mono"`（`CascadiaMono` 无 CJK 字形）或 `∉` 等冷门 Unicode 符号 | 中文统一使用 `kind="serif"`（`NotoSerifSC`）；特殊数学符号先经 `sheet` 实测 |
| 实拍素材边缘/角落闪现文字水印 | 免费素材站视频常在片头/片尾藏 logo | 必须用 `sheet` 抽取首/中/尾多帧实查，发现水印立即换源或裁切 |
| 局部滤镜块边框缓慢抖动 | 滤镜盒坐标写了 `int(cx + offset)` 随移动角色逐像素取整 | 固定滤镜框的整数边界坐标，仅在仿射变换 `M` 中使用角色浮点坐标 `cx` |
| 3D 体积星海中心惨白过曝 | 多个叠加层（星云 + 实拍视频 + 体积星尘 + 中心光晕）全用 `add` 叠加 | 降低 `dust_strength` 与 `alpha`，用 `screen` 替代部分 `add`，给标签加暗玻璃底垫 |
