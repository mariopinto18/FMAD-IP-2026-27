import csv
import matplotlib.pyplot as plt

filePath = './files/'
fileName = filePath+ "carros_usados.csv"


listaDeMarcas= []       #lista de marcas existentes no CSV
listaCarrosMarca = []   # lista com preços dos carros de cada marca

with open(fileName, newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    listaCarros = list(reader)  # lê todo o ficheiro para uma lista de dicionários
    
for carObj in listaCarros:                        # Iterar linhas do ficheiro CSV
        marca = carObj["Make"].lower()
        preco = float(carObj["price"])
        if marca == "": continue                
        if marca not in listaDeMarcas:              # Se não existe na lista de marcas:
            listaDeMarcas.append(marca)                  # adiciona à lista de marcas
            listaCarrosMarca.append([preco])              # adiciona lista com preços para a marca
        else:                                       # Se já existe na lista de marcas:
            pos = listaDeMarcas.index(marca)            # procura a posição da marca na lista
            listaCarrosMarca[pos].append(preco)         # acrescenta preço a essa lista


precoMedioMarca= [] # lista com preço médio de cada marca
for i, linha in enumerate(listaCarrosMarca):
    print(f"Marca: {listaDeMarcas[i]}")
    print(f"  Mínimo: {min(linha)}")
    print(f"  Máximo: {max(linha)}")
    print(f"  Médio : {sum(linha)/len(linha):.2f}")
    
    precoMedioMarca.append(sum(linha)/len(linha))
    
  

# gráfico
xpoints = (listaDeMarcas)   # MARCAS
ypoints = (precoMedioMarca) # PRECO MEDIA DE CADA MARCA

plt.plot(xpoints, ypoints, 
         marker = "D",
         ms = 10,
         mfc =  'red',
         linestyle = 'dotted')

font1 = {'family':'serif','color':'blue','size':20}
plt.title("Amostra do Mercado Usados", fontdict= font1, loc = "center")   # loc = left, center, right
plt.xlabel("Marcas Carros Usados")
plt.ylabel("Preço Médio de Venda")
plt.ylim(5000, 25000)
plt.show()



