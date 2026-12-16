<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="../assets/profile-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="../assets/profile-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../assets/profile-dark.svg">
  <img src="../assets/profile-light.svg" width="1200" alt="Coff0xc。测试边界，构建防御。">
</picture>

<p align="center">
  <a href="https://coff0xc.github.io/"><img alt="个人网站" src="https://img.shields.io/badge/网站-coff0xc.github.io-0b7360?style=for-the-badge&labelColor=142d2b"></a>
  <a href="../README.md"><img alt="English" src="https://img.shields.io/badge/English-README-142d2b?style=for-the-badge&labelColor=0b7360"></a>
  <a href="README.ru.md"><img alt="Русский" src="https://img.shields.io/badge/Русский-docs-142d2b?style=for-the-badge&labelColor=0b7360"></a>
</p>

<p align="center">
  <a href="mailto:Coff0xc@protonmail.com">Coff0xc@protonmail.com</a>
</p>

我看的是模型输出变成工具调用、权限，或者摸到数据的那一下。没有书面范围，我不测。

## 关注

<table>
<tr>
<td width="33%" valign="top">

**01 · 模型 → Agent**

提示词注入和 Agent 劫持。跟模型说“不许”不算控制。

</td>
<td width="33%" valign="top">

**02 · Agent → 工具**

MCP 信不信工具描述、描述会不会被投毒、审批能不能被绕过。

</td>
<td width="33%" valign="top">

**03 · 工具 → 环境**

谁有权动手、密钥从哪漏、SSRF，以及这次运行留下的证据还能不能核对。

</td>
</tr>
</table>

## 什么才算一条发现

<table>
<tr>
<td width="33%" valign="top">

**范围**

没有书面范围，我不开始。

</td>
<td width="33%" valign="top">

**复现**

不能再跑一遍的结论，我不留。

</td>
<td width="33%" valign="top">

**报告**

影响、改哪里、怎么验收，写在同一处。

</td>
</tr>
</table>

## 在做的

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/Coff0xc/AutoRedTeam-Orchestrator"><b>AutoRedTeam</b></a>
<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">

本地看 MCP 和 AI 的攻击面。过不了证据门禁的结论我不留。

</td>
<td width="50%" valign="top">

<a href="https://github.com/Coff0xc/catchclaw"><b>catchclaw</b></a>
<img alt="Go" src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white">

查自托管的 AI 和 LLM 平台。

</td>
</tr>
<tr>
<td valign="top">

<a href="https://github.com/Coff0xc/LLM-Security-Assessment-Framework"><b>FORGEDAN</b></a>
<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">

LLM 安全测试，最后是一份能再跑一遍的报告。

</td>
<td valign="top">

<a href="https://github.com/Coff0xc/agentharbor"><b>agentharbor</b></a>
<img alt="Go" src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white">

HTTP、SSH、MCP 和假 AI 接口的蜜罐。

</td>
</tr>
<tr>
<td valign="top">

<a href="https://github.com/Coff0xc/Github-API-scan"><b>Github-API-scan</b></a>
<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">

在约定范围内找暴露的 AI API 密钥，看它还能不能用。

</td>
<td valign="top">

<a href="https://github.com/Coff0xc/CTF-MCP"><b>CTF-MCP</b></a>
<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">

打 CTF 用的 MCP 工具。

</td>
</tr>
<tr>
<td valign="top">

<a href="https://github.com/Coff0xc/cofflab"><b>cofflab</b></a>
<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">

我收的公开 PoC。先读，有的放进沙箱再跑。

</td>
<td valign="top">

<a href="mailto:Coff0xc@protonmail.com"><b>邮箱</b></a>

Coff0xc@protonmail.com

</td>
</tr>
</table>

## CVE

<p align="center">
  <a href="https://www.cve.org/CVERecord?id=CVE-2026-145660"><img alt="CVE-2026-145660" src="https://img.shields.io/badge/CVE--2026--145660-0b7360?style=for-the-badge&labelColor=142d2b"></a>
  <a href="https://www.cve.org/CVERecord?id=CVE-2026-145661"><img alt="CVE-2026-145661" src="https://img.shields.io/badge/CVE--2026--145661-0b7360?style=for-the-badge&labelColor=142d2b"></a>
  <a href="https://www.cve.org/CVERecord?id=CVE-2026-145662"><img alt="CVE-2026-145662" src="https://img.shields.io/badge/CVE--2026--145662-0b7360?style=for-the-badge&labelColor=142d2b"></a>
  <a href="https://www.cve.org/CVERecord?id=CVE-2026-151914"><img alt="CVE-2026-151914" src="https://img.shields.io/badge/CVE--2026--151914-0b7360?style=for-the-badge&labelColor=142d2b"></a>
  <br>
  <a href="https://www.cve.org/CVERecord?id=CVE-2026-151915"><img alt="CVE-2026-151915" src="https://img.shields.io/badge/CVE--2026--151915-0b7360?style=for-the-badge&labelColor=142d2b"></a>
  <a href="https://www.cve.org/CVERecord?id=CVE-2026-151916"><img alt="CVE-2026-151916" src="https://img.shields.io/badge/CVE--2026--151916-0b7360?style=for-the-badge&labelColor=142d2b"></a>
  <a href="https://www.cve.org/CVERecord?id=CVE-2026-151928"><img alt="CVE-2026-151928" src="https://img.shields.io/badge/CVE--2026--151928-0b7360?style=for-the-badge&labelColor=142d2b"></a>
  <a href="https://www.cve.org/CVERecord?id=CVE-2026-151929"><img alt="CVE-2026-151929" src="https://img.shields.io/badge/CVE--2026--151929-0b7360?style=for-the-badge&labelColor=142d2b"></a>
</p>
