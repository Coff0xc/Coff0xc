<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/profile-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/profile-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-dark.svg">
  <img src="assets/profile-light.svg" width="1200" alt="Coff0xc. Security researcher, threat hunter, security engineer, AI security engineer.">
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

I'm a security researcher. I hunt, and I write the tools I hunt with. A lot of that work is now AI security: the model, the agent wrapped around it, and the MCP server the agent is allowed to call.

What I keep running into is not a clever prompt. A product takes a sentence from the model and treats it as a decision. The sentence becomes a tool call, the tool call becomes a permission, and the permission reaches a file, a key, or another host. I test that chain. I also want the next person to be able to run it again without taking my word for it.

I don't start without a written scope.

## Where I look

**From the model to the agent.** Prompt injection and hijacking. The failure I care about is an instruction that was never a control: someone told the model not to, and the product treated that sentence as the boundary.

**From the agent to the tool.** This is where MCP stops being a diagram. The client has to decide whether a tool description is the tool, whether a poisoned description should be loaded, and whether an approval is actually on the path. Those are three different decisions. A lot of deployments collapse them into one.

**From the tool to the machine.** Who is allowed to act, where a secret is sitting when the tool can read it, SSRF out of a model setting or a fetch tool, and the record of what ran. If I can't show the request and what it touched, I don't keep the finding.

## What I ship

### [AutoRedTeam](https://github.com/Coff0xc/AutoRedTeam-Orchestrator)

Local assessment for an MCP server or an AI app you are allowed to test. It walks the attack surface on that machine, and a result does not leave the tool unless it passes an evidence gate. I built it because "the model found an issue" is not something the person who has to fix it can rerun.

### [catchclaw](https://github.com/Coff0xc/catchclaw)

Go. For self-hosted AI platforms: Dify, LobeChat, Ollama, and the others listed in that repo. It assumes you already have written permission for the host. If you don't, this is the wrong tool.

### [FORGEDAN](https://github.com/Coff0xc/LLM-Security-Assessment-Framework)

LLM security assessment aimed at the handoff, not the demo. Suites you can run again, an evidence pack you can trace, an archive you can check. A Vue dashboard sits on top so the run isn't only a directory of logs.

### [agentharbor](https://github.com/Coff0xc/agentharbor)

A honeypot, not a detector. HTTP, SSH, MCP, and a fake OpenAI API. It plants credentials, encrypts what it records, and can run as a hub with nodes. It writes down what touched it. It does not try to decide whether the caller was a model.

### [Github-API-scan](https://github.com/Coff0xc/Github-API-scan)

Walks a GitHub or local git tree you scoped, looking for AI API keys. When it finds one, it keeps the relay URL that was next to the key and checks whether the key still answers. The dashboard is in the repo.

### [CTF-MCP](https://github.com/Coff0xc/CTF-MCP)

An MCP server for CTF work: web, crypto, and pwn. Enough tools that I can hand the model a call instead of pasting the command myself.

### [cofflab](https://github.com/Coff0xc/cofflab)

A shelf of public PoCs. I read an entry before it goes in the index. Some of them I reproduce in a sandbox. The index is in English, Chinese, and Japanese. I don't execute an unreviewed entry on a normal machine.

## CVE

From the ARTEX work:

[CVE-2026-145660](https://www.cve.org/CVERecord?id=CVE-2026-145660) · [CVE-2026-145661](https://www.cve.org/CVERecord?id=CVE-2026-145661) · [CVE-2026-145662](https://www.cve.org/CVERecord?id=CVE-2026-145662) · [CVE-2026-151914](https://www.cve.org/CVERecord?id=CVE-2026-151914) · [CVE-2026-151915](https://www.cve.org/CVERecord?id=CVE-2026-151915) · [CVE-2026-151916](https://www.cve.org/CVERecord?id=CVE-2026-151916) · [CVE-2026-151928](https://www.cve.org/CVERecord?id=CVE-2026-151928) · [CVE-2026-151929](https://www.cve.org/CVERecord?id=CVE-2026-151929)

If you have a system and a scope, write to [Coff0xc@protonmail.com](mailto:Coff0xc@protonmail.com). The site is [coff0xc.github.io](https://coff0xc.github.io/).
