from transporte import *
from rich.table import Table
from rich import print

def main():
   dist = 100

   # entrega = Drone(dist)
   # print(f'Frete de {type(entrega).__name__} em {dist}Km = {entrega.calc_frete()}')


   viagem = [Moto(dist), Caminhao(dist), Drone(dist)]


   tabela = Table(title='Tabela de preços')
   tabela.add_column('Distância')
   tabela.add_column('Tipo')
   tabela.add_column('Frete')
   for n, tipo in enumerate(viagem):
      tabela.add_row(f'{dist}', f'{type(viagem[n]).__name__}', f'{viagem[n].calc_frete()}')

   print(tabela)

if __name__ == '__main__':
   main()