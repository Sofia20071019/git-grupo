# Aqui van las funciones
def calcular_tmb(peso, altura, edad, valor_genero):
    if valor_genero == 'masculino':
        tmb = 10 * peso + 6.25 * altura - 5 * edad + 5
    elif valor_genero == 'femenino':
        tmb = 10 * peso + 6.25 * altura - 5 * edad - 161
    else:
        raise ValueError("Sexo debe ser 'masculino' o 'femenino'")
    return tmb

peso = float(input("Ingrese su peso en kg: "))
altura = float(input("Ingrese su altura en cm: "))
edad = int(input("Ingrese su edad en años: "))
valor_genero = input("Ingrese su género (masculino/femenino): ").lower()

def iniciar_aplicacion():
    return round(calcular_tmb(peso, altura, edad, valor_genero), 2)

resultado = iniciar_aplicacion()
print("Su TMB es:", resultado)