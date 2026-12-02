from flask import current_app
from Models.DetalleRepuesto import DetalleRepuesto


class detalleRepuestoService:

    def show():
        sql = "SELECT * FROM t_detalle_repuestos"

        c = current_app.mysql.connection.cursor()
        c.execute(sql)

        data = c.fetchall()
        c.close()

        return [
            DetalleRepuesto(
                x[0], x[1], x[2], x[3], x[4], x[5]
            ).to_dict()
            for x in data
        ] if data else []

    def searchByID(id):
        sql = "SELECT * FROM t_detalle_repuestos WHERE detarep_id = %s"

        c = current_app.mysql.connection.cursor()
        c.execute(sql, (id,))

        data = c.fetchone()
        c.close()

        if not data:
            return None

        return DetalleRepuesto(
            data[0], data[1], data[2],
            data[3], data[4], data[5]
        ).to_dict()

    def add(data):
        c = current_app.mysql.connection.cursor()

        sql = """
            INSERT INTO t_detalle_repuestos
            (
                detarep_ord_id,
                detarep_rep_id,
                detarep_cantidad,
                detarep_precio_unitario
            )
            VALUES (%s, %s, %s, %s)
        """

        c.execute(sql, (
            data["detarep_ord_id"],
            data["detarep_rep_id"],
            data["detarep_cantidad"],
            data["detarep_precio_unitario"]
        ))

        c.connection.commit()
        inserted_id = c.lastrowid

        c.close()

        return {
            "detarep_id": inserted_id,
            "detarep_ord_id": data["detarep_ord_id"],
            "detarep_rep_id": data["detarep_rep_id"],
            "detarep_cantidad": data["detarep_cantidad"],
            "detarep_precio_unitario": data["detarep_precio_unitario"]
        }

    def update(id, data):
        c = current_app.mysql.connection.cursor()

        sql = """
            UPDATE t_detalle_repuestos
            SET
                detarep_ord_id = %s,
                detarep_rep_id = %s,
                detarep_cantidad = %s,
                detarep_precio_unitario = %s
            WHERE detarep_id = %s
        """

        c.execute(sql, (
            data["detarep_ord_id"],
            data["detarep_rep_id"],
            data["detarep_cantidad"],
            data["detarep_precio_unitario"],
            id
        ))

        c.connection.commit()
        c.close()

        return {
            "mensaje": f"Detalle de repuesto con ID {id} actualizado correctamente"
        }

    def delete(id):
        try:
            c = current_app.mysql.connection.cursor()

            sql = "DELETE FROM t_detalle_repuestos WHERE detarep_id = %s"

            c.execute(sql, (id,))
            c.connection.commit()

            filas_afectadas = c.rowcount
            c.close()

            if filas_afectadas == 0:
                return None

            return {
                "mensaje": f"Detalle de repuesto con ID {id} eliminado correctamente"
            }

        except Exception as e:
            if "1451" in str(e) or "foreign key" in str(e).lower():
                return {
                    "error": "No se puede eliminar el detalle de repuesto porque tiene registros asociados"
                }

            return {"error": str(e)}