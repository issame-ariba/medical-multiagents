🏥 Système Multi-Agents Médical

Système intelligent basé sur une architecture multi-agents pour l'analyse médicale automatisée avec validation humaine.


📋 Présentation
Ce projet consiste à développer un système intelligent multi-agents médical utilisant l'intelligence artificielle distribuée. Il orchestre plusieurs agents coopératifs via LangGraph pour automatiser le parcours de consultation médicale tout en intégrant une validation humaine.
Fonctionnalités principales

📝 Collecte des informations du patient
🔍 Analyse automatique des symptômes
🧠 Génération d'une synthèse clinique
👨‍⚕️ Intervention d'un médecin humain (Human-in-the-loop)
📄 Génération automatique d'un rapport médical final


🎯 Objectifs

Mettre en œuvre une architecture multi-agents
Utiliser un modèle LLM (Llama 3 via Groq) pour l'analyse médicale
Assurer la communication entre agents spécialisés
Développer une architecture distribuée frontend/backend
Intégrer une validation humaine dans le workflow
Générer automatiquement un rapport médical


🏗️ Architecture du système
┌─────────────────────────────────────────────────────┐
│                    FRONTEND                         │
│              Streamlit — Interface UI               │
│      Saisie patient · Validation médecin            │
└─────────────────────┬───────────────────────────────┘
                      │ API REST
┌─────────────────────▼───────────────────────────────┐
│                    BACKEND                          │
│           FastAPI — Gestion des consultations       │
│              Exécution du workflow LangGraph        │
└─────────────────────┬───────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────┐
│              INTELLIGENCE ARTIFICIELLE              │
│        LangGraph · LangChain · Groq API             │
│                  Modèle Llama 3                     │
└─────────────────────────────────────────────────────┘

🤖 Architecture Multi-Agents
4.1 — Supervisor Agent
Fichier : supervisor.py

Contrôle le workflow global
Décide quel agent doit être exécuté
Assure la coordination entre les agents


4.2 — Diagnostic Agent
Fichier : diagnostic_agent.py

Analyse les symptômes du patient
Utilise le LLM (Llama 3 via Groq)
Génère une synthèse clinique
Propose une recommandation intermédiaire


4.3 — Physician Review Agent
Fichier : physician_review.py

Permet l'intervention humaine dans le workflow
Ajoute un traitement médical personnalisé
Valide la consultation
Utilise interrupt() pour suspendre puis reprendre le workflow


4.4 — Report Agent
Fichier : report_agent.py

Génère automatiquement le rapport médical final


🔄 Workflow LangGraph
[1] Patient saisit ses informations
        ↓
[2] Supervisor démarre le workflow
        ↓
[3] Diagnostic Agent analyse les symptômes
        ↓
[4] Système attend la validation du médecin  ⏸️ interrupt()
        ↓
[5] Médecin ajoute un traitement
        ↓
[6] Workflow reprend automatiquement ▶️
        ↓
[7] Report Agent génère le rapport final

🛠️ Technologies utilisées
TechnologieRôlePythonLangage principalFastAPIBackend API RESTStreamlitInterface utilisateur frontendLangGraphOrchestration multi-agentsLangChainIntégration LLMGroq APIExécution IA rapideLlama 3Modèle de langage

📁 Structure du projet
medical_multiagents/
│
├── backend/
│   └── app/
│       ├── api.py                  # Routes FastAPI
│       ├── graph.py                # Définition du graphe LangGraph
│       ├── llm.py                  # Configuration du modèle LLM
│       ├── state.py                # État partagé entre les agents
│       ├── nodes/
│       │   ├── diagnostic_agent.py # Agent de diagnostic
│       │   ├── physician_review.py # Agent de validation médecin
│       │   ├── report_agent.py     # Agent de génération de rapport
│       │   └── supervisor.py       # Agent superviseur
│       └── tools/
│           ├── patient_tools.py    # Outils liés au patient
│           └── care_tools.py       # Outils liés aux soins
│
├── frontend/
│   └── app.py                      # Interface Streamlit
│
├── mcp_server/
│   └── server.py                   # Serveur MCP
│
├── .env                            # Variables d'environnement
└── README.md                       # Documentation

💡 Exemple d'exécution
Données patient (exemple) :

🤧 Toux sèche
😴 Fatigue
🌡️ Fièvre légère

Résultat généré :

✅ Synthèse clinique automatique
📋 Recommandation intermédiaire
👨‍⚕️ Validation et traitement ajouté par le médecin
📄 Rapport médical final généré


🧠 Concepts d'IA Distribuée appliqués

Architecture multi-agents — plusieurs agents spécialisés coopèrent
Communication inter-agents — via état partagé LangGraph
Orchestration distribuée — pilotée par le Supervisor
Séparation frontend/backend — Streamlit + FastAPI
Supervision dynamique — décision en temps réel du prochain agent
Human-in-the-loop — validation obligatoire du médecin
Workflow intelligent — graphe d'états conditionnel


⚠️ Difficultés rencontrées

Configuration de LangGraph et définition du graphe d'états
Gestion des interruptions (interrupt()) et reprises de workflow
Communication API frontend/backend (Streamlit ↔ FastAPI)
Gestion du state partagé entre les agents
Intégration et configuration de l'API Groq


✅ Conclusion
Ce projet a permis de développer un système médical intelligent basé sur une architecture multi-agents distribuée. L'utilisation de LangGraph et des LLM permet d'automatiser une partie du processus médical tout en conservant une validation humaine indispensable.
Ce système constitue une application concrète et fonctionnelle de l'intelligence artificielle distribuée dans le domaine de la santé.

👤 Auteur
Champ                      Information

Nom : Issam Ariba          Filière : IADATA