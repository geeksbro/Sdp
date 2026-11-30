# Inventario preliminare per Foundation Validation

Questo inventario è una consegna WP-007 per un eventuale mandato WP-008. Le prove indicate come da svolgere richiedono mandato, versioni e attori identificati nel lavoro futuro. L’inventario stesso non modifica le fonti.

| Componente | Dipendenze e interfacce | Verifiche future |
| --- | --- | --- |
| [Master Protocol](../../MASTER-PROTOCOL.md) e [registro](../../DECISIONS.md) | Autorità, mandato, indipendenza, flussi di revisione, eccezioni, modifiche e proof policy | Confronto semantico MP-01–12 delle discipline subordinate e verifica di deleghe effettive per perimetro |
| [Protocol Standard e template](../../protocols/PROTOCOL-STANDARD.md) | Ruoli, O/C/F, sezioni, criteri, prove, identificativi e classificazione dei cambi | Ripetere la checklist su P90, P91 e P00, incluso il confine fra condizione falsa e requisito accertato mancante |
| [Lifecycle](../../lifecycle/LIFECYCLE.md) | Tre cicli, 13 stati, 29 transizioni, 34 guardie, sequenze concorrenti e restrizioni | Controllo su istanze multiple e race fra revoca, aggiornamento di versione e decisione. Verifica di attese, rientri, annullamenti e riprese con più cause |
| [Quality Gate System](../../quality/QUALITY-GATE-SYSTEM.md) | Catalogo di 15 categorie, 7 AG, applicabilità, copertura separata, 16 coppie transizione–guardia | Confrontare prescrizioni, prove e insieme dei controlli. Provare gate discordanti, scadenze e tentativi di copertura senza atto. Verificare la coerenza semantica dei metodi |
| [Evidence & Traceability System](../../evidence/EVIDENCE-TRACEABILITY-SYSTEM.md) | 27 relazioni, identità, template, rettifiche, snapshot, accesso e handoff | Tracce bidirezionali più ampie, con fonti offline o riservate. Verificare custodia, integrità, accessibilità, pertinenza e confronto del quadro in presenza di modifiche |
| [P00 e G0](../../protocols/p00/INDEX.md) | Primo percorso operativo, revisione e approvazione obbligatorie, vincoli indipendenti dalla piattaforma | Dopo eventuale adozione ed esplicito mandato, prova end-to-end con agenti distinti, PO e AP idonei e un problema reale o opportunamente anonimizzato. Valutare gli artefatti sul merito oltre alla struttura |

## Invarianti trasversali da riesaminare

1. Mandato corrente per ciascuna operazione, anche dopo un esito positivo. L’autorizzazione umana, l’inizio e la chiusura sono atti con riferimenti distinti.
2. Versione e identità immutabili nel giudizio, confronto con il quadro immediatamente prima dell’effetto, rivalutazione se cambia una premessa.
3. Guardie obbligatorie allineate alle fonti, incluse completezza dell’insieme e assenza di cause irrisolte. Copertura di una causa ed esito storico mantengono identità diverse.
4. Ruoli e indipendenza accertati sul contenuto realmente valutato, con atti umani cui fanno capo approvazione, eccezione e mandato.
5. Continuità per ordine, ragioni, riscontri, cause, restrizioni e versioni anche quando cambia strumento, dispositivo o agente.

## Limiti e rischi

- I quattro validatori controllano proiezioni documentali e scenari. Le premesse fornite in fixture non provano veridicità, identità, accessi, qualità dei criteri, autenticità degli atti o concorrenza effettiva. Serve riesame umano delle equivalenze semantiche e delle condizioni di autorità.
- Copiare un GR da un’altra versione, sostituire la baseline rendendo i riferimenti ambigui, omettere un controllo o far apparire la stessa persona come due ruoli sono possibili aggiramenti da esercitare con prove osservabili. Rivedere accesso del Reviewer a prove riservate e idoneità del ricevente in un handoff.
- Ripetere le suite e Quick Start su Windows e nuovo Mac con Python 3.10+ e libreria standard. Verificare UTF-8, percorsi relativi, case sensitivity, ancore, ZIP estratto e hash. Xcode serve solo a lavori iOS che lo richiedano. L’esercizio P00 qui è documentale.
- Prima di pubblicare verificare baseline e approvazione finale, cronologia e metadati per informazioni sensibili, diritti dei materiali, inventario e integrità del pacchetto, istruzioni di ripetizione da un clone pulito e destinazione/versione approvate esplicitamente dal PO. Lavori su remoti, push e release dipendono da autorizzazione separata secondo DEC-041.
