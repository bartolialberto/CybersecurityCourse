# SIEM / SOC / Log analysis

## Attack Detection: SIEM

### Log analysis

- [Events to Monitor (Microsoft Active Directory)](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/appendix-l--events-to-monitor) A table of the events that should be monitored as signs of compromise. Some event types are such even one single instance should be investigated, other should be investigated only if they occur with frequencies significantly different from the expected baseline. Try to guess how many event types are in the table (spoiler: 381).
- [Domain of Thrones: Part II](https://posts.specterops.io/domain-of-thrones-part-ii-45080d5dbfc8) The final section "_Recommended Logging for Domain Compromises_" contains a much smaller list of very few events to monitor (of course this list focuses on only some specific kinds of compromise).
- [Domain of Thrones: Part I](https://posts.specterops.io/domain-of-thrones-part-i-c183ee4bf379) is also very interesting: it describes several domain persistence techniques in great detail with many examples, but also from a detection perspective:

    - Credential Theft on the Domain Controller (DC)
    - NTDS Access 
    - DCSync 
    - Golden Ticket 
    - Diamond Ticket 
    - Active Directory Certificate Services (AD CS)

- [Applied Incident Response](https://www.biblio.units.it/SebinaOpac/.do?locale=eng), a wonderful book by Steve Anson (full text available from UniTrieste network).
    - Have a look at chapter 8 "_Event Log Analysis_" and chapter 12 "_Lateral Movement Analysis_" to grasp some idea of the complexity of Windows logs. In particular, have a look at how many different "low-level events" may be involved in such a seemingly simple "high-level event" as a logon.
    - Chapter 7 "_Network Security Monitoring_" is also particularly interesting.

### Machine Learning and AI

- [Outside the Closed World:
 On Using Machine Learning For Network Intrusion Detection](https://www.icir.org/robin/papers/oakland10-ml.pdf) Everyone interested in "automatic detection of attacks" should read and understand this work before even starting. There is a lot of academic research and a lot of industrial products based on the idea of detecting attacks by merely detecting anomalies or deviations from "normal" behavior (all the supposedly magic AI-based stuff is based on variations of this basic idea). This 2010 paper (yes, 2010) illustrates why those approaches are unlikely to work or, more precisely, under which conditions they might work.  It has won the [IEEE Security and Privacy "Test of Time" award](https://www.icsi.berkeley.edu/icsi/news/2020/05/test-of-time), a very prestigious award given once a year "to 10-12 year old papers whose influence grew over time". Slides [here](https://slideplayer.com/slide/17855551/). 

- [The Many Faces of Undetected macOS InfoStealers | KeySteal, Atomic & CherryPie Continue to Adapt](https://www.sentinelone.com/blog/the-many-faces-of-undetected-macos-infostealers-keysteal-atomic-cherrypie-continue-to-adapt/) Every major vendor is now "AI-powered" and "AI can detect novel and previously unseen malware and attacks". This post illustrates that this is not the case: a _known_ malware family changes _slightly_, which suffices to evade signatures (signatures? why signatures? everyone uses AI!). Interestingly, this post never mentions AI, not even once; maybe because it has been written by technicians, not by marketing people.

## SIEM in practice

- [99% False Positives: A Qualitative Study of SOC Analysts' Perspectives on Security Alarms](https://www.usenix.org/conference/usenixsecurity22/presentation/alahmadi) A scientific work whose title says it all. With slides and presentation video. 31st USENIX Security Symposium 2022.
- [Global Security Operations Center Study Results](https://www.ibm.com/downloads/cas/5AEDAOJN) by IBM and Morning Consult (2023). A survey that involved 1000 SOC 
Team Members from 10 different countries.
