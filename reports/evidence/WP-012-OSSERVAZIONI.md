# Osservazioni OBS-020 e OBS-021

## OBS-020

La [richiesta editoriale WP-011](WP-011-OBS-020.md) rimane pendente. P01 conserva le identità adottate. Per P03 L08 identifica la specifica versione oggetto, mentre L27 lega la baseline documentale a una verifica futura, senza attestare esecuzione, prova o risultato. [Matrice](../../protocols/p03/INTEGRAZIONE.md)

## OBS-021

Nel [Flow storico dei turni](../../artifacts/experience/examples/turni/FLOW.md), ST-LIST descrive dati presenti nella vista e INT-EMPTY parte dallo stesso stato quando l’accertamento produce assenza. La guardia non specifica esplicitamente se si riferisce ai dati già resi o a una lettura successiva. P03 preserva il testo storico e distingue la rappresentazione precedente dall’evento e dalla nuova evidenza.

| Fase | Istanza documentale utile a WP-014 |
| --- | --- |
| Prima | La vista mostra il precedente insieme disponibile, con provenienza e versione della lettura |
| Evento | Termina una nuova lettura. Il suo risultato è riferito al contesto di richiesta |
| Rivalutazione | L’ultima lettura pertinente ha esito certo, nessun turno disponibile. Un risultato tardivo non pertinente, un errore o un dato parziale non dimostrano il vuoto |
| Effetto | Pubblicare vista vuota, senza trasformare il riposo esplicito in assenza. Conservare identità e dati già confermati |
| Dopo | Stato vuoto per assenza accertata, oppure dati precedenti e feedback appropriato in caso di esito inconcludente |

In WP-014 esercitare quattro possibilità con dati fittizi, mantenendo contesto/ordine delle richieste. Lettura pertinente vuota, risposta precedente tardiva dopo un dato attuale, riposo esplicito e lettura fallita. Rilevare un eventuale passaggio a vuoto non sostenuto. WP-012 esercita la distinzione nel contratto A e nelle sue verifiche strutturali. L’esecuzione di una verifica integrata rimane di competenza del mandato pertinente.
