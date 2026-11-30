# Identità e risoluzione dei riferimenti

## Chiave canonica

Un riferimento interscambiabile ha forma `namespace::id[@revisione]`. Il namespace è l’autorità documentale dichiarata, ad esempio un progetto o un protocollo nella sua baseline. L’ID locale è quello assegnato dalla fonte. La revisione è richiesta quando una decisione usa un contenuto versionato, inclusi criteri e fonti. I record di evento immutabili possono usare un ID autonomo privo di suffisso. La location è separata dalla chiave e può cambiare mantenendo un riscontro storico.

I nomi scambiabili usano lettere ASCII, cifre, punto, trattino, barra o underscore, con `+` ammesso nella revisione. `::` e `@` sono delimitatori. L’ortografia è stabile. Per portabilità gli autori MUST evitare collisioni tra nomi che differiscono solo per maiuscole o normalizzazione del percorso. Un namespace condiviso MUST avere titolarità dichiarata. Chi risolve il riferimento usa namespace, ID e revisione esatti. Se identifica più oggetti incompatibili, MUST sospendere il giudizio che ne dipende e chiedere alla fonte una correzione collegata. Gli ID ritirati rimangono riservati. Una mappatura di migrazione esplicita collega eventuali alias e conserva il precedente significato.

| Classe | Convenzione o riuso |
| --- | --- |
| Fonte e requisito | Edizione esatta del documento o record di adozione. Usare ID esistenti MP, PS, LC, QG e ID locali della fonte. Per un requisito che ne è privo si può assegnare REQ-nnn nell’autorità titolare |
| Criterio | Conservare CA-nn e ID di progetto, qualificati con la fonte e la sua edizione |
| Artefatto e sua versione | ART-nnn o chiave esistente, più revisione immutabile. Un percorso o il nome «ultimo» da soli non selezionano la revisione |
| Evidenza, verifica e risultato | EV-nn esistente o EV-nnn. Usare VFY-nnn e VR-nnn se l’autorità del registro non ha già assegnato un ID. Un CHK identifica un controllo definito, non la sua esecuzione |
| Gate | Riferire G, CHK e GR alle identità e versioni previste da QG |
| Revisione, approvazione, decisione | Riusare ID e riferimenti degli atti. Possibili REV-nnn, APP-nnn e DC-nnn. La fase E e l’ID TE identificano il modello, non il record di transizione |
| Non conformità, regressione e impedimento | Rilievo NC-nnn o ID esistente. Una regressione collega requisito e risultati prima/dopo. Per l’istanza I usare l’identità assegnata dal lifecycle |
| Eccezione, deroga e rischio | Riusare il record di atto o assegnare EX-nnn, W-nnn e RR-nnn. Rischio stimato, accettazione del rischio, deroga e accettazione per passaggio conservano ambiti propri |
| Relazione e quadro | TL-nnn per relazione, SNAP-nnn per quadro. ID esistente ammesso se registra gli stessi dati e la provenienza |

Un commit e un percorso relativo, un blob, una versione pubblicata o un identificativo riservato con custode sono possibili riferimenti a contenuti fissati. Un hash può consentire il confronto dei byte con un valore atteso noto. Autore, autorizzazione, pertinenza e correttezza richiedono riscontri propri. Le chiavi logiche e i riferimenti alla custodia restano utilizzabili da Windows e macOS. [Tracce](RELATIONS.md) · [Validità](HISTORY-IMPACT.md)
