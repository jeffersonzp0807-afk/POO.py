class Mascota:
    reino = "Animal"
    total_mascotas = 0

    def __init__(self, nombre, especie):
        self.nombre = nombre
        self.especie = especie
        Mascota.total_mascotas += 1

    def mostrar_total(self):
        print(f"Hay {Mascota.total_mascotas} mascotas registradas")


m1 = Mascota("Firulais", "perro")
m2 = Mascota("Michi", "gato")
m3 = Mascota("Piolín", "pájaro")

print("Total de mascotas:", Mascota.total_mascotas)
print(m1.reino, m2.reino)
print(m1.nombre, m2.nombre, m3.nombre)

m1.mostrar_total()


# --- RESPUESTA AL RETO FINAL ---
# ¿Qué pasa con el total si borras una mascota con del m1?
# R/ El total de mascotas se mantiene igual (en 3). Esto ocurre porque el contador 
# solo se incrementa al crear el objeto (__init__), pero no se decrementa automáticamente 
# al usar "del".
# ¿Cómo lo solucionarías?
# R/ Se podría implementar el método destructor (__del__) dentro de la clase para que 
# reste 1 al contador, o bien crear un método explícito para dar de baja a la mascota.