def test_prompt1_ok(client):
    r = client.post("/api/match-prompt", json={
        "situation": "Commercial Auto",
        "level": "Structure",
        "file_type": "Summary Report",
        "data": ""
    })
    assert r.status_code == 200
    assert r.get_json()["prompt"] == "Prompt 1"

def test_missing_field(client):
    r = client.post("/api/match-prompt", json={
        "situation": "Commercial Auto",
        "level": "Structure",
        "data": ""
    })
    j = r.get_json()
    assert r.status_code == 400
    assert j["error"]["code"] == "Missing Data"

def test_invalid_combo(client):
    r = client.post("/api/match-prompt", json={
        "situation": "General Liability",
        "level": "Structure",
        "file_type": "Summary Report",
        "data": ""
    })
    j = r.get_json()
    assert r.status_code == 422
    assert j["error"]["code"] == "Invalid Prompt"
