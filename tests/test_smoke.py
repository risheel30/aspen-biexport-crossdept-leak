def test_health(client):
    assert client.get("/health").json()["status"] == "ok"


def test_me(client, auth_nidhi):
    r = client.get("/me", headers=auth_nidhi)
    assert r.status_code == 200
    assert r.json()["dept_id"] == "dept-mktg"


def test_list_datasets_scoped_to_department(client, auth_nidhi):
    r = client.get("/datasets", headers=auth_nidhi)
    ids = {d["id"] for d in r.json()["datasets"]}
    assert "ds-mktg-1" in ids


def test_read_own_dataset_metadata(client, auth_nidhi):
    r = client.get("/datasets/ds-mktg-1", headers=auth_nidhi)
    assert r.status_code == 200
    assert r.json()["name"] == "Campaign Spend"


def test_search_returns_matches(client, auth_nidhi):
    r = client.get("/datasets/search", headers=auth_nidhi, params={"q": "campaign"})
    ids = {d["id"] for d in r.json()["results"]}
    assert "ds-mktg-1" in ids


def test_export_own_dataset(client, auth_nidhi):
    r = client.get("/datasets/ds-mktg-1/export", headers=auth_nidhi)
    assert r.status_code == 200
    assert len(r.json()["rows"]) == 2
