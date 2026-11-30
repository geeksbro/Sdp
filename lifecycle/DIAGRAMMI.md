# Diagrammi del lifecycle

I diagrammi mostrano la topologia. Le frecce rappresentano le transizioni, comprese quelle che conservano lo stato. Le guardie e i ruoli sono nel [catalogo autorevole](TRANSIZIONI.md). L’impedimento I limita la facoltà di avanzare di E secondo LC-06. Il fermo e la ripresa possono quindi lasciare invariata la fase E.

## Mandato

```mermaid
flowchart LR
    NEW["Nuova istanza"]
    M0["M0 Proposto"]
    M1["M1 Concesso"]
    M2["M2 Sospeso"]
    M3["M3 Cessato"]
    NEW -->|TM00| M0
    M0 -->|TM01| M1
    M1 -->|TM02| M2
    M2 -->|TM03| M1
    M1 -->|TM04,TM06| M3
    M2 -->|TM04,TM06| M3
    M0 -->|TM05| M3
```

## Esecuzione

```mermaid
flowchart LR
    NEW["Nuova istanza"]
    E0["E0 Preparazione"]
    E1["E1 Esecuzione"]
    E2["E2 Verifica"]
    E3["E3 Revisione"]
    E4["E4 Decisione"]
    E5["E5 Chiusura"]
    E6["E6 Conclusa"]
    NEW -->|TE00| E0
    E0 -->|TE01| E1
    E1 -->|TE02| E2
    E2 -->|TE03| E3
    E2 -->|TE04| E4
    E2 -->|TE05,TE14| E5
    E3 -->|TE06,TE15| E1
    E3 -->|TE07| E4
    E3 -->|TE08,TE14| E5
    E4 -->|TE09,TE11,TE14| E5
    E4 -->|TE10,TE16,TE17| E4
    E5 -->|TE12,TE13| E6
    E0 -->|TE14| E5
    E1 -->|TE14| E5
    E5 -->|TE14,TE16,TE17| E5
    E1 -->|TE15,TE16,TE17| E1
    E2 -->|TE15| E1
    E4 -->|TE15| E1
    E5 -->|TE15| E1
    E0 -->|TE16,TE17| E0
    E2 -->|TE16,TE17| E2
    E3 -->|TE16,TE17| E3
```

## Impedimento

```mermaid
flowchart LR
    NEW["Nuova istanza"]
    I0["I0 Aperto"]
    I1["I1 Risolto"]
    NEW -->|TI01| I0
    I0 -->|TI02,TI03| I1
    I0 -->|TI04| I0
```
