from mayday import *
ruta = "C:/Users/ruben/OneDrive/Escritorio/UNIVERSIDAD/PROGRAMACIIÓN/Mayday/data/Mayday.csv"

#Ejercicio1
lectura = lee_desastres(ruta)
print(f"Se han registrado {len(lectura)} desastres")
# for e in lectura[:2]:
#     print(f"Las dos primeras: {e}")
    
    
#Ejercicio 2

print("------EJERCICIO 2-------")
ejercicio2 = desastres_con_fallecidos_en_tierra(lectura, n=5)
print(f"Los 5 desastres con más fallecidos en tierra: {ejercicio2}")


#Ejercicio 3
print("------EJERCICIO -------")
ejercicio3 = decada_mas_colisiones(lectura)
print(f"La década de {ejercicio3[0]} fue la peor, con {ejercicio3[1]} desastres con colisiones de aeronaves.")

#Ejercicio4
ejercicio4 = mayor_periodo_sin_desastres(lectura, None)
print(ejercicio4)
