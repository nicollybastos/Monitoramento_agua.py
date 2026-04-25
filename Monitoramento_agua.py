from colorama import init, Fore, Style

init()

def mostrar_cor_por_nivel(nivel):
    situacoes = [
        "Muito baixo (crítico)",
        "Baixo",
        "Médio",
        "Alto",
        "Muito alto (alerta)"
    ]

    mensagem = situacoes[nivel - 1]

    if nivel == 1:
        cor = Fore.RED
    elif nivel == 2:
        cor = Fore.YELLOW
    elif nivel == 3:
        cor = Fore.GREEN
    elif nivel == 4:
        cor = Fore.CYAN
    elif nivel == 5:
        cor = Fore.BLUE
    
    print(f"Nível {nivel} - Status: {cor}{mensagem}{Style.RESET_ALL}")

print("SISTEMA DE MONITORAMENTO DE ÁGUA")
print("-" * 35)

mostrar_cor_por_nivel(1)
mostrar_cor_por_nivel(2)
mostrar_cor_por_nivel(3)
mostrar_cor_por_nivel(4)
mostrar_cor_por_nivel(5)

print("-" * 35)
print("Fim da monitoração.")
