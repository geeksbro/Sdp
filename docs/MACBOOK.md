# Installazione di SDP sul nuovo MacBook

## Git, GitHub e Python

1. Apri Terminale. Controlla `git --version`; per installarlo usa la [guida Git per macOS](https://git-scm.com/install/mac). Controlla `gh --version`; se manca, usa le istruzioni [GitHub CLI](https://cli.github.com/).
2. Verifica `python3 --version`. Installa Python 3.10+ per il Mac se manca. La suite usa la libreria standard. [Python per macOS](https://www.python.org/downloads/macos/)
3. Usa il tuo account con accesso a `geeksbro/Sdp`. GitHub CLI può delegare il login al browser e configurare Git per HTTPS. [Login](https://cli.github.com/manual/gh_auth_login) · [Configurazione Git](https://cli.github.com/manual/gh_auth_setup-git)

```sh
gh auth login --hostname github.com --web --git-protocol https
gh auth status --hostname github.com
gh auth setup-git
gh repo view geeksbro/Sdp --json nameWithOwner,visibility
gh repo clone geeksbro/Sdp
cd Sdp
git rev-parse --is-shallow-repository
```

Per SDP il clone completo serve a verificare commit, manifest, adozioni e tag. Xcode e gli SDK del prodotto seguono la toolchain del progetto, per esempio per compilare una futura app Apple.

## Consultare e verificare la versione

Oggi la release disponibile è `v0.1.0`. Puoi usare `git switch --detach v0.1.0` e `python3 tools/validate_foundation.py`. I comandi per v0.2.0 seguenti diventano utilizzabili dopo pubblicazione e copertura del tuo accesso. Controlla che il commit coincida con quello comunicato nell’approvazione della release e conserva il riscontro.

```sh
gh release view v0.2.0 --repo geeksbro/Sdp
git fetch --tags origin
git switch --detach v0.2.0
git rev-parse 'v0.2.0^{commit}'
git status --short
python3 tools/validate_v020.py --require-git --json
```

Consulta gli esiti e il codice di uscita. Annota modello Mac, macOS, versione esatta di Python, commit e sezioni osservate. Per il pacchetto di revisione locale senza Git usa la [modalità archivio](VALIDAZIONE-v0.2.0-CANDIDATO.md), che indica le prove non esercitabili.

## Adottarla in un prodotto

1. Apri la radice del nuovo progetto nell'app Codex o via `codex`. In Claude Code avvia `claude`; se usi `CLAUDE.md` punta all’`AGENTS.md` del progetto. Entrambi devono poter leggere l’indice e la copia SDP autorizzata. [Configurazione](AGENTI.md)
2. Registra atto di adozione, commit o digest, copia relativa, mandato P00 e assegnazioni nella radice del prodotto secondo la [guida di integrazione](INTEGRAZIONE.md).
3. Avvia P00 con l’idea e il titolo efficace. Raccogli informazioni, fissa Vision e G-000, sottoponi a revisione e adozione umana. Nei mandati successivi prepara PRD con P01, Flow/DS con P02, TRD/Data con P03 e Plan con P04. [Quick Start](QUICK-START.md) · [Indice](PROTOCOLLI-v0.2.0.md)
4. Per un’unità futura prepara dossier, versione, DoR, scope, prove, rischio ed eventuali prerequisiti. Verifica atto, titolarità e stop. G-004 chiude il giudizio sul piano; l’avvio di un’unità richiede il titolo pertinente. [Dossier](../artifacts/planning/TEMPLATE-DOSSIER.md)
5. Quando cambiano requisiti o persona, conserva esiti precedenti, valuta L17/L27 e consegna lo snapshot con le premesse correnti. Fermati sull’operazione coinvolta se autorità, condizioni, accesso o prove sono irrisolti. [Cambi e handoff](INTEGRAZIONE.md#cambi-e-handoff)
