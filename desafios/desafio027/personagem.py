from abc import ABC, abstractmethod
from random import randint, randrange
from rich import print
from rich.panel import Panel

class Pesonagem(ABC):
   def __init__(self, nome=None, vida=1000):
      self.nome = nome
      self.vida = vida
      self.golpes = []

   def atacar(self, alvo, forca=100):
      if self.vida > 0 and alvo.vida > 0:
         golpe = self.golpes[randrange(0, len(self.golpes))]

         print(f'[green]{self.nome}[/]({self.vida}) atacou [red]{alvo.nome}[/]({alvo.vida}) com um [blue]{golpe}[/] de força {forca}')
         alvo.receber_dano(forca)

      else:
         print(f'O ataque {self.nome} -> {alvo.nome} não pode acontecer')

      

   def receber_dano(self, dano=100):
      fator = randint(0, dano)
      self.vida -= fator
      if self.vida < 0:
         self.vida = 0
      print (f'[blue]{self.nome}[/] recebeu dano de [red]{fator}[/]')

   @abstractmethod
   def curar(self):
      pass

   def status_personagem(self):
      
      conteudo = f'Nome: {self.nome}'
      conteudo += f'\nVida: {self.vida}'
      conteudo += f'\n Golpes disponíveis: {self.golpes}'
      status = Panel(conteudo, title=f'Statu de {self.nome}', width=40)
      

      print(status)


class Guerreiro(Pesonagem):
   def __init__(self, nome, vida):
      super().__init__(nome, vida)
      self.golpes = ['Soco', 'Golpe de Machado', 'Pullo Giratório']

   def curar(self):
      fator = randint(0, 100)
      self.vida += fator
      print(f'[blue]{self.nome}[/] enrolou uma atadura nos ferimentos e [green]recuperou {fator} pontos[/] de vida')


class Mago(Pesonagem):
   def __init__(self, nome='', vida=0):
      super().__init__(nome, vida)
      self.golpes = ['Bola de Fogo', 'Raio de Luz', 'Magia Estática']

   def curar(self):
      fator = randint(0, 100)
      self.vida += fator
      print(f'[blue]{self.nome}[/] fez uma magia de cura e [green]recuperou {fator} pontos[/] de vida')
