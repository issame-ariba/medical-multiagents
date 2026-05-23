import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Système Multi-Agents Médical",
    page_icon="🩺"
)

st.title("🩺 Système Multi-Agents Médical")

# =========================
# SESSION
# =========================

if "thread_id" not in st.session_state:
    st.session_state.thread_id = None

# =========================
# PATIENT INPUT
# =========================

st.header("📋 Cas Patient")

patient_case = st.text_area(
    "Décrire le cas patient"
)

duration = st.text_input(
    "Depuis quand avez-vous les symptômes ?"
)

fever = st.text_input(
    "Avez-vous de la fièvre ?"
)

breathing = st.text_input(
    "Avez-vous des difficultés respiratoires ?"
)

medication = st.text_input(
    "Prenez-vous des médicaments ?"
)

allergies = st.text_input(
    "Avez-vous des allergies ?"
)

# =========================
# START CONSULTATION
# =========================

if st.button("🚀 Démarrer Consultation"):

    data = {
        "patient_case": patient_case,
        "duration": duration,
        "fever": fever,
        "breathing": breathing,
        "medication": medication,
        "allergies": allergies
    }

    try:

        response = requests.post(
            f"{API_URL}/consultation/start",
            json=data
        )

        st.write("Status code :", response.status_code)

        st.write("Réponse backend :")
        st.code(response.text)

        if response.status_code == 200:

            result = response.json()

            # Sauvegarde thread si existe
            if "thread_id" in result:
                st.session_state.thread_id = result["thread_id"]

            st.success("✅ Consultation démarrée")

            st.subheader("🩺 Synthèse Clinique")
            st.write(result.get("diagnostic_summary", ""))

            st.subheader("💊 Recommandation")
            st.write(result.get("interim_care", ""))

        else:
            st.error("❌ Erreur backend")

    except Exception as e:
        st.error(f"Erreur : {e}")

# =========================
# PHYSICIAN REVIEW
# =========================

st.header("👨‍⚕️ Validation Médecin")

physician_treatment = st.text_area(
    "Ajouter un traitement"
)

if st.button("✅ Valider Traitement"):

    data = {
        "physician_treatment": physician_treatment
    }

    try:

        response = requests.post(
            f"{API_URL}/consultation/resume",
            json=data
        )

        st.write("Status code :", response.status_code)

        st.write("Réponse backend :")
        st.code(response.text)

        if response.status_code == 200:

            result = response.json()

            st.success("✅ Rapport final généré")

            st.header("📑 Rapport Final")

            st.write(result.get("final_report", ""))

        else:
            st.error("❌ Erreur backend")

    except Exception as e:
        st.error(f"Erreur : {e}")