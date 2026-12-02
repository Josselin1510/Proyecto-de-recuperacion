from flask import request, jsonify
from Services.motocicletaService import motocicletaService
from Controllers.validation import missing_fields

class motocicletaController:

    def show():
            
        data = motocicletaService.show()
        return jsonify(data), 200
    
    def searchByID(id):
            
        data = motocicletaService.searchByID(id)
    
        if not data:

            return jsonify({"mensaje": "Motocicleta no encontrada"}), 404
    
        return jsonify(data), 200
    
    def add():

        data = request.get_json(silent=True)

        campos_req = [
            "mot_placa",
            "mot_marca",
            "mot_modelo",
            "mot_cli_id"
        ]

        faltantes = missing_fields(data, campos_req)

        if faltantes:
            return jsonify({
                "mensaje": f"Faltan parámetros: {faltantes}"
            }), 400

        return jsonify(motocicletaService.add(data)), 201

    def update(id):
            data = request.get_json(silent=True)
    
            if not isinstance(data, dict):
                return jsonify({"error": "JSON inválido"}), 400
    
            x = motocicletaService.update(id, data)
    
            return jsonify(x), 200
    
    def delete(id):
        x = motocicletaService.delete(id)
    
        if not x:
            return jsonify({"mensaje": "Motocicleta no encontrada"}), 404
    
        if "error" in x:
            return jsonify(x), 400
    
        return jsonify(x), 200