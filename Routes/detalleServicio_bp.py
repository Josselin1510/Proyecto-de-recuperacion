from flask import Blueprint
from Controllers.detalleServicioController import detalleServicioController

detalleServicio_bp = Blueprint('detalleServicio_bp', __name__)

@detalleServicio_bp.route('/', methods=['GET'])
def home():
    return detalleServicioController.show()

@detalleServicio_bp.route('/', methods=['POST'])
def add():
    return detalleServicioController.add()

@detalleServicio_bp.route('/<int:id>', methods=['GET'])
def searchByID(id):
    return detalleServicioController.searchByID(id)

@detalleServicio_bp.route('/<int:id>', methods=['PUT'])
def update(id):
    return detalleServicioController.update(id)

@detalleServicio_bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    return detalleServicioController.delete(id)
