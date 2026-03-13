from flask_wtf import FlaskForm
from wtforms import IntegerField, StringField, EmailField
from wtforms import StringField, IntegerField, RadioField, SelectMultipleField, DateField
from wtforms import validators
from wtforms.validators import DataRequired

class UserForm(FlaskForm):
    id = IntegerField("ID")
    
    nombre = StringField("Nombre", [
        validators.InputRequired(message="El campo es requerido"),
        validators.Length(min=4, max=10, message="El nombre debe tener entre 4 y 10 caracteres")
    ])
    
    apellidos = StringField("apellidos", [
        validators.InputRequired(message="El campo es requerido")
    ])
    
    direccion = StringField("Dirección", [
        validators.InputRequired(message="El campo es requerido")
    ])
    
    telefono = StringField("Telefono", [
        validators.InputRequired(message="El campo es requerido")
        
    ])

class PizzaForm(FlaskForm):
    # Datos del cliente
    nombre = StringField('Nombre completo', [
        validators.DataRequired(message="El campo es requerido"),
        validators.Length(min=3, max=40, message="Ingrese un nombre válido (3-40 caracteres)")
    ])

    direccion = StringField('Dirección', [
        validators.DataRequired(message="El campo es requerido"),
        validators.Length(min=5, max=60, message="Ingrese una dirección válida (5-60 caracteres)")
    ])

    telefono = StringField('Teléfono', [
        validators.DataRequired(message="El campo es requerido"),
        validators.Length(min=7, max=15, message="El teléfono debe tener entre 7 y 15 caracteres"),
        validators.Regexp(r'^[0-9+\-\s]+$', message="Solo se permiten números, +, - y espacios")
    ])

    fecha = DateField(
        'Fecha de compra',
        format='%Y-%m-%d',
        validators=[
            validators.DataRequired(message="El campo es requerido")
        ]
    )

    # Datos del pedido
    num_pizzas = IntegerField('Número de pizzas', [
        validators.DataRequired(message="El campo es requerido"),
        validators.NumberRange(min=1, max=20, message="Debe ser entre 1 y 20 pizzas")
    ])

    tamanio = RadioField(
        'Tamaño de pizza',
        choices=[
            ('Chica', 'Chica ($40)'),
            ('Mediana', 'Mediana ($80)'),
            ('Grande', 'Grande ($120)')
        ],
        default='Mediana',
        validators=[validators.DataRequired(message="Seleccione un tamaño")]
    )

    ingredientes = SelectMultipleField(
        'Ingredientes ($10 c/u)',
        choices=[
            ('Jamón', 'Jamón ($10)'),
            ('Piña', 'Piña ($10)'),
            ('Champiñones', 'Champiñones ($10)')
        ],
        validators=[validators.DataRequired(message="Seleccione al menos un ingrediente")]
    )