# 0 int() converte o texto digitado em um número inteiro de verdade
A = int(input("Informe um valor para a variavel A: "))
B = int(input("Informe um valor para  a variavel B: "))

if (A>B):
    aux=A
    A=B
    B=aux
print("0 valor da variável A agora é :", A)
print("0 valor da variável B agora é :", B)
