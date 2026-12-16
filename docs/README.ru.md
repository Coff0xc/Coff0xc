<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="../assets/profile-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="../assets/profile-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../assets/profile-dark.svg">
  <img src="../assets/profile-light.svg" width="1200" alt="Coff0xc — исследования и инженерия безопасности AI. Проверять границы. Создавать защиту.">
</picture>

<p align="center">
  <a href="https://coff0xc.github.io/">Сайт</a>
  &nbsp;·&nbsp;
  <a href="../README.md">English</a>
  &nbsp;·&nbsp;
  <a href="README.zh-CN.md">简体中文</a>
  &nbsp;·&nbsp;
  <a href="../README.md#public-cve-records">Записи CVE</a>
</p>

# Безопасность AI на границе доверия

Я **Coff0xc**, работаю в Гонконге. Меня интересует момент, когда ответ модели становится вызовом инструмента, решением о доступе или обращением к чувствительным данным, и я делаю инструменты, которыми эту границу можно проверить снова.

## Избранные проекты

| Проект | Что делает |
| --- | --- |
| [**AutoRedTeam**](https://github.com/Coff0xc/AutoRedTeam-Orchestrator) | Локальная оценка поверхности атаки MCP и AI. Вывод проходит проверку доказательств. |
| [**catchclaw**](https://github.com/Coff0xc/catchclaw) | Инструменты оценки самостоятельно развёрнутых платформ AI и LLM. На каждую цель нужно письменное разрешение. |
| [**FORGEDAN**](https://github.com/Coff0xc/LLM-Security-Assessment-Framework) | Оценка безопасности LLM вокруг отчёта: воспроизводимые наборы, прослеживаемые доказательства, архив с проверкой целостности. |
| [**agentharbor**](https://github.com/Coff0xc/agentharbor) | Ловушки для HTTP, SSH, MCP и имитаций AI API. Они записывают взаимодействия и не определяют, был ли это AI. |

Ещё: [Github-API-scan](https://github.com/Coff0xc/Github-API-scan) ищет раскрытые ключи AI API в согласованных границах и проверяет, отвечает ли ключ · [CTF-MCP](https://github.com/Coff0xc/CTF-MCP) — инструменты MCP для CTF · [cofflab](https://github.com/Coff0xc/cofflab) — каталог публичных PoC: сначала только чтение, часть записей воспроизводится в изолированной песочнице.

До тестов нужны письменное разрешение и согласованный объём. До вывода нужны воспроизводимые шаги. Влияние, исправление и способ проверки пишутся в одном отчёте.

## Публичные записи

8 публичных записей по [BaaRai ARTEX](https://github.com/BaaRai/ARTEX). Версии и статус сверяйте по ссылкам. Это указатель раскрытий, а не заявление о личном авторстве.

[Восемь записей, влияние и версии исправлений](../README.md#public-cve-records)

## Контакт

Открыт к совместным исследованиям, ответственному раскрытию и оценке AI-продуктов. Начните с системы, задачи и согласованных границ.

[coff0xc.github.io](https://coff0xc.github.io/)
