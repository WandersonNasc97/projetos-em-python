#CALCULAR A AREA DE UM RETÂNGULO
#ARMAZENAR AS DIMENSÕES
altura = 18
base = 45
#CLACULAR A AREA
area = altura*base
#EXIBINDO O RESULTADO
print(f"A area de um retangulo {altura}x{base} é: {area}")


#DECLARANDO VARS PRA ARMAZENAR INFOS PESSOAIS
#AREA DAS VARS
nome="Wanderson"
idade=27
cidade="São Paulo"
#EXIBINDO OS DADOS
print("Nome:",nome)
print("Idade:",idade)
print("Cidade:",cidade)


#VARS COMO CONTADOR
contador =0
#USO DA MESMA NUM LOOP DE 1-5
while contador<5:
    print("Vlr do contador é:",contador)
    #incremento da var
    contador+=1


#BINDING DE VARS
idade = 30 #tipo: int ou inteiro
print("O tipo da variável idade:",type(idade),"contém", idade)
idade ="30" #tipo: str ou string
print("O tipo da variável idade:",type(idade),"contém", idade)
idade = "trinta" #tipo: str ou string
print("O tipo da variável idade:",type(idade),"contém", idade)
idade = 30.0 #tipo: float ou ponto flutuante
print("O tipo da variável idade:",type(idade),"contém", idade)


#ESCOPO E TEMPO DE VIDA
#VAR GLOBAL
msg_global = "Eu sou uma mensagem global"
#VAR LOCAL
if 1>0:
    msg_local= "Eu sou uma mensagem local"
#VAR DE FUNÇÃO
def minha_Funcao():
    msg_de_funcao = "Eu sou mensagem de função"
    return msg_de_funcao
#CHAMANDO E IMPRIMINDO AS VARS:
# MSG_GLOBAL
print(msg_global)
# MSG_LOCAL
print(msg_local)
# MSG_DE_FUNCAO
# print(msg_de_funcao) -> da erro pq a var n foi declarada no escopo global
print(minha_Funcao())


#CONSTANTE
# NÃO EXISTE EM PY UMA FORMA DE DECLARAR C A
# SINTAXE UMA CONSTANTE,LOGO:
# -USAMOS LETRAS MAIUSCULAS
PI = 3.14
PRECISAO = 0.001
# -USAMOS c_ ANTES DO NOME DA VAR
c_pi = 3.14
c_precisao = 0.001
#ASSIM NÃO COMETEMOS ERRO DE ALTERAR UMA CONSTANTE SEM QUERER
raio = 3
circunferencia = 2*PI*raio*PRECISAO
area_circulo = c_pi*(raio*raio)*c_precisao
print(f"O círculo de raio {raio} tem circunferencia de {circunferencia}"
      f" e área de {area_circulo}")


#HORA DA PRÁTICA
def Imprimir_Dados(numero, texto):
    print(f"Numero: {numero}")
    print("Texto:", texto)
#cod principal
num_forne = 60
text_fornec = "Olá, mundo!"
#chamando a função
Imprimir_Dados(num_forne, text_fornec)
#EXERCICIO
def Imprimir_dados(num, text):
    print("Número é:",num)
    print("texto foi: ",text)
#cod principal
nome = "jose rodolfo"
numero = 1987
Imprimir_dados(numero, nome)


