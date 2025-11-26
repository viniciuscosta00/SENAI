"""


"""

class Animal:
    def __init__(self, nome, especie, idade):
        """
        
        """
        self.nome = nome
        self.especie = especie
        self.idade = idade

        def emitir_som(self, som):
            """
            
            
            """
            print(f"{self.nome} faz {som}")

        def ebter_descricao(self):
            """
            
            
            """
            return f"{self.nome} é um {self.especie} de {self.idade} anos"

#Criando uma instância da classe animal
animal1 = Animal("Rex", "Cachorro", 5)
animal2 = Animal("Geremias", "Gato", 3)

animal1.emitir_som("Auau!")
animal2.emitir_som("Miau!")

# 1 forma de chamar o método obter_descrição
descricao1 = animal1.obter_descricao()
print(descricao1)
# 2 forme de chamar a método obter_descricao
descricao2 = animal2.obter_descricao()
print(animal2.obter_descricao())

class Passaro(Animal):
    def __init__(self, nome, especie, idade):
        """
        
        
        """
        super().__init__(nome, especie, idade)
        self.envergadura_asas = envergadura_asas
    
    def voar(self):
        """
        
        """
        print(f"{self.nome} está voandoi com uma envergadura de {self.envergadura_asas} metro.")

# Criando uma instância da classe Passaro
passaro1 = Passaro("PiuPiu!", "Corvo", 3, 1.5)
print(passaro1.obter_descricao())
passaro1.voar()


# Usando os métodos da classe Passarp