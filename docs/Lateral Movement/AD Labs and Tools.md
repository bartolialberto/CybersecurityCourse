
# AD Attack Examples and Tools

## Attack Examples

Fantastic resources with many attacks explained with clear step-by-step instructions and screenshots.

- [Pentest Everything](https://viperone.gitbook.io/pentest-everything)  Highly recommended, because it has many parts structured according to MITRE ATT&CK.
- [Red Team Notes](https://www.ired.team/offensive-security-experiments/active-directory-kerberos-abuse) A collection of techniques that exploit and abuse Active Directory, Kerberos authentication, Domain Controllers and similar matters.
    - Unconstrained delegation 
    - Constrained delegation 
    - Resource-based constrained delegation (RBCD)
    - Kerberoasting 
    - AS-Rep Roasting 
    - Golden Tickets 
    - Silver Tickets 
    - and more
- [GOAD - Go Active Directory](https://github.com/Orange-Cyberdefense/GOAD) It would be nice to have time and skills for setting up their (free) lab, but it is too complex. Reading their numerous examples is very useful, though, in particular:
    - [Delegations](https://mayfly277.github.io/posts/GOADv2-pwning-part10/)
    - [ACL](https://mayfly277.github.io/posts/GOADv2-pwning-part11/) based on BloodHound
    - [Lateral Movement](https://mayfly277.github.io/posts/GOADv2-pwning-part9/)
- [Hack The Box - Absolute](https://0xdf.gitlab.io/2023/05/27/htb-absolute.html#) Writeup (i.e., written summary) of how to get Administrator access on a virtual machine named Absolute (available on [Hack The Box](https://www.hackthebox.com/)). Based on Kerberos abuse, showing both _KrbRelay_ to add a user to the administrators group, and _KrbRelayUp_ to get the machine account hash and do a DC sync attack.
- [Juggernaut Pentesting Academy](https://juggernaut-sec.com/blog/) Very clear blog with many resources on:

    - Hack The Box Writeups
    - Active Directory Hacking
    - Windows and Linux Privilege Escalation


## Offensive tools

- [Mimikatz](https://github.com/ParrotSec/mimikatz) The father of modern Windows attacks. Many tutorials out there, including [this one](https://www.sentinelone.com/cybersecurity-101/mimikatz/#:~:text=Mimikatz%20is%20a%20tool%20that,credentials%2C%20from%20a%20system%27s%20memory.).

- [Rubeus](https://github.com/GhostPack/Rubeus) 

    - Roasting;
    - Ticket requests and renewals;
    - Ticket Forgery;
    - Ticket Management;
    - Ticket Extraction and Harvesting;
    - Brute force and spray;
    - Constrained delegation abuse;
    - S4U.

- [CrackMapExec (a.k.a CME)](https://wiki.porchetta.industries/) is a post-exploitation tool that helps automate assessing the security of large Active Directory networks. Built with stealth in mind, CME follows the concept of "Living off the Land": abusing built-in Active Directory features/protocols to achieve its functionality and allowing it to evade most endpoint protection/IDS/IPS solutions.
CME makes heavy use of the Impacket library for working with network protocols and performing a variety of post-exploitation techniques.
- [Empire: A Powerful Post – Exploitation Tool](https://www.ciso.inc/blog-posts/empire-powerful-post-exploitation-tool/)
- [Certipy](https://github.com/ly4k/Certipy) Offensive tool for enumerating and abusing Active Directory Certificate Services (AD CS).
- [WADComs](https://wadcoms.github.io/#tgt) interactive cheat sheet with offensive security tools for Windows/AD environments (inspired by GTFObins and LOLBAS).