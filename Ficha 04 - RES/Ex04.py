
# Tuplo com descrição dos meses
meses = ("Janeiro  ", "Fevereiro", "Março    ", "Abril    ", "Maio     ", "Junho    ", "Julho    ", "Agosto   ", "Setembro ", "Outubro  ", "Novembro ", "Dezembro ")



def maiorFaturacao(lFaturacao):
    """ 
    Return: mês de maior faturação
    """
    maior = max(lFaturacao)         # maior valor
    pos= lFaturacao.index(maior)    # posição do maior valor na lista
    return(meses[pos])              
    
    
def menorFaturacao(lFaturacao):
    """ 
    Return: mês de menor faturação
    """
    menor = min(lFaturacao)         # menor valor
    pos= lFaturacao.index(menor)    # posição do menor valor na lista
    return(meses[pos])  


def mediaFaturacao(lFaturacao):
    """
    Return: média faturação
    """
    media = sum(lFaturacao) / len(lFaturacao)
    return media



# Ler a faturação ao longo dos 12 meses
lFaturacao = []
i=0
while i <12:
    try:
        faturacao = int(input("Indique a faturação do mês de {:s}:" .format(meses[i]) ))
        lFaturacao.append(faturacao)
        i+=1
        if faturacao <0:
             raise ValueError
    except:
        print("Valor inválido, tente novamente!")

# Invocar métodos para calcular mês de maior e menor faturação. Média de faturação
print("\nMês de maior faturação é ", maiorFaturacao(lFaturacao))
print("\nMês de menor faturação é ", menorFaturacao(lFaturacao))
print("\nMédia de faturação é  {:.2f}" .format(mediaFaturacao(lFaturacao)) )
