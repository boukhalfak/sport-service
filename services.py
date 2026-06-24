from huggingface_hub import InferenceClient
import os
from dotenv import load_dotenv

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

hf_client = InferenceClient(
    provider="groq",
    model="meta-llama/llama-4-scout-17b-16e-instruct",
    token=HF_TOKEN
)

def generer_recommandation(
    objectif: str,
    niveau: str,
    materiel: str,
    duree: int,
    limitations: str,
    activites_preferees: str = "",
    creneaux: str = "",
    historique_performances: str = "",
    frequence_cardiaque: str = "",
    poids: str = "",
    espace: str = "",
    fatigue: str = "",
    feedbacks_precedents: list = []
) -> str:
    
    # Construire la section feedback
    feedback_text = ""
    if feedbacks_precedents:
        feedback_text = "\nRetours des séances précédentes :\n"
        for f in feedbacks_precedents:
            feedback_text += f"- Note: {f['note']}/5, Commentaire: {f['commentaire']}\n"
        feedback_text += "Adapte le programme en tenant compte de ces retours.\n"

    prompt = f"""Tu es un coach expert en activités physiques. Génère un programme d'activités physiques personnalisé.
Objectif: {objectif}
Niveau: {niveau}
Matériel disponible: {materiel}
Durée souhaitée: {duree} minutes
Limitations physiques: {limitations}
Activités préférées: {activites_preferees}
Créneaux disponibles: {creneaux}
Historique des performances: {historique_performances}
Métriques biométriques: fréquence cardiaque {frequence_cardiaque}, poids {poids} kg
Espace disponible: {espace}
Niveau de fatigue: {fatigue}
{feedback_text}
Réponds en français avec un programme détaillé incluant échauffement, exercices principaux avec rotation des exercices pour maintenir la motivation, et retour au calme."""

    result = hf_client.chat_completion(
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )

    return result.choices[0].message.content