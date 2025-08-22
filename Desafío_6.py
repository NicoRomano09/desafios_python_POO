#6. Control de Volúmen. 
"""
Crea una clase ControlVolumen que permita establecer el
volumen de un parlante (1 mínimo volumen, 10 máximo volumen). El
constructor establecerá el volumen en un nivel medio. Agrega métodos para: 1-
ajustar el volumen permitiendo que el mismo sume o reste sin salirse de los
límites y 2- mostrar el nivel de volúmen actual. Además, escribe una aplicación
de consola que permita al usuario manipular y consultar el volumen hasta que
decida salir. Al finalizar deberá mostrar el nivel actual de volumen.
"""

class ControlVolumen:
    def __init__(self):
        self.volumen = 5
        
    def ajustar_volumen(self, perilla):
        if isinstance(perilla, int) and (self.volumen + perilla) >= 0 and (self.volumen + perilla)  <= 10:
            self.volumen += perilla
            print(f"Vol.: {self.volumen}")
            if self.volumen == 1:
                print(f"Vol. min")
            elif self.volumen == 10:
                print(f"Vol. Max")
            elif self.volumen == 0:
                print(f"Mute")
        else:
            print(f"Volumen fuera de rango.")
            
    def mostrar_volumen(self):
        print(f"Volumen actual: {self.volumen}")
        
        
def menu_parlante():
    print("Ajustar Volumen")
    parlante = ControlVolumen()
    opcion = []
    while True:
        opcion = input("1. Subir/Bajar Volumen \n2. Mostra Volumen Actual \n3. Salir \nOpción: ")
        if opcion == "1":
            try:
                perilla = int(input("Modificar (numeros + subir - bajar): "))
                parlante.ajustar_volumen(perilla)
            except ValueError:
                print("No ingreso un número para modificar el volumen.")
        
        elif opcion == "2":
            parlante.mostrar_volumen()
        
        elif opcion == "3":
            parlante.mostrar_volumen()
            print("Good Bye")
            break
            
        else:
            print("No ingreso una opción valida. Intentelo de nuevo.")
            
if __name__ == "__main__":
    menu_parlante()
