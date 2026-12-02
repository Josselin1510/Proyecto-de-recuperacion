from flask import Blueprint
from Controllers.mecanicoController import mecanicoController

mecanico_bp = Blueprint('mecanico_bp', __name__)

@mecanico_bp.route('/', methods=['GET'])
def home():
    return mecanicoController.show()

@mecanico_bp.route('/', methods=['POST'])
def add():
    return mecanicoController.add()

@mecanico_bp.route('/<int:id>', methods=['GET'])
def searchByID(id):
    return mecanicoController.searchByID(id)

@mecanico_bp.route('/<int:id>', methods=['PUT'])
def update(id):
    return mecanicoController.update(id)

@mecanico_bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    return mecanicoController.delete(id)
