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

我看的是模型输出变成工具调用、权限，或者摸到数据的那一下。没有书面范围，我不测。

<table>
<tr>
<td width="33%" valign="top">

**模型 → Agent**

提示词注入和 Agent 劫持。跟模型说“不许”不算控制。

</td>
<td width="33%" valign="top">

**Agent → 工具**

MCP 信不信工具描述、描述会不会被投毒、审批能不能被绕过。

</td>
<td width="33%" valign="top">

**工具 → 环境**

谁有权动手、密钥从哪漏、SSRF，以及这次运行留下的证据还能不能核对。

</td>
</tr>
</table>

## 在做的

<table>
<tr>
<td width="28%"><a href="https://github.com/Coff0xc/AutoRedTeam-Orchestrator"><b>AutoRedTeam</b></a></td>
<td>本地看 MCP 和 AI 的攻击面。过不了证据门禁的结论我不留。</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/catchclaw"><b>catchclaw</b></a></td>
<td>查自托管的 AI 和 LLM 平台。</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/LLM-Security-Assessment-Framework"><b>FORGEDAN</b></a></td>
<td>LLM 安全测试，最后是一份能再跑一遍的报告。</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/agentharbor"><b>agentharbor</b></a></td>
<td>HTTP、SSH、MCP 和假 AI 接口的蜜罐。</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/Github-API-scan"><b>Github-API-scan</b></a></td>
<td>在约定范围内找暴露的 AI API 密钥，看它还能不能用。</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/CTF-MCP"><b>CTF-MCP</b></a></td>
<td>打 CTF 用的 MCP 工具。</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/cofflab"><b>cofflab</b></a></td>
<td>我收的公开 PoC。先读，有的放进沙箱再跑。</td>
</tr>
</table>

## CVE

<table>
<tr>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-145660">CVE-2026-145660</a></td>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-145661">CVE-2026-145661</a></td>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-145662">CVE-2026-145662</a></td>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-151914">CVE-2026-151914</a></td>
</tr>
<tr>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-151915">CVE-2026-151915</a></td>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-151916">CVE-2026-151916</a></td>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-151928">CVE-2026-151928</a></td>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-151929">CVE-2026-151929</a></td>
</tr>
</table>
