# Il divario retributivo di genere come metrica: che cosa misura davvero

**Cristoforo Trovato** — agosto 2026
Dati: Eurostat · Analisi riproducibile: `analisi_gpg.py` · Ipotesi e soglie: `00_PREREGISTRAZIONE.md`

---

## In cinque righe

L'Italia riporta un divario retributivo di genere del **3,3%** — il terzo più basso fra i 25 paesi europei confrontati. L'Islanda ne riporta uno del **9,3%**, quasi tre volte tanto. Ma in Italia lavorano **56 donne su 100** fra i 20 e i 64 anni; in Islanda **82 su 100**.

Il divario non corretto confronta solo chi ha un impiego. Dove meno donne lavorano, il confronto avviene su un gruppo più selezionato — e il numero può migliorare senza che migliori la condizione di nessuno.

**Questa analisi trova un'associazione compatibile con quel meccanismo. E trova anche che l'associazione è più fragile di quanto il primo risultato suggerisca.** Entrambe le cose sono riportate qui con lo stesso rilievo.

---

## 1. La domanda

Un indicatore basso è una buona notizia solo se si sa che cosa entra nel calcolo.

Il divario retributivo di genere in forma non corretta misura la differenza fra la retribuzione oraria media di uomini e donne **fra gli occupati**. Chi non lavora non compare. Se in un paese le donne con retribuzione potenziale più bassa hanno minore probabilità di essere occupate, escono dal campione, e il divario misurato fra le rimanenti si riduce.

**Domanda:** il divario italiano è basso perché le retribuzioni sono più eque, o perché una parte consistente delle donne non entra nel calcolo?

---

## 2. Metodo

L'ipotesi, i criteri e le soglie sono stati scritti **prima** dell'analisi, in un documento separato e datato (`00_PREREGISTRAZIONE.md`). Nessuna soglia è stata modificata dopo aver visto i risultati.

| Elemento | Valore fissato prima |
|---|---|
| Ipotesi H1 | Divario e occupazione femminile positivamente associati fra paesi |
| Statistica principale | Spearman ρ (ordinale, robusta agli estremi) |
| Soglia di supporto | ρ ≥ +0,40 con IC95 interamente sopra lo zero |
| Soglia di rifiuto | ρ ≤ +0,20, oppure IC che include lo zero |
| Numerosità minima | 15 paesi appaiati |
| Confronti multipli | Nessuno: una sola ipotesi, una sola statistica |

Dati: Eurostat `earn_gr_gpgr2` (divario, NACE B-S, 2023) e `lfsi_emp_a` (occupazione femminile 20-64, 2023). Estrazione 1 agosto 2026. 25 paesi con entrambi i valori.

**Dichiarazione di trasparenza.** Chi scrive aveva visto i valori grezzi di Italia e Romania prima di redigere la pre-registrazione. Il test non è quindi pienamente confermativo. È dichiarato nella pre-registrazione e ripetuto qui.

---

## 3. Risultato

**Test principale, secondo le soglie fissate prima:**

| | Valore | IC95 (bootstrap, 10.000 ricampionamenti) |
|---|---|---|
| Spearman ρ | **+0,51** | [+0,09 · +0,75] |
| Pearson r | +0,61 | [+0,35 · +0,81] |

Formalmente: **H1 supportata**. ρ supera la soglia di 0,40 e l'intervallo non contiene lo zero.

### E ora la parte che indebolisce la conclusione

Tre cose vanno lette insieme al risultato, non dopo di esso.

**a) L'intervallo sfiora lo zero.** L'estremo inferiore è +0,09. La soglia formale è superata, ma i dati restano compatibili con un'associazione molto debole. Con 25 paesi, la stima è imprecisa.

**b) Il risultato è guidato da quattro paesi.** Escludendo i paesi sotto il 70% di occupazione femminile — Italia, Romania, Spagna, Croazia — la correlazione scende a **ρ = +0,22, IC95 [−0,30 · +0,62]**: l'intervallo comprende lo zero. **Fra i paesi a occupazione femminile medio-alta, l'associazione non è rilevabile.** Questa contro-verifica è post-hoc e non era pre-registrata: è riportata perché indebolisce la tesi, non perché la sostiene.

**c) Otto paesi su venticinque vanno in direzione opposta.** Islanda, Svezia, Paesi Bassi e Lituania combinano occupazione femminile alta con divari sotto la mediana. Cechia, Slovacchia, Bulgaria e Francia fanno l'inverso.

**Lettura complessiva, corretta:** l'effetto di selezione è compatibile con i dati **là dove la partecipazione femminile è davvero bassa**. Sopra una certa soglia di partecipazione, altri fattori dominano e questa analisi non li distingue. La lettura semplice — «più donne lavorano, più il divario cresce» — non regge sull'intero campione, e chi la usasse citando questi dati li starebbe sovra-interpretando.

Va aggiunto subito il limite di questa stessa lettura: **il gruppo a bassa partecipazione è composto da quattro paesi.** Una regolarità osservata su quattro casi è un indizio, non un risultato. La formulazione onesta è che i dati sono *compatibili* con l'effetto di selezione nei paesi a bassa partecipazione, e che sarebbero compatibili anche con diverse altre spiegazioni.

**Nota sulla qualità dei dati:** 24 valori su 25 sono classificati da Eurostat come provvisori, stimati, con rottura di serie o definizione differente.

![Divario retributivo e occupazione femminile](grafico_divario_occupazione.png)

---

## 4. Che cosa questa analisi non dimostra

Vincoli scritti prima dell'analisi e confermati dopo:

1. **Non dimostra che l'Italia sia più equa o meno equa** di altri paesi. Dice che il suo indicatore va letto insieme al tasso di partecipazione.
2. **Non dimostra un nesso causale.** Welfare, struttura settoriale, part-time e composizione per istruzione agiscono su entrambe le variabili.
3. **È un'analisi ecologica.** La relazione vale fra medie nazionali. Trasferirla a un singolo datore di lavoro è fallacia ecologica.
4. **Non misura l'effetto di selezione**, che resta un'ipotesi plausibile. Servirebbero dati individuali con correzione per la partecipazione.
5. **n = 25.** Campione piccolo, stime imprecise, intervalli larghi.

---

## 5. Perché conta per chi lavora con i dati del personale

Il punto non è l'Italia. È che **un indicatore costruito su un sottoinsieme può migliorare per effetto di chi ne esce.**

Tradotto in azienda: un'organizzazione può abbassare il proprio divario retributivo dichiarato **senza aumentare la retribuzione di nessuno** — basta ridurre le assunzioni nelle fasce a retribuzione più bassa, dove la presenza femminile è tipicamente maggiore. Il numero da comunicare migliora, la condizione delle persone no.

Ne discendono tre regole operative per chiunque adotti un indicatore sul personale:

1. **Pubblicare il divario sempre accanto al tasso di partecipazione** per livello e per famiglia professionale. Da solo, il divario è illeggibile.
2. **Chiedersi, prima di adottarlo: in che modo verrà ottimizzato da chi ci viene misurato?** Ogni indicatore diventa un bersaglio. Il modo più economico di colpirlo raramente coincide con l'obiettivo per cui era stato scelto.
3. **Non confrontare il proprio dato con una media di settore senza sapere chi entra nelle rispettive basi.** Due numeri con la stessa etichetta possono misurare popolazioni diverse.

---

## 6. Riprodurre il risultato

```bash
pip install pandas numpy scipy matplotlib
python3 analisi_gpg.py
```

Lo script contiene la provenienza dichiarata di ogni cifra, il seme casuale fisso (`20260801`) per rendere il bootstrap identico a ogni esecuzione, e due guardie che **rifiutano** di produrre un risultato riportabile se la numerosità scende sotto la soglia o se l'intervallo di confidenza sfiora lo zero senza che questo venga segnalato.

Prodotti: `risultati.json`, `dati_appaiati.csv`, `grafico_divario_occupazione.png`.

---

## 7. Che cosa mi farebbe cambiare idea

Dati individuali, con la partecipazione al lavoro modellata esplicitamente, che mostrassero un divario corretto sostanzialmente invariato fra paesi ad alta e bassa partecipazione. In quel caso l'effetto di selezione sarebbe marginale e questa nota andrebbe riscritta.
