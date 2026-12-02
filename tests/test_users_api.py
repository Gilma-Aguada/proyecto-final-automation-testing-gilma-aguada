import pytest
import requests
from utils.logger import obtener_logger

BASE_URL = "https://reqres.in/api"
logger = obtener_logger("test_users_api")


@pytest.mark.api
def test_obtener_usuarios_api():
    url = f"{BASE_URL}/users"
    logger.info(f"Consultando lista de usuarios en {url} (page=1)")
    response = requests.get(url, params={"page": 1}, timeout=10)
    logger.info(f"Respuesta GET recibida con status {response.status_code}")

    assert response.status_code == 200, (
        f"Error en la petición GET, status code: {response.status_code}"
    )

    body = response.json()
    assert "data" in body, "La respuesta no contiene la clave 'data'"
    lista_usuarios = body["data"]
    assert len(lista_usuarios) > 0, "La lista de usuarios vino vacía"

    claves_requeridas = ["id", "email", "first_name", "last_name", "avatar"]

    for usuario in lista_usuarios:
        for clave in claves_requeridas:
            assert clave in usuario, (
                f"El usuario id={usuario.get('id')} no contiene la clave '{clave}'"
            )

        assert usuario["avatar"].startswith("http"), (
            f"El avatar de {usuario['first_name']} no es una URL válida"
        )

    logger.info(f"Validados {len(lista_usuarios)} usuarios correctamente")


@pytest.mark.api
def test_eliminar_usuario_api():
    url = f"{BASE_URL}/users/2"
    logger.info(f"Enviando DELETE a {url}")
    response = requests.delete(url, timeout=10)
    logger.info(f"Respuesta DELETE recibida con status {response.status_code}")

    assert response.status_code == 204, (
        f"Se esperaba status 204 al eliminar, pero se obtuvo {response.status_code}"
    )
    assert response.text == "", "La respuesta DELETE 204 debería venir vacía"
    logger.info("Eliminación de usuario validada correctamente")


@pytest.mark.api
def test_crear_y_consultar_usuario_encadenado():
    url_usuarios = f"{BASE_URL}/users"
    payload = {"name": "Gilma", "job": "QA Automation"}
    logger.info(f"Creando usuario con POST en {url_usuarios}: {payload}")
    creacion = requests.post(url_usuarios, json=payload, timeout=10)
    logger.info(f"Respuesta POST recibida con status {creacion.status_code}")

    assert creacion.status_code == 201, (
        f"Se esperaba status 201 al crear, pero se obtuvo {creacion.status_code}"
    )

    datos_creados = creacion.json()
    assert "id" in datos_creados, "La respuesta de creación no devolvió 'id'"
    assert datos_creados["name"] == payload["name"]
    assert datos_creados["job"] == payload["job"]

    recurso_id = datos_creados["id"]
    url_consulta = f"{url_usuarios}/{recurso_id}"
    logger.info(f"Consultando recurso creado con GET en {url_consulta}")
    consulta = requests.get(url_consulta, timeout=10)
    logger.info(f"Respuesta GET encadenado recibida con status {consulta.status_code}")

    assert consulta.status_code in (200, 404), (
        f"Status inesperado al consultar el recurso {recurso_id}: {consulta.status_code}"
    )