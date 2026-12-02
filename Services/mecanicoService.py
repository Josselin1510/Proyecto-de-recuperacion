from flask import current_app
from Models.Mecanico import Mecanico


class mecanicoService:

    def show():
        sql = "SELECT * FROM t_mecanicos"

        c = current_app.mysql.connection.cursor()
        c.execute(sql)

        data = c.fetchall()
        c.close()

        return [
            Mecanico(
                x[0], x[1], x[2], x[3],
                x[4], x[5], x[6], x[7]
            ).to_dict()
            for x in data
        ] if data else []

    def searchByID(id):
        sql = "SELECT * FROM t_mecanicos WHERE mec_id = %s"

        c = current_app.mysql.connection.cursor()
        c.execute(sql, (id,))

        data = c.fetchone()
        c.close()

        if not data:
            return None

        return Mecanico(
            data[0], data[1], data[2], data[3],
            data[4], data[5], data[6], data[7]
        ).to_dict()

    def add(data):
        c = current_app.mysql.connection.cursor()

        sql = """
            INSERT INTO t_mecanicos
            (
                mec_documento,
                mec_nombre,
                mec_apellido,
                mec_especialidad,
                mec_telefono,
                mec_fecha_contratacion,
                mec_estado
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        c.execute(sql, (
            data["mec_documento"],
            data["mec_nombre"],
            data["mec_apellido"],
            data.get("mec_especialidad"),
            data.get("mec_telefono"),
            data.get("mec_fecha_contratacion"),
            data.get("mec_estado", "ACTIVO")
        ))

        c.connection.commit()
        inserted_id = c.lastrowid

        c.close()

        return {
            "mec_id": inserted_id,
            "mec_documento": data["mec_documento"],
            "mec_nombre": data["mec_nombre"],
            "mec_apellido": data["mec_apellido"],
            "mec_especialidad": data.get("mec_especialidad"),
            "mec_telefono": data.get("mec_telefono"),
            "mec_fecha_contratacion": data.get("mec_fecha_contratacion"),
            "mec_estado": data.get("mec_estado", "ACTIVO")
        }

    def update(id, data):
        c = current_app.mysql.connection.cursor()

        sql = """
            UPDATE t_mecanicos
            SET
                mec_documento = %s,
                mec_nombre = %s,
                mec_apellido = %s,
                mec_especialidad = %s,
                mec_telefono = %s,
                mec_fecha_contratacion = %s,
                mec_estado = %s
            WHERE mec_id = %s
        """

        c.execute(sql, (
            data["mec_documento"],
            data["mec_nombre"],
            data["mec_apellido"],
            data.get("mec_especialidad"),
            data.get("mec_telefono"),
            data.get("mec_fecha_contratacion"),
            data.get("mec_estado", "ACTIVO"),
            id
        ))

        c.connection.commit()
        c.close()

        return {
            "mensaje": f"Mecánico con ID {id} actualizado correctamente"
        }

    def delete(id):
        try:
            c = current_app.mysql.connection.cursor()

            sql = "DELETE FROM t_mecanicos WHERE mec_id = %s"

            c.execute(sql, (id,))
            c.connection.commit()

            filas_afectadas = c.rowcount
            c.close()

            if filas_afectadas == 0:
                return None

            return {
                "mensaje": f"Mecánico con ID {id} eliminado correctamente"
            }

        except Exception as e:
            if "1451" in str(e) or "foreign key" in str(e).lower():
                return {
                    "error": "No se puede eliminar el mecánico porque tiene registros asociados"
                }

            return {"error": str(e)}