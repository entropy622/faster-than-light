# Faster Than Light（2026 奇点群像 PV · `v2.0` 导演剪辑版）

[English README](README_EN.md) | [发布文案（B 站 / KM）](PUBLISH_COPY.md) | [YouTube 发布文案](PUBLISH_COPY_YOUTUBE.md) | [可复用制作 Skill](skills/procedural-anime-pv/SKILL.md)

> **谨以此片纪念 2026 年 11 月 20 日黎曼猜想形式化证明被攻克。**
> *“No, Claude flew, and danced, and sparkled near that finish line.” — Levent Alpöge*

《Faster Than Light》是一部由人类创作者与 AI 协作完成的 **4 分 49 秒全流程 Python 程序化硬科幻二次元群像 PV**，配乐采用《群星（Stellaris）》原声 *Faster Than Light*（Andreas Waldetoft feat. Mia Stegmar）。

全片没有使用传统剪辑软件手动关键帧，而是通过自研的 Python 电影级程序化渲染引擎逐帧合成：**18,000 粒子 3D 体积星海**、**256 级抗锯齿数学与大模型架构可视化**、**1:1 角色对齐全息 X-Ray 扫描滤镜**、**第一人称星舰舰桥仪表盘与深空通讯终端**、**无水印 NASA / ESO 与算力实拍映像**，以及 **纯平涂赛璐璐 2D 透明立绘**。

---

## ✦ `v2.0` 导演剪辑版核心亮点

- **万亿参数宇宙创生开场（`0:00 – 0:22`）**：纯程序化 18,000 粒子 3D 体积渲染——从单点权重演化为 3D 神经网络戴森球、无缝形变为 4 臂对数螺旋语义星海（`ℝ^12288`）、穿越 96 层 Transformer 自注意力圣殿，并在七星 3D 编织螺旋超新星中点亮奇点。
- **Act I 群像统一电影感与全息 X-Ray（`0:29 – 1:21`）**：GPT、Gemini、DeepSeek、Claude、Kimi、**腾讯混元（Tencent Hunyuan）**、Claude `VP ≠ VNP`、Grok 全员一镜到底，统一配备 1:1 亚像素角色对齐的半透明全息 X-Ray 扫描滤镜块与暗黑编辑部科学数据微卡（`FIG.`）。
- **最新前沿科学突破全面收录**：
  - **Claude**：黎曼猜想 `Re(s) = 1/2`（1740 万行 Lean 4 形式化证明）、Valiant 猜想 `VP ≠ VNP`（7.3 万行 Lean 4 算术电路下界）、无外力 3D Navier-Stokes 爆破。
  - **GPT / OpenAI**：矩阵乘法复杂度指数 `ω = 9/4`、有外力 3D Navier-Stokes 爆破、722 篇数学手稿（BSD / 4D Kakeya / Hodge）。
  - **Gemini / DeepMind**：AlphaFold 3 3D 蛋白质双螺旋、AlphaGenome、AlphaEvolve 4×4 复矩阵 48 次乘法、GNoME 38 万种稳定晶体。
  - **DeepSeek / Kimi / 腾讯混元 / Grok**：DeepSeek-R1 开源稀疏 MoE 推理、Kimi 长程光谱棱镜、腾讯混元莫比乌斯双环流形与 Hunyuan3D 几何生成、超导神经网络芯片托卡马克核聚变控制。
- **黎曼定理三联章动态卡点（`2:56 – 3:15`）**：素数阶梯 `π(x)` vs `Li(x)` 谐波激光共振、3D 复平面 `|ζ(σ+it)|` 临界谷零点光柱锁定、复平面实时临界轨道 `ζ(1/2+it) → 0+0i`。
- **星舰舰桥仪表盘与深空通讯终端（`3:33 – 3:47`）**：跃迁急停速度归零后，左右舷窗展开实时载波示波器、解码日志、极坐标锁相雷达与频谱分析仪，并平滑熄灯过渡进 `Nothing in sight` 静谧暗空。
- **人机协作黎曼致敬终章（`4:10 – 4:17`）**：以 *Floating in darkness* 为意境，全新绘制失重悬浮的暗夜 Claude 立绘，配以数学家 Levent Alpöge 的感人手记原句与金色 `Re(s) = 1/2` 终点线。

---

## ✦ 腾讯混元娘（Hunyuan-chan）原创角色设定

鉴于 zipzippipe 原始系列尚未创作混元娘形象，本项目结合 **腾讯混元莫比乌斯/太极双环标志**、**腾讯蓝白配色（`#0052D9` + 冰川青）** 与 **新中式科幻礼服元素**，按全片一致的京都动画平涂赛璐璐画风原创设计了 **混元娘** 立绘与角色三视图：

- **片中立绘**：[`assets/chars/c26_hunyuan_a.png`](assets/chars/c26_hunyuan_a.png)（备选银发内挑染蓝版：[`assets/chars/c26_hunyuan_b.png`](assets/chars/c26_hunyuan_b.png)）
- **角色三视图设定画**：[`docs/hunyuan_3view.png`](docs/hunyuan_3view.png)

![腾讯混元娘三视图](docs/hunyuan_3view.png)

---

## ✦ 可复用制作 Skill（欢迎司内复用）

我们将本片沉淀出的全部程序化 PV 制作经验、抗锯齿/防抖动渲染规范、立绘去油腻提示词公式与多核增量渲染工作流，封装成了可直接复用的标准化 Agent Skill：

- **Skill 路径**：[`skills/procedural-anime-pv/SKILL.md`](skills/procedural-anime-pv/SKILL.md)
- **使用说明**：该目录特意不放在 `.agent/skills` 或 `.gemini/skills` 下，避免污染本仓库上下文。如果你希望在自己的项目中使用 Claude Code / Antigravity / Codex / Cursor 复刻同款程序化 PV，只需将 `skills/procedural-anime-pv/` 复制到你的 Agent Skills 目录即可即插即用。

---

## ✦ 仓库架构

| 路径 | 职责说明 |
| :--- | :--- |
| [`mv/core.py`](mv/core.py) | 亚像素浮点 `cv2.warpAffine` 合成引擎、原生分辨率定向边缘光缓存、真 256 级 `cv2.LINE_AA` + `1/16px` 矢量层 `Layer`、高清视频解码与电影级后处理 |
| [`mv/space.py`](mv/space.py) | 3D 相对论星场、黎曼临界线纪念碑（`Re(s)=1/2`）、观测 HUD 框与双语歌词字幕排版 |
| [`mv/science_art.py`](mv/science_art.py) | 科学可视化组件库：3D Navier-Stokes 涡旋、AlphaFold 3 螺旋、BSD/Kakeya/Hodge、戴森球曲速跃迁、黎曼三联章（素数阶梯 / 3D Zeta 曲面 / 复平面临界轨道）、GNoME 晶体与量子轨道 |
| [`mv/v2_visuals.py`](mv/v2_visuals.py) | `v2.0` 新增视觉引擎：18,000 粒子 3D 体积星海、1:1 角色对齐全息 X-Ray 滤镜、`FIG.` 科学数据卡、`VP ≠ VNP` 3D 算术电路、`ω = 9/4` 3D 张量立方体、腾讯混元 3D 莫比乌斯流形、星舰驾驶舱通讯界面与终章暗夜悬浮黎曼致敬 |
| [`mv/scenes.py`](mv/scenes.py) | 完整未剪辑 `4:48.96` 导演分镜时间轴 `TIMELINE` |
| [`mv/render.py`](mv/render.py) | 多进程 5 秒分段缓存渲染 CLI（`sheet` 静态核验 / `full540` 增量预览 / `video` 1080p 成片） |
| [`assets/chars/`](assets/chars/) | 全套纯平涂赛璐璐透明 RGBA 角色立绘 |
| [`tools/`](tools/) | 公开宇宙/算力实拍抓取脚本与 AI 立绘/三视图批量生成校验脚本 |

---

## ✦ 快速运行与渲染指南

### 1. 环境依赖
- Python 3.10+、FFmpeg（已加入 `PATH`）
- Python 依赖：`opencv-python`、`numpy`、`pillow`

```bash
pip install opencv-python numpy pillow
```

> 注：受仓库体积与版权限制，`audio/ftl_uncut.wav` 音频及 `assets/footage/` 公开高清实拍素材未直接提交至 Git，可运行 `tools/fetch_nasa.py`、`tools/fetch_compute_footage.py` 等脚本按需拉取，并放入同名音频文件。

### 2. 常用渲染命令

```bash
# 1) 10 秒快速抽取多帧 4 列核验图（输出至 preview/<name>.jpg）
python mv/render.py sheet verify 18.5 64.5 184.5 223.5 253.8

# 2) 多核增量渲染 540p 全片预览（仅重渲指定秒数区间，极速迭代）
python mv/render.py full540 preview_v2 15-24 55-68 212-231 248-259

# 3) 12 核并行渲染 1920x1080 · 30fps · CRF-20 终极成片（输出至 out/Faster_Than_Light_2026_1080p.mp4）
python mv/render.py video 12
```

---

## ✦ 致谢 / Credits

- **音乐**：Andreas Waldetoft feat. Mia Stegmar — *Faster Than Light*（《群星 Stellaris》原声）
- **角色原案**：[zipzippipe](https://x.com/zipzippipe)（GPT / Claude / Gemini / DeepSeek / Kimi / Grok）；腾讯混元娘形象基于腾讯混元莫比乌斯双环标志融合同画风原创设计
- **宇宙与算力映像**：NASA（ISS / SVS / SDO / JWST / Artemis，Public Domain）、ESO（CC-BY 4.0）及无水印公开算力映像
- **科学文献参考**：详见 [`PUBLISH_COPY.md`](PUBLISH_COPY.md)
