<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="../assets/profile-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="../assets/profile-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../assets/profile-dark.svg">
  <img src="../assets/profile-light.svg" width="1200" alt="Coff0xc。测试边界，构建防御。">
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

# 在信任边界上研究 AI 安全

我看的是模型输出变成工具调用、权限，或者摸到数据的那一下。

- **模型 → Agent。** 提示词注入和 Agent 劫持。跟模型说“不许”不算控制。
- **Agent → 工具。** MCP 信不信工具、工具描述会不会被投毒、审批能不能被绕过。
- **工具 → 环境。** 谁有权动手、密钥从哪漏、SSRF，以及这次运行留下的证据还能不能核对。

没有书面范围，我不测。

## 在做的

- [**AutoRedTeam**](https://github.com/Coff0xc/AutoRedTeam-Orchestrator) — 本地看 MCP 和 AI 的攻击面。过不了证据门禁的结论我不留。
- [**catchclaw**](https://github.com/Coff0xc/catchclaw) — 查自托管的 AI 和 LLM 平台。
- [**FORGEDAN**](https://github.com/Coff0xc/LLM-Security-Assessment-Framework) — LLM 安全测试，最后是一份能再跑一遍的报告。
- [**agentharbor**](https://github.com/Coff0xc/agentharbor) — HTTP、SSH、MCP 和假 AI 接口的蜜罐。
- [**Github-API-scan**](https://github.com/Coff0xc/Github-API-scan) — 在约定范围内找暴露的 AI API 密钥，看它还能不能用。
- [**CTF-MCP**](https://github.com/Coff0xc/CTF-MCP) — 打 CTF 用的 MCP 工具。
- [**cofflab**](https://github.com/Coff0xc/cofflab) — 我收的公开 PoC。先读，有的放进沙箱再跑。

## CVE

[CVE-2026-145660](https://www.cve.org/CVERecord?id=CVE-2026-145660) · [CVE-2026-145661](https://www.cve.org/CVERecord?id=CVE-2026-145661) · [CVE-2026-145662](https://www.cve.org/CVERecord?id=CVE-2026-145662) · [CVE-2026-151914](https://www.cve.org/CVERecord?id=CVE-2026-151914) · [CVE-2026-151915](https://www.cve.org/CVERecord?id=CVE-2026-151915) · [CVE-2026-151916](https://www.cve.org/CVERecord?id=CVE-2026-151916) · [CVE-2026-151928](https://www.cve.org/CVERecord?id=CVE-2026-151928) · [CVE-2026-151929](https://www.cve.org/CVERecord?id=CVE-2026-151929)
