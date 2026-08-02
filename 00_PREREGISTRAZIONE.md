# Pre-registrazione

**Progetto:** Il divario retributivo di genere come metrica: che cosa misura davvero
**Autore:** Cristoforo Trovato
**Data di stesura:** 1 agosto 2026
**Stato:** scritta **prima** dell'esecuzione dell'analisi

---

## 1. La domanda

L'Italia riporta uno dei divari retributivi di genere non corretti più bassi d'Europa.

Domanda: **questo valore basso indica maggiore equità retributiva, oppure è in parte un artefatto di chi entra nel calcolo?**

Il divario non corretto confronta la retribuzione oraria media di uomini e donne **fra chi lavora**. Non dice nulla su chi non lavora. Se in un paese le donne con retribuzione potenziale più bassa sono meno spesso occupate, escono dal campione — e il divario misurato fra le occupate si riduce senza che nulla sia migliorato per loro.

## 2. Ipotesi

**H1** — Fra i paesi europei, il divario retributivo di genere non corretto è **positivamente** associato al tasso di occupazione femminile: dove lavorano più donne, il divario misurato è più ampio.

**H0** — Nessuna associazione, o associazione negativa.

## 3. Provenienza dell'ipotesi — dichiarazione onesta

L'ipotesi dell'effetto di selezione non nasce da questi dati: è una spiegazione discussa in letteratura economica.

**Però va dichiarato che chi scrive ha visto i valori grezzi di Italia e Romania prima di formalizzare questa pre-registrazione.** Il test non è quindi pienamente confermativo. È un test su un'ipotesi preesistente, condotto da chi aveva già intravisto una parte del risultato. Chi legge deve pesarlo di conseguenza.

Dichiararlo costa la pretesa di rigore assoluto. Non dichiararlo costerebbe di più.

## 4. Dati — fissati prima dell'analisi

| Elemento | Scelta |
|---|---|
| Fonte divario | Eurostat `earn_gr_gpgr2`, NACE B-S, forma non corretta |
| Fonte occupazione | Eurostat `lfsi_emp_a`, donne, 20-64 anni, % popolazione |
| Anno | 2023 (ultimo con copertura ampia su entrambi) |
| Unità | Paesi, esclusi gli aggregati (UE27, area euro) |
| Esclusioni | Paesi privi di uno dei due valori |

## 5. Criteri fissati prima di guardare il risultato

- **Statistica principale:** correlazione di Spearman (ordinale, robusta agli estremi). Pearson riportata a fianco.
- **Soglia di supporto a H1:** ρ ≥ +0,40 con intervallo di confidenza al 95% interamente sopra lo zero.
- **Soglia di rifiuto:** ρ ≤ +0,20, oppure intervallo che comprende lo zero.
- **Zona indeterminata:** fra 0,20 e 0,40, o IC ampio. In quel caso la conclusione dichiarata è «non distinguibile con questo campione». Non si cercano sottogruppi per farla passare.
- **Numerosità minima:** almeno 15 paesi appaiati. Sotto, l'analisi non si riporta.
- **Nessun confronto multiplo:** una sola ipotesi, una sola statistica principale, nessun sottogruppo esplorato dopo aver visto il risultato.

## 6. Che cosa questa analisi non potrà dimostrare — scritto prima

Vincolante anche se il risultato fosse forte:

1. **È un'analisi ecologica**, a livello di paese. Una relazione fra medie nazionali non dimostra un meccanismo individuale. Concludere il contrario è fallacia ecologica.
2. **Correlazione non è causalità.** Cultura, struttura settoriale, welfare, tasso di part-time e composizione per istruzione agiscono su entrambe le variabili.
3. **L'effetto di selezione resta un'ipotesi plausibile**, non una conclusione dimostrata. Servirebbero dati individuali con correzione per la partecipazione.
4. **n ≈ 26**: campione piccolo. L'intervallo di confidenza sarà largo e va riportato, non nascosto.
5. Diversi valori 2023 sono **provvisori o stimati**; alcuni paesi hanno rotture di serie. Riportato nei limiti.

## 7. Che cosa mi farebbe cambiare idea

Un ρ vicino a zero, o negativo, con intervallo stretto. In quel caso l'effetto di selezione non regge a livello aggregato e va detto — non riformulato in qualcosa che sopravviva.

## 8. Perché la domanda conta per chi lavora in HR

Un'organizzazione può abbassare il proprio divario retributivo dichiarato **senza pagare meglio nessuno**: basta che smetta di assumere nelle fasce a retribuzione più bassa, dove la presenza femminile è maggiore. La metrica migliora, la situazione no.

È il caso di scuola della domanda che va posta a ogni indicatore prima di adottarlo: **in che modo verrà ottimizzato da chi ci viene misurato?**
