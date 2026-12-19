# Topics

## MITRE ATT&CK

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Attacks - MITRE Attack</b> <span class="badge">3 sections</span> <span class="badge">85 slides</span></summary>

- CIA triad; adversary motivations: money (by far the most frequent), information stealing, disruption; ransomware and double extortion.
- Attacks are a professional activity (Conti leaks); targets: organizations, individuals, ICS = IT + OT with sensors, actuators, PLC.
- MITRE ATT&CK: tactics (why) and techniques (how) from real attacks; Initial Access via drive-by, public-facing exploits, phishing, valid accounts.
- C&C via DNS tunneling; Discovery with `nmap`; Lateral Movement, Privilege Escalation; Exfiltration with HTran; Impact: ransomware, DoS.
- Defense spread over all phases: mitigation, detection, remediation, backups; ICS: air gap fails in practice; Colonial Pipeline, Maersk.

<p class="material-label">Sections</p>

- [Attack motivations](MITRE%20ATTACK/ATTACK%20-%20MITRE.md#attack-motivations) <span class="slides">22 slides</span>
- [MITRE ATT&CK](MITRE%20ATTACK/ATTACK%20-%20MITRE.md#mitre-attck_1) <span class="slides">44 slides</span>
- [A few words on other target categories](MITRE%20ATTACK/ATTACK%20-%20MITRE.md#a-few-words-on-other-target-categories) <span class="slides">19 slides</span>

<p class="material-label">Resources for this topic</p>

- [Resources](MITRE%20ATTACK/ATTACK%20-%20MITRE.md)

</details>

<details class="topic" name="topics" markdown>
<summary><b>Understanding MITRE Attack</b> <span class="badge">1 section</span> <span class="badge">37 slides</span> <span class="badge">2 forms</span></summary>

- Mapping a campaign onto 14 tactics and their techniques: not automatic nor exact; in practice a textual report plus a list of techniques.
- Entry scenarios: phishing with Excel macros, exploit in attachment, drive-by link, server RCE, valid credentials (ssh, VPN) with no user action.
- One intuitive attack step maps to several techniques in two tactics; ATT&CK says nothing on technique frequency or whether it is essential.
- ATT&CK as a database linking techniques to mitigations, data sources, software (CrackMapExec `cme smb`); Navigator for threat-group gaps.
- Misconceptions: not all tactics present, no fixed order, many-to-many tactics/techniques; a campaign is a set of switched-on cells.

<p class="material-label">Sections</p>

- [Understanding MITRE ATT&CK](MITRE%20ATTACK/ATTACK%20-%20MITRE.md#understanding-mitre-attck) <span class="slides">37 slides</span>

<p class="material-label">Quiz and open questions</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSdrDEoVLKWU6BT7lVi7MSWwOPEOi38PNYPQ4_EuykTPQ6eidg/viewform){ .chip } [Open questions](https://docs.google.com/forms/d/e/1FAIpQLSduUwv-sE0mNKJW4BeqqzfCzaT9epe6L9aZ_vsnbWySlqbjVQ/viewform){ .chip }

</details>

</div>

## Malware

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Infection</b> <span class="badge">6 sections</span> <span class="badge">81 slides</span> <span class="badge">2 forms</span></summary>

- Malware C2 pattern: victim is the TCP client, attacker the server: victims have private IPs and outbound connections raise little suspicion.
- Remote shell over TCP (SSH port 22, WinRM 5986); reverse shell: the target connects back to a listener such as `nc -lnvp 4242`.
- One shell command or one RCE exploit suffices: `nc -e /bin/sh`, Python one-liner, injected shellcode, command injection in a URL.
- Infection chains: small initial payload (`curl URL -o file.exe`) downloads scripts and executables up to a RAT/implant; longer chains hide attackers.
- Botnets (Mirai) and C2 resilience: fixed IP, IP fast-flux, domain flux with DGA, Emotet's many IP/port pairs with TLS; Torpig takeover.

<p class="material-label">Sections</p>

- Malware communication pattern <span class="slides">8 slides</span>
- Preamble: Remote Shell <span class="slides">10 slides</span>
- [Reverse shells](Malware/Execution%20and%20other%20tactics.md#reverse-shells) <span class="slides">21 slides</span>
- [Infection Chains](Malware/Execution%20and%20other%20tactics.md#infection-chains) <span class="slides">11 slides</span>
- [Initial Access and Execution](Malware/Execution%20and%20other%20tactics.md#initial-access-and-execution) <span class="slides">8 slides</span>
- [C&C Infrastructure](Malware/Malware_Case_Studies.md#cc-infrastructure) <span class="slides">23 slides</span>

<p class="material-label">Resources for this topic</p>

- [Resources - Execution and infection](Malware/Execution%20and%20other%20tactics.md)
- [Case studies - Intrusions and malware](Malware/Malware_Case_Studies.md)

<p class="material-label">Quiz and open questions</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSdUHZYp9dzKj0re5X_FauYmxXUQW8son9XHtAV4u6d9nfBgBQ/viewform){ .chip } [Open questions](https://docs.google.com/forms/d/e/1FAIpQLSf6lvgAShzF4T7lA8XMzzGUmRinZQvVtgA_XdpgtskzpCkhUA/viewform){ .chip }

</details>

</div>

## Hacking

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Hacking</b> <span class="badge">6 sections</span> <span class="badge">49 slides</span></summary>

- Never attack systems without their owners' authorization; lab with Kali and Metasploitable3 (Ubuntu, Windows Server 2008) on a VirtualBox NAT network.
- Attacker tools: Kali, Metasploit, meterpreter; living off the land; hacking needs a lot of patience: things fail for mysterious reasons.
- Demo 1: `nmap` enumeration, then EternalBlue (NSA, Shadow Brokers, WannaCry) on SMBv1 via Metasploit: reverse shell as SYSTEM, no credentials.
- Meterpreter runs inside the exploited process with its access rights; `shell` spawns the native shell; steal SAM hashes, clear logs; persistence needed.
- Demos 2-4: online guessing with `hydra` (SSH, MySQL, web forms), Wordpress hashes from MySQL, john the ripper cracking, `pth-winexe` pass-the-hash.

<p class="material-label">Sections</p>

- Hacking: Introduction <span class="slides">2 slides</span>
- Hacking Lab: Metasploitable3 <span class="slides">10 slides</span>
- [Demo 1: Server Exploitation](Hacking/Metasploitable3%20demo.md#demo-1-exploit-injection-eternalblue) <span class="slides">22 slides</span>
- [Demo 2: Password Guessing and Password Stealing](Hacking/Metasploitable3%20demo.md#demo-2-password-guessing-and-stealing) <span class="slides">11 slides</span>
- [Demo 3: Password cracking](Hacking/Metasploitable3%20demo.md#demo-3-password-cracking) <span class="slides">2 slides</span>
- Demo 4: Pass-the-Hash <span class="slides">2 slides</span>

<p class="material-label">Resources for this topic</p>

- [Lab - Setup](Hacking/Hacking%20Lab%20Setup.md)
- [Lab - Tools](Hacking/Hacking%20Lab%20Tools.md)
- [Lab - Metasploitable3 demo](Hacking/Metasploitable3%20demo.md)

</details>

</div>

## Access Control

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Access Control</b> <span class="badge">7 sections</span> <span class="badge">144 slides</span> <span class="badge">2 forms</span></summary>

- Security policy = who can do what, usually implicit; access control enforces it at application, o.s. and hardware level via a reference monitor.
- Process isolation: private virtual memory, MMU translation, CPU Low/High privilege; user code enters the o.s. only via system calls (`INT`/`IRET`).
- Every resource has an owner and an ACL; account and resource groups; privileges; high-privilege accounts (root, SYSTEM) can do every operation.
- Bootstrap, logon and remote shell bind processes to accounts; AuthDB (SAM, `/etc/shadow`); Linux `chmod` vs Windows ACEs with deny and inheritance.
- Account alone is not enough (Dropbox can read Chrome data): principal adds executable, authentication, app-id; network logon; Tomcat, mail server ACLs.

<p class="material-label">Sections</p>

- Security Policy <span class="slides">12 slides</span>
- Access Control: Preliminaries <span class="slides">12 slides</span>
- [Access Control: O.S.](Access%20Control/Resources%20-%20Access%20Control.md#access-control-os) <span class="slides">55 slides</span>
- Understanding Associations Process-Account <span class="slides">14 slides</span>
- [ACL Examples: Linux, Windows](Access%20Control/Resources%20-%20Access%20Control.md#acl-examples-linux-windows) <span class="slides">15 slides</span>
- [Accounts vs Principals](Access%20Control/Resources%20-%20Access%20Control.md#accounts-vs-principals) <span class="slides">16 slides</span>
- Access Control for Network Access <span class="slides">20 slides</span>

<p class="material-label">Resources for this topic</p>

- [Resources](Access%20Control/Resources%20-%20Access%20Control.md)
- [Extra - Saltzer and Schroeder principles](Access%20Control/Saltzer%20and%20Schroeder.md)
- [Extra - Personal notes](Access%20Control/Access%20Control%20-%20Personal%20Notes.md)

<p class="material-label">Quiz and open questions</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSd74aYtTXPr7v6eTST7rb8XQVXHekdXGDpSdhf9WnyLv_atIQ/viewform){ .chip } [Open questions](https://docs.google.com/forms/d/e/1FAIpQLSdu2ZFFkOBiX3dB-q6ZQ93T8VKWZz8dtKeZFJKPhQ8GlEg2ww/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>Access Control - Understanding</b> <span class="badge">4 sections</span> <span class="badge">105 slides</span> <span class="badge">2 forms</span></summary>

- Complete mediation (Saltzer and Schroeder 1974): every access to every object checked, at every level; health record `patient_id` flaw.
- Discretionary vs Mandatory Access Control: global constraints (separation of duties) fit poorly with per-resource ACLs; MAC takes precedence.
- Cybersecurity is mostly about mistakes: actual policy differs from intended, principals abuse rights (Midnight Blizzard, Trieste ransomware).
- Least privilege: servers as root/SYSTEM turn RCE into disaster (ProxyLogon, Conti); hidden attack paths via group rights; think in economic terms.
- Temporary elevation: Linux suid, `sudo`, real vs effective uid; Windows integrity levels, UAC and its bypass; browser password manager and DPAPI.

<p class="material-label">Sections</p>

- [Principle of Complete Mediation](Access%20Control/Resources%20-%20Access%20Control.md#principle-of-complete-mediation) <span class="slides">23 slides</span>
- Understanding Access Control in Cybersecurity <span class="slides">12 slides</span>
- Principle of Least Privilege <span class="slides">24 slides</span>
- [Temporary Privilege Elevation](Access%20Control/Resources%20-%20Access%20Control.md#temporary-privilege-elevation) <span class="slides">46 slides</span>

<p class="material-label">Quiz and open questions</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSem4gc96o2txiNh5J9quh2tjBYXG-DftbKzYTabKNCy5F22VA/viewform){ .chip } [Open questions](https://docs.google.com/forms/d/e/1FAIpQLSc2uD9hdkrrIbk5auPGNb1KLF8epB3G-sYFFewcykC29Ykecw/viewform){ .chip }

</details>

</div>

## Attack Techniques

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Techniques - Basic</b> <span class="badge">5 sections</span> <span class="badge">130 slides</span> <span class="badge">2 forms</span></summary>

- Initial access: stolen credentials, browser and server vulns; report statistics of unknown coverage and bias; never underestimate phishing (Troy Hunt, npm).
- Spearphishing via email, LinkedIn, Teams, click and fix; real, lookalike, spoofed sender domains; Evil Proxy defeats MFA except security keys.
- Public-facing service exploits (Citrix Bleed): whole IPv4 scanned in minutes, exploitation within 24-72 hours; assume compromise, pull the plug.
- Persistence and privilege escalation: setuid `find` (GTFOBins), UAC bypass, PHP web shell, `cron` and `schtasks`, DLL search order hijacking.
- Lateral movement with valid accounts via SSH, RDP, WinRM, `psexec` over SMB; supply chain and trusted relationships: SolarWinds, NX, Microsoft key.

<p class="material-label">Sections</p>

- [Initial Access: Phishing](Attack%20Techniques/Initial%20Access.md#initial-access-phishing) <span class="slides">35 slides</span>
- [Initial Access: Exploit Service](Attack%20Techniques/Initial%20Access.md#initial-access-exploit-service) <span class="slides">26 slides</span>
- [Persistence and Privilege Escalation](Malware/Execution%20and%20other%20tactics.md#persistence-and-privilege-escalation) <span class="slides">34 slides</span>
- Lateral Movement <span class="slides">10 slides</span>
- [Initial Access: Supply Chain and Trust](Attack%20Techniques/Initial%20Access.md#initial-access-supply-chain-and-trust) <span class="slides">25 slides</span>

<p class="material-label">Resources for this topic</p>

- [Resources - Initial access](Attack%20Techniques/Initial%20Access.md)

<p class="material-label">Quiz and open questions</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSc-kX43P3SIe_blQtrTgosr3nGCUVyXW6m0f32_h1ir7mohGw/viewform){ .chip } [Open questions](https://docs.google.com/forms/d/e/1FAIpQLSfpfcEWfR8PzYaexod3JtvZmXEmgt-mnaUq-RsBm82W7Izrhw/viewform){ .chip }

</details>

</div>

## Threat Model

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Threat Model</b> <span class="badge">2 sections</span> <span class="badge">42 slides</span></summary>

- TCP alone: no secrecy, authentication, integrity; TLS adds all three against a network attacker but not against malware in the client (banking form swap).
- Threat model = set of attacker capabilities: fundamental concept; "Is this system secure?" makes no sense without one; always start from it in exams.
- Main models: network attacker (observe, communicate, AiTM), compromised endpoint (read/execute, low/high privilege), physical access, insider, supply chain.
- Every attack technique and defensive tool has a threat model; no predefined list; more pessimism means more cost: choose a reasonable working point.
- Organizations: "assume breach"; think in modular steps of threat escalation; case study: passkey "stealing" by SquareX as misunderstood threat model.

<p class="material-label">Sections</p>

- Threat Model <span class="slides">20 slides</span>
- Understanding Threat Models <span class="slides">22 slides</span>

</details>

</div>

## Detection

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Detection - Fundamentals</b> <span class="badge">4 sections</span> <span class="badge">60 slides</span></summary>

- Malware detection (AV: signatures, behavioral heuristics, prevention) vs attack detection (correlating events from many sources, usually after the fact).
- Malicious activity without malware: stolen credentials, living off the land (`zip`, `certutil`); Silver Ticket seen only by correlating W and DC logs.
- EDR: local agent streaming events to a central platform, remote response (kill process, isolate endpoint); SIEM: log correlation, alerts and alarms.
- IoC (IP addresses, domains, certificates, hashes, tools, techniques) from specialized orgs; pyramid of pain; detection as endless Attacker/Defender game.
- IoC distribution with YARA and SIGMA rules; long discovery delays (UniTS email campaign, WannaCry); Threat Intelligence services, campaigns, TTP, STIX/TAXII.

<p class="material-label">Sections</p>

- [Detection Fundamentals](Detection/Detection.md#detection-fundamentals) <span class="slides">22 slides</span>
- [IoC: Indicators of Compromise](Detection/Detection.md#ioc-indicators-of-compromise) <span class="slides">12 slides</span>
- [IoC Distribution](Detection/Detection.md#ioc-distribution) <span class="slides">14 slides</span>
- [Threat Intelligence](Detection/Detection.md#threat-intelligence) <span class="slides">12 slides</span>

<p class="material-label">Resources for this topic</p>

- [Resources](Detection/Detection.md)
- [Resources - SIEM and log analysis](Detection/SIEM.md)
- [Resources - Evasion](Detection/Evasion.md)
- [Extra - Malware analysis notes](Detection/Malware%20-%20Personal%20Notes.md)

</details>

<details class="topic" name="topics" markdown>
<summary><b>Detection - Malware and Attacks</b> <span class="badge">3 sections</span> <span class="badge">90 slides</span></summary>

- Static scanning (≈200K signatures, files on access, memory only at process creation) vs dynamic analysis of EDR sensor events (syscalls, files, network).
- Self-injection of XOR-obfuscated shellcode (`VirtualAlloc` RWX, `CreateThread`) evades scanners; obfuscation, not encryption; rule "WX page AND not chrome.exe".
- False positives must be triaged with organization-specific, time-dependent context: extremely important; bypasses: process hollowing, process doppelgänging.
- SIEM rules for Kerberoasting: Bifrost/Rubeus arguments, unusual clients on port 88, too many ST requests; fragile vs robust rules, scores, execution cost.
- Undetected attacks: sensors, rules, but mostly uninvestigated alerts; workflow alerts→alarms→incidents, SOC overload, MSSP limits; Capita case (57 hours).

<p class="material-label">Sections</p>

- [Malware Detection: Static vs Dynamic](Detection/Detection.md#malware-detection-static-vs-dynamic) <span class="slides">47 slides</span>
- [Attack Detection: SIEM](Detection/SIEM.md#attack-detection-siem) <span class="slides">26 slides</span>
- [SIEM in practice](Detection/SIEM.md#siem-in-practice) <span class="slides">17 slides</span>

</details>

</div>

## Passwords

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Passwords</b> <span class="badge">5 sections</span> <span class="badge">96 slides</span> <span class="badge">2 forms</span></summary>

- Valid Accounts: credentials give initial access, persistence, privilege escalation, defense evasion; legitimate access with malicious purpose is hard to detect.
- Online guessing needs only communication: guessing, spraying (swapped loops), credential stuffing; ~0.5% of Microsoft accounts compromised each month.
- Defenses: lockout enables denial of service, IP blacklists easily circumvented, time throttling effective; no alert after thousands of failures is unacceptable.
- Storage: never cleartext (Tomcat default); hashed AuthDB, defense in depth; Windows SAM/NTDS: H(PWD) suffices to impersonate, so their theft is a catastrophe.
- Offline guessing (John the Ripper, Hashcat): salting defeats lookup tables and frequency analysis; dictionaries break >70%; no reuse beats complexity rules.

<p class="material-label">Sections</p>

- [Password-based Attacks](Passwords/Passwords.md#password-based-attacks) <span class="slides">7 slides</span>
- [Online Guessing](Passwords/Passwords.md#online-guessing) <span class="slides">19 slides</span>
- [Password Storage](Passwords/Passwords.md#password-storage) <span class="slides">24 slides</span>
- [Offline Guessing](Passwords/Passwords.md#offline-guessing) <span class="slides">24 slides</span>
- [Guessing Attacks Today](Passwords/Passwords.md#guessing-attacks-today) <span class="slides">22 slides</span>

<p class="material-label">Resources for this topic</p>

- [Resources](Passwords/Passwords.md)

<p class="material-label">Quiz and open questions</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSfXY9UU9mrQVqoJJzJzN9QcOlHpj6Sfg-SajuENSEQbWXoXUg/viewform){ .chip } [Open questions](https://docs.google.com/forms/d/e/1FAIpQLSf146uph3OPVNjhgOPo86swDap7GAhntXZgYJMt_bazPwlsUw/viewform){ .chip }

</details>

</div>

## MFA

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>MFA</b> <span class="badge">6 sections</span> <span class="badge">116 slides</span> <span class="badge">2 forms</span></summary>

- Second factors: OTP SMS, OTP AuthApp, push notifications, security keys; all solve stolen password, only security keys solve real-time phishing (Evil Proxy).
- OTP: 6-digit code; TOTP = HMAC of time with key K shared at linking, new every 30 s; phishing and vishing still work; SMS also exposed to SIM swap, SS7 routing.
- Security keys (FIDO2/WebAuthn): per-service keypair, signed challenge bound to HTTPS-authenticated DNS name, decision taken by the key: phishing cannot work.
- Push notifications: not phishing-resistant, MFA bombing; legacy protocols (POP/SMTP, SMB) without MFA; MFA checked only at login: stolen cookies and tokens.
- Trusted and passwordless devices (key readable only by SYSTEM/root, biometric unlock); passkeys; downgrade to phishable methods: users are part of the system.

<p class="material-label">Sections</p>

- [MFA: Multifactor Authentication](MFA/MFA.md#mfa-multifactor-authentication) <span class="slides">11 slides</span>
- [One-Time Passwords (OTP)](MFA/MFA.md#one-time-passwords-otp) <span class="slides">33 slides</span>
- [Security Keys](MFA/MFA.md#security-keys) <span class="slides">14 slides</span>
- [Push Notifications](MFA/MFA.md#push-notifications) <span class="slides">14 slides</span>
- [MFA: Limitations](MFA/MFA.md#mfa-limitations) <span class="slides">11 slides</span>
- [Passwordless Login](MFA/MFA.md#passwordless-login) <span class="slides">33 slides</span>

<p class="material-label">Resources for this topic</p>

- [Resources](MFA/MFA.md)

<p class="material-label">Quiz and open questions</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSd2p0OMh5fBw5NV5Vmr0eKA7jZ9eJYFMYJnWmUPH9L7Ey05Aw/viewform){ .chip } [Open questions](https://docs.google.com/forms/d/e/1FAIpQLSfq9PmVr-fIWHEfIeuAUYTaWr2YanZuwqr4wAuFUbVOIi0CAA/viewform){ .chip }

</details>

</div>

## Authentication - NTLM Kerberos

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Access Control - Organizations</b> <span class="badge">2 sections</span> <span class="badge">31 slides</span></summary>

- Large organizations: thousands of accounts, workstations, servers; every access follows principal, resource, ACL, reference monitor; authentication first.
- No AuthDB or ACLs on each resource: a Directory Service stores accounts, credentials, resources, access rights; Single Sign On and centralized authorization.
- Identity and Access Management; focus within enterprise boundaries: Windows Active Directory, Domain Controller as Directory Service; across them OAuth, SAML.
- Local accounts (SAM, valid on one machine, NTLM) vs domain accounts (NTDS.dit on the DC, valid everywhere, usually Kerberos); interactive vs network logon.
- Account names `WORKGROUP\name`, `domain_name\name`; user, service, computer accounts (random 30-char password, name ending with `$`, `NT AUTHORITY\SYSTEM`).

<p class="material-label">Sections</p>

- Access Control in Organizations <span class="slides">16 slides</span>
- [Windows Active Directory: Accounts](Authentication%20-%20NTLM%20Kerberos/Authentication%20-%20Windows.md#windows-active-directory-accounts) <span class="slides">15 slides</span>

<p class="material-label">Resources for this topic</p>

- [Resources](Authentication%20-%20NTLM%20Kerberos/Authentication%20-%20Windows.md)

</details>

<details class="topic" name="topics" markdown>
<summary><b>Auth - NTLM Kerberos</b> <span class="badge">6 sections</span> <span class="badge">154 slides</span> <span class="badge">2 forms</span></summary>

- Private key crypto: always secrecy+integrity+authentication (HMAC), so wrong-key decryption fails; prudent engineering: rotate keys, weak keys used sparingly.
- NTLM: challenge-response with NTLMv2 hash and NetNTLM hash; client authentication only; NTLM hash = password hash in SAM/NTDS; domain accounts verified via DC.
- Pass-the-Hash (`pth-winexe`): knowing H(PWD) suffices to impersonate; AiTM easy in Windows networks (DHCPv6 spoofing); observed NetNTLM hashes can be cracked.
- Kerberos: KDC knows all keys; AS issues TGT (hours), TGS issues service tickets (minutes) with session key and PAC; replay defense via clocks and replay cache.
- Kerberoasting and AS-REP Roasting: any domain user collects tickets and cracks service passwords offline, RC4 800 times faster than AES; Ascension hack (2024).

<p class="material-label">Sections</p>

- Practical remarks on private key crypto <span class="slides">18 slides</span>
- [NTLM](Authentication%20-%20NTLM%20Kerberos/Authentication%20-%20Windows.md#ntlm) <span class="slides">17 slides</span>
- [NTLM Attacks](Authentication%20-%20NTLM%20Kerberos/Authentication%20-%20Windows.md#ntlm-attacks) <span class="slides">31 slides</span>
- Kerberos Preliminaries <span class="slides">48 slides</span>
- [Kerberos](Authentication%20-%20NTLM%20Kerberos/Authentication%20-%20Windows.md#kerberos) <span class="slides">23 slides</span>
- [Kerberos: Password Cracking Attacks](Authentication%20-%20NTLM%20Kerberos/Authentication%20-%20Windows.md#kerberos-password-cracking-attacks) <span class="slides">17 slides</span>

<p class="material-label">Quiz and open questions</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSfsEZT3CtmmI6OYHFSMuZFGeRj1D4JGGXpOuRzHl1VXzb9cVw/viewform){ .chip } [Open questions](https://docs.google.com/forms/d/e/1FAIpQLSffRP3ex_06wOE94p_md8VY2FLzrcuZhYqe09QxGImM3IVZSg/viewform){ .chip }

</details>

</div>

## Lateral Movement

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Techniques - Advanced</b> <span class="badge">3 sections</span> <span class="badge">70 slides</span></summary>

- Alternate auth material for lateral movement: Pass the Hash (`pth-winexe`, NTLM only), Overpass the Hash (hash to TGT with `Rubeus asktgt`), Pass the Ticket.
- Forged tickets built locally, without the KDC: H(PWD-S) gives a Silver Ticket ST(U,S) for any U; H(PWD-krbtgt) gives a Golden Ticket for any account.
- Credentials in LSASS memory: any SYSTEM process steals hashes and tickets (Mimikatz, Rubeus); interactive logon exposes credentials, network logon does not.
- Path to catastrophe: SYSTEM malware + high-privilege domain user logged on = game over; Principle of Least Privilege; tiered administration.
- AD ACLs: every account reads every attribute, hidden paths to critical resources; Certified Pre-Owned (insecure AD-CS template, APT29) and Shadow Credentials.

<p class="material-label">Sections</p>

- [Advanced Lateral Movement](Lateral%20Movement/AD%20Attack%20Paths.md#advanced-lateral-movement) <span class="slides">15 slides</span>
- [Credentials in Memory](Lateral%20Movement/AD%20Attack%20Paths.md#credentials-in-memory) <span class="slides">20 slides</span>
- [Advanced Persistence - Privilege Escalation](Lateral%20Movement/AD%20Attack%20Paths.md#advanced-persistence-privilege-escalation) <span class="slides">35 slides</span>

<p class="material-label">Resources for this topic</p>

- [Resources - AD attack paths](Lateral%20Movement/AD%20Attack%20Paths.md)
- [Lab - AD attack examples and tools](Lateral%20Movement/AD%20Labs%20and%20Tools.md)

</details>

</div>

## Vulnerabilities

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Vulnerabilities - Case Studies</b> <span class="badge">2 sections</span> <span class="badge">57 slides</span></summary>

- PaloAlto GlobalProtect (April 2024): unchecked Cookie value creates an empty file with attacker-chosen name; directory traversal, app running as root.
- Telemetry cron runs `curl` via `subprocess.Popen(..., shell=True)`: a file name with backticks yields unauthenticated remote command execution as root.
- Never one single reason: tiny bug + two bad practices; unsafe practices are unsafe, period; never trust input data, not even implicitly.
- Adversarial != hostile: a fridge is not tested at 200 °C, software faces the worst input at the worst time; testing reveals bugs, not vulnerabilities.
- Echo protocol with adversary-controlled length: `memcpy` read overflow leaks memory, as in Heartbleed (RFC 6520, OpenSSL); bugs may be invisible in the output.

<p class="material-label">Sections</p>

- [Vulnerabilities: Important Case Studies](Vulnerabilities/Vulnerability%20-%20Case%20studies.md#vulnerabilities-important-case-studies) <span class="slides">28 slides</span>
- [General lessons about vulnerabilities](Vulnerabilities/Vulnerability%20-%20Case%20studies.md#general-lessons-about-vulnerabilities) <span class="slides">29 slides</span>

<p class="material-label">Resources for this topic</p>

- [Case studies](Vulnerabilities/Vulnerability%20-%20Case%20studies.md)
- [Resources - Introduction, CVE and exploits](Vulnerabilities/Resources%20-%20Vulnerabilities%20Intro.md)
- [Resources - Lifecycle and management](Vulnerabilities/Resources%20-%20Vulnerability%20Management.md)
- [Resources - Testing and fundamental issues](Vulnerabilities/Resources%20-%20Vulnerability%20Fundamentals.md)

</details>

<details class="topic" name="topics" markdown>
<summary><b>Vulnerabilities - CVE</b> <span class="badge">6 sections</span> <span class="badge">95 slides</span> <span class="badge">2 forms</span></summary>

- Vulnerability: flaw in design, implementation or operation exploitable to violate the security policy; same unmodifiable password/key in all IoT devices.
- Exploit = crafted input, plus injection: user action or not, local or remote, authenticated or not; wormable vulns (WannaCry, 30 minutes); public PoC exploits.
- CVE record: CVE-ID, CPE, CWE, impact, exploitability; process via CNA and NVD; only widely used products, vendors fix some quietly; zero-days not listed.
- CVSS: 8 categorical features distilled into one 0-10 score; base score independent of context; quantitative is not objective; severity is not risk.
- Only ≈5% of CVEs exploited: CVSS and even CISA KEV are poor predictors; NVD backlog, exploitation before CVE publication; AI exploits doubtful.

<p class="material-label">Sections</p>

- [Vulnerabilities: Introduction](Vulnerabilities/Resources%20-%20Vulnerabilities%20Intro.md#vulnerabilities-introduction) <span class="slides">21 slides</span>
- [Exploit and Injection](Vulnerabilities/Resources%20-%20Vulnerabilities%20Intro.md#exploit-and-injection) <span class="slides">24 slides</span>
- [CVE: Common Vulnerabilities and Exposures](Vulnerabilities/Resources%20-%20Vulnerabilities%20Intro.md#cve-common-vulnerabilities-and-exposures) <span class="slides">17 slides</span>
- [Common Vulnerability Scoring System (CVSS)](Vulnerabilities/Resources%20-%20Vulnerabilities%20Intro.md#common-vulnerability-scoring-system-cvss) <span class="slides">6 slides</span>
- Understanding CVSS <span class="slides">8 slides</span>
- [Understanding CVE](Vulnerabilities/Resources%20-%20Vulnerabilities%20Intro.md#understanding-cve) <span class="slides">19 slides</span>

<p class="material-label">Quiz and open questions</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSddIw5eG9QBMwUF8ptxEJSRkv8SRxZZY679sHZJpmAN62I69A/viewform){ .chip } [Open questions](https://docs.google.com/forms/d/e/1FAIpQLSd6UDemQ2NGGRzd-IJ9J5bGNdaSWV8FgfTYh4YzellHuSB5uQ/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>Vulns - Lifecycle and Management</b> <span class="badge">4 sections</span> <span class="badge">73 slides</span> <span class="badge">2 forms</span></summary>

- Lifecycle ideal case: private disclosure, patch release (Patch Tuesday), patch application; in reality each step may be skipped.
- Unpatched vulns: patches costly, none after End of Life (Struts 1, Windows); WannaCry hit EOL systems or ones lacking a 2-month-old patch; patching has costs.
- Disclosure options: public, public with PoC, responsible disclosure with deadline (Google Project Zero), keep it secret, emergency disclosure without PoC.
- Zero-days: sold on illegal and legal markets, average life 6.9 years (RAND); attackers avoid using them; intelligence agencies' dilemma: exploit or disclose.
- Vuln management: a process, not elimination; patch, monitor, limit exposure, pull the plug, accept risk; Asset Management as defensive cornerstone (Log4j).

<p class="material-label">Sections</p>

- [Vulnerability Lifecycle](Vulnerabilities/Resources%20-%20Vulnerability%20Management.md#vulnerability-lifecycle) <span class="slides">5 slides</span>
- [Unpatched Vulnerabilities](Vulnerabilities/Resources%20-%20Vulnerability%20Management.md#unpatched-vulnerabilities) <span class="slides">26 slides</span>
- [Zero-days](Vulnerabilities/Resources%20-%20Vulnerability%20Management.md#zero-days) <span class="slides">14 slides</span>
- [Vulnerability Management in Organizations](Vulnerabilities/Resources%20-%20Vulnerability%20Management.md#vulnerability-management-in-organizations) <span class="slides">28 slides</span>

<p class="material-label">Quiz and open questions</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSf-Rtj7dqXYQGrLboIzUc2mMatOkJuNzEfUvcPj3f-0_y4-pw/viewform){ .chip } [Open questions](https://docs.google.com/forms/d/e/1FAIpQLSfnfQZMBdIYE3eBGopl7WBcnFT7uTzgCuiU2G8httHG7YHpKA/viewform){ .chip }

</details>

<details class="topic" name="topics" markdown>
<summary><b>Security Testing - Overview</b> <span class="badge">2 sections</span> <span class="badge">40 slides</span> <span class="badge">2 forms</span></summary>

- Why mistakes are so pervasive in software: intrinsic problems plus lack of incentives; a fridge is tested for [-15,+40] °C, never for adversarial inputs.
- Software is not continuous: a test says nothing about similar inputs; Palo Alto cookie example, endless ways to build unexpected HTTP requests.
- Negative requirements ("Lucifer cannot read file x"): every attempt path must be checked; bug visible (Heartbleed), invisible (PaloAlto), later (WingFTP).
- At delivery nobody can be sure cybersecurity requirements are satisfied: a "cross your fingers" technology; nobody knows how many bugs remain.
- Only assurance, not proof: metrics able to predict security do not exist; #known-vulns depends on vuln hunters; vendor reaction matters more (Matt Blaze).

<p class="material-label">Sections</p>

- [Cybersecurity Testing Fundamentals](Vulnerabilities/Resources%20-%20Vulnerability%20Fundamentals.md#cybersecurity-testing-fundamentals) <span class="slides">26 slides</span>
- [A Few Words on Security Metrics](Vulnerabilities/Resources%20-%20Vulnerability%20Fundamentals.md#a-few-words-on-security-metrics) <span class="slides">14 slides</span>

<p class="material-label">Quiz and open questions</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLSdL_40U63yGL5wx8N219aNGKyZSNfX8HKLdFrEuAoeOg-Z8Tg/viewform){ .chip } [Open questions](https://docs.google.com/forms/d/e/1FAIpQLSfZNe136-S4wGYKQ8gGRJ3VHBl0fSQUDLkF60n0DSsTlRXR9w/viewform){ .chip }

</details>

</div>

## Memory Corruption

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Memory corruption</b> <span class="badge">6 sections</span> <span class="badge">193 slides</span> <span class="badge">2 forms</span></summary>

- Memory corruption (out-of-bounds read/write) >70% of exploited vulns; memory-unsafe C/C++ vs Java, Python, Rust; zero memory safety vulnerabilities in Android's Rust code.
- Address space: code, data, heap (`malloc`), stack; `gets()` overflow overwrites neighbours: access control bypass, configuration change, command injection.
- Bugs vs vulns vs exploitable vulns; attacker-controlled variables far from input; `strcpy`, integer overflow, unterminated `strncpy`: safe libraries not enough.
- Stack frames hold return addresses; stack smashing overwrites them for code reuse or shellcode injection; overwriting data pointers gives arbitrary writes.
- Tony Hoare's ALGOL 60 bounds checks; prevention: memory-safe languages (legacy is the real obstacle), defensive rules, bug-finding and fuzzing tools.
- Mitigations in depth: W^X/DEP (bypassed by return-to-libc, ROP), ASLR (needs address leak), stack canary, pointer authentication (PAC); often absent on IoT.

<p class="material-label">Sections</p>

- [Memory corruption](Memory%20Corruption/Resources%20-%20Memory%20corruption_.md#memory-corruption_1) <span class="slides">12 slides</span>
- Memory Management (in a nutshell) Part 1 <span class="slides">9 slides</span>
- [Memory Corruption Vulnerabilities](Memory%20Corruption/Resources%20-%20Memory%20corruption_.md#memory-corruption-vulnerabilities) <span class="slides">58 slides</span>
- [Memory Management (in a nutshell) Part 2](Memory%20Corruption/Resources%20-%20Memory%20corruption_.md#memory-management-in-a-nutshell-part-2) <span class="slides">14 slides</span>
- [Memory Corruption: Stack Smashing](Memory%20Corruption/Resources%20-%20Memory%20corruption_.md#memory-corruption-stack-smashing) <span class="slides">27 slides</span>
- [Defending against Memory Corruption vulns](Memory%20Corruption/Resources%20-%20Memory%20corruption_.md#defending-against-memory-corruption-vulns) <span class="slides">73 slides</span>

<p class="material-label">Resources for this topic</p>

- [Resources](Memory%20Corruption/Resources%20-%20Memory%20corruption_.md)
- [Case studies](Memory%20Corruption/Memory%20Corruption%20-%20Case%20studies.md)
- [Extra - Notes on binary exploitation](Memory%20Corruption/Exploitation%20-%20Appendix.md)

<p class="material-label">Quiz and open questions</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLScFAyqQj4PoTelQiP1L2ms-Z1WqIRKAVrKA6xPUZiBHGxNiZQ/viewform){ .chip } [Open questions](https://docs.google.com/forms/d/e/1FAIpQLSdfaHAV6p-dz8fls6oBim8v24k4DNd7hdjX1Qp-w5kHGNvudw/viewform){ .chip }

</details>

</div>

## Economics and Defense

<div class="topics" markdown>

<details class="topic" name="topics" markdown>
<summary><b>Economic View</b> <span class="badge">3 sections</span> <span class="badge">51 slides</span> <span class="badge">2 forms</span></summary>

- Gain = Takings - AttackCost; automated campaigns (phishing, large-scale injection) have predominant fixed cost: even low-value targets are worth attacking.
- Financially-motivated attackers, by far the most common: all targets equivalent; if early steps meet a good defense, the rational choice is to change target.
- Bellovin's threat matrix, focus x skill: crime groups, sophisticated crime, APT by intelligence agencies; opportunistic vs targeted attacks.
- Defender: basic hygiene against low-effort attacks; asymmetric costs; make defense look good, defense in depth, tight workstation firewalls; APT: cross fingers.
- Incidents always need the same boring recommendations: look at incentives ("How CEOs think": be average), think in tradeoffs and economic terms.

<p class="material-label">Sections</p>

- [Attack Economics and Attack Categories](Economics%20and%20Defense/Attack%20Economics%20-%20Resources.md#attack-economics-and-attack-categories) <span class="slides">32 slides</span>
- [Strategic Framework: Defender Mindset](Economics%20and%20Defense/Defense%20-%20Resources.md#strategic-framework-defender-mindset) <span class="slides">12 slides</span>
- [Understanding Cybersecurity](Economics%20and%20Defense/Attack%20Economics%20-%20Resources.md#understanding-cybersecurity) <span class="slides">7 slides</span>

<p class="material-label">Resources for this topic</p>

- [Resources - Attack economics](Economics%20and%20Defense/Attack%20Economics%20-%20Resources.md)
- [Resources - Defense](Economics%20and%20Defense/Defense%20-%20Resources.md)
- [Extra - Major incidents](Economics%20and%20Defense/Major%20Incidents%20-%20Resources.md)

<p class="material-label">Quiz and open questions</p>

[Quiz](https://docs.google.com/forms/d/e/1FAIpQLScokFeBxOAFUY_FlU8HRCf3ioPi3QMwAjTlktsICL6EGygvtw/viewform){ .chip } [Open questions](https://docs.google.com/forms/d/e/1FAIpQLSfxJGgr6JeNlF8heBH3olheVbrLh0nAdlnNO8IsP6Y5AQ94Gg/viewform){ .chip }

</details>

</div>
