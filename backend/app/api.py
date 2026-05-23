from fastapi import FastAPI
from pydantic import BaseModel

from backend.app.graph import graph

app = FastAPI()

# =========================
# MODELS
# =========================

class PatientData(BaseModel):

    patient_case: str

    duration: str

    fever: str

    breathing: str

    medication: str

    allergies: str


class PhysicianData(BaseModel):

    physician_treatment: str


# =========================
# START CONSULTATION
# =========================

@app.post("/consultation/start")

def start_consultation(data: PatientData):

    config = {

        "configurable": {

            "thread_id": "consultation_1"
        }
    }

    initial_state = {

        "patient_case":
            data.patient_case,

        "questions": [],

        "answers": [

            data.duration,

            data.fever,

            data.breathing,

            data.medication,

            data.allergies
        ],

        "current_question": "",

        "question_count": 5,

        "diagnostic_summary": "",

        "interim_care": "",

        "physician_treatment": "",

        "final_report": "",

        "next": "diagnostic_agent"
    }

    result = graph.invoke(
        initial_state,
        config=config
    )

    return result


# =========================
# RESUME CONSULTATION
# =========================

@app.post("/consultation/resume")

def resume_consultation(data: PhysicianData):

    config = {

        "configurable": {

            "thread_id": "consultation_1"
        }
    }

    result = graph.invoke(

        {

            "physician_treatment":
                data.physician_treatment,

            "next":
                "report_agent"
        },

        config=config
    )

    return result