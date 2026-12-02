from flask import current_app
from Models.DetalleServicio import DetalleServicio


class detalleServicioService:

    def show():
        sql = "SELECT * FROM t_detalle_servicios"

        c = current_app.mysql.connection.cursor()
        c.execute(sql)

        data = c.fetchall()
        c.close()

        return [
            DetalleServicio(
                x[0], x[1], x[2], x[3], x[4], x[5]
            ).to_dict()
            for x in data
        ] if data else []

    def searchByID(id):
        sql = "SELECT * FROM t_detalle_servicios WHERE detaser_id = %s"

        c = current_app.mysql.connection.cursor()
        c.execute(sql, (id,))

        data = c.fetchone()
        c.close()

        if not data:
            return None

        return DetalleServicio(
            data[0], data[1], data[2],
            data[3], data[4], data[5]
        ).to_dict()

    def add(data):
        c = current_app.mysql.connection.cursor()

        sql = """
            INSERT INTO t_detalle_servicios
            (
                detaser_ord_id,
                detaser_ser_id,
                detaser_cantidad,
                detaser_precio
            )
            VALUES (%s,%s,%s,%s)
        """

        c.execute(sql, (
            data["detaser_ord_id"],
            data["detaser_ser_id"],
            data.get("detaser_cantidad", 1),
            data.get("detaser_precio")
        ))

        c.connection.commit()
        inserted_id = c.lastrowid

        c.close()

        return {
            "detaser_id": inserted_id,
            "detaser_ord_id": data["detaser_ord_id"],
            "detaser_ser_id": data["detaser_ser_id"],
            "detaser_cantidad": data.get("detaser_cantidad", 1),
            "detaser_precio": data.get("detaser_precio")
        }

    def update(id, data):
        c = current_app.mysql.connection.cursor()

        sql = """
            UPDATE t_detalle_servicios
            SET
                detaser_ord_id = %s,
                detaser_ser_id = %s,
                detaser_cantidad = %s,
                detaser_precio = %s
            WHERE detaser_id = %s
        """

        c.execute(sql, (
            data["detaser_ord_id"],
            data["detaser_ser_id"],
            data.get("detaser_cantidad", 1),
            data.get("detaser_precio"),
            id
        ))

        c.connection.commit()
        c.close()

        return {
            "mensaje": f"Detalle de servicio con ID {id} actualizado correctamente"
        }

    def delete(id):
        try:
            c = current_app.mysql.connection.cursor()

            sql = "DELETE FROM t_detalle_servicios WHERE detaser_id = %s"

            c.execute(sql, (id,))
            c.connection.commit()

            filas_afectadas = c.rowcount
            c.close()

            if filas_afectadas == 0:
                return None

            return {
                "mensaje": f"Detalle de servicio con ID {id} eliminado correctamente"
            }

        except Exception as e:
            if "1451" in str(e) or "foreign key" in str(e).lower():
                return {
                    "error": "No se puede eliminar el detalle de servicio porque tiene registros asociados"
                }

            return {"error": str(e)}