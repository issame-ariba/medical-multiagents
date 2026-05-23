def report_agent(state):

    report = f"""
    ===== RAPPORT FINAL =====

    Cas patient :
    {state["patient_case"]}

    =========================

    Synthèse clinique :
    {state["diagnostic_summary"]}

    =========================

    Recommandation intermédiaire :
    {state["interim_care"]}

    =========================

    Traitement médecin :
    {state["physician_treatment"]}

    =========================

    Ce système ne remplace pas
    une consultation médicale.
    """

    return {

        "final_report":
            report,

        "next":
            "FINISH"
    }