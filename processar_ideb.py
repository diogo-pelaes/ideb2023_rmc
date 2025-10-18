import pandas as pd
from rmc import cidades_rmc

# 1. Converter o arquivo Excel para pandas DataFrame
df = pd.read_excel('divulgacao_anos_finais_escolas_2023_cabecalho_ajustado.xlsx')

# 2. Filtrar a coluna SG_UF para apenas os valores iguais a SP
df_sp = df[df['SG_UF'] == 'SP']

# 3. Excluir registros que tem - ou ND nas colunas MAT, PORT, MEDIA ou IDEB
colunas_para_limpar = ['MAT', 'PORT', 'MEDIA', 'IDEB']
for coluna in colunas_para_limpar:
    if coluna in df_sp.columns:
        df_sp = df_sp[~df_sp[coluna].isin(['-', 'ND'])]

# 4. Calcular as médias solicitadas
# Converter a coluna MEDIA para numérico (caso não esteja)
df_sp['MEDIA'] = pd.to_numeric(df_sp['MEDIA'], errors='coerce')

# 1. Média de todos os valores da coluna MEDIA
media_sp = round(df_sp['MEDIA'].mean(), 2)

# 2. Média estadual de Paulínia
media_estadual_paulinia = round(
    df_sp[(df_sp['MUNICIPIO'] == 'Paulínia') & (df_sp['REDE'] == 'Estadual')]['MEDIA'].mean(), 2
)

# 3. Média municipal de Paulínia
media_municipal_paulinia = round(
    df_sp[(df_sp['MUNICIPIO'] == 'Paulínia') & (df_sp['REDE'] == 'Municipal')]['MEDIA'].mean(), 2
)

# 4. Média municipal da RMC
media_municipal_rmc = round(
    df_sp[(df_sp['MUNICIPIO'].isin(cidades_rmc)) & (df_sp['REDE'] == 'Municipal')]['MEDIA'].mean(), 2
)

# 5. Média estadual da RMC
media_estadual_rmc = round(
    df_sp[(df_sp['MUNICIPIO'].isin(cidades_rmc)) & (df_sp['REDE'] == 'Estadual')]['MEDIA'].mean(), 2
)

# 6. Média geral da RMC
media_rmc = round(
    df_sp[df_sp['MUNICIPIO'].isin(cidades_rmc)]['MEDIA'].mean(), 2
)

# 7. Criar dicionários com médias por cidade da RMC
media_cidades_rmc = {}
media_cidades_rmc_estadual = {}
media_cidades_rmc_municipal = {}

for cidade in cidades_rmc:
    # Média geral da cidade
    media_cidade = df_sp[df_sp['MUNICIPIO'] == cidade]['MEDIA'].mean()
    media_cidades_rmc[cidade] = round(media_cidade, 2) if not pd.isna(media_cidade) else None
    
    # Média estadual da cidade
    media_cidade_estadual = df_sp[(df_sp['MUNICIPIO'] == cidade) & (df_sp['REDE'] == 'Estadual')]['MEDIA'].mean()
    media_cidades_rmc_estadual[cidade] = round(media_cidade_estadual, 2) if not pd.isna(media_cidade_estadual) else None
    
    # Média municipal da cidade
    media_cidade_municipal = df_sp[(df_sp['MUNICIPIO'] == cidade) & (df_sp['REDE'] == 'Municipal')]['MEDIA'].mean()
    media_cidades_rmc_municipal[cidade] = round(media_cidade_municipal, 2) if not pd.isna(media_cidade_municipal) else None

# 8. Gerar novo arquivo Excel
df_sp.to_excel('ideb2023_sp.xlsx', index=False)

# 9. Preparar conteúdo do relatório
relatorio = []
relatorio.append("=" * 80)
relatorio.append("RELATÓRIO DE ANÁLISE DO IDEB 2023 - SÃO PAULO")
relatorio.append("=" * 80)
relatorio.append("")
relatorio.append(f"Total de registros originais: {len(df)}")
relatorio.append(f"Total de registros filtrados (SP): {len(df_sp)}")
relatorio.append("")
relatorio.append("=" * 80)
relatorio.append("MÉDIAS GERAIS")
relatorio.append("=" * 80)
relatorio.append(f"Média Geral SP: {media_sp}")
relatorio.append(f"Média Geral RMC: {media_rmc}")
relatorio.append("")
relatorio.append("-" * 80)
relatorio.append("MÉDIAS DE PAULÍNIA")
relatorio.append("-" * 80)
relatorio.append(f"Média Estadual Paulínia: {media_estadual_paulinia}")
relatorio.append(f"Média Municipal Paulínia: {media_municipal_paulinia}")
relatorio.append("")
relatorio.append("-" * 80)
relatorio.append("MÉDIAS DA RMC POR REDE")
relatorio.append("-" * 80)
relatorio.append(f"Média Estadual RMC: {media_estadual_rmc}")
relatorio.append(f"Média Municipal RMC: {media_municipal_rmc}")
relatorio.append("")
relatorio.append("=" * 80)
relatorio.append("MÉDIAS POR CIDADE DA RMC")
relatorio.append("=" * 80)
relatorio.append("")
relatorio.append("-" * 80)
relatorio.append("MÉDIAS GERAIS POR CIDADE")
relatorio.append("-" * 80)
# Separar cidades com dados e sem dados
cidades_com_dados = [(cidade, media) for cidade, media in media_cidades_rmc.items() if media is not None]
cidades_sem_dados = [cidade for cidade, media in media_cidades_rmc.items() if media is None]
# Ordenar por média decrescente
cidades_com_dados.sort(key=lambda x: x[1], reverse=True)
# Enumerar e exibir
for i, (cidade, media) in enumerate(cidades_com_dados, 1):
    destaque = " *** " if cidade == "Paulínia" else "     "
    relatorio.append(f"{destaque}{i:>3}º - {cidade:.<28} {media:>10.2f}")
# Exibir sem dados no final
if cidades_sem_dados:
    relatorio.append("")
    for cidade in sorted(cidades_sem_dados):
        destaque = " *** " if cidade == "Paulínia" else "     "
        relatorio.append(f"{destaque}   - {cidade:.<28} {'Sem dados':>10}")
relatorio.append("")
relatorio.append("-" * 80)
relatorio.append("MÉDIAS ESTADUAIS POR CIDADE")
relatorio.append("-" * 80)
# Separar cidades com dados e sem dados
cidades_com_dados = [(cidade, media) for cidade, media in media_cidades_rmc_estadual.items() if media is not None]
cidades_sem_dados = [cidade for cidade, media in media_cidades_rmc_estadual.items() if media is None]
# Ordenar por média decrescente
cidades_com_dados.sort(key=lambda x: x[1], reverse=True)
# Enumerar e exibir
for i, (cidade, media) in enumerate(cidades_com_dados, 1):
    destaque = " *** " if cidade == "Paulínia" else "     "
    relatorio.append(f"{destaque}{i:>3}º - {cidade:.<28} {media:>10.2f}")
# Exibir sem dados no final
if cidades_sem_dados:
    relatorio.append("")
    for cidade in sorted(cidades_sem_dados):
        destaque = " *** " if cidade == "Paulínia" else "     "
        relatorio.append(f"{destaque}   - {cidade:.<28} {'Sem dados':>10}")
relatorio.append("")
relatorio.append("-" * 80)
relatorio.append("MÉDIAS MUNICIPAIS POR CIDADE")
relatorio.append("-" * 80)
# Separar cidades com dados e sem dados
cidades_com_dados = [(cidade, media) for cidade, media in media_cidades_rmc_municipal.items() if media is not None]
cidades_sem_dados = [cidade for cidade, media in media_cidades_rmc_municipal.items() if media is None]
# Ordenar por média decrescente
cidades_com_dados.sort(key=lambda x: x[1], reverse=True)
# Enumerar e exibir
for i, (cidade, media) in enumerate(cidades_com_dados, 1):
    destaque = " *** " if cidade == "Paulínia" else "     "
    relatorio.append(f"{destaque}{i:>3}º - {cidade:.<28} {media:>10.2f}")
# Exibir sem dados no final
if cidades_sem_dados:
    relatorio.append("")
    for cidade in sorted(cidades_sem_dados):
        destaque = " *** " if cidade == "Paulínia" else "     "
        relatorio.append(f"{destaque}   - {cidade:.<28} {'Sem dados':>10}")
relatorio.append("")
relatorio.append("=" * 80)

# 10. Salvar relatório em arquivo txt
with open('relatorio_ideb_2023.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(relatorio))

# 11. Imprimir relatório no terminal
print('\n'.join(relatorio))
print("\nArquivos gerados com sucesso!")
print("  - ideb2023_sp.xlsx")
print("  - relatorio_ideb_2023.txt")

