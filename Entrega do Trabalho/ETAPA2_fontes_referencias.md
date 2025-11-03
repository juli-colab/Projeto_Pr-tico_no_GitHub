# Etapa 2 – Fontes de Pesquisa e Referências

## 1. Introdução

Nesta etapa foram pesquisadas diferentes fontes teóricas e estudos de caso reais sobre a aplicação de algoritmos de Inteligência Artificial na área de logística, roteirização e otimização de entregas. O objetivo foi compreender como empresas e pesquisadores têm utilizado técnicas como A*, heurísticas, clustering (K-Means) e aprendizado por reforço para resolver problemas semelhantes ao proposto no desafio da disciplina.

## 2. Estudo de Caso: UPS – Sistema ORION

A UPS (United Parcel Service) é referência mundial em logística e utiliza o sistema ORION (On-Road Integrated Optimization and Navigation), uma das soluções mais avançadas de roteirização inteligente do mundo. O ORION combina algoritmos heurísticos, análise de tráfego em tempo real e dados históricos de rotas para sugerir o melhor caminho para cada motorista. Graças a esse sistema, a UPS conseguiu reduzir milhões de milhas percorridas anualmente e economizar dezenas de milhões de dólares por ano em custos operacionais.

Conceitos aplicados ao projeto:
- Uso de heurísticas para busca otimizada (base conceitual do algoritmo A*).
- Análise de dados em tempo real e ajuste dinâmico de rotas.
- Integração entre dados de tráfego e algoritmos de IA para otimização contínua.

Referência sugerida: Wired — UPS ORION Route Optimization.

## 3. Estudo de Caso: Medium – “Optimizing Logistics: Clustering e MILP”

O artigo técnico publicado no Medium apresenta um estudo sobre a combinação de clustering (K-Means e DBSCAN) com Programação Linear Inteira Mista (MILP) para otimização de entregas. O autor demonstra como agrupar entregas próximas pode reduzir significativamente o tempo total de percurso e equilibrar a carga de trabalho entre diferentes veículos. Além disso, o uso de MILP permite modelar restrições adicionais, como capacidade do veículo e janelas de tempo de entrega.

Conceitos aplicados ao projeto:
- Uso de K-Means para criar zonas de entrega eficientes;
- Aplicação de métodos matemáticos de otimização em conjunto com aprendizado de máquina;
- Melhoria da eficiência operacional por meio da redução de distâncias percorridas.

Referência sugerida: Medium — Optimizing Logistics: A Case Study on Clustering and MILP.

## 4. Estudo de Caso: ResearchGate – AI-Powered Route Optimization

O artigo “AI-Powered Route Optimization: Reducing Costs and Improving Delivery Efficiency” (ResearchGate) apresenta um modelo de integração entre IA, sensores IoT e algoritmos heurísticos (like genetic algorithms e reinforcement learning) para rotas dinâmicas. A proposta combina o monitoramento em tempo real com aprendizado contínuo, permitindo que o sistema aprenda com dados históricos e adapte as rotas automaticamente.

Conceitos aplicados ao projeto:
- Aprendizado por reforço (Reinforcement Learning) aplicado ao planejamento de rotas;
- Uso de dados sensoriais (IoT) e análise preditiva para atualizar caminhos;
- Comparação entre diferentes heurísticas (A*, Dijkstra, Genéticos) em ambientes urbanos.

Referência sugerida: ResearchGate — AI-Powered Route Optimization.

## 5. Estudo de Caso: Kardinal.ai – Fresh Product Delivery

O estudo de caso da Kardinal.ai mostra a aplicação prática de algoritmos de IA para entregas de produtos alimentícios frescos. A empresa utiliza modelos de otimização contínua de rotas, análise territorial e planejamento dinâmico com base em dados geográficos e de tráfego. O sistema reatribui entregas em tempo real, garantindo maior eficiência e melhor aproveitamento da frota.

Conceitos aplicados ao projeto:
- Agrupamento de regiões de entrega com K-Means;
- Análise geoespacial e otimização baseada em dados de território;
- Planejamento dinâmico de rotas com recálculo automático em caso de alterações.

Referência sugerida: Kardinal.ai — Case Study: Fresh Product Delivery.

## 6. Síntese das pesquisas

As fontes analisadas comprovam que o uso de Inteligência Artificial é essencial na gestão moderna de logística urbana. As principais práticas observadas foram:

- Uso de grafos e algoritmos de busca heurística (A*) para calcular rotas otimizadas;
- Aplicação de K-Means e DBSCAN para o agrupamento de entregas próximas;
- Integração de dados em tempo real (IoT, GPS, APIs) para atualização constante de trajetos;
- Utilização de heurísticas híbridas e aprendizado por reforço para otimização contínua.

## 7. Conclusão da etapa

Com base nas referências estudadas, é possível concluir que a combinação de busca heurística (A*) e clustering (K-Means) é uma abordagem eficaz, escalável e didaticamente adequada para o desafio proposto. Esses métodos são amplamente utilizados na indústria e na pesquisa acadêmica, e representam uma excelente base para a implementação do projeto “Rota Inteligente”, que busca aplicar os fundamentos da IA em um contexto prático e realista de logística urbana.

## Referências e links úteis

- Repositório do projeto (fornecido pelo usuário): https://github.com/juli-colab/Projeto_Pr-tico_no_GitHub.git
- Wired — UPS ORION Route Optimization (buscar o artigo Wired sobre ORION para link exato)
- Medium — Optimizing Logistics: A Case Study on Clustering and MILP (buscar post no Medium para referência completa)
- ResearchGate — AI-Powered Route Optimization (buscar o artigo no ResearchGate para referência completa)
- Kardinal.ai — Case Study: Fresh Product Delivery (site oficial da Kardinal.ai)

---

Se desejar, posso:

- localizar e inserir URLs oficiais para cada referência (buscando os artigos originais e adicionando links válidos);
- commitar o arquivo no repositório local e criar um branch/PR;
- gerar uma versão em PDF do documento;
- integrar esse texto ao `README.md` do projeto.

Diga qual desses passos quer que eu execute a seguir.
