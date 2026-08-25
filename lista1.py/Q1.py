G = int (input())
print("Nossa, que lindo cavalo! Mas deixe-me verificar apenas uma coisa...")
if G == 0:
    print("ENTRADA LIBERADA")
if  G % 2 == 0 and G > 0:
    print("ARMADILHA") 
    print(f"OS GUERREIROS FORMARAM {G // 2} DUPLAS")
if G % 2 == 1 and G > 0:
    print("ARMADILHA") 
    print(f"OS GUERREIROS FORMARAM {G // 2} DUPLAS E UM GUERREIRO FICOU SOZINHO")