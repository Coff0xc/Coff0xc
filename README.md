<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Coff0xc/Coff0xc/main/assets/chain-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Coff0xc/Coff0xc/main/assets/chain-light.svg" />
  <img alt="Four links: prompt injection, agent hijacking, MCP exploitation, tool poisoning." src="https://raw.githubusercontent.com/Coff0xc/Coff0xc/main/assets/chain-light.svg" width="880" />
</picture>

Reproducible tools for authorized testing. A finding is a file, a line, a SARIF report, or a log that a second run can produce again. [coff0xc.github.io](https://coff0xc.github.io/)

## Products

| Project | License | What it does |
| --- | --- | --- |
| [AutoRedTeam-Orchestrator](https://github.com/Coff0xc/AutoRedTeam-Orchestrator) | MIT | Local MCP and AI attack-surface audit. Default permission reads your own code and client config. An authorized engagement starts from one target file, and a finding is confirmed only after an outside check. |
| [Github-API-scan](https://github.com/Coff0xc/Github-API-scan) | MIT | Scans an organization, a repository, or a local git tree for leaked AI API keys. Each row is a key plus the relay URL beside it. The raw key stays on the machine that ran the scan. |
| [catchclaw](https://github.com/Coff0xc/catchclaw) | MIT | Authorized assessment for self-hosted AI and LLM platforms, written in Go. Version, module count, and platform profiles are in the repository README. |
| [agentharbor](https://github.com/Coff0xc/agentharbor) | AGPL-3.0 | Honeypot for HTTP, SSH, MCP, and a fake OpenAI-compatible API. It stores encrypted evidence. A label means planted bait was followed. |

## Catalog

| Project | License | What it does |
| --- | --- | --- |
| [cofflab](https://github.com/Coff0xc/cofflab) | MIT for original notes and tools | Index of public PoCs. Each entry records the product, scores, and dates. Third-party snapshots keep the licenses listed in `NOTICE`. |

## Also

| Project | License | What it does |
| --- | --- | --- |
| [LLM-Security-Assessment-Framework](https://github.com/Coff0xc/LLM-Security-Assessment-Framework) | MIT | FORGEDAN. LLM security assessment with a fixed set of attack methods, model adapters, and a Vue 3 dashboard. |
| [CTF-MCP](https://github.com/Coff0xc/CTF-MCP) | MIT | MCP server for CTF work across web, crypto, and pwn. Tools are marked by risk. |
| [coffee-skill](https://github.com/Coff0xc/coffee-skill) | Source-available | Codex and Agent Skills workflow pack. Personal, learning, research, and other noncommercial use is allowed. Commercial use needs prior written permission. |

## Principles

- Authorized testing only. Owned systems, labs, CTFs, or an explicit yes.
- Evidence over claims. A command, a log, a SARIF file, and a second run that matches.
- Defender-first. A published method has to be usable for detection and regression.
- Sharp boundaries. No hidden production assumptions, no leaked credentials, no irreversible actions.

## Toolbox

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=python,go,ts,docker,linux,git,bash&theme=dark&perline=7" />
  <img src="https://skillicons.dev/icons?i=python,go,ts,docker,linux,git,bash&theme=light&perline=7" alt="Python, Go, TypeScript, Docker, Linux, Git, Bash" />
</picture>

## Contributions

Private contribution visibility follows the GitHub profile setting. The drawing below is generated from the visible activity.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Coff0xc/Coff0xc/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Coff0xc/Coff0xc/output/github-snake.svg" />
  <img alt="Contribution graph" src="https://raw.githubusercontent.com/Coff0xc/Coff0xc/output/github-snake-dark.svg" />
</picture>

<p align="center"><code>break carefully, document clearly</code></p>
