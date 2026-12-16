<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="../assets/profile-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="../assets/profile-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../assets/profile-dark.svg">
  <img src="../assets/profile-light.svg" width="1200" alt="Coff0xc — AI 安全研究与工程。测试边界，构建防御。">
</picture>

<p align="center">
  <a href="https://coff0xc.github.io/">个人网站</a>
  &nbsp;·&nbsp;
  <a href="../README.md">English</a>
  &nbsp;·&nbsp;
  <a href="README.ru.md">Русский</a>
  &nbsp;·&nbsp;
  <a href="../README.md#public-cve-records">CVE 记录</a>
</p>

# 在信任边界上研究 AI 安全

我是 **Coff0xc**，在香港做 LLM、AI Agent 和 MCP 的安全研究。我关心的是模型输出变成工具调用、权限决定或敏感数据访问时，这条边界还在不在，并做出能把这条边界再测一遍的工具。

## 代表项目

| 项目 | 在做什么 |
| --- | --- |
| [**AutoRedTeam**](https://github.com/Coff0xc/AutoRedTeam-Orchestrator) | 本地 MCP / AI 攻击面评估。结论要过证据门禁。 |
| [**catchclaw**](https://github.com/Coff0xc/catchclaw) | 面向自托管 AI 与 LLM 平台的评估工具。每个目标都要有书面授权。 |
| [**FORGEDAN**](https://github.com/Coff0xc/LLM-Security-Assessment-Framework) | 以报告为交付的 LLM 安全评估：可复现套件、可追溯证据包、完整性可校验的归档。 |
| [**agentharbor**](https://github.com/Coff0xc/agentharbor) | HTTP、SSH、MCP 和模拟 AI API 的蜜罐，用来记录交互，不是 AI 检测器。 |

另外在做：[Github-API-scan](https://github.com/Coff0xc/Github-API-scan) 在约定范围内检查暴露的 AI API 密钥，以及密钥是否仍能用 · [CTF-MCP](https://github.com/Coff0xc/CTF-MCP) 面向 CTF 的 MCP 工具 · [cofflab](https://github.com/Coff0xc/cofflab) 公开 PoC 索引，先做只读核对，一部分在隔离沙箱里复现。

测试前要有书面授权和明确范围。先有可复现的记录，再写结论。影响、修复方法和复核方式写在同一份报告里。

## 公开记录

8 条 [BaaRai ARTEX](https://github.com/BaaRai/ARTEX) 的公开记录。受影响版本和当前状态以记录页为准。这是披露索引，不是个人署名声明。

[查看 8 条记录、影响和修复版本](../README.md#public-cve-records)

## 联系

欢迎联合研究、负责任披露和 AI 产品评估。联系时先说明系统、问题和已授权的范围。

[coff0xc.github.io](https://coff0xc.github.io/)
