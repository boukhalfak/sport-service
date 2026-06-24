from pydantic import BaseModel
from typing import Optional, List

class ActiviteRequest(BaseModel):
    user_id: str = "anonyme"
    objectif: str
    niveau: str
    materiel: str
    duree: int
    limitations: str = ""
    activites_preferees: str = ""
    creneaux: str = ""
    historique_performances: str = ""
    frequence_cardiaque: str = ""
    poids: str = ""
    espace: str = ""
    fatigue: str = ""

class FeedbackRequest(BaseModel):
    user_id: str
    note: int  # 1 à 5
    commentaire: str = ""