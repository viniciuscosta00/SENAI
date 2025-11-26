class Animal:
    def __init__(self, nome):
        self.nome = nome

    def fazer_som(self, som):
        raise NotImplementedError("Subclasses devem implementar este método")
    
    def mover(self):
        print(f"{self.nome} está se movendo.")

class Cachorro(Animal):
    def fazer_som(self):
        print(f"{self.nome} diz: AuAu!")

class Gato(Animal):
    def fazer_som(self):
        print(f"{self.nome} diz: Miau!")

class Passaro(Animal):
    def fazer_som(self):
        print(f"{self.nome} diz: Piu Piu!")
    
    def mover(self):
        print(f"{self.nome} está voando.")

def fazer_animal_emitir_som(animal):
    """
    Função qque demonstra polimorfismo
    Aceita qualquer objetivo que seja uma instância de Animal ou suas subclasses.
    E chama o método fazer_som
    """

    animal.fazer_som()
    

#Criando instâncias das classes

cachorro = Cachorro("Rex!")
gato = Gato("Miau!")
passaro = Passaro("PiuPiu!")

# Demonstrando polimorfismo
animais = [cachorro, gato, passaro]

for bicho in animais:
    #chamando metodo fazer_som de cada objeto
    fazer_animal_emitir_som(bicho)
    #chamando método mover de cada objeto
    bicho.mover() # chamando o método mover, que pode ser sobrescrito
    print("-----")
