def cabecalho_banco():
    print("=" * 35)
    print(" SIMULADOR DE JUROS COMPOSTOS")
    print("=" * 35)

def simular_divida(valor_inicial, mes_inicio=1, mes_fim=12, salto_meses=1):
    taxa_juros = 1.10
    
    limite = mes_fim + 1 if mes_inicio <= mes_fim else mes_fim - 1
        
    mes_atual = mes_inicio
    montante = valor_inicial
    
    print(" Mês | Valor Devido (R$)")
    print("-" * 25)
    
    if salto_meses > 0:
        while mes_atual < limite:
            print(" %3d | R$ %9.2f" % (mes_atual, montante))
            montante = montante * (taxa_juros ** salto_meses)
            mes_atual += salto_meses
    else:
        while mes_atual > limite:
            print(" %3d | R$ %9.2f" % (mes_atual, montante))
            montante = montante / (taxa_juros ** abs(salto_meses))
            mes_atual += salto_meses
            
    print("-" * 25)

if __name__ == "__main__":
    cabecalho_banco()
    
    print("\nProjeção Semestral:")
    simular_divida(1000.00, 1, 6)
    
    print("\nProjeção Trimestral:")
    simular_divida(1000.00, 1, 12, 3)