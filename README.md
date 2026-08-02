# Il divario retributivo di genere come metrica

Analisi riproducibile su dati Eurostat: che cosa misura davvero il divario retributivo di genere in forma non corretta, e perché un valore basso non è di per sé una buona notizia.

**Cristoforo Trovato** — agosto 2026

---

## Il risultato in una riga

L'Italia riporta il terzo divario retributivo più basso d'Europa (3,3%) e il tasso di occupazione femminile più basso del campione (56 donne su 100 fra i 20 e i 64 anni). L'associazione fra i due esiste nei dati, **ma è più fragile di quanto il primo numero suggerisca** — e questo repository riporta la fragilità con lo stesso rilievo del risultato.

## Perché è costruito così

Il metodo conta quanto il risultato. Questa analisi:

- **pre-registra ipotesi e soglie** in un documento datato, scritto prima di eseguire il codice (`00_PREREGISTRAZIONE.md`);
- **applica le soglie senza spostarle** dopo aver visto i dati;
- **dichiara la provenienza di ogni cifra** — misurata, da fonte terza o stimata — con URL e data di estrazione;
- **esegue una contro-verifica post-hoc che indebolisce la conclusione**, e la riporta in prima pagina anziché in nota;
- **contiene guardie nel codice** che rifiutano di produrre un risultato riportabile se la numerosità è insufficiente o se l'intervallo di confidenza sfiora lo zero senza segnalazione;
- **riporta le quantità in frequenze naturali** («56 su 100») e non solo in percentuali;
- **dichiara che cosa farebbe cambiare idea a chi scrive.**

## File

| File | Contenuto |
|---|---|
| `00_PREREGISTRAZIONE.md` | Ipotesi, soglie e limiti, scritti prima dell'analisi |
| `NOTA_METODOLOGICA.md` | Il documento da leggere: domanda, metodo, risultato, limiti |
| `analisi_gpg.py` | Analisi riproducibile con provenienza e guardie |
| `risultati.json` | Esiti in formato macchina |
| `dati_appaiati.csv` | Dataset finale, 25 paesi |
| `grafico_divario_occupazione.png` | Grafico con intervallo di confidenza dichiarato nel titolo |

## Riprodurre

```bash
pip install pandas numpy scipy matplotlib
python3 analisi_gpg.py
```

Seme casuale fisso (`20260801`): il bootstrap produce gli stessi valori a ogni esecuzione.

## Dati

Eurostat, estrazione 1 agosto 2026:

- `earn_gr_gpgr2` — divario retributivo di genere in forma non corretta, NACE B-S, 2023
- `lfsi_emp_a` — tasso di occupazione femminile 20-64 anni, 2023

24 valori su 25 sono classificati da Eurostat come provvisori, stimati, con rottura di serie o definizione differente. È riportato nell'analisi.

## Limiti

Analisi ecologica a livello di paese, n = 25, nessun nesso causale dimostrato, effetto di selezione non misurato ma solo compatibile con i dati. L'elenco completo è nella nota metodologica e non è un'appendice: è parte del risultato.
