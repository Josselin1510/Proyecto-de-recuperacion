from flask import Blueprint
from Controllers.detalleRepuestoController import detalleRepuestoController

detalleRepuesto_bp = Blueprint('detalleRepuesto_bp', __name__)

@detalleRepuesto_bp.route('/', methods=['GET'])
def home():
    return detalleRepuestoController.show()

@detalleRepuesto_bp.route('/', methods=['POST'])
def add():
    return detalleRepuestoController.add()

@detalleRepuesto_bp.route('/<int:id>', methods=['GET'])
def searchByID(id):
    return detalleRepuestoController.searchByID(id)

@detalleRepuesto_bp.route('/<int:id>', methods=['PUT'])
def update(id):
    return detalleRepuestoController.update(id)

@detalleRepuesto_bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    return detalleRepuestoController.delete(id)