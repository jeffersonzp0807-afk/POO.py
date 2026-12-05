class Mascota:
    def __init__(self, nombre):
        self.nombre = nombre

    def comer(self):
        print(f"{self.nombre} está comiendo")


class Perro(Mascota):
    def __init__(self, nombre, raza):
        super().__init__(nombre)
        self.raza = raza

    def ladrar(self):
        print(f"{self.nombre} dice: ¡Guau,guau!")


class Gato(Mascota):
    def __init__(self, nombre, color):
        super().__init__(nombre)
        self.color = color

    def maullar(self):
        print(f"{self.nombre} dice: ¡Miau,miau!")


class Cachorro(Perro):
    def jugar(self):
        print(f"{self.nombre} está jugando con la pelota")


perro = Perro("Firulais", "Labrador")
gato = Gato("Michi", "negro")

perro.comer()
perro.ladrar()
gato.comer()
gato.maullar()

c = Cachorro("minky", "Golden Retriever")
c.comer()
c.ladrar()
c.jugar()

# --- RESPUESTA AL RETO FINAL ---
# ¿De qué clases hereda un Cachorro?
# R/ Hereda de la clase Perro de forma directa y de la clase Mascota de forma indirecta 
# (herencia multinivel), lo que le permite acceder a los métodos de ambas clases.