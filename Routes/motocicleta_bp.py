from flask import Blueprint
from Controllers.motocicletaController import motocicletaController

motocicleta_bp = Blueprint('motocicleta_bp', __name__)

@motocicleta_bp.route('/', methods=['GET'])
def home():
    return motocicletaController.show()

@motocicleta_bp.route('/', methods=['POST'])
def add():
    return motocicletaController.add()

@motocicleta_bp.route('/<int:id>', methods=['GET'])
def searchByID(id):
    return motocicletaController.searchByID(id)

@motocicleta_bp.route('/<int:id>', methods=['PUT'])
def update(id):
    return motocicletaController.update(id)

@motocicleta_bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    return motocicletaController.delete(id)
