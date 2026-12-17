<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="../assets/profile-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="../assets/profile-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../assets/profile-dark.svg">
  <img src="../assets/profile-light.svg" width="1200" alt="Coff0xc。安全研究员，威胁狩猎，安全开发，AI 安全。">
</picture>

<p align="center">
  <a href="https://coff0xc.github.io/">个人网站</a>
  &nbsp;·&nbsp;
  <a href="../README.md">English</a>
  &nbsp;·&nbsp;
  <a href="README.ru.md">Русский</a>
  &nbsp;·&nbsp;
  <a href="mailto:Coff0xc@protonmail.com">Coff0xc@protonmail.com</a>
</p>

我做安全研究，也做威胁狩猎，工具是自己写的。这几年主要落在 AI 上：模型、套在模型外面的 Agent，以及 Agent 被允许去调的 MCP。

我反复碰到的不是一句巧妙的提示词。产品把模型吐出来的一句话当成决定。这句话变成工具调用，工具调用变成权限，权限再摸到文件、密钥或者另一台机器。我测的是这条链。我也希望下一个人不用听我口述，就能再跑一遍。

没有书面范围，我不开始。

## 我在看的地方

**从模型到 Agent。** 提示词注入和劫持。我在意的失败是：有人跟模型说了“不许”，产品就把这句话当成边界。那不是控制。

**从 Agent 到工具。** MCP 到了这里就不是一张图了。客户端得决定：工具描述是不是这个工具、被投过毒的描述该不该加载、审批到底在不在调用路径上。这是三件不同的事。很多部署把它们当成一件。

**从工具到机器。** 谁有权动手，密钥是不是就放在工具读得到的地方，模型配置或抓取工具会不会打出 SSRF，以及这次运行留下了什么记录。我拿不出请求和它碰到的东西，这条发现我不留。

## 我在做的

### [AutoRedTeam](https://github.com/Coff0xc/AutoRedTeam-Orchestrator)

本地评估，对象是你有权测试的 MCP 服务或 AI 应用。它在那台机器上走攻击面，结论过不了证据门禁就不会交出去。我写它，是因为“模型说发现了问题”没法交给要修的人再跑一遍。

### [catchclaw](https://github.com/Coff0xc/catchclaw)

Go。对着自托管的 AI 平台，Dify、LobeChat、Ollama，以及那个仓库 README 里列的其他平台。前提是你已经有那台主机的书面许可。没有许可，就不是这个工具该用的场合。

### [FORGEDAN](https://github.com/Coff0xc/LLM-Security-Assessment-Framework)

LLM 安全评估，重心在交付，不在演示。套件能再跑，证据包能追溯，归档能校验。上面有一个 Vue 面板，这样一次运行不只是一目录日志。

### [agentharbor](https://github.com/Coff0xc/agentharbor)

蜜罐，不是检测器。HTTP、SSH、MCP，还有一个假的 OpenAI 接口。它埋凭证，把记录加密，可以做成一个中心加节点。它写下谁碰过它。它不去判断对方是不是模型。

### [Github-API-scan](https://github.com/Coff0xc/Github-API-scan)

在你划定的 GitHub 或本地 git 树里找 AI API 密钥。找到以后，把旁边的中转地址留下来，再看这把密钥还能不能用。面板在仓库里。

### [CTF-MCP](https://github.com/Coff0xc/CTF-MCP)

打 CTF 用的 MCP 服务，覆盖 Web、密码和 Pwn。工具够多，我可以把一次调用交给模型，不用自己把命令贴过去。

### [cofflab](https://github.com/Coff0xc/cofflab)

公开 PoC 的架子。一条进索引之前我先读。有的会在沙箱里复现。索引有英、中、日三语。没读过的条目，我不会在日常机器上跑。

## CVE

ARTEX 上的这些编号：

[CVE-2026-145660](https://www.cve.org/CVERecord?id=CVE-2026-145660) · [CVE-2026-145661](https://www.cve.org/CVERecord?id=CVE-2026-145661) · [CVE-2026-145662](https://www.cve.org/CVERecord?id=CVE-2026-145662) · [CVE-2026-151914](https://www.cve.org/CVERecord?id=CVE-2026-151914) · [CVE-2026-151915](https://www.cve.org/CVERecord?id=CVE-2026-151915) · [CVE-2026-151916](https://www.cve.org/CVERecord?id=CVE-2026-151916) · [CVE-2026-151928](https://www.cve.org/CVERecord?id=CVE-2026-151928) · [CVE-2026-151929](https://www.cve.org/CVERecord?id=CVE-2026-151929)

有系统和范围的话，写信到 [Coff0xc@protonmail.com](mailto:Coff0xc@protonmail.com)。网站是 [coff0xc.github.io](https://coff0xc.github.io/)。
