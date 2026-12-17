<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/profile-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/profile-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-dark.svg">
  <img src="assets/profile-light.svg" width="880" alt="Coff0xc. Security researcher, threat hunter, security engineer, AI security engineer.">
</picture>

<p>
  <a href="https://coff0xc.github.io/">coff0xc.github.io</a>
  &nbsp;·&nbsp;
  <a href="mailto:Coff0xc@protonmail.com">Coff0xc@protonmail.com</a>
</p>

I work on the stretch where a model is allowed to call a tool, and the tool is allowed to touch a host. Prompt injection is the name people use. The failures I keep are more specific: a product that treated a sentence as a control, a client that treated a tool description as the tool, or a run that could not show what executed. I also want the next run to leave a record, not a claim.

## Work

### [AutoRedTeam](https://github.com/Coff0xc/AutoRedTeam-Orchestrator)

Two loops. One is a local, read-only look at MCP servers, agent skills, and the AI tools on the same machine — 153 catalog entries, capability cards the model may read, function comments it may not. The other is an authorized engagement that has to leave a trail: an external verifier, a stop after the same execution hash three times, and an installer that does not ship the experimental engine.

The default mode is safe. It does not scan a network you do not own.

### [catchclaw](https://github.com/Coff0xc/catchclaw)

Go, v6.0.1. Self-hosted AI stacks: Dify, LobeChat, Ollama, and the rest of the 25 platform profiles. 412 modules, 42 chains, 82 DAG edges. A hit is not a vulnerability. The scan is not pointed at a host without written authorization.

### [Github-API-scan](https://github.com/Coff0xc/Github-API-scan)

Looks for leaked AI API keys the way they get used: a pair `(key, base_url)`. The question is whether that pair still works on the relay it was issued for. The dashboard only shows a mask. Live checks need `--authorized`.

### [FORGEDAN](https://github.com/Coff0xc/LLM-Security-Assessment-Framework)

The repo started from the evolutionary jailbreak in [arXiv:2511.13548](https://arxiv.org/abs/2511.13548). What it spends time on now is the report pack: YAML suites, evidence matrices, QA receipts, archives you can hash after they leave the machine. Six attack methods and eighteen model adapters are still in the tree.

### [agentharbor](https://github.com/Coff0xc/agentharbor)

A honeypot. HTTP, SSH, MCP, a fake OpenAI API, planted credentials, a hub and Linux nodes, encrypted evidence. A request that hits `/v1/chat/completions` means something spoke HTTP at a decoy.

### [cofflab](https://github.com/Coff0xc/cofflab)

Public PoCs, CVE and not. Indexed at [coff0xc.github.io/cofflab](https://coff0xc.github.io/cofflab/). Outside CISA KEV and confirmed in-the-wild use, an entry needs a public PoC and CVSS 8.5. Two hundred of the rows are LLM apps, MCP servers, and agent frameworks.

### [coffee-skill](https://github.com/Coff0xc/coffee-skill)

Eighteen AgentSkills workflows, a router for the jobs that do not fit one skill, 131 trigger-eval cases. Source-available, not open source. Commercial use needs written permission.

### [CTF-MCP](https://github.com/Coff0xc/CTF-MCP)

An MCP server of CTF tooling — crypto, web, pwn. 126 tools. Fourteen of the critical ones (RCE, deserialization) are gated.

## CVE

[CVE-2026-145660](https://www.cve.org/CVERecord?id=CVE-2026-145660) · [CVE-2026-145661](https://www.cve.org/CVERecord?id=CVE-2026-145661) · [CVE-2026-145662](https://www.cve.org/CVERecord?id=CVE-2026-145662) · [CVE-2026-151914](https://www.cve.org/CVERecord?id=CVE-2026-151914) · [CVE-2026-151915](https://www.cve.org/CVERecord?id=CVE-2026-151915) · [CVE-2026-151916](https://www.cve.org/CVERecord?id=CVE-2026-151916) · [CVE-2026-151928](https://www.cve.org/CVERecord?id=CVE-2026-151928) · [CVE-2026-151929](https://www.cve.org/CVERecord?id=CVE-2026-151929)
