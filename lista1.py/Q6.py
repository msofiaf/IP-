login = str(input())
senha = str(input())
print("Byte irá julgar a sua senha.")
if len(senha) < 8 or senha.isnumeric() or senha.lower() == senha and senha.upper() == senha or " " in senha: #.isnumeric= verifica se é tudo número; lower= transforma em minusculo; upper= transforma minusculo para maiusculo
    print("Essa senha nem chega perto do que eu aceito. Tente de novo.")
else:
    print("Vamos fazer a contagem dos pontos.")
    pontos = 0
    if len(senha) > 11:
        pontos += len(senha) - 11
    if len(senha) > 14:
        print("Que senha grande! Não seria difícil esquecer dela.")
    if senha.upper() != senha and senha.lower() != senha: #upper= transforma minusculo para maiusculo; lower= transforma em minusculo
        pontos += 5
    if "@" in senha:
        pontos += 1
    if "_" in senha:
        pontos += 1
    if "&" in senha:
        pontos += 1
    if "%" in senha:
        pontos += 1
    if "#" in senha:
        pontos += 1
    if login.lower() in senha.lower(): #lower= transforma em minusculo
        pontos -= 10
        print("Olha o que eu encontrei aqui, não deixarei isso passar tão fácil.")
    if pontos < 1:
        print("Infelizmente terá que mudar sua senha, é para o seu bem.")
        faltam = 1 - pontos
        print(f"Melhore sua senha em {faltam} ponto(s) e ela será suficiente.")
    elif pontos < 11:
        print("Pode manter a sua senha, ela parece adequada.")
    else:
        print("Parabéns! Nem o maior hacker do mundo encontraria uma senha assim.")