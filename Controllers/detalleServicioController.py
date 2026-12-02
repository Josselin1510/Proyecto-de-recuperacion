from flask import request, jsonify
from Services.detalleServicioService import detalleServicioService
from Controllers.validation import missing_fields

class detalleServicioController:

    def show():
        data = detalleServicioService.show()
        return jsonify(data), 200

    def searchByID(id):
        data = detalleServicioService.searchByID(id)

        if not data:
            return jsonify({"mensaje": "Detalle del servicio no encontrado"}), 404

        return jsonify(data), 200

    def add():
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "JSON inválido"}), 400

        campos_req = [
            "detaser_ord_id",
            "detaser_ser_id",
            "detaser_cantidad",
            "detaser_precio"
        ]

        faltantes = missing_fields(data, campos_req)

        if faltantes:
            return jsonify({
                "mensaje": f"Faltan parámetros: {faltantes}"
            }), 400

        x = detalleServicioService.add(data)

        return jsonify(x), 201

    def update(id):
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "JSON inválido"}), 400

        x = detalleServicioService.update(id, data)

        return jsonify(x), 200

    def delete(id):
        x = detalleServicioService.delete(id)

        if not x:
            return jsonify({"mensaje": "Detalle del servicio no encontrado"}), 404

        if "error" in x:
            return jsonify(x), 400

        return jsonify(x), 200