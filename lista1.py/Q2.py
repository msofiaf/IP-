energia_byte = int(input())
quant_petiscos = int(input())
quant_agua = int(input())
bat_coleira = int(input())
gps = str(input())
bolinha = str(input())
chuva = str(input())
temp = int(input())
intensi_sinal = int(input())
print("Byte recebeu um novo chamado! Preparando-se para a aventura...")
preparo = 0
if (energia_byte >= 70):
    print("Byte está cheio de energia!")
    preparo = preparo + 2
if (energia_byte < 30):
    print("Byte está muito cansado... A missão ficou mais difícil.")
    preparo = preparo - 2
if (quant_petiscos >= 2 and quant_agua >= 1):
    print("Suprimentos preparados!")
    preparo = preparo + 2
if (bat_coleira >= 50 and gps == "sim"):
    print("Coleira tecnológica preparada!")
    preparo = preparo + 2
if (bat_coleira <= 20):
    print("A bateria da coleira está crítica! Isso pode atrapalhar a missão.")
    preparo = preparo - 1
if (bolinha == "sim" or quant_petiscos >= 4):
    print("Byte está ainda mais animado para a aventura!")
    preparo = preparo + 1
if (chuva == "sim" or temp > 32):
    print("O clima não está ajudando... Isso vai dificultar a missão.")
    preparo = preparo - 2
if (intensi_sinal >= 70):
    print("O sinal está forte! Há algo estranho por perto...")
    preparo = preparo + 1
print()
print(f"Nível de preparo: {preparo}")
if (preparo >= 5):
    print("Byte está pronto! A nova aventura começa agora!")
else:
    print("Byte ainda não está pronto. Melhor se preparar um pouco mais!")