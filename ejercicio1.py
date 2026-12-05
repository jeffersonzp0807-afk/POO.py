class Mascota:
    def __init__(self, nombre, especie, edad):
       
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        print(f"Hola, soy {self.nombre} y soy un {self.especie}")

    def cumplir_anios(self):
        self.edad += 1
        print(f"{self.nombre} ahora tiene {self.edad} años")

#
mascota1 = Mascota("Firulais", "perro", 3)
mascota2 = Mascota("Michi", "gato", 2)

mascota1.presentarse()
mascota2.presentarse()


mi_mascota = Mascota("Firulais", "perro", 3)
mi_mascota.cumplir_anios()
mi_mascota.cumplir_anios()