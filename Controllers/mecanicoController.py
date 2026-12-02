from flask import request, jsonify
from Services.mecanicoService import mecanicoService
from Controllers.validation import missing_fields

class mecanicoController:

    def show():
        data = mecanicoService.show()
        return jsonify(data), 200

    def searchByID(id):
        data = mecanicoService.searchByID(id)

        if not data:
            return jsonify({"mensaje": "Mecanico no encontrado"}), 404

        return jsonify(data), 200

    def add():
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "JSON inválido"}), 400

        campos_req = [
            "mec_documento",
            "mec_nombre",
            "mec_apellido",
            "mec_especialidad",
            "mec_telefono"
        ]

        faltantes = missing_fields(data, campos_req)

        if faltantes:
            return jsonify({
                "mensaje": f"Faltan parámetros: {faltantes}"
            }), 400

        x = mecanicoService.add(data)

        return jsonify(x), 201

    def update(id):
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "JSON inválido"}), 400

        x = mecanicoService.update(id, data)

        return jsonify(x), 200

    def delete(id):
        x = mecanicoService.delete(id)

        if not x:
            return jsonify({"mensaje": "Mecanico no encontrado"}), 404

        if "error" in x:
            return jsonify(x), 400

        return jsonify(x), 200