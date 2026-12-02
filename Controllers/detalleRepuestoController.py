from flask import request, jsonify
from Services.detalleRepuestoService import detalleRepuestoService
from Controllers.validation import missing_fields

class detalleRepuestoController:

    def show():
        data = detalleRepuestoService.show()
        return jsonify(data), 200

    def searchByID(id):
        data = detalleRepuestoService.searchByID(id)

        if not data:
            return jsonify({"mensaje": "Detalle del repuesto no encontrado"}), 404

        return jsonify(data), 200

    def add():
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "JSON inválido"}), 400

        campos_req = [
            "detarep_ord_id",
            "detarep_rep_id",
            "detarep_cantidad",
            "detarep_precio_unitario"
        ]

        faltantes = missing_fields(data, campos_req)

        if faltantes:
            return jsonify({
                "mensaje": f"Faltan parámetros: {faltantes}"
            }), 400

        x = detalleRepuestoService.add(data)

        return jsonify(x), 201

    def update(id):
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "JSON inválido"}), 400

        x = detalleRepuestoService.update(id, data)

        return jsonify(x), 200

    def delete(id):
        x = detalleRepuestoService.delete(id)

        if not x:
            return jsonify({"mensaje": "Cliente no encontrado"}), 404

        if "error" in x:
            return jsonify(x), 400

        return jsonify(x), 200