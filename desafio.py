CONSTANTE_BONUS = 1000

def kpi_bonus():
    nome_valido:bool = False 
    salario_valido:bool = False 
    bonus_valido:bool = False 
    
    while not nome_valido:
        try:
            nome_usuario:str = input("Digite o seu nome: ")

            if nome_usuario.isdigit():
                raise ValueError("Você digitou seu nome errado!")
            
            elif len(nome_usuario) == 0:
                raise ValueError("Você não digitou nada!")
            
            elif any(char.isdigit() for char in nome_usuario):
                raise ValueError("O nome não deve conter números.")
            
            else:
                nome_valido:bool = True 
                print("Nome válido =", nome_usuario)

        except ValueError as e:
            print(f"Erro: {e}")

    while not salario_valido:
        try:
            salario:float = float(input("Digite o valor do salario: "))
            if salario <= 0:
                raise ValueError("Salário tem que ser positivo!")
            
            else:
                salario_valido:bool = True
                print("Salário Válido:", salario)

        except ValueError as e:
            print("Entrada inválida, Por favor digite só números!")

    while not bonus_valido:
        try:
            bonus:float = float(input("Digite o valor do bônus: "))

            if bonus <= 0:
                raise ValueError("Bônus tem que ser positivo!")
            
            else:
                bonus_valido:bool = True
                print("Bônus Válido:", bonus)

        except ValueError as e:
            print("Entrada inválida, Por favor digite apenas números")

    valor_do_bonus:float = round((CONSTANTE_BONUS + salario * bonus), 2)
    
    print(f"\n--- Resultado ---")
    print(f"Nome: {nome_usuario}")
    print(f"Salário: R\$ {salario}")
    print(f"Multiplicador do bônus: {bonus}")
    print(f"Valor total do bônus: R$ {valor_do_bonus}")
    
    return valor_do_bonus

resultado = kpi_bonus()


