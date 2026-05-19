import funcion as fu

def calcular_tmb(peso, altura, edad, valor_genero):
    print ("a")
def ejecutar_calculo_imc(peso: float, altura: float): 
    imc = fu.calcular_imc(peso, altura)
    print("su imc es de: ", imc)

def calculadora ():
    print ("menu")
    print ("1. Calcular imc")
    print ("2. Calcular procentaje de grasa corporal")
    print ("3. Calcular TMB")
    
    opcion_1 = int(input("Digite el numero de la opcion que desea realizar: "))

    if opcion_1 == 1:
        peso = float(input("Cuanto es su peso (kg): "))
        altura = float(input("Cual es su altura (cm): "))
        ejecutar_calculo_imc(peso, altura)
    elif opcion_1 == 2:
        print("has calculado porcentaje de grasa corporal") 
    else:
        print("has calculado tus calorias en reposo")

    