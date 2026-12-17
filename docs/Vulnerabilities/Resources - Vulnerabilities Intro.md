# Vulnerabilities Introduction - Resources 

## Vulnerabilities: Introduction

### Statistics and Analyses

- [2023 CVE Data Review](https://jerrygamblin.com/2024/01/03/2023-cve-data-review/) Statistics since year 2000.
- [The Evolving CVE Landscape](https://www.f5.com/labs/articles/threat-intelligence/the-evolving-cve-landscape) We examine the universe of vulnerabilities (defined by the CVE) and how it’s changed in the last 20 years.

## Exploit and Injection

### Exploits

- [ExploitDB](https://www.exploit-db.com/) A list of public exploits, free to download.
- [CVExploits Search](https://cvexploits.io/)
Your comprehensive database for CVE exploits from across the internet.
- [Comprehensive list of all Metasploit Windows exploits](https://www.infosecmatter.com/list-of-metasploit-windows-exploits-detailed-spreadsheet/) that are currently available in the open source version (>1300 exploits). Issued in 2021.
- [Rhino CVE Proof-of-Concept Exploits](https://github.com/RhinoSecurityLabs/CVEs)
A collection of proof-of-concept exploit scripts written by the team at Rhino Security Labs for various CVEs. It may be useful for understanding many different kinds of vulnerabilities.
- [CVE-2017-0199 Practical exploitation ! (PoC)](http://rewtin.blogspot.com/2017/04/cve-2017-0199-practical-exploitation-poc.html) File Word that downloads a malware upon opening (shown in the slides).

### Notable Worms (Injection)

Malware that propagates automatically over a network by exploiting vulnerabilities with: _Impact_: Command Execution; _Injection_: Remote, No user interaction

- [2017 WannaCry](https://en.wikipedia.org/wiki/WannaCry_ransomware_attack)
- [2016-2018 Petya / NotPetya](https://en.wikipedia.org/wiki/Petya_(malware_family))
- [2001 CodeRed](https://en.wikipedia.org/wiki/Code_Red_(computer_worm))
- [2001 Nimda](https://en.wikipedia.org/wiki/Nimda)

## CVE: Common Vulnerabilities and Exposures

- [Common Weakness Enumeration (CWE)](https://cwe.mitre.org/) is a community-developed list of software and hardware weakness types.

### Catalogs

- [NIST NVD National Vulnerability Database](https://nvd.nist.gov/vuln/search), "the" reference for CVE.
- [CVEdetails](https://www.cvedetails.com/) Indexed and browsable in many different ways (by vendor, product and alike).
- [CISA - Industrial Control Systems / Medical Systems](https://www.cisa.gov/news-events/cybersecurity-advisories) Filter the advisories in this page.

## Common Vulnerability Scoring System (CVSS)

- [Common Vulnerability Scoring System (CVSS)](https://www.first.org/cvss/) All versions, including description, calculator and faqs. I suggest to have a look at [v2 FAQ](https://www.first.org/cvss/v2/faq): an old version but a very useful reading.
- CVSS Explained: [Prioritizing patching: A deep dive into frameworks and tools – Part 1: CVSS](https://news.sophos.com/en-us/2024/12/27/prioritizing-patching-a-deep-dive-into-frameworks-and-tools-part-1-cvss/).

## Understanding CVE

- [Backlogs at National Vulnerability Database prompt action from NIST and CISA](https://www.csoonline.com/article/2106228/backlogs-at-national-vulnerability-database-prompt-action-from-nist-and-cisa.html)_"Backlogs at the US National Vulnerability Database (NVD) have reached crisis proportions...more than 100 vulnerabilities per day in 2024...The number of CVEs is growing at an astounding rate, while the resources available to analyze those CVEs are not...There were more than 4,000 critical severity vulnerabilities reported in 2022, up more than 59% over the previous year...The number of reported CVEs is growing because of both the increasing rate of software development and increasing pressure to publicly report security vulnerabilities...The number of software developers worldwide grew by 45% in the last two years, from 26.8 million to 38.9 million. That’s 12 million more people creating and reporting software security vulnerabilities in just two years.”_
- [NIST Updates NVD Operations to Address Record CVE Growth](https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth) _"CVE submissions increased 263% between 2020 and 2025...We enriched nearly 42,000 CVEs in 2025 — 45% more than any prior year. But this increased productivity is not enough to keep up with growing submissions. Therefore, we are instituting a new approach."_ (April 2026).

### KEV

- EPSS, KEV Explained: [Prioritizing patching: A deep dive into frameworks and tools – Part 2: Alternative frameworks](https://news.sophos.com/en-us/2024/12/30/prioritizing-patching-a-deep-dive-into-frameworks-and-tools-part-2-alternative-frameworks/).
