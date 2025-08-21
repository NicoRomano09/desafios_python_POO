#1. Persona. 
"""
Crear una clase llamada Persona. Sus atributos son: nombre, edad y
DNI. Construye los siguientes métodos para la clase:
a. Un constructor, donde los datos pueden estar vacíos.
b. Los setters y getters para cada uno de los atributos. Hay que validar las
entradas de datos.
c. mostrar(): Muestra los datos de la persona.
d. esMayorDeEdad(): Devuelve un valor lógico indicando si es mayor de
edad.
Además, crea en una aplicación de consola que permita al usuario crear un
objeto Persona y evaluar si es mayor o menor de edad.
"""

class Persona:
    def __init__(self, nombre=None, edad=None, dni=None):
        self.__nombre = None
        self.__edad = None
        self.__dni = None
        self.nombre = nombre
        self.edad = edad
        self.dni = dni
        
    @property
    def nombre(self):
        return self.__nombre
    @nombre.setter
    def nombre(self, nombre):
        if not str(nombre).isdigit() and nombre != "":
            self.__nombre = nombre
        else:
            print("\nNombre: Debe ingresar un nombre valido")   
         
    @property
    def edad(self):
        return self.__edad
    @edad.setter
    def edad(self, edad):
        if str(edad).isdigit() and int(edad) >= 0:
            self.__edad = int(edad)
        else:
            print("\nEdad: Debe ingresar una edad valida")
        
    @property
    def dni(self):
        return self.__dni
    @dni.setter
    def dni(self, dni):
        if str(dni).isdigit() and len(str(dni)) > 7:
            self.__dni = int(dni)
        else:
            print("\nDNI: Debe ingresar un dni verdadero")
    
    def __str__(self):
        return f'\nDatos de la Persona \n Nombre: {self.nombre} \n Edad: {self.edad} \n DNI: {self.dni}'
    
    def esMayorDeEdad(self, edad):
        if str(edad).isdigit():
            if int(edad) >= 18:
                return "La persona es mayor de edad"
            else:
                return "La persona es menor de edad"  
        else:
            return "No esta ingresando una edad valida" 

#Creamos un programa que le permita al usuario crear un objeto persona
nombre = input("Ingrese el nombre de la persona: ")
edad = input("Ingrese la edad de la persona: ")
dni = input("Ingrese el dni de la persona: ")
persona = Persona(nombre, edad, dni)
        
print(persona)
print(persona.esMayorDeEdad(edad))
