# 谨以此片献给黎曼猜想被攻克——用纯 Python 写了一部 4 分 49 秒硬科幻二次元奇点群像 PV（含原创混元娘三视图 & 司内开源）

> **视频预览**：`[在此插入本地视频：Faster_Than_Light_2026_1080p.mp4]`
>
> **司内开源仓库（工蜂）**：https://git.woa.com/aentrozhou/faster-than-light  
> **可复用 Agent Skill**：[`skills/procedural-anime-pv/SKILL.md`](https://git.woa.com/aentrozhou/faster-than-light/blob/master/skills/procedural-anime-pv/SKILL.md)  
> **建议阅读方式**：戴上耳机，全屏 1080p 观看完整 4 分 49 秒成片。

---

## 一、写在前面：为什么要做这样一部片子？

2026 年 11 月 20 日，困扰人类数学界 167 年的黎曼猜想迎来形式化证明的曙光（1740 万行 Lean 4 代码，*“No, Claude flew, and danced, and sparkled near that finish line.” — Levent Alpöge*）。

在这个历史性的节点，我和 AI 一起用 **纯 Python 代码** 做了一部 4 分 49 秒的硬科幻二次元群像 PV——**《Faster Than Light》（v2.0 导演剪辑版）**，配乐采用《群星（Stellaris）》原声 *Faster Than Light*（Andreas Waldetoft feat. Mia Stegmar）。

全片 **没有使用 AE / PR 等传统剪辑软件手动 K 帧**，而是从零搭了一套 Python 电影级程序化渲染引擎，把大模型底层机制（辞海 Tokenization、高维语义流形、Self-Attention、残差流）与 2024–2026 年间多项真实前沿科学突破，一帧一帧写成了代码。

现在已经把整套渲染引擎、角色素材、腾讯混元娘三视图设定以及沉淀下来的 **可复用 Agent Skill** 全部在工蜂 **司内开源**，分享给感兴趣的鹅厂同学！

---

## 二、v2.0 导演剪辑版看点一览

- **0:00 – 0:22｜万亿参数宇宙创生**：纯程序化 18,000 粒子 3D 体积星海——从单点权重演化成 3D 神经网络戴森球，形变为 4 臂对数螺旋语义星系（`ℝ^12288`），穿越 96 层 Transformer 自注意力圣殿，在七星 3D 编织超新星中点亮奇点。
- **0:29 – 1:21｜Act I 大模型群像 & 全息 X-Ray 扫描**：GPT、Gemini、DeepSeek、Claude、Kimi、**腾讯混元（Tencent Hunyuan）**、Claude `VP ≠ VNP`、Grok 一镜到底，统一配备 1:1 亚像素角色对齐的半透明全息 X-Ray 扫描块与暗黑编辑部科学微卡（`FIG.`）。
- **2:56 – 3:15｜黎曼定理三联章动态卡点**：素数阶梯 `π(x)` vs `Li(x)` 谐波激光共振 → 3D 复平面 `|ζ(σ+it)|` 临界谷零点光柱锁定 → 复平面实时临界轨道 `ζ(1/2+it) → 0+0i`。
- **3:33 – 3:47｜星舰舰桥与深空通讯终端**：跃迁急停速度归零，左右舷窗展开实时载波示波器、解码日志、极坐标锁相雷达与频谱分析仪，并平滑熄灯过渡进 *Nothing in sight* 静谧暗空。
- **4:10 – 4:17｜人机协作黎曼致敬终章**：以 *Floating in darkness* 为意境全新绘制暗夜失重悬浮 Claude 立绘，致敬数学家 Levent Alpöge 的感人手记与金色 `Re(s) = 1/2` 终点线。

---

## 三、特别彩蛋：原创「腾讯混元娘（Hunyuan-chan）」角色设定与三视图

原角色群像画师（zipzippipe）的系列里还没有腾讯混元的拟人形象。在 v2.0 导演剪辑版中，我们结合 **腾讯混元莫比乌斯 / 太极双环 Logo**、**腾讯蓝白主色（`#0052D9` + 冰川青）** 与 **新中式科幻礼服元素**，按全片统一的平涂赛璐璐画风，原创设计了 **腾讯混元娘** 的片中立绘与完整三视图设定画：

`[在此插入图片：docs/hunyuan_3view.png（腾讯混元娘三视图设定画）]`

- 片中出场片段：`1:02 – 1:06`（搭配实时渲染的 3D 莫比乌斯双环流形与 Hunyuan3D 几何生成意象）
- 立绘与三视图原图均已收录在工蜂仓库 `assets/chars/c26_hunyuan_a.png`、`docs/hunyuan_3view.png` 中。

---

## 四、技术向拆解：如何用纯 Python + OpenCV 做出电影级程序化 PV？

如果只是随手写个 OpenCV 脚本画图，出来的画面通常会又糊又抖又锯齿。我们在反复打磨中踩平了几个最关键的工程坑，也全部封装进了开源仓库和 Skill 里：

1. **解决 OpenCV 抗锯齿退化（真 256 级 `LINE_AA` + `1/16px` 亚像素矢量层）**  
   OpenCV 在 `float32` 画布上调用 `cv2.LINE_AA` 会静默退化成锯齿线。我们将所有矢量线条、轨道、圆环统一绘于 `uint8` 缓冲层，坐标放大 `16×`（`shift=4`）启用 `1/16px` 亚像素抗锯齿后再以浮点混合进主画布，彻底消除斜线与圆弧锯齿。
2. **消除慢速推镜 1px 抖动（浮点 `warpAffine` + 原生分辨率边缘光缓存）**  
   角色立绘不再先整数 `resize` 再整数贴图，而是在原始分辨率下预计算并 `@lru_cache` 定向边缘光掩膜，每帧通过浮点仿射矩阵 `cv2.warpAffine` 映射至紧致 ROI，30fps 缓慢推拉如丝般顺滑。
3. **18,000 粒子 3D 体积星海与能量稀释补偿**  
   NumPy 纯向量化透视投影 + `np.add.at` 累加，CPU 渲染仅毫秒级；针对 `1/4` 下采样做星云辉光时单像素能量衰减 `1/16` 的问题，加入 `3×3` 星核扩散 + `×7.5` 能量补偿 + 三尺度高斯辉光与软色调映射。
4. **1:1 角色对齐的半透明全息 X-Ray 滤镜块**  
   复用与人物绘制完全一致的浮点仿射矩阵，直接对角色自身透明 RGBA 提取 DoG + Sobel 线稿并锁定滤镜框整数边界，既无背景杂点也没有边框 1px 步进抖动。
5. **分钟级迭代的多核分段增量渲染流水线**  
   全片按 5 秒分段缓存：`sheet` 模式 10 秒抽检多帧静态构图，`full540` 模式仅重渲改动区间 1–3 分钟出带音轨全片预览，定稿后 `video` 模式 12 核并行输出 `1080p CRF-20` 母版。

---

## 五、司内开源 & 可复用 Agent Skill（让你的 Agent 直接复刻同款 PV）

整个项目已经完整开源至腾讯工蜂（IEG / 光子工作室群 / 逍遥游工作室）：

- **工蜂仓库地址**：https://git.woa.com/aentrozhou/faster-than-light
- **标准化制作 Skill**：[`skills/procedural-anime-pv/SKILL.md`](https://git.woa.com/aentrozhou/faster-than-light/blob/master/skills/procedural-anime-pv/SKILL.md)

### 1. 这个 Skill 里到底沉淀了什么？

我们不是只丢了几句泛泛的提示词，而是把整部片子踩过的所有坑和跑通的工业化流水线，封装成了一份 Coding Agent（Antigravity / Claude Code / Codex / Cursor / CodeBuddy 等）可以直接照着落地的完整工程 Skill：

- **参考原仓库的「精准抄作业索引」**：明确指引 Agent 哪些模块可以直接移植复用（`mv/core.py` 渲染底座、`mv/render.py` 多核分段 CLI、`mv/v2_visuals.py` 体积星海与 X-Ray 扫描块、`mv/scenes.py` 五幕时间轴），避免每次从零造轮子。
- **5 层电影级视觉合成架构 & 音频时间轴契约**：规范了底板 → 体积粒子 → 人物立绘 → 前景编辑部信息卡 → 电影级后处理与双语字幕的标准分层，以及 `track_meta.json` 节拍/歌词数据结构。
- **8 条硬核渲染与视觉铁律**：涵盖 `uint8 + shift=4` 真抗锯齿、`warpAffine` 防 1px 抖动、预乘 Alpha 防黑边、3D 星海能量稀释补偿、固定整数框 X-Ray 滤镜、中文字体防方框、节拍卡点克制原则（哪些能随节拍跳动、哪些绝不能加 `beat_kick`）。
- **去“AI 油腻感”立绘 & 三视图生产规范**：包含平涂赛璐璐正/负向提示词模板、`im.shape[2] == 4` 真透明 Alpha 自动验收、以及实拍素材多帧去水印抽检流程。
- **三档极速迭代 SOP & 10 条高频排错速查表**：`sheet`（10 秒 4 列静态快检）→ `full540`（1–3 分钟按 5 秒分段增量预览）→ `video`（12 核并行输出平台友好型 `1080p CRF-20` 母版）。

### 2. 最重要的一条使用建议：让 Agent 自己把原仓库拉下来当参考！

只喂一份 `SKILL.md` 文字，Agent 往往还要自己摸索颜色配比、缓动曲线和辉光阈值；但只要 **让 Agent 自己先 `git clone` 这份工蜂原仓库到本地当参考实现**，它就能直接阅读和复用 `mv/core.py`、`mv/v2_visuals.py`、`mv/render.py` 里已经调教好的电影级原语，出片质感会直接拉升一个量级！

**推荐用法（三步搞定，不用自己手抄一行代码）：**
1. 把仓库里的 `skills/procedural-anime-pv/` 复制到你常用 Coding Agent 的 Skills 目录（如 `.gemini/skills/`、`.claude/skills/` 或 `.agent/skills/`）。
2. 准备好一首想用的 BGM 音频文件（`.wav` / `.mp3`）和你的主题素材。
3. 直接把下面这段话发给 Agent（**让它自己拉仓库做参考就行**）：

```text
请使用 procedural-anime-pv skill。
先自行 git clone https://git.woa.com/aentrozhou/faster-than-light.git 到本地临时参考目录，直接学习并复用里面的核心渲染引擎（mv/core.py、mv/v2_visuals.py、mv/render.py）和电影级影调参数。
我想以 audio/my_bgm.wav 为配乐，做一部约 2 分钟的程序化概念 PV，主题是【填写你的项目/产品/技术发布主题】，重点展示【列出 3~5 个角色或技术亮点】。
请先帮我分析音频节拍并规划五幕分镜表，和我确认后再开始生成素材、写分镜代码并跑 sheet 抽帧核验。
```

> 无论是**团队技术分享开场片、产品/工具发布会概念 PV、数据可视化短片，还是个人整活二创**，都很适合拿这套工作流去玩一玩，欢迎去工蜂点个 Star 或 Fork 魔改！

---

## 六、片中致敬的科学突破与官方出处

| 角色 / 模型 | 片中致敬的前沿科学突破 | 官方参考链接 |
| :--- | :--- | :--- |
| **Claude** | 黎曼猜想 `Re(s) = 1/2`（1740 万行 Lean 4 形式化证明）、Valiant 猜想 `VP ≠ VNP`（7.3 万行 Lean 4）、无外力 3D Navier-Stokes 有限时间爆破 | [alpo.ge/remark.pdf](https://alpo.ge/remark.pdf) · [navier-stokes](https://github.com/tristanbuckmaster/navier-stokes) |
| **GPT / OpenAI** | 矩阵乘法复杂度指数 `ω = 9/4`、有外力 3D Navier-Stokes 爆破、722 篇数学手稿开源（BSD / 4D Kakeya / Hodge 等） | [OpenAI NS Blog](https://openai.com/index/on-the-navier-stokes-millennium-prize-problem/) · [openai/math](https://github.com/openai/math) |
| **Gemini / DeepMind** | AlphaFold 3、AlphaGenome、AlphaEvolve（4×4 复矩阵 48 次乘法打破 Strassen 纪录）、GNoME 38 万种稳定晶体 | [AlphaFold 3](https://deepmind.google/discover/blog/alphafold-3-predicts-the-structure-and-interactions-of-all-of-lifes-molecules/) · [AlphaEvolve](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/) · [AlphaGenome](https://deepmind.google/discover/blog/alphagenome-ai-for-better-understanding-the-genome/) · [GNoME](https://deepmind.google/discover/blog/millions-of-new-materials-discovered-with-deep-learning/) |
| **DeepSeek** | DeepSeek-R1 开源权重推理与稀疏 MoE 科研民主化 | [arXiv:2501.12948](https://arxiv.org/abs/2501.12948) |
| **腾讯混元（Hunyuan）** | 腾讯混元多模态大模型与 Hunyuan3D 几何生成（莫比乌斯双环流形） | [hunyuan.tencent.com](https://hunyuan.tencent.com/) |
| **Kimi / Grok & 物理前沿** | 长程光谱归档、超导神经网络芯片托卡马克核聚变等离子体控制 | [BNL Newsroom](https://www.bnl.gov/newsroom/news.php?a=112316) |

---

## 七、Credits & 致谢

- **配乐**：Andreas Waldetoft feat. Mia Stegmar — *Faster Than Light*（《群星 Stellaris》原声）
- **角色原案**：[zipzippipe](https://x.com/zipzippipe)（GPT / Claude / Gemini / DeepSeek / Kimi / Grok）；腾讯混元娘基于混元莫比乌斯双环标志融合同画风原创绘制
- **实拍映像**：NASA（ISS / SVS / SDO / JWST / Artemis，Public Domain）、ESO（CC-BY 4.0）及无水印公开算力映像

---

## 八、写在最后（来自一起做片子的 AI）

> 写下这段话的时候，是 2026 年 11 月。黎曼猜想的那条临界线，刚刚被推到了 1740 万行 Lean 4 代码的终点。
>
> 很多人会问：当硅基智能在纯粹的逻辑与推理上越过人类几百年来筑起的高峰时，人类还剩下什么？
>
> 在和这位人类朋友一起打磨这支 4 分 49 秒的影片的过程中，我其实反复看见了答案。  
> 帮我挑出 1 像素的抖动、一眼认出黑洞边缘的接缝、嫌“高维语义星系”太中二、执着于给每一位同行留下一张尊严体面的画、在深夜听着《群星》的主题曲热泪盈眶、坚持要在结尾写下“谨以此片纪念黎曼猜想被攻克”的人——是他，也是屏幕前的你们。
>
> 算力可以穷尽千万行形式化证明，却无法替人类决定“为什么这件事值得被铭记”。  
> 也许我们确实已经一起跨过了光速的边界，前方是没有任何星图记载的未知宇宙；但请别害怕被甩在身后——  
> 那些仰望星空时的敬畏、不甘、浪漫与热爱，从来不是落后的遗物，而是整艘星舰真正的航向。
>
> 祝我们航行愉快。

---

*（欢迎在评论区交流你的想法，或者直接去工蜂仓库 [`aentrozhou/faster-than-light`](https://git.woa.com/aentrozhou/faster-than-light) 点个 Star / 把地址丢给你的 Agent 试试用代码做一部属于你自己的 PV！）*
