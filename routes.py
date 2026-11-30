import os
from decimal import Decimal, InvalidOperation

from flask import Blueprint, current_app, flash, redirect, render_template, request
from werkzeug.utils import secure_filename

from database import db
from models import Categoria, Produto

EXTENSOES_PERMITIDAS = {"png", "jpg", "jpeg", "gif", "webp"}
IMAGEM_PADRAO = "padrao.jpg"

bp = Blueprint("main", __name__)


def arquivo_permitido(filename):
    """Verifica se a extensão do arquivo é permitida."""
    return (
        "." in filename and filename.rsplit(".", 1)[1].lower() in EXTENSOES_PERMITIDAS
    )


def salvar_imagem(arquivo):
    """Salva a imagem usando seu nome original."""
    nome_imagem = secure_filename(arquivo.filename)

    caminho = os.path.join(
        current_app.config["UPLOAD_FOLDER"],
        nome_imagem,
    )

    arquivo.save(caminho)

    return nome_imagem


def remover_imagem(nome_imagem):
    """Remove a imagem física, preservando a imagem padrão."""
    if not nome_imagem or nome_imagem == IMAGEM_PADRAO:
        return

    caminho = os.path.join(
        current_app.config["UPLOAD_FOLDER"],
        os.path.basename(nome_imagem),
    )

    if os.path.isfile(caminho):
        try:
            os.remove(caminho)
        except OSError:
            current_app.logger.exception(
                "Erro ao remover imagem: %s",
                nome_imagem,
            )

@bp.route("/")
def index():
    busca = request.args.get("busca", "").strip()

    consulta = Produto.query

    if busca:
        consulta = consulta.filter(Produto.nome.ilike(f"%{busca}%"))

    produtos = consulta.order_by(Produto.nome.asc()).all()

    categorias = Categoria.query.order_by(Categoria.nome.asc()).all()

    return render_template(
        "index.html",
        categorias=categorias,
        produtos=produtos,
        busca=busca,
    )


@bp.route("/salvar", methods=["POST"])
def salvar():
    nome = request.form.get("nome", "")
    preco = Decimal(request.form.get("preco", 0))
    categoria_id = request.form.get("categoria")
    categoria = db.session.get(Categoria, categoria_id)

    arquivo = request.files.get("foto")
    nome_imagem = "padrao.jpg"

    if not nome or not preco or not categoria:
        flash("Todos os campos são obrigatórios", "danger")
        return redirect("/")

    if not categoria:
        flash("Categoria inválida", "danger")
        return redirect("/")

    if len(nome) < 3:
        flash("O nome deve conter mais de 3 letras", "danger")
        return redirect("/")

    if preco <= 0:
        flash("O Preço deve ser maior que zero", "danger")
        return redirect("/")

    if arquivo and arquivo.filename != "":
        if not arquivo_permitido(arquivo.filename):
            flash("Extensão de arquivo não permitida. Use PNG, JPG, ou webp.", "danger")
            return redirect("/")

        nome_imagem = secure_filename(arquivo.filename)
        arquivo.save(os.path.join(app.config["UPLOAD_FOLDER"], nome_imagem))

    novo_produto = Produto(
        nome=nome,
        categoria_id=categoria.id,
        preco=preco,
        imagem=nome_imagem,
    )

    db.session.add(novo_produto)
    db.session.commit()

    flash("Salvo no banco de dados!", "success")
    return redirect("/")


@bp.route("/excluir/<int:produto_id>")
def excluir(produto_id):
    produto = db.session.get(Produto, produto_id)

    if not produto:
        return "Produto não encontrado", 404

    nome_imagem = produto.imagem

    try:
        db.session.delete(produto)
        db.session.commit()

    except Exception:
        db.session.rollback()
        raise

    remover_imagem(nome_imagem)

    flash("Produto excluído com sucesso!", "success")
    return redirect("/")


@bp.route("/editar/<int:produto_id>", methods=["GET", "POST"])
def editar(produto_id):
    produto = db.session.get(Produto, produto_id)

    if not produto:
        return "Produto não encontrado", 404

    categorias = Categoria.query.order_by(
        Categoria.nome.asc()
    ).all()

    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        preco_texto = request.form.get("preco", "").strip()
        categoria_id = request.form.get("categoria", type=int)

        arquivo = request.files.get("foto")

        # Validar nome
        if len(nome) < 3:
            flash("O nome deve possuir pelo menos 3 caracteres.", "danger")
            return redirect(f"/editar/{produto_id}")

        # Validar preço
        try:
            preco = Decimal(preco_texto)

            if not preco.is_finite() or preco <= 0:
                raise InvalidOperation

            if preco.as_tuple().exponent < -2 or preco >= Decimal(100000000):
                raise InvalidOperation

        except (InvalidOperation, ValueError):
            flash("Informe um preço válido com até duas casas decimais.", "danger")
            return redirect(f"/editar/{produto_id}")

        # Validar categoria
        categoria = db.session.get(Categoria, categoria_id)

        if not categoria:
            flash("Selecione uma categoria válida.", "danger")
            return redirect(f"/editar/{produto_id}")

        imagem_antiga = produto.imagem
        nova_imagem = None

        # Verificar se foi enviada uma nova foto
        if arquivo and arquivo.filename:
            if not arquivo_permitido(arquivo.filename):
                flash("Extensão de imagem não permitida.", "danger")
                return redirect(f"/editar/{produto_id}")

            nova_imagem = salvar_imagem(arquivo)

        # Atualizar produto
        produto.nome = nome
        produto.preco = preco
        produto.categoria_id = categoria.id

        if nova_imagem:
            produto.imagem = nova_imagem

        try:
            db.session.commit()

        except Exception:
            db.session.rollback()

            # Remove a nova imagem caso o banco não consiga salvar.
            if nova_imagem:
                remover_imagem(nova_imagem)

            raise

        # Só remove a imagem antiga depois de salvar no banco.
        if nova_imagem:
            remover_imagem(imagem_antiga)

        flash("Produto atualizado com sucesso!", "success")
        return redirect("/")

    return render_template(
        "editar.html",
        produto=produto,
        categorias=categorias,
    )
