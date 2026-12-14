"""
@author bcsarah@aux.py

este arquivo contém as funções auxiliares para o programa principal
"""

from pyfiglet import figlet_format
from os import system


# == [ AUXILIARY ] == #

# cria um cabeçalho com cabeçalho, descrição e tratamento de erro para as opções apresentadas na função
def criar_cabecalho(cabecalho: str, descricao: str = "", opcoes = []) -> int:
    while True:
        # mostra o cabeçalho
        system("clear") # limpa a tela com o clear do linux
        texto_ascii = figlet_format(cabecalho, font="slant")
        print(texto_ascii)
        
        # mostra a descrição
        if descricao:
            for linha in descricao.splitlines():
                print(f"  {linha}")
            print()

        # mostra as opções
        if opcoes:
            i = 1
            for opcao in opcoes:
                print(f"{i} -> {opcao}")
                i += 1
            print()

            # input e tratamento de erros
            try:
                selecao: int = int(input(">> "))
                if selecao >= 1 and selecao <= len(opcoes):
                    return selecao
            except Exception:
                continue
