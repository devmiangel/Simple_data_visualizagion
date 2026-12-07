from flask import Flask, render_template, request, redirect, url_for
import DB
import Disp
from datetime import datetime

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def encuesta():
    
    errores = {}    
    
    if request.method == 'POST':
       datos, errores = DB.validaciones(request.form) 
       
       if not errores:
            with DB.conectar() as con:
                con.execute(
                    "INSERT INTO respuestas (fecha, edad, dispositivo, horas_pantalla, "
                    "cansancio_ojos, celular_noche) VALUES (?, ?, ?, ?, ?, ?)",
                    (datetime.now().isoformat(timespec="seconds"), datos["edad"],
                     datos["dispositivo"], datos["horas_pantalla"],
                     datos["cansancio_ojos"], datos["celular_noche"]),
                )
            return redirect(url_for("gracias"))

    
    return render_template("encuesta.html", errores= errores, form= request.form, dispositivos= Disp.DISPOSITIVOS, cansancion= Disp.CANSANCIO)

@app.route("/gracias")
def gracias():
    with DB.conectar() as con:
        total = con.execute("SELECT COUNT(*) FROM respuestas").fetchone()[0]
    return render_template("gracias.html", total=total)




if __name__ == "__main__":
    DB.crear_tabla()
    app.run(debug=True)