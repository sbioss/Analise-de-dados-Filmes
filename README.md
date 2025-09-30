
# Projeto de Análise de Dados de Filmes

Bem-vindo ao meu projeto de **Análise de Dados de Filmes**! Este repositório apresenta uma análise abrangente de um conjunto de dados de filmes, utilizando Python, Pandas e Plotly para descobrir insights acionáveis sobre gêneros de filmes, lucratividade e tendências de popularidade. Desenvolvido para chamar a atenção de recrutadores, este projeto destaca minha capacidade de extrair padrões significativos, visualizar dados de forma eficaz e fornecer recomendações estratégicas para uma plataforma de streaming.

## Visão Geral do Projeto

Este projeto analisa um conjunto de dados de filmes (`movies_dataset.csv`) para explorar tendências na produção, lucratividade e recepção do público por gêneros, países e diretores. A análise fornece insights importantes sobre os gêneros mais produzidos, os mais lucrativos e os diretores de maior desempenho, culminando em recomendações acionáveis para otimizar a estratégia de conteúdo de uma plataforma de streaming.

### Objetivos Principais
- Identificar os gêneros de filmes mais produzidos por país e sua participação de mercado.
- Analisar a lucratividade dos gêneros e o potencial de receita a curto prazo.
- Avaliar os diretores com os filmes mais bem avaliados e suas preferências por gênero.
- Fornecer recomendações baseadas em dados para priorização de conteúdo em uma plataforma de streaming.

## Ferramentas e Tecnologias
- **Python**: Linguagem principal para manipulação e análise de dados.
- **Pandas**: Usado para limpeza, agregação e transformação de dados.
- **Plotly Express**: Utilizado para criar visualizações interativas que comunicam os insights de forma eficaz.
- **Conjunto de Dados**: `movies_dataset.csv`, contendo detalhes de filmes como gênero, país, orçamento, receita de bilheteria, avaliações IMDb e mais.

## Fluxo de Trabalho da Análise de Dados

### 1. Verificação da Qualidade dos Dados
- Verificado que não há valores ausentes ou duplicatas no conjunto de dados, garantindo a integridade para a análise.
- Trecho de código:
  ```python
  df.isnull().any()  # Verifica valores ausentes
  df.duplicated().any()  # Verifica duplicatas
  ```

### 2. Gêneros Mais Produzidos por País
- Agrupados os filmes por gênero e país para identificar o gênero dominante em cada país.
- Descoberto que o gênero **Drama** é o mais produzido em todos os países, representando aproximadamente **25% da produção total** (1 em cada 4 filmes).
- Visualização: Gráfico de dispersão mostrando o número de filmes por país, colorido pela porcentagem do gênero dominante (Drama).
- Insight Principal: A dominância do Drama sugere alta demanda do público, tornando-o uma aposta segura para investimentos em conteúdo.
  ```python
  genero_por_continemte = df.groupby(['Genre', 'Country']).agg({'Title': 'count'}).reset_index().sort_values(by='Title', ascending=False).groupby(by='Country').first()
  genero_por_continemte = genero_por_continemte.rename(columns={'Title': 'QTD de filmes'})
  porcentagem = df.groupby('Country').agg({'Title': 'count'}).reset_index().rename(columns={'Title': 'QTD de filmes total'})
  genero_por_continemte = genero_por_continemte.merge(porcentagem, on='Country')
  genero_por_continemte['Porcentagem'] = (genero_por_continemte['QTD de filmes'] / genero_por_continemte['QTD de filmes total']) * 100
  fig_genero_por_continemte = px.scatter(genero_por_continemte, x='Country', y='QTD de filmes total', color='Porcentagem', title='O filme mais produzido em cada País é Drama, correspondendo a 1/4 da produção!')
  ```

### 3. Gêneros Mais Lucrativos por País
- Calculada a lucratividade subtraindo `BudgetUSD` de `Global_BoxOfficeUSD` para cada gênero e país.
- Descoberto que o **Drama** apresenta consistentemente a maior lucratividade a longo prazo em todos os países, explicando sua dominância na produção.
- Visualização: Gráfico de dispersão do lucro por país, colorido por gênero.
  ```python
  genero_mias_lucrativo_por_pais = df.groupby(['Genre', 'Country'])[['Global_BoxOfficeUSD', 'BudgetUSD']].sum().reset_index()
  genero_mias_lucrativo_por_pais['Lucro'] = genero_mias_lucrativo_por_pais['Global_BoxOfficeUSD'] - genero_mias_lucrativo_por_pais['BudgetUSD']
  fig_genero_mias_lucrativo_por_pais = px.scatter(genero_mias_lucrativo_por_pais, x='Country', y='Lucro', color='Genre', title='Unanimidade no gênero como gênero mais lucrativo a longo prazo')
  ```

### 4. Lucratividade dos Gêneros na Primeira Semana
- Analisados os filmes que obtiveram retornos positivos na primeira semana (`One_Week_SalesUSD` - `BudgetUSD`).
- Descoberto que os gêneros **Documentário** e **Sci-Fi** têm a maior probabilidade (~3,5%) de gerar retornos positivos na primeira semana.
- Visualização: Gráfico de barras mostrando a probabilidade de retornos positivos por gênero.
- Insight: Esses gêneros são ideais para retornos rápidos, adequados para destaque na página inicial de uma plataforma de streaming.
  ```python
  filmes_que_deram_lucro_na_primeira_semana = df.groupby(['Title', 'Genre'])[['BudgetUSD', 'One_Week_SalesUSD']].sum().reset_index()
  filmes_que_deram_lucro_na_primeira_semana['Lucro'] = filmes_que_deram_lucro_na_primeira_semana['One_Week_SalesUSD'] - filmes_que_deram_lucro_na_primeira_semana['BudgetUSD']
  genero = filmes_que_deram_lucro_na_primeira_semana[filmes_que_deram_lucro_na_primeira_semana['Lucro'] > 0].groupby('Genre').agg({'Genre': 'count'}).rename(columns={'Genre': 'qtd'}).reset_index()
  genero = genero.merge(df.groupby('Genre').agg({'Genre': 'count'}).rename(columns={'Genre': 'qtd total'}), on='Genre')
  genero['Probabilidade'] = (genero['qtd'] / genero['qtd total']) * 100
  fig_genero = px.bar(genero, x='Genre', y='Probabilidade', color='qtd', title='Probabilidade de cada gênero ter saldo positivo em 1 semana')
  ```

### 5. Diretores Mais Bem Avaliados por Gênero (Após 2015, IMDb > 9)
- Identificados os diretores com os filmes mais bem avaliados (IMDb > 9) lançados após 2015.
- Visualização: Gráfico de barras mostrando o número de filmes bem avaliados por diretor e gênero.
- Insight: Esses diretores são talentos-chave para produzir conteúdo de alta qualidade, aumentando a retenção de usuários em uma plataforma de streaming.
  ```python
  filmes_com_maior_popularidade_nos_ultimos_anos = df[(df['ReleaseYear'] > 2015) & (df['IMDbRating'] > 9)].groupby(['Director', 'Genre']).agg({'Genre': 'count'}).rename(columns={'Genre': 'QTD'}).sort_values(by='QTD', ascending=False).reset_index().groupby(by='Genre').first().reset_index()
  fig_filmes_com_maior_popularidade_nos_ultimos_anos = px.bar(filmes_com_maior_popularidade_nos_ultimos_anos, x='Director', y='QTD', color='Genre', barmode='group', title='Melhores diretores por gênero')
  ```

### 6. Análise de Lucratividade dos Diretores
- Analisada a lucratividade dos diretores por gênero, focando em aqueles com retornos positivos.
- Descoberto que apenas **3 de 150 diretores** obtiveram seus maiores lucros no gênero Comédia.
- Visualização: Gráfico de barras mostrando a contagem de diretores por gênero mais lucrativo, colorido pela média de lucro.
  ```python
  diretores_com_maiores_retorno_lucrativo = df.groupby(['Director', 'Genre'])[['Global_BoxOfficeUSD', 'BudgetUSD']].sum().reset_index().sort_values(by='Global_BoxOfficeUSD', ascending=False).groupby(by='Director').first()
  diretores_com_maiores_retorno_lucrativo['Lucro'] = diretores_com_maiores_retorno_lucrativo['Global_BoxOfficeUSD'] - diretores_com_maiores_retorno_lucrativo['BudgetUSD']
  proporção_de_genero_mais_lucrativo_por_diretor = diretores_com_maiores_retorno_lucrativo[diretores_com_maiores_retorno_lucrativo['Lucro'] > 0].groupby('Genre').agg({'Genre': 'count'}).rename(columns={'Genre': 'qtd'})
  proporção_de_genero_mais_lucrativo_por_diretor['Media de lucro'] = diretores_com_maiores_retorno_lucrativo.groupby('Genre')['Lucro'].mean()
  fig_proporção_de_genero_mais_lucrativo_por_diretor = px.bar(proporção_de_genero_mais_lucrativo_por_diretor.reset_index(), x='Genre', y='qtd', color='Media de lucro', title='Dos 150 diretores, apenas 3 tiveram como maior lucro a comédia')
  ```

## Recomendações Estratégicas para uma Plataforma de Streaming
Com base na análise, aqui estão minhas recomendações para otimizar a estratégia de conteúdo e o engajamento do usuário:
1. **Priorizar Conteúdo de Drama**: Dado que o Drama representa ~25% da produção global e é altamente lucrativo, mantenha uma forte presença de filmes de Drama, idealmente 1 em cada 4 títulos no catálogo.
2. **Destacar Documentários e Sci-Fi para Retornos Rápidos**: Promova lançamentos de Documentários e Sci-Fi na página inicial por 1-2 semanas, pois eles têm uma probabilidade de ~3,5% de retornos positivos na primeira semana.
3. **Destacar Diretores de Destaque**: Exiba filmes dos diretores identificados na análise de filmes bem avaliados (IMDb > 9, após 2015) para aumentar a satisfação e retenção dos usuários.
4. **Diversificar Investimentos em Comédia**: Dado o baixo número de diretores com altos lucros em Comédia, explore cuidadosamente conteúdos de Comédia com diretores comprovados para diversificar o portfólio.

## Por que Este Projeto se Destaca
Este projeto demonstra minha capacidade de:
- **Limpar e Preparar Dados**: Garanti a qualidade dos dados verificando valores ausentes e duplicatas.
- **Realizar Análises Avançadas**: Usei agrupamento, agregação e mesclagem para extrair insights de conjuntos de dados complexos.
- **Visualizar Dados de Forma Eficaz**: Criei visualizações interativas com Plotly para comunicar descobertas de maneira clara.
- **Fornecer Insights Acionáveis**: Traduzi dados em recomendações estratégicas personalizadas para uma plataforma de streaming.
- **Escrever Código Eficiente**: Estruturei um código Python limpo e comentado para reprodutibilidade e escalabilidade.

## Como Executar o Projeto
1. Clone este repositório: `git clone <url-do-repositório>`
2. Instale as dependências: `pip install pandas plotly`
3. Certifique-se de que o conjunto de dados (`movies_dataset.csv`) está no diretório do projeto.
4. Execute o script de análise: `python analysis.py`
5. Visualize as visualizações interativas geradas pelo Plotly.

## Melhorias Futuras
- Incorporar conjuntos de dados adicionais (por exemplo, dados de visualização em plataformas de streaming) para refinar as recomendações.
- Explorar modelos de aprendizado de máquina para prever o sucesso de filmes com base em gênero, diretor e orçamento.
- Melhorar as visualizações com recursos interativos adicionais para apresentações a stakeholders.

## Contato
Sou apaixonado por usar dados para impulsionar decisões de negócios e adoraria trazer minhas habilidades analíticas para sua equipe. Conecte-se comigo no [LinkedIn](https://www.linkedin.com/in/leonardo-santos-724979275/), envie um e-mail para [leionsantos95@gmail.com]
ou envie uma mensagem no telefone [2799575-9246].


## Base de dados
[Kaggle](https://www.kaggle.com/datasets/mjshubham21/movie-dataset-for-analytics-and-visualization)

---

Obrigado por explorar meu projeto! Estou animado para discutir como minhas habilidades em análise de dados podem contribuir para o sucesso da sua organização.

---