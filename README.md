<div align="center">

# Coff0xc

**AI Security Researcher**

Reproducible tools for authorized testing. A finding is a file, a line, a SARIF report, or a log that a second run can produce again.

[coff0xc.github.io](https://coff0xc.github.io/)

<a href="https://github.com/Coff0xc?tab=followers"><img src="https://img.shields.io/github/followers/Coff0xc?style=flat-square&logo=github&label=Followers&color=181717" alt="GitHub followers" /></a>&nbsp;
<a href="https://github.com/Coff0xc?tab=repositories&sort=stargazers"><img src="https://img.shields.io/github/stars/Coff0xc?style=flat-square&logo=github&label=Stars&color=181717" alt="GitHub stars" /></a>&nbsp;
<a href="https://github.com/Coff0xc/cofflab"><img src="https://img.shields.io/github/last-commit/Coff0xc/cofflab?style=flat-square&logo=github&label=cofflab&color=181717" alt="Last commit on cofflab" /></a>

</div>

---

## Focus

```mermaid
flowchart LR
    A[Prompt injection] --> B[Agent hijacking] --> C[MCP exploitation] --> D[Tool poisoning]
```

The work sits on that chain: LLM and agent red teaming, MCP and tool security, and secret exposure. The defensive half turns a finding into CI output, an ATT&CK-style label, or a test artifact.

---

## Products

<table>
<tr>
<td width="50%">

#### [AutoRedTeam-Orchestrator](https://github.com/Coff0xc/AutoRedTeam-Orchestrator)

Local MCP and AI attack-surface audit. The default permission reads your own code and client config. An authorized engagement starts from one target file, and a finding is confirmed only after an outside check. MIT.

[![Stars](https://img.shields.io/github/stars/Coff0xc/AutoRedTeam-Orchestrator?style=flat-square&color=181717)](https://github.com/Coff0xc/AutoRedTeam-Orchestrator/stargazers) [![License](https://img.shields.io/github/license/Coff0xc/AutoRedTeam-Orchestrator?style=flat-square&color=181717)](https://github.com/Coff0xc/AutoRedTeam-Orchestrator/blob/main/LICENSE)

</td>
<td width="50%">

#### [Github-API-scan](https://github.com/Coff0xc/Github-API-scan)

Scans an organization, a repository, or a local git tree for leaked AI API keys. Each row is a key plus the relay URL beside it. The raw key stays on the machine that ran the scan. MIT.

[![Stars](https://img.shields.io/github/stars/Coff0xc/Github-API-scan?style=flat-square&color=181717)](https://github.com/Coff0xc/Github-API-scan/stargazers) [![License](https://img.shields.io/github/license/Coff0xc/Github-API-scan?style=flat-square&color=181717)](https://github.com/Coff0xc/Github-API-scan)

</td>
</tr>
<tr>
<td width="50%">

#### [catchclaw](https://github.com/Coff0xc/catchclaw)

Authorized assessment for self-hosted AI and LLM platforms, written in Go. The current version, module count, and platform profiles are in the repository README. MIT.

[![Stars](https://img.shields.io/github/stars/Coff0xc/catchclaw?style=flat-square&color=181717)](https://github.com/Coff0xc/catchclaw/stargazers) [![License](https://img.shields.io/github/license/Coff0xc/catchclaw?style=flat-square&color=181717)](https://github.com/Coff0xc/catchclaw)

</td>
<td width="50%">

#### [agentharbor](https://github.com/Coff0xc/agentharbor)

Honeypot for HTTP, SSH, MCP, and a fake OpenAI-compatible API. It stores encrypted evidence. A label means planted bait was followed. AGPL-3.0.

[![Stars](https://img.shields.io/github/stars/Coff0xc/agentharbor?style=flat-square&color=181717)](https://github.com/Coff0xc/agentharbor/stargazers) [![License](https://img.shields.io/github/license/Coff0xc/agentharbor?style=flat-square&color=181717)](https://github.com/Coff0xc/agentharbor)

</td>
</tr>
</table>

## Catalog

#### [cofflab](https://github.com/Coff0xc/cofflab)

Index of public PoCs. Each entry records the product, scores, and dates. Original curator notes and tools are MIT. Third-party snapshots keep the licenses listed in `NOTICE`.

## Also

- [LLM-Security-Assessment-Framework](https://github.com/Coff0xc/LLM-Security-Assessment-Framework) (FORGEDAN, MIT) — LLM security assessment with a fixed set of attack methods, model adapters, and a Vue 3 dashboard.
- [CTF-MCP](https://github.com/Coff0xc/CTF-MCP) (MIT) — MCP server for CTF work across web, crypto, and pwn. Tools are marked by risk.
- [coffee-skill](https://github.com/Coff0xc/coffee-skill) — Codex and Agent Skills workflow pack. Source-available: personal, learning, research, and other noncommercial use is allowed. Commercial use needs prior written permission. See [LICENSE](https://github.com/Coff0xc/coffee-skill/blob/main/LICENSE).

---

## Principles

- **Authorized testing only.** Research code is for owned systems, lab environments, CTFs, or explicitly approved assessments.
- **Evidence over claims.** Reproducible commands, logs, SARIF, screenshots, and minimal proof artifacts.
- **Defender-first.** Methods are published so detection, hardening, and regression tests can use them.
- **Small tools, sharp boundaries.** No hidden production assumptions, no credential leakage, no irreversible actions.

---

## Toolbox

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,go,ts,docker,linux,git,bash&theme=dark&perline=7" alt="Python, Go, TypeScript, Docker, Linux, Git, Bash" />
</p>

---

## Contributions

Private contribution visibility is controlled by GitHub profile settings. The graph below is generated from visible profile activity.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Coff0xc/Coff0xc/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Coff0xc/Coff0xc/output/github-snake.svg" />
  <img alt="Contribution graph animation" src="https://raw.githubusercontent.com/Coff0xc/Coff0xc/output/github-snake-dark.svg" />
</picture>

---

<div align="center">

```text
COFF0XC :: break carefully, document clearly
```

</div>
