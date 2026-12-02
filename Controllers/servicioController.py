from flask import request, jsonify
from Services.servicioService import servicioService
from Controllers.validation import missing_fields

class servicioController:

    def show():
        data = servicioService.show()
        return jsonify(data), 200

    def searchByID(id):
        data = servicioService.searchByID(id)

        if not data:
            return jsonify({"mensaje": "Servicio no encontrado"}), 404

        return jsonify(data), 200

    def add():
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "JSON inválido"}), 400

        campos_req = [
            "ser_nombre",
            "ser_precio"
        ]

        faltantes = missing_fields(data, campos_req)

        if faltantes:
            return jsonify({
                "mensaje": f"Faltan parámetros: {faltantes}"
            }), 400

        x = servicioService.add(data)

        return jsonify(x), 201

    def update(id):
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "JSON inválido"}), 400

        x = servicioService.update(id, data)

        return jsonify(x), 200

    def delete(id):
        x = servicioService.delete(id)

        if not x:
            return jsonify({"mensaje": "Servicio no encontrado"}), 404

        if "error" in x:
            return jsonify(x), 400

        return jsonify(x), 200