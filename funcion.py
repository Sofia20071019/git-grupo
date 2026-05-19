def calcular_tmb(peso, altura, edad, valor_genero):
    tmb()
    tmb = (10 * peso) + (6.25 * altura) - (5 * edad) + valor_genero
    if valor_genero == "masculino":
        return 5
    else:
        return -161

peso = (input("Cuanto es su peso (kg): "))
altura = (input("Cual es su altura (cm): "))
edad = (input("Cuantos años tiene: "))
valor_genero = (input("Cual es su genero (masculino, femenino): "))

def iniciar_aplicacion():
    print (peso, altura, edad, valor_genero)
    return calcular_tmb