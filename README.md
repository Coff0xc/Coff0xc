<p align="center">
  <picture>
    <source media="(max-width: 540px), (min-width: 768px) and (max-width: 890px)" srcset="assets/ravens/midnight-small.webp">
    <img src="assets/ravens/midnight.webp" width="100%" alt="coff0xc · AI security researcher">
  </picture>
</p>

<h3 align="center">What can an agent change?</h3>

<p align="center">
  In ARTEX, I found that an agent assigned to one task could <a href="https://www.cve.org/CVERecord?id=CVE-2026-151916">rewrite another task’s report</a>.<br>
  I build <strong>Python</strong> and <strong>Go</strong> tools to test those boundaries before release.
</p>

<p align="center">
  <a href="https://coff0xc.github.io/"><img src="assets/ravens/website.svg" alt="Personal site" height="32"></a>&nbsp;
  <a href="https://coff0xc.github.io/blog/"><img src="assets/ravens/blog.svg" alt="Research blog" height="32"></a>&nbsp;
  <a href="https://coff0xc.github.io/cofflab/"><img src="assets/portfolio/catalog.svg" alt="Search the CVE catalog" height="32"></a>
</p>

### <img src="assets/portfolio/access.svg" width="26" height="26" align="absmiddle" alt=""> &nbsp;Permissions & credentials

<p align="center">
  <a href="https://github.com/coff0xc/AutoRedTeam-Orchestrator"><picture>
    <source media="(max-width: 600px), (min-width: 768px) and (max-width: 996px)" srcset="assets/ravens/autoredteam-small.svg">
    <img src="assets/portfolio/autoredteam.jpg" width="49%" alt="AutoRedTeam · Local MCP security audits">
  </picture></a>
  <a href="https://github.com/coff0xc/Github-API-scan"><picture>
    <source media="(max-width: 600px), (min-width: 768px) and (max-width: 996px)" srcset="assets/ravens/api-scan-small.svg">
    <img src="assets/portfolio/api-scan.jpg" width="49%" alt="Github-API-scan · AI key exposure review">
  </picture></a>
</p>

**[AutoRedTeam](https://github.com/coff0xc/AutoRedTeam-Orchestrator)** pinpoints risky MCP settings by file and line in a local audit. [Permission model](https://github.com/coff0xc/AutoRedTeam-Orchestrator/blob/main/docs/security-model.md)

**[Github-API-scan](https://github.com/coff0xc/Github-API-scan)** flags exposed AI keys in your repositories and masks each value. [Dashboard](https://github.com/coff0xc/Github-API-scan/blob/main/assets/screenshot.png)

### <img src="assets/portfolio/release.svg" width="26" height="26" align="absmiddle" alt=""> &nbsp;Release decisions

<p align="center">
  <a href="https://github.com/coff0xc/catchclaw"><picture>
    <source media="(max-width: 600px), (min-width: 768px) and (max-width: 996px)" srcset="assets/ravens/catchclaw-small.svg">
    <img src="assets/portfolio/catchclaw.jpg" width="49%" alt="CatchClaw · AI release checks">
  </picture></a>
  <a href="https://github.com/coff0xc/LLM-Security-Assessment-Framework"><picture>
    <source media="(max-width: 600px), (min-width: 768px) and (max-width: 996px)" srcset="assets/ravens/forgedan-small.svg">
    <img src="assets/portfolio/forgedan.jpg" width="49%" alt="FORGEDAN · LLM security assessments">
  </picture></a>
</p>

**[CatchClaw](https://github.com/coff0xc/catchclaw)** compares evidence with release policy and flags what’s missing. [Four release decisions](https://github.com/coff0xc/catchclaw/blob/master/examples/acceptance/README.md)

**[FORGEDAN](https://github.com/coff0xc/LLM-Security-Assessment-Framework)** pairs reproducible LLM test reports with the checks they passed. [Sample report](https://github.com/coff0xc/LLM-Security-Assessment-Framework/blob/main/docs/sample-report-pack/ready-for-handoff/suite-report.md) · [QA checks](https://github.com/coff0xc/LLM-Security-Assessment-Framework/blob/main/docs/sample-report-pack/ready-for-handoff/suite-qa-receipt.md)

### <img src="assets/portfolio/monitor.svg" width="26" height="26" align="absmiddle" alt=""> &nbsp;Threat monitoring

<p align="center">
  <a href="https://github.com/coff0xc/cofflab"><picture>
    <source media="(max-width: 600px), (min-width: 768px) and (max-width: 996px)" srcset="assets/ravens/cofflab-small.svg">
    <img src="assets/portfolio/cofflab.jpg" width="49%" alt="cofflab · Vulnerability intelligence">
  </picture></a>
  <a href="https://github.com/coff0xc/sahara"><picture>
    <source media="(max-width: 600px), (min-width: 768px) and (max-width: 996px)" srcset="assets/ravens/sahara-small.svg">
    <img src="assets/portfolio/sahara.jpg" width="49%" alt="Sahara · A honeypot for observing agent behavior">
  </picture></a>
</p>

**[cofflab](https://github.com/coff0xc/cofflab)** helps you prioritize patches using CISA KEV and reports of active exploitation. [Search by CVE](https://coff0xc.github.io/cofflab/)

**[Sahara](https://github.com/coff0xc/sahara)** traces the reuse of planted credentials across honeypot sessions. [Agent trials](https://github.com/coff0xc/sahara/blob/main/docs/agent-boundary-trials.md)

### <img src="assets/ravens/spark.svg" width="22" height="22" align="absmiddle" alt=""> &nbsp;Vulnerability disclosures

<p align="center">
  <picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1040px)" srcset="assets/ravens/severity-small.svg">
    <img width="100%" src="assets/ravens/severity.svg" alt="Eight published CVEs in BaaRai ARTEX. By CVSS 3.1, one critical, one high, and six medium.">
  </picture>
</p>

Two of my eight findings in **BaaRai ARTEX** involved file access. An agent could [write outside its assigned directory](https://www.cve.org/CVERecord?id=CVE-2026-151915), and the file service could [expose the proxy’s certificate authority key](https://www.cve.org/CVERecord?id=CVE-2026-145661).

<details>
<summary><strong>All eight disclosures</strong> &nbsp;·&nbsp; CVSS 3.1 and 4.0</summary>

| Finding | v3.1 | v4.0 |
| :--- | ---: | ---: |
| Workspace writes<br>[CVE-2026-151915](https://www.cve.org/CVERecord?id=CVE-2026-151915) | 9.8 | 9.3 |
| Private key exposure<br>[CVE-2026-145661](https://www.cve.org/CVERecord?id=CVE-2026-145661) | 8.8 | 8.7 |
| Report ownership<br>[CVE-2026-151916](https://www.cve.org/CVERecord?id=CVE-2026-151916) | 6.5 | 7.1 |
| Model discovery<br>[CVE-2026-145662](https://www.cve.org/CVERecord?id=CVE-2026-145662) | 5.4 | 5.3 |
| MCP credential leak<br>[CVE-2026-145660](https://www.cve.org/CVERecord?id=CVE-2026-145660) | 5.3 | 6.9 |
| Network restrictions<br>[CVE-2026-151914](https://www.cve.org/CVERecord?id=CVE-2026-151914) | 5.3 | 6.9 |
| Command policy<br>[CVE-2026-151928](https://www.cve.org/CVERecord?id=CVE-2026-151928) | 4.8 | 6.3 |
| Tool approvals<br>[CVE-2026-151929](https://www.cve.org/CVERecord?id=CVE-2026-151929) | 4.8 | 6.3 |

</details>

### <img src="assets/ravens/spark.svg" width="22" height="22" align="absmiddle" alt=""> &nbsp;Companion tools

- **[cofflab-mcp](https://github.com/coff0xc/cofflab-mcp)** gives agents read-only access to the vulnerability catalog. [JSON feeds](https://coff0xc.github.io/cofflab/data/index.json) · [Atom](https://coff0xc.github.io/cofflab/data/feed.atom)
- **[coffee-skill](https://github.com/coff0xc/coffee-skill)** collects workflows for coding, testing agents, and writing docs. [Browse skills](https://coff0xc.github.io/skills/)
- **[CTF-MCP](https://github.com/coff0xc/CTF-MCP)** connects MCP clients to tools for competitions and practice labs.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/coff0xc/coff0xc/refs/heads/output/github-snake-dark.svg">
    <img width="100%" src="https://raw.githubusercontent.com/coff0xc/coff0xc/refs/heads/output/github-snake.svg" alt="GitHub contribution history for coff0xc">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/coff0xc?tab=repositories">All repositories</a> &nbsp;·&nbsp;
  <a href="https://coff0xc.github.io/blog/">Blog</a> &nbsp;·&nbsp;
  <a href="https://coff0xc.github.io/">Website</a>
</p>

<img src="assets/ravens/night-flight.webp" width="100%" alt="Two ravens in flight above the city at night">
