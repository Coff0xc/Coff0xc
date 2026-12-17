<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/profile-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/profile-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-dark.svg">
  <img src="assets/profile-light.svg" width="1280" alt="Coff0xc. Security researcher.">
</picture>

<p>
  <a href="https://coff0xc.github.io/">coff0xc.github.io</a>
  &nbsp;·&nbsp;
  <a href="mailto:Coff0xc@protonmail.com">Coff0xc@protonmail.com</a>
</p>

<p>
  <img src="https://img.shields.io/github/followers/Coff0xc?style=flat-square&label=followers&labelColor=222222&color=888888" alt="GitHub followers">
  <img src="https://img.shields.io/github/stars/Coff0xc?style=flat-square&label=stars&labelColor=222222&color=888888" alt="GitHub stars">
</p>

Two things sit on top of each other now. GitHub still leaks API keys in the same ways it did a decade ago. Around that, a lot of new software is a model with a toolbelt — a shell, an HTTP client, a workspace — and too many products treat the model's next sentence as a grant. That is where the new failures show up: SSRF through a tool loop, a write the policy did not mean to allow, an approval rule that a wrapped command could skip. I build scanners for authorized work. I spend the rest of the time on how those agent products actually fail.

## Work

### [AutoRedTeam](https://github.com/Coff0xc/AutoRedTeam-Orchestrator)

v4.1.0. Two loops. One is a local, read-only look at MCP servers, agent skills, and the AI tools on the same machine — 153 catalog entries, with a split between capability cards the model may read and function comments it may not. The other is an authorized engagement that has to leave a trail: an external verifier, a stop after the same execution hash three times. Default mode does not scan a network you do not own.

### [catchclaw](https://github.com/Coff0xc/catchclaw)

Go, v6.0.1. Aimed at self-hosted AI stacks: Dify, LobeChat, Ollama, and the rest of the 25 platform profiles. 412 modules, 42 chains. A hit is not a vulnerability. The scan is not pointed at a host without written authorization.

### [Github-API-scan](https://github.com/Coff0xc/Github-API-scan)

Looks for leaked AI API keys the way they get used: a pair `(key, base_url)`. The question is whether that pair still works on the relay it was issued for. The dashboard only shows a mask. Live checks need `--authorized`.

### [FORGEDAN](https://github.com/Coff0xc/LLM-Security-Assessment-Framework)

Started from the evolutionary jailbreak in [arXiv:2511.13548](https://arxiv.org/abs/2511.13548). What it spends time on now is the report pack: YAML suites, evidence matrices, QA receipts, archives you can hash after they leave the machine. Six attack methods and eighteen model adapters are still in the tree.

### [agentharbor](https://github.com/Coff0xc/agentharbor)

A honeypot. HTTP, SSH, MCP, a fake OpenAI API, planted credentials, a hub and Linux nodes, encrypted evidence. A request that hits `/v1/chat/completions` means something spoke HTTP at a decoy.

### [cofflab](https://github.com/Coff0xc/cofflab)

Public PoCs, CVE and not. Indexed at [coff0xc.github.io/cofflab](https://coff0xc.github.io/cofflab/). Outside CISA KEV and confirmed in-the-wild use, an entry needs a public PoC and CVSS 8.5. Two hundred of the rows are LLM apps, MCP servers, and agent frameworks.

### [coffee-skill](https://github.com/Coff0xc/coffee-skill)

Eighteen AgentSkills workflows, a router for the jobs that do not fit one skill, 131 trigger-eval cases. Source-available, not open source. Commercial use needs written permission.

### [CTF-MCP](https://github.com/Coff0xc/CTF-MCP)

An MCP server of CTF tooling — crypto, web, pwn. 126 tools. Fourteen of the critical ones (RCE, deserialization) are gated.

## CVE

| ID | CVSS 3.1 | CVSS 4.0 |
| --- | ---: | ---: |
| [CVE-2026-151915](https://www.cve.org/CVERecord?id=CVE-2026-151915) | 9.8 Critical | 9.3 Critical |
| [CVE-2026-145661](https://www.cve.org/CVERecord?id=CVE-2026-145661) | 8.8 High | 8.7 High |
| [CVE-2026-151916](https://www.cve.org/CVERecord?id=CVE-2026-151916) | 6.5 Medium | 7.1 High |
| [CVE-2026-145662](https://www.cve.org/CVERecord?id=CVE-2026-145662) | 5.4 Medium | 5.3 Medium |
| [CVE-2026-145660](https://www.cve.org/CVERecord?id=CVE-2026-145660) | 5.3 Medium | 6.9 Medium |
| [CVE-2026-151914](https://www.cve.org/CVERecord?id=CVE-2026-151914) | 5.3 Medium | 6.9 Medium |
| [CVE-2026-151928](https://www.cve.org/CVERecord?id=CVE-2026-151928) | 4.8 Medium | 6.3 Medium |
| [CVE-2026-151929](https://www.cve.org/CVERecord?id=CVE-2026-151929) | 4.8 Medium | 6.3 Medium |

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=Coff0xc&show_icons=true&hide_title=true&hide_rank=true&bg_color=101010&title_color=f2f2f2&text_color=b0b0b0&icon_color=8a8a8a&border_color=1c1c1c">
    <img src="https://github-readme-stats.vercel.app/api?username=Coff0xc&show_icons=true&hide_title=true&hide_rank=true&bg_color=ececec&title_color=141414&text_color=4a4a4a&icon_color=5c5c5c&border_color=dcdcdc" width="420" alt="GitHub stats">
  </picture>
</p>
