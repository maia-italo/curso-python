from rich import print, inspect
from aluno import Aluno
from professor import Professor
from funcionario import Funcionario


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

if __name__ == '__main__':
   main()