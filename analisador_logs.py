# ============================================================
# PROJETO 1: Analisador de Logs de Autenticação SSH
# 
# O que este script faz:
#   1. Lê o arquivo auth.log linha por linha
#   2. Identifica tentativas de login que FALHARAM e que foram BEM SUCEDIDAS
#   3. Conta quantas falhas cada IP teve
#   4. Conta quantos usuários falharam na autenticação
#   5. Aponta IPs suspeitos (2 ou mais falhas = possível ataque
#      de força bruta)
#   6. Salva em um arquivo .txt para registro.
#
# Como rodar no terminal (na mesma pasta dos arquivos):
#   python analisador_logs.py
# ============================================================

# --- PASSO 1: Ler o arquivo ---------------------------------

with open("auth.log", "r") as arquivo:
    linhas = arquivo.readlines()  # lista onde cada item é uma linha

print(f"Total de linhas no log: {len(linhas)}")

# --- PASSO 2: Filtrar só as falhas de login -----------------

falhas_por_ip = {}
falhas_por_user = {} 
accepted_logins = {}

for linha in linhas:

    if "Accepted password" in linha:    
        palavras = linha.split()
        posicao_from = palavras.index("from")
        ip = palavras[posicao_from + 1]
        accepted_logins[ip] = accepted_logins.get(ip, 0) + 1
        

    if "Failed password" in linha:

        palavras = linha.split()


        posicao_from = palavras.index("from")
        ip = palavras[posicao_from + 1]

      
        falhas_por_ip[ip] = falhas_por_ip.get(ip, 0) + 1


        posicao_for = palavras.index("for")
        user = palavras[posicao_for + 1]
        falhas_por_user[user] = falhas_por_user.get(user, 0) + 1
    continue


with open("relatorio.txt", "w") as relatorio:
    relatorio.write("=== Falhas de Login Suspeitas ====\n")


    # --- PASSO 3: Mostrar o resultado ---------------------------
    print("\n=== Falhas de login por IP ===")
    for ip, quantidade in falhas_por_ip.items():
        relatorio.write(f"{ip}: {quantidade} falha(s)\n")


    for user, quantidade in falhas_por_user.items():
        if user == "invalid":
            continue


    # --- PASSO 4: Apontar os suspeitos --------------------------
    LIMITE = 2  

    print("\n=== IPs SUSPEITOS (possível força bruta) ===")
    for ip, quantidade in falhas_por_ip.items():
        if quantidade >= LIMITE:
            relatorio.write(f"[ALERTA] {ip} teve {quantidade} tentativas falhas!\n")

    for user, quantidade in falhas_por_user.items():

        if user == "invalid":
            continue
        if quantidade >= LIMITE:
            relatorio.write(f"[ALERTA] {user} teve {quantidade} tentativas falhas!\n")
    
    for ip, quantidade in accepted_logins.items():
        if quantidade >= LIMITE:
            relatorio.write(f"[INFO] {ip} teve {quantidade} logins bem-sucedidos!\n")



