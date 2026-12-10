from abc import ABC, abstractmethod

class Transporte(ABC):
   def __init__(self, dist=0):
      self.distancia = dist
      self.frete = 0

   @abstractmethod
   def calc_frete(self):
      pass

class Moto(Transporte):
   fator = 0.50

   def __init__(self, dist=0):
      super().__init__(dist=0)      

   def calc_frete(self):
      self.frete = self.distancia * Moto.fator
      return f'A entrega vai custar R$ {self.frete:.2f}'


class Caminhao(Transporte):
   fator = 1.20

   def __init__(self, dist=0):
      super().__init__(dist=0)  

   def calc_frete(self):
      if self.distancia < 50:
         return 'Distância mínima de 50Km.'
      else:
         self.frete = self.distancia * Caminhao.fator
         return f'A entrega vai custar R$ {self.frete:.2f}'

class Drone(Transporte):
   fator = 9.50

   def __init__(self, dist=0):
      super().__init__(dist=0)      

   def calc_frete(self):
      if self.distancia > 10:
         return f'Distância máxima de 10Km.'
      else:
         self.frete = self.distancia * Drone.fator
         return f'A entrega vai custar R$ {self.frete:.2f}'