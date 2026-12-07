import sqlite3
from Disp import DISPOSITIVOS, CANSANCIO

BASE = "encuesta.db"

def conectar():
    con = sqlite3.connect(BASE)
    con.row_factory = sqlite3.Row
    
    return con

def crear_tabla():
    with conectar() as conection:
        conection.execute("""
                            CREATE TABLE IF NOT EXISTS respuestas (
                                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                                fecha         TEXT    NOT NULL,
                                edad          INTEGER NOT NULL CHECK (edad BETWEEN 5 AND 50),
                                dispositivo   TEXT    NOT NULL,
                                horas_pantalla REAL   NOT NULL CHECK (horas_pantalla BETWEEN 0 AND 24),
                                cansancio_ojos INTEGER NOT NULL CHECK (cansancio_ojos BETWEEN 0 AND 3),
                                celular_noche INTEGER NOT NULL CHECK (celular_noche IN (0, 1))
                            )
                          """)

def validaciones(form):
    errores = {}
    datos = {}

    # Variable discreta -> int
    try:
        datos["edad"] = int(form.get("edad", ""))
        if not 5 <= datos["edad"] <= 50:
            errores["edad"] = "La edad debe estar entre 5 y 50."
    except ValueError:
        errores["edad"] = "Escribe la edad con números, por ejemplo 12."

    # Variable categórica -> str de una lista cerrada
    
    datos["dispositivo"] = form.get("dispositivo", "")
    if datos["dispositivo"] not in DISPOSITIVOS:
        errores["dispositivo"] = "Elige un dispositivo de la lista."

    # Variable continua -> float
    try:
        datos["horas_pantalla"] = float(form.get("horas_pantalla", "").replace(",", "."))
        if not 0 <= datos["horas_pantalla"] <= 24:
            errores["horas_pantalla"] = "Un día tiene entre 0 y 24 horas."
    except ValueError:
        errores["horas_pantalla"] = "Escribe las horas con números, por ejemplo 2.5"

    # Variable ordinal -> guardamos la posición (0, 1, 2, 3)
    nivel = form.get("cansancio_ojos", "")
    if nivel in CANSANCIO:
        datos["cansancio_ojos"] = CANSANCIO.index(nivel)
    else:
        errores["cansancio_ojos"] = "Elige una opción."

    # Variable sí/no -> bool (SQLite lo guarda como 0 o 1)
    respuesta = form.get("celular_noche", "")
    if respuesta in ("si", "no"):
        datos["celular_noche"] = respuesta == "si"
    else:
        errores["celular_noche"] = "Responde sí o no."

    return datos, errores
