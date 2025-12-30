# 🎰 MegaSena Analyzer - Análise Estatística de Sorteios

![Python](https://img.shields.io/badge/python-3.12%2B-blue)
![Status](https://img.shields.io/badge/status-active-success)
![License](https://img.shields.io/badge/license-MIT-green)
![UV](https://img.shields.io/badge/package_manager-UV-purple)

Um analisador estatístico avançado para a Mega-Sena que utiliza dados históricos para identificar padrões e gerar sugestões baseadas em múltiplas estratégias. Gerenciado com **UV** - o gerenciador de pacotes Python mais rápido.

## 📋 Sumário

- [Visão Geral](#visão-geral)
- [Funcionalidades](#funcionalidades)
- [Instalação com UV](#instalação-com-uv)
- [Uso](#uso)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Métodos de Análise](#métodos-de-análise)
- [Formato dos Dados](#formato-dos-dados)
- [Avisos Importantes](#avisos-importantes)
- [Contribuindo](#contribuindo)
- [Licença](#licença)

## 🎯 Visão Geral

O **MegaSena Analyzer** é uma ferramenta desenvolvida para fins educacionais e de estudo estatístico que analisa dados históricos da Mega-Sena brasileira. O projeto implementa diversas técnicas de análise de dados para identificar padrões, tendências e características dos sorteios passados.

**⚠️ ATENÇÃO**: Este projeto não garante ganhos na loteria e não deve ser utilizado como sistema de apostas. Trata-se de um estudo estatístico para fins educacionais.

## ✨ Funcionalidades

### 📊 Análises Implementadas
- **Análise de frequência**: Identifica números quentes e frios
- **Pares e trios frequentes**: Detecta combinações que aparecem juntas
- **Padrões de sequência**: Analisa números consecutivos
- **Distribuição por dezena**: Estudo por faixas numéricas
- **Análise de paridade**: Relação entre pares e ímpares
- **Cálculo de somas**: Estatísticas sobre a soma dos números sorteados
- **Números atrasados**: Identifica números com maior tempo sem aparecer

### 🎲 Métodos de Previsão
- **Método Inteligente**: Combina múltiplas estratégias estatísticas
- **Método Estatístico**: Baseado puramente em frequências históricas
- **Método de Padrões**: Utiliza combinações frequentes e complementos

### 📈 Recursos Técnicos
- Leitura automática de arquivos de resultados
- Análise completa com múltiplas métricas
- Geração de relatórios detalhados
- Sistema de simulação para testes
- Exportação de resultados para arquivo

## 🚀 Instalação com UV

### Pré-requisitos
- Python 3.12 ou superior
- [UV](https://github.com/astral-sh/uv) - gerenciador de pacotes Python ultra-rápido

### Passos de Instalação

1. Clone o repositório:
```bash
git clone https://github.com/dhelly/megasena-analyzer.git
cd megasena-analyzer
```

2. Crie um ambiente virtual com UV:
```bash
uv venv
```

3. Ative o ambiente virtual:
   - **Windows (PowerShell)**:
   ```powershell
   .venv\Scripts\Activate.ps1
   ```
   - **Linux/Mac**:
   ```bash
   source .venv/bin/activate
   ```

4. Instale as dependências:
```bash
uv sync
```

### Estrutura do Projeto com UV
```
megasena-analyzer/
├── main.py              # Script principal
├── resultados.txt       # Arquivo de dados (não incluso no repo)
├── requirements.txt     # Dependências do projeto
├── README.md           # Este arquivo
├── LICENSE             # Licença MIT
├── .gitignore         # Arquivos ignorados pelo Git
├── pyproject.toml     # Configuração do projeto (opcional)
└── .venv/             # Ambiente virtual (gerado pelo UV)
```

## 📁 Formato dos Dados

O arquivo `resultados.txt` deve seguir este formato:
```
2954 - 20/12/2025 - 01 09 37 39 42 44
2953 - 18/12/2025 - 05 10 24 25 47 54
2952 - 16/12/2025 - 01 20 45 48 51 58
...
```

### Estrutura das Linhas:
- **Concurso**: Número do sorteio
- **Data**: Data no formato dd/mm/yyyy
- **Números**: 6 números separados por espaço (formato de 2 dígitos)

## 🎮 Uso

### Execução Básica
```bash
# Com ambiente virtual ativado
python main.py
```

### Execução Direta com UV
```bash
# Executa o script usando o Python do ambiente UV
uv run python main.py
```

### Fluxo do Programa

1. **Inicialização**: O sistema carrega dados históricos e do arquivo `resultados.txt`
2. **Análise**: São executadas todas as análises estatísticas
3. **Seleção de Método**: Escolha entre diferentes métodos de previsão
4. **Geração**: São criadas sugestões baseadas no método escolhido
5. **Exportação**: Opção de salvar resultados em arquivo

### Opções de Execução

Para personalizar a execução, você pode editar o arquivo `main.py` e alterar:

```python
# Modificar o nome do arquivo de dados
analyzer.load_txt_file('seu_arquivo.txt')

# Alterar número de previsões
predictions = analyzer.generate_predictions(method='intelligent', num_predictions=5)

# Modificar número de testes na simulação
analyzer.simulate_tests(all_predictions, num_tests=10000)
```

### Exemplo de Saída

```
=== ANÁLISE COMPLETA DA MEGA-SENA ====================================

1. ANÁLISE DE FREQUÊNCIA
----------------------------------------
Top 15 números mais sorteados:
  1. Número 10: 45 vezes
  2. Número 53: 42 vezes
  3. Número 05: 40 vezes
  ...

=== GERADOR DE PREVISÕES ============================================

Método Inteligente - Sugestão 1: [10, 15, 22, 37, 42, 53]
   Soma: 179 | Pares: 3 | Ímpares: 3
   ✓ Contém números consecutivos
   ✓ Boa distribuição por dezenas
```

## 📊 Métodos de Análise

### 1. Análise de Frequência
- Calcula quantas vezes cada número foi sorteado
- Identifica números "quentes" (frequentes) e "frios" (raros)

### 2. Análise de Combinações
- Detecta pares e trios que aparecem juntos com frequência
- Identifica sequências consecutivas comuns

### 3. Análise Estrutural
- Distribuição por faixas de dezenas
- Proporção entre números pares e ímpares
- Análise da soma total dos números sorteados

### 4. Análise Temporal
- Identificação de números atrasados
- Tendências ao longo do tempo (quando aplicável)

## 📁 Estrutura do Projeto

### Arquivos Principais

| Arquivo | Descrição |
|---------|-----------|
| `main.py` | Código principal do analisador |
| `resultados.txt` | Dados dos sorteios (usuário fornece) |
| `pyproject.toml` | Configuração do projeto (opcional) |

### Dependências Principais

```txt
pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
```

## ⚠️ Avisos Importantes

### 1. Propósito Educacional
Este projeto foi desenvolvido **APENAS PARA FINS EDUCACIONAIS** e de entretenimento. Não é um sistema de apostas.

### 2. Aleatoriedade da Loteria
A Mega-Sena é um jogo de **sorte pura** e aleatório. Cada sorteio é completamente independente dos anteriores.

### 3. Probabilidades Fixas
As chances matemáticas são fixas e imutáveis:
- Acertar 6 números: 1 em 50.063.860
- Acertar 5 números: 1 em 154.518
- Acertar 4 números: 1 em 2.332

### 4. Jogo Responsável
Se decidir jogar na loteria:
- Jogue apenas por diversão
- Nunca aposte dinheiro que não pode perder
- Estabeleça um limite de gastos
- Não persiga perdas

## 🤝 Contribuindo

Contribuições são bem-vindas! Siga estes passos:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

### Diretrizes de Contribuição
- Mantenha o código limpo e documentado
- Adicione testes para novas funcionalidades
- Siga as convenções de código existentes
- Atualize a documentação conforme necessário

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 🙏 Reconhecimentos

- Dados históricos da Mega-Sena
- Comunidade Python por ferramentas incríveis
- [UV](https://github.com/astral-sh/uv) - gerenciador de pacotes ultra-rápido
- Contribuidores e testadores do projeto

## 📞 Contato

Se tiver dúvidas ou sugestões:
- Abra uma issue no GitHub
- Contribua com melhorias

---
**⚠️ LEMBRETE FINAL**: Este software é para fins educacionais. A loteria deve ser tratada como entretenimento, não como investimento. Jogue com responsabilidade.

---

**"A sorte favorece a mente preparada, mas não substitui a responsabilidade."**

---
