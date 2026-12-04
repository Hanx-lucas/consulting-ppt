# 子技能来源、分发范围与安装

## 仅从作者仓库安装 · Dashi PPT

[Dashi PPT](https://github.com/chuspeeism/dashi-ppt-skill) 由 chuspeeism 维护，负责商业图表与分析框架。项目主体采用 AGPL-3.0，[导出引擎](https://github.com/chuspeeism/dashi-ppt-skill/blob/d2b75389ca056a3a8fb5b997b79a098acce0c189/skills/dashi-ppt/project/packages/html-deck-to-pptx/LICENSE) 采用单独的专有许可，包内 Unicorn Studio SDK 另受[原作者分发条款](https://www.unicorn.studio/docs/faqs/)约束。这个仓库不托管 Dashi 压缩包、导出引擎、SDK 或该包内的字体和场景素材。

Agent 先运行 `python3 scripts/locate_skills.py`。本机缺少 Dashi 时，在本技能根目录运行以下命令。

```bash
python3 scripts/fetch_external.py --only dashi-ppt
python3 scripts/fetch_external.py --only dashi-ppt --check
```

脚本从作者 GitHub 直接获取提交 `d2b75389ca056a3a8fb5b997b79a098acce0c189`，核对提交和入口后装入本地 `.deps/dashi-ppt/`。不会执行上游安装脚本。需要作者的当前完整安装程序时，也可依照[官方安装说明](https://github.com/chuspeeism/dashi-ppt-skill#快速开始)运行 `npx dashi-ppt-skill@latest`；其中 latest 指作者当前发布版。无需将本地下载结果提交到 Git。

## 随包的九项子技能

在技能根目录用 `python3 scripts/prepare_skills.py` 解包，再用 `python3 scripts/prepare_skills.py --check` 逐文件校验。可加 `--only 技能名` 单独准备。固定版本、归档文件名和 SHA-256 见 [manifest.json](manifest.json)。省略的可选素材可通过表中上游链接获取，由相应权利人规定使用条件。

| 项目及上游 | 作者或维护者 | 主要许可 | 此处收录范围 |
|---|---|---|---|
| [huashu-design](https://github.com/alchaincyf/huashu-design) | 花叔 · 花生（alchaincyf） | MIT | 收录设计说明、参考和脚本。完整网页示例、展示图片、贴纸、音乐与前端运行库到作者仓库获取。 |
| [cyber-ppt](https://github.com/chenmisss/cyberppt) | CyberPPT contributors | MIT | 收录工作流、脚本和说明。图标库与配色截图由上游提供；[04 样例](https://github.com/chenmisss/cyberppt/blob/c5fac1420bbe66b71af48d5257c54bbc2e52473a/assets/palette-samples/palette-04.png) 可直接查看。 |
| [ppt-master](https://github.com/hugohe3/ppt-master) | Hugo He（hugohe3） | MIT | 收录制稿工具、结构化模板、有声明的图标及音效。品牌预设、品牌图标和模板内的位图预览未收录。第三方署名见包内 THIRD_PARTY_NOTICES。 |
| [guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill) | 归藏（op7418） | AGPL-3.0 | 收录 AGPL 源文件、模板、脚本和许可证，附本次选集变动说明。截图、背景图和第三方离线 Motion 运行库从上游获取。 |
| [frontend-slides](https://github.com/zarazhangrui/frontend-slides) | Zara Zhang | MIT | 收录上游技能、原创模板、脚本和许可证。 |
| [anti-defensive-writing](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill) | Adkid-Zephyr | MIT | 保留上游入口与原许可证。 |
| [academic-writing-skills-zh-cn](https://github.com/WenyuChiou/academic-writing-skills) | Wenyu Chiou | MIT | 收录中文入口、论证规则和脚本，未收录论文示例图片。 |
| [academic-humanizer-bilingual](https://github.com/junbolian/academic-humanizer) | Junbo Lian | MIT | 保留原许可及来源声明。入口名称区分双语版，本机路径示例已改成相对入口。 |
| [imagegen](https://github.com/openai/skills) | OpenAI | Apache-2.0 | Apache-2.0 说明、脚本及资源。不提供模型、账户或额度。 |

CyberPPT 的版权署名为 CyberPPT contributors。[项目 README 指向的安装仓库](https://github.com/crazyykhllc-bit/CyberPPT) 与本次使用的 [chenmisss 快照](https://github.com/chenmisss/cyberppt/tree/c5fac1420bbe66b71af48d5257c54bbc2e52473a) 分开注明。原技能及第三方组件的各自许可继续适用。
