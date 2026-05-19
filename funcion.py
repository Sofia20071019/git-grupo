def calcular_tmb(peso, altura, edad, valor_genero):
    tmb()
    tmb = (10 * peso) + (6.25 * altura) - (5 * edad) + valor_genero
    if valor_genero == "masculino":
        return 5
    else:
        return -161
    
def calcular_imc(peso: float, altura: float):
    imc = peso / (altura ** 2)
    return imc

