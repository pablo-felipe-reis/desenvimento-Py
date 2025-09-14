# Jogo de Adivinhação, ACERTE O PALPITE !

import random

numero = random.randint(1, 10)
tentativas = 5

print('Tente advinhar o número entre 1 e 10')
print('Você tem {} tentativas'.format(tentativas))

while tentativas > 0:
    try:
        chute = int(input('Seu palpite: '))
    except ValueError:
        print('Por favor, digite um número válido.')
        continue

    if chute < 1 or chute > 50:
        print('O número deve ser entre 1 e 50. Tente novamente.')
        continue

    if chute < numero:
        print('Muito Baixo!')
    elif chute > numero:
        print('Muito Alto!')
    else:
        print('Parabéns, Você Acertou!!!')
        break
    tentativas -= 1
    print(f'Tentativas restantes: {tentativas}')
else:
    print(f'Você perdeu! O número era {numero}.')
    
   
   
# Fim do Programa