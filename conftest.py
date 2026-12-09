import os
import pytest

PUNTEGGI_TEST = {
    # --- Fascia 1: Liste singole (6 punti ciascuno = 30 punti) ---
    "test_trova_minimo_base": 3,
    "test_trova_minimo_random": 3,

    "test_trova_massimo_base": 3,
    "test_trova_massimo_random": 3,

    "test_calcola_media_base": 3,
    "test_calcola_media_random": 3,

    "test_elimina_elemento_base": 3,
    "test_elimina_elemento_random": 3,

    "test_inserisci_elemento_base": 3,
    "test_inserisci_elemento_random": 3,

    # --- Fascia 2: Filtri e stringhe (9 punti ciascuno = 18 punti) ---
    "test_somma_pari_base": 4,
    "test_somma_pari_random": 5,

    "test_conta_vocali_base": 4,
    "test_conta_vocali_random": 5,

    # --- Fascia 3: Liste parallele (14 punti ciascuno = 42 punti) ---
    "test_studente_migliore_base": 7,
    "test_studente_migliore_random": 7,

    "test_filtra_sufficienze_base": 7,
    "test_filtra_sufficienze_random": 7,

    "test_calcola_spesa_totale_base": 7,
    "test_calcola_spesa_totale_random": 7,

    # --- Qualità del codice e vincoli (10 punti) ---
    "test_divieto_funzioni_builtin": 5,
    "test_presenza_docstring": 2,
    "test_presenza_commenti": 3,
}

risultati = {}

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        nome_test = item.name
        if nome_test in PUNTEGGI_TEST:
            risultati[nome_test] = (rep.passed, PUNTEGGI_TEST[nome_test])

def pytest_sessionfinish(session, exitstatus):
    punteggio_totale = 0
    righe_report = [
        "## Risultato Verifica Python",
        "| Criterio / Test | Stato | Punti |",
        "| :--- | :---: | :---: |"
    ]

    for nome_test, max_punti in PUNTEGGI_TEST.items():
        superato, _ = risultati.get(nome_test, (False, max_punti))
        if superato:
            punteggio_totale += max_punti
            stato = "Superato"
            punti_ottenuti = f"{max_punti} / {max_punti}"
        else:
            stato = "Fallito"
            punti_ottenuti = f"0 / {max_punti}"
        
        righe_report.append(f"| `{nome_test}` | {stato} | {punti_ottenuti} |")

    righe_report.append(f"\n### Punteggio Finale: **{punteggio_totale} / 100**")
    testo_finale = "\n".join(righe_report)

    print("\n" + testo_finale + "\n")

    summary_file = os.getenv("GITHUB_STEP_SUMMARY")
    if summary_file:
        with open(summary_file, "a", encoding="utf-8") as f:
            f.write(testo_finale + "\n")
