import random

while True:
    choice = input("Jogue os Dados? (s/n)").lower()
    if choice == "s":
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        print(f"({die1}, {die2})")
    elif choice == "n":
        print("Obrigado por Jogar")
        break

    else:
        print("Resposta incorreta!")