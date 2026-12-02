from .cliente_bp import cliente_bp
from .motocicleta_bp import motocicleta_bp
from .mecanico_bp import mecanico_bp
from .servicio_bp import servicio_bp
from .repuesto_bp import repuesto_bp
from .ordenTrabajo_bp import ordenTrabajo_bp
from .detalleServicio_bp import detalleServicio_bp
from .detalleRepuesto_bp import detalleRepuesto_bp
from .documentacion import documentacion_bp


def loadRoutes(app):
    app.register_blueprint(cliente_bp, url_prefix='/clientes')
    app.register_blueprint(motocicleta_bp, url_prefix='/motocicletas')
    app.register_blueprint(mecanico_bp, url_prefix='/mecanicos')
    app.register_blueprint(servicio_bp, url_prefix='/servicios')
    app.register_blueprint(repuesto_bp, url_prefix='/repuestos')
    app.register_blueprint(ordenTrabajo_bp, url_prefix='/ordenes-trabajo')
    app.register_blueprint(detalleServicio_bp, url_prefix='/detalle-servicios')
    app.register_blueprint(detalleRepuesto_bp, url_prefix='/detalle-repuestos')
    app.register_blueprint(documentacion_bp, url_prefix='/swagger')