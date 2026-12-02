from flask import current_app
from Models.Repuesto import Repuesto


class repuestoService:

    def show():
        sql = "SELECT * FROM t_repuestos"

        c = current_app.mysql.connection.cursor()
        c.execute(sql)

        data = c.fetchall()
        c.close()

        return [
            Repuesto(
                x[0], x[1], x[2], x[3],
                x[4], x[5], x[6]
            ).to_dict()
            for x in data
        ] if data else []

    def searchByID(id):
        sql = "SELECT * FROM t_repuestos WHERE rep_id = %s"

        c = current_app.mysql.connection.cursor()
        c.execute(sql, (id,))

        data = c.fetchone()
        c.close()

        if not data:
            return None

        return Repuesto(
            data[0], data[1], data[2], data[3],
            data[4], data[5], data[6]
        ).to_dict()

    def add(data):
        c = current_app.mysql.connection.cursor()

        sql = """
            INSERT INTO t_repuestos
            (
                rep_nombre,
                rep_descripcion,
                rep_marca,
                rep_stock,
                rep_precio_unitario,
                rep_estado
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        c.execute(sql, (
            data["rep_nombre"],
            data.get("rep_descripcion"),
            data.get("rep_marca"),
            data.get("rep_stock", 0),
            data["rep_precio_unitario"],
            data.get("rep_estado", "ACTIVO")
        ))

        c.connection.commit()
        inserted_id = c.lastrowid

        c.close()

        return {
            "rep_id": inserted_id,
            "rep_nombre": data["rep_nombre"],
            "rep_descripcion": data.get("rep_descripcion"),
            "rep_marca": data.get("rep_marca"),
            "rep_stock": data.get("rep_stock", 0),
            "rep_precio_unitario": data["rep_precio_unitario"],
            "rep_estado": data.get("rep_estado", "ACTIVO")
        }

    def update(id, data):
        c = current_app.mysql.connection.cursor()

        sql = """
            UPDATE t_repuestos
            SET
                rep_nombre = %s,
                rep_descripcion = %s,
                rep_marca = %s,
                rep_stock = %s,
                rep_precio_unitario = %s,
                rep_estado = %s
            WHERE rep_id = %s
        """

        c.execute(sql, (
            data["rep_nombre"],
            data.get("rep_descripcion"),
            data.get("rep_marca"),
            data.get("rep_stock", 0),
            data["rep_precio_unitario"],
            data.get("rep_estado", "ACTIVO"),
            id
        ))

        c.connection.commit()
        c.close()

        return {
            "mensaje": f"Repuesto con ID {id} actualizado correctamente"
        }

    def delete(id):
        try:
            c = current_app.mysql.connection.cursor()

            sql = "DELETE FROM t_repuestos WHERE rep_id = %s"

            c.execute(sql, (id,))
            c.connection.commit()

            filas_afectadas = c.rowcount
            c.close()

            if filas_afectadas == 0:
                return None

            return {
                "mensaje": f"Repuesto con ID {id} eliminado correctamente"
            }

        except Exception as e:
            if "1451" in str(e) or "foreign key" in str(e).lower():
                return {
                    "error": "No se puede eliminar el repuesto porque tiene registros asociados"
                }

            return {"error": str(e)}