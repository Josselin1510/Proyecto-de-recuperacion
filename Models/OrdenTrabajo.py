class OrdenTrabajo:

    def __init__(self, ord_id, ord_mot_id, ord_mec_id,
                 ord_fecha_ingreso, ord_fecha_salida,
                 ord_kilometraje, ord_observaciones,
                 ord_estado, ord_total):

        self.__ord_id = ord_id
        self.__ord_mot_id = ord_mot_id
        self.__ord_mec_id = ord_mec_id
        self.__ord_fecha_ingreso = ord_fecha_ingreso
        self.__ord_fecha_salida = ord_fecha_salida
        self.__ord_kilometraje = ord_kilometraje
        self.__ord_observaciones = ord_observaciones
        self.__ord_estado = ord_estado
        self.__ord_total = ord_total

    # La tupla se convierte en un objeto y el objeto en diccionario
    def to_dict(self):
        return {
            "ord_id": self.__ord_id,
            "ord_mot_id": self.__ord_mot_id,
            "ord_mec_id": self.__ord_mec_id,
            "ord_fecha_ingreso": self.__ord_fecha_ingreso,
            "ord_fecha_salida": self.__ord_fecha_salida,
            "ord_kilometraje": self.__ord_kilometraje,
            "ord_observaciones": self.__ord_observaciones,
            "ord_estado": self.__ord_estado,
            "ord_total": self.__ord_total
        }