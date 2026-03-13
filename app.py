from flask import Flask, render_template, request, redirect, url_for, flash
from flask_wtf.csrf import CSRFProtect
from models import db
from clientes.routesClientes import clientes_bp
from pizzas.routesPizzas import pizzas_bp
from config import DevelopmentConfig

from flask_migrate import Migrate

import forms

app = Flask(__name__)
app.config.from_object(DevelopmentConfig)

db.init_app(app)
migrate = Migrate(app, db)

app.register_blueprint(clientes_bp)
app.register_blueprint(pizzas_bp)

csrf = CSRFProtect(app)

@app.route("/")
def inicio():
    return "Inicio del sistema"



if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)