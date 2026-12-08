from abc import ABC, abstractmethod
from math import pi

class Poligono(ABC):
   qtd_lados: int = 0

   def __init__(self, qtd_lados=0):
      self.qtd_lados = qtd_lados

   @abstractmethod
   def perimetro(self):
      pass

   @abstractmethod
   def area(self):
      pass


class Quadrado(Poligono):
   
   def __init__(self, lado=0):
      super().__init__(qtd_lados=4)
      self.lado:float = lado

   def perimetro(self):
      self.perim = self.lado * self.qtd_lados
      return self.perim

   def area(self):
      self.area = self.lado ** 2
      return self.area


class Circulo(Poligono):
   
   def __init__(self, raio=0):
      super().__init__(qtd_lados=0)
      self.raio = raio

   def perimetro(self):
      self.perim = 2 * pi * self.raio
      return self.perim

   def area(self):
      self.area = pi * (self.raio ** 2)
      return self.area
