# Sistema de Gestión de Mascotas

##  Tarea Semana 3.
# Estudiante: Cristian Mauricio Ortiz Bermeo
# Docente: Ing. Julio César Hurtado Jerves
# Paralelo: D

##  Descripción de los Programas Desarrollados

### Programa 1: Programación Tradicional
Este programa se desarrolla siguiendo un enfoque procedural. Utiliza funciones independientes para registrar los datos de una mascota ingresados por teclado y para mostrar la información de forma organizada en pantalla. Los datos se pasan entre funciones mediante parámetros y valores de retorno. No se utilizan clases ni objetos, solo variables y funciones.

### Programa 2: Programación Orientada a Objetos (POO)
Este programa utiliza el paradigma orientado a objetos mediante una clase llamada `Mascota`. La clase contiene los atributos `nombre`, `especie` y `edad`, así como los métodos `mostrar_informacion()` y `hacer_sonido()`. En el programa principal se crean dos objetos de tipo `Mascota`, cada uno con sus propios datos, y se ejecutan sus métodos para mostrar la información registrada.

---

##  Reflexión: Diferencias entre la Programación Tradicional y la Programación Orientada a Objetos

Al desarrollar ambos programas para resolver el mismo problema, pude identificar las siguientes diferencias:

- Estructura del código: En la programación tradicional, el código se organiza en funciones independientes y los datos se manejan por separado, por lo que hay que pasar información de una función a otra constantemente. En cambio, en la programación orientada a objetos, los datos y las funciones que los utilizan se agrupan dentro de una clase, lo que mantiene todo relacionado junto.

- Manejo de información: En el enfoque tradicional, si necesito guardar los datos de varias mascotas, tengo que crear nuevas variables o listas manualmente. Con la POO, simplemente creo un nuevo objeto a partir de la misma clase y este ya conserva su propia información de forma automática.

- Reutilización: La clase funciona como una plantilla que puedo usar cuantas veces quiera para crear nuevos objetos sin repetir código. En el enfoque tradicional, para manejar más de una mascota tendría que duplicar llamadas a funciones y variables, lo que hace el código más extenso y difícil de mantener.

- Mantenimiento: Si necesito cambiar algo sobre la mascota, por ejemplo agregar un nuevo dato, en la POO solo lo modifico en la clase y todos los objetos se ven afectados. En la programación tradicional tendría que revisar cada función que trabaja con esa información.

En conclusión, ambos enfoques resuelven el problema, pero la Programación Orientada a Objetos ofrece una estructura más clara, ordenada y fácil de ampliar, especialmente cuando los proyectos crecen en tamaño y complejidad.