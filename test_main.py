from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
from main import app

client = TestClient(app)

# Test 1 - endpoint recommandation retourne 200
def test_recommandation_status_200():
    with patch("main.generer_recommandation") as mock_gen, \
         patch("main.collection") as mock_col, \
         patch("main.db") as mock_db:
        mock_gen.return_value = "Programme de test généré"
        mock_col.insert_one.return_value = MagicMock()
        mock_db.__getitem__.return_value.find.return_value.sort.return_value.limit.return_value = []

        response = client.post("/api/activites/recommandation", json={
            "user_id": "test_user",
            "objectif": "perte de graisse",
            "niveau": "débutant",
            "materiel": "tapis",
            "duree": 30,
            "limitations": "",
            "activites_preferees": "",
            "creneaux": "",
            "historique_performances": "",
            "frequence_cardiaque": "",
            "poids": "",
            "espace": "",
            "fatigue": ""
        })
        assert response.status_code == 200

# Test 2 - réponse contient recommendation et user_id
def test_recommandation_contenu():
    with patch("main.generer_recommandation") as mock_gen, \
         patch("main.collection") as mock_col, \
         patch("main.db") as mock_db:
        mock_gen.return_value = "Programme de test généré"
        mock_col.insert_one.return_value = MagicMock()
        mock_db.__getitem__.return_value.find.return_value.sort.return_value.limit.return_value = []

        response = client.post("/api/activites/recommandation", json={
            "user_id": "test_user",
            "objectif": "perte de graisse",
            "niveau": "débutant",
            "materiel": "tapis",
            "duree": 30,
            "limitations": "",
            "activites_preferees": "",
            "creneaux": "",
            "historique_performances": "",
            "frequence_cardiaque": "",
            "poids": "",
            "espace": "",
            "fatigue": ""
        })
        data = response.json()
        assert "recommendation" in data
        assert "user_id" in data
        assert data["user_id"] == "test_user"

# Test 3 - historique global retourne 200
def test_historique_global():
    with patch("main.collection") as mock_col:
        mock_col.find.return_value.sort.return_value.limit.return_value = []
        response = client.get("/api/activites/historique")
        assert response.status_code == 200

# Test 4 - historique par user_id retourne 200
def test_historique_user():
    with patch("main.collection") as mock_col:
        mock_col.find.return_value.sort.return_value.limit.return_value = []
        response = client.get("/api/activites/historique/test_user")
        assert response.status_code == 200

# Test 5 - champs obligatoires manquants retourne 422
def test_champs_manquants():
    response = client.post("/api/activites/recommandation", json={
        "user_id": "test_user"
    })
    assert response.status_code == 422

# Test 6 - feedback retourne 200
def test_feedback_status_200():
    with patch("main.db") as mock_db:
        mock_db.__getitem__.return_value.insert_one.return_value = MagicMock()
        response = client.post("/api/activites/feedback", json={
            "user_id": "test_user",
            "note": 4,
            "commentaire": "Très bon programme"
        })
        assert response.status_code == 200

# Test 7 - get feedback par user_id retourne 200
def test_get_feedback_user():
    with patch("main.db") as mock_db:
        mock_db.__getitem__.return_value.find.return_value.sort.return_value.limit.return_value = []
        response = client.get("/api/activites/feedback/test_user")
        assert response.status_code == 200

# Test 8 - services generer_recommandation
def test_generer_recommandation():
    with patch("services.hf_client") as mock_client:
        mock_response = MagicMock()
        mock_response.choices[0].message.content = "Programme test"
        mock_client.chat_completion.return_value = mock_response

        from services import generer_recommandation
        result = generer_recommandation(
            objectif="perte de graisse",
            niveau="débutant",
            materiel="tapis",
            duree=30,
            limitations="",
            activites_preferees="",
            creneaux="",
            historique_performances="",
            frequence_cardiaque="",
            poids="",
            espace="",
            fatigue="",
            feedbacks_precedents=[]
        )
        assert result == "Programme test"