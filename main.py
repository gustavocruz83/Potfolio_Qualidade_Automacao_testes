def comparar_numeros (a, b):
    if a > b:
        return print("o Numero {} e maior".format(a))
    elif a == b:
        return print("Os Numeros sao iguais")
    else:
        return print("o Numero {} e maior".format(b))       

print("----Teste 1-----")
valores_teste_1=[35,105]
print(f"os valores utilizados: a={valores_teste_1[0]}, b={valores_teste_1[1]}")
print("Comparando os numeros...")
comparar_numeros(valores_teste_1[0],valores_teste_1[1])
print("-"*50 + "\n")


print("----Teste 2-----") 
valores_teste_2=[100,10]
print(f"os valores utilizados: a={valores_teste_2[0]}, b={valores_teste_2[1]}")
print("Comparando os numeros...")
comparar_numeros(valores_teste_2[0],valores_teste_2[1])
print("-"*50 + "\n")

print("----teste 3-----") 
valores_teste_3=[200,200]
print(f"os valores utilizados: a={valores_teste_3[0]}, b={valores_teste_3[1]}")
print("Comparando os numeros...")
comparar_numeros(valores_teste_3[0],valores_teste_3[1])
print("-"*50 + "\n")