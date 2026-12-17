# Access Control - Resources

## Access Control: O.S.

- [How can a process read the memory of another process?](https://chatgpt.com/share/67c82d15-8564-800a-8962-784a9ec5407e) ChatGPT conversation (code not checked for correctness, but the answer is ok).

### Accounts and Groups

How a process can change its account?
    
- [Linux system calls](https://man7.org/linux/man-pages/man2/setuid.2.html) 

    - [setuid system call](https://man7.org/linux/man-pages/man2/setuid.2.html)

- [Windows Security and Identity API](https://learn.microsoft.com/en-us/windows/win32/api/_security/) 

    - [ImpersonateLoggedOnUser](https://learn.microsoft.com/en-us/windows/win32/api/securitybaseapi/nf-securitybaseapi-impersonateloggedonuser) 

Selected chats from ChatGPT (Linux and Windows):

- [Where are accounts defined?](https://chat.openai.com/share/bc58760b-d533-4061-a8a8-bad1c7faa85c)
- [Which are the predefined account groups?](https://chat.openai.com/share/2cd7796e-d0e7-49c6-bbd0-61e29f7b2ecf)

## ACL Examples: Linux, Windows

### Linux

- [Baeldung Linux Guides](https://www.baeldung.com/linux/)

     - [Setting Permissions with chown and chmod](https://www.baeldung.com/linux/chown-chmod-permissions)
     - [An introduction to Linux Access Control Lists (ACLs)](https://www.redhat.com/en/blog/linux-access-control-lists)
     - [User management](https://documentation.ubuntu.com/server/how-to/security/user-management/index.html)

### Windows

- [Windows security documentation](https://learn.microsoft.com/en-us/windows/security/)

    - [Access Control Overview](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/access-control) 

## Accounts vs Principals

### Android

- [Permissions on Android](https://developer.android.com/guide/topics/permissions/overview)

## Principle of Complete Mediation

-  [Knowledgebase – CyBOK v1.1](https://www.cybok.org/knowledgebase1_1/).

    - "_Authentication, Authorisation & Accountability, Section 3 - Authorization_". A general, high-level discussion of the many flavors and facets of access control.

## Temporary Privilege Elevation

### Linux

- [Linux Setuid Programs and Their User IDs](https://www.baeldung.com/linux/setuid-and-user-ids)
- [Sudo Command in Linux](https://www.baeldung.com/linux/sudo-command)

### Windows

- [User Account Control Overview](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/)
- [Windows development environment](https://learn.microsoft.com/en-us/windows/dev-environment/) 

    - [Sudo for Windows](https://learn.microsoft.com/en-us/windows/sudo/)

## Active Directory and LDAP

- [Windows Server documentation](https://learn.microsoft.com/en-us/windows-server/)

    - [Active Directory Domain Services Overview](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/virtual-dc/active-directory-domain-services-overview)

From other sources:

- [An Introduction to Manual Active Directory Querying with Dsquery and Ldapsearch](https://posts.specterops.io/an-introduction-to-manual-active-directory-querying-with-dsquery-and-ldapsearch-84943c13d7eb) SpecterOps.
- [What is lightweight directory access protocol (LDAP) authentication?](https://www.redhat.com/en/topics/security/what-is-ldap-authentication) RedHat.
