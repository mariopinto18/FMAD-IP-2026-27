import os

listaContinentes = ["Europa", "America", "Africa", "Asia", "Oceania"]
npaises = [0,0,0,0,0]


def cleanConsole():  
    """ 
    \033 representa o carácter de escape (ESC, código 27).
    [H move o cursor para o canto superior esquerdo: lin1, col1
    [2J apaga todo o conteúdo da consola
    """
    print("\033[H\033[2J", end="")
  


def header():
    print()
    print()
    print("\t\t    País     \t Continente \t Capital")
    print("\t\t------------------------------------------")



def lerFicheiro():
    """
    Devolve o conteúdo existente em ficheiro
    """
    listaPaises = []
    if os.path.exists(ficheiro) == True:
        fPaises = open(ficheiro, "r", encoding="utf-8")
        listaPaises = fPaises.readlines()
        fPaises.close()
    return listaPaises


def paisExiste(pais):
    """ 
    Função que verifica se o pais já existe no ficheiro. 
    Devolve devolve True se existir, caso contrário False
    """
    try:
        fPaises = open(ficheiro, "r", encoding="utf-8")
        listaPaises = fPaises.readlines()
    except Exception as e:
        print(f'Ocorreu um erro na leitura do ficheiro: {e}')
        input()
        return True
    finally:
        fPaises.close()

    for linha in listaPaises:      # percorre toda a lista paises
        if linha.split(';')[0] == pais:   # CASO encontre o país no FICHEIRO
            return True
    return False  # se chegou ao fim do for e nunca devolveu True, é pq o pais não existe no ficheiro


def saveFile(pais, continente):
    """
    Append a new line to the file paises.txt
    """ 
    linha = pais + ";" + continente + "\n"
    f = open(ficheiro, "a", encoding="utf-8")
    f.write(linha)
    f.close()




def addCountry():
    """ 
    Implementar a opção 1, solicitar pais e continente  
    e guardar em ficheiro
    """
    cleanConsole()
    print("\n\n\n\n")
    pais = input("\t\tPaís       : ")
    print('\n')

    continente = input("\t\tContinente : ")
    if continente not in listaContinentes:      # Verifica se continente é válido
        print("\n\nO Continente {:s} não existe! Prime <enter> para continuar..." .format(continente))
        input()
        return
    if paisExiste(pais) == True:       # verifica se pais já existe em ficheiro
        print("\n\nO país {:s} já existe no ficheiro! Prime <enter> para continuar..." .format(pais))
        input()
        return
    saveFile(pais, continente)   # acrescenta ao ficheiro paises.txt



def showCountries():
    """
    Show the content of the file paises.txt
    """
   
    cleanConsole()
    header()
    listaPaises = lerFicheiro()

    for linha in listaPaises:
        pais = linha.split(';')[0]   
        continente = linha.split(';')[1]
        capital = linha.split(";")[2]

        if len(pais) < 10: pais= pais.ljust(10)
        if len(continente) < 10: continente = continente.ljust(10)
        print("\t\t", pais, "\t", continente, "\t", capital)
   
    
    input()




def showCountriesByContinent():
    """
    show countries by continent (input by user)
    """
    cleanConsole()
    continenteConsultar = input("\n\n\t\tContinente: ")
    if continenteConsultar not in listaContinentes:
        print("\n\n\t\t O Continente não existe!! favor estudar continentes")
        input()
        return
    header()
    pagina=1
    lin = 1
 
    listaPaises = lerFicheiro()
    #continente = continente
    for linha in listaPaises:
        if continenteConsultar != linha.split(';')[1]:    # se não for o continente pedido, salta prox. iteração
            continue
        pais = linha.split(';')[0]   
        continente = linha.split(';')[1]
        capital = linha.split(";")[2]

        if len(pais) < 10: pais= pais.ljust(10)
        if len(continente) < 10: continente = continente.ljust(10)
        print("\t\t", pais, "\t", continente, "\t", capital)
        lin+=1
    
    input()




def calcCountriesByContinent():
    
    cleanConsole()
    print("\n\n\n")
    print("\t\t Continente \t NºPaíses")
    print("\t\t------------------------------------------")


    listaPaises = lerFicheiro()                    # ler o ficheiro 
    for linha in listaPaises:
        continente = linha.split(';')[1]           # continente
        pos = listaContinentes.index(continente)   # procurar a posição continente na lista
        npaises[pos]+=1                            # somar 1 ao nº de países do continente 
        
    # Imprimir resultados    
    for i, continente in enumerate(listaContinentes):
        if len(continente) < 10: continente = continente.ljust(10)
        print(f"\t\t{continente} \t\t {npaises[i]}") 
    input()


 
# Variáveis globais do programa, que definem o nome da pasta e do ficheiro (path incluida)
pasta = "./files/"
ficheiro = "paises.txt"
ficheiro = pasta+ficheiro
 
# se a pasta files não existe, cria a pasta
if not os.path.exists(pasta):
    os.mkdir(pasta)

opcao = "1"
while opcao != "0":
    cleanConsole()
    print("\n\n\t", "-"*30)
    print("\t\t MENU")
    print("\t", "-"*30)
    print("\t1 - Consulta Países")
    print("\t2 - Consulta por Continente")
    print("\t3 - Consulta nº Países")
    print("\t4 - Inserir Países")

    print("\t0 - Sair")
    opcao = input("\t\t opção: ")
    match opcao:
        case "1": showCountries()
        case "2": showCountriesByContinent()
        case "3": calcCountriesByContinent()
        case "4": addCountry()