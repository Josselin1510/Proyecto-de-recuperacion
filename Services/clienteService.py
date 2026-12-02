from flask import current_app
from Models.Cliente import Cliente


class clienteService:

    def show():
        sql = "SELECT * FROM t_clientes"
        c = current_app.mysql.connection.cursor()
        c.execute(sql)
        data = c.fetchall()
        c.close()

        return [
            Cliente(
                x[0], x[1], x[2], x[3], x[4],
                x[5], x[6], x[7], x[8]
            ).to_dict()
            for x in data
        ] if data else []

    def searchByID(id):
        sql = "SELECT * FROM t_clientes WHERE cli_id = %s"
        c = current_app.mysql.connection.cursor()
        c.execute(sql, (id,))
        data = c.fetchone()
        c.close()

        if not data:
            return None

        return Cliente(
            data[0], data[1], data[2], data[3],
            data[4], data[5], data[6],
            data[7], data[8]
        ).to_dict()

    def add(data):
        c = current_app.mysql.connection.cursor()

        sql = """
            INSERT INTO t_clientes
            (
                cli_documento,
                cli_nombre,
                cli_apellido,
                cli_telefono,
                cli_email,
                cli_direccion
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        c.execute(sql, (
            data.get("cli_documento"),
            data.get("cli_nombre"),
            data.get("cli_apellido"),
            data.get("cli_telefono"),
            data.get("cli_email"),
            data.get("cli_direccion")
        ))

        c.connection.commit()
        inserted_id = c.lastrowid
        c.close()

        return {
            "id": inserted_id,
            "cli_documento": data.get("cli_documento"),
            "cli_nombre": data.get("cli_nombre"),
            "cli_apellido": data.get("cli_apellido"),
            "cli_telefono": data.get("cli_telefono"),
            "cli_email": data.get("cli_email"),
            "cli_direccion": data.get("cli_direccion")
        }

    def update(id, data):
        c = current_app.mysql.connection.cursor()

        sql = """
            UPDATE t_clientes
            SET
                cli_documento = %s,
                cli_nombre = %s,
                cli_apellido = %s,
                cli_telefono = %s,
                cli_email = %s,
                cli_direccion = %s,
                cli_estado = %s
            WHERE cli_id = %s
        """

        c.execute(sql, (
            data.get("cli_documento"),
            data.get("cli_nombre"),
            data.get("cli_apellido"),
            data.get("cli_telefono"),
            data.get("cli_email"),
            data.get("cli_direccion"),
            data.get("cli_estado", "ACTIVO"),
            id
        ))

        c.connection.commit()
        c.close()

        return {
            "mensaje": f"Cliente con ID {id} actualizado correctamente"
        }

    def delete(id):
        try:
            c = current_app.mysql.connection.cursor()

            sql = "DELETE FROM t_clientes WHERE cli_id = %s"

            c.execute(sql, (id,))
            c.connection.commit()

            filas_afectadas = c.rowcount
            c.close()

            if filas_afectadas == 0:
                return None

            return {
                "mensaje": f"Cliente con ID {id} eliminado correctamente"
            }

        except Exception as e:
            if "1451" in str(e) or "foreign key" in str(e).lower():
                return {
                    "error": "No se puede eliminar el cliente porque tiene registros asociados"
                }

            return {"error": str(e)}