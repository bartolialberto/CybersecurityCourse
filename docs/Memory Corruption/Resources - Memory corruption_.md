# Memory Corruption

## Memory corruption

### Abandon C and C++!

- [The Urgent Need for Memory Safety in Software Products](https://www.cisa.gov/news-events/news/urgent-need-memory-safety-software-products) by CISA (September 2023). "In what other industry would the market tolerate such well-understood and severe dangers for users of products for decades?"
- [The Case for Memory Safe Roadmaps
  (Why Both C-Suite Executives and Technical Experts 
Need to Take Memory Safe Coding Seriously)](https://www.cisa.gov/case-memory-safe-roadmaps) by CISA, NSA, FBI, Cybersecurity agencies of several countries (December 2023). An excellent technical summary.
- [Future Software Should Be Memory Safe](https://www.whitehouse.gov/oncd/briefing-room/2024/02/26/press-release-technical-report/) Office of the National Cyberdirector - The White House (February 2024). Just to emphasize the relevance of this issue. (_Update January 2025_ - Interestingly, this link no longer works...probably because of decisions taken by the new POTUS...)
-  [Secure by Design: Google’s Perspective on Memory Safety](https://storage.googleapis.com/gweb-research2023-media/pubtools/pdf/70477b1d77462cfffc909ca7d7d46d8f749d5642.pdf) (March 2024) Very interesting. It describes memory safety issues in a rigorous and systematic way. Furthermore, since "we will likely be operating a very substantial
 C++ codebase for quite some time", it also describes the Google strategy for coping with this very difficult problem in the next years.

### Statistics

- [Introduction to Memory Unsafety for VPs of Engineering](https://alexgaynor.net/2019/aug/12/introduction-to-memory-unsafety-for-vps-of-engineering/) Links to statistics for different platforms and for 0-days.
- [Trends, challenge, and shifts in software vulnerability mitigation](https://github.com/microsoft/MSRC-Security-Research/blob/master/presentations/2019_02_BlueHatIL/2019_01%20-%20BlueHatIL%20-%20Trends%2C%20challenge%2C%20and%20shifts%20in%20software%20vulnerability%20mitigation.pdf) Microsoft presentation at BlueHat 2019. Very interesting data and statistics over a decade.
- [Memory Safety in Chromium](https://www.chromium.org/Home/chromium-security/memory-safety/) More than 70% of "serious security bugs" are memory safety problems.
- [USENIX Enigma 2021 - Quantifying Memory Unsafety and Reactions to It](https://www.youtube.com/watch?v=drfXNB6p6nI&t=133s) Interesting statistics on the prevalence of memory safety vulns across all vulns in different platforms (including 0days),
- [Memory Safe Languages in Android 13](https://security.googleblog.com/2022/12/memory-safe-languages-in-android-13.html?m=1) Android 13 is the first Android release where a majority of new code added to the release is in a memory safe language. While correlation doesn’t necessarily mean causation, it’s interesting to note that the percent of vulnerabilities caused by memory safety issues seems to correlate rather closely with the development language that’s used for new code. To date (1/12/2022), there have been zero memory safety vulnerabilities discovered in Android’s Rust code.
-  [Secure by Design: Google’s Perspective on Memory Safety](https://storage.googleapis.com/gweb-research2023-media/pubtools/pdf/70477b1d77462cfffc909ca7d7d46d8f749d5642.pdf) (March 2024, mentioned above). Update October 2024: [Safer with Google: Advancing Memory Safety](https://security.googleblog.com/2024/10/safer-with-google-advancing-memory.html).

## Memory Corruption Vulnerabilities

### More in depth

- [Slides](https://sp23.cs161.org/) and [textbook chapter](https://textbook.cs161.org/memory-safety/vulnerabilities.html) from **Computer Security at Berkeley (CS161)**. Discusses format string and integer conversion vulnerabilities.
- [Slides](https://www.cs.ru.nl/E.Poll/ss/) on memory corruption from **Software Security at Radboud University** (prof. Erik Poll). Discusses format string and integer conversion vulnerabilities (as well as many subtle C bugs).
- [Handout Slides](https://www.cl.cam.ac.uk/teaching/2021/Security/materials.html) on **Security from Cambridge University** (2020-2021). Much material on various topics, including memory safety vulnerabilities examples and mitigations.
- [An Introduction to Exploit Reliability](https://blog.isosceles.com/an-introduction-to-exploit-reliability/) A big consideration when you're writing exploits professionally is exploit reliability: a measure of an exploit's failure rate. If your exploit is 100% reliable, you know it's always going to succeed. If it's 90% reliable, then your exploit will fail in one in ten cases, and so on. Take a look at the CISA KEV database or the CISA/FBI most exploited CVEs list -- _most of the issues listed are not memory corruption vulnerabilities_. Instead, we commonly see logic issues like command injection, path traversal, and deserialization bugs, all of which typically have _extremely high exploit reliability_.

## Memory Management (in a nutshell) Part 2

### Memory management and function calling

- [Slides](https://sp23.cs161.org/) and [textbook chapter](https://textbook.cs161.org/memory-safety/x86.html) from Computer Security at Berkeley (CS161)

## Memory Corruption: Stack Smashing

- A [short video](https://www.youtube.com/watch?v=qpyRz5lkRjE) explaining how to write an exploit for a toy application: a C program (compiled and run without any mitigation) where a password is read with `gets()`. By overflowing the `password` variable, execution flow bypass the password check (**stack smashing, code reuse**; no shellcode is injected). It provides an idea of how to determine the correct address values to overwrite on the return address on the stack. Running this toy example requires disabling stack canary.

### Some fundamental papers

- [Smashing the stack for fun and for profit](https://inst.eecs.berkeley.edu/~cs161/fa08/papers/stack_smashing.pdf) "the" reference, written in 1996.
- [Smashing the Stack in the 21st Century](https://thesquareplanet.com/blog/smashing-the-stack-21st-century/) A look from 64-bit architectures (not considering mitigations)
- [SoK: Eternal war in memory](https://www.google.com/search?q=Sok+Eternal+war+in+memory): a 2014 paper that *"systematizes the current knowledge about various protection techniques by setting up a general model for memory corruption attacks"*. Still very interesting (quite complex).
- [ASLR Smack & Laugh Reference](https://www.google.com/search?q=ASLR+Smack+%26+Laugh+Reference): a 2008 paper that discusses many exploitation strategies for circumventing ASLR. Still very interesting (quite complex).

## Defending against Memory Corruption vulns

### Mitigations

- [Compiler Options Hardening Guide for C and C++](https://best.openssf.org/Compiler-Hardening-Guides/Compiler-Options-Hardening-Guide-for-C-and-C++.html)
This document is a guide for compiler and linker options that contribute to delivering reliable and secure code using native (or cross) toolchains for C and C++.
- [Getting the maximum of your C compiler, for security](https://github.com/airbus-seclab/c-compiler-security) This guide is intended to help you determine which flags you should use to compile your C Code using GCC, Clang or MSVC, in order to:
detect the maximum number of bugs or potential security problems; enable security mitigations in the produced binaries.
- [Slides](https://sp23.cs161.org/) and [textbook chapter](https://textbook.cs161.org/memory-safety/mitigations.html) from **Computer Security at Berkeley (CS161)**. Discusses mitigations and corresponding circumventions (slightly) more in depth than in our lectures (heavily based on these slides, though).
- [Slides](https://www.cs.ru.nl/E.Poll/ss/) on memory corruption from **Software Security at Radboud University** (prof. Erik Poll). The final part of the slides mentions many more defenses than those in our lectures. Not in depth, but a broad coverage to have an idea.
- [Use compiler flags for stack protection in GCC and Clang](https://developers.redhat.com/articles/2022/06/02/use-compiler-flags-stack-protection-gcc-and-clang#stack_canary). This article discusses the major stack protection mechanisms in the GNU Compiler Collection (GCC) and Clang, typical attack scenarios, and the compiler's attempts to prevent attacks.

### Software security

- The [Cyber Security Body Of Knowledge](https://www.cybok.org/knowledgebase1_1/) has several high-level documents on many topics in Cybersecurity. Those on _"Software Security"_ and on _"Secure Software Lifecycle"_ may be interesting.
- The [Software Security](http://www.cs.ru.nl/~erikpoll/ss/) course at Radboud University (prof. Erik Poll) has lot of very interesting material.

## Appendix - Reverse engineering

This topic is out of scope. These links may be useful for grasping an idea of how to analyze the internals and memory layout of an existing program or device.

- [A curated list of reverse engineering resources](https://github.com/wtsxDev/reverse-engineering)
- [How to Use Ghidra to Reverse Engineer Malware](https://www.varonis.com/blog/how-to-use-ghidra)  There are numerous tools freely available to cybersecurity professionals to assist in analyzing malware. Ghidra was first released a couple of years ago and has proved to be relatively popular due to it being a free tool that can be used to disassemble malware. 
- [IDA disassembler](https://hex-rays.com/ida-free/) Many tutorials out there.
- [I Hacked into my Son's Baby Monitor, for Safety](https://www.youtube.com/watch?v=qWzXYbCH3Ls&list=PLc7W4b0WHTAWUjgX-q3067wbkPZQSDsn0&index=7) Nice video, part of a longer playlist devoted to reverse engineering.
- [Frida](https://frida.re/docs/home/) Dynamic code instrumentation toolkit. It lets you inject snippets of JavaScript or your own library into native apps on Windows, macOS, GNU/Linux, iOS, watchOS, tvOS, Android, FreeBSD, and QNX. Frida also provides you with some simple tools built on top of the Frida API. These can be used as-is, tweaked to your needs, or serve as examples of how to use the API.
