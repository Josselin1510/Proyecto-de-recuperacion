class Repuesto:

    def __init__(self, rep_id, rep_nombre, rep_descripcion,
                 rep_marca, rep_stock, rep_precio_unitario,
                 rep_estado):

        self.__rep_id = rep_id
        self.__rep_nombre = rep_nombre
        self.__rep_descripcion = rep_descripcion
        self.__rep_marca = rep_marca
        self.__rep_stock = rep_stock
        self.__rep_precio_unitario = rep_precio_unitario
        self.__rep_estado = rep_estado

    # La tupla se convierte en un objeto y el objeto en diccionario
    
    def to_dict(self):
        return {
            "rep_id": self.__rep_id,
            "rep_nombre": self.__rep_nombre,
            "rep_descripcion": self.__rep_descripcion,
            "rep_marca": self.__rep_marca,
            "rep_stock": self.__rep_stock,
            "rep_precio_unitario": self.__rep_precio_unitario,
            "rep_estado": self.__rep_estado
        }