class Cliente:

    def __init__(self, cli_id, cli_documento, cli_nombre, cli_apellido,
                 cli_telefono, cli_email, cli_direccion,
                 cli_fecha_registro, cli_estado):

        self.__cli_id = cli_id
        self.__cli_documento = cli_documento
        self.__cli_nombre = cli_nombre
        self.__cli_apellido = cli_apellido
        self.__cli_telefono = cli_telefono
        self.__cli_email = cli_email
        self.__cli_direccion = cli_direccion
        self.__cli_fecha_registro = cli_fecha_registro
        self.__cli_estado = cli_estado

    # la tupla se convierte en un obj y ese obj en dic

    def to_dict(self):
        return {
            "cli_id": self.__cli_id,
            "cli_documento": self.__cli_documento,
            "cli_nombre": self.__cli_nombre,
            "cli_apellido": self.__cli_apellido,
            "cli_telefono": self.__cli_telefono,
            "cli_email": self.__cli_email,
            "cli_direccion": self.__cli_direccion,
            "cli_fecha_registro": self.__cli_fecha_registro,
            "cli_estado": self.__cli_estado
        }