# Authentication in Windows

## Windows Active Directory: Accounts

### Protocol Specifications

- Microsoft [specification](https://learn.microsoft.com/en-us/openspecs/main/ms-openspeclp/3589baea-5b22-48f2-9d43-f5bea4960ddb) of ALL the  protocols (more than 600MB compressed): Windows, Office, SQLServer, SharePoint, Exchange.
- For [Windows Protocols](https://learn.microsoft.com/en-us/openspecs/windows_protocols/MS-WINPROTLP/92b33e19-6fff-496b-86c3-d168206f9845), the documentation is split up into:
    - Windows Technology Overviews (always start from here)
    - Windows Technical Specifications
    - References

### Active Directory (AD)

- See LDAP and Active Directory in the [Access Control section](../Access%20Control/Resources%20-%20Access%20Control.md)

### Authentication Negotiation

Out of scope, just to have an idea.

- [Introduction to GSSAPI (Oracle)](https://docs.oracle.com/cd/E37838_01/html/E61050/overview-61.html) Generic Security Support API. [SSPI Windows Security Support Provider Interface](https://learn.microsoft.com/en-us/windows-server/security/windows-authentication/security-support-provider-interface-architecture) is the Windows GSSAPI implementation.
- [Offensive Windows IPC Internals 2: RPC](https://csandker.io/2021/02/21/Offensive-Windows-IPC-2-RPC.html) Explain in detail how Remote Procedure Calls (RPC) works in Windows. An essential issue in many protocols, including _negotiation_ of the authentication protocol (for _downgrading_ to NTLM when MITM).
- [Downgrade SPNEGO Authentication](https://csandker.io/2018/04/04/SPNEGODown.html) The Windows protocol that client and server use for negotiating authentication, including the reason why a _"use Kerberos"_ offer can be downgraded to _"let's use NTLM"_.

## NTLM

- [NT LAN Manager (NTLM) Authentication Protocol](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-nlmp/b38c36ed-2804-4868-a9ff-8dd3182128e4) The original specification by Microsoft. Extremely complex. Too detailed to be useful (unless you are really an expert working on this very specific topic).
- [LM, NTLM, Net-NTLMv2, oh my!](https://medium.com/@petergombos/lm-ntlm-net-ntlmv2-oh-my-a9b235c58ed4) Some order in the very confusing terminology of Windows hashes: NTLM hash, NT hash,...
- [Live off the Land and Crack the NTLMSSP Protocol](https://www.mike-gualtieri.com/posts/live-off-the-land-and-crack-the-ntlmssp-protocol) Detailed analysis of the network traffic

## NTLM Attacks

- [NTLM Authentication: A Wrap Up](https://csandker.io/2017/09/10/NTLMAuthenticationAWrapUp.html) Excellent and concise summary, with detailed explanation of:
    - offline cracking
    - pass-the-hash
    - NTLM relay

### Pass the Hash (PtH)

As a first approximation, the password hash of an account suffices to impersonate that account, even without knowing the password.

In practice, there are some tricky limitations regarding what can and what cannot be done with a password hash from a remote location. The [Pass the Hash section](https://csandker.io/2017/09/10/NTLMAuthenticationAWrapUp.html#pass-the-hash-pth) of the above page summarizes those limitations very well. They are not easy to understand, but it is because they are really tricky; I have not found any clearer summary.

- [Pass The Hash](https://viperone.gitbook.io/pentest-everything/everything/everything-active-directory/lateral-movement/alternate-authentication-material/wip-pass-the-hash) Excellent summary with lot of examples and screenshots based on many different tools. This specific website (Pentest Everything) is _highly recommended_ because it has many parts structured according to MITRE ATT&CK.
- [Alternative ways to Pass the Hash (PtH)](https://www.n00py.io/2020/12/alternative-ways-to-pass-the-hash-pth/) This is a post on a Windows-focused blog. Very, very good.

### NTLM Relay
There is a lot of existing material describing techniques and tools for executing NTLM Relay attacks. Such material may be hard to understand when the attack is used as part of a more complex chain, in particular, chains based on advanced Kerberos tricks and/or ACL paths in Active Directory. The links below are generally not based on such complex paths.

- [SMB Relay](https://aas-s3curity.gitbook.io/cheatsheet/internalpentest/active-directory/exploitation/exploit-without-account/smb-relay) This page deals with gaining code execution relaying NTLMv1/2 hashes in a very effective manner. Very basic.
- [The Renaissance of NTLM Relay Attacks: Everything You Need to Know](https://posts.specterops.io/the-renaissance-of-ntlm-relay-attacks-everything-you-need-to-know-abfc3677c34e) By SpecterOps, April 2025.
- [I’M BRINGING RELAYING BACK: A COMPREHENSIVE GUIDE ON RELAYING ANNO 2022](https://www.trustedsec.com/blog/a-comprehensive-guide-on-relaying-anno-2022/)
- [Relaying Everything: Coercing Authentications Episode 1 – MSSQL](https://0xdeaddood.rocks/2023/02/28/relaying-everything-coercing-authentications-episode-1-mssql/)
-  Other relaying examples in the section of this website about [Lateral movement](../Lateral%20Movement/AD%20Labs%20and%20Tools.md).

### NTLM Relay + Coerced authentication in Outlook
- [Microsoft fixes Outlook zero-day used by Russian hackers since April 2022](https://www.bleepingcomputer.com/news/microsoft/microsoft-fixes-outlook-zero-day-used-by-russian-hackers-since-april-2022/)
- [CVE-2023-23397](https://nvd.nist.gov/vuln/detail/CVE-2023-23397)
- [Nice video](https://www.youtube.com/watch?v=8OtfW4uo75k) describing how to obtain full domain compromise. It only takes a meeting invite and a user simply opening outlook to exploit this vulnerability. Some details not easy to understand; it requires a bit of knowledge of Active Directory Certificate Services.
- [From One Vulnerability to Another: Outlook Patch Analysis Reveals Important Flaw in Windows API](https://www.akamai.com/blog/security-research/important-outlook-vulnerability-bypass-windows-api) Akamai realized that the patch issued by Microsoft was incorrect and a further patch was needed. Very well written. [My summary and explanation of this mistake](https://bartoli-alberto.blogspot.com/2023/05/come-non-pensare-alla-penosa.html) (Italian only).

_Update 2024_

- [Outlook Vulnerability Discovery and New Ways to Leak NTLM Hashes](https://www.varonis.com/blog/outlook-vulnerability-new-ways-to-leak-ntlm-hashes) Varonis Threat Labs discovered a new Outlook vulnerability and three new ways to access NTLM v2 hashed passwords by exploiting Outlook, Windows Performance Analyzer (WPA), and Windows File Explorer.

_Update 2025_

NTLM is _deprecated_. This means that _"it is no longer under active development"_ and _"it will be removed at some point in the future"_. Version 1 has been removed in November 2024.

- [Deprecated features for Windows client](https://learn.microsoft.com/en-us/windows/whats-new/deprecated-features) 
- [Deprecation: What it means in the Windows lifecycle](https://techcommunity.microsoft.com/blog/windows-itpro-blog/deprecation-what-it-means-in-the-windows-lifecycle/4372457)
- [Killing NTLM is Hard](https://syfuhs.net/killing-ntlm-is-hard) An excellent analysis by Steve Syfuhs (the Manager of Windows Authentication at Microsoft) describing why getting rid of NTLM is much harder than it seems (2021).

## Kerberos

- [Microsoft Kerberos](https://learn.microsoft.com/en-us/windows/win32/secauthn/microsoft-kerberos?redirectedfrom=MSDN) All (i.e., too many) details.
- [Kerberos tutorial](https://www.kerberos.org/software/tutorial.html#1.5.1) Very clear and compact. More focussed on the non-Windows version.
- [Kerberos v5 RFC](https://datatracker.ietf.org/doc/html/rfc4120)  All (i.e., too many) details.
- [Privilege Attribute Certificate (PAC)](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-pac/c38cc307-f3e6-4ed4-8c81-dc550d96223c) Many complex details regarding the PAC contained in tickets.
- [Abusing Kerberos](https://www.blackhat.com/docs/us-14/materials/us-14-Duckwall-Abusing-Microsoft-Kerberos-Sorry-You-Guys-Don't-Get-It-wp.pdf) Relatively old but still highly relevant for:
    - Salting in Windows Kerberos vs Standard Kerberos
    - Golden ticket and ticket validation

### Where does a service account store its password?

There is no user typing that password. The technical details are complex, but the basic idea is not.

- At boostrap, a high privilege process (SYSTEM or root) creates server processes and associates them with the appropriate service account based on configuration information. The password of the service password is _not_ needed at this point. Such a password is needed when the service account S asks a TGT(S) in Kerberos, i.e., for authenticating to the KDC.
- Service passwords are stored in a file that can only be read by a high privilege process (and by the service account itself). This file is usually encrypted.
- The key for decrypting this file is (derived from) a _master key_ for the entire computer. In Windows this master key is called SYSKEY and it is the one that, in Kerberos, authenticates the computer account to the KDC. The master key is stored in a file that can only be read by a high privilege process. 
- An attacker with _physical access to the disk_ will be able to extract the master key for the entire computer.

Some technical details are given below, but extracting the basic idea from them is hard.

- [The Keytab File](https://web.mit.edu/kerberos/krb5-1.5/krb5-1.5.4/doc/krb5-install/The-Keytab-File.html) Where service keys are stored in MIT Kerberos.
- [Windows Authentication and Attacks 101 — Part B](https://medium.com/@browninfosecguy/windows-authentication-and-attacks-101-part-b-e59923697ffb) A description of how to decrypt password hashes from the SAM (SYSKEY is needed).
- [Windows LSA secrets](https://www.passcape.com/index.php?section=docsys&cmd=details&id=23) LSA secrets is a special protected storage for important data used by the Local Security Authority (LSA) in Windows. LSA is designed for managing a system's local security policy, auditing, authenticating, logging users on to the system, storing private data. Users' and system's sensitive data is stored in secrets. Access to all secret data is available to system only. 
- [WINDOWS SECRETS EXTRACTION: A SUMMARY](https://www.synacktiv.com/publications/windows-secrets-extraction-a-summary) Post-exploitation in Windows environments often implies **secrets collection**. The collected secrets can be reused for lateral or vertical movement, making them high value assets. Most people already know the LSASS process, but other secrets such as LSA secrets and DPAPI ones could also allow privilege escalation or access to sensitive resources. This article will describe the different types of secrets that can be found within a Windows machine, and public tools that can be used to retrieve them. 

## Kerberos: Password Cracking Attacks

### Finding good targets

Techniques in the [Discovery](https://attack.mitre.org/tactics/TA0007/) tactic.

- [There’s Something About Service Accounts Discover (SPN scanning)](https://adsecurity.org/?p=4115) Queries for discovering service accounts, accounts that are probably in the Domain Admin group. Description of groups that are often overprivileged and of SPN classes found in manhy environments.

### Kerberoasting and AS-REP Roasting

- [Kerberos Authentication: A Wrap Up](https://csandker.io/2017/09/12/KerberosAuthenticationAWrapUp.html) Very clear and concise summary of Kerberos, along with a detailed explanation of Kerberoasting and AS-REP Roasting.
- [Kerberoasting revisited](https://blog.harmj0y.net/redteaming/kerberoasting-revisited/). All you wanted to know about Kerberoasting (and AS-REP Roasting) by harmj0y, an authority on these topics.
- [Kerberoasting](https://blog.cryptographyengineering.com/2025/09/10/kerberoasting/) An excellent description of Kerberoasting and of the weaknesses of RC4 by Matt Green, one of the most widely respected gurus in cryptography. This analysis followed a major incident where Kerberoasting played an important role ([Senator blasts Microsoft for making default Windows vulnerable to “Kerberoasting”](https://arstechnica.com/security/2025/09/senator-blasts-microsoft-for-making-default-windows-vulnerable-to-kerberoasting/)).
- [Decrypting the Selection of Supported Kerberos Encryption Types](https://techcommunity.microsoft.com/t5/core-infrastructure-and-security/decrypting-the-selection-of-supported-kerberos-encryption-types/ba-p/1628797) Decrypting Kerberos RC4 tickets (encryption types 0x17,0x18 dec 23,24) is much faster than decrypting default AES tickets (0x11,0x12 dec 17,18). This is why in roasting attacks RC4 tickets are requested rather than AES tickets.
- [Impacket-GetNPUsers](https://wadcoms.github.io/wadcoms/Impacket-GetNPUsers/) (script GetNPUsers of the Impacket framework) takes a list of usernames, selects those that can be attacked with _AS-Rep-Roast_ and obtain the corresponding domain controller response in a format suitable to John the ripper or Hashcat.

### Detecting Kerberoasting

- [Detecting Kerberoasting Activity Part 2 – Creating a Kerberoast Service Account Honeypot](https://adsecurity.org/?p=3513) This post describes how to filter from millions of events (that could be logged at the Domain Controller) to a single one to detect Kerberoasting activity.

Many more Kerberos-based attacks in the section of this website about [Lateral movement](../Lateral%20Movement/AD%20Labs%20and%20Tools.md).
