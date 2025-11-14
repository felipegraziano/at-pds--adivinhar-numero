import random

numbRandom= random.randint(1, 100)


numbPalpite= int(input("Adivinhe o número de 1 a 100: "))
tentativas=1

if numbPalpite> numbRandom:
        print("O número é menor")
elif numbPalpite <numbRandom:
        print("O número é maior")

while numbPalpite != numbRandom:
    numbPalpite= int(input("Tente novamente: "))

    if numbPalpite> numbRandom:
        print("O número é menor")
    elif numbPalpite <numbRandom:
        print("O número é maior")

    tentativas+=1

if numbPalpite== numbRandom:
    print ("Você ganhou! Com esse número de tentativas: ")
    print(tentativas)




