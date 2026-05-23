import requests

API_URL = "http://127.0.0.1:8000"


def send_patient_data(data):

    response = requests.post(

        f"{API_URL}/consultation/start",

        json=data
    )

    return response.json()


def send_physician_review(treatment):

    response = requests.post(

        f"{API_URL}/consultation/resume",

        json={

            "physician_treatment":
                treatment
        }
    )

    return response.json()