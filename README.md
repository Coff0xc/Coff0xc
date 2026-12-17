<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="assets/profile-mobile-dark.svg">
  <source media="(max-width: 600px)" srcset="assets/profile-mobile-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile-dark.svg">
  <img src="assets/profile-light.svg" width="1280" alt="Coff0xc. Security researcher.">
</picture>

<p align="center">
  <samp>
    <a href="https://coff0xc.github.io/">coff0xc.github.io</a>
    ·
    <a href="mailto:Coff0xc@protonmail.com">Coff0xc@protonmail.com</a>
  </samp>
  <br><br>
  <img src="https://img.shields.io/github/followers/Coff0xc?style=flat-square&label=followers&labelColor=222222&color=888888" alt="GitHub followers">
  <img src="https://img.shields.io/github/stars/Coff0xc?style=flat-square&label=stars&labelColor=222222&color=888888" alt="GitHub stars">
</p>

Two things sit on top of each other now. GitHub still leaks API keys in the same ways it did a decade ago. Around that, a lot of new software is a model with a toolbelt — a shell, an HTTP client, a workspace — and too many products treat the model's next sentence as a grant. That is where the new failures show up: SSRF through a tool loop, a write the policy did not mean to allow, an approval rule that a wrapped command could skip. I build scanners for authorized work. I spend the rest of the time on how those agent products actually fail.

## Work

<table>
  <tr>
    <td valign="top" width="50%">
      <a href="https://github.com/Coff0xc/AutoRedTeam-Orchestrator">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/pin/?username=Coff0xc&repo=AutoRedTeam-Orchestrator&hide_border=true&bg_color=161616&title_color=f2f2f2&text_color=b0b0b0&icon_color=8a8a8a">
          <img src="https://github-readme-stats.vercel.app/api/pin/?username=Coff0xc&repo=AutoRedTeam-Orchestrator&hide_border=true&bg_color=f4f4f4&title_color=141414&text_color=4a4a4a&icon_color=5c5c5c" alt="AutoRedTeam-Orchestrator">
        </picture>
      </a>
      <br>
      <samp>v4.1.0</samp>
      <br>
      Two loops. One is a local, read-only look at MCP servers, agent skills, and the AI tools on the same machine. The other is an authorized engagement that has to leave a trail. Default mode does not scan a network you do not own.
    </td>
    <td valign="top" width="50%">
      <a href="https://github.com/Coff0xc/catchclaw">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/pin/?username=Coff0xc&repo=catchclaw&hide_border=true&bg_color=161616&title_color=f2f2f2&text_color=b0b0b0&icon_color=8a8a8a">
          <img src="https://github-readme-stats.vercel.app/api/pin/?username=Coff0xc&repo=catchclaw&hide_border=true&bg_color=f4f4f4&title_color=141414&text_color=4a4a4a&icon_color=5c5c5c" alt="catchclaw">
        </picture>
      </a>
      <br>
      <samp>Go · v6.0.1</samp>
      <br>
      Self-hosted AI stacks: Dify, LobeChat, Ollama. 25 platform profiles, 412 modules. A hit is not a vulnerability. Written authorization first.
    </td>
  </tr>
  <tr>
    <td valign="top" width="50%">
      <a href="https://github.com/Coff0xc/Github-API-scan">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/pin/?username=Coff0xc&repo=Github-API-scan&hide_border=true&bg_color=161616&title_color=f2f2f2&text_color=b0b0b0&icon_color=8a8a8a">
          <img src="https://github-readme-stats.vercel.app/api/pin/?username=Coff0xc&repo=Github-API-scan&hide_border=true&bg_color=f4f4f4&title_color=141414&text_color=4a4a4a&icon_color=5c5c5c" alt="Github-API-scan">
        </picture>
      </a>
      <br>
      Leaked AI keys as <code>(key, base_url)</code> pairs. The question is whether the pair still works. Live checks need <code>--authorized</code>.
    </td>
    <td valign="top" width="50%">
      <a href="https://github.com/Coff0xc/LLM-Security-Assessment-Framework">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/pin/?username=Coff0xc&repo=LLM-Security-Assessment-Framework&hide_border=true&bg_color=161616&title_color=f2f2f2&text_color=b0b0b0&icon_color=8a8a8a">
          <img src="https://github-readme-stats.vercel.app/api/pin/?username=Coff0xc&repo=LLM-Security-Assessment-Framework&hide_border=true&bg_color=f4f4f4&title_color=141414&text_color=4a4a4a&icon_color=5c5c5c" alt="FORGEDAN">
        </picture>
      </a>
      <br>
      From <a href="https://arxiv.org/abs/2511.13548">arXiv:2511.13548</a>. YAML suites, evidence matrices, QA receipts, archives you can hash after they leave the machine.
    </td>
  </tr>
  <tr>
    <td valign="top" width="50%">
      <a href="https://github.com/Coff0xc/agentharbor"><strong>agentharbor</strong></a>
      <br>
      <samp>honeypot</samp>
      <br>
      HTTP, SSH, MCP, a fake OpenAI API, planted credentials, encrypted evidence.
    </td>
    <td valign="top" width="50%">
      <a href="https://github.com/Coff0xc/cofflab"><strong>cofflab</strong></a>
      <br>
      <samp>public PoCs</samp>
      <br>
      Indexed at <a href="https://coff0xc.github.io/cofflab/">coff0xc.github.io/cofflab</a>. Outside KEV and confirmed in-the-wild use, an entry needs a public PoC and CVSS 8.5.
    </td>
  </tr>
  <tr>
    <td valign="top" width="50%">
      <a href="https://github.com/Coff0xc/coffee-skill"><strong>coffee-skill</strong></a>
      <br>
      <samp>source-available</samp>
      <br>
      Eighteen AgentSkills workflows. Not open source. Commercial use needs written permission.
    </td>
    <td valign="top" width="50%">
      <a href="https://github.com/Coff0xc/CTF-MCP"><strong>CTF-MCP</strong></a>
      <br>
      <samp>126 tools</samp>
      <br>
      CTF tooling over MCP: crypto, web, pwn. Fourteen of the critical ones are gated.
    </td>
  </tr>
</table>

## CVE

| ID | CVSS 3.1 | CVSS 4.0 |
| --- | ---: | ---: |
| [CVE-2026-151915](https://www.cve.org/CVERecord?id=CVE-2026-151915) | 9.8 Critical | 9.3 Critical |
| [CVE-2026-145661](https://www.cve.org/CVERecord?id=CVE-2026-145661) | 8.8 High | 8.7 High |
| [CVE-2026-151916](https://www.cve.org/CVERecord?id=CVE-2026-151916) | 6.5 Medium | 7.1 High |
| [CVE-2026-145662](https://www.cve.org/CVERecord?id=CVE-2026-145662) | 5.4 Medium | 5.3 Medium |
| [CVE-2026-145660](https://www.cve.org/CVERecord?id=CVE-2026-145660) | 5.3 Medium | 6.9 Medium |
| [CVE-2026-151914](https://www.cve.org/CVERecord?id=CVE-2026-151914) | 5.3 Medium | 6.9 Medium |
| [CVE-2026-151928](https://www.cve.org/CVERecord?id=CVE-2026-151928) | 4.8 Medium | 6.3 Medium |
| [CVE-2026-151929](https://www.cve.org/CVERecord?id=CVE-2026-151929) | 4.8 Medium | 6.3 Medium |
