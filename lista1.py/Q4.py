chovendo = str(input())
temp = int(input())
energia = int(input())
if chovendo == "S":
    if energia > 3:
        print("Brincar de bolinha no laboratório")
    if energia <= 3: 
        print("Soneca na caminha do CIn")
if chovendo == "N":
    if temp > 30:
        if energia == 4 or energia == 5:
            print("Nadar no lago da UFPE")
        if energia < 4:
            print("Descansar na sombra da árvore")
    if temp > 14 and temp <= 31:
        if energia < 2:
            print("Longo passeio no parque")
        if energia == 1 or energia == 2:
            print("Passeio curto no quarteirão")
    if temp < 15:
            if energia <= 5:
                print("Passeio com roupinha de frio")