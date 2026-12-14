"""
@author bcsarah@main.py

esse arquivo contém a função main
não o altere se você não sabe o que está fazendo
"""

from aux import *
from game import *
from opt import *


# === [ MAIN ] === #
def main():
    match criar_cabecalho("Ebonfall", \
                          "Bem-vindo à Ebonfall!\nPreparado para começar sua aventura?", \
                          ["Jogar", "Opções", "Sair"]):

        case 1:
            jogar()
        case 2:
            opcoes()
        case 3:
            exit(0)

if __name__ == '__main__':
    main()
