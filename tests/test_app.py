import sys
import os

sys.path.insert(0, os.path.abspath("src"))

from app import app


def test_home_status_code():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_home_contains_title():
    client = app.test_client()
    response = client.get("/")
    assert b"TaskFlow - Gerenciador de Tarefas" in response.data