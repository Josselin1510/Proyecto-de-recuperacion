class Mecanico:

    def __init__(self, mec_id, mec_documento, mec_nombre, mec_apellido,
                 mec_especialidad, mec_telefono,
                 mec_fecha_contratacion, mec_estado):

        self.__mec_id = mec_id
        self.__mec_documento = mec_documento
        self.__mec_nombre = mec_nombre
        self.__mec_apellido = mec_apellido
        self.__mec_especialidad = mec_especialidad
        self.__mec_telefono = mec_telefono
        self.__mec_fecha_contratacion = mec_fecha_contratacion
        self.__mec_estado = mec_estado

    # La tupla se convierte en un objeto y el objeto en diccionario
    
    def to_dict(self):
        return {
            "mec_id": self.__mec_id,
            "mec_documento": self.__mec_documento,
            "mec_nombre": self.__mec_nombre,
            "mec_apellido": self.__mec_apellido,
            "mec_especialidad": self.__mec_especialidad,
            "mec_telefono": self.__mec_telefono,
            "mec_fecha_contratacion": self.__mec_fecha_contratacion,
            "mec_estado": self.__mec_estado
        }