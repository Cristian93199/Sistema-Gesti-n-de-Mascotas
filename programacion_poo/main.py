# Tarea Semana 3.
# Estudiante: Cristian Mauricio Ortiz Bermeo
# Docente: Ing. Julio César Hurtado Jerves
# Paralelo: D

# Importo la clase Mascota desde el archivo mascota.py
from mascota import Mascota

def main():
    print(" Sistema de Gestión de Mascotas - POO \n")
    
    # Creo el primer objeto de tipo Mascota 
    print("Datos de la primera mascota:")
    nombre1 = input("Ingrese el nombre: ")
    especie1 = input("Ingrese la especie: ")
    edad1 = int(input("Ingrese la edad: "))
    mascota1 = Mascota(nombre1, especie1, edad1)
    
    # Creo un segundo objeto de tipo Mascota
    print("\nDatos de la segunda mascota:")
    nombre2 = input("Ingrese el nombre: ")
    especie2 = input("Ingrese la especie: ")
    edad2 = int(input("Ingrese la edad: "))
    mascota2 = Mascota(nombre2, especie2, edad2)
    
    # Muestro información de las mascotas
    print("\n" + "=" * 40)
    print("INFORMACIÓN DE LAS MASCOTAS REGISTRADAS")
    print("=" * 40)
    
    print("\n Mascota 1:")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    
    print("\n Mascota 2:")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()

# Ejecuto el programa
if __name__ == "__main__":
    main()