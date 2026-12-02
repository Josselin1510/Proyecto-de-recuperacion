from flask import request, jsonify
from Services.repuestoService import repuestoService
from Controllers.validation import missing_fields

class repuestoController:

    def show():
        data = repuestoService.show()
        return jsonify(data), 200

    def searchByID(id):
        data = repuestoService.searchByID(id)

        if not data:
            return jsonify({"mensaje": "Repuesto no encontrado"}), 404

        return jsonify(data), 200

    def add():
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "JSON inválido"}), 400

        campos_req = [
            "rep_nombre",
            "rep_stock",
            "rep_precio_unitario"
        ]

        faltantes = missing_fields(data, campos_req)

        if faltantes:
            return jsonify({
                "mensaje": f"Faltan parámetros: {faltantes}"
            }), 400

        x = repuestoService.add(data)

        return jsonify(x), 201

    def update(id):
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "JSON inválido"}), 400

        x = repuestoService.update(id, data)

        return jsonify(x), 200

    def delete(id):
        x = repuestoService.delete(id)

        if not x:
            return jsonify({"mensaje": "Repuesto no encontrado"}), 404

        if "error" in x:
            return jsonify(x), 400

        return jsonify(x), 200