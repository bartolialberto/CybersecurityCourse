# MITRE ATT&CK

## Attack motivations

- [European Repository of Cyber Incidents (EuRepoC)](https://eurepoc.eu/) _Daily_ updated database of cyber incidents worldwide.

## MITRE ATT&CK

- [MITRE ATT&CK Enterprise Matrix](https://attack.mitre.org/matrices/enterprise/). Official database with several interesting [resources](https://attack.mitre.org/resources/attack-data-and-tools/).

### Statistics

- [CISA Risk and Vulnerability Assessments](https://www.cisa.gov/resources-tools/resources/risk-and-vulnerability-assessments) CISA analyzes and maps, to the MITRE ATT&CK framework, the findings from the Risk and Vulnerability Assessments (RVA) we conduct _each year_. 
Infographics break out the most successful techniques for each tactic and includes the success rate percentage for each tactic and technique. 
- [2022 Year in Review - DFIR Report](https://thedfirreport.com/2023/03/06/2022-year-in-review/) Intrusion statistics aligned to the MITRE ATT&CK framework.

## A few words on other target categories

### ICS - Industrial Control Systems

-  [MITRE ATT&CK Matrix for ICS](https://attack.mitre.org/matrices/ics/)
- [What is OT malware? - NCSC](https://www.ncsc.gov.uk/blog-post/what-is-ot-malware) 
- [Guide to Operational Technology (OT) Security - NIST](https://csrc.nist.gov/News/2022/guide-to-operational-technology-ot-security)

### ICS - Case studies

- [Deep Dive Into PIPEDREAM’s OPC UA Module, MOUSEHOLE](https://www.dragos.com/blog/pipedream-mousehole-opcua-module/) Very interesting because it describes the role of the Open Platform Communications Unified Architecture (OPC UA). Simply put, OPC UA is an industrial and Internet of things (IoT) communication standard and can directly impact how critical systems function.  
- [INCONTROLLER: New State-Sponsored Cyber Attack Tools Target Multiple Industrial Control Systems](https://www.mandiant.com/resources/blog/incontroller-state-sponsored-ics-tool)
- [TRITON Actor TTP Profile, Custom Attack Tools, Detections, and ATT&CK Mapping](https://www.mandiant.com/resources/blog/triton-actor-ttp-profile-custom-attack-tools-detections)
- [APT Cyber Tools Targeting ICS/SCADA Devices (Alert AA22-103A)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa22-103a) Cybersecurity and Infrastructure Security Agency (CISA) Advisory.
- [APT37 hackers use new malware to breach air-gapped networks](https://www.bleepingcomputer.com/news/security/apt37-hackers-use-new-malware-to-breach-air-gapped-networks/) North Korean hackers are deploying newly uncovered tools to move data between internet-connected and _air-gapped_ systems, spread via removable drives.

## Understanding MITRE ATT&CK

- [ATT&CK Navigator](https://mitre-attack.github.io/attack-navigator/) Web-based tool for annotating and exploring ATT&CK matrices. It can be used to visualize defensive coverage, red/blue team planning, the frequency of detected techniques, and more. Linked to the official database (but search results for Threat Groups, Software etc are not perfectly aligned with those on the official site). [Video tutorial](https://www.youtube.com/watch?v=e_mHhCNf8o0&t=1111s). See also [my lab notes](../Labs/MITRE_ATTACK_Navigator.md).

### Automated mappings to MITRE ATT&CK

I have been experimenting with Gemini for extracting automatically MITRE ATT&CK techniques from an incident report. I am not yet able to share this tool publicly but I can share the spreadsheet where I place some outputs. It may be interesting.

- [Mapping of incidents](https://docs.google.com/spreadsheets/d/138V3bykn7yQkMEJ0XZPA9AUKFBkvtsd1k-9bS2T8TvE/edit?usp=sharing) Spreadsheet (it contains the prompt I use).
- [Automatic extraction of attack techniques from cybersecurity reports](https://bartoli-alberto.blogspot.com/2026/03/automatic-extraction-of-attack.html) My blog post summarizing the idea.

### Alerts examples

Most alerts of important threats reference the MITRE ATT&CK tactics and techniques.

- [Cuba Ransomware](https://www.cisa.gov/news-events/cybersecurity-advisories/aa22-335a) (see Table 6). The FBI and the Cybersecurity and Infrastructure Security Agency (CISA) are releasing this joint CSA to disseminate known Cuba ransomware IOCs and TTPs associated with Cuba ransomware actors
- [Understanding Ransomware Threat Actors: LockBit](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-165a) In 2022, LockBit was the most deployed ransomware variant across the world and continues to be prolific in 2023. Due to the large number of unconnected affiliates in the operation, LockBit ransomware attacks vary significantly in observed tactics, techniques, and procedures (TTPs).

### Tools based on MITRE ATT&CK

Many tools and projects build on the MITRE ATT&CK framework. Just a few examples.

- [DeTT&CT](https://github.com/rabobank-cdc/DeTTECT) aims to assist blue teams in using ATT&CK to score and compare *data log* source quality, visibility *coverage*, detection *coverage* and threat actor behaviours.
- [An excel-centric approach for managing the MITRE ATT&CK tactics and techniques](https://github.com/RealityNet/attack-coverage) A simple and portable way to get a sort of awareness about which attackers' tactics/techniques a customer is able to detect and, more important, what is missing.
- [Emulation libraries](https://github.com/center-for-threat-informed-defense/adversary_emulation_library). Library of adversary emulation plans to allow organizations to evaluate their defensive capabilities against the real-world threats they face.
