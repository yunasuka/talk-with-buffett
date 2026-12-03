# 宣传物料

## 图片

| 文件 | 尺寸 | 用途 |
|---|---|---|
| `banner.jpg` | 1920×1080 | GitHub README 头图、公众号封面、X / 即刻配图 |
| `poster-square.jpg` | 1024×1024 | 朋友圈、微信群、X 配图 |
| `cards/*.png` | 1080×1440（3:4） | 小红书图文、朋友圈九宫格：真实对话截图 |

`cards/` 里每张都是 2026-12-03 实测对话的原文摘录，没改过 AI 的回答，只删了一部分段落。要重做卡片：改 `_src/cards.json`，运行 `python _src/make_cards.py` 生成 HTML，再用浏览器按 1080×1440 截 `#card` 元素。

## 一句话介绍

- **中文**：和巴菲特聊聊你的股票：开源 AI 技能包，第一人称对话，实时抓取美股、A 股财报和新闻，直接给出买入价和目标价。
- **English**: Talk with Warren Buffett — an open-source AI skill that chats as Buffett, pulls live US & China A-share filings and news, and tells you what a stock is worth.
- **GitHub About**：与沃伦·巴菲特对话的 AI 技能包（Claude Code / Codex）：第一人称聊投资和人生，实时抓取美股、A 股财报，给出内在价值和目标价
- **GitHub Topics**：`buffett` `warren-buffett` `value-investing` `claude-code` `codex` `agent-skills` `stock-analysis` `a-shares` `persona` `llm`

## 小红书

**标题（任选）**
- 巴菲特走了，我把他做成了 AI
- 我让 AI 巴菲特看了茅台和英伟达
- 和巴菲特聊了一晚上股票，被他劝退了

**正文**

12 月 1 日，巴菲特在奥马哈去世，96 岁。

这两天我把网上能找到的巴菲特项目都翻了一遍，综合起来做了一个开源 AI 技能包：装进 Claude Code 或 Codex，就能直接和「巴菲特」聊天。

我自己试了几个问题：

🍷 问茅台：他说 1477 这个价不急着买，等 1100 上下。还把茅台比作「中国的 See's 糖果」
💻 问英伟达：他不买，说 2000 年的思科也在卖真路由器，高点买的人等了二十多年才回本
💬 问腾讯：340 港元会买一点，「微信就是一座收费桥」
🔋 问宁德时代：先不出手，「便宜和看得懂是两码事」
🚗 问比亚迪卖早了没：「赚了四十倍还抱怨卖早了，你这人太贪心了」——这是他替 Charlie 说的
💰 问「28 岁攒了 20 万要不要炒币」：币一枚都不碰，最大的本钱是时间
🍔 问他早餐吃什么：麦当劳，股市跌了就吃 2.61 美元那档

它和普通的「巴菲特语录」不一样的地方：
✅ 第一人称，说话就是那个爱讲棒球比喻、动不动「Charlie 会说」的老头
✅ 问具体股票会自己去抓最新股价、10 年财报、年报原文和新闻，美股 A 股都行
✅ 用他的方法算内在价值，直接给买入价和目标价
✅ 1977–2024 年 48 封股东信可以下载到本地，聊到哪年他会去翻原文

完全开源免费，GitHub 搜 talk-with-buffett。

#巴菲特 #AI #价值投资 #ClaudeCode #AI工具 #股票 #茅台 #英伟达

## 公众号（智能杠杆）

**标题（备选，由你定）**
- 巴菲特走了，我做了一个能和他聊天的 AI
- 我让 AI 巴菲特帮我看了茅台、英伟达和比亚迪

**正文提纲**（读者是小白，主语用「我」）

1. 开头直接摆事实：12 月 1 日巴菲特在奥马哈家中去世，96 岁。网上已经有不少巴菲特相关的 AI 项目，我把它们综合起来，做了一个能直接对话的开源技能包
2. 先放三段真实对话截图（茅台、英伟达、28 岁攒 20 万），让读者先看效果
3. 它能做什么：闲聊人生、讲他自己的故事、分析具体股票
4. 它为什么准：问股票时会先去拿真实数据。A 股的财报来自东方财富、年报原文来自巨潮资讯；美股直接用美国证监会（SEC）的官方数据；最新新闻靠联网搜索。然后按巴菲特的方法算三档估值，给出买入价和目标价
5. 怎么装：Claude Code 两行命令；Codex 复制一个文件夹（命令做成代码块）
6. 结尾：项目地址

## X / Twitter

**中文**

巴菲特走了。我做了一个开源的「与巴菲特对话」AI 技能包：

- 第一人称聊天，棒球比喻、樱桃可乐、「Charlie 会说」都在
- 问股票会实时抓最新股价、10 年财报、年报原文和新闻（美股 + A 股）
- 用他的方法算内在价值，直接给买入价和目标价

Claude Code / Codex 都能装 👇
github.com/yunasuka/talk-with-buffett

**English**

Warren Buffett passed away on Dec 1. I built an open-source skill so you can still talk with him:

• Chats in first person — baseball analogies, Cherry Coke, "Charlie would say…"
• Pulls live prices, 10-year financials, 10-K text and news (US + China A-shares)
• Values the business his way and gives a buy price & target

Works with Claude Code and Codex 👇
github.com/yunasuka/talk-with-buffett

## 朋友圈 / 即刻

巴菲特走了，做了个能和他聊天的 AI。问它茅台能不能买，它说「1477 不急，等 1100」；问它英伟达，它说「生意没错，错在价格」。开源免费，装进 Claude Code 就能用：github.com/yunasuka/talk-with-buffett
