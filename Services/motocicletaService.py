from flask import current_app
from Models.Motocicleta import Motocicleta


class motocicletaService:

    def show():
        sql = "SELECT * FROM t_motocicletas"

        c = current_app.mysql.connection.cursor()
        c.execute(sql)

        data = c.fetchall()
        c.close()

        return [
            Motocicleta(
                x[0], x[1], x[2], x[3],
                x[4], x[5], x[6], x[7], x[8]
            ).to_dict()
            for x in data
        ] if data else []

    def searchByID(id):
        sql = "SELECT * FROM t_motocicletas WHERE mot_id = %s"

        c = current_app.mysql.connection.cursor()
        c.execute(sql, (id,))

        data = c.fetchone()
        c.close()

        if not data:
            return None

        return Motocicleta(
            data[0], data[1], data[2], data[3],
            data[4], data[5], data[6], data[7], data[8]
        ).to_dict()

    def add(data):
        c = current_app.mysql.connection.cursor()

        sql = """
            INSERT INTO t_motocicletas
            (
                mot_cli_id,
                mot_placa,
                mot_marca,
                mot_modelo,
                mot_anio,
                mot_cilindraje,
                mot_color,
                mot_estado
            )
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        """

        c.execute(sql, (
            data["mot_cli_id"],
            data["mot_placa"],
            data["mot_marca"],
            data["mot_modelo"],
            data.get("mot_anio"),
            data.get("mot_cilindraje"),
            data.get("mot_color"),
            data.get("mot_estado", "ACTIVA")
        ))

        c.connection.commit()

        inserted_id = c.lastrowid

        c.close()

        return {
            "mot_id": inserted_id,
            "mot_cli_id": data["mot_cli_id"],
            "mot_placa": data["mot_placa"],
            "mot_marca": data["mot_marca"],
            "mot_modelo": data["mot_modelo"],
            "mot_anio": data.get("mot_anio"),
            "mot_cilindraje": data.get("mot_cilindraje"),
            "mot_color": data.get("mot_color"),
            "mot_estado": data.get("mot_estado", "ACTIVA")
        }

    def update(id, data):
        c = current_app.mysql.connection.cursor()

        sql = """
            UPDATE t_motocicletas
            SET
                mot_cli_id = %s,
                mot_placa = %s,
                mot_marca = %s,
                mot_modelo = %s,
                mot_anio = %s,
                mot_cilindraje = %s,
                mot_color = %s,
                mot_estado = %s
            WHERE mot_id = %s
        """

        c.execute(sql, (
            data["mot_cli_id"],
            data["mot_placa"],
            data["mot_marca"],
            data["mot_modelo"],
            data.get("mot_anio"),
            data.get("mot_cilindraje"),
            data.get("mot_color"),
            data.get("mot_estado", "ACTIVA"),
            id
        ))

        c.connection.commit()
        c.close()

        return {
            "mensaje": f"Motocicleta con ID {id} actualizada correctamente"
        }

    def delete(id):
        try:
            c = current_app.mysql.connection.cursor()

            sql = "DELETE FROM t_motocicletas WHERE mot_id = %s"

            c.execute(sql, (id,))
            c.connection.commit()

            filas_afectadas = c.rowcount
            c.close()

            if filas_afectadas == 0:
                return None

            return {
                "mensaje": f"Motocicleta con ID {id} eliminada correctamente"
            }

        except Exception as e:
            if "1451" in str(e) or "foreign key" in str(e).lower():
                return {
                    "error": "No se puede eliminar la motocicleta porque tiene registros asociados"
                }

            return {"error": str(e)}