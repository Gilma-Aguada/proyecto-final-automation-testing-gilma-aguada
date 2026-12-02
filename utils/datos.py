import csv
import json
from pathlib import Path


def _ruta_dato(nombre_archivo: str) -> Path:
    """Devuelve la ruta absoluta hacia un archivo dentro de la carpeta datos/."""
    base_dir = Path(__file__).resolve().parent.parent
    return base_dir / "datos" / nombre_archivo


def cargar_csv(nombre_archivo: str) -> list[dict]:
    """Lee un CSV desde datos/ y devuelve una lista de diccionarios normalizados."""
    ruta = _ruta_dato(nombre_archivo)
    if not ruta.exists():
        raise FileNotFoundError(f"No se encontro el archivo CSV: {ruta}")

    filas = []
    with ruta.open(mode="r", encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            limpia = {
                clave.strip(): valor.strip()
                for clave, valor in fila.items()
                if clave is not None and valor is not None
            }
            if "valido" in limpia:
                limpia["valido"] = limpia["valido"].lower() == "true"
            filas.append(limpia)
    return filas


def cargar_json(nombre_archivo: str):
    """Lee un JSON desde datos/ y devuelve su estructura parseada."""
    ruta = _ruta_dato(nombre_archivo)
    if not ruta.exists():
        raise FileNotFoundError(f"No se encontro el archivo JSON: {ruta}")

    with ruta.open(mode="r", encoding="utf-8-sig") as archivo:
        return json.load(archivo)