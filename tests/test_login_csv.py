import pytest
from pages.login_page import LoginPage
from utils.datos import cargar_csv
from utils.logger import obtener_logger

logger = obtener_logger("test_login_csv")
usuarios_data = cargar_csv("login.csv")


@pytest.mark.ui
@pytest.mark.parametrize("datos_usuario", usuarios_data)
def test_login_con_csv(driver, datos_usuario):
    """Prueba el inicio de sesión parametrizado con datos de login.csv."""
    usuario = datos_usuario["usuario"]
    password = datos_usuario["password"]
    es_valido = datos_usuario["valido"]

    logger.info(f"Ejecutando login con usuario='{usuario}' (valido={es_valido})")
    login = LoginPage(driver).abrir()
    login.hacer_login(usuario, password)

    if es_valido:
        assert "/inventory.html" in driver.current_url, (
            f"El usuario válido '{usuario}' no ingresó a /inventory.html"
        )
        logger.info(f"Login exitoso verificado para '{usuario}'")
    else:
        mensaje_error = login.obtener_mensaje_error()
        assert mensaje_error != "", (
            f"El usuario inválido/bloqueado '{usuario}' no mostró mensaje de error"
        )
        logger.info(f"Error de login verificado para '{usuario}': {mensaje_error}")