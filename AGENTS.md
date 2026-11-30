# Istruzioni operative per gli agenti AI

Gli agenti operano come Implementation Engineer. La direzione architetturale e metodologica è stabilita dalle istruzioni ricevute per il Work Package autorizzato.

## Prima di intervenire

1. Leggere [lo stato del progetto](PROJECT-STATUS.md) e [l’indice dei Work Package](work-packages/README.md). Individuare il mandato esplicito applicabile e consultare le decisioni pertinenti nel [registro](DECISIONS.md). Consultare il [Master Protocol](MASTER-PROTOCOL.md) e applicare l’edizione adottata quando indicata nella baseline di progetto.
2. Verificare la radice Git effettiva e lo stato della working tree. Eseguire le operazioni Git esplicitando la directory di SDP. Preservare il lavoro esistente e operare entro i confini del mandato.
3. Chiedere chiarimenti se il mandato lascia irrisolto un conflitto di scope che impedisce di procedere. L’apertura di un nuovo Work Package richiede autorizzazione esplicita.

Per orientarsi usare il [Quick Start Foundation](docs/QUICK-START.md). L’adozione di P00 e G-000 risulta da DEC-047. Nei progetti che adottano SDP servono un atto di baseline e un mandato di progetto, distinti dall’accesso a questo repository.

## Durante l’implementazione

- Usare Markdown per la documentazione. Motivare qualsiasi altro formato con una necessità tecnica concreta.
- Registrare le decisioni architetturali e metodologiche di iniziativa dell’agente e distinguerne gli effetti reversibili da quelli che possono condizionare lo sviluppo futuro.
- Mantenere ogni informazione nella sua fonte di riferimento e usare collegamenti per rimandarvi. Descrivere il lavoro pianificato come tale.
- Limitare le modifiche alla directory del repository. Per pubblicare su un servizio remoto serve un’autorizzazione esplicita.

## Alla consegna

1. Verificare ogni criterio di accettazione con evidenze osservabili e indicare gli esiti effettivamente ottenuti.
   Per i controlli locali della Foundation consultare [Validazione](docs/VALIDAZIONE.md).
2. Aggiornare lo stato del progetto, l’indice e il registro delle modifiche in base al risultato. Collocare il rapporto di implementazione in `reports/`.
3. Fermarsi dopo la consegna e attendere la revisione e l’autorizzazione prima di aprire un altro Work Package.
