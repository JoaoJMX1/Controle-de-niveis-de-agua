from colorama import Fore, Style, init

# Lista só com as mensagens dos níveis
mensagens = [
    "Muito baixo (crítico)",
    "Baixo",
    "Médio",
    "Alto",
    "Muito alto (alerta)"
]

#Recebe o nível (1 a 5) e exibe a mensagem colorida correspondente
def exibir_situacao(nivel):
    if 1 <= nivel <= len(mensagens):
        msg = mensagens[nivel - 1]
        
        # Define a cor conforme o nível
        if nivel == 1:
            cor = Fore.RED
        elif nivel == 2:
            cor = Fore.YELLOW
        elif nivel == 3:
            cor = Fore.GREEN
        elif nivel == 4:
            cor = Fore.CYAN
        else:  # nivel == 5
            cor = Fore.BLUE
        
        print(f"Nível {nivel}: {cor}{msg}{Style.RESET_ALL}")

    else:
        print("Nível inválido")

#Exibir todos os níveis
for i in range(1, 6):
    exibir_situacao(i)
