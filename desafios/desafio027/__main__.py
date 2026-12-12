from personagem import *


def main():

   p1 = Guerreiro('Kratos', 2000)
   p2 = Mago('Merlin', 3000)
   p1.atacar(p2, 300)
   p2.curar()
   p2.atacar(p1, 200)

   p1.status_personagem()
   p2.status_personagem()

if __name__ == '__main__':
   main()
