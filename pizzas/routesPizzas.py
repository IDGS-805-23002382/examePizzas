from flask import Flask, render_template, request, redirect, url_for, flash, session
from models import db, Pizza, Cliente, DetallePedido, Pedido
from flask_migrate import Migrate
from . import pizzas_bp
import datetime
from sqlalchemy import func

#import forms

@pizzas_bp.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


@pizzas_bp.route("/pizzas")
def pizzas():

    detalle_pedido = session.get("detalle_pedido", [])
    cliente = session.get("cliente", {})

    return render_template(
        "pizzas/pizzas.html",
        detalle_pedido=detalle_pedido,
        cliente=cliente
    )
    
@pizzas_bp.route("/agregarPizza", methods=["POST"])
def agregarPizza():

    nombre = request.form.get("nombre")
    telefono = request.form.get("telefono")
    fecha = request.form.get("fecha")

    tamano = request.form.get("tamano")
    ingredientes = request.form.getlist("ingredientes")
    cantidad = int(request.form.get("cantidad"))

    precio = int(tamano)
    subtotal = (precio + len(ingredientes)*10) * cantidad

    detalle = session.get("detalle_pedido", [])

    detalle.append({
        "tamano": tamano,
        "ingredientes": ", ".join(ingredientes),
        "cantidad": cantidad,
        "subtotal": subtotal
    })

    session["detalle_pedido"] = detalle

    session["cliente"] = {
        "nombre": nombre,
        "telefono": telefono,
        "fecha": fecha
    }

    return redirect(url_for("pizzas.pizzas"))

@pizzas_bp.route("/terminarPedido")
def terminarPedido():

    detalle = session.get("detalle_pedido", [])
    cliente_session = session.get("cliente", {})

    if not detalle:
        flash("No hay pizzas en el pedido")
        return redirect(url_for("pizzas.pizzas"))

    total = sum(p["subtotal"] for p in detalle)

    nombre = cliente_session.get("nombre")
    telefono = cliente_session.get("telefono")
    fecha = cliente_session.get("fecha")

    # buscar cliente
    cliente = Cliente.query.filter_by(
        nombre=nombre,
        telefono=telefono
    ).first()

    # si no existe lo crea
    if not cliente:
        cliente = Cliente(
            nombre=nombre,
            telefono=telefono
        )
        db.session.add(cliente)
        db.session.commit()

    # crear pedido
    pedido = Pedido(
        id_cliente=cliente.id_cliente,
        fecha=fecha,
        total=total
    )

    db.session.add(pedido)
    db.session.commit()

    flash(f"Pedido registrado. Total a pagar: ${total}")

    session.pop("detalle_pedido", None)
    session.pop("cliente", None)

    return redirect(url_for("pizzas.pizzas"))

@pizzas_bp.route("/quitar/<int:index>")
def quitar_pizza(index):

    detalle_pedido = session.get("detalle_pedido", [])

    if index < len(detalle_pedido):
        detalle_pedido.pop(index)

    session["detalle_pedido"] = detalle_pedido

    return redirect(url_for("pizzas.pizzas"))

@pizzas_bp.route("/ventas_dia")
def ventasDia():

    hoy = datetime.date.today()

    ventas = db.session.query(
        Cliente.nombre,
        Pedido.fecha,
        Pedido.total
    ).join(Pedido).filter(
        Pedido.fecha == hoy
    ).all()

    total_dia = db.session.query(
        func.sum(Pedido.total)
    ).filter(
        Pedido.fecha == hoy
    ).scalar()

    return render_template(
        "pizzas/ventasDia.html",
        ventas=ventas,
        total_dia=total_dia
    )
    
    
@pizzas_bp.route("/ventas_mes")
def ventasMes():

    hoy = datetime.date.today()

    ventas = db.session.query(
        Cliente.nombre,
        Pedido.fecha,
        Pedido.total
    ).join(Pedido).filter(
        func.extract('month', Pedido.fecha) == hoy.month,
        func.extract('year', Pedido.fecha) == hoy.year
    ).all()

    total_mes = db.session.query(
        func.sum(Pedido.total)
    ).filter(
        func.extract('month', Pedido.fecha) == hoy.month,
        func.extract('year', Pedido.fecha) == hoy.year
    ).scalar()

    return render_template(
        "pizzas/ventasMes.html",
        ventas=ventas,
        total_mes=total_mes
    )