from flask import Flask, jsonify
from flask_mysqldb import MySQL
from flask_cors import CORS
from Config import Config

# Importación de las rutas (Blueprints)

from Routes.cliente_bp import cliente_bp
from Routes.motocicleta_bp import motocicleta_bp
from Routes.mecanico_bp import mecanico_bp
from Routes.servicio_bp import servicio_bp
from Routes.repuesto_bp import repuesto_bp
from Routes.ordenTrabajo_bp import ordenTrabajo_bp
from Routes.detalleServicio_bp import detalleServicio_bp
from Routes.detalleRepuesto_bp import detalleRepuesto_bp
from Routes.documentacion import documentacion_bp

app = Flask(__name__, static_folder='static')
CORS(app)
app.url_map.strict_slashes = False

# Configuración de base de datos (flask_mysqldb usa estas claves)

app.config['MYSQL_HOST'] = Config.MYSQL_HOST
app.config['MYSQL_USER'] = Config.MYSQL_USER
app.config['MYSQL_PASSWORD'] = Config.MYSQL_PASSWORD
app.config['MYSQL_DB'] = Config.MYSQL_DB
app.config['MYSQL_PORT'] = Config.MYSQL_PORT

mysql = MySQL(app)
app.mysql = mysql

# Registro de rutas / Blueprints en la aplicación

app.register_blueprint(cliente_bp, url_prefix='/clientes')
app.register_blueprint(motocicleta_bp, url_prefix='/motocicletas')
app.register_blueprint(mecanico_bp, url_prefix='/mecanicos')
app.register_blueprint(servicio_bp, url_prefix='/servicios')
app.register_blueprint(repuesto_bp, url_prefix='/repuestos')
app.register_blueprint(ordenTrabajo_bp, url_prefix='/ordenes-trabajo')
app.register_blueprint(detalleServicio_bp, url_prefix='/detalle-servicios')
app.register_blueprint(detalleRepuesto_bp, url_prefix='/detalle-repuestos')
app.register_blueprint(documentacion_bp, url_prefix='/swagger')

# Ruta principal de bienvenida / comprobación

@app.route('/', methods=['GET'])
def index():
    return jsonify({
        "message": "API ADSO 4089 en ejecución",
        "documentacion": "/doc",
        "swagger_json": "/doc/swagger.json",
        "rutas_disponibles": {
            "documentacion": "/doc",
            "clientes": "/clientes",
            "motocicletas": "/motocicletas",
            "mecanicos": "/mecanicos",
            "servicios": "/servicios",
            "repuestos": "/repuestos",
            "ordenes-trabajo": "/ordenes-trabajo",
            "detalle-servicios": "/detalle-servicios",
            "detalle-repuestos": "/detalle-repuestos"
        }
    }), 200


if __name__ == '__main__':
    app.run(debug=True, port=5000, host="0.0.0.0")

