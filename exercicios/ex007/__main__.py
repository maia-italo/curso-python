from rich import print, inspect
from classes import Aluno, Professor, Funcionario


def main():
   a1 = Aluno('José', 17, 'Informática', 'T01')
   p1 = Professor('Samuel', 37, 'Biologia', 'Mestrado')
   f1 = Funcionario('Cláudia', 27, 'Secretária', 'Secretaria')

   a1.fazer_aniversario()
   a1.fazer_matricula()
   #inspect(a1)

   p1.dar_aula()
   p1.fazer_aniversario()
   #inspect(p1)

   f1.fazer_aniversario()
   f1.bater_ponto()
   #inspect(f1, methods=True)

   a1.estudar()
   p1.estudar()
   f1.estudar()

if __name__ == '__main__':
   main()
