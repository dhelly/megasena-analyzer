import random
import collections
from typing import List, Tuple

def analisar_numeros(sorteios: List[List[int]]) -> dict:
    """
    Analisa os números dos sorteios anteriores
    """
    todos_numeros = [num for sorteio in sorteios for num in sorteio]
    
    # Estatísticas básicas
    frequencia = collections.Counter(todos_numeros)
    mais_frequentes = frequencia.most_common(10)
    
    # Números que não apareceram
    todos_possiveis = set(range(1, 61))  # Supondo loteria 1-60
    numeros_sorteados = set(todos_numeros)
    nao_sorteados = list(todos_possiveis - numeros_sorteados)
    
    # Pares frequentes
    pares = []
    for sorteio in sorteios:
        for i in range(len(sorteio)):
            for j in range(i+1, len(sorteio)):
                pares.append(tuple(sorted((sorteio[i], sorteio[j]))))
    pares_frequentes = collections.Counter(pares).most_common(5)
    
    return {
        'frequencia_geral': dict(frequencia),
        'mais_frequentes': mais_frequentes,
        'numeros_ausentes': nao_sorteados,
        'pares_frequentes': pares_frequentes,
        'total_sorteios': len(sorteios),
        'total_numeros_unicos': len(numeros_sorteados)
    }

def gerar_sugestoes(analise: dict, estrategia: str = 'mista') -> List[int]:
    """
    Gera sugestões baseadas em diferentes estratégias
    """
    if estrategia == 'mais_frequentes':
        # Usa apenas os números mais frequentes
        numeros = [num for num, _ in analise['mais_frequentes']]
        sugestao = random.sample(numeros, 6)
    
    elif estrategia == 'ausentes':
        # Usa números que não saíram recentemente
        if len(analise['numeros_ausentes']) >= 6:
            sugestao = random.sample(analise['numeros_ausentes'], 6)
        else:
            sugestao = random.sample(range(1, 61), 6)
    
    elif estrategia == 'distribuicao':
        # Tenta distribuir os números em faixas
        faixas = {
            '1-20': list(range(1, 21)),
            '21-40': list(range(21, 41)),
            '41-60': list(range(41, 61))
        }
        
        sugestao = []
        # Pega 2 números de cada faixa
        for faixa in faixas.values():
            sugestao.extend(random.sample(faixa, 2))
    
    else:  # estratégia mista
        # Combina diferentes abordagens
        sugestao = []
        
        # 3 números mais frequentes
        frequentes = [num for num, _ in analise['mais_frequentes'][:10]]
        if len(frequentes) >= 3:
            sugestao.extend(random.sample(frequentes, 3))
        
        # 2 números médios (frequência média)
        todos_numeros = list(range(1, 61))
        frequencias = analise['frequencia_geral']
        # Ordena por frequência e pega do meio
        numeros_ordenados = sorted(todos_numeros, 
                                 key=lambda x: frequencias.get(x, 0))
        meio = len(numeros_ordenados) // 2
        sugestao.extend(random.sample(numeros_ordenados[meio-5:meio+5], 2))
        
        # 1 número ausente
        if analise['numeros_ausentes']:
            sugestao.append(random.choice(analise['numeros_ausentes']))
        
        # Se não completou, preenche aleatoriamente
        while len(sugestao) < 6:
            novo_num = random.randint(1, 60)
            if novo_num not in sugestao:
                sugestao.append(novo_num)
    
    return sorted(sugestao)

def main():
    # Dados fornecidos
    sorteios = [
        [1, 17, 19, 29, 50, 57],   # 2024
        [21, 24, 33, 41, 48, 56],  # 2023
        [4, 5, 10, 34, 58, 59],    # 2022
        [12, 15, 23, 32, 33, 46],  # 2021
        [17, 20, 22, 35, 41, 42],  # 2020
        [3, 35, 38, 40, 57, 58],   # 2019
        [5, 10, 12, 18, 25, 33],   # 2018
        [3, 6, 10, 17, 34, 37],    # 2017
        [5, 11, 22, 24, 51, 53],   # 2016
        [2, 18, 31, 42, 51, 56],   # 2015
        [1, 5, 11, 16, 20, 56],    # 2014
        [20, 30, 36, 38, 47, 53],  # 2013
        [14, 32, 33, 36, 41, 52],  # 2012
        [3, 4, 29, 36, 45, 55],    # 2011
        [2, 10, 34, 37, 43, 50],   # 2010
        [10, 27, 40, 46, 49, 58]   # 2009
    ]
    
    print("=== ANÁLISE DE NÚMEROS ANTERIORES ===\n")
    
    # Análise estatística
    analise = analisar_numeros(sorteios)
    
    print(f"Total de sorteios analisados: {analise['total_sorteios']}")
    print(f"Números únicos sorteados: {analise['total_numeros_unicos']}/60")
    
    print("\nTop 10 números mais frequentes:")
    for num, freq in analise['mais_frequentes']:
        print(f"  Número {num:2d}: {freq} vezes")
    
    print(f"\nNúmeros que NUNCA apareceram: {len(analise['numeros_ausentes'])}")
    print(f"Exemplos: {analise['numeros_ausentes'][:10]}")
    
    print("\n=== SUGESTÕES BASEADAS EM DIFERENTES ESTRATÉGIAS ===\n")
    
    estrategias = ['mais_frequentes', 'ausentes', 'distribuicao', 'mista']
    
    for estrategia in estrategias:
        for i in range(3):  # 3 sugestões por estratégia
            sugestao = gerar_sugestoes(analise, estrategia)
            print(f"{estrategia.capitalize():15} - Sugestão {i+1}: {sugestao}")
        print()
    
    print("="*50)
    print("\nLEMBRETE IMPORTANTE:")
    print("1. Estas são APENAS sugestões estatísticas")
    print("2. Números anteriores NÃO influenciam sorteios futuros")
    print("3. Cada sorteio é independente e aleatório")
    print("4. Jogue com responsabilidade e apenas por diversão")
    print("5. As chances permanecem as mesmas independentemente da estratégia")

if __name__ == "__main__":
    main()