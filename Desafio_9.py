#9. Registro de Estudiantes. 
"""
Escribe un programa que permita registrar estudiantes
en un arreglo. Cada estudiante debe tener un nombre, una edad y una lista de
asignaturas en las que está inscrito. Implementa una clase Estudiante con los
atributos mencionados y métodos para agregar asignaturas, mostrar la
información del estudiante y calcular su promedio de calificaciones.
"""

class Estudiante:
    estudiantes = {}
    
    def __init__(self, nombre, edad):
        self.id = len(Estudiante.estudiantes) + 1
        self.nombre = nombre
        self.edad = edad
        self.asignaturas = {}
        Estudiante.estudiantes[self.id] = self
        
    def añadir_asignatura(self):
        clave = input("Ingrese la asignatura: ")
        try:
            valor = input("Ingrese la calificación: ")
            self.asignaturas[clave] = valor
        except ValueError:
            print("La calificación debe ser un número.")
    
    def mostrar_informacion(self):
        print(f'\nEstudiante: {self.nombre} \n ID: {self.id} \nEdad: {self.edad}')
        if self.asignaturas:    
            for asign, calif in self.asignaturas.items():
                print(f'\nAsignatura: {asign} \nNota: {calif}\n')
    
    def mostrar_calificaciones(self):
        contador = 0
        acum = 0
        for calif in self.asignaturas.values():
            contador += 1
            acum += int(calif)
            resultado = acum / contador
        print(f"El promedio de notas del estudiante es: {resultado}")
        
def seleccionar_estudiante():
    print("\nEstudiantes Registrados:")
    for est in Estudiante.estudiantes.values():
        print(f'ID: {est.id} Nombre: {est.nombre}')
    try:
        est_id = int(input("Ingrese el ID del estudiante: "))
        return Estudiante.estudiantes.get(est.id)
    except ValueError:
        print("ID ingresado invalido. Intentelo nuevamente")
        return None
        
def menu_escuela():
    estudiante = None
    while True:
        opcion = input("Seleccione una opción: \n1. Registrar Estudiante \n2. Añadir Asignatura \n3. Mostrar información \n4. Promedio de notas \nOpción: ")
        if opcion == "1":
            nombre = input("Nombre: ")
            try:
                edad = abs(int(input("Edad: ")))
            except ValueError:
                print("La edad debe ser un numero.")
            estudiante = Estudiante(nombre, edad)
            
        elif opcion == "2":
            estudiante = seleccionar_estudiante()
            if estudiante:
                estudiante.añadir_asignatura()
            else:
                print("Primero debe registrar un estudiante.")          
            
        elif opcion == "3":
            estudiante = seleccionar_estudiante()
            if estudiante:
                estudiante.mostrar_informacion()
            else:
                print("Primero debe ingresar información para mostrar.")
            
        elif opcion == "4":
            estudiante = seleccionar_estudiante()
            if estudiante:
                estudiante.mostrar_calificaciones()
            else:
                print("Primero el estudiante debe rendir un examen.")
                
        elif opcion == "5":
            print("Muchas gracias por utilizar el sistema. Hasta pronto")
            break
            
        else:
            print("Opcion invalida. Intentelo nuevamente.")
            
if __name__ == "__main__":
    menu_escuela()
    