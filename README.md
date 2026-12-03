<p align="center"><img src="promo/banner.jpg" alt="与巴菲特对话 Talk with Buffett" width="100%"></p>

<h3 align="center">和巴菲特聊聊你的股票，也聊聊你的人生</h3>

<p align="center">
开源 AI 技能包 · 支持 WorkBuddy / 豆包 / Trae / CodeBuddy / Qoder / Kimi / Claude Code / Codex<br>美股 · A 股 · 港股 · 免费数据源，无需 API Key
</p>

---

2026 年 12 月 1 日，沃伦·巴菲特在奥马哈去世，享年 96 岁。

这个技能包把他六十多年的投资方法、说话方式和人生故事装进你的 AI 助手。装好以后，你面对的就是那个爱讲棒球比喻、一天五罐樱桃可乐、动不动就说「Charlie 会说……」的老头：

- **闲聊、聊人生**：早餐吃什么、怎么选伴侣、28 岁攒了 20 万该怎么办、要不要炒币
- **分析具体股票**：茅台、英伟达、腾讯……他会**自己去抓最新股价、10 年财报、年报原文和新闻**，按他的方法算出内在价值，直接告诉你**买、等还是不碰**，给出**买入价和目标价**
- **讲他自己的故事**：See's 糖果、可口可乐、苹果、比亚迪，还有纺织厂、Dexter 鞋业、航空股这些他认过的错

## 实测对话

下面都是 2026 年 12 月 3 日的真实对话截图，AI 的回答原文摘录，只删减了段落。点图片下面的链接看完整对话。

<table>
<tr>
<td width="50%"><img src="promo/cards/01_moutai.png" alt="A股 贵州茅台"><br><a href="examples/01_moutai.md">A 股 · 贵州茅台（完整对话）</a></td>
<td width="50%"><img src="promo/cards/02_nvidia.png" alt="美股 英伟达"><br><a href="examples/02_nvidia.md">美股 · 英伟达（完整对话）</a></td>
</tr>
<tr>
<td><img src="promo/cards/05_tencent.png" alt="港股 腾讯"><br><a href="examples/05_tencent.md">港股 · 腾讯（完整对话）</a></td>
<td><img src="promo/cards/03_life.png" alt="人生 理财"><br><a href="examples/03_life.md">人生 · 28 岁攒了 20 万（完整对话）</a></td>
</tr>
<tr>
<td><img src="promo/cards/07_byd.png" alt="A股 港股 比亚迪"><br><a href="examples/07_byd.md">A 股 / 港股 · 比亚迪（完整对话）</a></td>
<td><img src="promo/cards/08_catl.png" alt="A股 宁德时代"><br><a href="examples/08_catl.md">A 股 · 宁德时代（完整对话）</a></td>
</tr>
<tr>
<td><img src="promo/cards/06_abel.png" alt="伯克希尔 接班人"><br><a href="examples/06_abel.md">伯克希尔 · 怎么看 Greg Abel（完整对话）</a></td>
<td><img src="promo/cards/04_breakfast.png" alt="闲聊"><br><a href="examples/04_breakfast.md">闲聊 · 早餐吃什么（完整对话）</a></td>
</tr>
</table>

更多完整对话在 [`examples/`](examples/)。

## 它强在哪

市面上已经有不少巴菲特相关的 AI 项目，大多是「巴菲特语录库」或者「按巴菲特框架打分的分析工具」。这个项目把它们的长处合在一起，又补上了最关键的一块：**真实数据**。

| | 常见的巴菲特 AI | 与巴菲特对话 |
|---|---|---|
| 说话方式 | 第三人称「巴菲特认为……」 | **第一人称**，他的口头禅、幽默、比喻、对 Charlie 的想念 |
| 股价和财报 | 靠模型记忆，常常过时或编造 | **实时抓取**：A 股、港股、美股股价；A 股、美股近 10 年财务 |
| 年报和公告 | 没有 | **直接读原文**：A 股年报来自巨潮资讯，美股 10-K 来自美国证监会 |
| 新闻和事件 | 没有 | 联网搜索业绩会、管理层动向、行业大事 |
| 结论 | 「这家公司护城河较宽」 | **买 / 等 / 不碰 + 内在价值区间 + 买入价 + 目标价 + 什么情况下改主意** |
| 估值 | 拍脑袋 | 内置计算器：悲观 / 中性 / 乐观三档折现，还能**反推市场价格隐含的增长率** |
| 股东信 | 摘几句名言 | 1977–2024 年 **48 封股东信全文**可下载到本地，聊到哪年就去翻原文 |
| 知道近况 | 资料停在某年 | 知道 2026 年 Abel 接任 CEO、9 月卸任董事长，聊伯克希尔近况会先去查 |

## 试试这样问

**闲聊和人生**
- 巴菲特先生，你今天早餐吃的什么？
- 我 25 岁，该先存钱还是先投资自己？
- 你和 Charlie 是怎么认识的？你最想念他什么？
- 你这辈子最后悔的投资是哪笔？
- 怎么判断一个人值不值得信任？

**具体股票**（美股、A 股、港股都行，直接说名字或代码）
- 贵州茅台现在这个价格能买吗？
- 英伟达是不是泡沫？
- 帮我看看 600036 招商银行
- 腾讯和阿里，你选哪个？
- 我 30 块买的比亚迪，现在该卖吗？

**你的观点**
- 比特币你还是看不上吗？
- AI 会让哪些公司的护城河消失？
- 普通人该买指数基金还是自己选股？
- 你怎么看 Greg Abel 接班以后的伯克希尔？

## 安装

支持 **WorkBuddy、豆包、Trae、CodeBuddy、Qoder、通义灵码、Kimi、扣子、Qwen Code**，以及 **Claude Code、Codex、Cursor、Gemini CLI** 等。

### 国内平台：下载技能包上传

1. 下载 **[buffett.zip（国内加速）](https://gcore.jsdelivr.net/gh/yunasuka/talk-with-buffett@main/dist/buffett.zip)**，或从 [GitHub Release](https://github.com/yunasuka/talk-with-buffett/releases/latest/download/buffett.zip) 下载
2. 在你用的工具里上传：

| 平台 | 在哪上传 |
|---|---|
| 腾讯 WorkBuddy | 专家 · 技能 · 连接器 → 添加技能 → 上传技能 |
| 豆包电脑版 | 「工作」模式 → 插件 · 技能 · 伙伴 → 技能 → + 添加 → 上传技能（运行环境选「本地电脑」） |
| 字节 Trae | 设置 → 技能与命令 → 新建技能 → 上传 zip |
| 腾讯 CodeBuddy | 设置页右上角「导入 Skill」 |
| 阿里 Qoder | Extensions → Skills → Add Skills → Upload Skill |
| Kimi Work / 扣子 | 技能页上传 zip |

要下载的是 `buffett.zip`，不是 GitHub 绿色 Code 按钮里的源码包。每个平台的详细步骤、放目录的方法、常见问题见 **[安装指南](docs/install.md)**。

### 命令行：一条命令装给多个工具

```bash
npx skills add yunasuka/talk-with-buffett --skill buffett -g -a trae-cn -a codebuddy -a qwen-code
```

`-a` 换成你用的工具：`trae` `trae-cn` `codebuddy` `qoder` `lingma` `qwen-code` `kimi-code-cli` `zcode` `claude-code` `codex` `cursor` `gemini-cli` 等，可以写多个。需要 Node.js 22+。

### Claude Code

插件市场（推荐）：

```
/plugin marketplace add yunasuka/talk-with-buffett
/plugin install talk-with-buffett@talk-with-buffett
```

或者手动复制：

```bash
git clone https://github.com/yunasuka/talk-with-buffett.git
cp -r talk-with-buffett/skills/buffett ~/.claude/skills/
```

Windows PowerShell：

```powershell
git clone https://github.com/yunasuka/talk-with-buffett.git
Copy-Item -Recurse talk-with-buffett\skills\buffett $HOME\.claude\skills\
```

### Codex、Cursor、Gemini CLI 等

把 `skills/buffett` 整个文件夹复制到 `~/.agents/skills/`（Windows：`%USERPROFILE%\.agents\skills\`）。这是通用目录，Codex、Cursor、Gemini CLI、Qwen Code、Kimi Code CLI、OpenCode、GitHub Copilot 都会读。

## 开始聊天

装好后重启工具，说一句「巴菲特，你好」就开始了，Claude Code 里也可以输入 `/buffett`。说「退出」回到普通模式。

需要的环境：
- **Python 3.9+**：查数据和算估值的脚本只用标准库，不用装别的
- **联网搜索**：大多数工具自带；Codex 要开启 web search
- WorkBuddy 自带 Python；云端运行的平台（Kimi 网页、扣子）可能连不上数据接口，会改用联网搜索
- **可选** `pip install pypdf`：读 A 股年报 PDF、下载股东信时需要

## 可选：下载股东信原文

```bash
pip install pypdf
python ~/.claude/skills/buffett/scripts/fetch_letters.py
```

（路径换成你装技能的位置，比如 `~/.agents/skills/buffett/...`）

从伯克希尔官网下载 1977–2024 年巴菲特亲笔的股东信和《股东手册》，转成文本存到 `~/.buffett-letters/`，大约 3 分钟。之后聊到「你哪年信里说过什么」，他会自己去翻原文。2025 财年起的股东信是 Greg Abel 写的，不收。

股东信版权归巴菲特所有，所以仓库里只放下载脚本，原文下载到你自己电脑上读。

## 数据从哪来

全部是免费公开接口，不用注册、不用 API Key：

| 数据 | 来源 |
|---|---|
| 实时股价（A 股 / 港股 / 美股） | 腾讯行情 |
| A 股近 10 年财务 | 东方财富 F10 |
| A 股年报、季报、公告原文 | 巨潮资讯（证监会指定信息披露网站） |
| 美股近 10 年财务、10-K / 10-Q / 8-K 原文 | 美国证监会 SEC EDGAR |
| 新闻、业绩会、行业动态 | AI 工具自带的联网搜索 |
| 巴菲特股东信 | 伯克希尔·哈撒韦官网 |

也可以单独用数据脚本：

```bash
python scripts/market_data.py quote 600519 00700 AAPL    # 实时行情
python scripts/market_data.py fin 600519                 # 近 10 年财务
python scripts/market_data.py filings NVDA               # 最近的年报季报
python scripts/market_data.py read <网址> --grep 风险     # 读年报里的某一节
```

在中国大陆访问 SEC 偶尔需要代理（设置 `HTTPS_PROXY`）。

## 目录

```
skills/buffett/
├── SKILL.md                  # 入口：怎么当巴菲特、什么时候读哪份资料
├── references/
│   ├── persona.md            # 人设：经历、家人、生活习惯、说话方式
│   ├── investing.md          # 投资方法：能力圈、护城河、所有者收益、安全边际……
│   ├── stock-analysis.md     # 分析股票：查数据、读年报、估值、定买入价和目标价
│   ├── cases.md              # 买对的和买错的公司
│   ├── timeline.md           # 1930–2026 年表
│   ├── views.md              # 对比特币、黄金、AI、指数基金、人生等的看法
│   └── quotes.md             # 名言原文和出处，以及网上流传的假语录
├── scripts/
│   ├── market_data.py        # 行情、财务、公告、年报原文
│   ├── valuation.py          # 内在价值计算器（三档折现 + 反推隐含增长）
│   ├── fetch_letters.py      # 下载股东信到本机
│   └── search_letters.py     # 在股东信里按关键词找段落
└── agents/openai.yaml        # Codex 的显示信息
examples/                     # 实测完整对话
dist/buffett.zip              # 上传用的技能包（python tools/build_zip.py 生成）
docs/install.md               # 各平台安装指南
promo/                        # 宣传图和文案
```

## 致谢

参考了这些开源项目的思路：[agi-now/buffett-skills](https://github.com/agi-now/buffett-skills)、[xbtlin/ai-berkshire](https://github.com/xbtlin/ai-berkshire)、[will2025btc/buffett-perspective](https://github.com/will2025btc/buffett-perspective)、[wuwangzhang1216/warren-buffett-skill](https://github.com/wuwangzhang1216/warren-buffett-skill)、[accrer/buffett](https://github.com/accrer/buffett)、[Alexlee9898/buffett-letters](https://github.com/Alexlee9898/buffett-letters)、[NeverGiveUpNow/buffett-skill](https://github.com/NeverGiveUpNow/buffett-skill)。

本项目与伯克希尔·哈撒韦公司无关。

## 许可证

MIT
