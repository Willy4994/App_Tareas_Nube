from flask import Flask, render_template, request, redirect, url_for, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)

# Base de datos local por defecto. En la nube se puede cambiar con DATABASE_URL.
database_url = os.environ.get("DATABASE_URL", "sqlite:///tareas.db")
if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql://", 1)

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Tarea(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(120), nullable=False)
    descripcion = db.Column(db.Text, nullable=True)
    completada = db.Column(db.Boolean, default=False)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)

@app.before_request
def crear_tablas():
    db.create_all()

@app.route("/")
def index():
    tareas = Tarea.query.order_by(Tarea.fecha_creacion.desc()).all()
    return render_template("index.html", tareas=tareas)

@app.route("/crear", methods=["POST"])
def crear_tarea():
    titulo = request.form.get("titulo")
    descripcion = request.form.get("descripcion")

    if titulo:
        nueva_tarea = Tarea(titulo=titulo, descripcion=descripcion)
        db.session.add(nueva_tarea)
        db.session.commit()

    return redirect(url_for("index"))

@app.route("/completar/<int:id>")
def completar_tarea(id):
    tarea = Tarea.query.get_or_404(id)
    tarea.completada = not tarea.completada
    db.session.commit()
    return redirect(url_for("index"))

@app.route("/eliminar/<int:id>")
def eliminar_tarea(id):
    tarea = Tarea.query.get_or_404(id)
    db.session.delete(tarea)
    db.session.commit()
    return redirect(url_for("index"))

@app.route("/api/tareas")
def api_tareas():
    tareas = Tarea.query.all()
    resultado = []

    for tarea in tareas:
        resultado.append({
            "id": tarea.id,
            "titulo": tarea.titulo,
            "descripcion": tarea.descripcion,
            "completada": tarea.completada,
            "fecha_creacion": tarea.fecha_creacion.strftime("%Y-%m-%d %H:%M:%S")
        })

    return jsonify(resultado)

if __name__ == "__main__":
    app.run(debug=True)