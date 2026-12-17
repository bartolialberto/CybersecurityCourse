# APPENDIX: A few major incidents

## CISA Emergency directives

- [List of all directives](https://www.cisa.gov/news-events/directives)
- [Mitigate Ivanti Connect Secure and Ivanti Policy Secure Vulnerabilities](https://www.cisa.gov/news-events/directives/supplemental-direction-v1-ed-24-01-mitigate-ivanti-connect-secure-and-ivanti-policy-secure?utm_source=substack&utm_medium=email)
- [Mitigate SolarWinds Orion Code Compromise](https://www.cisa.gov/news-events/directives/ed-21-01-mitigate-solarwinds-orion-code-compromise)


## SolarWinds

- [U.S. Senate Intelligence Hearings - Solar Winds](https://www.intelligence.senate.gov/hearings/open-hearing-hearing-hack-us-networks-foreign-adversary) Hearings of CEOs of FireEye, Mandiant, SolarWinds, Microsoft, CrowdStrike. Extremely interesting.
- [The SolarWinds Cyberattack](https://www.rpc.senate.gov/policy-papers/the-solarwinds-cyberattack) A very interesting non-technical summary with a detailed timeline.

## ProxyLogon (Microsoft Exchange Mail server)

- [Mitigate Microsoft Exchange On-Premises Product Vulnerabilities](https://www.cisa.gov/news-events/directives/ed-21-02-mitigate-microsoft-exchange-premises-product-vulnerabilities) Cybersecurity and Infrastructure Security Agency (CISA) Emergency Directive.
- [Investigating ProxyLogon Attacks And How To Mitigate It](https://m365internals.com/2022/10/16/investigating-proxylogon-attacks-and-how-to-mitigate-it/) A demo with screenshots.
- [ProxyLogon
The latest pre-authenticated Remote Code Execution vulnerability on Microsoft Exchange Server](https://proxylogon.com/) A detailed technical explanation by the researchers that notified Microsoft. _"An unauthenticated attacker can execute arbitrary commands on Microsoft Exchange Server through an only opened 443 port!"_.

## Midnight Blizzard attack to Microsoft

The "Midnight Blizzard" attack mentioned above is extremely interesting, for several reasons  (that name identifies a Russian state-sponsored threat actor, also known as Nobelium). 

Please read carefully the following excerpt from [Microsoft Actions Following Attack by Nation State Actor Midnight Blizzard](https://msrc.microsoft.com/blog/2024/01/microsoft-actions-following-attack-by-nation-state-actor-midnight-blizzard/) and then think about the very deep implications (italic is mine): 

> The Microsoft security team detected a nation-state attack on our corporate systems _on January 12, 2024_. Beginning in _late November 2023_, the threat actor used a _password spray attack_ to compromise a legacy _non-production test_ tenant account and gain a foothold, and then _used the account’s permissions_ to access a very small percentage of Microsoft corporate email accounts, including _members of our senior leadership team_ and _employees in our cybersecurity, legal, and other functions_, and exfiltrated some emails and attached documents.

Two very interesting analyses of that incident, by very respected experts: one that criticises Microsoft, the other that defends it. Both really worth reading:

- [Microsoft's Dangerous Addiction To Security Revenue](https://www.linkedin.com/pulse/microsofts-dangerous-addiction-security-revenue-alex-stamos-1ukzc/) by Alex Stamos.
- [Notes on Microsoft's Midnight Blizzard attack](https://cybersect.substack.com/p/notes-on-microsofts-midnight-blizzard) by Robert Graham.

## Capita

- [Capita fined £14M after 58-hour delay exposed 6.6M records](https://www.theregister.com/2025/10/15/ico_fines_capita_14m/)
- [Full ICO report](https://ico.org.uk/media2/pv5nhks4/capita-plc-and-cpsl-monetary-penalty-notice.pdf)
