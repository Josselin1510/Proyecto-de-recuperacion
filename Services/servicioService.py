from flask import current_app
from Models.Servicio import Servicio


class servicioService:

    def show():
        sql = "SELECT * FROM t_servicios"

        c = current_app.mysql.connection.cursor()
        c.execute(sql)

        data = c.fetchall()
        c.close()

        return [
            Servicio(
                x[0], x[1], x[2], x[3], x[4]
            ).to_dict()
            for x in data
        ] if data else []

    def searchByID(id):
        sql = "SELECT * FROM t_servicios WHERE ser_id = %s"

        c = current_app.mysql.connection.cursor()
        c.execute(sql, (id,))

        data = c.fetchone()
        c.close()

        if not data:
            return None

        return Servicio(
            data[0], data[1], data[2], data[3], data[4]
        ).to_dict()

    def add(data):
        c = current_app.mysql.connection.cursor()

        sql = """
            INSERT INTO t_servicios
            (
                ser_nombre,
                ser_descripcion,
                ser_precio,
                ser_estado
            )
            VALUES (%s, %s, %s, %s)
        """

        c.execute(sql, (
            data["ser_nombre"],
            data.get("ser_descripcion"),
            data["ser_precio"],
            data.get("ser_estado", "ACTIVO")
        ))

        c.connection.commit()
        inserted_id = c.lastrowid

        c.close()

        return {
            "ser_id": inserted_id,
            "ser_nombre": data["ser_nombre"],
            "ser_descripcion": data.get("ser_descripcion"),
            "ser_precio": data["ser_precio"],
            "ser_estado": data.get("ser_estado", "ACTIVO")
        }

    def update(id, data):
        c = current_app.mysql.connection.cursor()

        sql = """
            UPDATE t_servicios
            SET
                ser_nombre = %s,
                ser_descripcion = %s,
                ser_precio = %s,
                ser_estado = %s
            WHERE ser_id = %s
        """

        c.execute(sql, (
            data["ser_nombre"],
            data.get("ser_descripcion"),
            data["ser_precio"],
            data.get("ser_estado", "ACTIVO"),
            id
        ))

        c.connection.commit()
        c.close()

        return {
            "mensaje": f"Servicio con ID {id} actualizado correctamente"
        }

    def delete(id):
        try:
            c = current_app.mysql.connection.cursor()

            sql = "DELETE FROM t_servicios WHERE ser_id = %s"

            c.execute(sql, (id,))
            c.connection.commit()

            filas_afectadas = c.rowcount
            c.close()

            if filas_afectadas == 0:
                return None
            
            return {
                "mensaje": f"Servicio con ID {id} eliminado correctamente"
            }

        except Exception as e:
            if "1451" in str(e) or "foreign key" in str(e).lower():
                return {
                    "error": "No se puede eliminar el servicio porque tiene registros asociados"
                }

            return {"error": str(e)}
       