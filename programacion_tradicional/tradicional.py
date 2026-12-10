# Tarea Semana 3.
# Estudiante: Cristian Mauricio Ortiz Bermeo
# Docente: Ing. Julio César Hurtado Jerves
# Paralelo: D

# Función que mepermite registrar los datos de la mascota
def registrar_mascota():
    print(" Registro de Mascota ")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota (en años): "))
    return nombre, especie, edad

# Función que muestra  información de la mascota
def mostrar_informacion(nombre, especie, edad):
    print("\n=== Información de la Mascota ===")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")

# Función principal del programa
def main():
    # Solicito datos al usuario
    nombre, especie, edad = registrar_mascota()
    # Muestro información registrada
    mostrar_informacion(nombre, especie, edad)

# Ejecuto el programa
if __name__ == "__main__":
    main()