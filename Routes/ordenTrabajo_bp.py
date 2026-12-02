from flask import Blueprint
from Controllers.ordenTrabajoController import ordenTrabajoController

ordenTrabajo_bp = Blueprint('ordenTrabajo_bp', __name__)

@ordenTrabajo_bp.route('/', methods=['GET'])
def home():
    return ordenTrabajoController.show()

@ordenTrabajo_bp.route('/', methods=['POST'])
def add():
    return ordenTrabajoController.add()

@ordenTrabajo_bp.route('/<int:id>', methods=['GET'])
def searchByID(id):
    return ordenTrabajoController.searchByID(id)

@ordenTrabajo_bp.route('/<int:id>', methods=['PUT'])
def update(id):
    return ordenTrabajoController.update(id)

@ordenTrabajo_bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    return ordenTrabajoController.delete(id)
