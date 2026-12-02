from flask import request, jsonify
from Services.clienteService import clienteService
from Controllers.validation import missing_fields

class clienteController:

    def show():
        data = clienteService.show()
        return jsonify(data), 200

    def searchByID(id):
        data = clienteService.searchByID(id)

        if not data:
            return jsonify({"mensaje": "Cliente no encontrado"}), 404

        return jsonify(data), 200

    def add():
        data = request.get_json(silent=True)
        print(data)
        if not isinstance(data, dict):
            return jsonify({"error": "JSON inválido"}), 400

        campos_req = [
            "cli_documento",
            "cli_nombre",
            "cli_apellido"
        ]

        faltantes = missing_fields(data, campos_req)

        if faltantes:
            return jsonify({
                "mensaje": f"Faltan parámetros: {faltantes}"
            }), 400

        x = clienteService.add(data)

        return jsonify(x), 201

    def update(id):
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "JSON inválido"}), 400

        x = clienteService.update(id, data)

        return jsonify(x), 200

    def delete(id):
        x = clienteService.delete(id)

        if not x:
            return jsonify({"mensaje": "Cliente no encontrado"}), 404

        if "error" in x:
            return jsonify(x), 400

        return jsonify(x), 200