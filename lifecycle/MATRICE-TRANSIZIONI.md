# Matrice delle transizioni consentite

Ogni cella indica gli ID consultabili dal relativo stato. L’ammissibilità della singola riga dipende dalle guardie, dalle evidenze e dall’autorità. `NEW` identifica la nuova istanza documentata. `—` indica assenza di una transizione definita. [Catalogo autorevole](TRANSIZIONI.md)

## Mandato

| Origine | M0 | M1 | M2 | M3 |
| --- | --- | --- | --- | --- |
| NEW | TM00 | — | — | — |
| M0 | — | TM01 | — | TM05 |
| M1 | — | — | TM02 | TM04,TM06 |
| M2 | — | TM03 | — | TM04,TM06 |
| M3 | — | — | — | — |

## Esecuzione

| Origine | E0 | E1 | E2 | E3 | E4 | E5 | E6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NEW | TE00 | — | — | — | — | — | — |
| E0 | TE16,TE17 | TE01 | — | — | — | TE14 | — |
| E1 | — | TE15,TE16,TE17 | TE02 | — | — | TE14 | — |
| E2 | — | TE15 | TE16,TE17 | TE03 | TE04 | TE05,TE14 | — |
| E3 | — | TE06,TE15 | — | TE16,TE17 | TE07 | TE08,TE14 | — |
| E4 | — | TE15 | — | — | TE10,TE16,TE17 | TE09,TE11,TE14 | — |
| E5 | — | TE15 | — | — | — | TE14,TE16,TE17 | TE12,TE13 |
| E6 | — | — | — | — | — | — | — |

## Impedimento

| Origine | I0 | I1 |
| --- | --- | --- |
| NEW | TI01 | — |
| I0 | TI04 | TI02,TI03 |
| I1 | — | — |
