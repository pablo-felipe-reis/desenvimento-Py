#Classe de Objeto  //polimorfismo

class Animal:
    def __init__(self, nome):
        self.nome = nome
    
    def falar(self):
        pass

class Cachorro(Animal):
    def falar(self):
        return f"{self.nome} faz Au Au!"

class Gato(Animal):
    def falar(self):
        return f"{self.nome} faz Miau!"
class Passaro(Animal):
    def falar(self):
        return f"{self.nome} faz Piu Piu!"
    
canario = Passaro("Canarinho")  
rex = Cachorro("Rex")
felix = Gato("Felix")

print(rex.falar())
print(felix.falar())    
print(canario.falar())