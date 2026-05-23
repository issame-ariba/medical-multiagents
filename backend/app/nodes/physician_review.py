from langgraph.types import interrupt


def physician_review(state):

    physician_input = interrupt(

        {
            "diagnostic_summary":
                state["diagnostic_summary"],

            "interim_care":
                state["interim_care"],

            "message":
                "Le médecin doit ajouter un traitement."
        }
    )

    return {

        "physician_treatment":
            physician_input["physician_treatment"],

        "next":
            "report_agent"
    }