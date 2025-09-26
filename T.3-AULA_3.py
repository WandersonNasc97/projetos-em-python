#EXERCÍCIO DE TEORIA NA PRÁTICA
#PRIMEIRO A CRIAÇÃO DA FUNÇÃO DE SOMA
def Soma(a, b):
    try:
        resultado = a+b
        return resultado
    except TypeError:
        print("Erro: entrada inválida")
    except Exception as e:
        print(f"Erro inesperado: {e}")
    return None
#Agr vamos testar os valores nesta função.
# Primeiro: 2 e 3
print(Soma(2, 3))
# Segundo: "a" e 3
print((Soma("a", 3)))
# Terceiro: True e 3
print(Soma(True, 3))
# Quarto: ((1,2),3)
print(Soma((1,2),3))


#ATV DA HORA DE TEORIA NA PRATICA
""" Vamos criar um programa que calcule a média de três notas 
fornecidas pelo usuário, mostrando o resultado final com duas
 casas decimais. """
nota1 = float(input("Digite a primeira nota:"))
nota2 = float(input("Digite a segunda nota:"))
nota3 = float(input("Digite a terceira nota:"))
#calculando a média
media=(nota1+nota3+nota2)/3
#mostrando o resultado ao usuário
print(f"A média das notas é: {media:.2f}")


#ATV DE HORA DA PRÁTICA
'''um número inteiro, um número de ponto flutuante e 
uma string representando um valor booleano (True ou False). 
Seu objetivo é converter esses valores para os tipos corretos 
e exibi-los ao usuário de forma formatada. Você deve seguir as 
seguintes instruções: 
* Solicite ao usuário que insira um número inteiro.
* Solicite ao usuário que insira um número de ponto flutuante.
* Converta os valores fornecidos pelo usuário para os tipos 
corretos (int, float e bool).
* Exiba os valores convertidos ao usuário de forma formatada, 
mostrando o tipo de cada valor.'''
num_inteiro = int(input("Insira um valor do tipo INT: "))
num_float =float(input("Insira um valor do tipo FLOAT: "))
str_booleano = input("Insira um valor booleano (True ou False): ")
str_booleano = str_booleano.lower()
str_booleano = bool(str_booleano)
print(f"O valor INT inserido é {num_inteiro} de tipo{type(num_inteiro)}")
print(f"O valor FLOAT isnserido é {num_float:.2f} de tipo {type(num_float)}")
print(f"A STRING inserida continha {str_booleano} e agora é do tipo {type(str_booleano)}")

