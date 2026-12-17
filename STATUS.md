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

## Da fare

- Allineare le sezioni *dentro* le pagine di risorse ai nomi delle sezioni dei
  pptx (come `Approfondimenti.md` nel sito di Reti). Scelta editoriale: quale
  riferimento va sotto quale sezione. Non ancora fatta per nessun argomento.
- `Threat Model` (mazzo 350) non ha cartella: manca il materiale. Compare in
  `Topics.md`.
- `docs/list - material.md` è un elenco di link senza titolo; valutare se
  escluderlo da feed e navigazione.
- In `docs/AI Publishing/.pages` solo `AI Publishing.md` è in navigazione; le
  altre tre pagine si raggiungono dai link interni.

## Ambiente

`mkdocs` gira solo con il Python 3.11 in
`%LOCALAPPDATA%\Programs\Python\Python311`; il `python` sul PATH è il 3.15 e
non ha mkdocs. Su un'altra macchina: `pip install -r requirements.txt`.
