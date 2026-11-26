import math

diaSemana = ["Domingo", "Segunda", "Terça  ", "Quarta ", "Quinta ", "Sexta  ", "Sábado "]


def lista_visiantes(visitantes):
    
    visitantes_ord = visitantes.copy()        # cria copia da lista
    visitantes_ord.sort(reverse=True)         # ordena a lista
    for i in range(7):
        pos = visitantes.index(visitantes_ord[i])        # obtem posicao na lista original
        print(diaSemana[pos],"\t", visitantes_ord[i])    # para saber qual o mês que lhe corresponde
        visitantes[pos] = -1
    print("Nº médio de visitantes: {:.2f}" .format(sum(visitantes_ord) / len(visitantes_ord)))

  
# 
def proximo_media(visitantes):
    """
    Devolve o dia mais proximo do valor médio de visitas  
    Args: lista visitantes
    return: dia semana
    """
    media = sum(visitantes) / len(visitantes)
    diferenca = math.inf
    for i in range(0,7):
        if abs(visitantes[i] - media) < diferenca:
            diferenca = abs(visitantes[i] - media) 
            diaProximoMedia = diaSemana[i]
    return diaProximoMedia
        
    


visitantes=[]   # lista dos visitantes da exposição
i=0
while i <7:
    try:         
        num = int(input("Nº visitantes na/no {0} \t: " .format(diaSemana[i])))
        visitantes.append(num)
        i+=1
    except:
        print("Valor inválido, tente novamente!")

dia = proximo_media(visitantes)
lista_visiantes(visitantes)
print("Dia mais próximo do valor médio:", dia)



