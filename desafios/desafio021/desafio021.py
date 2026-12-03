from rich import print


class Caneta:
   def __init__(self, cor=''):
      escolha = ''
      match cor.lower().strip():
         case 'azul':
            escolha = '[blue]'
         case 'vermelho' | 'vermelha':
            escolha = 'red'
         case 'verde':
            escolha = '[green]'
         case _:
            escolha = 'white'



      self.cor = escolha
      self.tampa = True



   def destampar(self):
      self.tampa = False


   def tampar(self):
      self.tampa = True



   def escrever(self, msg=''):
      if not self.tampa:
         print(f':prohibited: A {self.cor}caneta[/] está tampada!')
         

      else:
         print(f'{self.cor}{msg}[/]', end='')


   

   def quebrar_linha(self, qtd=1):
      print('\n'*qtd, end='')



   
c1 = Caneta('azul')
c2 = Caneta('vermelho')
c3 = Caneta('verde')

c1.destampar()
c2.destampar()
c3.destampar()

c1.escrever('Olá, tudo bem? ')
c1.quebrar_linha(2)
c2.escrever('Olá, Gafanhoto! ')
c3.escrever('Vamos exercitar! ')
