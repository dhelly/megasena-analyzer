import pandas as pd
import numpy as np
import random
from collections import Counter, defaultdict
from datetime import datetime
import matplotlib.pyplot as plt
from itertools import combinations

class MegaSenaAnalyzer:
    def __init__(self):
        self.results = []
        self.frequencies = Counter()
        self.pairs_freq = Counter()
        self.triplets_freq = Counter()
        self.hot_numbers = []
        self.cold_numbers = []
        self.gaps = defaultdict(list)
        
    def load_historical_data(self):
        """Carrega os dados históricos fornecidos manualmente"""
        historical_data = [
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
        
        # Adiciona como resultados antigos
        for year_data in historical_data:
            self.results.append({
                'numbers': sorted(year_data),
                'year': 2009 + historical_data.index(year_data)
            })
            # Atualiza frequências
            for num in year_data:
                self.frequencies[num] += 1
    
    def load_txt_file(self, filename='resultados.txt'):
        """Carrega os dados do arquivo TXT"""
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                lines = file.readlines()
            
            for line in lines:
                line = line.strip()
                if not line or '-' not in line:
                    continue
                
                parts = line.split(' - ')
                if len(parts) >= 3:
                    # Concurso e data
                    concurso = int(parts[0])
                    data = parts[1]
                    
                    # Números (última parte)
                    nums_str = parts[-1]
                    numbers = sorted([int(x) for x in nums_str.split()])
                    
                    if len(numbers) == 6:
                        self.results.append({
                            'concurso': concurso,
                            'date': data,
                            'numbers': numbers
                        })
                        
                        # Atualiza frequências
                        for num in numbers:
                            self.frequencies[num] += 1
                            
                        # Atualiza pares frequentes
                        for pair in combinations(sorted(numbers), 2):
                            self.pairs_freq[pair] += 1
                            
                        # Atualiza trios frequentes
                        for triple in combinations(sorted(numbers), 3):
                            self.triplets_freq[triple] += 1
            
            print(f"Carregados {len(self.results)} sorteios do arquivo.")
            
        except FileNotFoundError:
            print(f"Arquivo {filename} não encontrado. Usando apenas dados históricos.")
    
    def analyze_patterns(self):
        """Realiza análise completa de padrões"""
        print("\n" + "="*60)
        print("ANÁLISE COMPLETA DA MEGA-SENA")
        print("="*60)
        
        # 1. Análise de frequência
        print("\n1. ANÁLISE DE FREQUÊNCIA")
        print("-" * 40)
        
        all_numbers = list(range(1, 61))
        freq_list = [(num, self.frequencies.get(num, 0)) for num in all_numbers]
        freq_list.sort(key=lambda x: x[1], reverse=True)
        
        self.hot_numbers = [num for num, freq in freq_list[:15] if freq > 0]
        self.cold_numbers = [num for num, freq in freq_list[-15:] if freq == 0]
        
        print("Top 15 números mais sorteados:")
        for i, (num, freq) in enumerate(freq_list[:15], 1):
            print(f"  {i:2d}. Número {num:2d}: {freq:3d} vezes")
        
        print("\n15 números menos sorteados:")
        for i, (num, freq) in enumerate(freq_list[-15:], 1):
            print(f"  {i:2d}. Número {num:2d}: {freq:3d} vezes")
        
        # 2. Pares mais frequentes
        print("\n\n2. PARES MAIS FREQUENTES")
        print("-" * 40)
        top_pairs = self.pairs_freq.most_common(10)
        for i, (pair, freq) in enumerate(top_pairs, 1):
            print(f"  {i:2d}. Par {pair[0]:2d}-{pair[1]:2d}: {freq:2d} vezes")
        
        # 3. Trios mais frequentes
        print("\n\n3. TRIOS MAIS FREQUENTES")
        print("-" * 40)
        top_triplets = self.triplets_freq.most_common(5)
        for i, (triplet, freq) in enumerate(top_triplets, 1):
            print(f"  {i:2d}. Trio {triplet}: {freq:2d} vezes")
        
        # 4. Análise de sequências
        print("\n\n4. ANÁLISE DE SEQUÊNCIAS")
        print("-" * 40)
        
        sequence_counts = Counter()
        for result in self.results:
            nums = result['numbers']
            # Conta sequências consecutivas
            for i in range(len(nums) - 1):
                if nums[i+1] - nums[i] == 1:
                    sequence_counts[(nums[i], nums[i+1])] += 1
        
        print("Sequências consecutivas mais comuns:")
        for (a, b), count in sequence_counts.most_common(10):
            print(f"  {a:2d}-{b:2d}: {count:2d} vezes")
        
        # 5. Análise de dezenas
        print("\n\n5. DISTRIBUIÇÃO POR DEZENA")
        print("-" * 40)
        
        decenas = {str(i).zfill(2): 0 for i in range(0, 6)}
        for num in all_numbers:
            decena = str(num // 10).zfill(2) if num < 60 else '50'
            decenas[decena] = decenas.get(decena, 0) + self.frequencies.get(num, 0)
        
        for decena, count in sorted(decenas.items()):
            if int(decena) < 6:
                print(f"  Dezena {decena}0-{decena}9: {count:3d} vezes")
        
        # 6. Padrões de paridade
        print("\n\n6. ANÁLISE DE PARIDADE")
        print("-" * 40)
        
        even_counts = []
        odd_counts = []
        for result in self.results:
            evens = sum(1 for num in result['numbers'] if num % 2 == 0)
            odds = 6 - evens
            even_counts.append(evens)
            odd_counts.append(odds)
        
        avg_even = sum(even_counts) / len(even_counts)
        avg_odd = sum(odd_counts) / len(odd_counts)
        
        print(f"  Média de números pares por sorteio: {avg_even:.2f}")
        print(f"  Média de números ímpares por sorteio: {avg_odd:.2f}")
        
        # 7. Análise de somas
        print("\n\n7. ANÁLISE DE SOMAS")
        print("-" * 40)
        
        sums = []
        for result in self.results:
            sums.append(sum(result['numbers']))
        
        avg_sum = sum(sums) / len(sums)
        min_sum = min(sums)
        max_sum = max(sums)
        
        print(f"  Soma média dos números: {avg_sum:.1f}")
        print(f"  Menor soma encontrada: {min_sum}")
        print(f"  Maior soma encontrada: {max_sum}")
        
        # 8. Números atrasados
        print("\n\n8. NÚMEROS ATRASADOS")
        print("-" * 40)
        
        # Simples cálculo de atraso (não implementado completo por falta de dados completos)
        last_appearance = {}
        for i, result in enumerate(reversed(self.results)):
            for num in result['numbers']:
                if num not in last_appearance:
                    last_appearance[num] = i
        
        print("Top 10 números mais atrasados (estimativa):")
        sorted_atraso = sorted(last_appearance.items(), key=lambda x: x[1], reverse=True)[:10]
        for num, atraso in sorted_atraso:
            print(f"  Número {num:2d}: ~{atraso} sorteios sem sair")
    
    def generate_predictions(self, method='intelligent', num_predictions=5):
        """Gera previsões baseadas em diferentes métodos"""
        
        print(f"\n\n{'='*60}")
        print(f"GERAÇÃO DE PREVISÕES - Método: {method.upper()}")
        print(f"{'='*60}")
        
        predictions = []
        
        if method == 'intelligent':
            # Método inteligente combinando várias estratégias
            for _ in range(num_predictions):
                prediction = set()
                
                # 1. Adiciona 2 números quentes (mais frequentes)
                hot_choice = random.sample(self.hot_numbers, 2)
                prediction.update(hot_choice)
                
                # 2. Adiciona 1 número frio (menos frequente)
                if self.cold_numbers:
                    cold_choice = random.choice(self.cold_numbers)
                    prediction.add(cold_choice)
                
                # 3. Adiciona números baseados em pares frequentes
                if len(prediction) < 4 and self.pairs_freq:
                    # Pega um par frequente e adiciona um número dele
                    top_pair = random.choice(self.pairs_freq.most_common(5))[0]
                    prediction.add(random.choice(top_pair))
                
                # 4. Preenche o restante com números aleatórios balanceados
                while len(prediction) < 6:
                    # Tenta manter proporção par/ímpar próxima de 50/50
                    current_evens = sum(1 for num in prediction if num % 2 == 0)
                    if current_evens < 3:
                        # Adiciona número par
                        new_num = random.choice([n for n in range(1, 61) if n % 2 == 0 and n not in prediction])
                    else:
                        # Adiciona número ímpar
                        new_num = random.choice([n for n in range(1, 61) if n % 2 == 1 and n not in prediction])
                    prediction.add(new_num)
                
                predictions.append(sorted(prediction))
        
        elif method == 'statistical':
            # Método puramente estatístico
            for _ in range(num_predictions):
                # Cria pesos baseados na frequência
                weights = [self.frequencies.get(i, 0.1) for i in range(1, 61)]
                total_weight = sum(weights)
                normalized_weights = [w/total_weight for w in weights]
                
                prediction = []
                while len(prediction) < 6:
                    # Amostra com pesos
                    num = random.choices(range(1, 61), weights=normalized_weights, k=1)[0]
                    if num not in prediction:
                        prediction.append(num)
                
                predictions.append(sorted(prediction))
        
        elif method == 'pattern':
            # Método baseado em padrões
            for _ in range(num_predictions):
                prediction = set()
                
                # Escolhe um trio frequente
                if self.triplets_freq:
                    top_triplets = [t[0] for t in self.triplets_freq.most_common(3)]
                    chosen_triplet = random.choice(top_triplets)
                    prediction.update(chosen_triplet)
                
                # Adiciona números complementares
                # Tenta manter soma na média
                while len(prediction) < 6:
                    current_sum = sum(prediction)
                    target_sum = 180  # Média aproximada
                    
                    if current_sum < target_sum:
                        # Prefere números maiores
                        candidates = [n for n in range(31, 61) if n not in prediction]
                    else:
                        # Prefere números menores
                        candidates = [n for n in range(1, 31) if n not in prediction]
                    
                    if not candidates:
                        candidates = [n for n in range(1, 61) if n not in prediction]
                    
                    new_num = random.choice(candidates)
                    prediction.add(new_num)
                
                predictions.append(sorted(prediction))
        
        # Exibe as previsões
        for i, pred in enumerate(predictions, 1):
            sum_pred = sum(pred)
            evens = sum(1 for num in pred if num % 2 == 0)
            print(f"\nPrevisão {i}: {pred}")
            print(f"   Soma: {sum_pred} | Pares: {evens} | Ímpares: {6-evens}")
            
            # Verifica padrões interessantes
            consecutive = any(pred[j+1] - pred[j] == 1 for j in range(5))
            if consecutive:
                print("   ✓ Contém números consecutivos")
            
            # Verifica dezenas
            decenas = set(str(num//10) for num in pred if num < 60)
            if len(decenas) >= 4:
                print("   ✓ Boa distribuição por dezenas")
        
        return predictions
    
    def simulate_tests(self, predictions, num_tests=1000):
        """Simula testes com números aleatórios para comparação"""
        print(f"\n\n{'='*60}")
        print("SIMULAÇÃO DE TESTES")
        print(f"{'='*60}")
        
        all_numbers = list(range(1, 61))
        wins = 0
        
        for _ in range(num_tests):
            # Gera números aleatórios para comparação
            random_nums = sorted(random.sample(all_numbers, 6))
            
            # Verifica se algum dos nossos palpites teria acertado algo
            for pred in predictions:
                matches = len(set(pred) & set(random_nums))
                if matches >= 4:  # Considera "acerto" se tiver 4 ou mais números
                    wins += 1
                    break
        
        print(f"\nEm {num_tests} sorteios simulados:")
        print(f"Nossas previsões teriam 'acertado' (4+ números) em {wins} sorteios")
        print(f"Taxa de 'acerto': {(wins/num_tests*100):.2f}%")
        
        # Para referência: probabilidade real
        print("\nProbabilidades reais da Mega-Sena:")
        print("  6 números: 1 em 50.063.860")
        print("  5 números: 1 em 154.518")
        print("  4 números: 1 em 2.332")
        
        return wins / num_tests

def main():
    analyzer = MegaSenaAnalyzer()
    
    # Carrega todos os dados
    analyzer.load_historical_data()  # Dados de 2009-2024
    analyzer.load_txt_file('resultados.txt')  # Dados do arquivo
    
    # Realiza análise completa
    analyzer.analyze_patterns()
    
    # Gera previsões usando diferentes métodos
    print("\n" + "="*60)
    print("ESCOLHA O MÉTODO DE PREVISÃO:")
    print("1. Inteligente (combina múltiplas estratégias)")
    print("2. Estatístico (baseado apenas em frequência)")
    print("3. Padrões (usa combinações frequentes)")
    print("4. Todos os métodos")
    
    choice = input("\nDigite sua escolha (1-4): ").strip()
    
    methods = []
    if choice == '1':
        methods = ['intelligent']
    elif choice == '2':
        methods = ['statistical']
    elif choice == '3':
        methods = ['pattern']
    else:
        methods = ['intelligent', 'statistical', 'pattern']
    
    all_predictions = []
    for method in methods:
        predictions = analyzer.generate_predictions(method=method, num_predictions=3)
        all_predictions.extend(predictions)
    
    # Pergunta se quer simulação
    sim_choice = input("\nDeseja executar simulação de testes? (s/n): ").lower().strip()
    if sim_choice == 's':
        analyzer.simulate_tests(all_predictions, num_tests=10000)
    
    # Salva as previsões em arquivo
    save_choice = input("\nDeseja salvar as previsões em arquivo? (s/n): ").lower().strip()
    if save_choice == 's':
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"previsoes_megasena_{timestamp}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("PREVISÕES MEGA-SENA\n")
            f.write(f"Data: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
            f.write(f"Sorteios analisados: {len(analyzer.results)}\n")
            f.write("\n" + "="*60 + "\n")
            
            for i, pred in enumerate(all_predictions, 1):
                f.write(f"\nPrevisão {i}: {pred}\n")
                sum_pred = sum(pred)
                evens = sum(1 for num in pred if num % 2 == 0)
                f.write(f"Soma: {sum_pred} | Pares: {evens} | Ímpares: {6-evens}\n")
            
            f.write("\n" + "="*60 + "\n")
            f.write("\nLEMBRETE IMPORTANTE:\n")
            f.write("- Nenhum sistema pode prever números aleatórios com certeza\n")
            f.write("- Jogue com responsabilidade\n")
            f.write("- Estas são apenas sugestões baseadas em estatísticas\n")
        
        print(f"\nPrevisões salvas em: {filename}")
    
    print("\n" + "="*60)
    print("AVISO LEGAL E ÉTICO:")
    print("="*60)
    print("""
    1. A Mega-Sena é um jogo de sorte pura e aleatória
    2. Nenhuma análise estatística pode prever resultados futuros
    3. Cada sorteio é independente dos anteriores
    4. As probabilidades matemáticas permanecem as mesmas
    5. Jogue apenas por diversão, com moderação
    6. Nunca aposte mais do que pode perder
    7. Este software é para fins educacionais e de entretenimento
    
    "A sorte favorece a mente preparada, mas não substitui a responsabilidade."
    """)

if __name__ == "__main__":
    main()