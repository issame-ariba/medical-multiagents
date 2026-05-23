from typing_extensions import TypedDict
from typing import List


class MedicalState(TypedDict):

    patient_case: str

    questions: List[str]

    answers: List[str]

    current_question: str

    question_count: int

    diagnostic_summary: str

    interim_care: str

    physician_treatment: str

    final_report: str

    next: str