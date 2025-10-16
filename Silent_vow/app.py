from flask import Flask, render_template, request, redirect
import datetime

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        tipo = request.form.get("tipo")
        nombre_denunciante = request.form.get("nombre_denunciante", "Anónimo")
        nombre_acusado = request.form.get("nombre_acusado")
        descripcion = request.form.get("descripcion")

        with open("denuncias.txt", "a", encoding="utf-8") as file:
            file.write(f"--- Nueva denuncia ---\n")
            file.write(f"Fecha: {datetime.datetime.now()}\n")
            file.write(f"Tipo: {tipo}\n")
            file.write(f"Denunciante: {nombre_denunciante}\n")
            file.write(f"Acusado: {nombre_acusado}\n")
            file.write(f"Descripción: {descripcion}\n\n")

        return redirect("/gracias")

    return render_template("index.html")

@app.route("/gracias")
def gracias():
    return "<h2>Gracias por enviar tu denuncia. Tu reporte ha sido recibido.</h2>"

if __name__ == "__main__":
    app.run(debug=True)