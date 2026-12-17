# TOCHECK

Punti da verificare dopo l'allineamento delle pagine alle sezioni delle slide
2026 (17 dicembre 2026). Cancellare le voci man mano che vengono decise.
I percorsi sono relativi a `docs/`.

## 1. Materiale che non ha posto nelle slide

Non corrisponde a nessuna sezione del mazzo dell'argomento in cui si trova.

- [ ] **IDOR** (`Vulnerabilities/Vulnerability - Case studies.md`): non compare in
  nessun mazzo. Sta dopo le sezioni delle slide.
- [ ] **Windows Cloud Minifilter** (stessa pagina): come sopra. Valutare se
  spostarlo sotto "Not discussed in any lecture".
- [ ] **EPSS / Exploitation Prediction**
  (`Vulnerabilities/Resources - Vulnerability Management.md`): la pagina stessa
  lo dichiara fuori dal corso. Sta in fondo.
- [ ] **Initial Access: Valid Accounts** (`Attack Techniques/Initial Access.md`):
  nessuna sezione nel mazzo 320; il tema è nel mazzo 520. Spostare in Passwords?
- [ ] **AI Agents** (`Vulnerabilities/Resources - Vulnerability Management.md`):
  sta sotto "Zero-days" perché era già lì, ma parla di prompt injection.
- [ ] **Discovery / BloodHound** (`Lateral Movement/AD Attack Paths.md`): nessuna
  sezione propria nel mazzo 650. Messo sotto "Advanced Lateral Movement".
- [ ] **Fundamental Issues** (`Vulnerabilities/Resources - Vulnerability
  Fundamentals.md`): saggi generali, messi sotto "Cybersecurity Testing
  Fundamentals". È la corrispondenza più debole.

## 2. Materiale che appartiene a un altro argomento

Lasciato dov'era; spostarlo cambia la pagina a cui portano i link esistenti.

- [ ] **Persistence and Privilege Escalation**, con web shell e DLL abuse
  (`Malware/Execution and other tactics.md`): è nel mazzo 320. Proposta: nuova
  pagina in Attack Techniques.
- [ ] **Active Directory and LDAP** (`Access Control/Resources - Access
  Control.md`): è nel mazzo 600. Proposta: spostare in Authentication - NTLM
  Kerberos, che ora la richiama con un link.
- [ ] **Catalogo KEV** (`Vulnerabilities/Resources - Vulnerability
  Management.md`, sotto EPSS): è nel mazzo 900. Proposta: spostare in
  "Understanding CVE" della pagina Intro.

## 3. Collocazioni da confermare

- [ ] **Passwords**: dizionari e password compromesse sotto "Online Guessing";
  password policy e riuso sotto "Guessing Attacks Today".
- [ ] **MFA**: la vecchia sezione "MFA attacks" è divisa fra OTP, Push
  Notifications e "MFA: Limitations".
- [ ] **Authentication**: "Where does a service account store its password?" sotto
  "Kerberos".
- [ ] **MITRE ATT&CK**: EuRepoC sotto "Attack motivations", separato dalle altre
  statistiche.
- [ ] **Malware - Case studies**: ransomware, esfiltrazione e sorveglianza sotto
  "Infection Chains".
- [ ] **Access Control**: CyBOK sotto "Principle of Complete Mediation".
- [ ] **Detection**: gli esempi di regole sotto "IoC Distribution"; alternativa
  "Attack Detection: SIEM" (pagina SIEM).
- [ ] **Memory Corruption**: "Abandon C and C++!" all'inizio; alternativa
  "Defending against Memory Corruption vulns".

## 4. Testi da correggere

- [ ] `Attack Techniques/Initial Access.md`, "Supply Chain Compromise - Analyses":
  l'ultima voce (dipendente Yandex) finisce con "and", a frase incompleta.
- [ ] `Attack Techniques/Initial Access.md`, inizio di "Phishing": "Just two
  resources (I am not even trying to provide a link to relevant incidents...)"
  ora è seguito da sette incidenti.
- [ ] `Passwords/Passwords.md`, "Password reuse": rimanda a "the Appendix of this
  page", che non esiste.
- [ ] `Malware/Execution and other tactics.md`, "Web shells": il "Joint report" è
  detto "mentioned above", ma è citato nella pagina Case studies.
- [ ] `Economics and Defense/Major Incidents - Resources.md`: Midnight Blizzard è
  detto "mentioned above", ma è citato nella pagina Defense.
- [ ] `Authentication - NTLM Kerberos/Authentication - Windows.md`, "NTLM Relay":
  rimanda ad `AD Labs and Tools.md`, ma la sezione "Relaying" è in
  `AD Attack Paths.md`.
- [ ] `Detection/Evasion.md`, "Qilin EDR killer": il link "spreadsheet" ora apre il
  foglio "Mapping of incidents". Verificare che il report Qilin sia lì.

## 5. Sezioni delle slide senza materiale

- [ ] **Threat Model** (mazzo 350): l'intero argomento non ha una cartella.
- [ ] **Access Control in Organizations** (mazzo 600), **Practical remarks on
  private key crypto** e **Kerberos Preliminaries** (mazzo 620).

## 6. Pagine non toccate

Non seguono le sezioni delle slide, per scelta: Evasion (fuori programma), AD
Labs and Tools e le pagine Hacking (laboratorio), Memory Corruption - Case
studies (ordinata per difficoltà), Major Incidents (appendice), pagine "Extra".

- [ ] `list - material.md`: elenco di link senza titolo. Escluderlo dalla
  navigazione e dal feed?
