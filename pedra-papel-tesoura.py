import random

# Lista com as possíveis escolhas
possibilidade = ['pedra', 'papel', 'tesoura']
separador = '-' * 40

# Mensagem inicial
print(separador)
print('Bem-vindo ao Pedra, Papel e Tesoura!')
print(separador)

# Loop principal
while True:
    # Jogador escolhe uma opção
    escolha = input('Escolha: pedra, papel ou tesoura: ').lower().strip()

    # Verifica se a escolha é válida
    if escolha not in possibilidade:
        print('Opção inválida, tente novamente')
        continue
    
    # Computador escolhe aleatoriamente uma das opções
    computador = random.choice(possibilidade)

    print(f'Computador escolheu: {computador}')

    # Verifica o resultado da partida
    if escolha == computador:
        print('Empate!')
    elif (
        (escolha == 'pedra' and computador == 'tesoura') or
        (escolha == 'papel' and computador == 'pedra') or
        (escolha == 'tesoura' and computador == 'papel')
    ):
        print('Você venceu!')
    else:
        print('Computador venceu!')

    print(separador)

    # Pergunta se o jogador quer jogar novamente
    while True:
        recomeco = input('Deseja jogar novamente? (s/n) ').lower().strip()

        if recomeco == 's':
            break
        elif recomeco == 'n':
            print('Saindo...')
            exit()
        else:
            print('Opção inválida. Digite apenas s ou n')