# Exemplo de Herança em Python
class Carro(object):
    # Método da classe pai
    # Não sobrescreve o método FaleComUmFusca()
    
    def FaleComigo(self):
        print("Sou um carro")
# Classe filha que herda de Carro
# A classe Fusca herda de Carro

class Fusca(Carro):
    # Não sobrescreve o método FaleComigo()
    def FaleComUmFusca(self):
        print("Sou um Fusca")
# Instâncias das classes
# Criando instâncias de Carro e Fusca

x = Carro()
y = Fusca()

# Chamando o método FaleComigo() da classe pai
x.FaleComigo()
y.FaleComigo()


'''Explicação
No código fornecido:

Classe Carro define o método FaleComigo(), que imprime "Sou um carro".

Classe Fusca herda de Carro, mas não sobrescreve o método FaleComigo().

Quando y.FaleComigo() é chamado (y sendo um Fusca), o Python procura o método na classe Fusca e, como não o encontra, herda o comportamento da classe pai (Carro).

Saída do Código
python
x.FaleComigo()  # Saída: "Sou um carro" (x é instância de Carro)
y.FaleComigo()  # Saída: "Sou um carro" (y é instância de Fusca, mas herda o método de Carro)
Por que é Herança?
Herança permite que uma classe filha (Fusca) reutilize métodos e atributos da classe pai (Carro) sem precisar redefini-los.

Como Fusca não sobrescreve FaleComigo(), o método original da classe Carro é usado.'''