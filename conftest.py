from datetime import datetime
from pathlib import Path
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from utils.logger import obtener_logger

logger = obtener_logger("conftest")


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    logger.info("Iniciando navegador Chrome")
    service = Service(ChromeDriverManager().install())
    navegador = webdriver.Chrome(service=service, options=options)
    try:
        navegador.maximize_window()
        yield navegador
    finally:
        logger.info("Cerrando navegador Chrome")
        navegador.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        if report.passed:
            logger.info(f"Test PASSED: {item.nodeid} ({report.duration:.2f}s)")
        elif report.failed:
            logger.error(f"Test FAILED: {item.nodeid} ({report.duration:.2f}s)")
            if report.longreprtext:
                logger.error(f"Detalle del fallo en {item.nodeid}: {report.longreprtext}")

            navegador = item.funcargs.get("driver")
            if navegador:
                screens_dir = Path("reports/screens")
                screens_dir.mkdir(parents=True, exist_ok=True)
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                nombre_limpio = item.name.replace("/", "_").replace("\\", "_")
                ruta_captura = screens_dir / f"{timestamp}_{nombre_limpio}.png"

                try:
                    navegador.save_screenshot(str(ruta_captura))
                    logger.info(f"Captura guardada en: {ruta_captura}")

                    pytest_html = item.config.pluginmanager.getplugin("html")
                    if pytest_html is not None:
                        extras = list(getattr(report, "extras", []))
                        # pytest-html 4.x usa extras.image para incrustar la captura en el reporte
                        extras.append(pytest_html.extras.image(str(ruta_captura), name="Captura en fallo"))
                        report.extras = extras
                except Exception as exc:
                    logger.warning(f"No se pudo capturar pantalla para '{item.name}': {exc}")