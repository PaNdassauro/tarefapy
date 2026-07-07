def mensagem_sistema():
    print("[SISTEMA] Rota calculada com sucesso!") 

def calcular_rota(km_inicial, km_final, salto=5):
    if km_inicial <= km_final:
        parada_final = km_final + 1
    else:
        parada_final = km_final - 1

    ponto = km_inicial
    
    print(f"\nIniciando viagem do Km {km_inicial} ao Km {km_final}:")
    
    if salto > 0:
        while ponto < parada_final:
            print(f"-> Parada no Km {ponto}", end=" ")
            ponto += salto
    else:
        while ponto > parada_final:
            print(f"<- Retorno no Km {ponto}", end=" ")
            ponto += salto
    print("\nFim do trajeto.")

if __name__ == "__main__":
    calcular_rota(10, 30)
    
    calcular_rota(50, 10, -10)
    
    mensagem_sistema()