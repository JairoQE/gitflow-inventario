from flask import Blueprint, render_template, request, redirect, url_for, flash
from .config import db
from .models import Producto

bp = Blueprint("productos", __name__)

@bp.route("/")
def listar():
    productos = Producto.query.all()
    return render_template("productos_list.html", productos=productos)

@bp.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "POST":
        nombre = request.form["nombre"].strip()
        categoria = request.form["categoria"].strip()
        precio = float(request.form["precio"])
        stock = int(request.form["stock"])

        # 🔴 En esta versión NO validamos stock negativo (bug intencional)
        nuevo_producto = Producto(nombre=nombre, categoria=categoria, precio=precio, stock=stock)
        db.session.add(nuevo_producto)
        db.session.commit()
        flash("Producto agregado correctamente", "success")
        return redirect(url_for("productos.listar"))

    return render_template("productos_form.html")
