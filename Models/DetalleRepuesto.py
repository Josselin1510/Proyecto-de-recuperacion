class DetalleRepuesto:

    def __init__(self, detarep_id, detarep_ord_id, detarep_rep_id,
                 detarep_cantidad, detarep_precio_unitario,
                 detarep_subtotal):

        self.__detarep_id = detarep_id
        self.__detarep_ord_id = detarep_ord_id
        self.__detarep_rep_id = detarep_rep_id
        self.__detarep_cantidad = detarep_cantidad
        self.__detarep_precio_unitario = detarep_precio_unitario
        self.__detarep_subtotal = detarep_subtotal

    # La tupla se convierte en un objeto y el objeto en diccionario
    def to_dict(self):
        return {
            "detarep_id": self.__detarep_id,
            "detarep_ord_id": self.__detarep_ord_id,
            "detarep_rep_id": self.__detarep_rep_id,
            "detarep_cantidad": self.__detarep_cantidad,
            "detarep_precio_unitario": self.__detarep_precio_unitario,
            "detarep_subtotal": self.__detarep_subtotal
        }