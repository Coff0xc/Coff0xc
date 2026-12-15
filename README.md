<div align="center">

# Coff0xc

### AI Security Researcher · Agent Security Engineer · Red Teamer

**I break AI systems so they can be defended.**  
**我拆解 AI 系统，只为让它们更安全。**  
**Я ломаю AI-системы, чтобы их можно было защищать.**

[![Website](https://img.shields.io/badge/website-coff0xc.github.io-111827?style=for-the-badge&logo=googlechrome&logoColor=white)](https://coff0xc.github.io/)
[![GitHub followers](https://img.shields.io/github/followers/Coff0xc?style=for-the-badge&logo=github&label=Followers)](https://github.com/Coff0xc?tab=followers)
[![CVE records](https://img.shields.io/badge/CVE%20records-8-b91c1c?style=for-the-badge&logo=shield&logoColor=white)](https://nvd.nist.gov/vuln/search/results?form_type=Basic&results_type=overview&query=Coff0xc)
[![Location](https://img.shields.io/badge/Hong%20Kong-111827?style=for-the-badge&logo=googlemaps&logoColor=white)](https://coff0xc.github.io/)

</div>

> **Focus:** LLM security · AI agents · MCP and tool security · secret exposure · autonomous red-team automation  
> **方法：**从攻击面发现，到可复现证据，再到防御落地。  
> **Подход:** от обнаружения поверхности атаки к воспроизводимым доказательствам и исправлению.

[English](#english) · [中文](#中文) · [Русский](#русский) · [CVE disclosures](#cve-disclosures)

---

## English

I am an AI security researcher and engineer working where **LLMs, agents, tools, and real production boundaries meet**. I build offensive and defensive systems for authorized assessments, then turn findings into evidence that another team can reproduce and fix.

### What I work on

| Area | What I investigate or build |
| --- | --- |
| **LLM & agent security** | Prompt injection, agent hijacking, jailbreak evaluation, unsafe autonomy |
| **MCP & tool security** | Tool poisoning, server exposure, trust boundaries, protocol abuse |
| **AI application security** | SSRF, secret leakage, authorization failures, sandbox escapes, policy bypasses |
| **Security automation** | Attack-surface discovery, evidence gates, reproducible reports, SARIF-ready workflows |
| **Deception & telemetry** | Honeypots for HTTP, SSH, MCP, and fake OpenAI-compatible APIs |

### Selected work

| Project | Why it matters | Stack |
| --- | --- | --- |
| [**AutoRedTeam-Orchestrator**](https://github.com/Coff0xc/AutoRedTeam-Orchestrator) | Local MCP / AI attack-surface auditing with an evidence gate for authorized engagements | Python |
| [**Github-API-scan**](https://github.com/Coff0xc/Github-API-scan) | Finds leaked AI API keys, maps relay endpoints, and checks key liveness | Python |
| [**catchclaw**](https://github.com/Coff0xc/catchclaw) | Authorized assessment of self-hosted AI / LLM platforms | Go |
| [**CTF-MCP**](https://github.com/Coff0xc/CTF-MCP) | MCP server with 126 tools for Web, Crypto, and Pwn challenges | Python |
| [**FORGEDAN**](https://github.com/Coff0xc/LLM-Security-Assessment-Framework) | Evolutionary LLM security assessment with a Vue 3 dashboard | Python / Vue |
| [**agentharbor**](https://github.com/Coff0xc/agentharbor) | Honeypot for HTTP, SSH, MCP, and fake OpenAI APIs with encrypted evidence | Go |
| [**cofflab**](https://github.com/Coff0xc/cofflab) | Curated public PoC index with read-only review and isolated reproduction | Python |

### How I work

- **Authorized scope only.** Every target needs written permission.
- **Evidence before adjectives.** A finding includes the request, response, impact, and reproduction path.
- **Fix-oriented output.** Reports explain what defenders can change, validate, and monitor.
- **Research that ships.** I turn security research into tools, disclosures, tests, and operational guidance.

---

## 中文

我是一名专注于 **LLM、AI Agent、MCP 与工具链安全** 的安全研究员和工程师。我的工作覆盖授权红队评估、AI 应用安全、漏洞研究和安全自动化：不仅发现问题，还把问题整理成可复现、可修复、可验证的证据。

### 研究与工程方向

- **LLM 与 Agent 安全：**提示词注入、Agent 劫持、越狱评估、不安全自治。
- **MCP 与工具安全：**工具投毒、服务器暴露、信任边界和协议滥用。
- **AI 应用安全：**SSRF、密钥泄露、越权、沙箱逃逸和安全策略绕过。
- **安全自动化：**攻击面发现、证据门禁、可复现报告和 SARIF 工作流。
- **欺骗与观测：**HTTP、SSH、MCP 以及 OpenAI 兼容接口蜜罐和加密证据采集。

### 代表项目

- [**AutoRedTeam-Orchestrator**](https://github.com/Coff0xc/AutoRedTeam-Orchestrator)：面向授权评估的本地 MCP / AI 攻击面审计与证据门禁。
- [**Github-API-scan**](https://github.com/Coff0xc/Github-API-scan)：发现泄露的 AI API Key，关联中转地址并检查密钥存活性。
- [**catchclaw**](https://github.com/Coff0xc/catchclaw)：使用 Go 评估自托管 AI / LLM 平台。
- [**FORGEDAN**](https://github.com/Coff0xc/LLM-Security-Assessment-Framework)：带 Vue 3 面板的进化式 LLM 安全评估框架。
- [**agentharbor**](https://github.com/Coff0xc/agentharbor)：支持 HTTP、SSH、MCP 和伪 OpenAI API 的蜜罐。

### 工作原则

- **只在获得书面授权的范围内测试。**
- **证据优先。**每个结论都包含请求、响应、影响和复现路径。
- **输出面向修复。**报告要能帮助防守方修改、验证和监控。

---

## Русский

Я исследователь и инженер по безопасности AI, работающий на пересечении **LLM, автономных агентов, MCP и инструментов**. Я провожу авторизованные оценки, исследую уязвимости и превращаю результаты в воспроизводимые доказательства, понятные разработчикам и защитникам.

### Основные направления

- **Безопасность LLM и агентов:** prompt injection, захват агентов, оценка jailbreak и небезопасная автономность.
- **Безопасность MCP и инструментов:** tool poisoning, открытые серверы, границы доверия и злоупотребление протоколом.
- **Безопасность AI-приложений:** SSRF, утечки секретов, ошибки авторизации, выход из песочницы и обход политик.
- **Автоматизация безопасности:** обнаружение поверхности атаки, evidence gates, воспроизводимые отчёты и SARIF-процессы.
- **Deception и телеметрия:** honeypot для HTTP, SSH, MCP и совместимых с OpenAI API с шифрованием доказательств.

### Избранные проекты

- [**AutoRedTeam-Orchestrator**](https://github.com/Coff0xc/AutoRedTeam-Orchestrator): аудит поверхности атаки MCP / AI с контролем доказательств для авторизованных работ.
- [**Github-API-scan**](https://github.com/Coff0xc/Github-API-scan): поиск утёкших AI API-ключей, relay-адресов и проверка работоспособности ключей.
- [**catchclaw**](https://github.com/Coff0xc/catchclaw): авторизованная оценка self-hosted платформ AI / LLM на Go.
- [**FORGEDAN**](https://github.com/Coff0xc/LLM-Security-Assessment-Framework): эволюционная оценка безопасности LLM с панелью Vue 3.
- [**agentharbor**](https://github.com/Coff0xc/agentharbor): honeypot для HTTP, SSH, MCP и поддельных OpenAI API.

### Принципы работы

- **Только авторизованный scope.** Для каждой цели требуется письменное разрешение.
- **Доказательства важнее громких формулировок.** В отчёте есть запрос, ответ, влияние и путь воспроизведения.
- **Результат должен помогать защите.** Исследование заканчивается исправлением, тестом и рекомендациями по мониторингу.

---

## CVE disclosures

Eight public CVE records covering **BaaRai ARTEX**, a security-sensitive AI / agent platform. The first three affect versions before `0.7.0`; the remaining five affect versions before `0.7.1` (CVE-2026-151928 affects `0.7.0` through `<0.7.1`).

| CVE | Impact | Fixed in | Public record |
| --- | --- | --- | --- |
| [CVE-2026-145660](https://nvd.nist.gov/vuln/detail/CVE-2026-145660) | Legacy MCP SSE endpoint SSRF / credential forwarding | `0.7.0` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-145660) |
| [CVE-2026-145661](https://nvd.nist.gov/vuln/detail/CVE-2026-145661) | Capture-proxy MITM CA private-key exposure via workspace API | `0.7.0` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-145661) |
| [CVE-2026-145662](https://nvd.nist.gov/vuln/detail/CVE-2026-145662) | Authenticated SSRF through the model configuration API | `0.7.0` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-145662) |
| [CVE-2026-151914](https://nvd.nist.gov/vuln/detail/CVE-2026-151914) | `0.0.0.0/8` target-gate exemption bypass | `0.7.1` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-151914) |
| [CVE-2026-151915](https://nvd.nist.gov/vuln/detail/CVE-2026-151915) | TOCTOU symlink-based arbitrary file write | `0.7.1` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-151915) |
| [CVE-2026-151916](https://nvd.nist.gov/vuln/detail/CVE-2026-151916) | Cross-task IDOR in `update_finding_report` | `0.7.1` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-151916) |
| [CVE-2026-151928](https://nvd.nist.gov/vuln/detail/CVE-2026-151928) | Bash argv deny / ask policy bypass via wrappers and chaining | `0.7.1` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-151928) |
| [CVE-2026-151929](https://nvd.nist.gov/vuln/detail/CVE-2026-151929) | Incomplete always-allow denylist enabling approval bypass | `0.7.1` | [MITRE](https://www.cve.org/CVERecord?id=CVE-2026-151929) |

> **Disclosure note:** CVE pages are the source of truth for affected versions, severity, and references.  受影响版本、评分和参考链接以 CVE 公共记录为准。  Данные об уязвимых версиях, оценке и ссылках следует проверять по публичным записям CVE.

---

## Collaboration / 合作 / Сотрудничество

I am open to:

- AI security research and responsible disclosure collaboration
- Security reviews for AI products, agents, MCP servers, and tool ecosystems
- Red-team automation, evidence pipelines, and detection engineering
- Research exchange, talks, and roles focused on AI security

**If you are building or defending AI systems, feel free to reach out via [GitHub](https://github.com/Coff0xc) or [my website](https://coff0xc.github.io/).**

如果你正在构建或防守 AI 系统，欢迎通过 [GitHub](https://github.com/Coff0xc) 或[个人网站](https://coff0xc.github.io/)联系我。  
Если вы создаёте или защищаете AI-системы, свяжитесь со мной через [GitHub](https://github.com/Coff0xc) или [сайт](https://coff0xc.github.io/).

---

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,go,rust,ts,docker,linux,git,bash&theme=dark&perline=8" alt="Python, Go, Rust, TypeScript, Docker, Linux, Git, Bash" />
</p>

<p align="center">
  <sub>Authorized scope only · Evidence first · Build for defenders</sub>
</p>
