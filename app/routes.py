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
        nombre = (request.form.get("nombre") or "").strip()
        categoria = (request.form.get("categoria") or "").strip()

        # Validación de números y no-negatividad
        try:
            precio = float(request.form.get("precio", "0").strip())
            stock = int((request.form.get("stock", "0").strip()))
        except ValueError:
            flash("Precio y stock deben ser números válidos.", "danger")
            return redirect(url_for("productos.nuevo"))

        if precio < 0:
            flash("El precio no puede ser negativo.", "danger")
            return redirect(url_for("productos.nuevo"))

        if stock < 0:
            flash("El stock no puede ser negativo.", "danger")
            return redirect(url_for("productos.nuevo"))

        p = Producto(nombre=nombre, categoria=categoria, precio=precio, stock=stock)
        db.session.add(p)
        db.session.commit()
        flash("Producto agregado correctamente.", "success")
        return redirect(url_for("productos.listar"))

    return render_template("productos_form.html")

@bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    producto = Producto.query.get_or_404(id)

    if request.method == "POST":
        producto.nombre = (request.form.get("nombre") or "").strip()
        producto.categoria = (request.form.get("categoria") or "").strip()

        # Validación de números y no-negatividad
        try:
            producto.precio = float(request.form.get("precio", "0").strip())
            producto.stock = int((request.form.get("stock", "0").strip()))
        except ValueError:
            flash("Precio y stock deben ser números válidos.", "danger")
            return redirect(url_for("productos.editar", id=id))

        if producto.precio < 0:
            flash("El precio no puede ser negativo.", "danger")
            return redirect(url_for("productos.editar", id=id))

        if producto.stock < 0:
            flash("El stock no puede ser negativo.", "danger")
            return redirect(url_for("productos.editar", id=id))

        db.session.commit()
        flash("Producto actualizado correctamente.", "success")
        return redirect(url_for("productos.listar"))

    return render_template("productos_form.html", producto=producto)

@bp.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    producto = Producto.query.get_or_404(id)
    db.session.delete(producto)
    db.session.commit()
    flash("Producto eliminado correctamente", "info")
    return redirect(url_for("productos.listar"))
