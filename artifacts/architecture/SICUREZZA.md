# Profilo di sicurezza e riservatezza

Integrare i controlli in componenti, contratti, entità, migrazioni e qualità. Fissare attori, beni, confini di fiducia e passaggi fra autorità. Usare un modello di minacce proporzionato a esposizione, gravità, persistenza, integrazioni e possibilità di recupero. Documentare ipotesi e responsabilità. Per un’app locale concentrarsi su accesso, trattamento dei dati sul dispositivo e recupero. Per più ruoli e confini descrivere percorsi di dati e autorizzazioni distinti.

| Tema | Elementi da accertare in progettazione |
| --- | --- |
| Autenticazione e autorizzazione | Ambito per ruolo, identità e prova richiesta. Privilegio minimo, negazione sicura, separazione delle operazioni. Distinguere identità tecnica e di utente |
| Input e dipendenze | Dati consentiti, provenienza, criteri di validazione, contesti di fiducia, aggiornamento e rilevanza degli accordi esterni |
| Credenziali e segreti | Custodia e accesso delimitati, ciclo di vita, revoca e modalità per evitare inclusione in configurazioni condivise, log, sorgenti e backup |
| Protezione e minimizzazione | Classificazione, scopo, campi ammessi, protezioni, durata, rimozione e responsabilità. Conservare limiti di trattamenti e prove |
| Eventi e osservabilità | Distinguere dati di audit e dati del prodotto. Registrare perimetro e accesso, evitare esposizione di dati non necessari e segreti |
| Backup, conservazione, cancellazione e recupero | Confini e autorità, eventuali limiti di persistenza dell’ambiente, verifiche previste e condizioni residue |

Collegare rischi, mitigazioni progettate, implementazioni autorizzate e verifiche effettive come dati distinti. Ispezione e threat model documentale non attestano sicurezza operativa. Aspetti legali o certificazioni richiedono fonti e valutazioni competenti. Un’informazione classificata può usare riferimenti riservati con custodia secondo ETS. [Fattibilità](FATTIBILITA.md)
