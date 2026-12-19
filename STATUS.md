# STATUS

Sito didattico del corso di Cybersecurity (MkDocs + Material), pubblicato su
GitHub Pages: https://bartolialberto.github.io/CybersecurityCourse/
Repo: bartolialberto/CybersecurityCourse — branch sorgenti `master`, sito
servito dal branch `gh-pages`.

## Workflow

    git add -A && git commit -m "..." && git push      # sorgenti
    mkdocs gh-deploy                                   # pubblicazione

Le due cose sono indipendenti: `gh-deploy` ricostruisce e spinge `gh-pages`,
non committa i sorgenti. `mkdocs build --strict` deve restare pulito.

## Stato al 17 dicembre 2026

- Sorgenti sotto controllo di versione (primo commit 2026-12-17; prima il
  repo aveva solo `gh-pages`). `site/` e `.idea/` esclusi da `.gitignore`.
- Pagina "Recent updates" + feed RSS/JSON, generati dalla storia git tramite
  `hooks/recent_changes.py` e il plugin `rss`. Fuso orario Europe/Rome.
- Struttura di `docs/` allineata alle slide di `Cybersecurity/2026`, con la
  logica del sito di Reti di Calcolatori: un argomento per mazzo di slide,
  nell'ordine dei pptx, e un `.pages` per cartella che ordina le pagine
  secondo le sezioni del mazzo.
- Numerazione e ordine stanno nei `.pages`, non nei nomi di cartella: gli URL
  restano stabili quando si riordina. Non rinominare le cartelle.
- Sezioni *dentro* le pagine di risorse allineate ai nomi delle sezioni dei
  pptx (come `Approfondimenti.md` nel sito di Reti), per tutti gli argomenti.
  Criterio: `##` = sezione del mazzo, nell'ordine del mazzo, solo se c'è
  materiale; temi più fini in `###`; i testi si spostano senza modificarli.
  Il mazzo 800 non ha sezioni PowerPoint: i nomi sono quelli delle slide
  divisorie, uguali a quelli in `Topics.md`.

## Modifiche del 19 dicembre 2026

- Rimosso il plugin `autolinks`: i 14 link che ne dipendevano (in 11 pagine)
  ora sono percorsi relativi al file che li contiene.
  `hooks/recent_changes.py` scrive link relativi alla pagina che ospita
  l'elenco. I nuovi link vanno scritti relativi al file.

- Stile grafico allineato al sito di Reti di Calcolatori (`docs/css/custom.css`,
  `docs/js/link-cards.js`, `docs/js/reset-nav.js`), ma con un solo schema
  scuro a grigi neutri invece del chiaro/scuro: niente pulsante di cambio
  tema. I colori stanno tutti nelle variabili in cima a `custom.css`.
  `link-cards.js` si aggancia a `document$` perché il sito usa
  `navigation.instant`.
- Home page a schede (`<details class="card" markdown>` in una griglia a una
  colonna), come nel sito di Reti. Il menu contiene solo Home e i 13
  argomenti: il `.pages` della radice non ha più `...`, quindi le altre
  pagine (Topics, Recent updates, Test, Labs, Student Projects, ChatGPT,
  AI Publishing) restano pubblicate agli stessi URL ma si raggiungono dalle
  schede. Una nuova pagina fuori dagli argomenti va collegata da una scheda.
  `list - material.md` non è collegata da nessuna parte.
- `Topics.md` a schede, come la pagina Argomenti del sito di Reti: titoli `##`
  = gruppi del menu, una scheda `<details class="topic" markdown>` per ogni
  pptx di `Cybersecurity/2026`. Ogni scheda: riassunto (5 punti, scritto
  dalle slide), sezioni del mazzo con numero di slide e link alla sezione
  omonima delle pagine di risorse, form di "Tests and open questions".
  La prima scheda di ogni gruppo elenca le pagine di risorse del gruppo.
  Il mazzo 800 non ha sezioni PowerPoint: le sezioni sono le slide divisorie.
  La pagina ora si modifica a mano.

## Da fare

- Rivedere le collocazioni e i punti aperti elencati in `TOCHECK.md`.
- In `docs/AI Publishing/.pages` solo `AI Publishing.md` è in navigazione; le
  altre tre pagine si raggiungono dai link interni.

## Ambiente

`mkdocs` gira solo con il Python 3.11 in
`%LOCALAPPDATA%\Programs\Python\Python311`; il `python` sul PATH è il 3.15 e
non ha mkdocs. Su un'altra macchina: `pip install -r requirements.txt`.
