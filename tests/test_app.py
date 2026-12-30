from fastapi.testclient import TestClient

from fast_api.app import app


def test_root_deve_retornar_ola_mundo():
    # Esse teste tem 3 etapas (AAA)
    # -A: Arrange - Arranjo
    # -A: Act - Executa a coisa (o SUT)
    # -A: Assert - Garanta que A é A

    # Arranje
    client = TestClient(app)

    # Act
    responce = client.get('/')

    # Assert
    assert responce.json() == {'message': 'Hello world!'}
