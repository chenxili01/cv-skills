# career-canvas

**经历讲一次，每个岗位都能拿到一份量身定制、经得起追问的简历。**

![License: MIT](https://img.shields.io/badge/license-MIT-blue) ![Claude Skills](https://img.shields.io/badge/Claude-skills-orange) ![中文 / English](https://img.shields.io/badge/lang-中文%20%2F%20English-green)

[English](README.md)

一套给求职者用的 Claude skills，共四个。你的经历存在一个 Markdown 文件里，也就是你的**经历档案**。把档案和 JD 一起交给 Claude，就能得到一份一页的简历。简历用你自己的语气写，每一句都能在档案里找到出处。

```mermaid
flowchart LR
    A["career-profile.md<br/>经历档案"] --> C["Claude + career-canvas"]
    B["JD"] --> C
    C --> D["定制简历<br/>+ 简短的修改说明"]
```

## 快速上手

**1. 安装**（Claude Code）

```bash
git clone https://github.com/chenxili01/career-canvas.git
cp -R career-canvas/skills/* ~/.claude/skills/
```

用 claude.ai 的话，把 `skills/` 下的四个文件夹分别压缩，作为自定义 skill 全部上传。

**2. 建一次档案**

> "这是我的旧简历，帮我建经历档案。"

回答几个追问，就会得到一份 `career-profile.md`（[示例](examples/career-profile.example.md)）。

**3. 带上岗位**

> "这是我的 career-profile.md 和一份 JD，帮我出简历。"

最多回答一轮问题（不超过 5 个），就能拿到简历。

## 有什么不同

- **真实是底线。** 技能栏可以写你现在会的，项目经历只写你做过的，团队成果不写成个人成果。
- **用代码把关，不只靠说明。** `check_resume.py` 会拦下档案里找不到的数字、箭头链、破折号和残留的占位符。之后再由一个上下文全新的审稿人，查有没有说过头、有没有漏掉硬性要求。
- **数字经得起面试追问。** 数字写进简历前，先问清四件事：多少样本、均值还是中位数、和什么比、代价多少。
- **像你本人写的。** 内置一份详细的中文去 AI 腔写作规则。每条要点只写结论和一个关键数字，不写成技术报告。
- **用你的格式。** 中英文 LaTeX 模板版式统一，默认一页，需要时可以加第二页放完整论文列表。
- **越用越好。** 纠正、新项目和"没做过"的回答都会写回档案，下一份简历就从更好的素材开始。

## 四个 skill

| Skill | 用来做什么 |
|---|---|
| **career-companion** | 入口。维护档案，从 JD 走到简历，帮你保持节奏 |
| **resume-tailor** | 关键词对照、经历挖掘、改写、模板、交付前检查 |
| **job-seeker** | 拆解 JD、评估匹配度、去哪找岗位 |
| **career-discovery** | 找方向：简短自测、岗位推荐、随机岗位探索 |

<details>
<summary><b>"帮我出简历"背后发生了什么</b></summary>

1. 从 JD 里提取硬性要求和关键词。
2. 对应到能力库，再找到证明每项能力的项目。
3. 就你能补上的缺口问一轮，最多 5 个问题。
4. 按模板和你的写作偏好，用你的语气起草。
5. 交付前检查：先跑 `check_resume.py`，再请第二人审稿，最后编译并逐页查看。
6. 附简短的修改说明交付，并更新档案。

</details>

<details>
<summary><b>目录结构</b></summary>

```
skills/
  career-companion/   入口、档案模板、学习计划
  resume-tailor/      写作规则、审稿 brief、LaTeX 模板、
                      scripts/check_resume.py
  job-seeker/         JD 拆解、求职渠道
  career-discovery/   自测、随机岗位探索
examples/
  career-profile.example.md
```

生成 PDF 需要 XeLaTeX（TeX Live 或 MacTeX）。没有的话，会输出纯文本或 Markdown 简历。

</details>

## 欢迎参与

欢迎使用、fork 和改进。最有用的贡献：

- **测试报告。** 起一个新会话，只给它档案和 JD，记下所有需要靠猜的地方。
- 更多国家或地区的**简历惯例**。
- 更多语言的**写作规则**。
- **模板**。

示例里请不要放真实的个人信息。

## 许可证

[MIT](LICENSE)
