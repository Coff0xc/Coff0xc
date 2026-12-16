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

# AI security at the trust boundary

I look at the point where a model's output becomes a tool call, a permission, or access to data.

- **Model → agent.** Prompt injection and agent hijacking. Telling the model not to do something is not a control.
- **Agent → tool.** MCP trust, poisoned tool descriptions, and approvals that can be skipped.
- **Tool → environment.** Who is allowed to act, where secrets leak, SSRF, and whether the run left evidence you can check.

I don't test without a written scope.

## What I build

- [**AutoRedTeam**](https://github.com/Coff0xc/AutoRedTeam-Orchestrator) — local attack-surface checks for MCP and AI. A finding stays only if it clears the evidence gate.
- [**catchclaw**](https://github.com/Coff0xc/catchclaw) — checks for self-hosted AI and LLM platforms.
- [**FORGEDAN**](https://github.com/Coff0xc/LLM-Security-Assessment-Framework) — LLM security tests that end as a report you can run again.
- [**agentharbor**](https://github.com/Coff0xc/agentharbor) — honeypots for HTTP, SSH, MCP, and fake AI APIs.
- [**Github-API-scan**](https://github.com/Coff0xc/Github-API-scan) — finds exposed AI API keys in a scoped tree, and checks whether the key still answers.
- [**CTF-MCP**](https://github.com/Coff0xc/CTF-MCP) — MCP tools for CTF.
- [**cofflab**](https://github.com/Coff0xc/cofflab) — public PoCs I read first. Some of them I rerun in a sandbox.

## CVE

[CVE-2026-145660](https://www.cve.org/CVERecord?id=CVE-2026-145660) · [CVE-2026-145661](https://www.cve.org/CVERecord?id=CVE-2026-145661) · [CVE-2026-145662](https://www.cve.org/CVERecord?id=CVE-2026-145662) · [CVE-2026-151914](https://www.cve.org/CVERecord?id=CVE-2026-151914) · [CVE-2026-151915](https://www.cve.org/CVERecord?id=CVE-2026-151915) · [CVE-2026-151916](https://www.cve.org/CVERecord?id=CVE-2026-151916) · [CVE-2026-151928](https://www.cve.org/CVERecord?id=CVE-2026-151928) · [CVE-2026-151929](https://www.cve.org/CVERecord?id=CVE-2026-151929)
