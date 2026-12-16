<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/profile-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/profile-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-dark.svg">
  <img src="assets/profile-light.svg" width="1200" alt="Coff0xc. Test the boundary. Build the defense.">
</picture>

<p align="center">
  <a href="https://coff0xc.github.io/"><img alt="Website" src="https://img.shields.io/badge/Website-coff0xc.github.io-0b7360?style=for-the-badge&labelColor=142d2b"></a>
  <a href="docs/README.zh-CN.md"><img alt="简体中文" src="https://img.shields.io/badge/简体中文-docs-142d2b?style=for-the-badge&labelColor=0b7360"></a>
  <a href="docs/README.ru.md"><img alt="Русский" src="https://img.shields.io/badge/Русский-docs-142d2b?style=for-the-badge&labelColor=0b7360"></a>
</p>

<p align="center">
  <a href="mailto:Coff0xc@protonmail.com">Coff0xc@protonmail.com</a>
</p>

I look at the moment a model's output becomes a tool call, a permission, or access to data. I don't test without a written scope.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=Coff0xc&show_icons=true&hide_border=true&bg_color=10191f&title_color=7dfff0&text_color=c5d5d1&icon_color=7dfff0&hide=issues,contribs">
    <img width="480" alt="GitHub stats" src="https://github-readme-stats.vercel.app/api?username=Coff0xc&show_icons=true&hide_border=true&bg_color=f3f7f5&title_color=0b7360&text_color=142d2b&icon_color=0b7360&hide=issues,contribs">
  </picture>
  &nbsp;
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=Coff0xc&layout=compact&hide_border=true&bg_color=10191f&title_color=7dfff0&text_color=c5d5d1&langs_count=6">
    <img width="340" alt="Languages" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Coff0xc&layout=compact&hide_border=true&bg_color=f3f7f5&title_color=0b7360&text_color=142d2b&langs_count=6">
  </picture>
</p>

## Focus

<table>
<tr>
<td width="33%" valign="top">

**01 · Model → agent**

Prompt injection and agent hijacking. Telling the model not to do something is not a control.

</td>
<td width="33%" valign="top">

**02 · Agent → tool**

Whether an MCP client trusts a tool description, whether that description was poisoned, and whether an approval can be skipped.

</td>
<td width="33%" valign="top">

**03 · Tool → environment**

Who is allowed to act, where a secret leaks, SSRF, and whether the run left evidence you can check.

</td>
</tr>
</table>

## Before I call it a finding

<table>
<tr>
<td width="33%" valign="top">

**Scope**

Nothing starts without a written scope.

</td>
<td width="33%" valign="top">

**Reproduce**

If I can't run it again, it doesn't stay.

</td>
<td width="33%" valign="top">

**Report**

Impact, what to change, and how to check the change go in the same note.

</td>
</tr>
</table>

## Projects

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/Coff0xc/AutoRedTeam-Orchestrator"><b>AutoRedTeam</b></a>
<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">

Local attack-surface checks for MCP and AI. A finding stays only if it clears the evidence gate.

</td>
<td width="50%" valign="top">

<a href="https://github.com/Coff0xc/catchclaw"><b>catchclaw</b></a>
<img alt="Go" src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white">

Checks for self-hosted AI and LLM platforms.

</td>
</tr>
<tr>
<td valign="top">

<a href="https://github.com/Coff0xc/LLM-Security-Assessment-Framework"><b>FORGEDAN</b></a>
<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">

LLM security tests that finish as a report you can run again.

</td>
<td valign="top">

<a href="https://github.com/Coff0xc/agentharbor"><b>agentharbor</b></a>
<img alt="Go" src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white">

Honeypots for HTTP, SSH, MCP, and fake AI APIs.

</td>
</tr>
<tr>
<td valign="top">

<a href="https://github.com/Coff0xc/Github-API-scan"><b>Github-API-scan</b></a>
<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">

Finds exposed AI API keys in a scoped tree, and checks whether the key still answers.

</td>
<td valign="top">

<a href="https://github.com/Coff0xc/CTF-MCP"><b>CTF-MCP</b></a>
<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">

MCP tools for CTF work.

</td>
</tr>
<tr>
<td valign="top">

<a href="https://github.com/Coff0xc/cofflab"><b>cofflab</b></a>
<img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">

Public PoCs I read first. Some of them I rerun in a sandbox.

</td>
<td valign="top">

<a href="mailto:Coff0xc@protonmail.com"><b>Email</b></a>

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
