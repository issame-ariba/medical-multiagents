from backend.app.tools.patient_tools import ask_patient_tool
from backend.app.tools.care_tools import recommend_interim_care

from backend.app.llm import llm  # pyright: ignore[reportMissingImports]


def diagnostic_agent(state):

    # Tant que les 5 questions ne sont pas terminées
    if state["question_count"] < 5:

        question = ask_patient_tool(
            state["question_count"]
        )

        return {

            "current_question": question,

            "question_count":
                state["question_count"] + 1,

            "next":
                "diagnostic_agent"
        }

    # Création du prompt LLM
    prompt = f"""
    Tu es un assistant médical académique.

    Cas patient :
    {state["patient_case"]}

    Réponses patient :
    {state["answers"]}

    Génère :

    1. Une synthèse clinique préliminaire

    2. Une recommandation intermédiaire prudente

    Ne jamais donner un diagnostic définitif.
    """

    response = llm.invoke(prompt)

    return {

        "diagnostic_summary":
            response.content,

        "interim_care":
            recommend_interim_care(),

        "next":
            "physician_review"
    }