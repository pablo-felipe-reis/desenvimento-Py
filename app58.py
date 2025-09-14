
def foo(n):
    if n <= 0:
        return 1
    if n > 1:
        return n * foo(n - 1)
    return n

print(foo(4))

'''Chamada foo(4):
Vamos executar a função recursivamente:

foo(4):

4 > 1 → return 4 * foo(3)

Precisamos calcular foo(3).

foo(3):

3 > 1 → return 3 * foo(2)

Precisamos calcular foo(2).

foo(2):

2 > 1 → return 2 * foo(1)

Precisamos calcular foo(1).

foo(1):

1 não é <= 0 e nem > 1 → executa o último return n, que retorna 1.

Agora, vamos desenrolar as chamadas recursivas:

foo(1) retorna 1.

foo(2) retorna 2 * foo(1) = 2 * 1 = 2.

foo(3) retorna 3 * foo(2) = 3 * 2 = 6.

foo(4) retorna 4 * foo(3) = 4 * 6 = 24.

Saída:
O print(foo(4)) imprimirá 24.

Observação:
Essa função foo(n) é uma implementação recursiva do fatorial de n. O fatorial de um número inteiro não negativo n é o produto de todos os inteiros positivos menores ou iguais a n.

Por exemplo:

4! = 4 × 3 × 2 × 1 = 24

3! = 3 × 2 × 1 = 6

2! = 2 × 1 = 2

1! = 1

0! = 1 (definido por convenção)

A função foo(n) lida corretamente com o caso base n <= 0 retornando 1, o que está de acordo com a definição de fatorial.'''