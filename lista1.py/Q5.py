lugar = str(input())
pista = str(input())
suspeito = str(input())
álibi = str(input())
print("Um bom faro nunca falha! E o meu tá apontando pra uma covardia: sumiram TODOS os monitores! Eu passo o dia perseguindo o próprio rabo, mas juro que hoje acho eles mais rápido que isso!")
if lugar == "Grad 5":
    print("O laboratório mais movimentado do CIn... e nenhum sinal de monitor por aqui.")
if lugar == "Kaonelle":
    print("Byte farejou cada mesa de Kaonelle em busca de pistas.")
if lugar == "DA":
    print("A sala de convivência estava vazia. Até as bolinhas de pingue-pongue sumiram.")
if lugar == "Feirinha do Cin":
    print("No meio da Feirinha, muita gente, mas nenhum monitor à vista.")
if pista == "nota fiscal": 
    if lugar == "Kaonelle":
        print("A nota fiscal é de uma compra de 350 cachorroxinhas. Alguém está oferecendo comida para um exército — ou uma festa e tanto.")
else:
    print("Uma nota fiscal misteriosa, mas as informações estão meio apagadas.")
if pista == "boné":
    print("Um boné caído no chão. Alguém saiu correndo e esqueceu a cabeça descoberta.")
if pista == "balão":
    print("Um balão murcho no chão... isso aqui cheira a comemoração.")
if pista == "passagem para Catende":
    print("Uma passagem de ônibus para Catende. Alguém tem raízes por lá.")
if suspeito == "Ricardo Maneiro" or suspeito == "Fernanda Arvore" or suspeito == "Marciano" or suspeito == "Amanda da Arte" or suspeito == "Yoda":
    if (pista == "balão") or (pista == "nota fiscal" and lugar == "Kaonelle"):
        print(f"{suspeito} alega o álibi: {álibi}. Diz estar ocupado com os preparativos de algo... mas não entrega do que se trata.")
    else:
        print(f"{suspeito} alega o álibi: {álibi}. Diz só estar corrigindo provas atrasadas. Nada a ver com o caso.")
if suspeito == "Jaobé":
    if pista == "passagem para Catende":
        print(f"Diante da pista encontrada, Jaobé gagueja e alega o álibi: {álibi}. A coincidência é grande demais.")
    else:
        print(f"Jaobé alega o álibi: {álibi}. Sem essa pista específica, nada o liga ao caso.")
if suspeito == "Jorge Arthur":
    if pista == "boné":
        print(f"Jorge Arthur alega o álibi: {álibi}... mas, estranhamente, está sem boné pela primeira vez na vida. Algo não bate.")
    else:
        print(f"Jorge Arthur alega o álibi: {álibi}. Sem essa pista específica, nada o liga ao caso.")
if (suspeito == "Ricardo Maneiro" or suspeito == "Fernanda Arvore" or suspeito == "Marciano" or suspeito == "Amanda da Arte" or suspeito == "Yoda") and (pista == "balão" or (pista == "nota fiscal" and lugar == "Kaonelle")) and álibi == lugar:
   print("CASO ENCERRADO: Não houve crime algum! Os monitores, emocionados com a volta de Byte, prepararam uma festa surpresa, com direito a muita cachorroxinha e bolinho de ração pra ele. O banquete foi ótimo... pelo menos pra quem é cachorro.")
elif ((suspeito == "Jorge Arthur" and pista == "boné") and álibi == lugar) or ((suspeito == "Jaobé" and pista == "passagem para Catende") and álibi == lugar):
    print("CASO ENCERRADO: Jaobé e Jorge Arthur, enfurecidos por não terem honra o suficiente para serem conselheiros, sequestraram todos os monitores e só os libertariam na troca das cargas. Byte percebe que o álibi contado bate exatamente com o lugar onde a pista foi encontrada, o flagrante perfeito! Byte morde a canela dos dois e resgate a equipe. Os culpados levam um puxão de orelha e são exilados da monitoria.")
else:
    print("CASO EM ABERTO: Byte se distraiu perseguindo um esquilo no meio do pátio e esqueceu completamente onde tinha parado a investigação. Sem solução dessa vez.")