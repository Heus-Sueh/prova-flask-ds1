# Importar a instancia do banco 'db' criada no arquivo database.py

from decimal import Decimal

from sqlalchemy import ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import db


# tipagem nativo do SQLAlchemy
class Categoria(db.Model):
    __tablename__ = "categoria"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(100), nullable=False)
    produtos: Mapped[list["Produto"]] = relationship(
        back_populates="categoria"
    )

class Produto(db.Model):
    __tablename__ = "produto"

    id: Mapped[int] = mapped_column(primary_key=True)
    categoria_id: Mapped[int] = mapped_column(
        ForeignKey("categoria.id"),
        nullable=False
    )
    nome: Mapped[str] = mapped_column(String(100), nullable=False)
    preco: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    imagem: Mapped[str] = mapped_column(String(255), nullable=False, default="padrao.jpg")

    categoria: Mapped["Categoria"] = relationship(
        back_populates="produtos"
    )
