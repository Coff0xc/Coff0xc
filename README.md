<p align="center">
  <picture>
    <source media="(max-width: 540px), (min-width: 768px) and (max-width: 890px)" srcset="assets/ravens/midnight-small.webp">
    <img src="assets/ravens/midnight.webp" width="100%" alt="Coff0xc · AI security researcher. Two ravens above a city at night.">
  </picture>
</p>

<p align="center">
  <strong>What happens after “Allow”?</strong><br>
  I study how AI agents get access to files, tools, and credentials.<br>
  I build tools in <strong>Python</strong> and <strong>Go</strong> to audit MCP permissions and check AI releases.
</p>

<p align="center">
  <a href="https://coff0xc.github.io/"><img src="assets/ravens/website.svg" alt="Website" height="32"></a>&nbsp;
  <a href="https://coff0xc.github.io/blog/"><img src="assets/ravens/blog.svg" alt="Blog" height="32"></a>&nbsp;
  <a href="https://github.com/coff0xc"><b>GitHub</b></a>
</p>

### <img src="assets/ravens/spark.svg" width="21" height="21" align="absmiddle" alt=""> &nbsp;Selected projects

<p align="center">
  <a href="https://github.com/Coff0xc/AutoRedTeam-Orchestrator"><picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1040px)" srcset="assets/ravens/autoredteam-small.svg">
    <img width="49%" src="assets/ravens/autoredteam.svg" alt="AutoRedTeam — Python · MCP and AI client audits with file and line references.">
  </picture></a>
  <a href="https://github.com/Coff0xc/catchclaw"><picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1040px)" srcset="assets/ravens/catchclaw-small.svg">
    <img width="49%" src="assets/ravens/catchclaw.svg" alt="CatchClaw — Go · AI release checks with evidence you can review offline.">
  </picture></a>
  <br>
  <a href="https://coff0xc.github.io/cofflab/"><picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1040px)" srcset="assets/ravens/cofflab-small.svg">
    <img width="49%" src="assets/ravens/cofflab.svg" alt="cofflab — Web and JSON feeds · CISA KEV status, active threats, and patch guidance by CVE.">
  </picture></a>
  <a href="https://github.com/Coff0xc/sahara"><picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1040px)" srcset="assets/ravens/sahara-small.svg">
    <img width="49%" src="assets/ravens/sahara.svg" alt="Sahara — Go · A honeypot that records tool activity across decoy services.">
  </picture></a>
  <br>
  <a href="https://github.com/Coff0xc/LLM-Security-Assessment-Framework"><picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1040px)" srcset="assets/ravens/forgedan-small.svg">
    <img width="49%" src="assets/ravens/forgedan.svg" alt="FORGEDAN — Python · Repeatable LLM evaluations with reports and QA records.">
  </picture></a>
  <a href="https://github.com/Coff0xc/Github-API-scan"><picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1040px)" srcset="assets/ravens/api-scan-small.svg">
    <img width="49%" src="assets/ravens/api-scan.svg" alt="Github-API-scan — Python · Masked reports of AI keys exposed in your repositories.">
  </picture></a>
</p>

<p align="center">
  <a href="https://github.com/Coff0xc/LLM-Security-Assessment-Framework/blob/main/docs/sample-report-pack/ready-for-handoff/suite-report.md">LLM report</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/Coff0xc/LLM-Security-Assessment-Framework/blob/main/docs/sample-report-pack/ready-for-handoff/suite-qa-receipt.md">QA log</a>
  &nbsp;·&nbsp;
  <a href="https://coff0xc.github.io/cofflab/data/index.json">CVE feeds</a>
</p>

### <img src="assets/ravens/spark.svg" width="21" height="21" align="absmiddle" alt=""> &nbsp;ARTEX disclosures

<p align="center">
  <picture>
    <source media="(max-width: 660px), (min-width: 768px) and (max-width: 1040px)" srcset="assets/ravens/severity-small.svg">
    <img width="99%" src="assets/ravens/severity.svg" alt="Eight published CVEs by CVSS 3.1 severity. One critical, one high, and six medium.">
  </picture>
</p>

I reported flaws in how BaaRai ARTEX handled task isolation, file access, network restrictions, and command approvals.

- **Whose report can the agent edit?** A worker assigned to one task could change another task’s report. [CVE‑2026‑151916](https://www.cve.org/CVERecord?id=CVE-2026-151916)
- **Where can it write?** File changes could extend beyond the assigned workspace. [CVE‑2026‑151915](https://www.cve.org/CVERecord?id=CVE-2026-151915)
- **Which files can it read?** The file service exposed the certificate authority’s private key. [CVE‑2026‑145661](https://www.cve.org/CVERecord?id=CVE-2026-145661)

<details>
<summary><b>All records</b> &nbsp;·&nbsp; CVSS 3.1 and 4.0</summary>

| Finding | v3.1 | v4.0 |
| :--- | ---: | ---: |
| Workspace isolation<br>[CVE-2026-151915](https://www.cve.org/CVERecord?id=CVE-2026-151915) | 9.8 | 9.3 |
| Private key protection<br>[CVE-2026-145661](https://www.cve.org/CVERecord?id=CVE-2026-145661) | 8.8 | 8.7 |
| Report permissions<br>[CVE-2026-151916](https://www.cve.org/CVERecord?id=CVE-2026-151916) | 6.5 | 7.1 |
| Model discovery<br>[CVE-2026-145662](https://www.cve.org/CVERecord?id=CVE-2026-145662) | 5.4 | 5.3 |
| MCP credentials<br>[CVE-2026-145660](https://www.cve.org/CVERecord?id=CVE-2026-145660) | 5.3 | 6.9 |
| Network scope<br>[CVE-2026-151914](https://www.cve.org/CVERecord?id=CVE-2026-151914) | 5.3 | 6.9 |
| Command policy<br>[CVE-2026-151928](https://www.cve.org/CVERecord?id=CVE-2026-151928) | 4.8 | 6.3 |
| Tool approvals<br>[CVE-2026-151929](https://www.cve.org/CVERecord?id=CVE-2026-151929) | 4.8 | 6.3 |

</details>

### <img src="assets/ravens/spark.svg" width="21" height="21" align="absmiddle" alt=""> &nbsp;More projects

- **[cofflab-mcp](https://github.com/Coff0xc/cofflab-mcp)** lets an agent look up affected versions and fixes in the [cofflab catalog](https://github.com/Coff0xc/cofflab) through a read-only interface.
- **[coffee-skill](https://github.com/Coff0xc/coffee-skill)** collects workflows I use for software development, agent evaluation, and technical writing. [Browse the skills](https://coff0xc.github.io/skills/)
- **[CTF-MCP](https://github.com/Coff0xc/CTF-MCP)** connects MCP clients to tools for capture-the-flag competitions and practice labs.

### <img src="assets/ravens/spark.svg" width="21" height="21" align="absmiddle" alt=""> &nbsp;Writing & contact

I write about agent permissions, MCP security, and how to document a finding so someone else can check it. I built my [site](https://github.com/Coff0xc/coff0xc.github.io) with **Astro** and **TypeScript**. It pulls project and skill listings directly from GitHub.

[Read the blog](https://coff0xc.github.io/blog/) &nbsp;·&nbsp; [Subscribe to cofflab](https://coff0xc.github.io/cofflab/data/feed.atom)<br>[GitHub](https://github.com/coff0xc)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Coff0xc/Coff0xc/refs/heads/output/github-snake-dark.svg">
    <img width="100%" src="https://raw.githubusercontent.com/Coff0xc/Coff0xc/refs/heads/output/github-snake.svg" alt="An animated green snake follows Coff0xc’s GitHub contributions.">
  </picture>
  <br>
  <img src="assets/ravens/night-flight.webp" width="100%" alt="Two ravens fly over the city at night.">
</p>
