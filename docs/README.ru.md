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

Мне важно место, где ответ модели становится вызовом инструмента, правом или доступом к данным. Без письменных границ я не тестирую.

<table>
<tr>
<td width="33%" valign="top">

**Модель → агент**

Инъекции в промпт и перехват агента. Фраза «так нельзя» — не контроль.

</td>
<td width="33%" valign="top">

**Агент → инструмент**

Доверяет ли MCP описанию инструмента, не подменено ли оно, и можно ли обойти подтверждение.

</td>
<td width="33%" valign="top">

**Инструмент → среда**

Кто имеет право действовать, куда утекают секреты, SSRF, и можно ли потом проверить след запуска.

</td>
</tr>
</table>

## Что делаю

<table>
<tr>
<td width="28%"><a href="https://github.com/Coff0xc/AutoRedTeam-Orchestrator"><b>AutoRedTeam</b></a></td>
<td>Локальная оценка поверхности атаки MCP и AI. Находку оставляю только если она проходит проверку доказательств.</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/catchclaw"><b>catchclaw</b></a></td>
<td>Проверка самостоятельно развёрнутых платформ AI и LLM.</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/LLM-Security-Assessment-Framework"><b>FORGEDAN</b></a></td>
<td>Тесты безопасности LLM, которые заканчиваются отчётом. Его можно прогнать ещё раз.</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/agentharbor"><b>agentharbor</b></a></td>
<td>Ловушки для HTTP, SSH, MCP и поддельных AI API.</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/Github-API-scan"><b>Github-API-scan</b></a></td>
<td>Ищет раскрытые ключи AI API в согласованных границах и проверяет, отвечает ли ключ.</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/CTF-MCP"><b>CTF-MCP</b></a></td>
<td>Инструменты MCP для CTF.</td>
</tr>
<tr>
<td><a href="https://github.com/Coff0xc/cofflab"><b>cofflab</b></a></td>
<td>Публичные PoC, которые я сначала читаю. Часть прогоняю в песочнице.</td>
</tr>
</table>

## CVE

<table>
<tr>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-145660">CVE-2026-145660</a></td>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-145661">CVE-2026-145661</a></td>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-145662">CVE-2026-145662</a></td>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-151914">CVE-2026-151914</a></td>
</tr>
<tr>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-151915">CVE-2026-151915</a></td>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-151916">CVE-2026-151916</a></td>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-151928">CVE-2026-151928</a></td>
<td><a href="https://www.cve.org/CVERecord?id=CVE-2026-151929">CVE-2026-151929</a></td>
</tr>
</table>
