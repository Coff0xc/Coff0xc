<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/profile-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/profile-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-dark.svg">
  <img src="assets/profile-light.svg" width="1200" alt="Coff0xc — AI security research and engineering. Test the boundary. Build the defense.">
</picture>

<p align="center">
  <a href="https://coff0xc.github.io/">Website</a>
  &nbsp;·&nbsp;
  <a href="#简体中文">简体中文</a>
  &nbsp;·&nbsp;
  <a href="#русский">Русский</a>
  &nbsp;·&nbsp;
  <a href="#public-cve-records">CVE records</a>
</p>

# AI security at the trust boundary

I’m **Coff0xc**, based in Hong Kong. I study what happens when model output becomes a tool call, a permission decision, or access to sensitive data, and I build tools that make that boundary testable again.

## Selected work

| Project | What it covers |
| --- | --- |
| [**AutoRedTeam**](https://github.com/Coff0xc/AutoRedTeam-Orchestrator) | Local MCP and AI attack-surface assessment. A conclusion has to pass an evidence gate. |
| [**catchclaw**](https://github.com/Coff0xc/catchclaw) | Assessment tooling for self-hosted AI and LLM platforms. Every target needs written authorization. |
| [**FORGEDAN**](https://github.com/Coff0xc/LLM-Security-Assessment-Framework) | Report-first LLM assessment: reproducible suites, traceable evidence packs, and integrity-checked archives. |
| [**agentharbor**](https://github.com/Coff0xc/agentharbor) | Honeypots for HTTP, SSH, MCP, and simulated AI APIs. It records interactions. It does not detect AI. |

Also: [Github-API-scan](https://github.com/Coff0xc/Github-API-scan) checks a scoped tree for exposed AI API keys and whether a key still answers · [CTF-MCP](https://github.com/Coff0xc/CTF-MCP) is an MCP toolset for CTF work · [cofflab](https://github.com/Coff0xc/cofflab) is a curated public PoC index, reviewed read-only, with some entries reproduced in an isolated sandbox.

Written authorization and a defined scope come before testing. A reproduction comes before a conclusion. The impact, the fix, and how to verify the fix go in the same report.

## 简体中文

我是 **Coff0xc**，在香港做 LLM、AI Agent 和 MCP 的安全研究。我关心的是模型输出变成工具调用、权限决定或敏感数据访问时，这条边界还在不在，并做出能把这条边界再测一遍的工具。

| 项目 | 在做什么 |
| --- | --- |
| [**AutoRedTeam**](https://github.com/Coff0xc/AutoRedTeam-Orchestrator) | 本地 MCP / AI 攻击面评估。结论要过证据门禁。 |
| [**catchclaw**](https://github.com/Coff0xc/catchclaw) | 面向自托管 AI 与 LLM 平台的评估工具。每个目标都要有书面授权。 |
| [**FORGEDAN**](https://github.com/Coff0xc/LLM-Security-Assessment-Framework) | 以报告为交付的 LLM 安全评估：可复现套件、可追溯证据包、完整性可校验的归档。 |
| [**agentharbor**](https://github.com/Coff0xc/agentharbor) | HTTP、SSH、MCP 和模拟 AI API 的蜜罐，用来记录交互，不是 AI 检测器。 |

另外在做：[Github-API-scan](https://github.com/Coff0xc/Github-API-scan) 在约定范围内检查暴露的 AI API 密钥，以及密钥是否仍能用 · [CTF-MCP](https://github.com/Coff0xc/CTF-MCP) 面向 CTF 的 MCP 工具 · [cofflab](https://github.com/Coff0xc/cofflab) 公开 PoC 索引，先做只读核对，一部分在隔离沙箱里复现。

测试前要有书面授权和明确范围。先有可复现的记录，再写结论。影响、修复方法和复核方式写在同一份报告里。

## Русский

Я **Coff0xc**, работаю в Гонконге. Меня интересует момент, когда ответ модели становится вызовом инструмента, решением о доступе или обращением к чувствительным данным, и я делаю инструменты, которыми эту границу можно проверить снова.

| Проект | Что делает |
| --- | --- |
| [**AutoRedTeam**](https://github.com/Coff0xc/AutoRedTeam-Orchestrator) | Локальная оценка поверхности атаки MCP и AI. Вывод проходит проверку доказательств. |
| [**catchclaw**](https://github.com/Coff0xc/catchclaw) | Инструменты оценки самостоятельно развёрнутых платформ AI и LLM. На каждую цель нужно письменное разрешение. |
| [**FORGEDAN**](https://github.com/Coff0xc/LLM-Security-Assessment-Framework) | Оценка безопасности LLM вокруг отчёта: воспроизводимые наборы, прослеживаемые доказательства, архив с проверкой целостности. |
| [**agentharbor**](https://github.com/Coff0xc/agentharbor) | Ловушки для HTTP, SSH, MCP и имитаций AI API. Они записывают взаимодействия и не определяют, был ли это AI. |

Ещё: [Github-API-scan](https://github.com/Coff0xc/Github-API-scan) ищет раскрытые ключи AI API в согласованных границах и проверяет, отвечает ли ключ · [CTF-MCP](https://github.com/Coff0xc/CTF-MCP) — инструменты MCP для CTF · [cofflab](https://github.com/Coff0xc/cofflab) — каталог публичных PoC: сначала только чтение, часть записей воспроизводится в изолированной песочнице.

До тестов нужны письменное разрешение и согласованный объём. До вывода нужны воспроизводимые шаги. Влияние, исправление и способ проверки пишутся в одном отчёте.

## Public CVE records

**8 records in [BaaRai ARTEX](https://github.com/BaaRai/ARTEX).** The links below are the source of truth for affected versions and status. This is a disclosure index, not a claim of individual authorship.

8 条 [BaaRai ARTEX](https://github.com/BaaRai/ARTEX) 的公开记录。受影响版本和当前状态以链接中的记录为准。这是披露索引，不是个人署名声明。

8 публичных записей по [BaaRai ARTEX](https://github.com/BaaRai/ARTEX). Версии и статус сверяйте по ссылкам. Это указатель раскрытий, а не заявление о личном авторстве.

<details>
<summary>Impact and fixed versions</summary>

| Record | Impact | Fixed in |
| --- | --- | --- |
| [CVE-2026-145660](https://www.cve.org/CVERecord?id=CVE-2026-145660) | Legacy MCP SSE SSRF / credential forwarding | `0.7.0` |
| [CVE-2026-145661](https://www.cve.org/CVERecord?id=CVE-2026-145661) | Capture-proxy CA private-key exposure | `0.7.0` |
| [CVE-2026-145662](https://www.cve.org/CVERecord?id=CVE-2026-145662) | Authenticated SSRF in model configuration | `0.7.0` |
| [CVE-2026-151914](https://www.cve.org/CVERecord?id=CVE-2026-151914) | `0.0.0.0/8` target-gate bypass | `0.7.1` |
| [CVE-2026-151915](https://www.cve.org/CVERecord?id=CVE-2026-151915) | TOCTOU symlink arbitrary file write | `0.7.1` |
| [CVE-2026-151916](https://www.cve.org/CVERecord?id=CVE-2026-151916) | Cross-task IDOR in finding-report updates | `0.7.1` |
| [CVE-2026-151928](https://www.cve.org/CVERecord?id=CVE-2026-151928) | Bash policy bypass via wrappers and command chaining | `0.7.1` |
| [CVE-2026-151929](https://www.cve.org/CVERecord?id=CVE-2026-151929) | Incomplete always-allow denylist; approval bypass | `0.7.1` |

The first three affect versions before `0.7.0`. The other five affect versions before `0.7.1`. CVE-2026-151928 affects `0.7.0` through versions below `0.7.1`.

</details>

## Contact

Open to joint research, responsible disclosure, and AI product assessments. Start with the system, the question, and the authorized scope.

欢迎联合研究、负责任披露和 AI 产品评估。联系时先说明系统、问题和已授权的范围。

Открыт к совместным исследованиям, ответственному раскрытию и оценке AI-продуктов. Начните с системы, задачи и согласованных границ.

[coff0xc.github.io](https://coff0xc.github.io/)
