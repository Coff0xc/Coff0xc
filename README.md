# Coff0xc

**AI Security Researcher · Agent Security Engineer · Red Teamer**

> I break AI systems so they can be defended.  
> 拆解 AI 系统，只为让它们更安全。  
> Я испытываю AI-системы на прочность, чтобы их можно было защищать.

[Website](https://coff0xc.github.io/) · [GitHub](https://github.com/Coff0xc) · Hong Kong

**Focus**  LLMs · AI agents · MCP & tools · security automation

[English](#english) · [简体中文](#简体中文) · [Русский](#русский) · [Research record](#research-record)

---

## English

I work where **LLMs, agents, tools, and real production boundaries meet**. My work spans authorized assessments, vulnerability research, and security engineering—with findings written so another team can reproduce and fix them.

### Selected work

- [**AutoRedTeam-Orchestrator**](https://github.com/Coff0xc/AutoRedTeam-Orchestrator) — MCP / AI attack-surface assessment with evidence gates.
- [**Github-API-scan**](https://github.com/Coff0xc/Github-API-scan) — Finds exposed AI API keys and checks relay endpoints.
- [**catchclaw**](https://github.com/Coff0xc/catchclaw) — Assessment tooling for self-hosted AI platforms.
- [**FORGEDAN**](https://github.com/Coff0xc/LLM-Security-Assessment-Framework) — LLM security testing with an evolutionary engine and dashboard.
- [**CTF-MCP**](https://github.com/Coff0xc/CTF-MCP) · [**agentharbor**](https://github.com/Coff0xc/agentharbor) · [**cofflab**](https://github.com/Coff0xc/cofflab) — CTF tooling, AI honeypots, and a curated PoC index.

### Working principles

**Authorized scope only.** Written permission before testing.  
**Evidence first.** Reproducible requests, impact, and remediation.  
**Build for defenders.** Research should lead to fixes, tests, and useful tools.

---

## 简体中文

我专注于 **LLM、AI Agent、MCP 与工具链的交界处**，从事授权安全评估、漏洞研究和安全工程。重视可复现证据与可落地修复，让研究结果真正帮助开发与防守团队。

### 关注方向

LLM 与 Agent 安全 · MCP 与工具链 · AI 应用漏洞 · 安全自动化 · 蜜罐与威胁观测

### 代表项目

[AutoRedTeam-Orchestrator](https://github.com/Coff0xc/AutoRedTeam-Orchestrator) · [Github-API-scan](https://github.com/Coff0xc/Github-API-scan) · [catchclaw](https://github.com/Coff0xc/catchclaw) · [FORGEDAN](https://github.com/Coff0xc/LLM-Security-Assessment-Framework) · [CTF-MCP](https://github.com/Coff0xc/CTF-MCP) · [agentharbor](https://github.com/Coff0xc/agentharbor) · [cofflab](https://github.com/Coff0xc/cofflab)

**原则：**只在书面授权范围内测试；结论必须有证据、可复现；输出应帮助修复和验证。

---

## Русский

Я работаю на стыке **LLM, AI-агентов, MCP и инструментов**: провожу авторизованные оценки, исследую уязвимости и создаю средства защиты. Для меня важны воспроизводимые доказательства и рекомендации, которые помогают командам исправлять проблемы.

### Направления

Безопасность LLM и агентов · MCP и инструменты · уязвимости AI-приложений · автоматизация безопасности · honeypot и телеметрия

### Избранные проекты

[AutoRedTeam-Orchestrator](https://github.com/Coff0xc/AutoRedTeam-Orchestrator) · [Github-API-scan](https://github.com/Coff0xc/Github-API-scan) · [catchclaw](https://github.com/Coff0xc/catchclaw) · [FORGEDAN](https://github.com/Coff0xc/LLM-Security-Assessment-Framework) · [CTF-MCP](https://github.com/Coff0xc/CTF-MCP) · [agentharbor](https://github.com/Coff0xc/agentharbor) · [cofflab](https://github.com/Coff0xc/cofflab)

**Принципы:** только письменное разрешение на тестирование; доказательства и воспроизводимость; рекомендации должны помогать исправлению и проверке.

---

## Research record

**8 public CVE records** concern vulnerabilities in [BaaRai ARTEX](https://github.com/BaaRai/ARTEX). The record links below are the source of truth for affected versions and status; this is a disclosure index, not a claim of individual authorship.

<details>
<summary>View the eight records</summary>

| CVE | Impact | Fixed in | Record |
| --- | --- | --- | --- |
| [CVE-2026-145660](https://nvd.nist.gov/vuln/detail/CVE-2026-145660) | Legacy MCP SSE SSRF / credential forwarding | `0.7.0` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-145660) |
| [CVE-2026-145661](https://nvd.nist.gov/vuln/detail/CVE-2026-145661) | Capture-proxy CA private-key exposure | `0.7.0` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-145661) |
| [CVE-2026-145662](https://nvd.nist.gov/vuln/detail/CVE-2026-145662) | Authenticated SSRF in model configuration | `0.7.0` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-145662) |
| [CVE-2026-151914](https://nvd.nist.gov/vuln/detail/CVE-2026-151914) | `0.0.0.0/8` target-gate bypass | `0.7.1` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-151914) |
| [CVE-2026-151915](https://nvd.nist.gov/vuln/detail/CVE-2026-151915) | TOCTOU symlink arbitrary file write | `0.7.1` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-151915) |
| [CVE-2026-151916](https://nvd.nist.gov/vuln/detail/CVE-2026-151916) | Cross-task IDOR in finding-report updates | `0.7.1` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-151916) |
| [CVE-2026-151928](https://nvd.nist.gov/vuln/detail/CVE-2026-151928) | Bash policy bypass via wrappers and command chaining | `0.7.1` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-151928) |
| [CVE-2026-151929](https://nvd.nist.gov/vuln/detail/CVE-2026-151929) | Incomplete always-allow denylist; approval bypass | `0.7.1` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-151929) |

</details>

---

## Work together · 合作 · Сотрудничество

Open to AI security research, responsible disclosure, product assessments, talks, and research exchange—including roles focused on AI security.

欢迎 AI 安全研究、负责任披露、产品评估、演讲与研究交流，也欢迎 AI 安全相关岗位联系。

Открыт к сотрудничеству в исследованиях безопасности AI, responsible disclosure, оценке продуктов, выступлениям и обмену опытом. Рассматриваю и профессиональные предложения в сфере AI security.

**Building or defending AI systems?** [Get in touch](https://coff0xc.github.io/) · [GitHub](https://github.com/Coff0xc)

---

<sub>Authorized scope only · Evidence first · Build for defenders</sub>
