<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="../assets/profile-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="../assets/profile-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../assets/profile-dark.svg">
  <img src="../assets/profile-light.svg" width="1200" alt="Coff0xc. Проверять границы. Создавать защиту.">
</picture>

<p align="center">
  <a href="https://coff0xc.github.io/">Сайт</a>
  &nbsp;·&nbsp;
  <a href="../README.md">English</a>
  &nbsp;·&nbsp;
  <a href="README.zh-CN.md">简体中文</a>
  &nbsp;·&nbsp;
  <a href="mailto:Coff0xc@protonmail.com">Coff0xc@protonmail.com</a>
</p>

# Безопасность AI на границе доверия

Мне важно место, где ответ модели становится вызовом инструмента, правом или доступом к данным.

- **Модель → агент.** Инъекции в промпт и перехват агента. Фраза «так нельзя» — не контроль.
- **Агент → инструмент.** Доверяет ли MCP описанию инструмента, не подменено ли оно, и можно ли обойти подтверждение.
- **Инструмент → среда.** Кто имеет право действовать, куда утекают секреты, SSRF, и можно ли потом проверить след запуска.

Без письменных границ я не тестирую.

## Что делаю

- [**AutoRedTeam**](https://github.com/Coff0xc/AutoRedTeam-Orchestrator) — локальная оценка поверхности атаки MCP и AI. Находку оставляю только если она проходит проверку доказательств.
- [**catchclaw**](https://github.com/Coff0xc/catchclaw) — проверка самостоятельно развёрнутых платформ AI и LLM.
- [**FORGEDAN**](https://github.com/Coff0xc/LLM-Security-Assessment-Framework) — тесты безопасности LLM, которые заканчиваются отчётом, его можно прогнать ещё раз.
- [**agentharbor**](https://github.com/Coff0xc/agentharbor) — ловушки для HTTP, SSH, MCP и поддельных AI API.
- [**Github-API-scan**](https://github.com/Coff0xc/Github-API-scan) — ищет раскрытые ключи AI API в согласованных границах и проверяет, отвечает ли ключ.
- [**CTF-MCP**](https://github.com/Coff0xc/CTF-MCP) — инструменты MCP для CTF.
- [**cofflab**](https://github.com/Coff0xc/cofflab) — публичные PoC, которые я сначала читаю. Часть прогоняю в песочнице.

## CVE

[CVE-2026-145660](https://www.cve.org/CVERecord?id=CVE-2026-145660) · [CVE-2026-145661](https://www.cve.org/CVERecord?id=CVE-2026-145661) · [CVE-2026-145662](https://www.cve.org/CVERecord?id=CVE-2026-145662) · [CVE-2026-151914](https://www.cve.org/CVERecord?id=CVE-2026-151914) · [CVE-2026-151915](https://www.cve.org/CVERecord?id=CVE-2026-151915) · [CVE-2026-151916](https://www.cve.org/CVERecord?id=CVE-2026-151916) · [CVE-2026-151928](https://www.cve.org/CVERecord?id=CVE-2026-151928) · [CVE-2026-151929](https://www.cve.org/CVERecord?id=CVE-2026-151929)
