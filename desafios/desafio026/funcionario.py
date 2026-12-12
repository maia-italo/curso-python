from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel


class Funcionario(ABC):
   sal_min = 1612
   inss = 7.5
   def __init__(self, nome=None):
      self.nome = nome
      self.sal_bruto = 0
      self.salario = 0

   @abstractmethod
   def calc_sal(self):
      pass

   def analisar_sal(self):
      base = self.salario / Funcionario.sal_min
      conteudo = f'O salário de [blue]{self.nome}[/] [purple]({self.__class__.__name__})[/] é de [green]R${self.salario}[/] e corresponde a [yellow]{base:.1f} salários mínimos[/]'
      analise = Panel(conteudo, title='Análise de salário', width=40)
      print(analise)



class Horista(Funcionario):
   def __init__(self, nome=None, valor_hora=7.37, horas_trab=220):
      super().__init__(nome)
      self.valor_hora = valor_hora
      self.horas_trab = horas_trab
      self.sal_bruto = self.valor_hora * self.horas_trab

   def calc_sal(self):
      self.salario = self.sal_bruto - (self.sal_bruto * Funcionario.inss / 100)


class Mensalista(Funcionario):
   def __init__(self, nome=None, sal_bruto=Funcionario.sal_min):
      super().__init__(nome)
      self.sal_bruto = sal_bruto

   def calc_sal(self):
      self.salario = self.sal_bruto - (self.sal_bruto * Funcionario.inss / 100)