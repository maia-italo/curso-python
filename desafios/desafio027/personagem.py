from abc import ABC, abstractmethod
from random import randint

class Pesonagem(ABC):
   def __init__(self, nome='', vida=0):
      self.nome = nome
      self.vida = vida
      self.golpes = 0

   def atacar(self, alvo, dano=0):
      self.golpes = randint(1, dano)
      alvo.receber_dano(alvo, self.golpes)
      print(f'{self.nome} ({self.vida}) atacou {alvo.nome} ({alvo.vida}) e causou {self.golpes} de dano!')

   def receber_dano(self, alvo, dano=0):
      alvo.vida -= self.golpes

   @abstractmethod
   def curar(self):
      pass


class Guerreiro(Pesonagem):
   def __init__(self, nome='', vida=0):
      super().__init__(nome, vida)
      self.nome = nome
      self.vida = vida

   def curar(self):
      cura = randint(1, 100)
      self.vida += cura
      print(f'{self.nome} ({self.vida}) enrolou ataduras nos ferimentos e recuperou {cura} de vida!')


class Mago(Pesonagem):
   def __init__(self, nome='', vida=0):
      super().__init__(nome, vida)
      self.nome = nome
      self.vida = vida

   def curar(self):
      cura = randint(1, 100)
      self.vida += cura
      print(f'{self.nome} ({self.vida}) fez uma magia de cura e recuperou {cura} de vida!')