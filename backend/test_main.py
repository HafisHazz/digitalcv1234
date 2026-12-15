from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health_check() -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "hafis-portfolio-api",
    }


def test_get_portfolio() -> None:
    response = client.get("/api/portfolio")
    assert response.status_code == 200
    payload = response.json()
    assert payload["hero"]["greeting"] == "Hi, i'm hafis"
    assert payload["hero"]["github_url"] == "https://github.com/HafisHazz"
    assert payload["github_profile_url"] == "https://github.com/HafisHazz"
    assert len(payload["marquee_skills"]) == 24
    assert len(payload["skills"]) == 11
    assert len(payload["experience"]) == 1
    assert payload["experience"][0]["company"] == "Ucpro"
    assert len(payload["projects"]) == 10
    assert len(payload["more_repos"]) == 4
    assert all(
        proj["repo_url"].startswith("https://github.com/HafisHazz/")
        for proj in payload["projects"]
    )
    assert len(payload["education"]) == 1
    assert len(payload["certifications"]) == 16
    assert len(payload["achievements"]) == 3
    assert payload["contact"]["email"] == "hafispmh755@gmail.com"
    assert any(
        link["href"] == "https://github.com/HafisHazz"
        for link in payload["contact"]["links"]
    )


def test_get_experience() -> None:
    response = client.get("/api/experience")
    assert response.status_code == 200
    experience = response.json()
    assert len(experience) == 1
    assert experience[0]["role"] == "PHP Laravel Developer (Junior Developer)"
    assert len(experience[0]["highlights"]) == 8


def test_get_projects_filter() -> None:
    response = client.get("/api/projects", params={"tag": "rfm"})
    assert response.status_code == 200
    projects = response.json()
    assert len(projects) == 1
    assert projects[0]["title"] == "Retail Sales & RFM Customer Analytics"


def test_serve_built_react_spa() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert '<div id="root"></div>' in response.text


def test_serve_profile_photo() -> None:
    response = client.get("c pic-clean.png")
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("image/")
    assert len(response.content) > 1000
