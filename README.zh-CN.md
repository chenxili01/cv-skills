# career-canvas

**一份经历档案，每个岗位一份定制简历。**

[English](README.md) · MIT 许可证 · 适用于 Claude（Claude Code 和 claude.ai）的 skills

career-canvas 是一套给求职者用的 Claude skills，一共四个。你的经历只需要讲一次，skill 会把它整理成一个 Markdown 文件，也就是你的**经历档案**。之后每拿到一份 JD，它会挑出相关的经历，只追问缺的部分，再用你自己的语气写一份一页的简历。简历里的每一句话，都能在档案里找到出处。

这套 skill 来自一次真实的中英双语求职，投递的岗位类型很多。里面大部分规则，都是在那次求职中踩过的坑。整个流程的测试方法是：起一个全新的 Claude 会话，只给它档案和 JD，看它能不能独立做出合格的简历。

## 包含什么

| Skill | 做什么 | 什么时候用 |
|---|---|---|
| **career-companion** | 入口。维护档案，走"JD 到简历"的快速通道，帮你保持节奏，把差距变成学习计划 | "这是我的档案和 JD"、"不知道从哪开始"、回来继续求职 |
| **career-discovery** | 简短的兴趣、工作风格和价值观小测，能力盘点，推荐方向，随机岗位探索 | "不知道该找什么工作"、想转行 |
| **job-seeker** | 拆解 JD（硬性要求、关键词、隐含信号），评估匹配度，建议去哪找岗位 | "该不该投"、"我够格吗" |
| **resume-tailor** | 关键词对照、经历挖掘、改写、有边界的美化、LaTeX 模板、交付前检查 | "按这个岗位改简历" |

```mermaid
flowchart LR
    P[("career-profile.md<br/>项目库<br/>能力库<br/>写作偏好")]
    U([你]) -->|"档案 + JD"| C[career-companion]
    C <-->|读取和更新| P
    C -->|"还没有方向"| D[career-discovery]
    C -->|"拆解 JD"| J[job-seeker]
    C -->|"写简历"| R[resume-tailor]
    D --> P
    J --> R
    R -->|"简历 .tex / .pdf<br/>+ 修改说明"| U
```

## 工作方式

### 1. 档案是唯一的数据源

档案只需要建一次，素材可以是旧简历、求职信，或者一次聊天。档案里存的是事实，不是简历措辞：

- **项目库**：每段经历一条，写背景、你本人做了什么、用的工具、结果，以及角色的统一写法
- **能力库**：每项能力指向证明它的项目，并列出 JD 里可能出现的关键词和同义词
- 你的**原话**、**写作偏好**、**简历版本**、**面试准备**和**待确认事项**

```mermaid
flowchart LR
    JD["JD 关键词<br/>如：数据分析"] --> A["能力库<br/>数据分析 · solid"]
    A --> P1["项目 P2<br/>门店周销售看板"]
    A --> P2["项目 P4<br/>..."]
    P1 --> B["按这个 JD<br/>写成简历要点"]
```

你纠正一个事实时（比如"这个项目是我主导的，不是我一个人做的"），只需要改档案一处，skill 会列出所有还在用旧说法的简历文件。你回答"没做过"的事会记进"没做过"清单，之后不再追问。

### 2. 快速通道：一轮提问，从 JD 到简历

```mermaid
sequenceDiagram
    actor 你
    participant CC as career-companion
    participant RT as resume-tailor
    你->>CC: career-profile.md + JD
    CC->>CC: 提取硬性要求和关键词
    CC->>CC: 关键词对应到能力和项目
    CC->>你: 一轮提问，最多 5 个
    你->>CC: 回答
    CC->>RT: 选中的项目 + 回答
    RT->>RT: 按模板起草，用你的语气
    RT->>RT: 交付前检查
    RT->>你: 简历 + 简短的修改说明
    CC->>CC: 更新档案（回答、简历版本、投递记录）
```

### 3. 交付前检查

```mermaid
flowchart TD
    S[草稿] --> K{check_resume.py<br/>每个数字都在档案里？<br/>没有箭头、破折号、分号、<br/>残留占位符}
    K -->|不通过| S
    K -->|通过| V{第二人审稿<br/>新 agent 只看<br/>档案 + JD + 草稿}
    V -->|有问题| S
    V -->|没问题| N{数字经得起四问？<br/>样本、均值还是中位数、基线、代价}
    N -->|答不上| Q[加限定语保留，<br/>记进追问和面试准备]
    N -->|是| W
    Q --> W{风格自查<br/>不用箭头链、加粗标签、<br/>分号串联、口号}
    W -->|否| S
    W -->|是| L{编译并渲染每一页<br/>页数、页脚、有无被裁掉}
    L -->|否| S
    L -->|是| D[交付，附修改说明]
```

## 原则

- **用代码把关，不只靠说明。** `check_resume.py` 会拦下档案里找不到的数字和违反写作规则的地方，模型偷懒也过不去。之后再由一个上下文全新的审稿人，找没有依据的说法、漏掉的硬性要求和照抄 JD 的措辞。
- **真实比好看重要。** 技能栏可以写你现在会的；项目经历只写你做过的。团队成果不写成个人成果，数字要有出处。
- **先问，再判定是差距。** 人常常忘了自己做过相关的事。skill 会先问一轮，再决定哪些是真正的差距。
- **数字要经得起面试追问。** 技术岗和研究岗的面试官会问数字是怎么测的，所以 skill 会先问：多少样本、均值还是中位数、和什么比、代价多少。
- **你的语气，不是 AI 的。** 中文写作规则（`writing-style-zh.md`）去掉常见的 AI 痕迹：箭头链、加粗小标题、分号串联、"不是……而是……"、空话词。英文可以交给你常用的 humanizer。
- **你的格式。** 你的简历是 LaTeX 或 Word，skill 就改那个文件。仓库里带两个 LaTeX 模板（中文和英文，版式相同，默认一页，可选第二页放完整论文列表）。

## 安装

### Claude Code

把 skill 文件夹复制到 skills 目录：

```bash
git clone https://github.com/chenxili01/career-canvas.git
cp -R career-canvas/skills/* ~/.claude/skills/        # 所有项目可用
# 或者：cp -R career-canvas/skills/* .claude/skills/  # 只在当前项目可用
```

开一个新会话，比如说："这是我的简历，帮我建一份经历档案。"

### claude.ai

把 `skills/` 下的每个文件夹分别压缩，在设置里作为自定义 skill 上传。四个都要上传，career-companion 会把工作分派给另外三个。

### 生成 PDF 的要求

LaTeX 模板用 XeLaTeX 编译（TeX Live 或 MacTeX），缺少首选字体时会自动换成免费字体。没有 LaTeX 时，skill 会输出纯文本或 Markdown 简历。

## 快速上手

1. **建档案。** 把旧简历发给 Claude（任何语言、任何格式），说"帮我建经历档案"，回答它的追问。你会得到一份 `career-profile.md`，格式可以参考 [examples/career-profile.example.md](examples/career-profile.example.md)。
2. **带上岗位。** "这是我的 career-profile.md 和一份 JD，帮我出简历。"回答那一轮提问即可。
3. **保持档案更新。** 纠正、新项目、面试中想清楚的回答都写回档案，下一份简历就从更好的素材开始。

## 目录结构

```
skills/
  career-companion/   入口、快速通道、档案模板、学习计划
  career-discovery/   测评、可迁移能力、随机岗位探索（Python）
  job-seeker/         JD 拆解、求职渠道
  resume-tailor/      要点写法、经历挖掘、各地简历惯例、
                      中文写作规则、审稿 brief、分区目录、
                      LaTeX 模板、scripts/check_resume.py
examples/
  career-profile.example.md   虚构的档案示例
```

## 欢迎参与

欢迎使用、fork 和改进。特别欢迎这些贡献：

- **测试报告。** 起一个新会话，只给它档案和 JD，记下所有说明不清、需要靠猜的地方。这里的大部分规则就是这样找出来的。
- 还没覆盖到的国家或地区的**简历惯例**。
- 其他语言的**写作风格指南**，格式参考 `writing-style-zh.md`。
- 其他版式或格式的**模板**。

欢迎提 issue 或 pull request。示例里请不要放真实的个人信息。

## 许可证

[MIT](LICENSE)
