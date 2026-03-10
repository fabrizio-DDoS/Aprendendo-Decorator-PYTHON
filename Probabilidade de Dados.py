import random

lista = []
lista2 = []
x= 0
y= 0

precision = int(input('Jogar os dados quantas vezes?  '))
while x < precision:
     a = random.randint (1,6)
     lista2.append(a)
     b = random.randint (1,6)
     lista.append(b)
     x += 1

nova = list(zip(lista2, lista)) #junto os dados

for item in nova:
    if item == (1,1) or item == (2,2) or item  == (3,3) or item == (4,4) or item == (5,5) or item == (6,6):
        y +=1

print(f'''O dado caiu repetido {y} vezes,
 assim {(y/precision)* 100}% é a probabilidade aproximada''')