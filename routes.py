import os
from flask import render_template, request, redirect, flash
from werkzeug.utils import secure_filename
from app import app

# ARMAZENAMENTO TEMPORÁRIO (Os dados somem ao reiniciar o servidor!)
produtos_temp = []
contador_id = 1

@app.route("/")
def index():
    busca = request.args.get("busca", "").strip()
    return render_template("index.html", produtos=produtos_temp, busca=busca)

@app.route("/salvar", methods=["POST"])
def salvar():
    global contador_id
    nome = request.form.get("nome", "")
    preco = float(request.form.get("preco", 0))

    arquivo = request.files.get("foto")
    nome_imagem = "padrao.png"
    if arquivo and arquivo.filename != "":
        nome_imagem = secure_filename(arquivo.filename)
        arquivo.save(os.path.join(app.config["UPLOAD_FOLDER"], nome_imagem))

    # Salva apenas em um dicionário temporário na memória
    novo = {
        "id": contador_id,
        "nome": nome,
        "preco": preco,
        "imagem": nome_imagem
    }
    produtos_temp.append(novo)
    contador_id += 1
    
    flash("Salvo temporariamente na memória!", "success")
    return redirect("/")

@app.route("/excluir/<int:id>")
def excluir(id):
    global produtos_temp
    produtos_temp = [p for p in produtos_temp if p["id"] != id]
    return redirect("/")