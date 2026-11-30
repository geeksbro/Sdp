# Installazione e uso sul nuovo MacBook

Questa guida presuppone la futura pubblicazione privata e l’accesso autorizzato. Prima della pubblicazione si può usare lo ZIP locale per ripetere i controlli documentali senza storia Git.

1. Apri Terminale e verifica `git --version`. Se Git manca, usa una distribuzione dalla [guida ufficiale Git per macOS](https://git-scm.com/install/mac). SDP usa Git per il clone e la verifica delle adozioni.
2. Dopo la pubblicazione, verifica l’accesso GitHub con l’account autorizzato al repository privato. Con GitHub CLI installata, usa i comandi sotto. Lascia al browser il login e al client la gestione delle credenziali. Usa la destinazione confermata nel mandato di rilascio. [Login GitHub CLI](https://cli.github.com/manual/gh_auth_login) · [Clone GitHub CLI](https://cli.github.com/manual/gh_repo_clone)

```sh
gh auth login --hostname github.com --web --git-protocol https
gh auth status --hostname github.com
gh repo clone geeksbro/Sdp
cd Sdp
git status --short
```

3. Verifica Python. Se serve installarlo, scegli una versione supportata per il Mac dal sito ufficiale. Poi esegui la suite. [Python per macOS](https://www.python.org/downloads/macos/)

```sh
python3 --version
python3 tools/validate_foundation.py
```

4. Apri la cartella SDP in Codex per consultarla. Da terminale, se configurati, puoi avviare `codex` o `claude` dalla radice. Per un progetto prodotto apri invece la sua radice e usa il riferimento relativo al clone SDP. [Configurazione dei due agenti](INTEGRAZIONE.md)
5. Registra nel progetto il commit o manifest adottato e le decisioni applicabili. Confronta DEC-047 e l’esito «Adozioni» con il [manifest](../release/MANIFEST.json). Registra il mandato umano e segui il [Quick Start](QUICK-START.md) per iniziare P00.
6. Riporta Windows/macOS, versione esatta di Python, commit SDP, esiti e codice di uscita nel registro del progetto. Un’esecuzione completa su questo Mac è il riscontro della piattaforma effettiva.

Xcode serve a progetti che usano la toolchain Apple. I controlli della Foundation richiedono Python e i documenti. Il clone e la verifica della storia richiedono Git.
