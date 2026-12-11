#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Il divario retributivo di genere come metrica: che cosa misura davvero.

Test dell'ipotesi H1 pre-registrata in 00_PREREGISTRAZIONE.md:
    il divario retributivo di genere NON CORRETTO e' positivamente associato
    al tasso di occupazione femminile fra i paesi europei.

Le soglie decisionali sono fissate nella pre-registrazione e riprodotte qui
come costanti. Lo script si RIFIUTA di produrre un risultato riportabile se
le condizioni dichiarate non sono soddisfatte.

Esecuzione:  python3 analisi_gpg.py
Dipendenze:  pandas, numpy, scipy, matplotlib
"""

import json
import sys
from datetime import date

import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ----------------------------------------------------------------------------
# PROVENIENZA  (nexus-provenienza: ogni cifra dichiara la propria origine)
# ----------------------------------------------------------------------------
PROVENIENZA = {
    "divario_retributivo": {
        "origine": "fonte terza",
        "ente": "Eurostat",
        "dataset": "earn_gr_gpgr2",
        "descrizione": "Gender pay gap in unadjusted form by NACE Rev. 2 activity",
        "filtro": "nace_r2=B-S, unit=PC, time=2023",
        "url": ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/"
                "data/earn_gr_gpgr2?format=JSON&lang=EN&nace_r2=B-S&time=2023"),
        "aggiornamento_dichiarato_dalla_fonte": "2026-02-26",
        "data_estrazione": "2026-08-01",
    },
    "occupazione_femminile": {
        "origine": "fonte terza",
        "ente": "Eurostat",
        "dataset": "lfsi_emp_a",
        "descrizione": "Employment and labour force by sex and age - annual data",
        "filtro": "sex=F, age=Y20-64, unit=PC_POP, indic_em=EMP_LFS, time=2023",
        "url": ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/"
                "data/lfsi_emp_a?format=JSON&lang=EN&sex=F&age=Y20-64"
                "&unit=PC_POP&indic_em=EMP_LFS&time=2023"),
        "aggiornamento_dichiarato_dalla_fonte": "2026-06-11",
        "data_estrazione": "2026-08-01",
    },
    "correlazioni_e_intervalli": {
        "origine": "calcolata da questo script, ricomputabile",
    },
}

# ----------------------------------------------------------------------------
# SOGLIE  (copiate dalla pre-registrazione; NON modificare dopo aver visto i dati)
# ----------------------------------------------------------------------------
SOGLIA_SUPPORTO = 0.40      # rho >= questo, con IC95 sopra lo zero -> H1 supportata
SOGLIA_RIFIUTO = 0.20       # rho <= questo, oppure IC che include lo zero -> H1 non supportata
N_MINIMO = 15               # sotto questa numerosita' l'analisi non si riporta
N_BOOTSTRAP = 10_000
SEED = 20260801             # seme fissato: valori identici a ogni esecuzione, a parita' di versioni delle librerie

# ----------------------------------------------------------------------------
# DATI  (istantanea verificata: dati Eurostat 2023, estratti il 1 agosto 2026 e codificati in questo file; nessun recupero dal vivo)
# ----------------------------------------------------------------------------
# Divario retributivo di genere non corretto, % , 2023, NACE B-S
GPG_2023 = {
    "BG": 13.1, "CH": 13.8, "CY": 12.4, "CZ": 17.5, "DE": 16.8, "DK": 13.5,
    "EE": 16.3, "ES": 7.0, "FI": 16.4, "FR": 12.6, "HR": 7.0, "HU": 16.9,
    "IE": 8.4, "IS": 9.3, "IT": 3.3, "LT": 10.7, "LU": -1.2, "LV": 15.2,
    "NL": 11.4, "NO": 12.6, "PL": 6.0, "RO": 3.2, "SE": 10.5, "SI": 5.9,
    "SK": 15.2,
}

# Tasso di occupazione femminile 20-64 anni, % popolazione, 2023
OCC_F_2023 = {
    "AT": 73.3, "BE": 68.3, "BG": 72.6, "CH": 79.2, "CY": 75.3, "CZ": 74.5,
    "DE": 77.4, "DK": 77.0, "EE": 80.9, "EL": 57.6, "ES": 65.4, "FI": 78.1,
    "FR": 71.7, "HR": 66.9, "HU": 76.1, "IE": 74.3, "IS": 82.1, "IT": 56.5,
    "LT": 77.7, "LU": 71.4, "LV": 76.0, "MT": 73.6, "NL": 79.6, "NO": 77.8,
    "PL": 72.0, "PT": 75.4, "RO": 59.1, "SE": 80.2, "SI": 74.3, "SK": 73.6,
}

# Qualita' del dato dichiarata da Eurostat sul divario (p=provvisorio,
# e=stimato, d=definizione differente, b=rottura di serie).
QUALITA_GPG = {
    "BG": "p", "CH": "p", "CY": "p", "CZ": "d", "DE": "p", "DK": "p",
    "EE": "p", "ES": "p", "FI": "p", "FR": "p", "HR": "p", "HU": "p",
    "IE": "p", "IS": "p", "IT": "p", "LT": "p", "LU": "p", "LV": "p",
    "NL": "p", "NO": "dp", "PL": "", "PT": "", "RO": "e", "SE": "p",
    "SI": "bp", "SK": "p",
}

NOMI = {
    "AT": "Austria", "BE": "Belgio", "BG": "Bulgaria", "CH": "Svizzera",
    "CY": "Cipro", "CZ": "Cechia", "DE": "Germania", "DK": "Danimarca",
    "EE": "Estonia", "EL": "Grecia", "ES": "Spagna", "FI": "Finlandia",
    "FR": "Francia", "HR": "Croazia", "HU": "Ungheria", "IE": "Irlanda",
    "IS": "Islanda", "IT": "Italia", "LT": "Lituania", "LU": "Lussemburgo",
    "LV": "Lettonia", "MT": "Malta", "NL": "Paesi Bassi", "NO": "Norvegia",
    "PL": "Polonia", "PT": "Portogallo", "RO": "Romania", "SE": "Svezia",
    "SI": "Slovenia", "SK": "Slovacchia",
}

AGGREGATI = {"EU27_2020", "EU28", "EA19", "EA20", "EA21"}


def costruisci_dataframe() -> pd.DataFrame:
    """Appaia i due indicatori. Solo paesi presenti in entrambi."""
    codici = sorted((set(GPG_2023) & set(OCC_F_2023)) - AGGREGATI)
    df = pd.DataFrame({
        "codice": codici,
        "paese": [NOMI.get(c, c) for c in codici],
        "divario_retributivo_pc": [GPG_2023[c] for c in codici],
        "occupazione_femminile_pc": [OCC_F_2023[c] for c in codici],
        "qualita_dato": [QUALITA_GPG.get(c, "") for c in codici],
    })
    return df.sort_values("occupazione_femminile_pc").reset_index(drop=True)


def bootstrap_ic(x, y, statistica, n_iter=N_BOOTSTRAP, seed=SEED):
    """Intervallo di confidenza al 95% per percentili, ricampionando le coppie."""
    rng = np.random.default_rng(seed)
    n = len(x)
    valori = np.empty(n_iter)
    for i in range(n_iter):
        idx = rng.integers(0, n, n)
        # un ricampionamento degenere (tutti uguali) non produce correlazione
        if len(set(idx)) < 3:
            valori[i] = np.nan
            continue
        valori[i] = statistica(x[idx], y[idx])
    valori = valori[~np.isnan(valori)]
    return float(np.percentile(valori, 2.5)), float(np.percentile(valori, 97.5))


def decidi(rho: float, ic_basso: float, ic_alto: float, n: int) -> str:
    """
    Applica le soglie PRE-REGISTRATE. Nessuna scorciatoia:
    se il risultato cade in mezzo, la conclusione e' 'indeterminato'.
    """
    if n < N_MINIMO:
        return "NON RIPORTABILE"
    ic_include_zero = ic_basso <= 0 <= ic_alto
    if rho >= SOGLIA_SUPPORTO and not ic_include_zero:
        return "H1 SUPPORTATA"
    if rho <= SOGLIA_RIFIUTO or ic_include_zero:
        return "H1 NON SUPPORTATA"
    return "INDETERMINATO — non distinguibile con questo campione"


def frequenza_naturale(quota: float, base: int = 100) -> str:
    """Converte una percentuale in frequenza naturale (nexus-decisioni)."""
    return f"{round(quota * base / 100)} su {base}"


def main() -> int:
    df = costruisci_dataframe()
    n = len(df)

    print("=" * 74)
    print("IL DIVARIO RETRIBUTIVO DI GENERE COME METRICA")
    print("Test dell'ipotesi H1 pre-registrata")
    print("=" * 74)
    print(f"Eseguito il           : {date.today().isoformat()}")
    print(f"Paesi appaiati (n)    : {n}")
    print(f"Soglia minima di n    : {N_MINIMO}")

    # ---- GUARDIA 1: numerosita' -------------------------------------------
    if n < N_MINIMO:
        print(f"\nBLOCCO: n={n} sotto la soglia pre-registrata. Nessun risultato riportabile.")
        return 1

    x = df["occupazione_femminile_pc"].to_numpy(float)
    y = df["divario_retributivo_pc"].to_numpy(float)

    rho, p_rho = stats.spearmanr(x, y)
    r, p_r = stats.pearsonr(x, y)

    ic_rho = bootstrap_ic(x, y, lambda a, b: stats.spearmanr(a, b).statistic)
    ic_r = bootstrap_ic(x, y, lambda a, b: stats.pearsonr(a, b).statistic)

    print("\n--- STATISTICA PRINCIPALE (pre-registrata) ---")
    print(f"Spearman rho          : {rho:+.3f}   IC95 bootstrap [{ic_rho[0]:+.3f}, {ic_rho[1]:+.3f}]")
    print(f"  (valore-p           : {p_rho:.4f}  — riportato per completezza, non decisivo)")
    print("\n--- STATISTICA SECONDARIA ---")
    print(f"Pearson r             : {r:+.3f}   IC95 bootstrap [{ic_r[0]:+.3f}, {ic_r[1]:+.3f}]")

    esito = decidi(rho, ic_rho[0], ic_rho[1], n)
    print("\n--- DECISIONE SECONDO LE SOGLIE FISSATE PRIMA ---")
    print(f"Soglia supporto  rho >= {SOGLIA_SUPPORTO:+.2f} e IC sopra zero")
    print(f"Soglia rifiuto   rho <= {SOGLIA_RIFIUTO:+.2f} oppure IC che include zero")
    print(f"ESITO                 : {esito}")

    # ---- Contesto: dove sta l'Italia ---------------------------------------
    it = df[df.codice == "IT"].iloc[0]
    rank_gpg = int((df["divario_retributivo_pc"] < it.divario_retributivo_pc).sum()) + 1
    rank_occ = int((df["occupazione_femminile_pc"] < it.occupazione_femminile_pc).sum()) + 1
    print("\n--- ITALIA NEL CONFRONTO ---")
    print(f"Divario retributivo   : {it.divario_retributivo_pc}%  -> {rank_gpg}o piu' basso su {n}")
    print(f"Occupazione femminile : {it.occupazione_femminile_pc}%  -> {rank_occ}o piu' basso su {n}")
    print(f"In frequenze naturali : lavorano {frequenza_naturale(it.occupazione_femminile_pc)} "
          f"donne fra i 20 e i 64 anni")

    # confronto con il paese a occupazione femminile piu' alta
    top = df.iloc[-1]
    print(f"Confronto con {top.paese:<12}: occupazione {frequenza_naturale(top.occupazione_femminile_pc)}, "
          f"divario {top.divario_retributivo_pc}%")

    # ---- CONTRO-EVIDENZA: i casi che non tornano ---------------------------
    print("\n--- CASI CHE NON SEGUONO IL QUADRO (contro-evidenza) ---")
    mediana_occ = df["occupazione_femminile_pc"].median()
    mediana_gpg = df["divario_retributivo_pc"].median()
    anomali = df[((df.occupazione_femminile_pc > mediana_occ) & (df.divario_retributivo_pc < mediana_gpg)) |
                 ((df.occupazione_femminile_pc < mediana_occ) & (df.divario_retributivo_pc > mediana_gpg))]
    if len(anomali) == 0:
        print("Nessuno.")
    else:
        for _, riga in anomali.iterrows():
            print(f"  {riga.paese:<12} occupazione {riga.occupazione_femminile_pc:>5.1f}%  "
                  f"divario {riga.divario_retributivo_pc:>5.1f}%")
    print(f"  -> {len(anomali)} paesi su {n} vanno in direzione opposta al quadro generale.")

    # ---- Qualita' del dato --------------------------------------------------
    prov = df[df.qualita_dato.str.contains("p|e|b|d", na=False, regex=True)]
    print(f"\n--- QUALITA' DEL DATO ---")
    print(f"{len(prov)} valori su {n} sono provvisori, stimati, con rottura di serie "
          f"o definizione differente secondo Eurostat.")

    # ---- SENSIBILITA' (NON pre-registrata: contro-verifica, non conferma) ---
    # Il quadro generale potrebbe reggersi sui soli paesi a occupazione molto
    # bassa. Se togliendoli la correlazione crolla, il risultato e' fragile e
    # va detto. Questa analisi e' POST-HOC: serve a indebolire la conclusione,
    # non a rafforzarla.
    print("\n--- ANALISI DI SENSIBILITA' (post-hoc, non pre-registrata) ---")
    soglia_bassa = 70.0
    coda = df[df.occupazione_femminile_pc < soglia_bassa]
    resto = df[df.occupazione_femminile_pc >= soglia_bassa]
    print(f"Paesi sotto il {soglia_bassa:.0f}% di occupazione femminile: "
          f"{len(coda)} ({', '.join(coda.paese)})")

    if len(resto) >= 10:
        rho_r, p_r2 = stats.spearmanr(resto.occupazione_femminile_pc,
                                      resto.divario_retributivo_pc)
        ic_r2 = bootstrap_ic(resto.occupazione_femminile_pc.to_numpy(float),
                             resto.divario_retributivo_pc.to_numpy(float),
                             lambda a, b: stats.spearmanr(a, b).statistic)
        print(f"Escludendoli (n={len(resto)}): rho = {rho_r:+.3f}  "
              f"IC95 [{ic_r2[0]:+.3f}, {ic_r2[1]:+.3f}]")
        if abs(rho_r) < SOGLIA_RIFIUTO or (ic_r2[0] <= 0 <= ic_r2[1]):
            print("  -> LETTURA: senza la coda bassa l'associazione NON regge.")
            print("     Il risultato principale e' guidato in larga parte da pochi paesi.")
            print("     Questo INDEBOLISCE la conclusione e va riportato in evidenza.")
            fragile = True
        else:
            print("  -> LETTURA: l'associazione sopravvive all'esclusione della coda bassa.")
            fragile = False
    else:
        rho_r, ic_r2, fragile = float("nan"), (float("nan"), float("nan")), None
        print("  -> Sottocampione troppo piccolo per la contro-verifica.")

    # ---- GUARDIA 2: onesta' della conclusione -------------------------------
    # Un IC il cui estremo inferiore sfiora lo zero passa la soglia formale ma
    # e' compatibile con un'associazione molto debole. Va segnalato SEMPRE.
    if esito == "H1 SUPPORTATA" and ic_rho[0] < 0.20:
        print("\n*** AVVERTENZA OBBLIGATORIA ***")
        print(f"L'estremo inferiore dell'IC95 e' {ic_rho[0]:+.3f}: la soglia pre-registrata")
        print("e' superata, ma i dati restano compatibili con un'associazione debole.")
        print("Riportare 'H1 supportata' senza questa riga sarebbe fuorviante.")

    # ---- Grafico ------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(10, 6.5))
    ax.scatter(x, y, s=55, color="#4a5568", zorder=3, alpha=.85)
    for _, riga in df.iterrows():
        colore = "#c0392b" if riga.codice == "IT" else "#4a5568"
        peso = "bold" if riga.codice == "IT" else "normal"
        ax.annotate(riga.codice,
                    (riga.occupazione_femminile_pc, riga.divario_retributivo_pc),
                    xytext=(5, 4), textcoords="offset points",
                    fontsize=9, color=colore, fontweight=peso)
    it_row = df[df.codice == "IT"]
    ax.scatter(it_row.occupazione_femminile_pc, it_row.divario_retributivo_pc,
               s=140, facecolors="none", edgecolors="#c0392b", linewidths=2, zorder=4)

    pend, inter = np.polyfit(x, y, 1)
    xs = np.linspace(x.min() - 1, x.max() + 1, 100)
    ax.plot(xs, pend * xs + inter, "--", color="#c0392b", linewidth=1.2, alpha=.7,
            label=f"retta di tendenza (Spearman rho = {rho:+.2f})")

    ax.axhline(0, color="#999", linewidth=.8)
    ax.set_xlabel("Tasso di occupazione femminile 20-64 anni (%)", fontsize=11)
    ax.set_ylabel("Divario retributivo di genere non corretto (%)", fontsize=11)
    ax.set_title("I paesi con minore occupazione femminile riportano divari retributivi più bassi\n"
                 f"Paesi europei, 2023 (n={n}) — Spearman ρ = {rho:+.2f}, "
                 f"IC95 [{ic_rho[0]:+.2f}, {ic_rho[1]:+.2f}] — fonte Eurostat",
                 fontsize=12.5, pad=14)
    ax.legend(fontsize=9, loc="upper left")
    ax.grid(alpha=.25, linestyle=":")
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(.5, .005,
             "Analisi ecologica a livello di paese: non dimostra un meccanismo individuale. "
             "Correlazione, non causalità. Limiti completi nella nota metodologica.",
             ha="center", fontsize=8, color="#666", style="italic")
    fig.tight_layout(rect=(0, .03, 1, 1))
    fig.savefig("grafico_divario_occupazione.png", dpi=160)
    print("\nGrafico salvato: grafico_divario_occupazione.png")

    # ---- Esiti in formato macchina ------------------------------------------
    risultati = {
        "eseguito_il": date.today().isoformat(),
        "n_paesi": n,
        "spearman_rho": round(float(rho), 4),
        "spearman_ic95": [round(ic_rho[0], 4), round(ic_rho[1], 4)],
        "spearman_p": round(float(p_rho), 6),
        "pearson_r": round(float(r), 4),
        "pearson_ic95": [round(ic_r[0], 4), round(ic_r[1], 4)],
        "soglia_supporto": SOGLIA_SUPPORTO,
        "soglia_rifiuto": SOGLIA_RIFIUTO,
        "esito_secondo_soglie_preregistrate": esito,
        "paesi_in_controtendenza": int(len(anomali)),
        "valori_non_definitivi": int(len(prov)),
        "seme_casuale": SEED,
        "provenienza": PROVENIENZA,
    }
    with open("risultati.json", "w", encoding="utf-8") as f:
        json.dump(risultati, f, ensure_ascii=False, indent=2)
    df.to_csv("dati_appaiati.csv", index=False)
    print("Risultati salvati : risultati.json, dati_appaiati.csv")

    print("\n" + "=" * 74)
    print("PROMEMORIA VINCOLANTE — questa analisi NON dimostra che:")
    print("  - l'Italia sia piu' equa o meno equa di altri paesi;")
    print("  - l'occupazione femminile causi il divario retributivo;")
    print("  - un singolo datore di lavoro segua lo stesso schema (fallacia ecologica).")
    print("=" * 74)
    return 0


if __name__ == "__main__":
    sys.exit(main())
