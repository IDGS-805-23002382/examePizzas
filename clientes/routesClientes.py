from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Cliente
from flask_migrate import Migrate
from . import clientes_bp

import forms

@clientes_bp.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


@clientes_bp.route("/clientes",  methods=['GET', 'POST'])
def clientes():
    create_form = forms.UserForm()
    cliente = Cliente.query.all()
    return render_template("clientes/clientes.html", form=create_form, cliente=cliente)


# Agregar
