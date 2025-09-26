#ATRIBUIÇÃO INUSITADAS DE VARS
#ATRIBUIÇÃO DIRETA
import math
a= 10
b= math.sqrt(64)
# ATRIBUIÇÃO MÚLTIPLA
x, y, z = 40, 25.5, 3**2
# TROCA DE VALORES
a, b = b, a
# CONFERINDO OS VALORES
print("a=",a)
print("b=",b)
print(f"x, y e z: {x}, {y} e {z}")
print("=======================================")


#USANDO EVAL() E TRY-EXCEPT P VALIDAR ENTRADA DO USUÁRIO
#CRIAÇÃO DA FUNÇÃO
def calcular_expressao():
    expressao = input("Digite uma expressão matemática válida:\n")
#USANDO EVAL() PARA VALIDAR
    try:
        resultado = eval(expressao)
        print("O resultado da expressão é:", resultado)
#USANDO EXCEPT PARA TRATAR EM CASO DE ERRO
    except Exception as e:
        print("Erro ao processar a expressão",e)
#CHAMANDO A FUNÇÃO PRO FIGHT E TESTAR
calcular_expressao()
print("=======================================")


#TRABALHANDO COM TIPO DE SAÍDAS
#DEFININDO AS VARS
nome = "Urigher"
idade= 56
altura = 1.90
#FORMATANDO A SAÍDA USANDO F-STRINGS
saida_formatada = f"Nome: {nome}, idade: {idade} e altura: {altura}"
#EXIBINDO A SAÍDA
print(saida_formatada)
print("=======================================")


#ROTEIRO DE HORA DA PRÁTICA
#ATRIBUIÇÃO DE VARS
nome = "Alice"
idade= 30
#ENTRADA DE DADOS DO USUÁRIO
altura = float(input("Digite a sua altura: "))
peso = float(input("Digite o seu peso: "))
#CALCULO DO IMC
imc = peso / (altura**2)
#SAÍDA DOS DADOS PRÉ-FORMATADOS
print(f"Nome: {nome}")
print(f"Idade: {idade}")
print(f"Altura: {altura:.2f}m")
print(f"Peso: {peso:.2f}Kg")
print(f"IMC: {imc:.2f}")
print("=======================================")


#ATIVIDADE DE HORA DA PRÁTICA
#SISTEMA DO MC DONALDS
# ATRIBUIÇÃO DOS PREÇOS
hamburguer = 10.50
batata_frita = 4.00
refrigerante = 3.00
# REQUISITAR DO USUARIOS A ENTRADA
qtd_hamburguer = int(input("Digite a quantidade de hamburguers desejados: "))
qtd_batata_frita = int(input("Digite a quantidade de batata frita desejadas: "))
qtd_refrigerantes = int(input("Digite a quantidade de refrigerantes desejados: "))
#TRATAMENTO DOS DADOS E CALCULO DO PREÇO TOTAL
preco_total = (hamburguer*qtd_hamburguer)+(batata_frita*qtd_batata_frita)+(refrigerante*qtd_refrigerantes)
#SAÍDA DE DADOS
print("++++++++++++++++++++++++++++++++")
print("    Bem Vindo ao Mc Donarudu")
print("++++++++++++++++++++++++++++++++")
print("    ITEM    QTD  PRÇ.UNI  VLR.TTL")
print(f"Hamburguer   {qtd_hamburguer}     {hamburguer:.2f}    {qtd_hamburguer*hamburguer:.2f}")
print(f"Batat frita   {qtd_batata_frita}    {batata_frita:.2f}     {qtd_batata_frita*batata_frita:.2f}")
print(f"Refrigerante  {qtd_refrigerantes}    {refrigerante:.2f}      {qtd_refrigerantes*refrigerante:.2f}")
print(f"TOTAL ----------------------- {preco_total:.2f}")
print("=======================================")


#ATIVIDADE 4 DE HORA DA PRÁTICA
'''O programa deve solicitar ao cliente 
a quantidade de cada produto adquirido 
e calcular o total da compra com base 
nos preços unitários dos itens. 
Utilize os conceitos de atribuição, entrada e saída 
de dados para implementar o programa.'''
#DECLARAÇÃO DOS PREÇOS
resma_papel = 30.00
caneta = 3.5
lapis = 1.5
borracha = 1.00
caderno = 40.00
#USUÁRIO INSERI A QUANTIA DE ITENS
qtd_papel=int(input("Quantas resmas de papel vai querer? "))
qtd_caneta=int(input("Quantas canetas vai querer? "))
qtd_lapis=int(input("Quantos lapis vai querer? "))
qtd_borracha=int(input("Quantas borrachas vai querer? "))
qtd_caderno=int(input("Quantos cadernos vai querer? "))
#CALCULO DOS VALORES
ttl_papel=qtd_papel*resma_papel
ttl_caneta=qtd_caneta*caneta
ttl_lapis=lapis*qtd_lapis
ttl_borracha=borracha*qtd_borracha
ttl_caderno=caderno*qtd_caderno
#EXIBIÇÃO DA LISTA E PREÇOS
print("++++++++++++++++++++++++++++++++++++++++++++++")
print("        Bem-vindo a papelaria RECREIO")
print("++++++++++++++++++++++++++++++++++++++++++++++")
print("   ITEM      QTD    PRC. UNI    VLR TOTAL")
print("Res de Pap   {}      {:3.2f}        {:3.2f}".format(qtd_caderno, resma_papel, ttl_papel))
print("Canetas      {}      {:3.2f}        {:3.2f}".format( qtd_caneta, caneta, ttl_caneta))
print("Lápis        {}      {:3.2f}        {:3.2f}".format(qtd_lapis, lapis,ttl_lapis))
print("Borracha     {}      {:3.2f}        {:3.2f}".format(qtd_borracha, borracha, ttl_borracha))
print("Cadernos     {}      {:3.2f}        {:3.2f}".format(qtd_caderno, caderno, ttl_caderno))
print("TOTAL -------------------------- {:4.2f}".format(ttl_caderno+ttl_borracha+ttl_lapis+ttl_caneta+ttl_papel))