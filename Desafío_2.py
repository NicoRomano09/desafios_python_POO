#2. Área y Perímetro. 
"""
Crea una clase Rectángulo que permita calcular su área y su
perímetro. Además, crea en una aplicación de consola que permita al usuario
crear un objeto Perímetro y realizar los cálculos. 
"""
#Creamos la clase Rectangulo con 2 metodos: calcular_area() y calcular_perimetro()
class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
        
    def calcular_area(self):
        area = self.base * self.altura
        print(f'El area del rectangulo es {area}')
        
    def calcular_perimetro(self):
        perimetro = 2 * (self.base + self.altura)
        print(f'El perimetro del rectangulo es {perimetro}')

#Creamos la clase Perimetro y implementamos Herencia Simple para que herede los atributos y metodos de la clase Rectangulo    
class Perimetro(Rectangulo):
    def __init__(self, base, altura):
        super().__init__(base, altura)

#Metodo de uso:
#Creamos un programa para que el usuario cree una clase Perimetro y pueda realizar sus calculos
if __name__ == "__main__":
    base = int(input("Ingresa base: "))
    altura = int(input("Ingresa altura: "))
    rect = Perimetro(base, altura)
    rect.calcular_perimetro()
