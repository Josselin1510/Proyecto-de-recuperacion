class DetalleServicio:

    def __init__(self, detaser_id, detaser_ord_id, detaser_ser_id,
                 detaser_cantidad, detaser_precio,
                 detaser_subtotal):

        self.__detaser_id = detaser_id
        self.__detaser_ord_id = detaser_ord_id
        self.__detaser_ser_id = detaser_ser_id
        self.__detaser_cantidad = detaser_cantidad
        self.__detaser_precio = detaser_precio
        self.__detaser_subtotal = detaser_subtotal

    # La tupla se convierte en un objeto y el objeto en diccionario
    
    def to_dict(self):
        return {
            "detaser_id": self.__detaser_id,
            "detaser_ord_id": self.__detaser_ord_id,
            "detaser_ser_id": self.__detaser_ser_id,
            "detaser_cantidad": self.__detaser_cantidad,
            "detaser_precio": self.__detaser_precio,
            "detaser_subtotal": self.__detaser_subtotal
        }