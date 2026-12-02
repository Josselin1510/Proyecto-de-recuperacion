class Motocicleta:

    def __init__(self, mot_id, mot_cli_id, mot_placa, mot_marca,
                 mot_modelo, mot_anio, mot_cilindraje,
                 mot_color, mot_estado):

        self.__mot_id = mot_id
        self.__mot_cli_id = mot_cli_id
        self.__mot_placa = mot_placa
        self.__mot_marca = mot_marca
        self.__mot_modelo = mot_modelo
        self.__mot_anio = mot_anio
        self.__mot_cilindraje = mot_cilindraje
        self.__mot_color = mot_color
        self.__mot_estado = mot_estado

    # La tupla se convierte en un objeto y el objeto en diccionario
    
    def to_dict(self):
        return {
            "mot_id": self.__mot_id,
            "mot_cli_id": self.__mot_cli_id,
            "mot_placa": self.__mot_placa,
            "mot_marca": self.__mot_marca,
            "mot_modelo": self.__mot_modelo,
            "mot_anio": self.__mot_anio,
            "mot_cilindraje": self.__mot_cilindraje,
            "mot_color": self.__mot_color,
            "mot_estado": self.__mot_estado
        }