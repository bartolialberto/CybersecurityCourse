# Passwords

## Password-based Attacks

### MITRE ATT&CK main tactics

Based on the flow of the lecture.

Plaintext:

- [Input Capture](https://attack.mitre.org/techniques/T1056/)
- [Unsecured Credentials](https://attack.mitre.org/techniques/T1552/)
- [Network Sniffing](https://attack.mitre.org/techniques/T1040/)

Online guessing:

- [Brute Force: Password Guessing](https://attack.mitre.org/techniques/T1110/001/)
- [Brute Force: Password Spraying](https://attack.mitre.org/techniques/T1110/003/)
- [Brute Force: Credential Stuffing](https://attack.mitre.org/techniques/T1110/004/)

Offline guessing:

- [Brute Force: Password Cracking](https://attack.mitre.org/techniques/T1110/002/)

### Analyses and case studies

- [PWDB - New generation of Password Mass-Analysis](https://github.com/ignis-sec/Pwdb-Public) Interesting facts and statistics from the analysis of hundreds of millions of leaked passwords.
- [Your Pa$$word doesn't matter (2019)](https://techcommunity.microsoft.com/t5/microsoft-entra-azure-ad-blog/your-pa-word-doesn-t-matter/ba-p/731984) An analysis of password attacks observed by Microsoft Threat Intelligence (2019).
- [23andMe fined £2.31 million for failing to protect UK users’ genetic data](https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2025/06/23andme-fined-for-failing-to-protect-uk-users-genetic-data/) Between April and September 2023, a hacker carried out a credential stuffing attack on 23andMe’s platform, exploiting reused login credentials that were stolen from previous unrelated data breaches. This resulted in the unauthorised access to personal information belonging to 155,592 UK residents (2025)
- [Microsoft warns of a 32% surge in identity hacks, mainly driven by stolen passwords](https://therecord.media/microsoft-warns-of-surge-identity-hacks-passwords) Excerpt from Microsoft Digital Defense Report (2025).

## Online Guessing

### Common and default passwords

- [SecLists](https://github.com/danielmiessler/SecLists) is the security tester's companion. It's a collection of multiple types of lists used during security assessments, collected in one place. List types include usernames, passwords, URLs, web shells, and many more (including [default passwords](https://github.com/danielmiessler/SecLists/tree/master/Passwords/Default-Credentials)). 
- Search for [github password dictionary](https://www.google.com/search?q=github+password+dictionary).
- Search [worst passwords of 2023](https://www.google.com/search?q=worst+passwords+of+2023). Github ready to use [dictionary](https://github.com/danielmiessler/SecLists/blob/master/Passwords/2023-200_most_used_passwords.txt).

### Compromised passwords

- [Haveibeenpwned](https://haveibeenpwned.com/) Check if your account has been compromised in a known data breach (account specified as email address). It offers these highly recommended services:

    - _Notify me_: if your email address appears in a future breach, you will be notified
    - _Domain search_: administrators of an email domain can be notified of all breaches of that domain (every organization should definitely use that service; I have seen very, very "interesting" examples in practice).

- [Haveibeenpwned statistics](https://haveibeenpwned.watch/)

- [Pwned Passwords](https://haveibeenpwned.com/Passwords) are hundreds of millions of real world passwords previously exposed in data breaches. This exposure makes them unsuitable for ongoing use as they're at much greater risk of being used to take over other accounts. They're searchable online on this website.
- Search for [milioni password email](https://www.google.com/search?q=milioni+password+email) Useful for finding dumps from data breaches and news about them.

### Password spraying

- [STRONTIUM: Detecting new patterns in credential harvesting (2023)](https://www.microsoft.com/en-us/security/blog/2020/09/10/strontium-detecting-new-patters-credential-harvesting/) Rates of spraying observed in this particular campaign (4 per hour and account, each attempt from a different IP address). Microsoft Threat Intelligence.
- [Chinese threat actor Storm-0940 uses credentials from password spray attacks from a covert network (2024)](https://www.microsoft.com/en-us/security/blog/2024/10/31/chinese-threat-actor-storm-0940-uses-credentials-from-password-spray-attacks-from-a-covert-network/)  Since August 2023, Microsoft has observed intrusion activity targeting and successfully stealing credentials from multiple Microsoft customers that is enabled by highly evasive password spray attacks. 

### Credential stuffing

- [Credential stuffing: £2.31 million fine shows passwords are still the weakest link](https://www.theregister.com/2025/10/07/credential_stuffing_231_million/) A critical factor enabling the attack's success was 23andMe's lack of rate limiting in their login API, which allowed attackers to make unlimited login attempts without triggering security mechanisms. By automating login attempts with stolen credentials, Golem was able to compromise around 14,000 accounts directly (September 2025).

### Discovery: login pages and usernames

The techniques below are all part of the  [Discovery](https://attack.mitre.org/tactics/TA0007/) tactic.

#### Finding login pages

- [OKadminFinder: Easy way to find admin panel of website](https://github.com/mIcHyAmRaNe/okadminfinder3/tree/master): More than 1000 potential admin panels. Random User-Agents.
Proxies and Tor.
- [Logsensor](https://github.com/Mr-Robert0/Logsensor)

#### Constructing usernames

[Account discovery](https://attack.mitre.org/techniques/T1087/) technique.

- [Username Anarchy](https://github.com/urbanadventurer/username-anarchy) Tools for generating usernames. Format string style username format definitions. Substitutions. e.g. when only a first initial and lastname is known (LinkedIn lists users like this), it will attempt all possible first names.  Country databases of common first and last names.
- [Kerbrute](https://github.com/ropnop/kerbrute) A tool to enumerate valid Active Directory accounts without causing any login failure (see also its usage for bruteforcing, below).

#### Finding and attacking legacy protocols within organizations

- [NTLMRecon](https://github.com/pwnfoo/NTLMRecon) Given a single URL, an IP address/range, it returns a list of URLs where NTLM over HTTP is used.
- [spraycharles](https://github.com/Tw1sm/spraycharles) Low and slow password spraying tool, designed to spray on an interval over a long period of time.
- [Password spraying and MFA bypasses in the modern security landscape](https://www.sprocketsecurity.com/resources/how-to-bypass-mfa-all-day) Detailed description of how to use the above tools.
- [Kerbrute](https://github.com/ropnop/kerbrute) A tool to quickly brute force Active Directory accounts (guessing, stuffing, spraying).

## Password Storage

- [14.7. Password hashing](https://textbook.cs161.org/crypto/passwords.html) from Computer Security at Berkeley (CS161). Everything in this book is more than ok. 

- [Salted Password Hashing - Doing it Right](https://crackstation.net/hashing-security.htm)
- [Password Storage Cheat Sheet - OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html#hashing-vs-encryption) This cheat sheet provides guidance on the various areas that need to be considered related to storing passwords.

- [Cyberchef](https://gchq.github.io/CyberChef/) Online webapp for executing many infosec-related calculations, including `bcrypt` hashes and `NT hashes`.

### Stealing password hashes from SAM / NTDS

Techniques in the [OS Credential Dumping](https://attack.mitre.org/techniques/T1003/) tactic.

- [Windows Authentication and Attacks 101 — Part C](https://medium.com/@browninfosecguy/windows-authentication-and-attacks-101-part-c-fc8a5e0b03d8) One of the many, many tutorials out there. This one based on an offensive tool available on Githib and called [Lazagne](https://github.com/AlessandroZ/LaZagne).
- [Security Account Manager (SAM)](https://viperone.gitbook.io/pentest-everything/everything/everything-active-directory/credential-access/credential-dumping/security-account-manager-sam)  and [NTDIS](https://viperone.gitbook.io/pentest-everything/everything/everything-active-directory/credential-access/credential-dumping/ntds) Examples with screenshots of several different tools, from the excellent "Pentest Everything" website.
- [Dumping Domain Password Hashes](https://pentestlab.blog/2018/07/04/dumping-domain-password-hashes/) Step-by-step examples with several software tools (Mimikatz, Empire and others)
- Search for "Domain of Thrones: Part I" on this website. You will find an excellent description of several attacks to Active Directory environments, including three of them that steals password hashes from the domain controller.

## Offline Guessing

- [Password cracking: Past, Present and Future (May 2024)](https://www.openwall.com/presentations/OffensiveCon2024-Password-Cracking/) All you might want to know about password cracking. History, optimization techniques, speed and much, much more.
- [Rainbow tables download](https://freerainbowtables.com/) Tables of hashed passwords (for offline guessing).

### Kerberoasting

- [How weak passwords and other failings led to catastrophic breach of Ascension](https://arstechnica.com/security/2025/09/how-weak-passwords-and-other-failings-led-to-catastrophic-breach-of-ascension/)

## Guessing Attacks Today

### Benchmarks / Cracking speed

- [Nvidia RTX4080 FE latest Hashcat benchmark (2023)](https://gist.github.com/bigpick/cfa22947c884f7a3fc1431475e345427) Includes results for each hashcat benchmark (on this particular hw, 2023).
- [John the Ripper benchmarks](https://openwall.info/wiki/john/benchmarks) Not easy to interpret and understand.
- [Password cracking speed NTLM (SAM hashes) (2020)](https://thesecurityfactory.be/password-cracking-speed/)
- [Cracking bcrypt: Is new-gen hardware and AI making password hacking faster?](https://specopssoft.com/blog/bcrypt-is-new-gen-hardware-and-ai-making-password-hacking-faster/). November 2025.

### Brute Forcing the Full Password Space

The resources below estimate the time required for completing a brute force attack over a predefined password space. 

Always keep in mind that this kind of calculations do _not_ reflect what attackers usually do as a first step, i.e., trying commonly used passwords. 

 - [Hive Systems Password Table](https://www.hivesystems.io/blog/are-your-passwords-in-the-green) Colorful infographic table (released every year) that showed the relative strength of a hashed password against a cracking attempt, based on:
    -  the password’s length,
    -  complexity,
    -  hashing algorithm used by the victim,
    -  and the hardware used by the attacker.
 - [Entropy vs Password length vs Cracking speed](https://i.imgur.com/gfYw57t.png)
 - [Brute force calculator](https://www.grc.com/haystack.htm)

### Password policy - How to choose passwords

- [Password Best Practice - NIST](https://www.schneier.com/blog/archives/2017/10/changes_in_pass.html) No complexity, no expiration, use password managers. The original NIST document is [here](https://pages.nist.gov/800-63-3/sp800-63b.html#sec5).
- [NIST’s 2025 Password Standard Update (SP 800-63B-4)](https://www.kylereddoch.me/blog/responding-to-nists-2025-password-standard-update-sp-800-63b-4/). "Length and screening beat complexity rules, forced resets are out unless there is evidence of compromise...must support password managers and modern character sets. NIST also states clearly that passwords are not phishing-resistant, so they are a floor, not the ceiling, of your authentication strategy".
- [Password policy: updating your approach - NCSC UK](https://www.ncsc.gov.uk/collection/passwords/updating-your-approach)
Advice for system owners responsible for determining password policies and identity management within their organisations. _"Don't enforce regular password expiry: Regular password changing harms rather than improves security. "_ 
- [Password policy recommendations - Microsoft](https://learn.microsoft.com/en-us/microsoft-365/admin/misc/password-policy-recommendations?view=o365-worldwide) _"Current research strongly indicates that mandated password changes do more harm than good."_.

Interestingly, this is the suggestion I receive from a website that is crucial in my job (a suggestion in clear conflict with the above guidelines):

![img.png](passwordimg.png)

### Password reuse

Modern password policies prohibit users from choosing passwords known to have been used in data breaches. For example, the NIST guidelines (see the Appendix of this page) state:

`When processing requests to establish and change memorized secrets, verifiers SHALL compare the prospective secrets against a list that contains values known to be commonly-used, expected, or compromised. For example, the list MAY include, but is not limited to: Passwords obtained from previous breach corpuses.`

This important requirement can be satisfied, for example, with the list or the API made available by Pwned Passwords:

- [haveibeenpwned-downloader](https://github.com/HaveIBeenPwned/PwnedPasswordsDownloader) a tool to download all Pwned Passwords hash ranges and save them offline so they can be used without a dependency on the k-anonymity API.
- [Pwned Passwords in Practice: Real World Examples of Blocking the Worst Passwords](https://www.troyhunt.com/pwned-passwords-in-practice-real-world-examples-of-blocking-the-worst-passwords/)
- [Validating Leaked Passwords with k-Anonymity](https://blog.cloudflare.com/validating-leaked-passwords-with-k-anonymity) A very interesting, but somewhat complex, description of an important property of the API: the fact that one can query that API without disclosing "an excessive amount of information" about the password being queried (you don't want to tell the service which password your user would like to choose).
