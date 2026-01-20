 
print(f"\nCentro de aprovechamiento academico")
print("===========================================================")
print(f"Sistema de asignación de Becas\n")
continuar="C"
n=0
cantidad=int(input("Cuantos estudiantes Desea Evaluar: "))
while continuar=="C":
    n=0

    for numAlumno in range(0, cantidad, 1):
        n +=1
        nombre = input(f"Introduzca el nombre del Estudiante No.{n}: ")
        promedio = float(input(f"Introduzca el promedio de - {nombre}: "))
        habitos= input("Introduzca los habitos del Alumno: ").upper()
 
        if promedio >= 4.7 or (promedio >= 4.5 and habitos== "S"):
            beca= 100
        elif promedio >= 4.0:
            beca= 35
        elif promedio >= 3.8 and habitos == "S":
            beca= 10
        else:
            beca=0
        print (f"{nombre}, por tener un promedio de {promedio} obtendra una beca de B/.{beca:.2f} por mes.\n ")
 
    print("Proceso Realizado - Elija la opcion a seguir")
    print("----------------------------------------------------")
    print("C - realizar otro proceso")
    print("F - Finalizar el programa")
    print("-----------------------------------------------------------")
    continuar=input("seleccione aqui: ").upper()
    print("")
print("-----------------------------------------------------------")
print("Este programa ha finalizado")
print("-----------------------------------------------------------")
 
 
 