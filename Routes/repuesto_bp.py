from flask import Blueprint
from Controllers.repuestoController import repuestoController

repuesto_bp = Blueprint('repuesto_bp', __name__)

@repuesto_bp.route('/', methods=['GET'])
def home():
    return repuestoController.show()

@repuesto_bp.route('/', methods=['POST'])
def add():
    return repuestoController.add()

@repuesto_bp.route('/<int:id>', methods=['GET'])
def searchByID(id):
    return repuestoController.searchByID(id)

@repuesto_bp.route('/<int:id>', methods=['PUT'])
def update(id):
    return repuestoController.update(id)

@repuesto_bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    return repuestoController.delete(id)
