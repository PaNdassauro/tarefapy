def tabela_celsius_fahrenheit(limite_celsius):
    print("-" * 25)
    print(" ºC |  ºF")
    print("-" * 25)
    
    for celsius in range(0, limite_celsius + 1):
        fahrenheit = (celsius * 9/5) + 32
        print(" %2d | %5.1f" % (celsius, fahrenheit))
        
    print("-" * 25)

if __name__ == "__main__":
    print("Conversões do dia:")
    tabela_celsius_fahrenheit(15)