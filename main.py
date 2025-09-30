import pandas as pd
import plotly.express as px
#O arquivo csv esta salvo na minha maquina local, porem caso for rodar em outro lugar, alterar o caminho do arquivo
df = pd.read_csv('C:\\Users\\Leonardo\\Desktop\\segundo projeto git\\movies_dataset.csv')
#vai me informa se tem alguma informação faltando em alguma coluna, como esta tudo certo nao irei alterar nada
#df.isnull().any()
#O duplicated vai me informar se a linhas duplicadas ou não, como não á, não farei nem uma tratativa
#df.duplicated().any()
df.head()

genero_por_continemte = df.groupby(['Genre','Country']).agg({'Title':'count'}).reset_index().sort_values(by ='Title', ascending= False).groupby(by = 'Country').first()
genero_por_continemte = genero_por_continemte.rename(columns={'Title':'QTD de filmes'})
porcentagem = df.groupby('Country').agg({'Title':'count'}).reset_index()
porcentagem = porcentagem.rename(columns = {'Title':'QTD de filmes total'})
genero_por_continemte = genero_por_continemte.merge(porcentagem, on='Country')
genero_por_continemte['Porcentagem']= genero_por_continemte['QTD de filmes'] / genero_por_continemte['QTD de filmes total']
genero_por_continemte['Porcentagem'] = genero_por_continemte['Porcentagem']*100
fig_genero_por_continemte = px.scatter(genero_por_continemte, x = 'Country', y = 'QTD de filmes total', color = 'Porcentagem', title = 'O filme mais produzido em cada Pais é Drama, correspondendo a 1/4 da produção!')


#insght -> os filmes mais produzidos por todos os paises é drama, representado aproximadamente 25% em todos os paises, 1 a cada 4 filmes lançados tende a ser drama.

genero_mias_lucrativo_por_pais = df.groupby(['Genre','Country'])[['Global_BoxOfficeUSD','BudgetUSD']].sum().reset_index()
genero_mias_lucrativo_por_pais['Lucro'] =  genero_mias_lucrativo_por_pais['Global_BoxOfficeUSD'] - genero_mias_lucrativo_por_pais['BudgetUSD']
genero_mias_lucrativo_por_pais = genero_mias_lucrativo_por_pais.sort_values(by = 'Lucro',ascending = False).groupby(by = 'Country').first().reset_index()
fig_genero_mias_lucrativo_por_pais = px.scatter(genero_mias_lucrativo_por_pais, x='Country',y='Lucro', color = 'Genre', title = 'Unanimidade no genero como genero mais lucrativo a logo prazo')
#insght -> Agora podemos ver o motivo de ver poruqe o genero drama é o mais produzido entre todos os paises, pos ele é o com maior retorno em cada pais


generos_melhores_avaliados = df.groupby('Genre')['IMDbRating'].mean().reset_index()
#insght -> a media geral e a mesma para todos aproximadamente.


diretores_melhores_avaliados_pelo_IMD = df.groupby(['Director','Genre'])['IMDbRating'].mean().reset_index().sort_values(by = 'IMDbRating',ascending=False)
#insght ->Podemos ver que a media do IMD por diretor tambem não muda muito, estanto todos bem perto um do outro


diretores_com_maiores_retorno_lucrativo = df.groupby(['Director','Genre'])[['Global_BoxOfficeUSD','BudgetUSD']].sum().reset_index().sort_values(by = 'Global_BoxOfficeUSD',ascending=False).groupby(by = 'Director').first()
diretores_com_maiores_retorno_lucrativo['Lucro'] = diretores_com_maiores_retorno_lucrativo['Global_BoxOfficeUSD'] - diretores_com_maiores_retorno_lucrativo['BudgetUSD']
diretores_com_maiores_retorno_lucrativo = diretores_com_maiores_retorno_lucrativo[diretores_com_maiores_retorno_lucrativo['Lucro']> 0 ]
proporção_de_genero_mais_lucrativo_por_diretor = diretores_com_maiores_retorno_lucrativo.groupby('Genre').agg({'Genre':'count'})
proporção_de_genero_mais_lucrativo_por_diretor.rename(columns={'Genre':'qtd'}, inplace = True)
proporção_de_genero_mais_lucrativo_por_diretor['Media de lucro'] = diretores_com_maiores_retorno_lucrativo.groupby('Genre')['Lucro'].mean()
proporção_de_genero_mais_lucrativo_por_diretor =proporção_de_genero_mais_lucrativo_por_diretor.reset_index()
fig_proporção_de_genero_mais_lucrativo_por_diretor = px.bar(proporção_de_genero_mais_lucrativo_por_diretor, x = 'Genre', y = 'qtd', color = 'Media de lucro', title = 'Dos 150 diretores, apenas 3 tiveram como maior lucro a comedia')
#insght -> apenas 3 diretores teve como maior lucro o genero comedia, dentre 150 diretores


filmes_que_deram_lucro_na_primeira_semana = df.groupby(['Title','Genre'])[['BudgetUSD','One_Week_SalesUSD']].sum().reset_index()
filmes_que_deram_lucro_na_primeira_semana['Lucro'] = filmes_que_deram_lucro_na_primeira_semana['One_Week_SalesUSD'] - filmes_que_deram_lucro_na_primeira_semana['BudgetUSD']
filmes_que_deram_lucro_na_primeira_semana = filmes_que_deram_lucro_na_primeira_semana[filmes_que_deram_lucro_na_primeira_semana['Lucro']>0]
genero = filmes_que_deram_lucro_na_primeira_semana.groupby('Genre').agg({'Genre':'count'})
genero.rename(columns={'Genre':'qtd'},inplace=True)
genero = genero.reset_index().sort_values(by='qtd',ascending = False)
quantidade_por_genero = df.groupby('Genre').agg({'Genre':'count'})
quantidade_por_genero.rename(columns={'Genre':'qtd total'},inplace= True)
genero = genero.merge(quantidade_por_genero, on = 'Genre')
genero['Probabilidade'] =  (genero['qtd'] / genero['qtd total']) *100
fig_genero = px.bar(genero, x = 'Genre', y = 'Probabilidade', color = 'qtd', title = 'Probabilidade de cada genero ter saldo possitivio em 1 semana')
#insght -> Caso esteja querendo uma retorno mais rapido os melhores generos seriam, Documentario, Sci-Fi. porem que a problabilidade de aproximadamente 3,5




filmes_com_maior_popularidade_nos_ultimos_anos =df[(df['ReleaseYear']>2015) &( df['IMDbRating']>9) ].groupby(['Director','Genre']).agg({'Genre':'count'})
filmes_com_maior_popularidade_nos_ultimos_anos.rename(columns = {'Genre':'QTD'},inplace=True)
filmes_com_maior_popularidade_nos_ultimos_anos = filmes_com_maior_popularidade_nos_ultimos_anos.sort_values(by = 'QTD',ascending= False).reset_index().groupby(by = 'Genre').first().reset_index()
fig_filmes_com_maior_popularidade_nos_ultimos_anos = px.bar(filmes_com_maior_popularidade_nos_ultimos_anos, x = 'Director', y = 'QTD', color ='Genre', barmode= 'group', title = 'Melhores dieretores por genero')
#insght -> Esses sao os diretores que tiveram mais filmes bem avaliados em cada genero.

#filmes_com_maior_popularidade_nos_ultimos_anos
# Caso eu fosse contratado de uma plataforma de stremer, com base nessas analises desse filtro " filmes_com_maior_popularidade_nos_ultimos_anos" eu recomendaria em cada genero de filmes
#os principais diretores com maior quantidade de filme melhor avaliado, com isso a possibilidade do usuario gostar do filme seria alta, e continuar na plataforma. Caso tivessimos lançamentos de filmes como
# documentario ou Sci-Fi, deixaria na pagia principal por uma ou duas semanas, pos sao filmes com boa procura no primeiro  mes, com base nesse filtro "genero", sempre iria ocilando entre acada 4 filmes
# colocaria um filme de drama, pos sabemos que sua representação de produção e de aproximadamente 1/4 dos filmes, dando a entender que sua procura tambem e alta, com base nesse filtro "genero_por_continemte".

fig_filmes_com_maior_popularidade_nos_ultimos_anos.show()
fig_genero.show()
fig_proporção_de_genero_mais_lucrativo_por_diretor.show()
fig_genero_mias_lucrativo_por_pais.show()
fig_genero_por_continemte.show()
filmes_com_maior_popularidade_nos_ultimos_anos