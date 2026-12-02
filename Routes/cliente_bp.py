from flask import Blueprint
from Controllers.clienteController import clienteController

cliente_bp = Blueprint('cliente_bp', __name__)

@cliente_bp.route('/', methods=['GET'])
def home():
    return clienteController.show()

@cliente_bp.route('/', methods=['POST'])
def add():
    return clienteController.add()

@cliente_bp.route('/<int:id>', methods=['GET'])
def searchByID(id):
    return clienteController.searchByID(id)

@cliente_bp.route('/<int:id>', methods=['PUT'])
def update(id):
    return clienteController.update(id)

@cliente_bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    return clienteController.delete(id)