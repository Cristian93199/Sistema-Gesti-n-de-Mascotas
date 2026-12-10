# Tarea Semana 3.
# Estudiante: Cristian Mauricio Ortiz Bermeo
# Docente: Ing. Julio Cesar Hurtado Jerves
# Paralelo: D

# Defino la clase Mascota
class Mascota:
    # Metodo constructor: inicializo los atributos
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
    
    # Metodo en donde muestro la informacion de la mascota
    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")
    
    # Metodo en el que la mascota hace un sonido
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print(f"🐶 {self.nombre} dice: ¡Guau, guau!")
        elif self.especie.lower() == "gato":
            print(f"🐱 {self.nombre} dice: ¡Miau, miau!")
        else:
            print(f"🐾 {self.nombre} hace un sonido característico de su especie.")
            