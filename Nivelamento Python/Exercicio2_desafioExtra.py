import math

a = int(input("Digite a base: "))
b = int(input("Digite o expoente: "))

a_elevado_ao_quadrado = math.pow(a,2)
a_elevado_ao_cubo = math.pow(a,3)
a_elevado_a_quarta = math.pow(a,4)
a_elevado_a_b = math.pow(a,b)

print("a elevado ao quadrado:", a_elevado_ao_quadrado)
print("a elevado ao cubo:", a_elevado_ao_cubo)
print("a_elevado_a_quarta:", a_elevado_a_quarta)
print("a_elevado_a_b:", a_elevado_a_b)