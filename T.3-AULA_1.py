from apt_pkg import size_to_str
from duplicity.config import count

print('olá mundo')

def soma(a ,b):
    return a + b

resultado = soma(8, 2)

print("Tipo de x ", type(resultado))
print(resultado)

import math

raiz = math.sqrt(64)

print('raiz de 64 é',raiz)

#usando função
def fatorial(n):
    if n == 0:
        return 1
    else:
        return n * fatorial(n-1)

print("Fatorial de 8:", fatorial(8))

#uso de classes em POO
class Fatorial:
    def calcular(self, n):
        if n == 0:
            return 1
        else:
            return n * self.calcular(n - 1)

f= Fatorial()
print("Fatorial de 5 é", f.calcular(5))

#variaveis
idade = 25
nome = 'João'
altura = 1.72
#exibir dados
print('Nome:', nome)
print("Idade:",idade)
print("Altura: ", altura)
#manipulação de dados]
idade = 17
#controle de fluxo
if idade > 17:
    print(nome, "é maior de idade")
else:
    print(nome, "é menor de idade")