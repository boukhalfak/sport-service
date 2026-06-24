# HealthAI Coach - Moteur de recommandations d'activités physiques

## Description
Micro-service de recommandations d'activités physiques personnalisées, développé dans le cadre du projet HealthAI Coach (MSPR TPRE502 - Bloc E6.2).

Ce service génère des programmes d'entraînement adaptés à chaque utilisateur via l'IA (Hugging Face + Groq), intègre un système de feedback pour la progression adaptative, et stocke l'historique dans MongoDB Atlas.

## Stack technique
- **FastAPI** - Framework Python pour l'API REST
- **Hugging Face + Groq** - Génération de recommandations via LLM (meta-llama/llama-4-scout)
- **MongoDB Atlas** - Base de données NoSQL pour l'historique et les feedbacks
- **Python 3.12**

## Justification des choix techniques
- **FastAPI** : Documentation OpenAPI auto-générée, performances élevées, typage fort via Pydantic
- **Hugging Face + Groq** : Modèle pré-entraîné gratuit, sans infrastructure GPU nécessaire
- **MongoDB** : Adapté aux données non-structurées comme les recommandations et feedbacks
- **Micro-service séparé** : Scalabilité indépendante, respect de l'architecture du cahier des charges

## Critères de recommandation
- Objectif utilisateur (perte de graisse, renforcement, endurance, santé générale)
- Niveau de forme et historique des performances
- Métriques biométriques (fréquence cardiaque, poids)
- Contraintes matérielles (équipements disponibles)
- Préférences personnelles (activités appréciées, créneaux)
- Limitations physiques (blessures, contre-indications, fatigue)
- Feedbacks des séances précédentes (progression adaptative)

## Installation
```bash
pip install -r requirements.txt
```

## Configuration
Créer un fichier `.env` :
HF_TOKEN=votre_token_huggingface

MONGO_URI=votre_uri_mongodb_atlas

## Lancement
```bash
uvicorn main:app --reload --port 8001
```

## Endpoints

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| POST | /api/activites/recommandation | Génère une recommandation d'activités physiques |
| GET | /api/activites/historique | Historique global |
| GET | /api/activites/historique/{user_id} | Historique par utilisateur |
| POST | /api/activites/feedback | Soumettre un feedback |
| GET | /api/activites/feedback/{user_id} | Feedbacks par utilisateur |

## Tests
```bash
pytest test_main.py -v --cov=. --cov-report=html
```
- 7 tests automatisés
- 90%+ de couverture de code

## Documentation API
Disponible sur : http://127.0.0.1:8001/docs