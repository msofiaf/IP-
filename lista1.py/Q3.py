destino_visita = str(input())
nível_carisma = int(input())
interesse_fut = int(input())
interesse_tenis_mesa = int(input())
if destino_visita == "Tsinghua":
    if nível_carisma >= 90 and interesse_fut > interesse_tenis_mesa:
        print("Todos os torcedores do Santa Cruz passam a ter acesso ao intercâmbio para a Tsinghua University.")
    elif nível_carisma >= 90 and interesse_tenis_mesa >= interesse_fut:
        print("Os chineses gostam do Santa Cruz, mas preferem tênis de mesa e solicitam a criação do Santa Cruz Tênis de Mesa China.")
    if nível_carisma < 90:
        print("Byte consegue fazer amigos na universidade, mas a paixão pelo Santa Cruz fica para a próxima.")
if destino_visita == "Shenzhen":
    if interesse_fut >= 80:
        if nível_carisma == 100:
            print("Todos os chineses passam a torcer para o Santa Cruz.")
        if nível_carisma < 100:
            print("O Santa Cruz ganha um patrocínio de uma gigante de tecnologia de Shenzhen!")
    if interesse_fut < 80:
        print("Byte falha em converter os chineses ao Santa Cruz, mas aproveita a viagem visitando Shenzhen.")
if destino_visita != "Tsinghua" and destino_visita != "Shenzhen":
    print("Passaporte invalido. Byte deve retornar a Recife.")