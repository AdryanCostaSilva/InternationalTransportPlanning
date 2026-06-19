# Trabalho de Grafos
# Algoritmo Floyd-Warshall
# Integrantes: Adryan Costa, Hassan Ali, Hussein Ali, Murilo Zimerman, Victor Augusto
# Disciplina: Resolução de Problemas com Grafos

import networkx as nx
import matplotlib.pyplot as plt

INF = 10**9

def floyd_warshall(grafo):
   
   dist = []
   pred = []

   for i in range(0, len(grafo)):
      dist.append([])
      for j in range(0, len(grafo[i])):
         if j == i:
            dist[i].append(0)
         elif grafo[i][j] != 0:
            dist[i].append(grafo[i][j])
         else:
            dist[i].append(INF)

   for i in range(0, len(grafo)):
      pred.append([])
      for j in range(0, len(grafo[i])):
         if j == i:
            pred[i].append(i)
         elif grafo[i][j] != 0:
            pred[i].append(i)
         else:
            pred[i].append(-1)

   for k in range(0, len(dist)):
      for i in range(0, len(dist[k])):
         for j in range(0, len(dist[i])):
            if dist[i][k] + dist[k][j] < dist[i][j]:
               dist[i][j] = dist[i][k] + dist[k][j]
               pred[i][j] = pred[k][j]
   
   return dist, pred

def imprimir_matriz(matriz, desig, tit):
    print(tit)
    n = len(matriz)
    col_w = 10  # largura da coluna

    # cabeçalho
    print(" " * 16, end="")
    for nome in desig:
        print(f"{nome[:8]:>{col_w}}", end="")
    print()

    for i in range(n):
        print(f"{desig[i]:<16}", end="")
        for j in range(n):
            if matriz[i][j] == INF:
                print(f"{'INF':>{col_w}}", end="")
            else:
                print(f"{matriz[i][j]:>{col_w}}", end="")
        print()

def reconstruir_caminho(i, j, pred):
   caminho = []
   if pred[i][j] == -1:
      return caminho
   while i != j:
      caminho.append(j)
      j = pred[i][j]
   caminho.append(i)
   caminho.reverse()
   return caminho

def imprimir_rotas(pred, dist, desig, tit):
   n = len(pred)
   print(tit)
   for i in range(n):
      for j in range(n):
         if i != j and pred[i][j] != -1:
            caminho = reconstruir_caminho(i, j, pred)
            rota = ' -> '.join([desig[v] for v in caminho])
            comprimento = dist[i][j]
            print(f"De {desig[i]} para {desig[j]}: {rota} ({comprimento})")
  
def imprimir_pares_sem_conexao(dist, desig):
   print("\nPares SEM conexão possível:")
   n = len(dist)
   encontrou = False
   for i in range(n):
      for j in range(n):
         if i != j and dist[i][j] == INF:
               print(f"  {desig[i]} ↔ {desig[j]}")
               encontrou = True
   if not encontrou:
      print("  Todos os pares possuem conexão.")   

def plot_digrafo(grafo, desig, tit):

   G = nx.DiGraph()
   edge_labels = {}

   for i in range(len(grafo)):
    G.add_node(i)

   for i in range(len(grafo)):
      for j in range(len(grafo[i])):
         if grafo[i][j] > 0:
            G.add_edge(i, j, weight=grafo[i][j])
            if grafo[j][i] > 0 and (j, i) not in edge_labels:
               edge_labels[(i, j)] = grafo[i][j]
            elif grafo[j][i] == 0:
               edge_labels[(i, j)] = grafo[i][j]
   pos = nx.circular_layout(G)

   fig, ax = plt.subplots(figsize=(6, 5))

   nx.draw(
      G, pos, ax=ax, with_labels=True,
      labels={i: desig[i] for i in range(len(desig))},
      node_color='lightblue', node_size=500,
      font_size=10, font_color='black',
      edge_color='black', linewidths=1,
      edgecolors='black', arrows=True, arrowsize=20
   )

   nx.draw_networkx_edge_labels(
      G, pos, ax=ax, edge_labels=edge_labels,
      font_color='black', rotate=False, label_pos=0.3
   )

   ax.set_position([0.0, 0.0, 1.0, 0.9])

   plt.suptitle(tit, fontsize=12, y=0.95)

   plt.show()

cidades = [
   'Brasília', 'Beirute', 'Washington D.C.', 'Paris', 'Nova Delhi', 
   'Pequim', 'Tóquio', 'Caracas', 'Ottawa', 'Cairo', 
   'Pretória', 'Berlim', 'Bangcoc', 'Yaoundé', 'Buenos Aires']

# Desconectar Beirute de Nova Delhi isola toda a ásia do resto do mundo, desse modo nenhum pais da asia consegue acessar paises fora da asia e vice-versa
MA = [
    # Bras Beir Wash Pari NDel Peq Toq Cara Otta Cair Pret Berl Bang Yaou BsAs
    [0, 0, 6793, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6893, 2338], # Brasília
    [0, 0, 0, 0, 3981, 0, 0, 0, 0, 585, 0, 0, 0, 0, 0], # Beirute
    [6793, 0, 0, 6165, 0, 0, 0, 0, 732, 0, 0, 0, 0, 0, 0], # Washington
    [0, 0, 6165, 0, 0, 0, 0, 0, 0, 3209, 0, 878, 0, 0, 0], # Paris
    [0, 3981, 0, 0, 0, 3779, 0, 0, 0, 0, 0, 0, 2918, 0, 0], # Nova Delhi
    [0, 0, 0, 0, 3779, 0, 2094, 0, 0, 0, 0, 0, 0, 0, 0], # Pequim
    [0, 0, 0, 0, 0, 2094, 0, 0, 0, 0, 0, 0, 0, 0, 0], # Tóquio
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5092], # Caracas
    [0, 0, 732, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], # Ottawa
    [0, 585, 0, 3209, 0, 0, 0, 0, 0, 0, 6214, 0, 0, 3575, 0], # Cairo
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 6214, 0, 0, 0, 3752, 8126], # Pretória
    [0, 0, 0, 878, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], # Berlim
    [0, 0, 0, 0, 2918, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], # Bangcoc
    [6893, 0, 0, 0, 0, 0, 0, 0, 0, 3575, 3752, 0, 0, 0, 0], # Yaoundé
    [2338, 0, 0, 0, 0, 0, 0, 5092, 0, 0, 8126, 0, 0, 0, 0] # Buenos Aires
]

menores_caminhos, predecessores = floyd_warshall(MA)

imprimir_matriz(menores_caminhos, cidades,
                "Matriz de caminhos mínimos entre cada par de vértices:")

imprimir_rotas(predecessores, menores_caminhos, cidades, 
               "\nRotas dos menores caminhos entre cada par de vértices:")

imprimir_pares_sem_conexao(menores_caminhos, cidades)

plot_digrafo(MA, cidades, 'Grafo dos Caminhos')
