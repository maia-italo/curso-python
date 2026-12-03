from rich import print
from rich.panel import Panel
from os import system

class ControleRemoto:
   canal_min:int = 1
   canal_max:int = 5
   volume_min:int = 1
   volume_max:int = 7
   def __init__(self, canal=1, volume=2):
      self.power:bool = False
      self.canal_atual:int = canal
      self.volume_atual:int = volume

   def on_off(self):
      self.power = not self.power

   def canal_mais(self):
      if self.power:
         if self.canal_atual == ControleRemoto.canal_max:
            self.canal_atual = ControleRemoto.canal_min
         else:
            self.canal_atual += 1

   def canal_menos(self):
      if self.power:
         if self.canal_atual == ControleRemoto.canal_min:
            self.canal_atual = ControleRemoto.canal_max
         else:
            self.canal_atual -= 1

   def volume_mais(self):
      if self.power:
         if self.volume_atual != ControleRemoto.volume_max:
            self.volume_atual += 1

   def volume_menos(self):
      if self.power:
         if self.volume_atual != ControleRemoto.volume_min:
            self.volume_atual -= 1

   def main(self):
      conteudo = ''

      if not self.power:
         conteudo = f':prohibited: [red]A tv está desligada[/]'
      else:
         conteudo = 'CANAL  = '
         for canal in range(__class__.canal_min, __class__.canal_max+1):
            if canal == self.canal_atual:
               conteudo += f'[yellow on yellow] {canal} [/]'
            else:
               conteudo += f' {canal} '

         conteudo += f'\nVOLUME = '
         for volume in range(ControleRemoto.volume_min, ControleRemoto.volume_max+1):
            if volume <= self.volume_atual:
               conteudo += f'[black on cyan]  [/]'
            else:
               conteudo += f'[black on white]  [/]'

      tv = Panel(conteudo, title='[ TV ]', width=30)
      print(tv)
      


c1 = ControleRemoto()
while True:
   system('clear')
   c1.main()
   comando = str(input(f' < CH{c1.canal_atual} >   - VOL{c1.volume_atual} +   '))
   match comando:
      case '0':
         break
      case '@':
         c1.on_off()
      case '>':
         c1.canal_mais()
      case '<':
         c1.canal_menos()
      case '+':
         c1.volume_mais()
      case '-':
         c1.volume_menos()
   