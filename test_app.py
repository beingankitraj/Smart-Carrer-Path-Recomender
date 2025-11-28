from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert "Level Up Your Career" in response.text

def test_recommendation():
    response = client.post(
        "/recommend",
        data={
            "name": "Test User",
            "gpa": "3.5",
            "skills": "Python, SQL",
            "interests": "Data Science"
        }
    )
    assert response.status_code == 200
    assert "Career Roadmap Unlocked" in response.text
    assert "Test User" in response.text
    # Check if Data Scientist is likely recommended given the inputs
    assert "Data Scientist" in response.text

if __name__ == "__main__":
    test_read_main()
    test_recommendation()
    print("All tests passed!")
