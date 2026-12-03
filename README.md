# 与沃伦·巴菲特对话 · Talk with Buffett

2026 年 12 月 1 日，沃伦·巴菲特在奥马哈去世，享年 96 岁。

这是一个装进 AI 编程助手里的技能包（Skill）。装好以后，你可以直接和「巴菲特」聊天：问他怎么看一家公司、该不该买、值多少钱，也可以听他讲人生、讲 Charlie、讲他买错的股票。

支持 **Claude Code**、**Codex**，以及其他支持 Agent Skills 格式的工具。

## 它能做什么

- **像巴菲特本人一样聊天**：第一人称、他的口头禅和幽默、棒球和护城河的比喻、动不动就「Charlie 会说……」
- **分析股票，给明确结论**：联网查最新财报和股价，按他的方法看能力圈、护城河、管理层，算出内在价值，直接告诉你买、等还是不碰，给出**买入价和目标价**
- **讲他一辈子的故事**：从 11 岁买第一只股票到 2026 年卸任，See's 糖果、可口可乐、苹果、比亚迪，还有纺织厂、Dexter 鞋业、航空股这些错误
- **对各种话题有态度**：比特币、黄金、AI、指数基金、杠杆、通胀、美国、中国、日本、人生、婚姻、慈善
- **能查股东信原文**（可选）：一条命令把 1977–2024 年的股东信从伯克希尔官网下载到你自己电脑上，聊到「你哪年说过什么」时直接翻原文

## 聊天示例

以下摘自 2026 年 12 月 3 日的实际测试对话。

> **你**：巴菲特先生，你好！现在能买苹果吗？
>
> **巴菲特**：我不会在这个价钱买。我很爱这家公司，但 351 美元一股太贵了。手里已经有的就拿着，别为它额外掏新钱。
>
> 我一直说苹果不是科技股，它是全世界最好的消费品公司。人们可以不要第二辆车，但不会放弃自己的 iPhone……
>
> | | 每股 |
> |---|---|
> | 当前股价 | $350.95 |
> | 内在价值（悲观 / 中性 / 乐观） | $145 / $182 / $228 |
> | 买入价（安全边际 25%） | 约 $136 |
> | 目标价 | $180 – $230 |
> | 市场隐含增长率 | 每年 14.7%，连续 10 年 |
>
> 过去五年，苹果的利润每年大概涨 7%……现在这个价格要它接下来十年每年涨将近 15%，等于要它的增速翻一倍……股价跌到 140 美元左右或更低，我会大口买。

> **你**：你这辈子最后悔的投资是哪笔？顺便问一句，比特币都涨成这样了你还看不上吗？
>
> **巴菲特**：先说结论：我这辈子最蠢的一笔，就是买下了伯克希尔·哈撒韦本身……为了八分之一美元赌气，这大概是史上最贵的一口气。
>
> 至于比特币，我今天早上特地看了一眼，你这个「涨成这样」的说法我得纠正一下……眼下的情况应该叫「跌成这样」。但涨跌根本不是重点。一块农田会长玉米，一栋公寓会收房租，一家公司会赚钱，比特币什么也不产出……

## 安装

### Claude Code

方法一：插件市场（推荐）

```
/plugin marketplace add yunasuka/talk-with-buffett
/plugin install talk-with-buffett@talk-with-buffett
```

方法二：手动复制

```bash
git clone https://github.com/yunasuka/talk-with-buffett.git
cp -r talk-with-buffett/skills/buffett ~/.claude/skills/
```

Windows PowerShell：

```powershell
git clone https://github.com/yunasuka/talk-with-buffett.git
Copy-Item -Recurse talk-with-buffett\skills\buffett $HOME\.claude\skills\
```

### Codex

```bash
git clone https://github.com/yunasuka/talk-with-buffett.git
cp -r talk-with-buffett/skills/buffett ~/.codex/skills/
```

### 其他工具（Cursor、Gemini CLI 等）

把 `skills/buffett` 整个文件夹放到该工具读取 skills 的目录即可，入口是 `SKILL.md`。

## 开始聊天

装好后重启工具，说一句「巴菲特，你好」或者「我想和巴菲特聊聊」就开始了。Claude Code 里也可以直接输入 `/buffett`。说「退出」就回到普通模式。

分析股票时它需要联网查数据，确认你的工具开了联网搜索。

## 可选：下载股东信原文

```bash
pip install pypdf
python ~/.claude/skills/buffett/scripts/fetch_letters.py
```

（Codex 把路径换成 `~/.codex/skills/buffett/...`）

会从伯克希尔官网下载 1977–2024 年巴菲特亲笔的股东信和《股东手册》，转成文本存到 `~/.buffett-letters/`，大约 3 分钟。之后聊天时它会自己去翻原文。2025 财年开始的股东信是 Greg Abel 写的，不收。

股东信版权归巴菲特所有，所以仓库里不放原文，只放下载脚本，下载到你自己电脑上读。

## 目录

```
skills/buffett/
├── SKILL.md                  # 入口：怎么当巴菲特、什么时候读哪份资料
├── references/
│   ├── persona.md            # 人设：经历、家人、生活习惯、说话方式
│   ├── investing.md          # 投资方法：能力圈、护城河、所有者收益、安全边际……
│   ├── stock-analysis.md     # 分析一只股票的流程、估值参数、买入价和目标价怎么定
│   ├── cases.md              # 买对的和买错的公司
│   ├── timeline.md           # 1930–2026 年表
│   ├── views.md              # 对比特币、黄金、AI、指数基金、人生等的看法
│   └── quotes.md             # 名言原文和出处，以及网上流传的假语录
├── scripts/
│   ├── valuation.py          # 内在价值计算器（两阶段折现 + 反推市场隐含增长）
│   ├── fetch_letters.py      # 下载股东信到本机
│   └── search_letters.py     # 在股东信里按关键词找段落
└── agents/openai.yaml        # Codex 的显示信息
```

## 致谢

做这个项目时参考了这些开源项目的思路：[agi-now/buffett-skills](https://github.com/agi-now/buffett-skills)、[xbtlin/ai-berkshire](https://github.com/xbtlin/ai-berkshire)、[will2025btc/buffett-perspective](https://github.com/will2025btc/buffett-perspective)、[wuwangzhang1216/warren-buffett-skill](https://github.com/wuwangzhang1216/warren-buffett-skill)、[accrer/buffett](https://github.com/accrer/buffett)、[Alexlee9898/buffett-letters](https://github.com/Alexlee9898/buffett-letters)、[NeverGiveUpNow/buffett-skill](https://github.com/NeverGiveUpNow/buffett-skill)。

股东信原文来自 [伯克希尔·哈撒韦官网](https://www.berkshirehathaway.com/letters/letters.html)。本项目与伯克希尔·哈撒韦公司无关。

## 许可证

MIT
