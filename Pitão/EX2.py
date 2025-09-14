class Animal:
    def fazer_som(self):
        print("Som genérico de um animal")

class Cachorro(Animal):
    def fazer_som(self):  # Sobrescreve o método da classe pai
        print("Au Au!")

class Gato(Animal):
    def fazer_som(self):  # Sobrescreve o método da classe pai
        print("Miau!")

class Vaca(Animal):
    def fazer_som(self):  # Sobrescreve o método da classe pai
        print("Moo!")

# Função que usa polimorfismo
def emitir_som(animal):
    animal.fazer_som()

# Criando objetos
animal_generico = Animal()
dog = Cachorro()
cat = Gato()
cow = Vaca()

# Chamando o mesmo método em objetos diferentes
emitir_som(animal_generico)  # Saída: "Som genérico de um animal"
emitir_som(dog)  # Saída: "Au Au!"
emitir_som(cat)  # Saída: "Miau!"
emitir_som(cow)  # Saída: "Moo!"