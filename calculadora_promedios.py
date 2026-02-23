'''Crea un nuevo archivo Python llamado calculadora_promedios.py que contendrá todo el código de tu programa.

Implementa una función llamada ingresar_calificaciones() que permita al usuario introducir el nombre de una materia y su calificación correspondiente. Esta función debe:

- Solicitar al usuario que ingrese el nombre de la materia
- Solicitar la calificación (validando que sea un número entre 0 y 10)
- Almacenar ambos datos en dos listas separadas (una para nombres y otra para calificaciones)
- Preguntar si desea continuar ingresando más materias
- Retornar ambas listas cuando el usuario decida terminar'''

def ingresar_calificaciones():
    materias = []
    calificaciones = []
    
    while True:
        materia = input("Ingrese el nombre de la materia: ")
        
        while True:
            try:
                calificacion = float(input(f"Ingrese la calificación de la materia: "))
                if 0 <= calificacion <= 10:
                    break
                else:
                    print("Debe ser un número entre 0 y 10")
            except ValueError:
                print("Ingrese un número válido")
            
        materias.append(materia)
        calificaciones.append(calificacion)  
        
        continuar = input("¿Desea ingresar otra materia? (s/n): ").lower()
        if continuar == 'n':
            break
        
    return materias, calificaciones

#Crea una función calcular_promedio(calificaciones) que reciba una lista de calificaciones y devuelva el promedio de todas ellas.
def calcular_promedio(calificaciones):
    return sum(calificaciones) / len(calificaciones)
    
##Desarrolla una función determinar_estado(calificaciones, umbral) que reciba la lista de calificaciones y un valor umbral (por defecto 5.0)
#y devuelva dos listas: una con los índices de las materias aprobadas y otra con los índices de las reprobadas.

def determinar_estado(calificaciones, umbral):
    aprobadas = []
    reprobadas = []
    asignaturas = len(calificaciones)
    
    for i in range(asignaturas):
        nota = calificaciones[i]
        
        if nota >= umbral:
            aprobadas.append(i)
        else:
            reprobadas.append(i)
            
    return aprobadas, reprobadas

#Implementa una función encontrar_extremos(calificaciones) que identifique el índice de la calificación más alta y 
#el índice de la más baja en la lista de calificaciones.
def encontrar_extremos(calificaciones):
    maximo = calificaciones.index(max(calificaciones))
    minimo = calificaciones.index(min(calificaciones))
    
    return maximo, minimo

'''En la función principal (main), llama a la función ingresar_calificaciones() para obtener los datos del usuario.

Utiliza las funciones creadas para calcular el promedio general, determinar materias aprobadas/reprobadas y encontrar las materias con calificaciones extremas.

Muestra un resumen final que incluya:

- Todas las materias con sus calificaciones
- El promedio general
- Las materias aprobadas y reprobadas
- La materia con mejor calificación y su valor
- La materia con peor calificación y su valor
Asegúrate de manejar casos especiales, como cuando no se ingresa ninguna materia, utilizando estructuras condicionales apropiadas.

Finaliza el programa con un mensaje de despedida e implementa la estructura if __name__ == "__main__": para ejecutar la función principal.'''

def main():
    materias, calificaciones = ingresar_calificaciones()
    
    if not materias:
        print("\nNo se igresó ninguna materia")
        return
    
    promedio = calcular_promedio(calificaciones)
    aprobadas, reprobadas = determinar_estado(calificaciones, 5.0)
    maximo, minimo = encontrar_extremos(calificaciones)
    
    print("\nTodas las materias con sus calificaciones: ")
    for i in range(len(materias)):
        print(f" - {materias[i]}: {calificaciones[i]:.2f}")
        
    print(f"\nEl promedio general es: {promedio:.2f}")
    
    print(f"\nMaterias aprobadas: ")
    for i in aprobadas:
        print(f"    {materias[i]} ({calificaciones[i]:.2f})")
        
    print(f"\nMaterias reprobadas: ")
    for i in reprobadas:
        print(f"    {materias[i]} ({calificaciones[i]:.2f})")
        
    print(f"Mejor calificación: {materias[maximo]} con  un {calificaciones[maximo]:.2f}")
    print(f"Peor calificación: {materias[minimo]} con un {calificaciones[minimo]:.2f}")
    
    print("Gracias por usar el programa")
    
if __name__ == "__main__":
    main()