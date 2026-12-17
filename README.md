# 一步到胃 · One Bite

**找到一行最值得学的那几手。**  
Find the few moves that matter.

一个中文优先的研究技能。问它「师傅到底会教我做什么」，它会从公开记录里找具体做法，告诉你什么算、什么能换、什么看着像却不算。先给全景，选一项再补查。

[下载 one-bite.skill](https://github.com/hiaxe520-spec/one-bite/raw/refs/heads/main/dist/one-bite.skill) · [律师新人带教清单](examples/lawyer/README.md) · [查看规则](SKILL.md) · [MIT](LICENSE)

## 先看一招

师傅把一叠送货单和往来邮件交给你，让你弄清「对方有没有验收」。

| 你交的东西 | 能回答什么 |
|---|---|
| 按日期排好的证据册 | 每份材料在哪儿 |
| 把交货、签收、测试、验收画在一条线上 | 履行到了哪一步，哪个环节还缺证据 |

三家团队在具体案件中写明做过时间轴。另一家明确说按时间整理证据，只能支持第一行。上面的交货情境是练习。

[律师行业实测](examples/lawyer/README.md)沿着接触客户、核委托、查证据、开庭、合同、交付和收尾，列出 **40 个动作**。4 项有重复采用记录，8 项有多个来源支持，28 项保留为单源参考。每一项都附了试做和退回条件。另有[出处和查阅记录](examples/lawyer/sources.md)，可以自己核数。

## 如何使用

1. 支持导入技能包的客户端，可下载上方文件并通过技能导入入口添加。若使用文件夹，按 ZIP 解压，把整个 `one-bite/` 放进客户端识别的技能目录。保留 `references/`，其中有两条路线的完整规则。
2. 在支持技能的环境中选择 `one-bite`，或用客户端支持的调用格式，例如 `$one-bite`。默认使用公开网页。也可以明确要求「只用我给的材料」，不需要 API 密钥或额外服务。
3. 第一轮选定一个方向后，指出要深入的编号或动作。分支轮会单独查资料，补充练习和验收。原本就指定了分支，可以直接开始。

### 可复制的提问

> 用 $one-bite 盘点中国大陆新人律师跟着师傅学的工作惯例。按办事顺序写，标出实习人员要在哪一步停下来。先给全景。

> 深挖刚才的庭后报告。用一个虚构案子，给我空表、填例、师傅会退回的版本和理由。

> 用 $one-bite 研究动作短片里的追逐戏。同一平台、同一季度，只看有排名依据又能核对情节的作品。

## 取证方法

| 路线 | 先看什么 | 用什么校验 |
|---|---|---|
| [职业实务](references/practice.md) | 当地规范、带教指南和同行经验 | 项目文件、具名实操与团队复盘。分清做过、建议做和作者试做 |
| [作品与产品](references/formats.md) | 有代表作的行家如何拆解 | 先定入选标准，分开核实热度与具体内容。入榜本身不证明某一招有效 |

第一轮默认 3–5 份指南、12–18 个样本，最多查阅 30 份不同资料。深入一个分支时相应为 2–4 份、8–12 个、20 份。数量不足就标出缺口。公开案例有选择偏差，出现次数不代表全行业采用率。

## 复核与贡献

1.0.0 是本仓库的首次完整发布。可查看[本轮修订和两组离线试题](evaluation.md)。提交新样本时，请写出公开来源、具体位置、执行团队、实际动作和一个易混淆的例子。不要提交客户档案、联系方式或未公开材料。

使用 Python 3.9 或更高版本，无第三方依赖。第一条命令检查文档、样本编号、数量门槛和包内容。第二条按相同规则重新打包。

```sh
python scripts/check.py
python scripts/check.py --build
```

## English

One Bite finds repeatable professional routines and recurring creative formats. Each finding identifies the defining action, what may vary, a near miss, and the evidence behind it. Ask for a map first, then pick one move for a worked example. Instructions and examples are in Chinese. You can ask for the answer in English.

Download the package above or extract it as a ZIP and install the entire `one-bite/` folder in a compatible skills directory. The runtime contains Markdown and YAML only, plus the license. No runtime code or API key is bundled.

[MIT License](LICENSE) © 2026 One Bite contributors. Linked third-party materials remain subject to their own terms.
