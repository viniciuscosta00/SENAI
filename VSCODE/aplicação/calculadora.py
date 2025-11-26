def somar(a, b):
    """rtorna a soma de dois numeros."""
    return a + b

def subtrair(a, b):
    """retorna a subtração de dois numeros"""
    return a - b

def multiplicar(a, b):
    """retorna a multiplicação de dois numeros"""
    return a * b    

def dividir(a, b):
    """retorna a divisão de dois numeros. levanta ValueError se b for zero"""
    if b == 0:
        raise ValueError("Divisão por zero não é permitida.")
    return a / b

