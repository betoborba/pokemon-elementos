# programa pokémom elementos
# Roberto Borba

import sys  # Encerrar o programa
import random  # Gerar valores aleatórios
regras = {
    '1': ['3', '4'],  # Fogo vence Planta e Gelo
    '2': ['1'],       # Água vence Fogo
    '3': ['2'],       # Planta vence Água
    '4': ['2']        # Gelo vence Água
}

print('Vamos Jogar Pokémom Elementos ⛔ :: FOGO 🔥, ÁGUA💧, PLANTA🌿 E GELO❄️')
# Essas variáveis registram a quantidade de vitórias, derrotas e empates
vitorias = 0
derrotas = 0
empates = 0

while True:  # Loop principal do jogo
    print('%s vitórias, %s derrotas, %s empates' %
          (vitorias, derrotas, empates))
    while True:  # Loop da entrada do jogador
        print('Vamos começar!')
        print('Entre com o elemento do seu Pokémom: (1)fogo🔥, (2)água💧, (3)planta🌿, (4)gelo❄️  ou (s)sair')
        movimento_jogador = input('>').lower()
        if movimento_jogador == 's':
            sys.exit()  # Encerra o programa
        if movimento_jogador == '1' or movimento_jogador == '2' or movimento_jogador == '3' or movimento_jogador == '4':
            break  # Interrompe o loop da entrada do jogador
        print('Digite (1)fogo🔥, (2)água💧, (3)planta🌿, (4)gelo❄️ ou (s)sair.')

# Exibe a opção que o jogador escolheu
    if movimento_jogador == '1':
        print('Pokémom ⛔ FOGO🔥 versus...')
    elif movimento_jogador == '2':
        print('Pokémom ⛔ ÁGUA💧versus...')
    elif movimento_jogador == '3':
        print('Pokémom ⛔ PLANTA🌿 versus...')
    elif movimento_jogador == '4':
        print('Pokémom ⛔ GELO❄️ versus...')

# Exibe a opção que o computador escolheu
    numero_movimento = random.randint(1, 4)
    if numero_movimento == 1:
        movimento_computador = '1'
        print('Pokémon ⛔ FOGO🔥')
    elif numero_movimento == 2:
        movimento_computador = '2'
        print('Pokémom ⛔ ÁGUA💧')
    elif numero_movimento == 3:
        print('Pokémom ⛔ PLANTA🌿')
        movimento_computador = '3'
    elif numero_movimento == 4:
        print('Pokémom ⛔ GELO❄️ ')
        movimento_computador = '4'
# Exibe e registra a vitória, derrota ou empate
    if movimento_jogador == movimento_computador:
        print('É um empate')
        empates = empates + 1
    elif movimento_jogador == '2' and movimento_computador == '1':
        print('Você venceu!')
        vitorias = vitorias + 1
    elif movimento_jogador == '1' and movimento_computador == '3':
        print('Você venceu!')
        vitorias = vitorias + 1
    elif movimento_jogador == '1' and movimento_computador == '4':
        print('Você venceu!')
        vitorias = vitorias + 1
    elif movimento_jogador == '3' and movimento_computador == '2':
        print('Você venceu!')
    elif movimento_jogador == '4' and movimento_computador == '2':
        print('Você venceu!')
        vitorias = vitorias + 1
    elif movimento_jogador == '1' and movimento_computador == '2':
        print('Você perdeu')
        derrotas = derrotas + 1
    elif movimento_jogador == '3' and movimento_computador == '1':
        print('Você perdeu')
        derrotas = derrotas + 1
    elif movimento_jogador == '2' and movimento_computador == '4':
        print('Você perdeu')
        derrotas = derrotas + 1
    elif movimento_jogador == '4' and movimento_computador == '1':
        print('Você perdeu')
        derrotas = derrotas + 1
