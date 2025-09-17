import random
from collections import Counter

# --- Base de Conhecimento do Programa ---

# 1. O resultado do concurso da Mega-Sena que você forneceu.
CONCURSO_FORNECIDO = [18, 25, 35, 40, 46, 47]

# 2. Histórico de jogos anteriores para análise estatística.
# O seu concurso foi adicionado no final como o mais recente.
HISTORICO_DE_JOGOS = [
    [4, 5, 30, 33, 41, 52], [5, 10, 11, 22, 23, 34], [1, 17, 20, 33, 41, 51],
    [9, 12, 25, 30, 42, 57], [5, 16, 23, 33, 41, 50], [10, 21, 33, 41, 49, 54],
    [4, 5, 10, 13, 27, 41], [2, 20, 22, 29, 33, 58], [5, 10, 25, 30, 42, 59],
    [1, 10, 19, 33, 41, 50], [8, 11, 16, 20, 33, 41], [4, 17, 28, 30, 52, 55],
    CONCURSO_FORNECIDO
]

def analisar_frequencia(historico):
    """
    Analisa todos os jogos do histórico e retorna as dezenas mais sorteadas.
    """
    print("--- Análise de Frequência Histórica ---")
    
    # Junta todos os números de todos os jogos em uma única lista
    todos_os_numeros = [num for jogo in historico for num in jogo]
    
    # Conta quantas vezes cada número apareceu
    frequencia = Counter(todos_os_numeros)
    
    print("As 15 dezenas mais sorteadas (mais 'quentes') neste histórico foram:")
    dezenas_quentes = frequencia.most_common(15)
    
    # Imprime as dezenas e suas contagens
    for dezena, vezes in dezenas_quentes:
        print(f"   - Dezena {dezena:02d}: Sorteada {vezes} vezes")
        
    # Retorna apenas a lista dos números, sem a contagem
    return [dezena for dezena, vezes in dezenas_quentes]

def gerar_jogo_estrategico(dezenas_quentes, ultimo_jogo):
    """
    Gera um jogo inteligente com base na análise.
    Estratégia: Mantém 1 ou 2 dezenas do último jogo e completa com dezenas "quentes".
    """
    print("\n--- Geração de Jogo Estratégico ---")
    
    num_repetidas = random.choice([1, 2]) # Decide aleatoriamente se mantém 1 ou 2 dezenas
    num_novas = 6 - num_repetidas
    
    print(f"Estratégia: Manter {num_repetidas} dezena(s) do concurso fornecido e adicionar {num_novas} dezenas 'quentes' ausentes.")

    # 1. Seleciona os números aleatórios do último jogo para manter
    dezenas_repetidas = random.sample(ultimo_jogo, num_repetidas)
    
    # 2. Identifica as dezenas quentes que NÃO ESTAVAM no último jogo
    dezenas_quentes_ausentes = [d for d in dezenas_quentes if d not in ultimo_jogo]
    
    # 3. Seleciona as dezenas quentes ausentes para completar o jogo
    dezenas_para_completar = random.sample(dezenas_quentes_ausentes, num_novas)

    # 4. Junta as duas partes para formar o jogo final de 6 dezenas
    jogo_final = dezenas_repetidas + dezenas_para_completar
    jogo_final.sort()
    
    return jogo_final

# --- Execução Principal do Programa ---
if __name__ == "__main__":
    print("="*55)
    print("  Assistente Estratégico para Mega-Sena")
    print("="*55)
    
    print("\nO concurso fornecido para análise (2914 de 13/09/25) é:")
    print(f"➔ {sorted(CONCURSO_FORNECIDO)}")
    
    # Passo 1: Analisar todo o histórico para encontrar as dezenas mais quentes
    dezenas_mais_sorteadas = analisar_frequencia(HISTORICO_DE_JOGOS)
    
    # Passo 2: Gerar um novo jogo com base na análise
    novo_jogo = gerar_jogo_estrategico(dezenas_mais_sorteadas, CONCURSO_FORNECIDO)
    
    # Passo 3: Exibir o resultado final
    print("\n" + "="*55)
    print("🍀 Seu Jogo Estratégico Gerado é: 🍀")
    print(novo_jogo)
    print("="*55)
    print("\nLembre-se: Jogue com responsabilidade. Boa sorte!")