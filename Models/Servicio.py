class Servicio:

    def __init__(self, ser_id, ser_nombre, ser_descripcion,
                 ser_precio, ser_estado):

        self.__ser_id = ser_id
        self.__ser_nombre = ser_nombre
        self.__ser_descripcion = ser_descripcion
        self.__ser_precio = ser_precio
        self.__ser_estado = ser_estado

    # La tupla se convierte en un objeto y el objeto en diccionario
    def to_dict(self):
        return {
            "ser_id": self.__ser_id,
            "ser_nombre": self.__ser_nombre,
            "ser_descripcion": self.__ser_descripcion,
            "ser_precio": self.__ser_precio,
            "ser_estado": self.__ser_estado
        }