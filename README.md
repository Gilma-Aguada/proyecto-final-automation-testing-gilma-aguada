# 🧪 Proyecto Final: Automatización de Pruebas QA (UI y API)

Suite de pruebas automatizadas desarrollada en **Python** con **Pytest**, **Selenium WebDriver** y **`requests`**, estructurada bajo el patrón **Page Object Model (POM)** y orientada a validar flujos de interfaz web (UI) y servicios de API con trazabilidad mediante logs, capturas de pantalla ante fallos y reportes HTML.

---

## 🎯 Propósito del proyecto

El objetivo de este proyecto es verificar de forma automatizada y repetible el comportamiento funcional de la suite de pruebas:

- **Pruebas de interfaz web (UI):** Validación de inicio de sesión parametrizada desde datos externos (`CSV`) y gestión de productos/carrito (`JSON`) aplicando el patrón **Page Object Model (POM)** para separar los selectores y acciones de la lógica de cada test.
- **Pruebas de API:** Verificación de endpoints y respuestas HTTP (autenticación y usuarios) utilizando `requests`.
- **Evidencia y diagnóstico:** Registro cronológico de eventos en archivo de log, captura automática de pantalla cuando falla una prueba UI y generación de reportes visuales en HTML.
- **Calidad y trazabilidad:** Mantener un historial ordenado de cambios con Git y GitHub mediante commits descriptivos y trabajo con ramas fusionadas a `main`.

---

## 🛠️ Tecnologías utilizadas

| Tecnología / Herramienta | Rol en el proyecto |
| :--- | :--- |
| **Python** | Lenguaje principal para pruebas, Page Objects, utilidades y carga de datos. |
| **Pytest** | Framework de ejecución de pruebas, fixtures, parametrización y reportes. |
| **Selenium WebDriver** | Automatización del navegador para interacción y aserciones en la interfaz web. |
| **webdriver-manager** | Descarga y gestión automática del driver compatible con el navegador. |
| **requests** | Envío de peticiones HTTP y validación de códigos de estado y payloads de API. |
| **pytest-html** | Generación de reportes HTML legibles con resumen de ejecución y evidencia. |
| **python-dotenv** | Manejo de variables de entorno y configuración cuando se requiera. |
| **Git y GitHub** | Control de versiones local, ramas, fusiones (`merge`) y repositorio remoto. |

---

## 📁 Estructura del proyecto

```text
proyecto-final-automation-testing-gilma-aguada/
├── assets/
│   └── style.css                # Estilos personalizados asociados al reporte/presentación
├── datos/
│   ├── login.csv                # Casos y credenciales de prueba para login
│   └── productos.json           # Datos de productos para pruebas de carrito
├── logs/
│   └── suite.log                # Registro detallado de ejecución y diagnóstico
├── pages/
│   ├── cart_page.py             # Page Object de la vista del carrito
│   ├── inventory_page.py        # Page Object del catálogo/inventario
│   └── login_page.py            # Page Object de la pantalla de login
├── reports/
│   ├── screens/                 # Capturas de pantalla generadas ante fallos
│   └── reporte.html             # Reporte HTML de resultados de Pytest
├── tests/
│   ├── test_carrito_json.py     # Pruebas UI de carrito parametrizadas con JSON
│   ├── test_login_api.py        # Pruebas de API de login/autenticación
│   ├── test_login_csv.py        # Pruebas UI de login parametrizadas con CSV
│   └── test_users_api.py        # Pruebas de API de gestión/consulta de usuarios
├── utils/
│   ├── datos.py                 # Lectura y parseo de archivos CSV y JSON
│   ├── helpers.py               # Funciones auxiliares (esperas, capturas, utilidades)
│   └── logger.py                # Configuración centralizada del logger
├── .gitignore                   # Archivos y carpetas excluidos del control de versiones
├── conftest.py                  # Fixtures compartidas, hooks y captura ante fallos
├── pytest.ini                   # Configuración de Pytest (rutas, marcadores, opciones)
├── README.md                    # Documentación general del proyecto
└── requirements.txt             # Dependencias exactas del entorno Python

```
## ⚙️ Instalación de dependencias
1- Clonar el repositorio:

git clone https://github.com/Gilma-Aguada/proyecto-final-automation-testing-gilma-aguada.git

2- Acceder al directorio del proyecto:

cd proyecto-final-automation-testing-gilma-aguada

3- Instalar las dependencias:

pip install -r requirements.txt

## ▶️ ¿Cómo ejecutar las pruebas?

Para ejecutar toda la suite de pruebas:

```bash
pytest
```

Para ejecutar únicamente las pruebas UI:

```bash
pytest tests/test_login_csv.py
pytest tests/test_carrito_json.py
```

Para ejecutar únicamente las pruebas API:

```bash
pytest tests/test_login_api.py
pytest tests/test_users_api.py
```

Para generar el reporte HTML:

```bash
pytest --html=reports/reporte.html --self-contained-html
```

---

## 📊 ¿Cómo interpretar los reportes generados?

Al finalizar la ejecución, Pytest genera un reporte HTML con el resultado de las pruebas ejecutadas.

El reporte permite visualizar:

- Cantidad de pruebas ejecutadas.
- Pruebas aprobadas.
- Pruebas fallidas.
- Tiempo de ejecución.
- Detalle de errores encontrados.

Las capturas de pantalla generadas ante fallos se almacenan en:

```text
reports/screens/
```

El registro detallado de ejecución puede consultarse en:

```text
logs/suite.log
```

El reporte HTML generado se encuentra en:

```text
reports/reporte.html
```

---


