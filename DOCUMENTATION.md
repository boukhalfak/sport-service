# Documentation technique - Moteur de recommandations d'activités physiques

## 1. Architecture du micro-service

```
sport-service/
├── main.py        ← Endpoints FastAPI (routes)
├── database.py    ← Connexion MongoDB Atlas
├── models.py      ← Schémas de données (Pydantic)
├── services.py    ← Logique appel Hugging Face / Groq
├── test_main.py   ← Tests automatisés (pytest)
├── Dockerfile     ← Conteneurisation Docker
└── requirements.txt
```

**Flux de données :**
```
Frontend → POST /api/activites/recommandation
              ↓
         Récupération feedbacks MongoDB
              ↓
         Construction du prompt (multi-critères)
              ↓
         Appel Hugging Face API (Groq + Llama 4)
              ↓
         Stockage recommandation MongoDB
              ↓
         Retour recommandation au frontend
```

## 2. Choix techniques justifiés

### FastAPI
- Documentation OpenAPI/Swagger auto-générée
- Performances élevées grâce à l'async Python
- Typage fort via Pydantic (validation automatique des données)
- Standard industriel pour les micro-services Python

### Hugging Face
- Mentionné explicitement dans le cahier des charges
- Plateforme d'accès aux modèles pré-entraînés
- Gratuit avec quota suffisant pour le projet

### Groq (provider)
- Infrastructure ultra-rapide pour l'inférence LLM
- Seul provider disponible sur notre compte supportant Llama 4
- Temps de réponse moyen : ~2-3 secondes

### Llama 4 Scout (meta-llama/llama-4-scout-17b-16e-instruct)
- Modèle open-source de Meta, très performant
- 17 milliards de paramètres
- Excellente compréhension du français
- Gratuit via Hugging Face

### MongoDB Atlas
- Base NoSQL adaptée aux données non-structurées (recommandations textuelles)
- Cloud managé, pas d'infrastructure à gérer
- Schéma flexible pour stocker recommandations et feedbacks
- Mentionné dans le cahier des charges

### Docker
- Reproductibilité de l'environnement
- Déploiement facilité sur n'importe quelle machine
- Cohérence avec l'architecture micro-service

## 3. Modèle de données MongoDB

### Collection `activites_recommendations`
```json
{
  "user_id": "string",
  "input": {
    "objectif": "string",
    "niveau": "string",
    "materiel": "string",
    "duree": "integer",
    "limitations": "string",
    "activites_preferees": "string",
    "creneaux": "string",
    "historique_performances": "string",
    "frequence_cardiaque": "string",
    "poids": "string",
    "espace": "string",
    "fatigue": "string"
  },
  "recommendation": "string",
  "created_at": "datetime"
}
```

### Collection `feedbacks`
```json
{
  "user_id": "string",
  "note": "integer (1-5)",
  "commentaire": "string",
  "created_at": "datetime"
}
```

## 4. Métriques de performance

| Métrique | Valeur |
|----------|--------|
| Couverture de tests | 90% |
| Nombre de tests | 8 |
| Temps de réponse moyen | ~2-3 secondes |
| Taux de succès des requêtes | 100% |
| Tests passés | 8/8 |

### Pourquoi pas de précision/rappel/F1-score ?
Ce micro-service utilise un modèle génératif (LLM) et non un modèle de classification. Les métriques classiques (précision, rappel, F1-score) s'appliquent aux modèles supervisés. Pour un LLM, les métriques pertinentes sont le temps de réponse, la cohérence des réponses et la couverture des tests.

## 5. Endpoints API

### POST /api/activites/recommandation
**Description :** Génère un programme d'activités physiques personnalisé

**Body :**
```json
{
  "user_id": "string",
  "objectif": "string",
  "niveau": "string",
  "materiel": "string",
  "duree": "integer",
  "limitations": "string",
  "activites_preferees": "string",
  "creneaux": "string",
  "historique_performances": "string",
  "frequence_cardiaque": "string",
  "poids": "string",
  "espace": "string",
  "fatigue": "string"
}
```

**Réponse :**
```json
{
  "recommendation": "string",
  "user_id": "string"
}
```

### POST /api/activites/feedback
**Description :** Soumettre un feedback sur une séance

**Body :**
```json
{
  "user_id": "string",
  "note": "integer (1-5)",
  "commentaire": "string"
}
```

### GET /api/activites/historique/{user_id}
**Description :** Récupérer l'historique des recommandations par utilisateur

### GET /api/activites/feedback/{user_id}
**Description :** Récupérer les feedbacks par utilisateur

## 6. Tests automatisés

| Test | Description | Statut |
|------|-------------|--------|
| test_recommandation_status_200 | Vérifie statut 200 endpoint recommandation | ✅ |
| test_recommandation_contenu | Vérifie contenu de la réponse | ✅ |
| test_historique_global | Vérifie GET historique global | ✅ |
| test_historique_user | Vérifie GET historique par user | ✅ |
| test_champs_manquants | Vérifie erreur 422 si champs manquants | ✅ |
| test_feedback_status_200 | Vérifie statut 200 endpoint feedback | ✅ |
| test_get_feedback_user | Vérifie GET feedback par user | ✅ |
| test_generer_recommandation | Vérifie fonction génération Hugging Face | ✅ |

## 7. Évaluation qualitative du modèle IA

Le modèle Llama 4 Scout étant génératif, les métriques classiques 
(précision, rappel, F1-score) ne s'appliquent pas directement.
Nous avons évalué la qualité des recommandations selon ces critères :

| Critère | Évaluation |
|---------|-----------|
| Pertinence des exercices proposés | ✅ Adaptés aux critères fournis |
| Prise en compte des limitations | ✅ Genou, fatigue respectés |
| Adaptation aux feedbacks | ✅ Programme modifié selon retours |
| Qualité du français | ✅ Fluide et professionnel |
| Cohérence de la durée | ✅ Respect du temps demandé |
| Rotation des exercices | ✅ Variété maintenue entre séances |

---

## 8. Modèle de données relationnel

Le micro-service utilise MongoDB (NoSQL) avec deux collections :

### Collection `activites_recommendations`

| Champ | Type | Description |
|-------|------|-------------|
| user_id | string | Identifiant de l'utilisateur |
| input.objectif | string | Objectif (perte de graisse, renforcement...) |
| input.niveau | string | Niveau de forme (débutant, intermédiaire...) |
| input.materiel | string | Équipements disponibles |
| input.duree | integer | Durée souhaitée en minutes |
| input.limitations | string | Limitations physiques |
| input.activites_preferees | string | Activités appréciées |
| input.creneaux | string | Créneaux disponibles |
| input.historique_performances | string | Historique des performances |
| input.frequence_cardiaque | string | Fréquence cardiaque |
| input.poids | string | Poids en kg |
| input.espace | string | Espace disponible |
| input.fatigue | string | Niveau de fatigue |
| recommendation | string | Programme généré par le LLM |
| created_at | datetime | Date de création |

### Collection `feedbacks`

| Champ | Type | Description |
|-------|------|-------------|
| user_id | string | Identifiant de l'utilisateur |
| note | integer (1-5) | Note de satisfaction |
| commentaire | string | Commentaire libre |
| created_at | datetime | Date de création |

### Adaptations réalisées
Par rapport à un modèle relationnel classique (PostgreSQL), MongoDB a été choisi car :
- Les recommandations sont des textes longs non structurés
- Le schéma peut évoluer sans migration
- Les feedbacks et recommandations sont liés par `user_id` sans jointure complexe

---

## 9. Documentation conduite du changement

### Objectif
Accompagner l'adoption du moteur de recommandations d'activités physiques auprès de différents profils d'utilisateurs.

### Profils utilisateurs

| Profil | Besoins | Adaptations |
|--------|---------|-------------|
| Débutant | Conseils simples, pas de jargon | Prompts adaptés au niveau débutant |
| Sportif confirmé | Programme intensif, progression | Historique performances pris en compte |
| Personne avec limitations | Sécurité, exercices adaptés | Champ limitations physiques obligatoire |
| Utilisateur B2B (salle de sport) | Intégration API, données agrégées | Endpoints historique et stats |

### Accessibilité de l'API
- Documentation OpenAPI disponible sur `/docs`
- Réponses en français pour tous les utilisateurs
- Messages d'erreur clairs (422 pour données manquantes, 500 pour erreurs serveur)
- Champs optionnels avec valeurs par défaut pour faciliter l'adoption

### Accompagnement au changement
- README complet pour les développeurs
- Documentation technique détaillée (ce document)
- Tests automatisés garantissant la stabilité du service
- Docker pour un déploiement reproductible sur n'importe quelle machine