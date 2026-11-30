import os

from flask import Flask

from database import db
from routes import bp

app = Flask(__name__)
app.secret_key = "avaliacao_final_ds1"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["UPLOAD_FOLDER"] = os.path.join("static", "uploads")

app.register_blueprint(bp)
db.init_app(app)

from database import db
from models import Categoria
from routes import *


def criar_categorias():
    # -------------------------
    # CURSOS
    # -------------------------
    categorias = ["Eletronico", "Ferramenta", "Acessório"]

    for nome in categorias:
        existe = Categoria.query.filter_by(nome=nome).first()
        if not existe:
            db.session.add(Categoria(nome=nome))

    db.session.commit()


def main():

    with app.app_context():
        # Cria a pasta de upload caso não exista
        os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
        print("URI configurada:", app.config["SQLALCHEMY_DATABASE_URI"])
        print("Banco utilizado:", db.engine.url.database)

        db.create_all()
        criar_categorias()
        print("Tabelas criadas com sucesso!")

    app.run(debug=True)


if __name__ == "__main__":
    main()
