APP = {
    "company": "Google",
    "role": "Software Engineering Intern",
    "package": "₹15 LPA",
    "location": "Bengaluru",
    "date_applied": "2026-11-25",
}
PROJECT = {
    "title": "CreditWatch",
    "github_url": "https://github.com/user/credit-watch",
    "tech_stack": ["Python", "XGBoost"],
}


def test_health(client):
    assert client.get("/api/health").json() == {"status": "ok"}


def test_create_and_list_application(client):
    response = client.post("/api/applications", json=APP)
    assert response.status_code == 201
    created = response.json()
    assert created["company"] == "Google"
    assert created["status"] == "Applied"

    listed = client.get("/api/applications").json()
    assert len(listed) == 1
    assert listed[0]["id"] == created["id"]


def test_edit_application(client):
    app_id = client.post("/api/applications", json=APP).json()["id"]
    response = client.put(f"/api/applications/{app_id}", json={**APP, "company": "Alphabet"})
    assert response.status_code == 200
    assert response.json()["company"] == "Alphabet"


def test_update_application_status(client):
    app_id = client.post("/api/applications", json=APP).json()["id"]
    response = client.put(f"/api/applications/{app_id}/status", json={"status": "Interview"})
    assert response.status_code == 200
    assert client.get("/api/applications").json()[0]["status"] == "Interview"


def test_invalid_status_is_rejected(client):
    app_id = client.post("/api/applications", json=APP).json()["id"]
    response = client.put(f"/api/applications/{app_id}/status", json={"status": "Bogus"})
    assert response.status_code == 422


def test_number_as_company_is_rejected(client):
    response = client.post("/api/applications", json={**APP, "company": 123})
    assert response.status_code == 422


def test_delete_application(client):
    app_id = client.post("/api/applications", json=APP).json()["id"]
    assert client.delete(f"/api/applications/{app_id}").status_code == 204
    assert client.get("/api/applications").json() == []
    assert client.delete(f"/api/applications/{app_id}").status_code == 404


def test_project_create_list_delete(client):
    created = client.post("/api/projects", json=PROJECT)
    assert created.status_code == 201
    assert created.json()["tech_stack"] == ["Python", "XGBoost"]
    assert len(client.get("/api/projects").json()) == 1
    assert client.delete(f"/api/projects/{created.json()['id']}").status_code == 204


def test_project_without_tech_stack_is_rejected(client):
    response = client.post("/api/projects", json={**PROJECT, "tech_stack": []})
    assert response.status_code == 422


def test_hot_lead_flow(client):
    created = client.post("/api/leads", json={"company": "NVIDIA", "role": "AI/ML Intern"})
    assert created.status_code == 201
    assert created.json()["deadline"] is None
    assert len(client.get("/api/leads").json()) == 1
    assert client.delete(f"/api/leads/{created.json()['id']}").status_code == 204