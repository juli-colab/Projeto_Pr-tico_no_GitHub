# 🚚 Rota Inteligente: Otimização de Entregas com Algoritmos de IA

**Autor / Desenvolvedor:** Juliano de Oliveira da Silva  
**Função:** Desenvolvedor e Testador  

---

## 🧩 Sobre o Projeto

Este projeto foi desenvolvido para a disciplina **Artificial Intelligence Fundamentals** e tem como objetivo aplicar **técnicas de Inteligência Artificial** para **otimizar rotas de entrega** de uma empresa fictícia chamada **Sabor Express**, que atua no setor de delivery de alimentos.

A solução implementa dois pilares principais da IA aplicada à logística:

- **Algoritmo A\*** → encontra o caminho mais curto entre pontos de entrega.  
- **K-Means Clustering** → agrupa entregas próximas em zonas otimizadas.

O sistema representa a cidade como um **grafo**, onde os vértices são locais e as arestas representam ruas com pesos definidos (distância/tempo).

---

## 🧠 Objetivos

- Reduzir tempo e custo de entrega.  
- Melhorar o aproveitamento dos entregadores.  
- Demonstrar a aplicação prática de IA na otimização de rotas.  
- Implementar e documentar a solução em Python.

---

## 📂 Estrutura do Projeto

/data
├─ map.csv → Conexões (origem, destino, peso)
├─ points.csv → Pontos de entrega (id, x, y)
/src
├─ a_star.py → Algoritmo A*
├─ kmeans.py → Algoritmo K-Means
├─ main.py → Script principal
/outputs
└─ (gráficos e rotas geradas)
/ETAPA3.md → Relatório detalhado da implementação
/ETAPA3.pdf → Versão em PDF do relatório
/README.md → Este arquivo
/requirements.txt → Dependências mínimas

yaml
Copiar código

---

## ⚙️ Tecnologias Utilizadas

- **Python 3.x**  
- **Bibliotecas:**  
  - `math`, `csv`, `heapq`, `random` (padrão do Python)  
  - `reportlab` (para PDF, opcional)  
  - `matplotlib` (para visualização, opcional)

---

## ▶️ Como Executar o Projeto

### 1. Clonar o repositório
```bash
git clone https://github.com/juli-colab/Projeto_Pr-tico_no_GitHub.git
cd Projeto_Pr-tico_no_GitHub
2. (Opcional) Criar ambiente virtual e instalar dependências
bash
Copiar código
pip install -r requirements.txt
3. Executar o script principal
bash
Copiar código
python src/main.py
4. Saída esperada
O programa imprime:

Clusters formados (agrupamentos K-Means)

Caminho A* entre dois pontos

Custo total da rota

Gráfico salvo em /outputs/route.png (se habilitado)

📊 Resultados Esperados
Redução de 20% a 30% no tempo médio de entrega.

Agrupamento eficiente de regiões próximas.

Visualização clara de rotas e clusters.

🚧 Limitações e Possíveis Melhorias
O modelo atual não considera tráfego em tempo real.

O K-Means pode gerar clusters imprecisos se os pontos não forem bem distribuídos.

Futuras versões podem integrar IoT, APIs de trânsito e aprendizado por reforço.

🔍 Referências Principais
UPS ORION – Wired.com

Optimizing Logistics: Clustering e MILP – Medium

AI-Powered Route Optimization – ResearchGate

Fresh Product Delivery – Kardinal.ai

🧾 Créditos
Projeto desenvolvido por:
Juliano de Oliveira da Silva
💻 Desenvolvedor e Testador

📅 Entrega: Novembro / 2025
📚 Disciplina: Artificial Intelligence Fundamentals

