# Análise IDEB 2023 - Região Metropolitana de Campinas (RMC)

Este projeto realiza uma análise detalhada dos dados do IDEB (Índice de Desenvolvimento da Educação Básica) 2023 para as escolas do estado de São Paulo, com foco especial na Região Metropolitana de Campinas (RMC).

## 📊 Sobre o Projeto

O script processa os dados oficiais do IDEB 2023 (Anos Finais do Ensino Fundamental) e gera relatórios comparativos entre as cidades da RMC, permitindo análises por rede de ensino (Estadual e Municipal).

## 🎯 Funcionalidades

- Filtragem de dados do estado de São Paulo
- Limpeza de registros inválidos (valores "-" ou "ND")
- Cálculo de médias por:
  - Estado de São Paulo (geral)
  - Região Metropolitana de Campinas
  - Município de Paulínia (destacado nas análises)
  - Rede de ensino (Estadual e Municipal)
  - Cada cidade da RMC individualmente
- Geração de relatório em texto com classificação ordenada
- Destaque visual para o município de Paulínia
- Exportação de dados processados em formato Excel

## 🏙️ Cidades da RMC Analisadas

- Americana
- Artur Nogueira
- Campinas
- Cosmópolis
- Engenheiro Coelho
- Holambra
- Hortolândia
- Indaiatuba
- Itatiba
- Jaguariúna
- Monte Mor
- Morungaba
- Nova Odessa
- **Paulínia** ⭐
- Pedreira
- Santa Bárbara d'Oeste
- Santo Antônio de Posse
- Sumaré
- Valinhos
- Vinhedo

## 🚀 Como Usar

### Pré-requisitos

```bash
pip install pandas openpyxl
```

### Execução

1. Coloque o arquivo de dados do IDEB na pasta do projeto (formato `.xlsx`)
2. Ajuste o nome do arquivo no script `processar_ideb.py` se necessário
3. Execute o script:

```bash
python processar_ideb.py
```

### Arquivos Gerados

- `ideb2023_sp.xlsx` - Dados filtrados e processados em formato Excel
- `relatorio_ideb_2023.txt` - Relatório completo com todas as análises e classificações

## 📋 Estrutura do Relatório

O relatório gerado contém:

1. **Estatísticas Gerais**
   - Total de registros processados
   - Médias gerais de SP e RMC

2. **Análise de Paulínia**
   - Média por rede de ensino (Estadual e Municipal)

3. **Análise da RMC por Rede**
   - Comparativo entre redes Estadual e Municipal

4. **Classificações por Cidade**
   - Médias gerais (todas as redes)
   - Médias da rede estadual
   - Médias da rede municipal
   - Ordenação decrescente com numeração
   - **Destaque visual para Paulínia (***)**

## 📂 Estrutura do Projeto

```
ideb/
│
├── processar_ideb.py          # Script principal de análise
├── rmc.py                      # Lista de cidades da RMC
├── relatorio_ideb_2023.txt    # Relatório gerado
├── ideb2023_sp.xlsx           # Dados processados
├── README.md                   # Este arquivo
└── .gitignore                 # Arquivos ignorados pelo Git
```

## 🔍 Metodologia

### Critérios de Filtragem

1. Seleção apenas de registros do estado de São Paulo (`SG_UF == 'SP'`)
2. Exclusão de registros com valores inválidos:
   - Coluna MAT: "-" ou "ND"
   - Coluna PORT: "-" ou "ND"
   - Coluna MEDIA: "-" ou "ND"
   - Coluna IDEB: "-" ou "ND"

### Cálculo de Médias

Todas as médias são calculadas com aproximação de **duas casas decimais** e consideram apenas os valores numéricos válidos após a filtragem.

## 📈 Exemplo de Saída

```
================================================================================
RELATÓRIO DE ANÁLISE DO IDEB 2023 - SÃO PAULO
================================================================================

Total de registros originais: XXXX
Total de registros filtrados (SP): XXXX

--------------------------------------------------------------------------------
MÉDIAS GERAIS POR CIDADE
--------------------------------------------------------------------------------
       1º - Vinhedo..................       6.45
 ***   2º - Paulínia.................       6.32
       3º - Jaguariúna...............       6.15
```

## 📊 Fonte dos Dados

Os dados utilizados são provenientes do INEP (Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira), referentes ao IDEB 2023 - Anos Finais do Ensino Fundamental.

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para:

- Reportar bugs
- Sugerir novas funcionalidades
- Melhorar a documentação
- Enviar pull requests

## 📝 Licença

Este projeto é de código aberto e está disponível para uso livre.

## 👨‍💻 Autor

Desenvolvido para análise educacional da Região Metropolitana de Campinas.

---

⭐ Se este projeto foi útil para você, considere dar uma estrela no repositório!

