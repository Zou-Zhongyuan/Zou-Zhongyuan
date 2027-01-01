<p align="center">
  <a href="https://zou-zhongyuan.github.io/watch/zhongyuan-zou/">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="./showreel.jpg">
      <img src="./showreel.webp" alt="Zhongyuan Zou · 从源码、演示和实验记录认识开发者。 点击观看有声版。" width="800">
    </picture>
  </a>
  <br>
  <a href="https://zou-zhongyuan.github.io/watch/zhongyuan-zou/"><strong>▶ 播放 Zhongyuan Zou 宣传片 · 00:21</strong></a> &nbsp;·&nbsp; <a href="https://raw.githubusercontent.com/Zou-Zhongyuan/Zou-Zhongyuan/main/docs/film/zhongyuan-zou.mp4">高清 MP4</a>
</p>

Software Engineering · Xiamen University Malaysia

我研究推荐系统的离线评测，也写日常会用到的软件。这里可以用同一组数据比较两种排序结果，试着排练一场英文演讲，或在模拟校园里调度外卖骑手。

[作品档案](https://zou-zhongyuan.github.io/projects.html) · [交互实验台](https://zou-zhongyuan.github.io/) · [技术笔记](https://zou-zhongyuan.github.io/#writing)

## 精选作品

| 项目 | 值得看的问题 | 入口 |
| --- | --- | --- |
| **RankLab** | 同一套重排模型在 MovieLens 1M 全候选评测中胜出，切换到抽样候选后落后。案例给出了拆分、候选池和逐用户汇总方法。 | [案例研究](https://zou-zhongyuan.github.io/#article-rank-inversion) · [交互图表](https://zou-zhongyuan.github.io/#ranklab) |
| **Campus Checkout** | 把订单履约和支付结算分开，处理重复回调、错序和拒单退款。用 Python 标准库运行示例和回归测试。 | [公开源码](https://github.com/Zou-Zhongyuan/campus-checkout-workflow) · [设计笔记](https://zou-zhongyuan.github.io/#article-payment-acceptance) |

## 可以直接试用的项目

| 项目 | 可以做什么 | 入口 |
| --- | --- | --- |
| **[AirTrackpad](https://github.com/Zou-Zhongyuan/AirTrackpad)** · Swift / JavaScript | 用 iPhone 操作 Mac，试试三指拖动和抬手接力。手机端用浏览器打开。 | [下载 DMG（Apple 芯片）](https://github.com/Zou-Zhongyuan/AirTrackpad/releases/download/v1.1.0/AirTrackpad-v1.1.0-macOS-arm64.dmg) · [安装图解](https://zou-zhongyuan.github.io/AirTrackpad/#quickstart) · [手势演示](https://zou-zhongyuan.github.io/AirTrackpad/) |
| **[Campus Rush](https://github.com/Zou-Zhongyuan/Campus-Rush)** · Unity / C# | 在厦大马来西亚分校的像素地图上安排取餐路线，平衡拼单收益和送达时间。 | [在线玩](https://zou-zhongyuan.github.io/Campus-Rush/) · [下载 macOS 版](https://github.com/Zou-Zhongyuan/Campus-Rush/releases/download/v3.1.1/CampusRush_v3.1.1_macOS.zip) · [Windows x64 版](https://github.com/Zou-Zhongyuan/Campus-Rush/releases/download/v3.1.1/CampusRush_v3.1.1_Windows_x64.zip) |
| **[preCoach](https://github.com/Zou-Zhongyuan/preCoach)** · Python | 将 Markdown 演讲稿转成离线排练页。按 M 切换长短稿，按空格开始计时。 | [下载工具包](https://github.com/Zou-Zhongyuan/preCoach/releases/download/v1.0.0/preCoach-v1.0.0.zip) · [打开排练示例](https://zou-zhongyuan.github.io/preCoach/demo.html) |
| **[Mimi Companion](https://github.com/Zou-Zhongyuan/mimi-companion)** · Python / MLX | 为开源字幕工具 Mimi 补齐本机离线 MLX-Whisper 识别、按课程归档录音与双语笔记，已被 [yuxino/Mimi](https://github.com/yuxino/Mimi/pull/574) 收录至社区工具。 | [下载工具包](https://github.com/Zou-Zhongyuan/mimi-companion/releases/download/v1.0.0/mimi-companion-v1.0.0.zip) · [在线说明页](https://zou-zhongyuan.github.io/mimi-companion/) · [工程笔记](https://github.com/Zou-Zhongyuan/mimi-companion/blob/main/docs/blog-post.md) |

## Antigravity 工具

- [文档预览](https://github.com/Zou-Zhongyuan/antigravity-doc-preview) 在侧边栏切换 Word、PDF、表格和演示文稿。[下载插件](https://github.com/Zou-Zhongyuan/antigravity-doc-preview/releases/download/v1.4.0/antigravity-doc-preview-v1.4.0.zip) · [查看交互演示](https://zou-zhongyuan.github.io/antigravity-doc-preview/)
- [工具箱](https://github.com/Zou-Zhongyuan/antigravity-toolkit) 提供 Word 模板回填、插件更新和 macOS 自动化脚本。[下载工具箱](https://github.com/Zou-Zhongyuan/antigravity-toolkit/releases/download/v1.0.0/antigravity-toolkit-v1.0.0.zip) · [查看文档生成器](https://github.com/Zou-Zhongyuan/antigravity-toolkit/tree/main/skills/docx-builder)

## 工程原型与研究

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./hero-light.svg">
    <img alt="Zhongyuan Zou — Software Engineering at Xiamen University Malaysia" src="./hero-light.svg" width="100%">
  </picture>
</div>

- [AgentMemoryLab](https://zou-zhongyuan.github.io/projects.html#memory) — 检索对比与 tokenizer 预算核算。
- [ForgePilot](https://zou-zhongyuan.github.io/projects.html#workflow) — 模拟工作流、人工审批与预算控制。
- [ToolForge](https://zou-zhongyuan.github.io/projects.html#tools) — 有状态工具调用任务和评分协议。
- [研究记录](https://zou-zhongyuan.github.io/projects.html#research) — 软件工程智能体综述草稿和技术调研快照。

项目使用 Antigravity 等 AI 工具辅助。各案例注明实验与验证范围。
