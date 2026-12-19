# Initial Access

- [Initial Access The Art of Getting In](https://0xdbgman.github.io/posts/initial-access-the-art-of-getting-in/)
The complete red team guide to Initial Access: Payload Development (DLL Sideloading, Shellcode Loaders, Syscalls), HTML Smuggling, Phishing (QR Code Quishing, Teams Phishing), AitM/MFA Bypass (Evilginx, Device Code Phishing), Password Spraying, Exploiting Public-Facing Applications, Vishing, Physical Access (Rubber Ducky, Bash Bunny), Supply Chain attacks with real-world APT case studies.

The MITRE ATT&CK website contains a number of real cases where each technique has been used.
The examples listed here are just a bunch of further examples, particularly interesting because they illustrate all the intrusion steps that followed Initial Access.

## Initial Access: Phishing

Just two resources (I am not even trying to provide a link to relevant incidents; I would not know where to start):

- [Internet Crime Complaint Center (IC3) - FBI](https://www.ic3.gov/Media/PDF/AnnualReport/2022_IC3Report.pdf) Have a look at the annual reports: which is the most prevalent crime type by victim count?
- ["phishing" search on Computers and Security](https://www.sciencedirect.com/search?qs=phishing&pub=Computers%20%26%20Security&cid=271887) This is a prestigious scientific journal. The list of papers published in the last year suffices to realize that there is still a lot of ongoing research on this seemingly irrelevant topic. Full text available only from internal UniTS network.

### Case studies

- [Phishing](https://attack.mitre.org/techniques/T1566/):

    - [Malware attack and counterattack](https://www.antoineschmitt.com/malware-attack-and-counterattack/) "_I have 45 years experience in programming, I use debuggers all the time, I know all sorts of langages including assembly langage, I know how all this works at the lowest level._" Yet he fell prey of a phishing attack. **Really worth reading.** It includes a detailed and easy to read analysis of the malware (which used the [MacOS Command and Scripting Interpreter](https://attack.mitre.org/techniques/T1059/002/) for Execution).
    - [Connecting a successful phishing attempt to Scattered Spider through Validin pivoting](https://www.validin.com/blog/pulling_threads_on_phishing_campaign/?ref=troyhunt.com) Even security-conscious individuals can fall victim to well-crafted social engineering attacks, especially when tired or distracted. On March 25, 2025, a sophisticated phishing attack targeted Troy Hunt, a highly regarded security researcher and the creator of [Have I Been Pwned?](https://haveibeenpwned.com/), a free data breach search and notification service, resulting in the compromise of his Mailchimp account. 
    - [Text-to-Malware: How Cybercriminals Weaponize Fake AI-Themed Websites](https://cloud.google.com/blog/topics/threat-intelligence/cybercriminals-weaponize-fake-ai-websites) You think you have downloaded an AI-generated video while you have downloaded an exe ("_The resulting file name, `Lumalabs_1926326251082123689-626.mp4⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀.exe`, aims to make the binary less suspicious by pushing the `.exe` extension out of the user view._"). This is a [Phishing: Spearphishing via Service](https://attack.mitre.org/techniques/T1566/003/).
    - A "[pretty well executed phishing](https://abyssdomain.expert/@filippo/114868224898553428)": it disguises a `curl` and `bash` execution as an "I am not a bot" verification (click and fix). 
    - [The Curious Case of an Egg-Cellent Resume](https://thedfirreport.com/2024/12/02/the-curious-case-of-an-egg-cellent-resume/) Spearphishing via Service (job application). Zipped attachment contains a `file.lnk` that when clicked executes a shell script. An excellent and easy to read report detailing all the steps of an attack (like all reports by DIFR).
    - [Phishing emails and Docusign electronic signature](https://www.kaspersky.co.uk/blog/docusign-phishing-emails/28302/) Phishers have adopted another trick: they send emails pretending to be from Docusign with a fake link to a document that the recipient must sign.
    - [March 2025 Internal Sophos Phishing Attempt](https://www.sophos.com/en-us/trust/root-cause-analyses/inc-2025-003) A senior Sophos employee (Sophos is one of the leading companies in Cybersecurity defense) received a phishing email containing a fraudulent DocuSign link. The employee clicked the link in the email, and was taken to a fake Office 365 login page, where they entered their credentials. They then received a multi-factor authentication (MFA) challenge – triggered by our legitimate MFA process – and approved it.

### Phishing tools and services

- [Evilginx](https://github.com/kgretzky/evilginx2) is a man-in-the-middle attack framework used for phishing login credentials along with session cookies, which in turn allows to bypass 2-factor authentication protection (_evil proxy_).
- [Uncloaking VoidProxy: a Novel and Evasive Phishing-as-a-Service Framework](https://sec.okta.com/articles/uncloakingvoidproxy/)
- [Microsoft seizes 338 websites to disrupt rapidly growing ‘RaccoonO365’ phishing service](https://blogs.microsoft.com/on-the-issues/2025/09/16/microsoft-seizes-338-websites-to-disrupt-rapidly-growing-raccoono365-phishing-service/)
- [DNS Uncovers Infrastructure Used in SSO Attacks](https://www.infoblox.com/blog/threat-intelligence/dns-uncovers-infrastructure-used-in-sso-attacks/) Phishing campaign based on Evilginx targeted at university students.
- [Tycoon2FA Phishing-as-a-Service Platform Persists Following Takedown](https://www.crowdstrike.com/en-us/blog/tycoon2fa-phishing-as-a-service-platform-persists-following-takedown/) (March 2026).

### Secure email (SPF, DKIM, DMARC)

These are very interesting topics but not part of this course.

- [Tackling Email Spoofing and Phishing](https://blog.cloudflare.com/tackling-email-spoofing/) High-level description, by Cloudflare.
- [Trustworthy Email](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-177r1.pdf) Technical guide by NIST. In-depth explanation.

## Initial Access: Exploit Service

- [Exploit Public-Facing Application](https://attack.mitre.org/versions/v13/techniques/T1190/):

    - [Threat Actors Exploiting Citrix CVE-2023-3519 to Implant Webshells](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-201a)
    - [Dutch Department of Justice offline after Citrix vulnerability](https://www.techzine.eu/news/security/133163/dutch-department-of-justice-offline-after-citrix-vulnerability/) The Department of Justice shut down all internet connections on Friday morning after a serious security threat. Analysis showed that hackers had probably exploited a vulnerability in Citrix NetScaler, also known as Citrix Bleed 2.
    - [Nearly 50,000 Cisco firewalls vulnerable to actively exploited flaws](https://www.bleepingcomputer.com/news/security/nearly-50-000-cisco-firewalls-vulnerable-to-actively-exploited-flaws/) (September 2025).

## Initial Access: Supply Chain and Trust

### Trusted Relationship - Case studies

Also look at the "Procedure examples" in the [MITRE ATT&CK technique](https://attack.mitre.org/techniques/T1199/).

- [Microsoft lost its keys, and the government got hacked](https://techcrunch.com/2023/07/17/microsoft-lost-keys-government-hacked/)
- [Microsoft reveals how hackers stole its email signing key… kind of](https://techcrunch.com/2023/09/08/microsoft-hacker-china-government-storm-0558/)
- [ConnectWise says nation-state attack targeted multiple ScreenConnect customers](https://therecord.media/connectwise-nation-state-attack-targeted-some-customers)
- [DragonForce ransomware abuses SimpleHelp in MSP supply chain attack](https://www.bleepingcomputer.com/news/security/dragonforce-ransomware-abuses-simplehelp-in-msp-supply-chain-attack/) (the title mentions supply chain but this is actually a trusted relationship).

### Supply Chain Compromise - Case studies

Also look at the References in the [MITRE ATT&CK technique](https://attack.mitre.org/techniques/T1195/) (and their sub-techniques).

#### SolarWinds

A major incident with national security implications.

- [CISA Emergency Directive: Mitigate SolarWinds Orion Code Compromise](https://www.cisa.gov/news-events/directives/ed-21-01-mitigate-solarwinds-orion-code-compromise)
- [Advanced Persistent Threat Compromise of Government Agencies, Critical Infrastructure, and Private Sector Organizations](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a) Attack description mapped on MITRE ATT&CK.
- Look at the "SolarWinds" section in the [Major Incidents - Resources](../Economics%20and%20Defense/Major%20Incidents%20-%20Resources.md) page of this website.

#### Linux xz compression library

Over a period of over two years, an attacker worked as a diligent, effective contributor to the xz compression library, eventually being granted commit access and maintainership. Using that access, they installed a very subtle, carefully hidden backdoor into liblzma, a part of xz that also happens to be a dependency of OpenSSH sshd on Debian, Ubuntu, Fedora, and other systemd-based Linux systems. That backdoor gives the attacker the ability to run an arbitrary command on the target system without logging in: unauthenticated, targeted remote code execution.

This attack was publicly disclosed on March 29, 2024 and it marks a watershed moment in open source supply chain security.

Because the backdoor was discovered before the malicious versions of xz Utils were added to production versions of Linux, “it's not really affecting anyone...BUT that's only because it was discovered early due to bad actor sloppiness. Had it not been discovered, it would have been catastrophic to the world.”

- [Backdoor found in widely used Linux utility targets encrypted SSH connections](https://arstechnica.com/security/2024/03/backdoor-found-in-widely-used-linux-utility-breaks-encrypted-ssh-connections/) 
- [Timeline of the xz open source attack](https://research.swtch.com/xz-timeline) This post is a detailed timeline of the social engineering aspect of the attack, which appears to date back to late 2021.
- [Techies vs spies: the xz backdoor debate](https://lcamtuf.substack.com/p/technologist-vs-spy-the-xz-backdoor) An interesting non-technical analysis and perspective.

#### Interesting examples

- Accounting [Ukraine cyber-attack: Software firm MeDoc's servers seized](https://www.bbc.com/news/technology-40497026) "some of the initial infections were indeed spread via a malicious update to MeDoc.
It is Ukraine's most popular accounting software.
The cyber-attack - a variant of an earlier virus called Petya - hit businesses around the world including the shipping firm Maersk"
- System utility [CCleaner Attack Timeline—Here's How Hackers Infected 2.3 Million PCs](https://thehackernews.com/2018/04/ccleaner-malware-attack.html) Hackers compromised the company's servers for more than a month and replaced the original version of the software with the malicious one.
The malware attack infected over 2.3 million users who downloaded or updated their CCleaner app between August and September last year from the official website.
- Digital signature, government certification authority
 [Operation SignSight: Supply-chain attack against a certification authority in Southeast Asia](https://www.welivesecurity.com/2020/12/17/operation-signsight-supply-chain-attack-southeast-asia/) The attackers modified two of the software installers available for download on the website of the Vietnam Government Certification Authority  and added a backdoor.
- Browsers infected by government websites, infected by a website plugin [Government websites hit by cryptocurrency mining malware](https://www.theguardian.com/technology/2018/feb/11/government-websites-hit-by-cryptocurrency-mining-malware) Thousands of sites, including NHS services and the ICO,  have been infected by malware that forces visitors’ computers to mine cryptocurrency while using the site.
The cryptojacking script was inserted into website codes through BrowseAloud, a popular plugin that helps blind and partially-sighted people access the web.

#### Browser extensions

- [500 Chrome Extensions Caught Stealing Private Data of 1.7 Million Users](https://thehackernews.com/2020/02/chrome-extension-malware.html)
- [108 malicious Chrome extensions caught stealing Google and Telegram data from 20,000 users](https://www.bitdefender.com/en-us/blog/hotforsecurity/malicious-chrome-extensions-steal-google-telegram-data)

#### Software development

You develop software and you could unwillingly distribute malicious software to your customers:

- [Supply chain attack hits 26 open source projects on GitHub](https://www.techtarget.com/searchsecurity/news/252483808/Supply-chain-attack-hits-26-open-source-projects-on-GitHub)
- [Malicious npm packages caught installing remote access trojans](https://www.zdnet.com/article/malicious-npm-packages-caught-installing-remote-access-trojans/)
JavaScript and Node.js developers who installed the jdb.js and db-json.js packages were infected with the njRAT malware.
- [Hacker group inserted malware in NoxPlayer Android emulator](https://www.zdnet.com/article/hacker-group-inserted-malware-in-noxplayer-android-emulator/) A mysterious hacking group has compromised the server infrastructure of a popular Android emulator and has delivered malware to a handful of victims across Asia in a highly-targeted supply chain attack.
- [The Story Behind Deloitte 2025 Breach](https://nhimg.org/the-story-behind-deloitte-2025-breach) Not really a supply chain attack, but it might have been. On May 30, 2025, a threat actor using the alias “303” claimed responsibility for a significant cyberattack on Deloitte, one of the world’s leading consulting firms. The attacker alleged that they had accessed and exfiltrated sensitive internal data, including GitHub credentials and proprietary source code from Deloitte’s U.S. consulting division.
- [Hackers hijack npm packages with 2 billion weekly downloads in supply chain attack](https://www.bleepingcomputer.com/news/security/hackers-hijack-npm-packages-with-2-billion-weekly-downloads-in-supply-chain-attack/) Attackers injected malware into NPM packages with over 2.6 billion weekly downloads after compromising a maintainer's account in a phishing attack (September 2025).
- [The GhostAction Campaign: 3,325 Secrets Stolen Through Compromised GitHub Workflows](https://blog.gitguardian.com/ghostaction-campaign-3-325-secrets-stolen/) Supply chain attack affecting 327 GitHub users across 817 repositories. Attackers injected malicious workflows that exfiltrated 3,325 secrets, including PyPI, npm, and DockerHub tokens via HTTP POST requests to a remote endpoint (September 2025).
- [Supply Chain Security Alert: Popular Nx Build System Package Compromised with Data-Stealing Malware](https://www.stepsecurity.io/blog/supply-chain-security-alert-popular-nx-build-system-package-compromised-with-data-stealing-malware) (August 2025).

...or you could suffer stealing of YOUR information

- [Ethereum Developer Falls Victim to Malicious AI Extension](https://forklog.com/en/ethereum-developer-falls-victim-to-malicious-ai-extension/)
One of Ethereum’s key developers, Zak Cole, has fallen prey to a cryptocurrency drainer. The perpetrators stole the private key to his hot wallet.

#### Firmware and routers

- [Check Point Research reveals a malicious firmware implant for TP-Link routers, linked to Chinese APT group (2023)](https://blog.checkpoint.com/security/check-point-research-reveals-a-malicious-firmware-implant-for-tp-link-routers-linked-to-chinese-apt-group/?ref=broadbandbreakfast.com)
- [Hackers Hijacked ASUS Software Updates to Install Backdoors on Thousands of Computers](https://www.vice.com/en/article/pan9wn/hackers-hijacked-asus-software-updates-to-install-backdoors-on-thousands-of-computers)
ASUS is believed to have pushed the malware to hundreds of thousands of customers through its trusted automatic software update tool after attackers compromised the company’s server and used it to push the malware to machines.
-  [How the NSA tampers with US-made internet routers](https://www.theguardian.com/books/2014/may/12/glenn-greenwald-nsa-tampers-us-internet-routers-snowden)
The NSA has been covertly implanting interception tools in US servers heading overseas – even though the US government has warned against using Chinese technology for the same reason.

#### National Security

- [Don’t use Huawei phones, say heads of FBI, CIA, and NSA](https://www.theverge.com/2018/2/14/17011246/huawei-phones-safe-us-intelligence-chief-fears)
- [Kaspersky bans and allegations of Russian government ties](https://en.wikipedia.org/wiki/Kaspersky_bans_and_allegations_of_Russian_government_ties) (Wikipedia).
- [Commission strengthens cybersecurity and suspends the use of TikTok on its corporate devices](https://ec.europa.eu/commission/presscorner/detail/en/ip_23_1161)

#### Antivirus (!)

- [Critical eScan Supply Chain Compromise](https://www.morphisec.com/blog/critical-escan-threat-bulletin/) Active supply chain compromise affecting MicroWorld Technologies’ eScan antivirus product. Malicious updates were distributed through eScan’s legitimate update infrastructure, resulting in the deployment of multi-stage malware to enterprise and consumer endpoints globally. This document provides IoCs.

#### Security scanner (!)

- [Trivy vulnerability scanner breach pushed infostealer via GitHub Actions](https://www.bleepingcomputer.com/news/security/trivy-vulnerability-scanner-breach-pushed-infostealer-via-github-actions/) Threat actors compromised  [Trivy](https://trivy.dev/)'s GitHub build process, swapping the entrypoint.sh in GitHub Actions with a malicious version and publishing trojanized binaries in the Trivy v0.69.4 release, both of which acted as infostealers.

### Supply Chain Compromise - Defense best practices

- [Supply chain security guidance (NCSC, UK)](https://www.ncsc.gov.uk/collection/supply-chain-security) Proposing a series of 12 principles, designed to help you establish effective control and oversight of your supply chain.
- [Information and Communications Technology Supply Chain Risk Management](https://www.cisa.gov/information-and-communications-technology-supply-chain-risk-management) (CISA)

### Supply Chain Compromise - Analyses

- [Israel’s Pager Attacks and Supply Chain Vulnerabilities](https://www.schneier.com/blog/archives/2024/09/israels-pager-attacks.html) Bruce Schneier.
- Who are the maintainers of public software? Who are we trusting?  [Russia-based Yandex employee oversees open-source software approved for DOD use](https://www.nextgov.com/cybersecurity/2025/08/report-russia-based-yandex-employee-oversees-open-source-software-approved-dod-use/407703/) and 

## Initial Access: Valid Accounts

- [Valid Accounts](https://attack.mitre.org/versions/v14/techniques/T1078/):

    - [Threat Actor Leverages Compromised Account of Former Employee to Access State Government Organization](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-046a)
    - [The silent heist: cybercriminals use information stealer malware to compromise corporate networks](https://www.cyber.gov.au/about-us/view-all-content/alerts-and-advisories/silent-heist-cybercriminals-use-information-stealer-malware-compromise-corporate-networks) Infostealer malware. Nice publication by the Australian Cybersecurity Centre.
