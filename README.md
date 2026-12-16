<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/profile-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/profile-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-dark.svg">
  <img src="assets/profile-light.svg" width="1200" alt="Coff0xc. Test the boundary. Build the defense.">
</picture>

<p align="center">
  <a href="https://coff0xc.github.io/">Website</a>
  &nbsp;·&nbsp;
  <a href="docs/README.zh-CN.md">简体中文</a>
  &nbsp;·&nbsp;
  <a href="docs/README.ru.md">Русский</a>
  &nbsp;·&nbsp;
  <a href="mailto:Coff0xc@protonmail.com">Coff0xc@protonmail.com</a>
</p>

I look at the moment a model's output becomes a tool call, a permission, or access to data. I don't test without a written scope.

<table>
<tr>
<td width="33%" valign="top">

**Model → agent**

Prompt injection and agent hijacking. Telling the model not to do something is not a control.

</td>
<td width="33%" valign="top">

**Agent → tool**

Whether an MCP client trusts a tool description, whether that description was poisoned, and whether an approval can be skipped.

</td>
<td width="33%" valign="top">

**Tool → environment**

Who is allowed to act, where a secret leaks, SSRF, and whether the run left evidence you can check.

</td>
</tr>
</table>

## Projects

<table>
<tr>
<td width="28%"><a href="https://github.com/Coff0xc/AutoRedTeam-Orchestrator"><b>AutoRedTeam</b></a></td>
<td>Local attack-surface checks for MCP and AI. A finding stays only if it clears the evidence gate.</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/catchclaw"><b>catchclaw</b></a></td>
<td>Checks for self-hosted AI and LLM platforms.</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/LLM-Security-Assessment-Framework"><b>FORGEDAN</b></a></td>
<td>LLM security tests that finish as a report you can run again.</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/agentharbor"><b>agentharbor</b></a></td>
<td>Honeypots for HTTP, SSH, MCP, and fake AI APIs.</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/Github-API-scan"><b>Github-API-scan</b></a></td>
<td>Finds exposed AI API keys in a scoped tree, and checks whether the key still answers.</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/CTF-MCP"><b>CTF-MCP</b></a></td>
<td>MCP tools for CTF work.</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/cofflab"><b>cofflab</b></a></td>
<td>Public PoCs I read first. Some of them I rerun in a sandbox.</td>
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
