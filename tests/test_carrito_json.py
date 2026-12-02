import pytest
from pages.login_page import LoginPage
from utils.datos import cargar_json
from utils.logger import obtener_logger

logger = obtener_logger("test_carrito_json")
productos_data = cargar_json("productos.json")


@pytest.mark.ui
@pytest.mark.parametrize("producto", productos_data)
def test_agregar_producto_desde_json_al_carrito(driver, producto):
    """Verifica el producto de productos.json en el catálogo y lo agrega al carrito."""
    nombre_producto = producto["nombre_producto"]
    logger.info(f"Iniciando prueba de carrito con producto='{nombre_producto}'")

    inventario = LoginPage(driver).abrir().hacer_login("standard_user", "secret_sauce")
    logger.info("Sesión iniciada; consultando productos disponibles en el catálogo")
    nombres_disponibles = inventario.obtener_nombres_productos()

    assert nombre_producto in nombres_disponibles, (
        f"El producto '{nombre_producto}' no se encontró en el catálogo."
    )
    logger.info(f"Producto '{nombre_producto}' encontrado; agregando al carrito")

    carrito = inventario.agregar_producto_por_nombre(nombre_producto).ir_al_carrito()
    productos_en_carrito = carrito.obtener_productos_en_carrito()
    assert inventario.obtener_contador_carrito() >= 1 or nombre_producto in productos_en_carrito
    assert nombre_producto in productos_en_carrito, (
        f"El producto '{nombre_producto}' no apareció en el carrito."
    )
    logger.info(f"Producto '{nombre_producto}' verificado en el carrito correctamente")