
def calcular_media(numeros):
    soma = 0
    for num in numeros:
        soma += num
    media = soma / len(numeros)
    return media

def main():
    print("Calculadora de Média Aritmética")
    valores = input("Digite números separados por vírgula: ")
    lista_numeros = [int(num) for num in valores.split(',')]
    
    resultado = calcular_media(lista_numeros)  # Erro aqui
    print(f"A média dos números é: {resultado}")

if __name__ == "__main__":
    main()