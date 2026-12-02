from flask import request, jsonify
from Services.ordenTrabajoService import ordenTrabajoService
from Controllers.validation import missing_fields

class ordenTrabajoController:

    def show():
        return jsonify(
            ordenTrabajoService.show()
        ), 200

    def searchByID(id):

        data = ordenTrabajoService.searchByID(id)

        if not data:
            return jsonify({
                "mensaje":"Orden no encontrada"
            }), 404

        return jsonify(data), 200

    def add():

        data = request.get_json(silent=True)

        campos_req = [
            "ord_mot_id",
            "ord_mec_id"
        ]

        faltantes = missing_fields(
            data,
            campos_req
        )

        if faltantes:
            return jsonify({
                "mensaje": f"Faltan parámetros: {faltantes}"
            }), 400

        return jsonify(
            ordenTrabajoService.add(data)
        ), 201

    def update(id):
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "JSON inválido"}), 400

        x = ordenTrabajoService.update(id, data)

        return jsonify(x), 200

    def delete(id):
        x = ordenTrabajoService.delete(id)

        if not x:
            return jsonify({"mensaje": "Orden no encontrada"}), 404

        if "error" in x:
            return jsonify(x), 400

        return jsonify(x), 200