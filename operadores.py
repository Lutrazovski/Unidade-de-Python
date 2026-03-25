n1 = 10
n2 = 20
aprovado = True
media = 6
minimo = 7

print("Operadores Aritméticos:")
print("Números: ", n1, "e", n2)
print("Soma: ", n1 + n2)
print("Subtração: ", n1 - n2)
print("Multiplicação: ", n1 * n2)
print("Divisão: ", n1 / n2)
print("Resto da Divisão: ", n1 % n2)

print("\nOperadores de Comparação:")
print("Igualdade: ", n1 == n2)
print("Desigualdade: ", n1 != n2)
print("Maior que: ", n1 > n2)
print("Menor que: ", n1 < n2)
print("Maior ou igual a: ", n1 >= n2)
print("Menor ou igual a: ", n1 <= n2)

print("\nOperadores Lógicos:")
print("Aprovado: ", aprovado)
print("Reprovado: ", not aprovado)
print("Média >= Mínimo e Mínimo == 7: ", n1 >= 7 and minimo == 7)
print("Média >= Mínimo ou Mínimo == 7: ", n1 >= 7 or minimo == 7)