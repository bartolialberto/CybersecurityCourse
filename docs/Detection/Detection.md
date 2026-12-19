# Detection

## Detection Fundamentals

### AV / EDR (Antivirus / Endpoint Detection and Response)

- [AntiViruses under the microscope: A hands-on perspective](https://www.sciencedirect.com/science/article/pii/S0167404821003242) _Computers & Security, January 2022_. Everything you wanted to know about antiviruses. An excellent analysis of commercial antiviruses (68 pages: quite complex). Available only from UniTS internal network.
- [All You Always Wanted To Know About AntiViruses](https://www.youtube.com/watch?v=fnexx1Ek168&list=PLmv8T5-GONwTibHQJImf1kCiQ5XGNFg-l) A 35-minutes video by one of the authors of the above paper ([slides](https://conference.hitb.org/hitbsecconf2023ams/materials/D1%20COMMSEC%20-%20All%20You%20Always%20Wanted%20to%20Know%20About%20Antiviruses%20-%20Marcus%20Botacin.pdf)). Very useful and interesting.

## IoC: Indicators of Compromise

- [Indicators of Compromise (IoCs) and Their Role in Attack Defence (RFC 9424)](https://datatracker.ietf.org/doc/html/rfc9424) An excellent description of what IoCs are and how they can be used.
- [Importing External Custom Intelligence Feeds in SmartConsole](https://sc1.checkpoint.com/documents/R81/WebAdminGuides/EN/CP_R81_ThreatPrevention_AdminGuide/Topics-TPG/Importing-External-Custom-Intelligence-Feeds-in-SmartConsole.htm) Example of how to insert automatically IoC URLs in a certain firewall.
- [Indicatori di compromissione per la protezione della Pubblica Amministrazione](https://cert-agid.gov.it/scarica-il-modulo-accreditamento-feed-ioc/) Italian agencies can subscribe to a free service for receiving automatically a flow of IoC from the Italian Computer Emergency Response Team (CERT) of Agenzia per l'Italia Digitale (AGID). This page contains links to several firewall guides like the one in the previous item.
- [Cybersecurity Alerts & Advisories (CISA)](https://www.cisa.gov/news-events/cybersecurity-advisories?f%5B0%5D=advisory_type%3A65) Those of type "Analysis Report" contain IoC associated with specific malware or attack campaigns, as well as YARA rules.

### IoC Examples

Most reports about malware campaigns today include IoCs for the campaign (e.g., many of the references in [Malware_Case_Studies](../Malware/Malware_Case_Studies.md)). These two reports are relatively easy to read and have IoCs at the end:

- [Understanding RedLine Stealer: The Trojan Targeting Your Data](https://malwr-analysis.com/2024/08/22/understanding-redline-stealer-the-trojan-targeting-your-data/) 
- [Medusa Ransomware Turning Your Files into Stone](https://unit42.paloaltonetworks.com/medusa-ransomware-escalation-new-leak-site/)

## IoC Distribution

- [YARA documentation](https://yara.readthedocs.io/en/stable/)
- [Awesome YARA](https://github.com/InQuest/awesome-yara) A curated list of awesome YARA rules, tools, and resources.
- Example of YARA rules can also be found in the Cybersecurity Alerts and Advisories (CISA) mentioned in a section above.

### Detection rules: Examples

- [How to detect CVE-2026-21509 exploits](https://decalage.info/CVE-2026-21509/)
- [Hunting MongoBleed (CVE-2025-14847)](https://blog.ecapuano.com/p/hunting-mongobleed-cve-2025-14847) Detecting Exploitation with Velociraptor

## Threat Intelligence

- [STIX and TAXII](https://oasis-open.github.io/cti-documentation/) Sharing threat intelligence
- [A conversation with ChatGPT](https://chat.openai.com/share/0dc3171d-c0fe-4007-a999-256b46d2b7a7) that may be useful as a broad overview.

### Public repositories and feeds

- [MalwareBazaar](https://bazaar.abuse.ch/) sharing malware samples with the infosec community, AV vendors and threat intelligence providers.
- [Alienvault](https://otx.alienvault.com/) The World’s First Truly Open Threat Intelligence Community (IoC, Malware families and other).
- [Greynoise](https://www.greynoise.io/) We collect, analyze, and label data on IPs that scan the internet and saturate security tools with noise. This unique perspective helps analysts spend less time on irrelevant or harmless activity, and more time on targeted and emerging threats.
- [VirusTotal Intelligence](https://docs.virustotal.com/docs/virustotal-intelligence-introduction) VirusTotal Intelligence allows you to search through our dataset in order to identify files that match certain criteria (hash, antivirus detections, metadata, submission file names, file format structural properties, file size, etc.). We could say that it is pretty much like the "Google" of malware.
- [The ShadowServer Foundation](https://www.shadowserver.org/statistics/)

    - You can use the _Dashboard_ to explore up to two years of aggregated country level data about many different types of cyber threat intelligence, including some data sets from Shadowserver’s unique vantage points. You can then visualize the data in various ways, which can be easily shared as URLs.
    - Our _reports_ will provide you a free daily potential attack surface report relevant to your organization’s network or constituency, as well as potential malware or other malicious activity seen originating from your network/constituency.

The following are interesting sources of attack campaigns in the form of technical reports and blog posts.

- [Mandiant (Google)](https://cloud.google.com/blog/topics/threat-intelligence)
- [Microsoft Threat Intelligence](https://www.microsoft.com/en-us/security/blog/topic/threat-intelligence/)
- [The DFIR Report](https://thedfirreport.com/)
- [Talos (CISCO)](https://blog.talosintelligence.com/)

### Analyses of Effectiveness

Scientific papers that assess usage and effectiveness of threat intelligence services (with video of the conference presentations):

- [Reading the Tea leaves: A Comparative Analysis of Threat Intelligence](https://www.usenix.org/conference/usenixsecurity19/presentation/li) 
- [A different cup of TI? The added value of commercial threat intelligence](https://www.usenix.org/conference/usenixsecurity20/presentation/bouwman) USENIX Security 2020

## Malware Detection: Static vs Dynamic

- [A conversation with ChatGPT](https://chat.openai.com/share/77919763-f798-41c8-80aa-f9fdd7fdac3e) that provides a general overview of two behavioral detections: _reflective DLL injection_ and _process hollowing_.

### Malware analysis platforms

- [Triage](https://tria.ge/) Analyze malware samples free. A state-of-the–art malware analysis sandbox, with all the features you need. [This](https://tria.ge/240122-wm8t9sbgfq) is an example analysis of cryptominer for Linux (see [Automated Malware Analysis](../Labs/Automated%20Malware%20Analysis.md) for an introduction to the Triage platform).
- [Any.run](https://any.run/) Interactive malware analysis.
- [Virustotal](https://www.virustotal.com/gui/home/upload) Analyse suspicious files, domains, IPs and URLs.
- [MobSF](https://mobsf.live/) Specialized for mobile apps. Still in beta ([Github repo](https://github.com/MobSF/Mobile-Security-Framework-MobSF)). 
- [A Beginner’s Guide to Tracking Malware Infrastructure](https://censys.com/a-beginners-guide-to-tracking-malware-infrastructure/) A blog post describing how to use Censys for that purpose ([Censys](https://censys.com/) is not a malware analysis platform; it is an "[exposure search engine](https://search.censys.io/)" similar to [Shodan](https://www.shodan.io/); this blog post illustrates very basic Censys queries that can be useful for tracking malware infrastructure; I think similar techniques can be applied to Shodan as well). 
- [Malpulse](https://www.malpulse.com/) A simple platform that keeps track of IP addresses associated with C&C infrastructures.
