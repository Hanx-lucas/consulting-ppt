# 按环节调用子技能

先用 [prepare_skills.py](../scripts/prepare_skills.py) 准备九项离线子技能，再用 [locate_skills.py](../scripts/locate_skills.py) 查找入口。Dashi PPT 缺失时，从作者仓库运行[固定版本下载脚本](../scripts/fetch_external.py)。进入各技能前先读对应 SKILL.md。完整版权归属与可选素材的安装方式见[清单](../vendor/README.md)。

| 环节 | 实际调用 | 在本项目应产出什么 |
|---|---|---|
| 论证与大纲 | 本包的大纲流程；学术项目用 `academic-writing-skills-zh-cn` | 从材料到逐页判断、证据及主图的映射。核对目录和研究状态。 |
| 视觉设计 | `huashu-design` | 正文栅格、图文比例和阅读层级；封面 A 的主题、视觉焦点及构图。 |
| 图表与框架 | `dashi-ppt` | 根据比较、变化、构成或过程选图，给出画图数据、单位、标签和标注位置。复杂商业图可在有授权且环境可用时用 think-cell，通用路径为原生 Office 图表。 |
| 图题、批注、结论栏 | `cyber-ppt` 的 04 样例 | 查看[上游 04 配色样例](https://github.com/chenmisss/cyberppt/blob/c5fac1420bbe66b71af48d5257c54bbc2e52473a/assets/palette-samples/palette-04.png)或已安装完整版的同名图片。对齐图题和标注，结论栏解释“这个差异意味着什么”。04 指样例，包名为 cyber-ppt。 |
| 原生主稿与封面 D | `ppt-master` | 优先用原生文字、形状、图表和表格搭建。采用 SVG 时走子技能的可编辑 DrawingML 路径。按模板修订优先保留既有原生对象。 |
| 初稿压缩 | `anti-defensive-writing` | 删空话，保留证据与测算条件，读回标题与图表。 |
| 教育学等学术稿润色 | `academic-writing-skills-zh-cn`；需要调整表达时加 `academic-humanizer-bilingual` | 先校对研究问题与证据，再统一术语、压缩句子。分别检查书目信息和原文对具体观点的支持。 |
| 封面 B | `guizang-ppt-skill` | 根据选题选择编辑式或网格构图，以材料里的对象决定版心、主次与负空间。 |
| 封面 C | `frontend-slides` | 用场景、交互状态或视觉顺序构思，从中选最能说明课题的一帧，重建为静态 PPT。 |
| 四版视觉草图与必要配图 | `imagegen` | 一版一个独立提示词，用本环境可用的最新图像生成模型探索该页所需的主视觉或构图。每版都要完成原生标题和元信息，再渲染整页。模型不承担数据制图或参考文献撰写。 |

若本机没有某个样例或子技能，先找项目工具目录和宿主已安装入口。可按该行的设计职责完成其余工作，说明实际使用的方法。仅在有真实调用与产出时署该技能的名。没有图像模型时，可交付独立构图草案并标明生成状态。不要把参考图改名当作新生成结果。
