from fastapi import FastAPI, HTTPException
from datetime import datetime
from models import ActiviteRequest, FeedbackRequest
from database import collection, db
from services import generer_recommandation

app = FastAPI(
    title="HealthAI Coach - Moteur de recommandations d'activités physiques",
    description="Micro-service de recommandations d'activités physiques personnalisées via IA",
    version="1.0.0"
)

@app.post("/api/activites/recommandation")
def recommandation_activites(data: ActiviteRequest):
    try:
        # Récupérer les feedbacks précédents de l'utilisateur
        feedbacks = list(db["feedbacks"].find(
            {"user_id": data.user_id},
            {"_id": 0, "note": 1, "commentaire": 1}
        ).sort("created_at", -1).limit(3))

        recommendation = generer_recommandation(
            objectif=data.objectif,
            niveau=data.niveau,
            materiel=data.materiel,
            duree=data.duree,
            limitations=data.limitations,
            activites_preferees=data.activites_preferees,
            creneaux=data.creneaux,
            historique_performances=data.historique_performances,
            frequence_cardiaque=data.frequence_cardiaque,
            poids=data.poids,
            espace=data.espace,
            fatigue=data.fatigue,
            feedbacks_precedents=feedbacks
        )

        doc = {
            "user_id": data.user_id,
            "input": data.model_dump(),
            "recommendation": recommendation,
            "created_at": datetime.utcnow()
        }
        collection.insert_one(doc)

        return {"recommendation": recommendation, "user_id": data.user_id}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/activites/historique/{user_id}")
def historique_user(user_id: str):
    try:
        docs = list(collection.find(
            {"user_id": user_id},
            {"_id": 0}
        ).sort("created_at", -1).limit(10))
        return {"user_id": user_id, "historique": docs}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/activites/historique")
def historique_global():
    try:
        docs = list(collection.find({}, {"_id": 0}).sort("created_at", -1).limit(10))
        return {"historique": docs}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.post("/api/activites/feedback")
def soumettre_feedback(data: FeedbackRequest):
    try:
        # Récupérer la dernière recommandation de l'utilisateur
        derniere_reco = collection.find_one(
            {"user_id": data.user_id},
            {"_id": 1},
            sort=[("created_at", -1)]
        )

        doc = {
            "user_id": data.user_id,
            "note": data.note,
            "commentaire": data.commentaire,
            "created_at": datetime.utcnow()
        }

        db["feedbacks"].insert_one(doc)

        return {"message": "Feedback enregistré avec succès", "user_id": data.user_id}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/activites/feedback/{user_id}")
def get_feedback(user_id: str):
    try:
        feedbacks = list(db["feedbacks"].find(
            {"user_id": user_id},
            {"_id": 0}
        ).sort("created_at", -1).limit(5))
        return {"user_id": user_id, "feedbacks": feedbacks}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))