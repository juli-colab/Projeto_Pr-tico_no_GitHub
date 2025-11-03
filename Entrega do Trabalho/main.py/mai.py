# main.py
# Implementação do Rota Inteligente: K-Means para Agrupamento e A* para Otimização de Rotas

import pandas as pd
from sklearn.cluster import KMeans
import networkx as nx 
import matplotlib.pyplot as plt
import numpy as np

# --- 1. CARREGAMENTO E PRÉ-PROCESSAMENTO DE DADOS ---
print("Iniciando carregamento de dados...")

try:
    # Carrega os dados dos pontos de entrega (latitude/longitude)
    df_pontos = pd.read_csv("pontos.csv")
    # Carrega os dados do mapa (grafo: origem, destino, peso)
    df_mapa = pd.read_csv("mapa.csv")
    print("Dados de pontos e mapa carregados com sucesso.")
except FileNotFoundError:
    print("ERRO: Certifique-se de que os arquivos 'pontos.csv' e 'mapa.csv' estão na pasta do projeto.")
    exit()

# --- 2. FASE DE AGRUPAMENTO (K-MEANS) - Decisão da Etapa 2 ---

def aplicar_kmeans(df, num_clusters):
    """Aplica o algoritmo K-Means para agrupar as entregas."""
    print(f"\nAplicando K-Means com K={num_clusters}...")
    
    # Prepara os dados para o clustering (apenas coordenadas)
    X = df[['latitude', 'longitude']].values
    
    # Inicializa e treina o modelo K-Means
    kmeans = KMeans(n_clusters=num_clusters, random_state=42, n_init='auto')
    df['cluster'] = kmeans.fit_predict(X)
    
    # Armazena os centroides para visualização
    df_centroides = pd.DataFrame(kmeans.cluster_centers_, columns=['latitude', 'longitude'])
    df_centroides['cluster'] = df_centroides.index
    
    return df, df_centroides

# Definir K (número de clusters) - Exemplo: 3 entregadores
NUM_ENTREGADORES = 3
df_pontos_agrupados, df_centroides = aplicar_kmeans(df_pontos.copy(), NUM_ENTREGADORES)

# --- 3. FASE DE OTIMIZAÇÃO DE ROTAS (ALGORITMO A*) - Decisão da Etapa 2 ---

def construir_grafo(df_mapa, df_pontos):
    """Constrói o grafo NetworkX a partir dos dados do mapa."""
    print("\nConstruindo Grafo para otimização A*...")
    G = nx.DiGraph() # Grafo Direcionado, se o sentido das ruas importar

    # Adiciona as Arestas com os Pesos (distância_km)
    for index, row in df_mapa.iterrows():
        G.add_edge(row['origem'], row['destino'], weight=row['distancia_km'])

    # Adiciona as Coordenadas (posição) aos Nós (necessário para a heurística do A*)
    for index, row in df_pontos.iterrows():
        G.nodes[row['entrega_id']]['pos'] = (row['longitude'], row['latitude'])
        
    return G

G = construir_grafo(df_mapa, df_pontos_agrupados)

# Função de Heurística para o Algoritmo A* (Distância Euclidiana)
def heuristica_dist_euclidiana(node_a, node_b):
    """Calcula a distância euclidiana (em linha reta) entre dois nós."""
    pos_a = G.nodes[node_a]['pos']
    pos_b = G.nodes[node_b]['pos']
    # A distância é calculada entre a longitude (x) e a latitude (y)
    return np.sqrt((pos_a[0] - pos_b[0])**2 + (pos_a[1] - pos_b[1])**2)

# Exemplo de Aplicação do A* em um Cluster
# Vamos encontrar o caminho entre o primeiro e o último ponto do Cluster 0
cluster_0_ids = df_pontos_agrupados[df_pontos_agrupados['cluster'] == 0]['entrega_id'].tolist()

if len(cluster_0_ids) >= 2:
    start_node = cluster_0_ids[0]  # Ponto de partida
    end_node = cluster_0_ids[-1]   # Ponto de chegada (para este teste)
    
    try:
        rota_cluster_0 = nx.astar_path(
            G, 
            source=start_node, 
            target=end_node, 
            heuristic=heuristica_dist_euclidiana,
            weight='weight' 
        )
        print(f"\nRota Otimizada com A* no Cluster 0 (de {start_node} para {end_node}):")
        print(rota_cluster_0)
        
    except nx.NetworkXNoPath:
        print(f"\nNão foi encontrado um caminho com A* entre {start_node} e {end_node}. Verifique o mapa.csv.")
else:
    print("\nCluster 0 tem menos de 2 pontos. Não é possível testar a rota A*.")


# --- 4. VISUALIZAÇÃO DOS RESULTADOS (Para validar K-Means e A*) ---

plt.figure(figsize=(10, 8))
cores = plt.cm.get_cmap('viridis', NUM_ENTREGADORES)

# Plota os Pontos Agrupados (Clusters)
for i in range(NUM_ENTREGADORES):
    cluster_data = df_pontos_agrupados[df_pontos_agrupados['cluster'] == i]
    plt.scatter(cluster_data['longitude'], cluster_data['latitude'], 
                color=cores(i), label=f'Cluster {i} ({len(cluster_data)} pts)', alpha=0.7)

# Plota os Centroides do K-Means (Centros de Atendimento)
plt.scatter(df_centroides['longitude'], df_centroides['latitude'], 
            marker='X', s=300, color='red', edgecolor='black', linewidth=2, label='Centroides K-Means')

# Plota o Exemplo da Rota Otimizada (A*)
if 'rota_cluster_0' in locals() and len(rota_cluster_0) > 1:
    coords_rota = [G.nodes[node]['pos'] for node in rota_cluster_0]
    x_coords = [c[0] for c in coords_rota]
    y_coords = [c[1] for c in coords_rota]
    plt.plot(x_coords, y_coords, color='blue', linestyle='-', linewidth=3, label=f'Rota A* Otimizada ({start_node} - {end_node})', marker='o', markersize=8)

plt.title('Etapa 3: Agrupamento K-Means e Exemplo de Rota Otimizada (A*)')
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.legend()
plt.grid(True)
plt.show()