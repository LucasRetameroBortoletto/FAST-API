from http import HTTPStatus


def test_root_deve_retornar_ola_mundo(client):
    # Esse teste tem 3 etapas (AAA)
    # -A: Arrange - Arranjo
    # -A: Act - Executa a coisa (o SUT)
    # -A: Assert - Garanta que A é A

    # Arranje
    # O test client vem do confTest o propio pytest
    # se encarrega de importar o arquivo

    # Act
    responce = client.get('/')

    # Assert
    assert responce.json() == {'message': 'Hello world!'}


def test_html(client):

    response = client.get('/msg')

    assert (
        """

    <!DOCTYPE html>
    <html>
    <body>

    <h1> Olá mundo </h1>

    </body>
    </html>
"""
        in response.text
    )


def test_create_user(client):

    responce = client.post(
        '/users/',
        json={
            'username': 'alice',
            'email': 'alice@alice.com',
            'password': 'secret',
        },
    )

    assert responce.status_code == HTTPStatus.CREATED
    assert responce.json() == {
        'id': 1,
        'username': 'alice',
        'email': 'alice@alice.com',
    }


def test_read_users(client):
    responce = client.get('/users/')

    assert responce.status_code == HTTPStatus.OK
    assert responce.json() == {
        'users': [
            {
                'id': 1,
                'username': 'alice',
                'email': 'alice@alice.com',
            },
        ]
    }


def test_find_by_id(client):
    response = client.get('/users/1')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'username': 'alice',
        'email': 'alice@alice.com',
        'id': 1
    }


def test_error_find_by_id(client):
    response = client.get('/users/-50')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {
        'detail': 'Id não existente'
    }


def test_update_user(client):
    response = client.put(
        '/users/1',
        json={
            'username': 'narin',
            'email': 'narin@narin.com',
            'password': 'secret',
        },
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'username': 'narin',
        'email': 'narin@narin.com',
        'id': 1,
    }


def test_error_update_user(client):
    result = client.put(
        '/users/-50',
        json={
            'username': 'narin',
            'email': 'narin@narin.com',
            'password': 'narindasnarins',
        },
    )

    assert result.status_code == HTTPStatus.NOT_FOUND
    assert result.json() == {
        'detail': 'User not found --> -50,please try again'
    }


def test_error_delete_user(client):
    response = client.delete('/users/-50')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {
        'detail': 'User not found --> -50,please try again'
    }


def test_delete_user(client):
    response = client.delete('/users/1')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'username': 'narin',
        'email': 'narin@narin.com',
        'id': 1,
    }
