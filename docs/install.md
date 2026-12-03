# 安装指南：国内外各平台

技能是标准的 Agent Skills 格式，一个 `buffett` 文件夹，入口是 `SKILL.md`。国内主流 AI 工具基本都能直接装，只是方式不同：

- **桌面 / 网页产品**（WorkBuddy、豆包电脑版、扣子、Kimi）：下载 zip，在「技能」页上传
- **编程工具**（Trae、CodeBuddy、Qoder、通义灵码、Qwen Code、Kimi CLI、ZCode）：上传 zip，或者把文件夹放进指定目录，或者一条命令装好

## 第一步：下载技能包

| 下载方式 | 链接 |
|---|---|
| 国内镜像（推荐） | https://gcore.jsdelivr.net/gh/yunasuka/talk-with-buffett@main/dist/buffett.zip |
| 国内镜像（备用） | https://fastly.jsdelivr.net/gh/yunasuka/talk-with-buffett@main/dist/buffett.zip |
| GitHub Release | https://github.com/yunasuka/talk-with-buffett/releases/latest/download/buffett.zip |

一个打不开就换下一个。

注意：
- 下载的是 **`buffett.zip`**，不是 GitHub 页面上绿色 Code 按钮里的源码压缩包（那个包外面多套了几层目录，平台识别不了）
- `buffett.zip` 解压后 `SKILL.md` 就在最外层。需要「放进目录」的平台，先新建一个叫 `buffett` 的文件夹，把 zip 解压到里面

## 第二步：按你用的平台安装

### 推荐程度一览

| 平台 | 安装方式 | 实时抓数据 | 推荐 |
|---|---|---|---|
| 腾讯 WorkBuddy | 上传 zip | ✅ 自带 Python | ⭐⭐⭐ 小白首选 |
| 豆包电脑版 | 上传 zip（「工作」模式） | ✅ 选「本地电脑」时 | ⭐⭐⭐ |
| 字节 Trae（国内版 / 国际版） | 上传 zip 或放目录 | ✅ | ⭐⭐⭐ |
| 腾讯 CodeBuddy | 导入 Skill 或放目录 | ✅ | ⭐⭐⭐ |
| 阿里 Qoder / QoderWork | 上传 zip、粘贴 GitHub 链接或放目录 | ✅ | ⭐⭐⭐ |
| 通义灵码（独立 IDE） | 放目录 | 看本机环境 | ⭐⭐ |
| Qwen Code / Kimi Code CLI / 智谱 ZCode / MiniMax Code | 一条命令或放目录 | ✅ | ⭐⭐ |
| Kimi 网页 / Kimi Work | 粘贴 GitHub 链接 / 上传 zip | ⚠️ 云端沙箱，可能连不上数据接口 | ⭐⭐ |
| 扣子 Coze | 上传 zip | ⚠️ 云端沙箱，可能连不上数据接口 | ⭐ |
| Claude Code / Codex / Cursor / Gemini CLI 等 | 见 README「安装」 | ✅ | ⭐⭐⭐ |

「实时抓数据」指技能里的 Python 脚本能不能直接拉股价、财报和年报。打 ⚠️ 的平台，技能会自动改用联网搜索拿数据，照样能聊、能给结论，只是数字没有脚本那么全。

---

### 腾讯 WorkBuddy

1. 打开 WorkBuddy，左侧点「专家 · 技能 · 连接器」，进入技能页
2. 点「添加技能」→「上传技能」
3. 把下载的 `buffett.zip` 拖进去，导入后会自动配置
4. 新开一个对话，说「巴菲特，你好」

WorkBuddy 自带 Python 运行环境，不用另装。只能在对话里让它「装技能」的，限于技能市场里已有的，自己的包要走「上传技能」。

官方文档：[WorkBuddy 技能](https://cloud.tencent.com/document/product/1831/134432)

### 豆包电脑版

1. 切到「工作」模式
2. 左侧「插件 · 技能 · 伙伴」→「技能」→ 右上角「+ 添加」→「上传技能」
3. 选 `buffett.zip`（或解压后的 `buffett` 文件夹）
4. 运行环境选 **「本地电脑」**。云电脑的沙箱闲置一段时间会被销毁，装的东西会丢，数据接口也可能连不上

官方文档：[豆包 · 使用技能](https://www.doubao.com/work/docs/zh-cn/articles/081010973544-skills)

### 字节 Trae

**方法一：界面上传**
设置 → 技能与命令 → 新建技能 → 上传 `buffett.zip`

**方法二：放目录**
把解压出来的 `buffett` 文件夹放到：

| 版本 | macOS / Linux | Windows |
|---|---|---|
| 国内版 | `~/.trae-cn/skills/buffett/` | `%USERPROFILE%\.trae-cn\skills\buffett\` |
| 国际版 | `~/.trae/skills/buffett/` | `%USERPROFILE%\.trae\skills\buffett\` |

只想在某个项目里用，就放到项目里的 `.trae/skills/buffett/`（项目要设为可信目录）。

官方文档：[Trae 国内版](https://docs.trae.cn/ide_skills) · [Trae 国际版](https://docs.trae.ai/ide/skills)

### 腾讯 CodeBuddy（IDE 和 CLI）

- IDE：设置页右上角「导入 Skill」，选 `buffett.zip`
- 或者放目录：`~/.codebuddy/skills/buffett/`（Windows：`%USERPROFILE%\.codebuddy\skills\buffett\`）；项目级放 `.codebuddy/skills/buffett/`
- CLI 里输入 `/skills` 能看到已加载的技能

官方文档：[CodeBuddy IDE Skills](https://www.codebuddy.cn/docs/ide/Features/Skills) · [CodeBuddy CLI Skills](https://www.codebuddy.ai/docs/cli/skills)

### 阿里 Qoder / QoderWork

| 产品 | 安装方式 |
|---|---|
| Qoder IDE | Extensions → Skills → Add Skills → Upload Skill，选 `buffett.zip`（不能直接传文件夹） |
| QoderWork | 直接粘贴链接：`https://github.com/yunasuka/talk-with-buffett/tree/main/skills/buffett`；或放到 `~/.qoderwork/skills/buffett/` |
| Qoder CLI | 放到 `~/.qoder/skills/buffett/`，然后 `/skills reload` |
| Qoder CN CLI | 放到 `~/.qoder-cn/skills/buffett/` |

官方文档：[Qoder IDE](http://docs.qoder.com/qoder/skills) · [QoderWork](http://docs.qoder.com/qoderwork/skills) · [Qoder CLI](http://docs.qoder.com/cli/Skills)

### 通义灵码

放到 `~/.lingma/skills/buffett/`（Windows：`%USERPROFILE%\.lingma\skills\buffett\`），重启灵码 IDE，输入 `/` 能看到技能。项目级放 `.lingma/skills/buffett/`。

目前只确认**灵码独立 IDE** 支持技能；PyCharm 等 IDE 里的灵码插件有用户反馈识别不到。

官方文档：[通义灵码 Skills](https://help.aliyun.com/zh/lingma/user-guide/skills)

### Kimi

- **Kimi 网页 / App（Agent 模式）**：在对话里粘贴 `https://github.com/yunasuka/talk-with-buffett/tree/main/skills/buffett`，让它安装这个技能
- **Kimi Work 桌面端**：上传 `buffett.zip`
- **Kimi Code CLI**：见下面「命令行工具」，装好后用 `/skill:buffett` 调用

网页版跑在云端沙箱里，抓 SEC、东方财富等接口可能不通，会改用联网搜索。

官方说明：[Kimi Skills](https://www.kimi.com/features/skills)

### 扣子 Coze

- **扣子编程**：「技能」页上传 `buffett.zip`。技能目前只能在扣子的对话里用，智能体、工作流里还调不到
- **扣子桌面端**：打开「允许访问本地文件」后，会扫描本机的技能目录；也可以在「设置 → 本机技能扫描」里把解压后的 `buffett` 文件夹加进去

云端沙箱访问海外网站（比如美股数据用的 SEC）可能受限。

官方文档：[扣子技能常见问题](https://docs.coze.cn/guides_skill_faq)

### 命令行工具：一条命令装好

装了 Node.js（22 以上）的话，用开源的 [skills](https://github.com/vercel-labs/skills) 安装器，一次装给多个工具：

```bash
npx skills add yunasuka/talk-with-buffett --skill buffett -g -a trae-cn -a codebuddy -a qwen-code
```

`-a` 后面换成你用的工具，可以写多个：

| 工具 | 参数 |
|---|---|
| Trae 国内版 / 国际版 | `trae-cn` / `trae` |
| CodeBuddy | `codebuddy` |
| Qoder / Qoder CN | `qoder` / `qoder-cn` |
| 通义灵码 | `lingma` |
| Qwen Code | `qwen-code` |
| Kimi Code CLI | `kimi-code-cli` |
| 智谱 ZCode | `zcode` |
| MiniMax Code | `minimax-code` |
| Claude Code / Codex / Cursor / Gemini CLI | `claude-code` / `codex` / `cursor` / `gemini-cli` |

它会把技能装到 `~/.agents/skills/buffett/`，再链接到各个工具的目录。国内下载慢可以先设 npm 镜像：`npm config set registry https://registry.npmmirror.com`。

**不想装 Node 的话**：把解压出来的 `buffett` 文件夹复制到 `~/.agents/skills/buffett/`（Windows：`%USERPROFILE%\.agents\skills\buffett\`）。这是通用目录，Qwen Code、Kimi Code CLI、ZCode、MiniMax Code、Cursor、Gemini CLI、Codex 等都会读；Trae 要在「设置 › 技能与命令」里打开「启用 .agents 技能目录」。

## 常见问题

**装好了但它不认识「巴菲特」？**
- 新开一个对话，或者重启工具
- 检查目录层级：必须是 `skills/buffett/SKILL.md`，不能是 `skills/buffett/buffett/SKILL.md`，也不能只拷了 `SKILL.md`
- 直接说「用 buffett 技能和我聊」，或者在支持斜杠命令的工具里输入 `/buffett`

**问股票时它说脚本跑不起来？**
- 需要 Python 3.9 以上。Windows 装 Python 时勾选「Add python.exe to PATH」
- WorkBuddy 自带 Python，不用管
- 读 A 股年报 PDF、下载股东信还需要 `pip install pypdf`，不装也能聊，只是读不了 PDF 原文
- 脚本跑不了时技能会自动改用联网搜索，照样给结论

**美股数据抓不到？**
美股财务和 10-K 来自美国证监会 SEC，在国内偶尔要代理。A 股、港股和行情接口都在国内，直连就行。

**怎么更新？**
- 上传 zip 安装的：删掉旧技能，重新下载 `buffett.zip` 上传
- `npx skills` 安装的：再跑一次同样的命令
- 放目录的：用新解压的 `buffett` 文件夹覆盖旧的
