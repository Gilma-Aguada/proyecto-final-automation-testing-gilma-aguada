import pytest
import requests
from utils.logger import obtener_logger

logger = obtener_logger("test_login_api")

casos_login = [
    # Login válido: espera 200 y token
    (
        {"email": "eve.holt@reqres.in", "password": "cityslicka"},
        200,
        True,
    ),
    # Login sin contraseña: espera 400 y mensaje de error
    (
        {"email": "eve.holt@reqres.in"},
        400,
        False,
    ),
]


@pytest.mark.api
@pytest.mark.parametrize("payload, status_esperado, requiere_token", casos_login)
def test_login_api_parametrizado(payload, status_esperado, requiere_token):
    url = "https://reqres.in/api/login"
    email = payload.get("email", "")
    logger.info(f"Enviando POST a {url} para email='{email}' (esperado={status_esperado})")

    response = requests.post(url, json=payload, timeout=10)
    logger.info(f"Respuesta recibida con status {response.status_code}")

    assert response.status_code == status_esperado, (
        f"Se esperaba status {status_esperado} pero se obtuvo {response.status_code}"
    )

    data = response.json()

    if requiere_token:
        assert "token" in data, "La respuesta no contiene la clave 'token'"
        assert len(data["token"]) > 0, "El token devuelto está vacío"
        logger.info("Token de login validado correctamente")
    else:
        assert "error" in data, "La respuesta de error no contiene la clave 'error'"
        logger.info(f"Error de login validado: {data['error']}")