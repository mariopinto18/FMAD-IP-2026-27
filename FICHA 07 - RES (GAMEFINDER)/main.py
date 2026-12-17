# Import jogos.py com lista de dicionários de jogos
from jogos import jogos
#import time






def missao2():
    """
    imprimir o titulo de todos os jogos
    """
    limparConsole()
    print("\n\t\t\t\tMissão 2: Descobrir o catálogo de jogos\n")
    for jogo in jogos:
        print(jogo["titulo"])
    input()


def missao3Cabecalho():
    limparConsole()
    print("\n\t\t\t\tMissão 3: Conhecer cada jogo\n")
    print("\n")
    print("\tTítulo \t\t\t\t\tGénero\t\t\tPreço\t\t\tAvaliação")
    print("\t", end = "")
    print("-"*95)


def missao3():
    """
    
    """
    missao3Cabecalho()
    lin=0
    for jogo in jogos:
        print(f"\t{jogo["titulo"].ljust(30)[0:30]} \t\t{jogo["genero"].ljust(20)[0:20]} \t{jogo["preco"]} \t\t\t{jogo["avaliacao"]}" )
        lin+=1
        if lin == 10:
            print("\n\tPrima <ENTER> para continuar")
            input()
            lin=1
            missao3Cabecalho()
    input()
  


def missao4():   
    """
    Mostrar jogo com determinado ID
    """
    limparConsole()
    jogoID=int(input("\n\n\t\t Qual o ID do Jogo?: "))

    result = [jogo for jogo in jogos if jogo["id"] == jogoID]

    if len(result) ==0:
        print("\n\n\t\tNão existe nenhum jogo com esse ID!")
    else:
        # Imprimir atributos do Jogo
        result = result[0] 
        print(f"\n\tJogo ID: {result["id"]} \n\tTitulo : {result["titulo"]} \n\tGénero : {result["titulo"]} \
              \n\tPlataformas: {result["plataformas"]} \n\tAvaliação: {result["avaliacao"]}")
    input()




def missao5():
    """
    Pesquisar jogo por texto ...
    """
    limparConsole()
    txtPesquisa =input("\n\n\t\t Título do Jogo deve incluir: ").lower()
    
    result = [jogo for jogo in jogos if txtPesquisa in jogo["titulo"].lower()]
    if len(result) == 0:
        print("\n\n\t\tNão existe nenhum jogo com esse texto no título!")
        return
    missao3Cabecalho()    # o cabeçalho da consulta pode ser o mesmo da missão 3
    for jogo in result:
        print(f"\t{jogo["titulo"].ljust(30)[0:30]} \t\t{jogo["genero"].ljust(20)[0:20]} \
              \t{jogo["preco"]} \t\t\t{jogo["avaliacao"]}" )
         
    input()



def limparConsole():  
    """ 
    \033 representa o carácter de escape (ESC, código 27).
    [H move o cursor para o canto superior esquerdo: lin1, col1
    [2J apaga todo o conteúdo da consola
    """
    #print("\033[H\033[2J", end="")
    print("\033[44;97m\033[H\033[2J", end="")

#-------------------------------------------------------
def menu():
    
   opcao = ""
   while opcao != "0":
        limparConsole()
        print("\n\t\t\t\tBem-vindo ao GameFinder!\n")
        print("\t\t\t--------------------------------- ")
        print("\t\t\t\tGAMEINDER: " )
        print("\t\t\t--------------------------------- ")
        print("\t\t\t1. Descobrir o catálogo de jogos")
        print("\t\t\t2. Conhecer cada jogo")
        print("\t\t\t3. Ficha completa dos jogos")
        print("\t\t\t4. Onde está o meu jogo?")
        print("\t\t\t0. Sair")
    # Validar a opção inserida no MENU
        while True:
            try:
                opcao = input("\n\t\t\tEscolha uma opção: ")
            except ValueError:
                print("\nOpção inválida. Tente novamente.")
            else:
                break
        match opcao:
            case '1': missao2()
            case '2': missao3()
            case '3': missao4()
            case '4': missao5()

   print("\n\n\t\tObrigado por usar o GameFinder...") 
  
   


"""
MAIN.PY - GameFinder
"""
menu()