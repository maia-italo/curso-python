from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel


class Funcionario(ABC):
   sal_min = 1612
   inss = 7.5
   def __init__(self, nome='', sal_bruto=0, salario=0):
      self.nome = nome
      self.sal_bruto = sal_bruto
      self.salario = salario

   @abstractmethod
   def calc_sal(self):
      pass

   def analisar_sal(self):
      self.salario = self.sal_bruto - (self.sal_bruto * self.inss / 100)
      conteudo = f'O salário de [blue]{self.nome}[/] [purple]({type(self).__name__})[/] é de [green]R${self.salario}[/] e corresponde a [yellow]{self.salario / self.sal_min:.1f} salários mínimos[/]'
      analise = Panel(conteudo, title='Análise de salário', width=40)
      print(analise)



class Horista(Funcionario):
   def __init__(self, nome='', valor_hora=0, horas_trab=0):
      super().__init__(nome)
      self.nome = nome
      self.valor_hora = valor_hora
      self.horas_trab = horas_trab

   def calc_sal(self):
      self.sal_bruto = self.valor_hora * self.horas_trab
      self.salario = self.sal_bruto - (self.sal_bruto * self.inss /100)


class Mensalista(Funcionario):
   def __init__(self, nome='', sal_bruto=0):
      super().__init__(nome, sal_bruto)
      self.nome = nome
      self.sal_bruto = sal_bruto

   def calc_sal(self):
      self.salario = self.sal_bruto - (self.sal_bruto * self.inss / 100)