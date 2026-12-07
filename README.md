# 咨询风 PPT 制作 · Consulting PPT
基于目前开源 PPT Skill 繁杂、难以挑选的现状，本skill集成了多款 GitHub 开源 PPT skill（已标注原作者），并完成统筹规划与分工，同时使用 anti-defensive-writing-Skill 进行语言润色与去AI化，并提供图片视觉范例供Agent参考，目前已可以指导 Agent 稳定输出固定风格的咨询、商赛风PPT。

结合案例材料、用户需求，从材料生成逐页大纲，制作可编辑 PowerPoint 并导出同版 PDF。适合案例分析、行业研究、商业分析、研究计划或课堂汇报。


[看真实成品](#视觉范例) · [安装并试用](#快速开始) · [查看子技能与作者](#各环节使用的技能与作者)

## 视觉范例

### 封面

![同一学术课题的四个封面方案](assets/visuals/four-covers.jpg)

同一项文献阅读研究，A 用批注纸页表现细读，B 把阅读能力拆成三格，C 用重组的纸页表现知识建构，D 让研究问题成为视觉中心。四版共用蓝白灰色系，均按完整页面排入题名与署名，便于比较。

### 正文范例


| 第 5 页 · 实验证据 | 第 8 页 · 理论整合 |
|---|---|
| [![第5页，比较练习与独立考试表现](assets/visuals/body-05.jpg)](assets/visuals/body-05.jpg) | [![第8页，五项理论与阅读行为的对应关系](assets/visuals/body-08.jpg)](assets/visuals/body-08.jpg) |
| **第 21 页 · 研究框架** | **第 22 页 · 研究设计** |
| [![第21页，中介作用与待检验假设](assets/visuals/body-21.jpg)](assets/visuals/body-21.jpg) | [![第22页，分组、任务和独立测试安排](assets/visuals/body-22.jpg)](assets/visuals/body-22.jpg) |

[阅读选页说明](examples/README.md)

## 快速开始

**第一次使用**，可以直接把下面这句话发给能访问 GitHub 的 Codex：

> 请从 https://github.com/Hanx-lucas/consulting-ppt 安装 consulting-ppt，按 README 解包并检查随附子技能。安装好后告诉我怎么用自己的材料开始。

**手动安装**可用以下命令（macOS、Linux 或 Git Bash）。

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/Hanx-lucas/consulting-ppt.git "${CODEX_HOME:-$HOME/.codex}/skills/consulting-ppt"
cd "${CODEX_HOME:-$HOME/.codex}/skills/consulting-ppt"
python3 scripts/prepare_skills.py
python3 scripts/prepare_skills.py --check
```

也可以从 GitHub 下载 ZIP，解压并将含有 `SKILL.md` 的目录命名为 `consulting-ppt`。Windows 可用 `py -3` 运行这两条 Python 命令。九项随包子技能可离线解包。首次需要 Dashi PPT 时，Agent 先检查本机是否已安装；缺少时从[作者官方仓库](https://github.com/chuspeeism/dashi-ppt-skill)获取。要一次备齐十项，在本技能目录运行：

```bash
python3 scripts/fetch_external.py --only dashi-ppt
python3 scripts/fetch_external.py --only dashi-ppt --check
```

下载脚本使用 Git 获取固定提交，只写入个人的 `.deps/`。具体工具需要的 Node.js、Python 库及图像模型访问权由使用环境提供。[查看子技能版本、许可、收录范围与安装方式](vendor/README.md)。

打开新会话，在材料目录输入：

> 用 $consulting-ppt，根据这个文件夹的材料做一场 15 分钟的案例汇报。先列逐页大纲，再做可编辑 PPTX 和 PDF。封面给四版，正文用蓝白灰。

只想先看结构，可以说「把这篇论文整理成 10 页答辩 PPT 大纲，每页列出主张、证据和主图，先别出稿」。已有商赛大纲时，可以说「沿用现有页序，按参考模板做案例分析 PPT，保留图表的数据表」。

## 六步工作流

| 环节 | 工作与产物 |
|---|---|
| 1 · 读材料、写大纲 | 确定听众和汇报问题，列出每页的结论、证据、来源及主图。已有定稿大纲时保留顺序和引用编号。[大纲模板](assets/逐页大纲模板.md) |
| 2 · 确定正文版式 | 从参考稿提取字体、配色、栅格和图表标注规范。学术内容页用“短语概括：完整判断句”作标题。 |
| 3 · 制作初稿 | 绘制原生图表、表格、流程与框架。数据图提供内嵌工作表，标题、来源和批注保留为文字。 |
| 4 · 精简与核对 | 压缩重复说明，对照材料核对数字、分母、单位和文献。区分研究发现、假设及拟议设计。 |
| 5 · 设计四版封面 | 四个设计技能分别从题材取材，排入真实题名。选定后用原生文字、形状和可替换图像并入主稿。 |
| 6 · 渲染与交付 | 逐页检查字体、溢出、图例及可编辑性，交付大纲、PPTX、PDF，并在制作说明文末列实际使用的作者与技能。 |

[大纲方法](references/outline.md) · [正文视觉规则](references/visuals.md) · [封面创作](references/covers.md) · [交付检查](references/qa.md)

## 各环节使用的技能与作者

下表列出工作流需要使用的子 skill 分工

| 制作环节 | 子技能与项目链接 | 作者或维护者 | 用途 |
|---|---|---|---|
| 读材料、编制逐页大纲、校准学术论证 | [Academic Writing Skills 中文版](https://github.com/WenyuChiou/academic-writing-skills) | Wenyu Chiou | 梳理研究问题，核对每页判断与证据。 |
| 全稿视觉设计、封面 A | [Huashu Design](https://github.com/alchaincyf/huashu-design) | 花叔 · 花生（alchaincyf） | 统一正文栅格与信息层级，构思摄影或实物主视觉。 |
| 商业图表与分析框架 | [Dashi PPT](https://github.com/chuspeeism/dashi-ppt-skill) | chuspeeism | 为变化、比较、结构或决策问题选择主图，明确数据口径。 |
| 图题、批注与结论栏 | [CyberPPT](https://github.com/crazyykhllc-bit/CyberPPT) | CyberPPT contributors | 参照 04 样例处理图文距离、标注位置和结论栏。 |
| 可编辑主稿、封面 D、文件检查 | [PPT Master](https://github.com/hugohe3/ppt-master) | Hugo He（hugohe3） | 生成原生文字、图表和表格，重建选定封面，检查可编辑结构。 |
| 初稿文案精简 | [anti-defensive-writing](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill) | Adkid-Zephyr | 删掉重复说明，保留证据和必要假设。 |
| 学术语言润色 | [Academic Humanizer 双语版](https://github.com/junbolian/academic-humanizer) | Junbo Lian | 统一中英术语，改善句子与论证衔接。 |
| 封面 B | [归藏 PPT Skill](https://github.com/op7418/guizang-ppt-skill) | 归藏（op7418） | 按题材构思编辑式或网格版面。 |
| 封面 C | [Frontend Slides](https://github.com/zarazhangrui/frontend-slides) | Zara Zhang | 从场景、动势或阅读顺序构思静态构图。 |
| 封面主视觉与必要配图 | [ImageGen](https://github.com/openai/skills) | OpenAI | 用环境可用的图像模型生成摄影、物象或插图。 |
