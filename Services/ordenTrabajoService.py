from flask import current_app
from Models.OrdenTrabajo import OrdenTrabajo


class ordenTrabajoService:

    def show():
        sql = "SELECT * FROM t_ordenes_trabajo"

        c = current_app.mysql.connection.cursor()
        c.execute(sql)

        data = c.fetchall()
        c.close()

        return [
            OrdenTrabajo(
                x[0], x[1], x[2], x[3], x[4],
                x[5], x[6], x[7], x[8]
            ).to_dict()
            for x in data
        ] if data else []

    def searchByID(id):
        sql = "SELECT * FROM t_ordenes_trabajo WHERE ord_id = %s"

        c = current_app.mysql.connection.cursor()
        c.execute(sql, (id,))

        data = c.fetchone()
        c.close()

        if not data:
            return None

        return OrdenTrabajo(
            data[0], data[1], data[2], data[3], data[4],
            data[5], data[6], data[7], data[8]
        ).to_dict()

    def add(data):
        c = current_app.mysql.connection.cursor()

        sql = """
            INSERT INTO t_ordenes_trabajo
            (
                ord_mot_id,
                ord_mec_id,
                ord_fecha_salida,
                ord_kilometraje,
                ord_observaciones,
                ord_estado
            )
            VALUES (%s,%s,%s,%s,%s,%s)
        """

        c.execute(sql, (
            data["ord_mot_id"],
            data["ord_mec_id"],
            data.get("ord_fecha_salida"),
            data.get("ord_kilometraje"),
            data.get("ord_observaciones"),
            data.get("ord_estado", "PENDIENTE")
        ))

        c.connection.commit()
        inserted_id = c.lastrowid

        c.close()

        return {
            "ord_id": inserted_id,
            "ord_mot_id": data["ord_mot_id"],
            "ord_mec_id": data["ord_mec_id"],
            "ord_fecha_salida": data.get("ord_fecha_salida"),
            "ord_kilometraje": data.get("ord_kilometraje"),
            "ord_observaciones": data.get("ord_observaciones"),
            "ord_estado": data.get("ord_estado", "PENDIENTE")
        }

    def update(id, data):
        c = current_app.mysql.connection.cursor()

        sql = """
            UPDATE t_ordenes_trabajo
            SET
                ord_mot_id = %s,
                ord_mec_id = %s,
                ord_fecha_salida = %s,
                ord_kilometraje = %s,
                ord_observaciones = %s,
                ord_estado = %s
            WHERE ord_id = %s
        """

        c.execute(sql, (
            data["ord_mot_id"],
            data["ord_mec_id"],
            data.get("ord_fecha_salida"),
            data.get("ord_kilometraje"),
            data.get("ord_observaciones"),
            data.get("ord_estado", "PENDIENTE"),
            id
        ))

        c.connection.commit()
        c.close()

        return {
            "mensaje": f"Orden de trabajo con ID {id} actualizada correctamente"
        }

    def delete(id):
        try:
            c = current_app.mysql.connection.cursor()

            sql = "DELETE FROM t_ordenes_trabajo WHERE ord_id = %s"

            c.execute(sql, (id,))
            c.connection.commit()

            filas_afectadas = c.rowcount
            c.close()

            if filas_afectadas == 0:
                return None

            return {
                "mensaje": f"Orden de trabajo con ID {id} eliminada correctamente"
            }

        except Exception as e:
            if "1451" in str(e) or "foreign key" in str(e).lower():
                return {
                    "error": "No se puede eliminar la orden de trabajo porque tiene registros asociados"
                }

            return {"error": str(e)}