from flask import Blueprint
from Controllers.servicioController import servicioController

servicio_bp = Blueprint('servicio_bp', __name__)

@servicio_bp.route('/', methods=['GET'])
def home():
    return servicioController.show()

@servicio_bp.route('/', methods=['POST'])
def add():
    return servicioController.add()

@servicio_bp.route('/<int:id>', methods=['GET'])
def searchByID(id):
    return servicioController.searchByID(id)

@servicio_bp.route('/<int:id>', methods=['PUT'])
def update(id):
    return servicioController.update(id)

@servicio_bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    return servicioController.delete(id)
